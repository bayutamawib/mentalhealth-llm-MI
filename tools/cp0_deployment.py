"""Build and verify the external CP0 Kaggle deployment manifest."""
import argparse
import hashlib
import json
import shutil
import subprocess
from pathlib import Path

FILES = {"notebook.ipynb": Path("notebooks/cp0_qwen_smoke.ipynb"), "qwen_smoke.py": Path("ml/qwen_smoke.py"), "requirements-isolated.txt": Path("ml/requirements-isolated.txt"), "cp0_dependency_guard.py": Path("ml/cp0_dependency_guard.py")}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--verify", action="store_true")
    p.add_argument("--package", type=Path)
    p.add_argument("--dataset-version", type=int)
    p.add_argument("--source-commit", required=False)
    p.add_argument("--manifest-commit", required=False)
    args = p.parse_args()
    hashes = {name: digest(path) for name, path in FILES.items()}
    if args.verify:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        if data.get("approved_sources") != hashes or data.get("dataset", {}).get("id") != "narendrabayutama/cp0-ml":
            raise SystemExit("deployment manifest does not match checkout")
        if not isinstance(data.get("dataset", {}).get("version"), int) or data["dataset"]["version"] < 2 or not data.get("execution_identity"):
            raise SystemExit("manifest lacks immutable dataset version or execution identity")
        if data.get("source_commit_sha") == "WORKTREE" or data.get("manifest_commit_sha") == "WORKTREE":
            raise SystemExit("manifest must record full immutable commit SHAs")
        return
    source_commit = args.source_commit or subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    manifest_commit = args.manifest_commit or source_commit
    if len(source_commit) != 40 or len(manifest_commit) != 40:
        raise SystemExit("source and manifest commits must be full 40-character SHAs")
    if args.dataset_version is None:
        raise SystemExit("--dataset-version is required when creating a deployment manifest")
    data = {"schema": "cp0-deployment/v2", "source_commit_sha": source_commit, "manifest_commit_sha": manifest_commit, "approved_sources": hashes, "dataset": {"id": "narendrabayutama/cp0-ml", "version": args.dataset_version}, "installation_strategy": "native Kaggle Python; pip --target <temporary-dir> --only-binary=:all: --no-cache-dir --no-deps -r requirements-isolated.txt; preserve native torch/CUDA", "execution_identity": "cp0-v4-authorized-not-submitted", "runner": {"path": "ml/qwen_smoke.py", "sha256": hashes["qwen_smoke.py"]}, "requirements": {"path": "ml/requirements-isolated.txt", "sha256": hashes["requirements-isolated.txt"]}}
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    if args.package:
        args.package.mkdir(parents=True, exist_ok=True)
        for name, path in FILES.items():
            shutil.copy2(path, args.package / ("cp0_qwen_smoke.ipynb" if name == "notebook.ipynb" else path.name))
        shutil.copy2(args.manifest, args.package / "deployment-manifest.json")

if __name__ == "__main__":
    main()

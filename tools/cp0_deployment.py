"""Build and verify the external CP0 Kaggle deployment manifest."""
import argparse
import hashlib
import json
import shutil
from pathlib import Path

FILES = {"notebook.ipynb": Path("notebooks/cp0_qwen_smoke.ipynb"), "qwen_smoke.py": Path("ml/qwen_smoke.py"), "requirements-isolated.txt": Path("ml/requirements-isolated.txt"), "cp0_dependency_guard.py": Path("ml/cp0_dependency_guard.py")}

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--manifest", type=Path, required=True)
    p.add_argument("--verify", action="store_true")
    p.add_argument("--package", type=Path)
    args = p.parse_args()
    hashes = {name: digest(path) for name, path in FILES.items()}
    if args.verify:
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        if data.get("approved_sources") != hashes or data.get("dataset", {}).get("id") != "narendrabayutama/cp0-ml":
            raise SystemExit("deployment manifest does not match checkout")
        if data.get("dataset", {}).get("version") != 1 or not data.get("execution_identity"):
            raise SystemExit("manifest lacks immutable dataset version or execution identity")
        return
    data = {"schema": "cp0-deployment/v1", "commit_sha": "WORKTREE", "approved_sources": hashes, "dataset": {"id": "narendrabayutama/cp0-ml", "version": 1}, "installation_strategy": "native Kaggle Python; pip --target <temporary-dir> --only-binary=:all: --no-cache-dir --no-deps -r requirements-isolated.txt; preserve native torch/CUDA", "execution_identity": "cp0-v4-authorized-not-submitted", "runner": {"path": "ml/qwen_smoke.py", "sha256": hashes["qwen_smoke.py"]}, "requirements": {"path": "ml/requirements-isolated.txt", "sha256": hashes["requirements-isolated.txt"]}}
    args.manifest.parent.mkdir(parents=True, exist_ok=True)
    args.manifest.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    if args.package:
        args.package.mkdir(parents=True, exist_ok=True)
        for name, path in FILES.items():
            shutil.copy2(path, args.package / ("cp0_qwen_smoke.ipynb" if name == "notebook.ipynb" else path.name))
        shutil.copy2(args.manifest, args.package / "deployment-manifest.json")

if __name__ == "__main__":
    main()

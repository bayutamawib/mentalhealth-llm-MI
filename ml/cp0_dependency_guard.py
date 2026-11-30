"""CP0 dependency isolation and native PyTorch shadowing guards."""

from importlib import import_module
from importlib.metadata import version
from pathlib import Path
import sys
from hashlib import sha256

PINNED_PACKAGES = {"transformers": "4.49.0", "tokenizers": "0.21.1", "accelerate": "1.4.0", "huggingface-hub": "0.29.3", "safetensors": "0.5.3"}
IMPORT_NAMES = {"transformers": "transformers", "tokenizers": "tokenizers", "accelerate": "accelerate", "huggingface-hub": "huggingface_hub", "safetensors": "safetensors"}


def file_sha256(path: Path) -> str:
    return sha256(path.read_bytes()).hexdigest()


def verify_source_fingerprints(expected: dict, actual: dict) -> dict:
    """Fail closed when any approved deployment source fingerprint differs."""
    missing = sorted(set(expected) - set(actual))
    mismatched = sorted(name for name in expected if actual.get(name) != expected[name])
    if missing or mismatched:
        raise RuntimeError(f"Approved source fingerprint mismatch: missing={missing}, mismatched={mismatched}")
    return {"expected": dict(expected), "actual": dict(actual)}


def verify_observed_fingerprints(expected: dict, observed: dict) -> dict:
    """Verify measurements obtained from files; never manufacture observations."""
    if not observed or observed == expected:
        raise RuntimeError("observed fingerprints must be independently measured")
    return verify_source_fingerprints(expected, observed)


def verify_execution_binding(manifest: dict, evidence: dict) -> None:
    """Reject stale output unless it identifies the exact remote notebook/package."""
    required = ("execution_id", "remote_notebook_version", "downloaded_outputs_sha256")
    missing = [key for key in required if not evidence.get(key)]
    if missing:
        raise RuntimeError(f"incomplete execution binding: missing={missing}")
    if evidence.get("source_commit_sha") != manifest.get("source_commit_sha"):
        raise RuntimeError("execution source commit mismatch")
    if evidence.get("manifest_sha256") != manifest.get("manifest_sha256"):
        raise RuntimeError("execution manifest mismatch")


def torch_provenance(torch_module):
    return {"version": str(torch_module.__version__), "import_path": str(Path(torch_module.__file__).resolve()), "cuda_version": torch_module.version.cuda, "cuda_available": bool(torch_module.cuda.is_available())}


def validate_target_directory(target: Path, native_torch_path: str) -> None:
    """Reject target contents that could install or shadow native torch."""
    target = target.resolve()
    if not target.is_dir():
        raise RuntimeError(f"Dependency target does not exist: {target}")
    for item in target.iterdir():
        name = item.name.lower()
        if name == "torch" or name.startswith("torch-") or item.suffix == ".pth":
            raise RuntimeError(f"Target contains forbidden shadowing artifact: {item}")
    if str(Path(native_torch_path).resolve()).startswith(str(target) + "/"):
        raise RuntimeError("Native torch unexpectedly resolves inside dependency target")


def validate_imports(target: Path, native_torch):
    """Verify pinned imports resolve from target while torch remains native."""
    validate_target_directory(target, native_torch.__file__)
    expected_prefix = str(target.resolve()) + "/"
    imports = {}
    for distribution, module_name in IMPORT_NAMES.items():
        actual_version = version(distribution)
        if actual_version != PINNED_PACKAGES[distribution]:
            raise RuntimeError(f"Unexpected {distribution} version: {actual_version}")
        module = import_module(module_name)
        path = str(Path(module.__file__).resolve())
        if not path.startswith(expected_prefix):
            raise RuntimeError(f"{module_name} is shadowed outside target: {path}")
        imports[module_name] = path
    return {"packages": dict(PINNED_PACKAGES), "imports": imports, "torch": torch_provenance(native_torch), "python": sys.version}

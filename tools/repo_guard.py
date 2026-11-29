"""Scan the Git index for prohibited files and recognizable credentials."""
from pathlib import PurePosixPath
import re
import subprocess
import sys

LOCAL_DIRS = {"data", "models", "runs", "artifacts", "checkpoints", "vectors"}
BLOCKED_SUFFIXES = {
    ".safetensors", ".gguf", ".ggml", ".pt", ".pth", ".ckpt", ".bin",
    ".onnx", ".h5", ".npy", ".npz", ".pkl", ".pickle", ".pem", ".key",
    ".p12", ".pfx",
}
MAX_BYTES = 5 * 1024 * 1024
SECRET = re.compile(
    rb"-----BEGIN (?:[A-Z0-9 ]+ )?PRIVATE KEY-----|"
    rb"\b(?:hf_[A-Za-z0-9]{20,}|(?:gh[pousr]_|github_pat_)[A-Za-z0-9_]{20,}|"
    rb"sk-(?:proj-)?[A-Za-z0-9_-]{20,}|(?:AKIA|ASIA)[A-Z0-9]{16})\b"
)
LFS_HEADER = b"version https://git-lfs.github.com/spec/v1"


def check_blob(path, content):
    if len(content) > MAX_BYTES:
        return "exceeds the 5 MiB source-file limit"
    if content.startswith(LFS_HEADER):
        return "Git LFS pointer to an external artifact"
    if SECRET.search(content):
        return "possible credential"
    return None


def check_path(path):
    name = path.name.lower()
    if path.parts[0].lower() in LOCAL_DIRS:
        return "local artifact directory"
    if name.startswith(".env") and name != ".env.example":
        return "local environment file"
    if path.suffix.lower() in BLOCKED_SUFFIXES:
        return "model, vector, or credential file type"
    return None


def git(*args):
    return subprocess.check_output(["git", *args])


def main():
    failed = False
    for entry in git("ls-files", "--stage", "-z").split(b"\0"):
        if not entry:
            continue
        metadata, name = entry.split(b"\t", 1)
        mode, oid, stage = metadata.decode("ascii").split()
        path = PurePosixPath(name.decode("utf-8", errors="surrogateescape"))
        reason = check_path(path)
        if stage != "0":
            reason = "unmerged index entry"
        elif mode == "160000":
            reason = "submodule contents are outside scanner coverage"
        elif reason is None:
            if int(git("cat-file", "-s", oid)) > MAX_BYTES:
                reason = "exceeds the 5 MiB source-file limit"
            else:
                reason = check_blob(path, git("cat-file", "blob", oid))
        if reason:
            print(f"{str(path)!r}: {reason}", file=sys.stderr)
            failed = True
    return int(failed)


if __name__ == "__main__":
    sys.exit(main())

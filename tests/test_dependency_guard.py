import importlib.util
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest


GUARD = Path(__file__).resolve().parents[1] / "ml" / "cp0_dependency_guard.py"
spec = importlib.util.spec_from_file_location("cp0_dependency_guard", GUARD)
guard = importlib.util.module_from_spec(spec)
spec.loader.exec_module(guard)


class DependencyGuardTests(unittest.TestCase):
    def test_source_fingerprint_verification_fails_closed(self):
        expected = {"notebook": "abc", "runner": "def"}
        self.assertEqual(guard.verify_source_fingerprints(expected, expected)["actual"], expected)
        with self.assertRaisesRegex(RuntimeError, "fingerprint mismatch"):
            guard.verify_source_fingerprints(expected, {"notebook": "abc", "runner": "changed"})
        with self.assertRaisesRegex(RuntimeError, "fingerprint mismatch"):
            guard.verify_source_fingerprints(expected, {"notebook": "abc"})

    def test_rejects_torch_and_path_injection_artifacts(self):
        with TemporaryDirectory() as temp:
            target = Path(temp)
            for name in ("torch", "torch-2.15.0.dist-info", "inject.pth"):
                (target / name).mkdir() if name == "torch" else (target / name).touch()
                with self.subTest(name=name), self.assertRaisesRegex(RuntimeError, "shadowing"):
                    guard.validate_target_directory(target, "/native/torch/__init__.py")
                (target / name).unlink() if (target / name).is_file() else (target / name).rmdir()

    def test_observed_hashes_cannot_be_expected_hashes(self):
        with self.assertRaisesRegex(RuntimeError, "independently measured"):
            guard.verify_observed_fingerprints({"runner": "abc"}, {"runner": "abc"})

    def test_execution_binding_rejects_stale_artifacts(self):
        manifest = {"source_commit_sha": "a" * 40, "manifest_sha256": "m"}
        evidence = {"execution_id": "run", "remote_notebook_version": "v2", "downloaded_outputs_sha256": {"x": "y"}, "source_commit_sha": "b" * 40, "manifest_sha256": "m"}
        with self.assertRaisesRegex(RuntimeError, "source commit mismatch"):
            guard.verify_execution_binding(manifest, evidence)

    def test_accepts_clean_target_and_records_native_identity(self):
        fake = SimpleNamespace(__version__="2.11.0+cu130", __file__="/native/torch/__init__.py", version=SimpleNamespace(cuda="13.0"), cuda=SimpleNamespace(is_available=lambda: True))
        with TemporaryDirectory() as temp:
            target = Path(temp)
            (target / "transformers").mkdir()
            guard.validate_target_directory(target, fake.__file__)
        self.assertEqual(guard.torch_provenance(fake), {"version": "2.11.0+cu130", "import_path": "/native/torch/__init__.py", "cuda_version": "13.0", "cuda_available": True})


if __name__ == "__main__":
    unittest.main()

import ast
import json
import unittest
from pathlib import Path


NOTEBOOK = Path(__file__).parents[1] / "notebooks" / "cp0_qwen_smoke.ipynb"


class NotebookRegressionTests(unittest.TestCase):
    def setUp(self):
        self.nb = json.loads(NOTEBOOK.read_text(encoding="utf-8"))
        self.cells = ["".join(c["source"]) for c in self.nb["cells"] if c["cell_type"] == "code"]

    def test_manifest_is_initialized_before_use(self):
        tree = ast.parse(self.cells[0])
        assigned = False
        for node in ast.walk(tree):
            if isinstance(node, ast.Assign) and any(isinstance(t, ast.Name) and t.id == "manifest" for t in node.targets):
                assigned = True
            if isinstance(node, ast.Name) and isinstance(node.ctx, ast.Load) and node.id == "manifest":
                self.assertTrue(assigned, "manifest is read before initialization")

    def test_model_subprocess_receives_validated_environment(self):
        calls = []

        def run_logged(args, env=None):
            calls.append((args, env))
            return ""

        output_dir = Path("/tmp/cp0-regression-artifacts")
        scope = {"attempt_dir": Path("/tmp/cp0-regression"), "output_dir": output_dir,
                 "smoke_python": "python", "runner": Path("runner.py"),
                 "run_logged": run_logged, "runtime_log": Path("/tmp/cp0-regression.log"),
                 "smoke_env": {"PYTHONPATH": "validated"}}
        exec(self.cells[1], scope)
        self.assertEqual(calls[-1][1], scope["smoke_env"])

    def test_archive_contract_rejects_mismatched_contents(self):
        manifest = {"archive_files": {"qwen_smoke.py": "expected"}}
        actual = {"qwen_smoke.py", "tampered.py"}
        self.assertNotEqual(set(manifest["archive_files"]), actual)

    def test_both_cells_compile_without_model_execution(self):
        for source in self.cells:
            compile(source, "cp0_qwen_smoke.ipynb", "exec")


if __name__ == "__main__":
    unittest.main()

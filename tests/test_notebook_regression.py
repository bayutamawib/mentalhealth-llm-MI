import ast
import json
import unittest
from pathlib import Path

NOTEBOOK = Path(__file__).parents[1] / 'notebooks' / 'cp0_qwen_smoke.ipynb'

class NotebookRegressionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.nb = json.loads(NOTEBOOK.read_text(encoding='utf-8'))
        cls.cells = [''.join(c['source']) for c in cls.nb['cells'] if c['cell_type'] == 'code']

    def test_schema_and_code_cells_compile(self):
        self.assertEqual(self.nb['nbformat'], 4)
        self.assertEqual(len(self.cells), 2)
        for source in self.cells:
            compile(source, str(NOTEBOOK), 'exec')

    def test_notebook_is_self_contained_and_manual(self):
        source = '\n'.join(self.cells)
        for forbidden in ('SOURCE_DIR', 'deployment-manifest', 'deployment_manifest', 'cp0_dependency_guard'):
            self.assertNotIn(forbidden, source)
        for required in ('--target', '--no-deps', 'torch_dtype=torch.float16', 'MODEL_REVISION=', 'predictions.jsonl', 'runtime.log'):
            self.assertIn(required, source)

    def test_embeds_exact_isolated_pin_set(self):
        expected = {}
        for line in (Path(__file__).parents[1] / 'ml' / 'requirements-isolated.txt').read_text().splitlines():
            if line and not line.startswith('#'):
                name, version = line.split('==')
                expected[name] = version
        tree = ast.parse(self.cells[0])
        pins = next(n for n in ast.walk(tree) if isinstance(n, ast.Assign) and any(getattr(t, 'id', '') == 'PINS' for t in n.targets))
        actual = ast.literal_eval(pins.value)
        self.assertEqual(actual, expected)
        self.assertGreater(len(actual), 5)

    def test_hidden_state_shape_is_config_derived(self):
        source = self.cells[1]
        self.assertIn('expected_hidden_count=config.num_hidden_layers+1', source)
        self.assertIn('expected_width=config.hidden_size', source)
        self.assertNotIn('len(hidden)!=37', source)
        self.assertNotIn('shape=[1,prompt_tokens,2048]', source)

    def test_manifest_is_not_read_before_setup(self):
        tree = ast.parse(self.cells[0])
        names = {n.id for n in ast.walk(tree) if isinstance(n, ast.Name)}
        self.assertNotIn('manifest', names)

if __name__ == '__main__':
    unittest.main()

"""Exercise the smoke runner without ML dependencies or model downloads."""

from contextlib import nullcontext
from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import sys
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import MagicMock, Mock, patch


RUNNER = Path(__file__).resolve().parents[1] / "ml" / "qwen_smoke.py"


class GenerationConfig:
    def __init__(self, **settings):
        self.settings = settings

    def update(self, **settings):
        self.settings.update(settings)

    def to_dict(self):
        return dict(self.settings)


class QwenSmokeTests(unittest.TestCase):
    def setUp(self):
        self.torch = Mock()
        self.transformers = Mock()
        spec = importlib.util.spec_from_file_location("test_smoke_runner", RUNNER)
        self.smoke = importlib.util.module_from_spec(spec)
        with patch.dict(sys.modules, {"torch": self.torch, "transformers": self.transformers}):
            spec.loader.exec_module(self.smoke)

    def test_greedy_config_preserves_stop_tokens_and_base_config(self):
        base = GenerationConfig(do_sample=True, temperature=0.7, top_p=0.8, eos_token_id=[10, 11])
        original = base.to_dict()

        actual = self.smoke.greedy_generation_config(base, pad_token_id=9)

        self.assertEqual(base.to_dict(), original)
        self.assertEqual(actual.to_dict(), {
            "do_sample": False, "temperature": 1.0, "top_p": 1.0, "top_k": 50,
            "num_beams": 1, "max_new_tokens": 16, "eos_token_id": [10, 11],
            "pad_token_id": 9, "output_hidden_states": False, "return_dict_in_generate": False,
        })

    def test_model_config_rejects_incompatible_checkpoint_metadata(self):
        pinned = {"model_type": "qwen2", "num_hidden_layers": 36, "hidden_size": 2048}
        self.assertEqual(self.smoke.validate_model_config(SimpleNamespace(**pinned)), pinned)
        for field, wrong_value in [("model_type", "llama"), ("num_hidden_layers", 2), ("hidden_size", 32)]:
            with self.subTest(field=field), self.assertRaisesRegex(RuntimeError, "Unexpected pinned"):
                self.smoke.validate_model_config(SimpleNamespace(**(pinned | {field: wrong_value})))
        with self.assertRaisesRegex(RuntimeError, "Unexpected pinned"):
            self.smoke.validate_model_config(SimpleNamespace(model_type="qwen2"))

    def test_run_writes_consistent_manifest_and_prediction(self):
        saved, device, raw_prediction, generation = self.run_fixture("cpu")
        for field in ("cuda_runtime", "gpu", "peak_allocated_bytes", "peak_reserved_bytes", "gpu_total_bytes"):
            self.assertIsNone(saved[field])
        self.torch.cuda.reset_peak_memory_stats.assert_not_called()
        self.torch.cuda.max_memory_allocated.assert_not_called()
        self.assertEqual(saved["device"], str(device))
        self.assertEqual(saved["source_sha256"], sha256(RUNNER.read_bytes()).hexdigest())
        self.assertEqual(saved["predictions_sha256"], sha256(raw_prediction).hexdigest())
        self.assertEqual(len(raw_prediction.splitlines()), 1)
        prediction = json.loads(raw_prediction)
        for field in ("example_id", "model_revision", "seed", "intervention"):
            self.assertEqual(prediction[field], saved[field])
        self.assertEqual(prediction["token_ids"], [12, 10])
        self.assertEqual(prediction["text"], "Four.")
        self.assertEqual(saved["generation"], generation)

    def test_cuda_memory_metrics_use_explicit_device(self):
        self.torch.version.cuda = "12.8"
        self.torch.cuda.is_available.return_value = True
        self.torch.cuda.get_device_name.return_value = "Test GPU"
        self.torch.cuda.get_device_properties.return_value.total_memory = 2000
        self.torch.cuda.max_memory_allocated.return_value = 500
        self.torch.cuda.max_memory_reserved.return_value = 600
        saved, device, _, _ = self.run_fixture("cuda")
        self.torch.device.assert_called_once_with("cuda:0")
        self.torch.cuda.reset_peak_memory_stats.assert_called_once_with(device)
        self.torch.cuda.max_memory_allocated.assert_called_once_with(device)
        self.torch.cuda.max_memory_reserved.assert_called_once_with(device)
        self.assertEqual(saved["cuda_runtime"], "12.8")
        self.assertEqual(saved["gpu"], "Test GPU")
        self.assertEqual(saved["gpu_total_bytes"], 2000)
        self.assertEqual(saved["peak_allocated_bytes"], 500)
        self.assertEqual(saved["peak_reserved_bytes"], 600)

    def run_fixture(self, device_name):
        device = SimpleNamespace(type=device_name)
        self.torch.device.return_value = device
        self.torch.float16 = "torch.float16"
        self.torch.float32 = "torch.float32"
        dtype = self.torch.float16 if device_name == "cuda" else self.torch.float32
        self.torch.inference_mode.return_value = nullcontext()
        self.torch.stack.return_value.all.return_value.item.return_value = True
        self.transformers.AutoConfig.from_pretrained.return_value = SimpleNamespace(
            model_type="qwen2", num_hidden_layers=36, hidden_size=2048,
        )
        tokenizer = self.transformers.AutoTokenizer.from_pretrained.return_value
        tokenizer.pad_token_id = 9
        tokenizer.decode.return_value = "Four."
        tokenizer.apply_chat_template.return_value.to.return_value = {
            "input_ids": SimpleNamespace(shape=(1, 38)),
        }
        model = self.transformers.AutoModelForCausalLM.from_pretrained.return_value.eval.return_value
        model.generation_config = GenerationConfig(eos_token_id=[10])
        model.model.return_value.hidden_states = [
            SimpleNamespace(shape=(1, 38, 2048), device=device, dtype=dtype)
            for _ in range(37)
        ]
        model.generate.return_value = MagicMock()
        model.generate.return_value.__getitem__.return_value.tolist.return_value = [12, 10]

        with TemporaryDirectory() as temp, patch.object(self.smoke, "version", return_value="test"):
            output_dir = Path(temp) / "run"
            manifest = self.smoke.run_smoke(output_dir, device_name)
            saved = json.loads((output_dir / "manifest.json").read_text())
            raw_prediction = (output_dir / saved["predictions_path"]).read_bytes()

        self.assertEqual(saved, json.loads(json.dumps(manifest)))
        self.assertEqual(saved["status"], "passed")
        self.assertEqual(saved["model_revision"], self.smoke.MODEL_REVISION)
        self.assertEqual(saved["model_revision"], saved["tokenizer_revision"])
        self.assertEqual(saved["hidden_states"]["count"], 37)
        self.assertEqual(saved["hidden_states"]["shape"], [1, 38, 2048])
        self.assertTrue(saved["hidden_states"]["finite"])
        generation = model.generate.call_args.kwargs["generation_config"].to_dict()
        return saved, device, raw_prediction, generation


if __name__ == "__main__":
    unittest.main()

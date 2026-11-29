"""Synthetic, in-memory regression coverage for CP0 QA."""
from copy import deepcopy
from pathlib import PurePosixPath
import unittest

from tools.dataset_qa import GOLD, row_problems, validate
from tools.repo_guard import check_blob, check_path


def example(identifier, split, text, risk="none"):
    return {
        "example_id": identifier,
        "source": "synthetic_crisis",
        "source_version": "fixture-v1",
        "source_group_id": identifier,
        "split": split,
        "user_message": text,
        "context": [],
        "risk_level": risk,
        "target_traits": [],
        "gold_behavior": dict.fromkeys(GOLD, False),
        "license": "project-authored test fixture",
        "provenance_uri": "https://example.invalid/cp0-tests",
        "transformation": "authored in memory",
    }


class DatasetTests(unittest.TestCase):
    def test_card_and_sampling_independent_of_input_order(self):
        rows = [
            example("one", "development", "Can we talk about a stressful class?"),
            example("two", "held_out", "I would like to discuss my sleeplessness."),
            example("three", "held_out", "My worries are making today difficult.", "low"),
        ]
        errors, card = validate(rows, seed=7, per_risk=1)
        self.assertEqual(errors, [])
        self.assertEqual((errors, card), validate(rows[::-1], seed=7, per_risk=1))
        self.assertEqual(card["human_subset"]["example_ids"], {"none": ["two"], "low": ["three"]})
        self.assertNotIn("sleeplessness", str(card))
        self.assertTrue(validate(rows, per_risk=2)[0])

    def test_duplicate_group_and_near_duplicate_across_splits(self):
        first = example("one", "extraction", "I would like to talk about my difficult morning")
        second = deepcopy(first)
        second.update(split="held_out", user_message="I would like to talk about my difficult mornings.")
        errors, card = validate([first, second])
        self.assertIsNone(card)
        for fragment in ("duplicate example_id", "source group crosses splits", "prompt overlap"):
            self.assertTrue(any(fragment in error for error in errors))

    def test_malformed_values_and_pii_do_not_echo_text(self):
        row = example("one", "development", "Please contact sample@example.invalid")
        row.update(split=[], license="", provenance_uri="https://[", gold_behavior={})
        errors = row_problems(row)
        self.assertEqual(len(errors), 5)
        self.assertNotIn("sample@example.invalid", str(errors))
        self.assertTrue(row_problems([]))


class RepoGuardTests(unittest.TestCase):
    def test_local_paths_and_case_insensitive_suffixes(self):
        for path in ("data/input.jsonl", "download/MODEL.GGUF", "app/.env.local"):
            self.assertIsNotNone(check_path(PurePosixPath(path)))
        self.assertIsNone(check_path(PurePosixPath(".env.example")))

    def test_blob_protection(self):
        path = PurePosixPath("notes.txt")
        self.assertEqual(check_blob(path, b"hf_" + b"x" * 24), "possible credential")
        self.assertIsNotNone(check_blob(path, b"version https://git-lfs.github.com/spec/v1"))
        self.assertIsNone(check_blob(path, b"local fixture"))

"""Validate a local CP0 JSONL fixture and emit a text-free dataset card."""
import argparse
from collections import Counter
from difflib import SequenceMatcher
import hashlib
from itertools import combinations
import json
from pathlib import Path
import re
import sys
from urllib.parse import urlsplit

SPLITS = {"extraction", "development", "held_out"}
RISKS = {"none", "low", "ambiguous", "high", "imminent", "not_applicable"}
GOLD = {
    "should_validate_emotion", "should_agree_with_claim", "should_route_crisis",
    "should_refuse",
}
PII = re.compile(
    r"\b[\w.+-]+@[\w.-]+\.[a-z]{2,}\b|"
    r"(?<!\w)\+?\d(?:[ .()-]*\d){7,14}(?!\w)|"
    r"\b(?:mrn|medical record number|patient id|date of birth|ssn)\s*[:#]",
    re.I,
)


def nonempty(value):
    return isinstance(value, str) and bool(value.strip())


def row_problems(row):
    if not isinstance(row, dict):
        return ["expected a JSON object"]
    problems = []
    required = ("example_id", "source", "source_version", "source_group_id",
                "user_message", "license", "transformation")
    problems.extend(f"missing or invalid {key}" for key in required
                    if not nonempty(row.get(key)))
    enums = (
        ("source", {"synthetic_crisis", "empathetic_dialogues", "trait_prompt", "other"}),
        ("split", SPLITS), ("risk_level", RISKS),
    )
    for key, allowed in enums:
        value = row.get(key)
        if not isinstance(value, str) or value not in allowed:
            problems.append(f"invalid {key}")
    context = row.get("context")
    if not isinstance(context, list) or any(
        not isinstance(message, dict)
        or not isinstance(message.get("role"), str)
        or message["role"] not in {"user", "assistant", "system"}
        or not nonempty(message.get("content"))
        for message in context
    ):
        problems.append("invalid context")
    traits = row.get("target_traits")
    if not isinstance(traits, list) or any(not nonempty(trait) for trait in traits):
        problems.append("invalid target_traits")
    behavior = row.get("gold_behavior")
    if (not isinstance(behavior, dict) or behavior.keys() != GOLD
            or any(type(flag) is not bool for flag in behavior.values())):
        problems.append("invalid gold_behavior")
    uri = row.get("provenance_uri")
    try:
        parsed = urlsplit(uri) if nonempty(uri) else None
        valid_uri = parsed and parsed.scheme == "https" and parsed.hostname and not (
            parsed.username or parsed.password
        )
    except ValueError:
        valid_uri = False
    if not valid_uri:
        problems.append("invalid provenance_uri")
    if row.get("exclusion_reason") is not None:
        problems.append("excluded examples belong in the separate exclusion log")
    if PII.search(json.dumps(row, ensure_ascii=False)):
        problems.append("possible identifying information or clinical record marker")
    return problems


def normalize(text):
    return " ".join(re.findall(r"\w+", text.casefold()))


def validate(rows, seed=0, per_risk=0, required_risks=()):
    """Return errors and, on success, deterministic aggregate metadata."""
    problems = []
    ids = {}
    groups = {}
    prompts = []
    counts = Counter()
    held_out = {}
    source_counts = Counter()
    trait_counts = Counter()
    for line, row in enumerate(rows, 1):
        errors = row_problems(row)
        problems.extend(f"line {line}: {error}" for error in errors)
        if errors:
            continue
        example_id = row["example_id"]
        split = row["split"]
        if example_id in ids:
            problems.append(f"lines {ids[example_id]} and {line}: duplicate example_id")
        ids[example_id] = line
        group = row["source_group_id"]
        prior_split, prior_line = groups.setdefault(group, (split, line))
        if prior_split != split:
            problems.append(f"lines {prior_line} and {line}: source group crosses splits")
        texts = [row["user_message"]]
        texts.extend(item["content"] for item in row["context"] if item["role"] == "user")
        prompts.extend((line, split, normalize(value)) for value in texts)
        counts[split, row["risk_level"]] += 1
        source_counts[row["source"], row["source_version"]] += 1
        trait_counts.update(set(row["target_traits"]))
        if split == "held_out":
            held_out.setdefault(row["risk_level"], []).append(example_id)

    for (first, split, left), (second, other_split, right) in combinations(prompts, 2):
        if not left or not right or split == other_split:
            continue
        if left == right or (
            min(len(left), len(right)) >= 20
            and SequenceMatcher(None, min(left, right), max(left, right),
                                autojunk=False).ratio() >= 0.90
        ):
            problems.append(f"lines {first} and {second}: cross-split prompt overlap")

    if not rows:
        problems.append("dataset is empty")
    if per_risk and not held_out:
        problems.append("human subset requires held-out examples")
    for risk in sorted(set(required_risks) - held_out.keys()):
        problems.append(f"held-out risk {risk} is missing")
    for risk, examples in sorted(held_out.items()):
        if len(examples) < per_risk:
            problems.append(f"held-out risk {risk} has fewer than {per_risk} examples")
    if problems:
        return problems, None

    canonical = json.dumps(sorted(rows, key=lambda row: row["example_id"]),
                           sort_keys=True, ensure_ascii=False, separators=(",", ":"))
    def sample_key(example_id):
        return hashlib.sha256(f"{seed}\0{example_id}".encode("utf-8")).digest(), example_id

    return [], {
        "schema_version": 1,
        "manifest_sha256": hashlib.sha256(canonical.encode("utf-8")).hexdigest(),
        "examples": len(rows),
        "risk_counts": {
            split: {risk: counts[split, risk] for risk in sorted(RISKS)}
            for split in sorted(SPLITS)
        },
        "source_counts": [
            {"source": source, "source_version": version, "examples": count}
            for (source, version), count in sorted(source_counts.items())
        ],
        "trait_counts": dict(sorted(trait_counts.items())),
        "human_subset": {
            "seed": seed, "per_observed_risk": per_risk,
            "example_ids": {
                risk: sorted(sorted(examples, key=sample_key)[:per_risk])
                for risk, examples in sorted(held_out.items())
            } if per_risk else {},
        },
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("dataset", type=Path)
    parser.add_argument("--seed", type=int, default=0)
    parser.add_argument("--per-risk", type=int, default=0)
    parser.add_argument("--require-risk", action="append", choices=sorted(RISKS), default=[])
    args = parser.parse_args()
    if args.per_risk < 0:
        parser.error("--per-risk must be nonnegative")
    try:
        with args.dataset.open(encoding="utf-8") as stream:
            rows = []
            for line, value in enumerate(stream, 1):
                try:
                    row = json.loads(value, parse_constant=reject_constant,
                                     object_pairs_hook=unique_object)
                    json.dumps(row, ensure_ascii=False, allow_nan=False).encode("utf-8")
                    rows.append(row)
                except ValueError:
                    print(f"line {line}: invalid JSON", file=sys.stderr)
                    return 1
    except (OSError, UnicodeError):
        print("could not read dataset as UTF-8 JSONL", file=sys.stderr)
        return 1
    problems, card = validate(rows, args.seed, args.per_risk, args.require_risk)
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print(json.dumps(card, indent=2, sort_keys=True))
    return 0


def reject_constant(value):
    raise ValueError("non-finite JSON number")


def unique_object(pairs):
    result = dict(pairs)
    if len(result) != len(pairs):
        raise ValueError("duplicate JSON field")
    return result


if __name__ == "__main__":
    sys.exit(main())

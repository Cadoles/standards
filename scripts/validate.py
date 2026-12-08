#!/usr/bin/env python3
"""Validate rule files, profiles and the repository manifest.

Checks schemas, id uniqueness, id prefixes, references to other rules and
to language profiles. Exits non-zero on any error.
"""

import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
RULE_REF = re.compile(r"\b([A-Z]{2,5}-[0-9]{3})\b")


def load_yaml(path: Path):
    with path.open(encoding="utf-8") as f:
        return yaml.safe_load(f)


def validator(name: str) -> Draft202012Validator:
    schema = json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def schema_errors(v: Draft202012Validator, data, label: str) -> list[str]:
    return [
        f"{label}: {'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}"
        for e in sorted(v.iter_errors(data), key=lambda e: list(e.absolute_path))
    ]


def main() -> int:
    errors: list[str] = []
    rules_v = validator("rules.schema.json")
    manifest_v = validator("manifest.schema.json")

    profiles = load_yaml(ROOT / "profiles.yaml")
    languages = set(profiles.get("languages", {}))

    rules: dict[str, tuple[str, dict]] = {}
    prefixes: dict[str, str] = {}
    for path in sorted((ROOT / "rules").glob("*.yaml")):
        label = path.relative_to(ROOT).as_posix()
        data = load_yaml(path)
        found = schema_errors(rules_v, data, label)
        errors += found
        if found:
            continue
        prefix = data["prefix"]
        if prefix in prefixes:
            errors.append(f"{label}: prefix {prefix} already used by {prefixes[prefix]}")
        prefixes[prefix] = label
        for rule in data["rules"]:
            rid = rule["id"]
            if not rid.startswith(prefix + "-"):
                errors.append(f"{label}: {rid} does not use the file prefix {prefix}")
            if rid in rules:
                errors.append(f"{label}: {rid} already defined in {rules[rid][0]}")
            rules[rid] = (label, rule)
            for lang in rule.get("applies_to", {}).get("languages", []):
                if lang not in languages:
                    errors.append(f"{label}: {rid} targets unknown language {lang}")

    texts = [(label, json.dumps(rule)) for label, rule in rules.values()]
    texts += [
        (p.relative_to(ROOT).as_posix(), p.read_text(encoding="utf-8"))
        for p in sorted((ROOT / "docs").glob("*.md"))
    ]
    for label, text in texts:
        for ref in sorted(set(RULE_REF.findall(text)) - set(rules)):
            errors.append(f"{label}: reference to unknown rule {ref}")

    manifest_path = ROOT / ".github" / "cadoles.yml"
    manifest = load_yaml(manifest_path)
    errors += schema_errors(manifest_v, manifest, ".github/cadoles.yml")
    for lang in manifest.get("languages", []):
        if lang not in languages:
            errors.append(f".github/cadoles.yml: unknown language {lang}")
    for exc in manifest.get("exceptions", []):
        if exc["rule"] not in rules:
            errors.append(f".github/cadoles.yml: exception for unknown rule {exc['rule']}")

    for e in errors:
        print(f"error: {e}", file=sys.stderr)

    by_status: dict[str, int] = {}
    for _, rule in rules.values():
        by_status[rule["status"]] = by_status.get(rule["status"], 0) + 1
    summary = ", ".join(f"{n} {s}" for s, n in sorted(by_status.items()))
    print(f"{len(rules)} rules in {len(prefixes)} domains ({summary}), {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())

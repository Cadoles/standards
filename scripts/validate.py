#!/usr/bin/env python3
"""Validate rule files, profiles and the repository manifest.

Checks schemas, id uniqueness, id prefixes, references to other rules and
to language profiles. Exits non-zero on any error.
"""

import datetime
import json
import re
import sys
from pathlib import Path

import yaml
from jsonschema import Draft202012Validator, FormatChecker

ROOT = Path(__file__).resolve().parent.parent
RULE_REF = re.compile(r"\b([A-Z]{2,5}-[0-9]{3})\b")
MAX_DEFERRAL_DAYS = 366


class Loader(yaml.SafeLoader):
    """Keeps dates as strings, as YAML 1.2 and the JSON Schemas expect."""


Loader.yaml_implicit_resolvers = {
    key: [(tag, regexp) for tag, regexp in resolvers if tag != "tag:yaml.org,2002:timestamp"]
    for key, resolvers in yaml.SafeLoader.yaml_implicit_resolvers.items()
}


def load_yaml(path: Path):
    with path.open(encoding="utf-8") as f:
        return yaml.load(f, Loader=Loader)


def validator(name: str) -> Draft202012Validator:
    schema = json.loads((ROOT / "schemas" / name).read_text(encoding="utf-8"))
    Draft202012Validator.check_schema(schema)
    return Draft202012Validator(schema, format_checker=FormatChecker())


def schema_errors(v: Draft202012Validator, data, label: str) -> list[str]:
    return [
        f"{label}: {'/'.join(map(str, e.absolute_path)) or '<root>'}: {e.message}"
        for e in sorted(v.iter_errors(data), key=lambda e: list(e.absolute_path))
    ]


def check_date(value: str, label: str) -> list[str]:
    days = (datetime.date.fromisoformat(str(value)) - datetime.date.today()).days
    if days < 0:
        return [f"{label}: {value} is past"]
    if days > MAX_DEFERRAL_DAYS:
        return [f"{label}: {value} is more than 12 months away"]
    return []


def check_manifest(v: Draft202012Validator, manifest: dict, rules: dict, languages: set) -> list[str]:
    label = ".github/cadoles.yml"
    errors = schema_errors(v, manifest, label)
    if errors:
        return errors
    for lang in manifest.get("languages", []):
        if lang not in languages:
            errors.append(f"{label}: unknown language {lang}")
    if "experimental_until" in manifest:
        errors += check_date(manifest["experimental_until"], f"{label}: experimental_until")
    for exc in manifest.get("exceptions", []):
        if exc["rule"] not in rules:
            errors.append(f"{label}: exception for unknown rule {exc['rule']}")
        if "expires" in exc:
            errors += check_date(exc["expires"], f"{label}: exception {exc['rule']} expires")
    return errors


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
    if manifest_path.exists():
        errors += check_manifest(manifest_v, load_yaml(manifest_path) or {}, rules, languages)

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

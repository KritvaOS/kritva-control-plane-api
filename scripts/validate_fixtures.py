#!/usr/bin/env python3
"""Offline validation of the DRAFT contract fixtures (stdlib only).

  validate_fixtures.py [--root DIR]

Schema validation: each fixture in conformance/fixtures/{valid,invalid}/ names its schema in conformance/manifest.json.
A valid fixture must pass its schema and an invalid fixture must fail it. Semantic check: each lifecycle sequence in
conformance/lifecycle.json must be accepted or rejected as stated, using the DRAFT transitions in that file.

This implements only the JSON Schema keywords the draft schemas use: type, required, properties,
additionalProperties, enum, minLength, maxLength, pattern, format date-time (RFC 3339 shape only) and $ref to a sibling schema file. It is
not a general JSON Schema validator. A PASS shows the fixtures agree with the draft schemas and the draft lifecycle.
It does not show the contract is approved, that any service conforms, or that the schemas are complete.
Exit 0 if all expectations hold, 1 if not.
"""
import argparse
import json
import re
import sys
from pathlib import Path

RFC3339 = re.compile(r"^\d{4}-\d{2}-\d{2}[Tt]\d{2}:\d{2}:\d{2}(\.\d+)?([Zz]|[+-]\d{2}:\d{2})$")
TYPES = {"object": dict, "string": str, "boolean": bool, "array": list}


def load_schema(root, ref):
    return json.loads((root / "schemas" / ref.split("#")[0]).read_text(encoding="utf-8"))


def validate(root, schema, value, path="$"):
    errs = []
    if "$ref" in schema:
        return validate(root, load_schema(root, schema["$ref"]), value, path)
    t = schema.get("type")
    if t:
        ok = isinstance(value, TYPES[t]) and not (t != "boolean" and isinstance(value, bool))
        if not ok:
            return [f"{path}: expected {t}"]
    if "enum" in schema and value not in schema["enum"]:
        errs.append(f"{path}: not one of {schema['enum']}")
    if isinstance(value, str):
        if len(value) < schema.get("minLength", 0):
            errs.append(f"{path}: shorter than {schema['minLength']}")
        if len(value) > schema.get("maxLength", len(value)):
            errs.append(f"{path}: longer than {schema['maxLength']}")
        if "pattern" in schema and not re.search(schema["pattern"], value):
            errs.append(f"{path}: does not match {schema['pattern']}")
        if schema.get("format") == "date-time" and not RFC3339.match(value):
            errs.append(f"{path}: not an RFC 3339 date-time")
    if isinstance(value, dict):
        props = schema.get("properties", {})
        for r in schema.get("required", []):
            if r not in value:
                errs.append(f"{path}: missing {r}")
        for k, v in value.items():
            if k in props:
                errs += validate(root, props[k], v, f"{path}.{k}")
            elif schema.get("additionalProperties") is False:
                errs.append(f"{path}: unexpected property {k}")
    return errs


def lifecycle_problems(root):
    spec = json.loads((root / "conformance" / "lifecycle.json").read_text(encoding="utf-8"))
    allowed = {k: set(v) for k, v in spec["transitions"].items()}
    out = []
    for case in spec["cases"]:
        seq = case["states"]
        ok = all(b in allowed.get(a, set()) for a, b in zip(seq, seq[1:]))
        if ok != case["accepted"]:
            out.append(f"lifecycle {case['name']}: expected accepted={case['accepted']}, got {ok}")
    return out


def run(root):
    manifest = json.loads((root / "conformance" / "manifest.json").read_text(encoding="utf-8"))
    problems, count = [], 0
    for item in manifest["fixtures"]:
        f = root / "conformance" / "fixtures" / item["file"]
        errs = validate(root, load_schema(root, item["schema"]), json.loads(f.read_text(encoding="utf-8")))
        count += 1
        if item["expect"] == "valid" and errs:
            problems.append(f"{item['file']}: expected valid, got {errs}")
        if item["expect"] == "invalid" and not errs:
            problems.append(f"{item['file']}: expected invalid, but it passed")
    listed = {i["file"] for i in manifest["fixtures"]}
    on_disk = {str(p.relative_to(root / "conformance" / "fixtures")) for p in (root / "conformance" / "fixtures").rglob("*.json")}
    for extra in sorted(on_disk - listed):
        problems.append(f"{extra}: fixture is not listed in conformance/manifest.json")
    for missing in sorted(listed - on_disk):
        problems.append(f"{missing}: listed but missing")
    problems += lifecycle_problems(root)
    return count, problems


def main(argv=None):
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--root", default=str(Path(__file__).resolve().parents[1]))
    a = ap.parse_args(argv)
    count, problems = run(Path(a.root))
    for p in problems:
        print(f"FAIL {p}")
    print(f"validate_fixtures: {'FAIL' if problems else 'PASS'} ({count} fixtures, {len(problems)} problem(s)); DRAFT, not an approval")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

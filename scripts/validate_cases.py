#!/usr/bin/env python3
"""Dependency-free starter validation; does not certify content or privacy."""
import json
import re
from pathlib import Path
from collections import Counter

root = Path(__file__).resolve().parents[1]
schema = json.loads((root / "cases/schema.json").read_text(encoding="utf-8"))
seen, groups, stats = set(), {}, Counter()
errors = []
def valid(value, spec):
    if isinstance(spec.get("type"),list):
        return any(valid(value, {**spec,"type":t}) for t in spec["type"])
    t=spec.get("type")
    if t=="null": return value is None
    if "enum" in spec and value not in spec["enum"]: return False
    if t=="string":
        return isinstance(value,str) and len(value)>=spec.get("minLength",0) and (not spec.get("pattern") or re.fullmatch(spec["pattern"],value) is not None)
    if t=="integer": return type(value) is int and value>=spec.get("minimum",0)
    if t=="array":
        return isinstance(value,list) and len(value)>=spec.get("minItems",0) and (not spec.get("uniqueItems") or len({json.dumps(x,sort_keys=True) for x in value})==len(value)) and all(valid(x,spec["items"]) for x in value)
    if t=="object":
        return isinstance(value,dict) and set(spec.get("required",[]))<=value.keys() and (spec.get("additionalProperties",True) or set(value)<=set(spec.get("properties",{}))) and all(k not in spec.get("properties",{}) or valid(v,spec["properties"][k]) for k,v in value.items())
    return True
for file in sorted((root/"cases").glob("*.jsonl")):
    for line_no,line in enumerate(file.read_text(encoding="utf-8").splitlines(),1):
        if not line.strip(): continue
        loc = f"{file.name}:{line_no}"
        try: r=json.loads(line)
        except ValueError as e:
            errors.append(f"{loc}: invalid JSON: {e}"); continue
        if not valid(r,schema):
            errors.append(f"{loc}: schema violation"); continue
        if r["id"] in seen: errors.append(f"{loc}: duplicate id {r['id']}")
        seen.add(r["id"])
        if r["contrast_group"]:
            prev=groups.setdefault(r["contrast_group"],r["split"])
            if prev!=r["split"]: errors.append(f"{loc}: contrast group spans splits")
        if r["split"] in {"validation","holdout"} and r["status"]!="reviewed":
            errors.append(f"{loc}: evaluation split requires reviewed status")
        stats[(r["split"],r["status"])]+=1
if not seen: errors.append("No cases found")
if errors:
    raise SystemExit("\n".join(errors))
print(f"OK: {len(seen)} unique cases; {len(groups)} contrast groups")
for (split,status),count in sorted(stats.items()): print(f"{split}/{status}: {count}")
print("Structural validation only; human review and privacy checks remain necessary.")

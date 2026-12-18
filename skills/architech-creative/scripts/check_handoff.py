#!/usr/bin/env python3
"""Check a local ArchiTECH handoff manifest. Never fetches, writes, or publishes."""
import argparse
import hashlib
import json
import re
from pathlib import Path, PurePosixPath

STATUSES = {"pass", "fail", "not-verified", "not-applicable"}
RIGHTS = {"cleared-for-scope", "review-only", "unknown"}

def nonempty(value):
    return isinstance(value, str) and bool(value.strip())

def check(root, data, gate=False):
    problems = []
    if not isinstance(data, dict) or data.get("schema") != "architech-handoff-1":
        return ["expected an architech-handoff-1 manifest"]
    for key in ("project", "revision", "intended_use"):
        if not nonempty(data.get(key)):
            problems.append(f"missing {key}")
    artifacts = data.get("artifacts")
    checks = data.get("checks")
    if not isinstance(artifacts, list) or not artifacts:
        problems.append("artifacts must be a non-empty list")
        artifacts = []
    if not isinstance(checks, list) or not checks:
        problems.append("checks must be a non-empty list")
        checks = []
    ids, paths = set(), set()
    for n, item in enumerate(artifacts, 1):
        label = f"artifact {n}"
        if not isinstance(item, dict):
            problems.append(f"{label}: expected object")
            continue
        identifier = item.get("id")
        if not nonempty(identifier) or identifier in ids:
            problems.append(f"{label}: missing or duplicate ID")
        else:
            ids.add(identifier)
        for field in ("source_revision", "role", "provenance"):
            if not nonempty(item.get(field)):
                problems.append(f"{label}: missing {field}")
        rights = item.get("rights")
        if not isinstance(rights, str) or rights not in RIGHTS:
            problems.append(f"{label}: invalid rights status")
        elif gate and rights != "cleared-for-scope":
            problems.append(f"{label}: rights not cleared for intended use")
        raw = item.get("path")
        digest = item.get("sha256")
        if not isinstance(digest, str) or not re.fullmatch("[a-f0-9]{64}", digest):
            problems.append(f"{label}: invalid sha256")
            continue
        if not nonempty(raw) or any(c in raw for c in ("\\", ":", "\x00")) or any(p in ("", ".", "..") for p in raw.split("/")):
            problems.append(f"{label}: path must name a relative payload file")
            continue
        if raw in paths:
            problems.append(f"{label}: duplicate payload path")
            continue
        paths.add(raw)
        p = root
        for part in PurePosixPath(raw).parts:
            p = p / part
            if p.is_symlink():
                break
        if p.is_symlink() or not p.is_file() or not p.resolve().is_relative_to(root):
            problems.append(f"{label}: missing, non-regular or linked payload")
            continue
        try:
            h = hashlib.sha256()
            with p.open("rb") as fp:
                for chunk in iter(lambda: fp.read(1024 * 1024), b""):
                    h.update(chunk)
            if h.hexdigest() != digest:
                problems.append(f"{label}: checksum mismatch")
        except OSError:
            problems.append(f"{label}: unreadable payload")
    names = set()
    required = 0
    for n, item in enumerate(checks, 1):
        label = f"check {n}"
        if not isinstance(item, dict):
            problems.append(f"{label}: expected object")
            continue
        name, status = item.get("name"), item.get("status")
        if not nonempty(name) or name in names:
            problems.append(f"{label}: missing or duplicate name")
        else:
            names.add(name)
        if not isinstance(status, str) or status not in STATUSES:
            problems.append(f"{label}: invalid status")
        if not nonempty(item.get("evidence")) or not isinstance(item.get("required"), bool):
            problems.append(f"{label}: provide evidence and a required boolean")
        if item.get("required") is True:
            required += 1
            if gate and status != "pass":
                problems.append(f"{label}: required check is not passed")
    if gate and not required:
        problems.append("QA gate needs at least one required check")
    return problems

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("root", type=Path, help="local folder containing the declared payload")
    parser.add_argument("manifest", type=Path, help="manifest JSON file")
    parser.add_argument("--qa-gate", action="store_true", help="also check declared rights and required recorded checks; never grants release permission")
    args = parser.parse_args()
    try:
        root = args.root.resolve(strict=True)
        if not root.is_dir():
            raise ValueError("root is not a folder")
        data = json.loads(args.manifest.read_text(encoding="utf-8"))
        problems = check(root, data, args.qa_gate)
    except (OSError, UnicodeError, ValueError) as exc:
        print(f"FAIL: {exc}")
        return 1
    for problem in problems:
        print(f"FAIL: {problem}")
    if problems:
        return 1
    print("PASS: declared payload and records verified" + ("; QA records meet the declared gate" if args.qa_gate else "") + ". No release authorization inferred.")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())

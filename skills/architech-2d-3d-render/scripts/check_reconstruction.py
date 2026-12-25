#!/usr/bin/env python3
"""Check explicitly supplied reconstruction dimensions; does not infer geometry."""
import argparse
import json
import math
from pathlib import Path

SCALE = {"mm": 1, "cm": 10, "m": 1000}


def positive(value, label):
    if isinstance(value, bool) or not isinstance(value, (float, int)):
        raise ValueError(f"{label} must be a positive finite number")
    try:
        valid = math.isfinite(value) and value > 0
    except OverflowError:
        valid = False
    if not valid:
        raise ValueError(f"{label} must be a positive finite number")
    return value


def check(data):
    if not isinstance(data, dict):
        raise ValueError("ledger must be an object")
    units = data.get("units")
    if not isinstance(units, str) or units not in SCALE:
        raise ValueError("units must be mm, cm or m")
    tolerance = positive(data.get("tolerance_mm"), "tolerance_mm")
    rows = data.get("dimensions")
    if not isinstance(rows, list) or not rows:
        raise ValueError("dimensions must be a nonempty list")
    ids, sources, errors, uncertainties = set(), set(), [], []
    for row in rows:
        if not isinstance(row, dict):
            raise ValueError("dimension must be an object")
        ident, status, role = row.get("id"), row.get("status"), row.get("role")
        if not isinstance(ident, str) or not ident.strip() or ident in ids:
            raise ValueError("dimension IDs must be unique nonempty strings")
        ids.add(ident)
        if status not in ("measured", "inferred", "unseen") or role not in ("anchor", "holdout", "context"):
            raise ValueError(f"{ident}: unknown status or role")
        source = row.get("source")
        if not isinstance(source, str) or not source.strip():
            raise ValueError(f"{ident}: source or explicit assumption required")
        if status != "measured":
            if role != "context":
                raise ValueError(f"{ident}: only measured rows may calibrate or validate")
            uncertainties.append(ident)
            continue
        reference = positive(row.get("reference"), f"{ident} reference")
        model = positive(row.get("model"), f"{ident} model")
        if role in ("anchor", "holdout"):
            if source.strip() in sources:
                raise ValueError(f"{ident}: repeated measurement source; use distinct evidence IDs")
            sources.add(source.strip())
        error = abs(model - reference) * SCALE[units]
        if not math.isfinite(error):
            raise ValueError(f"{ident}: converted error not finite")
        errors.append((ident, role, error))
    roles = {role for _, role, _ in errors}
    ok = {"anchor", "holdout"} <= roles and all(
        error <= tolerance for _, role, error in errors if role in ("anchor", "holdout")
    )
    return ok, errors, uncertainties


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("ledger", type=Path)
    args = parser.parse_args()
    try:
        ok, errors, uncertainties = check(json.loads(args.ledger.read_text(encoding="utf-8")))
    except (OSError, ValueError, OverflowError) as exc:
        parser.exit(2, f"Invalid ledger: {exc}\n")
    for ident, role, error in errors:
        print(f"{ident} ({role}): {error:.6g} mm absolute error")
    print("Unresolved:", ", ".join(uncertainties) or "none listed")
    print("PASS" if ok else "HOLD", "numeric ledger only; verify independent measurements, geometry and source fidelity separately.")
    return 0 if ok else 1


if __name__ == "__main__":
    raise SystemExit(main())

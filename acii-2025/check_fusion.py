"""Recompute each stored turn in memory without invoking a provider or overwriting data."""
import json
import math
import contextlib
import io
from collections import Counter
from fuse_ensemble import INPUT_PATH, OUTPUT_PATH, fuse_record

source = json.loads(INPUT_PATH.read_text())
saved = json.loads(OUTPUT_PATH.read_text())
if len(source) != len(saved) or not source:
    raise ValueError("Unexpected input and output lengths")
errors = Counter()
for row, (turn, result) in enumerate(zip(source, saved), 1):
    for field in ("role", "timestamp", "user_id"):
        if turn[field] != result[field]:
            raise ValueError(f"Alignment mismatch at row {row}")
    expected = result["ensemble_analysis"]
    with contextlib.redirect_stdout(io.StringIO()):
        current = fuse_record(turn)["ensemble_analysis"]
    for key, value in current.items():
        reference = expected[key]
        if value == reference:
            continue
        if isinstance(value, (float, int)) and isinstance(reference, (float, int)):
            if math.isclose(value, reference, rel_tol=1e-9, abs_tol=1e-9):
                continue
        errors[key] += 1
        print(f"Row {row}: {key} differs")
print(f"{len(source):,} turns compared in file order. Field mismatches: {dict(errors)}")
if errors:
    raise SystemExit(1)

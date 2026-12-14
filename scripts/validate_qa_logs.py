"""Validate QA evaluation CSV and transcript JSON logs for schema, timestamps, and score bounds."""

from __future__ import annotations

import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
CSV_PATH = ROOT / "samples" / "01-video-evaluation-log.csv"
JSON_PATH = ROOT / "samples" / "02-transcript-qa-diff.json"

REQUIRED_CSV_COLUMNS = {
    "sample_id",
    "target_language",
    "format",
    "timestamp_start",
    "timestamp_end",
    "speaker_or_track",
    "issue_category",
    "severity",
    "what_happened",
    "why_it_matters",
    "naturalness_score",
    "grammar_score",
    "lang_id_score",
    "av_quality_score",
}
VALID_SEVERITIES = {"Minor", "Major", "Critical"}
VALID_FORMATS = {"Conversation", "Singing"}
TIMESTAMP_RE = re.compile(r"^(\d{2}):(\d{2})$")


def parse_mmss(ts: str) -> int:
    """Convert MM:SS string to total seconds and validate bounds."""
    match = TIMESTAMP_RE.match(ts.strip())
    if not match:
        raise ValueError(f"Invalid timestamp format '{ts}' (expected MM:SS)")
    minutes, seconds = int(match.group(1)), int(match.group(2))
    if seconds >= 60:
        raise ValueError(f"Invalid seconds value in timestamp '{ts}'")
    return minutes * 60 + seconds


def validate_csv(path: Path) -> list[str]:
    """Validate video/audio evaluation CSV rows and return list of errors."""
    errors: list[str] = []
    if not path.exists():
        return [f"Missing file: {path}"]

    with path.open("r", encoding="utf-8", newline="") as handle:
        reader = csv.DictReader(handle)
        if not reader.fieldnames:
            return [f"Empty CSV or missing header: {path}"]

        missing_cols = REQUIRED_CSV_COLUMNS - set(reader.fieldnames)
        if missing_cols:
            errors.append(f"Missing CSV columns: {sorted(missing_cols)}")
            return errors

        rows = list(reader)
        if not rows:
            errors.append("CSV contains zero evaluation rows")
            return errors

        for idx, row in enumerate(rows, start=2):
            if row["format"] not in VALID_FORMATS:
                errors.append(f"Row {idx}: invalid format '{row['format']}'")
            if row["severity"] not in VALID_SEVERITIES:
                errors.append(f"Row {idx}: invalid severity '{row['severity']}'")

            try:
                start_s = parse_mmss(row["timestamp_start"])
                end_s = parse_mmss(row["timestamp_end"])
                if end_s <= start_s:
                    errors.append(
                        f"Row {idx}: timestamp_end ({row['timestamp_end']}) must be after timestamp_start ({row['timestamp_start']})"
                    )
            except ValueError as exc:
                errors.append(f"Row {idx}: {exc}")

            for score_col in ("naturalness_score", "grammar_score", "lang_id_score", "av_quality_score"):
                try:
                    val = int(row[score_col])
                    if not 1 <= val <= 5:
                        errors.append(f"Row {idx}: {score_col}={val} out of 1..5 range")
                except ValueError:
                    errors.append(f"Row {idx}: non-integer {score_col}='{row[score_col]}'")

            if not row["what_happened"].strip() or not row["why_it_matters"].strip():
                errors.append(f"Row {idx}: 'what_happened' and 'why_it_matters' must be non-empty")

    return errors


def validate_json(path: Path) -> list[str]:
    """Validate transcript QA diff JSON entries and return list of errors."""
    errors: list[str] = []
    if not path.exists():
        return [f"Missing file: {path}"]

    data = json.loads(path.read_text(encoding="utf-8"))
    if not isinstance(data, list) or not data:
        return ["Transcript QA JSON must be a non-empty list"]

    required_keys = {"case_id", "sample_id", "language", "timestamp", "original", "corrected", "error_types", "severity", "rationale"}
    for idx, entry in enumerate(data):
        missing = required_keys - set(entry.keys())
        if missing:
            errors.append(f"JSON item {idx}: missing keys {sorted(missing)}")
        if entry.get("severity") not in VALID_SEVERITIES:
            errors.append(f"JSON item {idx}: invalid severity '{entry.get('severity')}'")
        if not entry.get("error_types"):
            errors.append(f"JSON item {idx}: error_types must be non-empty")

    return errors


def main() -> int:
    csv_errors = validate_csv(CSV_PATH)
    json_errors = validate_json(JSON_PATH)
    all_errors = csv_errors + json_errors

    if all_errors:
        print("Validation FAILED:")
        for err in all_errors:
            print(f"  - {err}")
        return 1

    with CSV_PATH.open("r", encoding="utf-8", newline="") as handle:
        csv_rows = list(csv.DictReader(handle))
    json_rows = json.loads(JSON_PATH.read_text(encoding="utf-8"))

    print(f"Validation PASSED: {len(csv_rows)} video/audio QA logs, {len(json_rows)} transcript QA cases.")
    return 0


if __name__ == "__main__":
    sys.exit(main())

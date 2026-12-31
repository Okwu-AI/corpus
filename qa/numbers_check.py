#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Flag sentence pairs whose numbers differ between the source text and the English.

Usage: python qa/numbers_check.py DATA_DIR [--out numbers-check.csv]

DATA_DIR holds the published CSVs as downloaded from Hugging Face (for example
data/yor-eng/yor-eng.csv). The script only reads them; it never changes the data.

A number is a run of digits, compared without leading zeros. Thousands separators between
digits are removed first, so "1,000", "1.000" and "1000" all read as 1000. A ":00" or ".00"
after a number is dropped, so "6:00pm" and "6 pm" match, while "10:30" reads as 10 and 30.

Three kinds of finding:
  mismatch       both sides have numbers and they differ. Usually a real translation error.
  swahili-time   the numbers match once Swahili clock hours are converted. Swahili counts
                 clock time from 6 a.m. ("saa 2 asubuhi" is 8 a.m.), so these are normally
                 correct.
  one-side       only one side has numbers. Often the other side writes the number in words,
                 but some are misaligned rows, so these need a quick look.
"""
import argparse
import collections
import csv
import pathlib
import re
import sys

THOUSANDS = re.compile(r"(?<=\d)[,.  ](?=\d{3}(?!\d))")
ZERO_MINUTES = re.compile(r"(?<=\d)[:.]00(?!\d)")
DIGITS = re.compile(r"\d+")
# An hour in Swahili: the number after "saa", or the hour part of a time such as 2:30.
SWAHILI_HOUR = re.compile(r"\bsaa\s+(\d{1,2})\b|(?<!\d)(\d{1,2})(?=:\d{2}(?!\d))", re.IGNORECASE)


def numbers(text):
    text = ZERO_MINUTES.sub("", THOUSANDS.sub("", text or ""))
    return sorted(str(int(d)) for d in DIGITS.findall(text))


def to_english_clock(match):
    """Swahili hours count from 6 a.m., so saa 1 is 7 o'clock and saa 7 is 1 o'clock."""
    hour = match.group(1) or match.group(2)
    if not 1 <= int(hour) <= 12:
        return match.group(0)
    start = match.start(1) if match.group(1) else match.start(2)
    offset = start - match.start(0)
    text = match.group(0)
    return text[:offset] + str((int(hour) + 5) % 12 + 1) + text[offset + len(hour):]


def classify(lang, source_text, src, eng):
    if src == eng:
        return None
    if not (src and eng):
        return "one-side"
    if lang == "swa" and numbers(SWAHILI_HOUR.sub(to_english_clock, source_text)) == eng:
        return "swahili-time"
    return "mismatch"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("data_dir", type=pathlib.Path, help="folder holding the published CSVs")
    ap.add_argument("--out", type=pathlib.Path, default=pathlib.Path("numbers-check.csv"))
    args = ap.parse_args()

    files = sorted(args.data_dir.rglob("*.csv"))
    if not files:
        sys.exit(f"No CSV files under {args.data_dir}")

    counts = collections.Counter()
    flagged = []
    for path in files:
        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if "source_lang" not in (reader.fieldnames or ()):
                continue  # not a data file, for example an earlier report
            for row in reader:
                config = f"{row['source_lang']}-eng"
                counts[config, "rows"] += 1
                src = numbers(row["source_text"])
                eng = numbers(row["english_translation"])
                kind = classify(row["source_lang"], row["source_text"], src, eng)
                if kind is None:
                    continue
                counts[config, kind] += 1
                flagged.append({
                    "record_id": row["record_id"],
                    "kind": kind,
                    "source_numbers": " ".join(src),
                    "english_numbers": " ".join(eng),
                    "source_text": row["source_text"],
                    "english_translation": row["english_translation"],
                })

    fields = ["record_id", "kind", "source_numbers", "english_numbers",
              "source_text", "english_translation"]
    with args.out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        writer.writeheader()
        writer.writerows(flagged)

    print(f"{'config':10} {'rows':>7} {'mismatch':>9} {'swahili-time':>13} {'one-side':>9}")
    for config in sorted({c for c, _ in counts}):
        print(f"{config:10} {counts[config, 'rows']:>7} {counts[config, 'mismatch']:>9} "
              f"{counts[config, 'swahili-time']:>13} {counts[config, 'one-side']:>9}")
    print(f"\nWrote {len(flagged)} flagged rows to {args.out}")


if __name__ == "__main__":
    main()

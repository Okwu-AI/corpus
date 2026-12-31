#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Flag sentence pairs whose English does not seem to match the source sentence.

Usage: python qa/alignment_report.py DATA_DIR [--out alignment-report.csv]

DATA_DIR holds the published CSVs as downloaded from Hugging Face. The script only reads them.

It uses LaBSE (sentence-transformers/LaBSE, Apache-2.0), a model that places sentences from
over 100 languages in one shared space, so a sentence and its translation land close together.
For each row it scores the source sentence against:
  own   its own English
  prev  the English of the row before, if it has the same source
  next  the English of the row after, if it has the same source
Scores run from -1 to 1; a good translation pair usually scores well above 0.5.

A row is flagged when:
  low        its own score is below --low (default 0.30), or
  neighbour  the row before or after has English that scores more than --margin (default
             0.15) higher than its own, which suggests the English slipped by one row.

Flags are leads for a fluent reviewer, not proof: greetings and very short phrases often
score low even when they are correct.
"""
import argparse
import collections
import csv
import pathlib
import sys

import numpy as np
import torch
from sentence_transformers import SentenceTransformer

MODEL = "sentence-transformers/LaBSE"
FIELDS = ["record_id", "source", "reason", "own", "prev", "next", "source_text",
          "english_translation"]


def load(data_dir):
    rows = collections.defaultdict(list)
    for path in sorted(data_dir.rglob("*.csv")):
        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if "source_lang" not in (reader.fieldnames or ()):
                continue  # not a data file, for example an earlier report
            for row in reader:
                rows[f"{row['source_lang']}-eng"].append(row)
    return rows


def device():
    if torch.cuda.is_available():
        return "cuda"
    if torch.backends.mps.is_available():
        return "mps"
    return "cpu"


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("data_dir", type=pathlib.Path, help="folder holding the published CSVs")
    ap.add_argument("--out", type=pathlib.Path, default=pathlib.Path("alignment-report.csv"))
    ap.add_argument("--low", type=float, default=0.30)
    ap.add_argument("--margin", type=float, default=0.15)
    ap.add_argument("--batch-size", type=int, default=128)
    args = ap.parse_args()

    by_config = load(args.data_dir)
    if not by_config:
        sys.exit(f"No CSV files under {args.data_dir}")

    model = SentenceTransformer(MODEL, device=device())
    flagged = []
    summary = collections.Counter()
    for config, rows in sorted(by_config.items()):
        def embed(texts):
            return model.encode(texts, batch_size=args.batch_size, normalize_embeddings=True,
                                convert_to_numpy=True, show_progress_bar=True)
        src = embed([r["source_text"] for r in rows])
        eng = embed([r["english_translation"] for r in rows])
        own = np.sum(src * eng, axis=1)
        prev = np.full(len(rows), -1.0)
        nxt = np.full(len(rows), -1.0)
        # Rows only follow on from each other within one source.
        source = np.array([r["source"] for r in rows])
        same = source[1:] == source[:-1]
        prev[1:] = np.where(same, np.sum(src[1:] * eng[:-1], axis=1), -1.0)
        nxt[:-1] = np.where(same, np.sum(src[:-1] * eng[1:], axis=1), -1.0)

        for i, row in enumerate(rows):
            group = (config, row["source"])
            summary[group, "rows"] += 1
            reasons = []
            if own[i] < args.low:
                reasons.append("low")
            if max(prev[i], nxt[i]) > own[i] + args.margin:
                reasons.append("neighbour")
            if not reasons:
                continue
            for reason in reasons:
                summary[group, reason] += 1
            summary[group, "flagged"] += 1
            flagged.append({
                "record_id": row["record_id"],
                "source": row["source"],
                "reason": "+".join(reasons),
                "own": f"{own[i]:.3f}",
                "prev": f"{prev[i]:.3f}",
                "next": f"{nxt[i]:.3f}",
                "source_text": row["source_text"],
                "english_translation": row["english_translation"],
            })

    with args.out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=FIELDS, lineterminator="\n")
        writer.writeheader()
        writer.writerows(flagged)

    print(f"\n{'config':9} {'source':16} {'rows':>7} {'flagged':>8} {'low':>6} {'neighbour':>10}")
    for config, source in sorted({(c, s) for (c, s), _ in summary}):
        g = (config, source)
        print(f"{config:9} {source:16} {summary[g, 'rows']:>7} {summary[g, 'flagged']:>8} "
              f"{summary[g, 'low']:>6} {summary[g, 'neighbour']:>10}")
    print(f"\nWrote {len(flagged)} flagged rows to {args.out}")


if __name__ == "__main__":
    main()

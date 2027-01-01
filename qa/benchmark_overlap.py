#!/usr/bin/env python3
# SPDX-License-Identifier: Apache-2.0
"""Find corpus rows that also appear in a public translation benchmark.

Usage: python qa/benchmark_overlap.py --data DATA_DIR --benchmarks BENCH_DIR [--out FILE]

DATA_DIR holds the published CSVs as downloaded from Hugging Face. BENCH_DIR holds the
benchmark files. The script only reads both, and its report names a benchmark line by file and
line number, never by its text. qa/benchmark-overlap.md has the download commands and says what
each kind of match means.

Texts are compared in NFC, in lower case and without punctuation. The kinds "contained" and
"overlap" also ignore accents, because some Yorùbá rows leave them out.
"""
import argparse
import collections
import csv
import pathlib
import sys
import unicodedata

BENCHMARKS = {   # language of the lines -> files inside BENCH_DIR
    "eng": ["flores200_dataset/dev/eng_Latn.dev", "flores200_dataset/devtest/eng_Latn.devtest",
            "ntrex/newstest2019-src.eng.txt",
            "mafand/en-pcm/test.en", "mafand/en-swa/test.en", "mafand/en-yor/test.en"],
    "pcm": ["mafand/en-pcm/test.pcm"],
    "swa": ["flores200_dataset/dev/swh_Latn.dev", "flores200_dataset/devtest/swh_Latn.devtest",
            "ntrex/newstest2019-ref.swa.txt", "mafand/en-swa/test.swa"],
    "yor": ["flores200_dataset/dev/yor_Latn.dev", "flores200_dataset/devtest/yor_Latn.devtest",
            "ntrex/newstest2019-ref.yor.txt", "mafand/en-yor/test.yor"],
}
KINDS = ["exact", "exact-short", "contained", "overlap"]


def normalise(text):
    """NFC, lower case, no punctuation or symbols, single spaces."""
    text = unicodedata.normalize("NFC", text).lower()
    text = "".join(ch for ch in text if ch not in "'’‘ʼ`")   # "don't" becomes "dont"
    return " ".join("".join(" " if unicodedata.category(ch)[0] in "PSZC" else ch
                            for ch in text).split())


def strip_accents(text):
    return "".join(ch for ch in unicodedata.normalize("NFD", text) if not unicodedata.combining(ch))


class Lines:
    """The benchmark lines in one language, indexed so that looking up a row is quick."""

    def __init__(self, min_words, overlap):
        self.min_words, self.overlap = min_words, overlap
        self.lines = []                              # (reference, plain text, set of words)
        self.exact = collections.defaultdict(set)    # normalised text -> line indexes
        self.runs = collections.defaultdict(set)     # min_words words in a row -> line indexes
        self.by_word = collections.defaultdict(set)  # word -> line indexes

    def runs_of(self, words):
        n = self.min_words
        return {tuple(words[k:k + n]) for k in range(len(words) - n + 1)}

    def add(self, ref, text):
        norm = normalise(text)
        if not norm:
            return
        i, words = len(self.lines), strip_accents(norm).split()
        self.lines.append((ref, f" {' '.join(words)} ", set(words)))
        self.exact[norm].add(i)
        if len(words) >= self.min_words:
            for run in self.runs_of(words):
                self.runs[run].add(i)
            for word in set(words):
                self.by_word[word].add(i)

    def match(self, text):
        """Yield (reference, kind, score) for every benchmark line that matches the text."""
        norm = normalise(text)
        words = strip_accents(norm).split()
        long_enough = len(words) >= self.min_words
        same = self.exact.get(norm, set())
        for i in sorted(same):
            yield self.lines[i][0], "exact" if long_enough else "exact-short", 1.0
        if not long_enough:
            return
        plain, mine = f" {' '.join(words)} ", set(words)
        # A line that shares enough words must share one of this row's rarest words, so
        # looking up those few finds every candidate without comparing all the lines.
        rarest = sorted(mine, key=lambda w: (len(self.by_word.get(w, ())), w))
        few = rarest[:len(mine) - int(self.overlap * len(mine)) + 1]
        near = set().union(*(self.runs.get(run, ()) for run in self.runs_of(words)),
                           *(self.by_word.get(word, ()) for word in few))
        for i in sorted(near - same):
            ref, other, theirs = self.lines[i]
            score = len(mine & theirs) / max(len(mine), len(theirs))
            if plain in other or other in plain:
                yield ref, "contained", score
            elif score >= self.overlap:
                yield ref, "overlap", score


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--data", type=pathlib.Path, required=True, help="folder with the CSVs")
    ap.add_argument("--benchmarks", type=pathlib.Path, required=True,
                    help="folder with the benchmarks")
    ap.add_argument("--out", type=pathlib.Path, default=pathlib.Path("benchmark-overlap.csv"))
    ap.add_argument("--min-words", type=int, default=6)
    ap.add_argument("--overlap", type=float, default=0.8)
    args = ap.parse_args()

    pools, read = {}, []
    for lang, files in BENCHMARKS.items():
        pools[lang] = Lines(args.min_words, args.overlap)
        for rel in files:
            path = args.benchmarks / rel
            if not path.is_file():
                print(f"Skipped, not found: {rel}", file=sys.stderr)
                continue
            read.append((lang, rel.split("/")[0]))
            # Split on "\n" only, so line numbers agree with sed and text editors.
            for number, line in enumerate(path.read_bytes().decode("utf-8").split("\n"), 1):
                pools[lang].add(f"{rel}:{number}", line)
    if not read:
        sys.exit(f"No benchmark files under {args.benchmarks}")

    rows, counts, found = collections.Counter(), collections.Counter(), []
    for path in sorted(args.data.rglob("*.csv")):
        with path.open(newline="", encoding="utf-8") as f:
            reader = csv.DictReader(f)
            if "source_lang" not in (reader.fieldnames or ()):
                continue  # not a data file, for example an earlier report
            for row in reader:
                lang = row["source_lang"]
                if lang not in pools:
                    sys.exit(f"{path}: no benchmark list for language {lang!r}")
                rows[lang] += 1
                for side, column, pool in (("english", "english_translation", "eng"),
                                           ("source", "source_text", lang)):
                    for ref, kind, score in pools[pool].match(row[column]):
                        counts[lang, ref.split("/")[0], side, kind] += 1
                        found.append([row["record_id"], side, kind, f"{score:.2f}", ref, row[column]])
    if not rows:
        sys.exit(f"No data CSV files under {args.data}")

    with args.out.open("w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f, lineterminator="\n")
        writer.writerow(["record_id", "side", "kind", "score", "benchmark_line", "corpus_text"])
        writer.writerows(found)

    print(f"{'config':8} {'rows':>6}  {'benchmark':18} {'side':8}" + "".join(f"{k:>12}" for k in KINDS))
    for lang in sorted(rows):
        for side, pool in (("english", "eng"), ("source", lang)):
            for name in dict.fromkeys(name for l, name in read if l == pool):
                print(f"{lang}-eng  {rows[lang]:>6}  {name:18} {side:8}"
                      + "".join(f"{counts[lang, name, side, k]:>12}" for k in KINDS))
    print(f"\nWrote {len(found)} matches in {len({m[0] for m in found})} rows to {args.out}")


if __name__ == "__main__":
    main()

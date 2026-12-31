# Benchmark overlap

`benchmark_overlap.py` finds corpus rows that also appear in a public translation test set. If you
train on such rows and then test on that benchmark, the score can be too high.

It only reads the data and never changes it. It is run by hand, not in CI. It needs only the Python
standard library, about 300 MB of memory and less than a minute.

## Get the benchmarks

| Benchmark | Files used | Languages | Licence |
|---|---|---|---|
| [FLORES-200](https://github.com/facebookresearch/flores) | dev and devtest | English, Yorùbá, Swahili | CC BY-SA 4.0 |
| [NTREX-128](https://github.com/MicrosoftTranslator/NTREX) | all | English, Yorùbá, Swahili | CC BY-SA 4.0 |
| [MAFAND-MT](https://github.com/masakhane-io/lafand-mt) | test | English, Yorùbá, Swahili, Pidgin | CC BY-NC 4.0; the news texts it was translated from have their own licences |

No account is needed. Keep the files outside this repository, and do not commit or post their text.

```
mkdir -p ~/benchmarks && cd ~/benchmarks
curl -fsSLO https://dl.fbaipublicfiles.com/nllb/flores200_dataset.tar.gz
tar xzf flores200_dataset.tar.gz

ntrex=https://raw.githubusercontent.com/MicrosoftTranslator/NTREX/468c6b69c7f6a75d31d4743d9daba2af566cc18d/NTREX-128
for f in src.eng ref.swa ref.yor; do
  curl -fsSL --create-dirs -o ntrex/newstest2019-$f.txt $ntrex/newstest2019-$f.txt
done

mafand=https://raw.githubusercontent.com/masakhane-io/lafand-mt/c1a423500753a28b2fae8f5d5e1634de768cd89b/data/text_files
for l in pcm swa yor; do for side in en $l; do
  curl -fsSL --create-dirs -o mafand/en-$l/test.$side $mafand/en-$l/test.$side
done; done
```

If you leave a benchmark out, the script says so and checks the others.

## Run it

Download the published CSVs at a fixed revision, then run the script from this repository:

```
pip install huggingface_hub
hf download Okwu/african-language-parallel-corpus --repo-type dataset --revision <commit> --local-dir ~/okwu-data
python qa/benchmark_overlap.py --data ~/okwu-data --benchmarks ~/benchmarks --out benchmark-overlap.csv
```

Revision `cd2c94260ba8479daf1f6de8319a50c4ccbf77dd` is v1.9.0.

## Read the results

It prints counts per config, benchmark and side, and writes the matches with the columns
`record_id`, `side`, `kind`, `score`, `benchmark_line` and `corpus_text`. `benchmark_line` is a file
and a line number. `sed -n 1420p ~/benchmarks/mafand/en-swa/test.en` prints line 1420 of that file.

| Kind | Meaning |
|---|---|
| `exact` | Same text, 6 words or more (change with `--min-words`). |
| `exact-short` | Same text, but shorter. Usually a common phrase such as "Can you?". |
| `contained` | One text of 6 words or more sits whole inside the other, or the two differ only in accents. |
| `overlap` | Both have 6 words or more and share at least 80% of the distinct words of the longer one (change with `--overlap`). |

Texts are compared in lower case and without punctuation. For texts of 6 words or more, accents are
ignored too. Shorter texts must have the same accents, so a short Yorùbá phrase written without them
is not found.

A match is a lead, not proof. Compare both sides of the pair, and the lines around the benchmark
line. If other lines of the same article match too, a real leak is more likely.

The script does not find reworded sentences. It has not been run on FLORES+, the newer version of
FLORES, because that needs an account.

---

Okwu documentation © 2026 ESM Global Productions LLC, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

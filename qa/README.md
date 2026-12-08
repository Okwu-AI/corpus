# Data quality checks

Scripts here look for likely problems in the published data. They only read the data; they
never change it. Their results go into issues for fluent reviewers, and fixes ship through the
release process.

These scripts are run by hand, not in CI, so they have no lock file. Each one lists the packages
it needs below.

## Get the data

Download the published CSVs at a fixed revision, so results can be reproduced:

```
pip install huggingface_hub
hf download Okwu/african-language-parallel-corpus --repo-type dataset --revision <commit> --local-dir ~/okwu-data
```

Revision `cd2c94260ba8479daf1f6de8319a50c4ccbf77dd` is v1.9.0.

## numbers_check.py

Flags pairs whose numbers differ between the source text and the English. A different number
is usually a translation error, and anyone can spot it without reading the language.

Packages: the Python standard library only.

```
python qa/numbers_check.py ~/okwu-data --out numbers-check.csv
```

It prints a count per config and writes the flagged rows to a CSV with the columns
`record_id`, `kind`, `source_numbers`, `english_numbers`, `source_text` and
`english_translation`.

| Kind | Meaning | What to do |
|---|---|---|
| `mismatch` | Both sides have numbers and they differ. | Usually a real error. A fluent reviewer checks it, and a correction issue is filed. |
| `swahili-time` | The numbers match once Swahili clock hours are converted. Swahili counts hours from 6 a.m., so "saa 2 asubuhi" is 8 a.m. | Normally correct. No action. |
| `one-side` | Only one side has numbers. | Often the other side writes the number in words. A few are misaligned rows, so skim them. |

Attach the CSV to an issue rather than committing it, since results change with each release.

## alignment_report.py

Flags pairs whose English does not seem to match the source sentence, using
[LaBSE](https://huggingface.co/sentence-transformers/LaBSE) (Apache-2.0), a model that places
sentences from over 100 languages in one shared space. Each source sentence is scored against
its own English and against the English of the rows just before and after it.

Packages: `pip install sentence-transformers` (it brings in PyTorch). The model, about 2 GB,
downloads on the first run. A GPU or Apple Silicon makes it much faster, but a laptop CPU works.

```
python qa/alignment_report.py ~/okwu-data --out alignment-report.csv
```

It prints counts per config and source, and writes the flagged rows with the columns
`record_id`, `source`, `reason`, `own`, `prev`, `next`, `source_text` and
`english_translation`.

| Reason | Meaning |
|---|---|
| `low` | The pair scores below 0.30 (change with `--low`). |
| `neighbour` | The English of the row before or after scores more than 0.15 higher than the row's own English (change with `--margin`), so the English may have slipped by one row. |

Flags are leads for a fluent reviewer, not proof. Greetings and very short phrases often score
low even when they are correct.

---

Okwu documentation © 2026 ESM Global Productions LLC, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

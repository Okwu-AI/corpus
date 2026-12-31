# Alignment report

`alignment_report.py` flags pairs whose English does not seem to match the source sentence. It uses
[LaBSE](https://huggingface.co/sentence-transformers/LaBSE) (Apache-2.0), a model that places
sentences from over 100 languages in one shared space. Each source sentence is scored against its
own English, and against the English of the rows just before and after it from the same source.

It only reads the data and never changes it. It is run by hand, not in CI, so it has no lock file.

## Run it

Packages: `pip install sentence-transformers` (it brings in PyTorch). The model, about 2 GB,
downloads on the first run. A GPU or Apple Silicon makes it much faster, but a laptop CPU works.

Download the published CSVs at a fixed revision, so results can be reproduced, then run the script:

```
pip install huggingface_hub
hf download Okwu/african-language-parallel-corpus --repo-type dataset --revision <commit> --local-dir ~/okwu-data
python qa/alignment_report.py ~/okwu-data --out alignment-report.csv
```

Revision `cd2c94260ba8479daf1f6de8319a50c4ccbf77dd` is v1.9.0.

## Read the results

It prints counts per config and source, and writes the flagged rows with the columns `record_id`,
`source`, `reason`, `own`, `prev`, `next`, `source_text` and `english_translation`.

| Reason | Meaning |
|---|---|
| `low` | The pair scores below 0.30 (change with `--low`). |
| `neighbour` | The English of the row before or after scores more than 0.15 higher than the row's own English (change with `--margin`), so the English may have slipped by one row. |

Flags are leads for a fluent reviewer, not proof. Greetings and very short phrases often score low
even when they are correct.

Attach the CSV to an issue rather than committing it, since results change with each release.

---

Okwu documentation © 2026 ESM Global Productions LLC, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

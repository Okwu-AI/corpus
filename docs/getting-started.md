# Getting started

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Okwu-AI/corpus/blob/main/notebooks/quickstart.ipynb)

To try the corpus in your browser, click the badge. It opens the
[quickstart notebook](../notebooks/quickstart.ipynb) in Google Colab.

## Load the corpus

```python
from datasets import load_dataset

ds = load_dataset("Okwu/african-language-parallel-corpus", "swa-eng")
```

Configurations: `yor-eng`, `swa-eng`, `pcm-eng`.

## Fields

Each record has `record_id`, `source_lang`, `source_text`, `source_text_normalized`,
`english_translation`, `verified`, `source`, `source_url`, and `created_at`.
See [data-schema.md](data-schema.md).

## Citation

See [licensing-and-citation.md](licensing-and-citation.md) and `CITATION.cff`.

---

Okwu documentation © 2026 ESM Global Productions LLC, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

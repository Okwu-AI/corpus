# African Language Parallel Corpus & Validation Toolkit

Open parallel-text resources for Yorùbá, Swahili and Nigerian Pidgin, together with the
validation tooling and documented review process used to produce them.

**Current release:** v1.9 · **Licence:** Apache-2.0 (code) · CDLA-Permissive-2.0 (data) · CC BY 4.0 (docs) — see [LICENSING.md](LICENSING.md)

| | |
|---|---|
| Corpus | 90,976 pairs — Yorùbá 30,167 · Swahili 30,439 · Nigerian Pidgin 30,370 |
| Access | Hugging Face: `Okwu/african-language-parallel-corpus` |
| Citation | See `CITATION.cff` |
| Contributing | See `CONTRIBUTING.md` |
| Governance | See `GOVERNANCE.md` |

## What is here

| Path | What it is |
|---|---|
| `schema/` | The record schema, field definitions and visibility rules |
| `validation/` | Automated checks run on every contribution |
| `eval/` | Benchmark policy and held-out evaluation sets |
| `docs/` | Getting started, schema reference, validation guide, limitations |
| `notebooks/` | Quickstart notebook that runs in Google Colab |
| `release/` | Release runbook and manifest format |
| `fixtures/` | Sample records used by tests and documentation |

## Status

**Available now**
- Public versioned corpus release
- Machine-readable record schema, enforced in CI
- Automated checks: schema, Unicode normalisation, duplicate detection
- Documented contribution and review process

**Roadmap**
- Language-identity checking
- Provenance and rights classification
- Benchmark leakage checking
- Web contribution and review interface (currently handled through issues and pull requests)

## Quick start

[![Open in Colab](https://colab.research.google.com/assets/colab-badge.svg)](https://colab.research.google.com/github/Okwu-AI/corpus/blob/main/notebooks/quickstart.ipynb)

To try the corpus in your browser, click the badge. It opens `notebooks/quickstart.ipynb` in Google Colab.

```python
from datasets import load_dataset

# Choose one language pair: "yor-eng", "swa-eng" or "pcm-eng".
ds = load_dataset("Okwu/african-language-parallel-corpus", "yor-eng", split="train")
```

Each configuration has a single `train` split that holds every record. There is no official
validation or test split yet.

See `docs/getting-started.md` for loading, filtering and citation guidance.

## Known limitations

See `docs/known-limitations.md`. Read it before using this data in published work.

---

Okwu documentation © 2026 ESM Global Productions LLC, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

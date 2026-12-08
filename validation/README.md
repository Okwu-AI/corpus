# Validation toolkit

Checks run on every contribution.

| Check | What it enforces |
|---|---|
| `check_schema.py` | Records match `schema/public-record.schema.json` |
| `check_normalisation.py` | `source_text`, `source_text_normalized` and `english_translation` are NFC |
| `check_duplicates.py` | No exact duplicate pairs |

Language identity, benchmark-leakage, and provenance checks are planned for future releases.

---

Okwu documentation © 2026 ESM Global Productions LLC, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

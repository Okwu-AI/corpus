# Contributing

Four kinds of contribution: **corrections**, **metadata improvements**, **documentation**, and
**new records**. Corrections are the easiest place to start.

## Correcting a record
1. Find the record and note its `record_id`.
2. Open an issue using the *Correction* template.
3. Give the current text, your proposed text, and why it is wrong.
4. A validator for that language reviews it. Expect a first response within
   5 working days.

## Contributing new records
New records need more than the text. You must tell us **where it came from** and
**that you have the right to contribute it**. Contributions without that cannot be
accepted, however good the translation.

## Working on code or docs
You need Git and Python 3.14, the version our checks use.

1. Fork the repository on GitHub, then clone your fork:
   ```bash
   git clone https://github.com/YOUR-USERNAME/corpus.git
   cd corpus
   git remote add upstream https://github.com/Okwu-AI/corpus.git
   ```
2. Install what the checks need (on Windows, activate with `.venv\Scripts\activate`):
   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   pip install --require-hashes -r validation/requirements.txt
   ```
3. Start a branch from the latest `main`, named after the change:
   ```bash
   git fetch upstream
   git switch --no-track -c docs/fix-broken-link upstream/main
   ```
4. Make one change, then run the checks. None of them should print `FAIL`:
   ```bash
   python validation/check_schema.py
   python validation/check_normalisation.py
   python validation/check_duplicates.py
   ```
5. Commit, run `git push -u origin HEAD`, and open a pull request against `main`. Fill in the
   template and tick only the boxes that are true.

If users will notice the change, add a line under `## [Unreleased]` in `CHANGELOG.md`. A new
Markdown document must end with the same four-line licence footer as this file. Copy it with
`tail -n 4 CONTRIBUTING.md`, because one line is hidden on the GitHub page, and leave an empty
line above it.

## Licensing of contributions
By opening a pull request or submitting records, you confirm that you have the right to
contribute the material, and you license it under the licence for its kind:

- **Code, tooling and the JSON schema:** Apache-2.0 (`LICENSE`).
- **Data (sentence pairs and their metadata):** CDLA-Permissive-2.0 (`LICENSE-DATA`).
- **Documentation, including this file and the dataset card:** CC BY 4.0
  (`LICENSES/CC-BY-4.0.txt`).

Do not contribute material someone else owns unless its licence allows this. Say so in the
pull request, with its source. See `LICENSING.md`.

## Review
Every contribution runs through automated checks, then human review by a qualified
speaker of that language. Reviewers work from a published rubric — see
`docs/validation-guide.md`. Decisions and reasons are recorded publicly.

Disagreements between reviewers are escalated and adjudicated rather than averaged.

## Becoming a reviewer
Contributors with a track record of accepted contributions can apply.
See `GOVERNANCE.md`.

---

Okwu documentation © 2026 ESM Global Productions LLC, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

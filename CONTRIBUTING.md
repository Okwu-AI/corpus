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

## Labels
Labels say what an issue or pull request is about and where it stands. People with triage
access or above apply them, and some issue forms add them automatically. Ask a maintainer if
a label you need is missing.

| Label | Use it for |
|---|---|
| `correction` | A fix to an existing record. The correction form adds it. |
| `needs-review` | Waiting for a validator who reads the language. The correction form adds it. |
| `needs-changes` | Sent back to the contributor to fix something. |
| `escalated` | Reviewers disagreed, and the decision is being adjudicated (see Review above). |
| `rights` | A licensing or provenance question. Report rights disputes privately, as `SECURITY.md` explains. |
| `metadata` | Improving record metadata, such as `source` or `source_url`. |
| `bug` | Tooling, CI or docs that do not work as described. |
| `documentation` | Docs that are wrong, unclear, out of date or missing. |
| `enhancement` | A new feature, or an improvement to the tooling. |
| `accessibility` | Something that is a barrier for people with disabilities. |
| `good first issue` | Small, well-described work that suits a newcomer. |
| `help wanted` | Work the maintainers would like help with. |
| `question` | More information is needed before anyone can act. |
| `duplicate` | Already reported. Link the original and close this one. |
| `invalid` | Not a real problem, or not about this repository. |
| `wontfix` | A real request that will not be done. Say why when closing. |
| `dependencies` | Dependency updates, usually opened by Dependabot. |
| `github_actions` | Changes to GitHub Actions workflows, usually opened by Dependabot. |

## Becoming a reviewer
Contributors with a track record of accepted contributions can apply.
See `GOVERNANCE.md`.

---

Okwu documentation © 2026 ESM Global Productions LLC, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

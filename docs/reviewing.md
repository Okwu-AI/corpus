# Reviewing pull requests

This page is a checklist for anyone who reviews a pull request in this repository. Use the
"Every pull request" list, then the list for the kind of change.

To review the language itself, start with the [validation guide](validation-guide.md).

## How a pull request gets merged

- [`CODEOWNERS`](../CODEOWNERS) says which team must approve each file. For almost everything
  that is `@Okwu-AI/maintainers`.
- One approval from a code owner is required. Reviews from other people are welcome and
  useful, but they do not count towards it. You cannot approve your own pull request.
- A new push removes earlier approvals, so the pull request has to be approved again.
- Pull requests are merged with "Squash and merge" or "Rebase and merge". Merge commits are
  turned off.
- GitHub does not block the merge when a check fails. Look at the checks yourself.

## Every pull request

- [ ] The description says what changes and why, and the diff does that and nothing else.
- [ ] The checks have run and are green. If the author has never had a change merged here, the
      checks wait until a maintainer approves the run.
- [ ] The boxes ticked in the template are true, above all the ones about rights.
- [ ] A change that users will notice has a line under `## [Unreleased]` in `CHANGELOG.md`.
      Sections for released versions are left alone.

To try a change on your own computer, you need the GitHub CLI (`gh`) and Python 3.14, the version
the checks use. Read the diff first, because these commands run code from the pull request. Then
run this from the root of your clone:

```bash
gh pr checkout NUMBER
python3 -m venv .venv
source .venv/bin/activate
pip install --require-hashes -r validation/requirements.txt
python validation/check_schema.py
python validation/check_normalisation.py
python validation/check_duplicates.py
```

On Windows, activate with `.venv\Scripts\activate`. None of the checks should print `FAIL`.

## Docs

- [ ] Every command works when you copy and run it.
- [ ] Every link opens, and every file path exists on the branch.
- [ ] Numbers, field names and quotes match the file or dataset they come from.
- [ ] The text agrees with the other docs, such as `README.md` and `LICENSING.md`.
- [ ] A new Markdown document ends with the CC BY 4.0 footer, the same as the one on this page.
      It includes a hidden SPDX line, so check the raw file.

## Tooling

This covers the scripts, the schema and the workflows.

- [ ] You ran the script on `main` and on the branch. The output is the same, or the description
      explains the difference.
- [ ] A check still fails when it should. For example, repeat a record in your local copy of
      `fixtures/sample.json`, and `check_duplicates.py` should print `FAIL`. Undo the edit after.
- [ ] `validation/README.md` still describes what each check does.
- [ ] A schema change also changes the version at the end of `$id` in
      `schema/public-record.schema.json`.
- [ ] Actions are pinned to a full commit SHA, with the version in a comment. Workflow
      `permissions` are no wider than the job needs.
- [ ] A new Python dependency is in `validation/requirements.in`, and `requirements.txt` was
      generated again with hashes. The install command above works in a new virtual environment.

## Dependabot

- [ ] The diff changes versions and nothing else.
- [ ] For each action, the new SHA is the commit behind the version in the comment. This command
      prints that commit:

      gh api repos/OWNER/REPO/commits/TAG --jq .sha

- [ ] You read the release notes for every version between the old one and the new one, and
      looked for breaking changes that affect us.
- [ ] For a Python update, the install command and `check_schema.py` both work.
- [ ] If `scorecard.yml` changed, you read that part with extra care. It does not run on pull
      requests, so green checks say nothing about it.

## Data corrections

The released data is on Hugging Face, not in this repository. A correction starts as an issue,
and the fix is published in a new release with a changelog entry (see the
[release process](../release/RELEASE-PROCESS.md)). The checks only read the sample records in
`fixtures/`. They cannot tell you whether a translation is right.

- [ ] The `record_id` exists, and the "current text" matches that record in the latest release.
- [ ] The proposed text and its English say the same thing in both directions. This is the rule
      in the [validation guide](validation-guide.md).
- [ ] A fluent speaker of that language has read it. If you are not one, review the rest and say
      clearly that the language still needs a reviewer.
- [ ] The reason is given, with a reference if there is one.
- [ ] The rights box is ticked, and any new text has a source.

If reviewers disagree, do not split the difference. Add the `escalated` label, or ask a
maintainer to, so that the disagreement is adjudicated. Rights disputes are reported
privately, as [`SECURITY.md`](../SECURITY.md) explains.

## Writing a useful comment

- Put it on the line it is about, one problem per comment.
- Say what is wrong, how you know, and what would fix it. For a small fix, use GitHub's
  "Add a suggestion" button.
- Write "Optional:" in front of anything that does not have to change.
- Talk about the change, not the person. If you are not sure, ask a question.
- Keep decisions and reasons on the pull request, where everyone can read them.

"Looks good" does not tell the author or the maintainer what you checked. This does:

> I ran the three checks and opened every link. This one points to `docs/schema.md`, but the
> file is `docs/data-schema.md`. The other links work.

## Approve, comment or request changes

| Choose | When |
|---|---|
| Approve | You went through the lists that apply, and it can be merged as it is. Say what you checked. Any comments left are optional. |
| Comment | You have questions, you checked only part of it, or it needs a speaker of a language you do not read. |
| Request changes | Something must be fixed first: a wrong fact, a broken command, a failing check, or missing source or rights. Say exactly what is needed. |

If you have write access, requesting changes blocks the merge until you approve or someone
dismisses your review, so come back when the author has replied. After a new push, read the new
commits before you approve again.

---

Okwu documentation © 2026 ESM Global Productions LLC, licensed under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/).
<!-- SPDX-License-Identifier: CC-BY-4.0 -->

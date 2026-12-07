# Handoff of 2026-12-07: reorganize docs/

[日本語](claude-code-handoff-2026-12-07.ja.md)

Written on 2026-12-07 at the maintainer's request, at commit `ee849e95`, by a Claude Opus 5.5 session in a cloud workspace. It follows a review of the public repositories of the kirimasim series. For the reorganization of `docs/`, the maintainer chose the recommended option: hand it to Claude Code with this note, rather than move the files in the review. The current work order is still [CODEX-HANDOFF.md](../../CODEX-HANDOFF.md); this note adds one task to it.

## What the review changed here

- The README has a table of the kirimasim series, which links every repository of the series and kirimasim's [Revisions run together](https://github.com/kurochan001/kirimasim/blob/main/docs/COMPATIBILITY.md).
- New files: `CODE_OF_CONDUCT.md`, the Contributor Covenant 2.1 as kirimasim has it, with its official Japanese translation; `SECURITY.md`; their Japanese versions; and this note. They are registered in `docs/languages.json`.
- Not done: private vulnerability reporting, which `SECURITY.md` asks for, is still off. The session could not change the repository's settings; the maintainer turns it on there, under Code security.
- Left as it is, by the maintainer's decision of 2026-12-07: the real name of the simulator called Ghost, in the Ghost tools and in the VPI tests of chapter 37 that need it. Do not rename or remove it as part of this task.

## Why docs/ needs work

- `docs/` holds 202 Markdown files at its top level, and 136 of them are dated: reviews, measurements, handoffs and work notes of a day. The reference documents are hard to find among them. The other repositories of the series keep dated notes in `docs/notes/`.
- Two ways of naming pairs are in use. One is `X.md` in Japanese with `X.en.md` in English (85 files end in `.en.md`, among them `faq` and `glossary`). The other is `X.md` in English with `X.ja.md` in Japanese (16 files end in `.ja.md`, among them `coverage-depth` and `history`, and the README). The other repositories of the series use only the second.
- The repository has no `CONTRIBUTING.md`: its rules are in the README's section "Contributing".

## The task

1. Proposal. Write `docs/notes/docs-reorganization-proposal.md` and its Japanese version, with the table of every move and rename (old path, new path, and the source language recorded in `docs/languages.json`), and the choices below with a recommended one. Then stop and wait for the maintainer.
2. Choices for the proposal: whether every pair becomes `X.md` in English with `X.ja.md` in Japanese; which dated files move to `docs/notes/`, and whether the earlier handoffs at the root (`HANDOFF.md` and `CLAUDE-HANDOFF.md`, no longer updated) go there too; and whether a `CONTRIBUTING.md` is made from the README's section, the README keeping a short summary and a link.
3. After approval, move the files with `git mv` in a commit of its own that changes no content, so that history follows them. Rewrite the links in a second commit. Keep both apart from any change of tests or expected values.
4. Generated documents: the tools that write files into `docs/` (`tools/suite_catalog.py`, `tools/generator_catalog.py`, `tools/coverage_depth.py` and others; find them by their `--check` steps in `.github/workflows/check.yml`) must write the new paths, and their `--check` must pass.
5. `docs/languages.json`: update the pairs and the source languages, then run `python3 tools/documentation_languages.py --update` and `--record`, and `--check` must pass.
6. Links from elsewhere: kirimasim links six files under `kirimasim-tests/blob/main/docs/` (found on 2026-12-07; search again). Links that name a commit keep working; links to `main` break when a file moves. List them in the proposal, and change them in kirimasim only with the maintainer's go.

## Checks before the push

- Run every `--check` step of `check.yml` that needs no simulator, and say which steps were not run.
- Another assistant may be pushing to `main`: the move touches many files, so do it when no other work is in flight, and rebase on the newest `main` just before the push.

# Claude Code handoff

[English](CLAUDE-HANDOFF.md) / [日本語](CLAUDE-HANDOFF.ja.md)

> **Earlier handoff.** This file records the state of November 30, 2026 and is no longer updated. The current handoff is [CODEX-HANDOFF.md](CODEX-HANDOFF.md).

## Resume work

- As of November 30, 2026 JST, `git pull --ff-only` confirmed that `main` matches `origin/main` at `06bd12b50`. Recheck with `git status --short --branch` and `git log -1 --oneline`. Exclude the existing untracked `coverage.dat` from staging. [Commit](https://github.com/kurochan001/kirimasim-tests/commit/06bd12b50ff46439f4919ff42128515afd7c9b40)

## Verified baseline

See the [coverage summary](docs/behavior-coverage-summary.en.md) for qualifying runs.

## Next steps

1. Check the open issues against the relevant clauses and tests.
2. Add regression cases for boundaries the existing tests do not exercise and include passing controls. Run the applicable runners, update the affected generated reports, and check documentation and metadata. [Test workflow and verification commands](HANDOFF.md#verification-commands)

## Local reproduction

Use the public tools described in the [runner reference](docs/suite-reference.md) for reproductions.

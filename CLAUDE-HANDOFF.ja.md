# Claude Code への引き継ぎ

[English](CLAUDE-HANDOFF.md) / [日本語](CLAUDE-HANDOFF.ja.md)

> **過去の引き継ぎです。** 2026年11月30日の状態の記録で、これ以上は更新しません。現在の引き継ぎは[CODEX-HANDOFF.ja.md](CODEX-HANDOFF.ja.md)です。

## 作業の再開

- 2026-11-30 JST の引き継ぎ時点で、`main` は `git pull --ff-only` 済みで `origin/main` と一致します。直近のコミットは `06bd12b50` です。作業前に `git status --short --branch` と `git log -1 --oneline` で再確認してください。既存の未追跡ファイル `coverage.dat` はステージ対象から外します。 [コミット](https://github.com/kurochan001/kirimasim-tests/commit/06bd12b50ff46439f4919ff42128515afd7c9b40)

## 検証済みの基準

有効な合格記録は[要求集計](docs/behavior-coverage-summary.md)で確認します。

## 次に行うこと

1. 未解決の Issue を確認し、該当する規格の節とテストを照合します。
2. 新規テストは既存ケースと重ならない境界を選び、通常系の対照と合わせて追加します。対象ランナーで検証し、必要な生成レポートを更新してから文書とメタデータを検査します。 [追加手順と検証コマンド](HANDOFF.ja.md#検証コマンド)

## ローカルの再現資料

再現には[実行リファレンス](docs/suite-reference.ja.md)の公開ツールを使用します。

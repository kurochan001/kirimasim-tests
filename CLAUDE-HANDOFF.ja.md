# Claude Code への引き継ぎ

[English](CLAUDE-HANDOFF.md) / [日本語](CLAUDE-HANDOFF.ja.md)

> **過去の引き継ぎです。** 2026年11月30日の状態の記録で、これ以上は更新しません。現在の引き継ぎは[CODEX-HANDOFF.ja.md](CODEX-HANDOFF.ja.md)です。

## 作業の再開

このリポジトリのルートを Claude Code で開き、「`CLAUDE-HANDOFF.ja.md` を読んで、Ghost の修正確認とテスト追加を続けてください」と伝えます。

- 2026-11-30 JST の引き継ぎ時点で、`main` は `git pull --ff-only` 済みで `origin/main` と一致します。直近のコミットは `06bd12b50` です。作業前に `git status --short --branch` と `git log -1 --oneline` で再確認してください。既存の未追跡ファイル `coverage.dat` はステージ対象から外します。 [コミット](https://github.com/kurochan001/kirimasim-tests/commit/06bd12b50ff46439f4919ff42128515afd7c9b40)
- ユーザーの継続方針は、仕様の境界や組み合わせを狙った回帰テストを効率よく追加し、Ghost で実行することです。再現したシミュレータの不具合はシミュレータ側へ、テスト・期待値・ランナーの問題は kirimasim-tests へ報告します。 [既存の引き継ぎ資料](HANDOFF.ja.md#ghost-triage)

## 検証済みの基準

- スイート `cd8e5b5dc` とシミュレータのビルド `9b87bdaa8` の Ghost 全体実行は、22,759件中22,602件 Pass、157件 Fail でした。直前に追加した3,936件はこの組み合わせで全件 Pass です。
- 原因未確定だった38件を再実行し、32件をシミュレータ側の非公開 Bug Issue 25件（#4049〜#4073）、6件を kirimasim-tests の Issue 4件（#106〜#109）に対応づけました。全157件の内訳は、シミュレータの新規報告に対応する38件、既報に関連する15件、テスト条件や仕様上許される動作に関する104件です。 [ケース別の根拠と Issue](docs/ghost-followup-20261130.json)
- IEEE 1800-2023 の要件とテストの対応づけは12,332 / 12,332件です。保存済みの実行証跡は11,204要件、公開ツールで再現可能なものは6,462要件です。 [要求カバレッジ集計](coverage/behavior-summary.json)

## 次に行うこと

1. 入手できる最新の Ghost のビルドで、既報に修正が入ったテストを優先して再実行します。スイートとシミュレータのコミット、バイナリとプロファイルのハッシュを保存し、同じ入力の合否を基準結果と比較します。再発した場合は既存 Issue を確認し、新規の差分は最小再現と規格の該当節を添えて起票します。 [結果の比較手順](docs/nightly-results.md#compare-run-snapshots)
2. テスト側は #106 の終了診断の照合、#107 と #95 のチェッカー記述とライブラリマップ、#108 の旧 VPI プロパティ、#109 の同時刻内のイベント順序を修正候補として確認します。 [#106](https://github.com/kurochan001/kirimasim-tests/issues/106) · [#107](https://github.com/kurochan001/kirimasim-tests/issues/107) · [#95](https://github.com/kurochan001/kirimasim-tests/issues/95) · [#108](https://github.com/kurochan001/kirimasim-tests/issues/108) · [#109](https://github.com/kurochan001/kirimasim-tests/issues/109)
3. 新規テストは既存ケースと重ならない境界を選び、通常系の対照と合わせて追加します。対象ランナーで検証し、必要な生成レポートを更新してから文書とメタデータを検査します。 [追加手順と検証コマンド](HANDOFF.ja.md#検証コマンド)

## ローカルの再現資料

元のワークスペースでは、全体結果が `out/ghost-full-20261130/full.json`、38件の再実行ログと対照が `out/ghost-unconfirmed-20261130/` にあります。`out/` は Git 管理対象外です。公開 Issue にはテストへのリンクと独立した再現例を使い、非公開の実行設定や生ログはローカルに保管します。 [公開時の方針](docs/faq.md#q45-issueに商用シミュレータの出力診断を載せてもよいですか)

次は基準ビルドで #4050 と #4057 の失敗を再現するコマンドです。修正後のビルドと比較するときは `--simulator` と `--json` のパスを変更してください。ローカル資料がない環境では、対応するビルド、ヘッダー、実行プロファイルのパスを指定します。

```sh
python3 tools/run_ghost.py \
  --simulator /path/to/simulator \
  --include /path/to/simulator/include \
  --profile out/gc-20261126/ghost-profile.json -j 2 \
  --json out/claude-handoff-baseline.json \
  tests/ch20/test_finish_diagnostic_one.sv \
  tests/ch32/test_sdf_interconnect_uses_trailing_transition_pulse_limits.sv
```

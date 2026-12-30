# OpenCode への引き継ぎ

[English](HANDOFF.md) / [日本語](HANDOFF.ja.md)

> **過去の引き継ぎです。** 2026年11月29日の状態の記録で、これ以上は更新しません。現在の引き継ぎは[CODEX-HANDOFF.ja.md](CODEX-HANDOFF.ja.md)です。

## 現在地（2026-11-29 JST）

- コミット `c8683fea` で回帰テスト460件を追加し、スイートは合計18,776件になりました。このコミットの GitHub Actions `Check` は4ジョブすべて成功しました。 [コミット](https://github.com/kurochan001/kirimasim-tests/commit/c8683fea0d92d349a208abedee141a7b40eec2a7) · [Check](https://github.com/kurochan001/kirimasim-tests/actions/runs/46236456292)

## 作業の再開

リポジトリのルートを OpenCode で開き、このファイルを参照させます。`git status --short --branch` と `git log -1 --oneline` でブランチと作業ツリーを確認します。

![Failを再現し、テストやランナーの問題はkirimasim-testsへ、シミュレータの動作不良はシミュレータ側へ起票する。原因が未確定なら観測を残して調査を続ける。](docs/diagrams/failure-triage.ja.svg)

1. オープン Issue と規格の該当節を確認します。
2. 公開ツールの実行条件をそろえ、自作の対照と照合します。
3. [Nightly の結果](docs/nightly-results.md)から対象コミットと実行日を確認します。

対象要件の `source_spans` から規格本文の節とブロックを特定し、手元の IEEE 1800-2023 本文と `tests/chNN/` を確認します。テスト追加後は該当ランナーで再実行し、入力のフィンガープリント、照合条件、実測差分を記録してから台帳に対応を追加します。規格が複数の結果を許す場合は、必要な事前条件や対照の成立を確認して観測を残します。[要求台帳](coverage/behaviors.json) · [原典索引](coverage/requirement-source-index.json) · [対応づけの手順](docs/requirements-to-tests-method.md)

## 検証コマンド

```sh
python3 tools/lint_metadata.py tests/chNN/test_example.sv
python3 tools/behavior_coverage.py --check --require-source-reviewed
python3 tools/requirement_matching.py --check
python3 tools/suite_catalog.py --check
python3 tools/suite_stats.py --check
python3 tools/coverage_depth.py --check --minimum-tests 2
python3 tools/documentation_languages.py --check
python3 -m unittest discover -s tools -p 'test_*.py'
```

## 検証記録の履歴

- §34.5.10.2と§34.5.16.2の所有者別の鍵登録では、6件の重複を検出し、別の所有者に登録した鍵でモデルとダイジェストを復元しました。[検証記録](coverage/qualification/protect-owner-key-uniqueness-20261127.json)
- 第34章に残っていたviewportの3要件を登録しました。参照試験では、二つの順序とアクセス方針で復元モデルのオブジェクトをVPIから読み書きしました。Slangは別エンベロープ・平文領域・未定義の名前を指定した6ケースを受理しました。[検証記録](coverage/qualification/protect-viewport-20261127.json)
- 附属書Kの全要件を登録しました。CとC++の検査で、VPIオブジェクト型の既存の別名を保持しつつ、予約範囲の両端に追加した型番号を検出しました。[検証記録](coverage/qualification/vpi-base-object-codes-20261127.json)
- 第19章の全要件にテストが対応しました。Verilatorは実装上限を5、9、13、20に変えると、同じ4ビットのカバーポイントに5、9、13、13の自動ビンを生成しました。2ビットの対照は常に4ビンで、全入力値を走査すると両方が100%になりました。[検証記録](coverage/qualification/automatic-bin-limit-20261127.json)
- §7.3.1では、Verilatorが生成した非パック共用体とC宣言のメンバー配置が一致し、両方向の値の転送が成立しました。生成された片側の構造体で2フィールドを入れ替えると、転送前に配置の違いを検出しました。[検証記録](coverage/qualification/unpacked-union-c-layout-20261127.json)
- 第8章の全要件にテストが対応しました。参照アダプターでVerilatorが生成したオブジェクトと弱参照ラッパーの破棄を観測しました。最後の強参照を外すと二つの弱参照が同時にクリアされ、IDを再利用してもSystemVerilogの連想配列には数値キーが残りました。 [検証記録](coverage/qualification/weak-reference-collection-20261127.json)
- §37.41では、タスクと関数のVPIビューから得た参照オブジェクトの同一性を確認しました。二つの親を入れ替えた対照では両方の同一性判定が変わり、通常の宣言の親はモジュールのままでした。 [検証記録](coverage/qualification/vpi-task-reference-parent-20261127.json)
- 第2章の試験では、台帳のIEEE PDFと発行元の記録から、版指定ありと版指定なしの参照を解決しました。同じ配列を二つのVPIの版で読むと、オブジェクト型が異なりました。過去の発行時点を使い、発行済みの追補1件と正誤票2件の適用を確認しました。 [検証記録](coverage/qualification/normative-reference-editions-20261127.json)

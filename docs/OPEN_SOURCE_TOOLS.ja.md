# kirimasim-tests が認めているオープンソースツールと用途

[English](OPEN_SOURCE_TOOLS.md) · [README](../README.ja.md) · [AI 開発方針](../AI_POLICY.ja.md)

IEEE 1800-2023 の該当条項から期待値を決めます。固定版を `:oracle:` に追記する前に一致した実行をレビューし、人の確認状況は `:spec_check:` で別に記録します。

表では最低要件（≥）、固定版、動作確認例を区別します。ツールは記載した用途に限って使います。

| ツール | 認められている用途 | 利用条件と制限 | 根拠 |
| --- | --- | --- | --- |
| Icarus Verilog 13.0 | 形式検証以外のテストを期待値と照合します。 | 固定版の `iverilog` と `vvp` を使い、条件を満たした場合に `iverilog@13.0` と記録します。 | [試験手順](suite-reference.ja.md) |
| Verilator 5.052 / 5.054 | 対象となる 2 状態のケースを確認します。 | 指定の二つのシードを使い、X や Z に依存する期待値には Verilator の記録を付けません。 | [試験手順](suite-reference.ja.md) · [README](../README.ja.md) |
| SymbiYosys (SBY) | 形式検証用のケースで独立に作成した二つのモデルの等価性を検査します。 | 検査範囲と形式検証の結果をシミュレーションとは分けて報告します。 | [README](../README.ja.md) |
| kirimasim、Lyra、Xezim | ランナーの対応範囲を確かめ、差分を調査します。 | 版と実行条件を記録します。一致だけを理由に oracle の記録を追加しません。 | [試験手順](suite-reference.ja.md) · [nightly.yml](../.github/workflows/nightly.yml) |
| Python ≥ 3.12、unittest | メタデータ、文書、ランナーを検査します。 | 生成記録を入力とレビュー状況に合わせて維持します。 | [check.yml](../.github/workflows/check.yml) |

## 一覧にない用途とソースコードの扱い

一覧にないツールや用途は、名前、版、目的、根拠にしたい情報を添えて事前に[保守者に確認](https://github.com/kurochan001/kirimasim-tests/issues/new/choose)してください。CI で使用した実績だけで、出力を期待値の根拠にはできません。

ツールの実行許可はソースの閲覧や移植の許可を含みません。実装担当には GPL・LGPL のソースを渡しません。[商用 EDA ツールの制限と承認手順](../AI_POLICY.ja.md)に従ってください。

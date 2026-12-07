# 2026-12-07 のハンドオフ：docs/ の整理

[English](claude-code-handoff-2026-12-07.md)

2026-12-07 に保守者の依頼で、コミット `ee849e95` の時点で、クラウドの作業環境の Claude Opus 5.5 のセッションが書きました。kirimasim シリーズの公開リポジトリのレビューを受けたものです。`docs/` の整理について保守者は、レビューの中でファイルを動かすのではなく、このノートで Claude Code に任せるという、おすすめの案を選びました。今の作業指示は引き続き [CODEX-HANDOFF.ja.md](../../CODEX-HANDOFF.ja.md) です。このノートはそこに作業を一つ加えます。

## レビューがここで変えたこと

- README に kirimasim シリーズの表を足しました。シリーズのすべてのリポジトリと、kirimasim の[一緒に動かした版](https://github.com/kurochan001/kirimasim/blob/main/docs/COMPATIBILITY.ja.md)へリンクします。
- 新しいファイル：`CODE_OF_CONDUCT.md`（kirimasim と同じ Contributor Covenant 2.1 と、その公式の日本語訳）、`SECURITY.md`、それらの日本語版、このノート。`docs/languages.json` に登録しました。
- 未実施：`SECURITY.md` が求める非公開の脆弱性報告は、まだ無効です。このセッションはリポジトリの設定を変えられなかったので、保守者が設定の Code security で有効にします。
- 2026-12-07 の保守者の判断で、そのままにしたもの：Ghost と呼んでいるシミュレータの実名。Ghost のツールと、それを必要とする第 37 章の VPI テストにあります。この作業の一部として名前を変えたり消したりしないでください。

## docs/ に手を入れる理由

- `docs/` の直下には Markdown が 202 ファイルあり、うち 136 は日付付きです。その日のレビュー、測定、ハンドオフ、作業ノートで、参照用の文書が見つけにくくなっています。シリーズのほかのリポジトリは、日付付きのノートを `docs/notes/` に置いています。
- 対の名前の付け方が 2 通りあります。一つは `X.md` が日本語で `X.en.md` が英語（`.en.md` で終わるものが 85。`faq` や `glossary` など）、もう一つは `X.md` が英語で `X.ja.md` が日本語です（`.ja.md` で終わるものが 16。`coverage-depth` や `history`、README など）。シリーズのほかのリポジトリは後者だけです。
- `CONTRIBUTING.md` がありません。規則は README の「変更への参加」の節にあります。

## 作業

1. 提案。`docs/notes/docs-reorganization-proposal.md` とその日本語版に、すべての移動と名前の変更の表（元のパス、新しいパス、`docs/languages.json` にある元の言語）と、下の選択肢とおすすめの案を書きます。書いたら止まり、保守者を待ちます。
2. 提案の選択肢：すべての対を `X.md`（英語）と `X.ja.md`（日本語）にするか。どの日付付きのファイルを `docs/notes/` に移すか。ルートにある以前のハンドオフ（`HANDOFF.md` と `CLAUDE-HANDOFF.md`、もう更新しない）もそこへ移すか。README の節から `CONTRIBUTING.md` を作り、README には短い要約とリンクを残すか。
3. 承認の後、内容を変えないコミットで `git mv` によってファイルを動かし、履歴がたどれるようにします。リンクの書き換えは 2 つ目のコミットにします。どちらもテストや期待値の変更とは分けます。
4. 生成される文書：`docs/` にファイルを書くツール（`tools/suite_catalog.py`、`tools/generator_catalog.py`、`tools/coverage_depth.py` など。`.github/workflows/check.yml` の `--check` の手順から探す）が新しいパスに書き、その `--check` が通るようにします。
5. `docs/languages.json`：対と元の言語を直し、`python3 tools/documentation_languages.py --update` と `--record` を実行し、`--check` を通します。
6. ほかからのリンク：kirimasim は `kirimasim-tests/blob/main/docs/` の下の 6 ファイルにリンクしています（2026-12-07 に見つけたもの。もう一度探す）。コミットを指すリンクは動き続けますが、`main` へのリンクはファイルを動かすと切れます。提案に並べ、kirimasim のリンクは保守者の了解を得てから直します。

## プッシュの前の確認

- `check.yml` の `--check` の手順のうちシミュレータが要らないものをすべて実行し、実行しなかった手順を書きます。
- ほかのアシスタントが `main` にプッシュしているかもしれません。多くのファイルに触れるので、ほかの作業が進んでいないときに行い、プッシュの直前に最新の `main` に載せ直します。

# `svDimensions` が数える次元

[English](svdimensions-interpretation.en.md)

<a id="svdimensions-count"></a>

## 二つの読み方

IEEE 1800-2023 の H.12.2 は、オープン配列を調べる関数について「SystemVerilog の配列問い合わせ関数にならったもので、意味も同じ（20.7 を参照）」と定めています。次元の番号については、0 が packed の部分（1次元とみなす）を、1 以上が unpacked の部分を指すとしています。`svDimensions` が返す数に packed の部分を含めるかどうかは、明記していません。

- 読み方aでは、unpacked の次元だけを数えます。番号 1 から `svDimensions(h)` までが、`svLeft` などに渡せる unpacked の次元になります。packed の部分はいつも番号 0 なので、数に含めません。
- 読み方bでは、「同じ意味」の相手を 20.7 の `$dimensions` と考えます。`$dimensions` は packed と unpacked の次元をすべて数えます。そのため、要素に packed の部分がある配列では、読み方aより 1 多くなります。`logic [7:0] a[]` なら、読み方aでは 1、読み方bでは 2 です。

## テスト

次の 168 本は読み方aに従います。テストと期待値は変更せず、すべて[読み方が割れるテストの台帳](interpretation-splits.md)に載せます。これらのテストの不一致だけでは、シミュレータの不具合とは判断できません。

| テスト | 本数 | 読み方bのシミュレータで起きること |
| --- | ---: | --- |
| `gen/ch35/test_gen_dpi_packed_modes_*` | 120 | C のコードは、次元数が期待と違うと要素を読み書きせずに戻ります。値の受け渡しは確かめられません。 |
| `gen/ch35/test_gen_cross_dpi_array_*` | 30 | 出力の `dims=` の値が 1 多くなります。C のほかの処理は、この値を使いません。 |
| `gen/ch20/test_gen_cross_dpiquery_*` | 16 | 存在しない次元まで問い合わせるか、次元が多すぎるとして途中で戻ります。 |
| [`test_dpi_open_array_2d`](../tests/ch35/test_dpi_open_array_2d.sv) | 1 | `svDimensions` の値が 1 多くなります。 |
| [`test_svdpi_h_open_array_queries_and_whole_pointer`](../tests/ch35/test_svdpi_h_open_array_queries_and_whole_pointer.sv) | 1 | `svDimensions` の値が 1 多くなります。 |

`gen/ch20` のうち 3 本は、[2026-11-13 の見直し](ghost-only-review-rest-20261113.md#contested)で台帳に載せたものです。

## 観測

2026-12-27 に終わった [Nightly](https://github.com/kurochan001/kirimasim-tests/actions/runs/52020793986) の結果です。

- kirimasim 0.7.4 `53a5c5595e45` は読み方aに従います。161 本が合格し、残る 7 本は未対応の機能を使います。
- Verilator 5.055 の開発版も読み方aに従います。100 本が合格し、残る 68 本は既知の差です。
- Lyra は、`96aa6f7a33b4` では 168 本とも合格していました。[#2787](https://github.com/hankhsu1996/lyra/commit/a0a0d6d7559d) で読み方bに変わり、`fffc3532c392` では 168 本とも不一致です。Lyra は、この読み方を確かめる[専用のテスト](https://github.com/hankhsu1996/lyra/blob/fffc3532c392/conformance/cases/35_dpi/open_array_dimension_count/main.sv)を持っています。

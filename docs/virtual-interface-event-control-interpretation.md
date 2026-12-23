# 仮想インタフェースの要素を挙げる明示的なイベント制御

[English](virtual-interface-event-control-interpretation.en.md)

<a id="explicit-event-control"></a>

## 「感度リスト」の二つの読み方

IEEE 1800-2023 の25.9は、仮想インタフェースを通して届く要素は手続き文でだけ使え、継続代入と感度リストでは使えないと定めています。`always @(posedge v.clk)` や `always_ff @(posedge v.clk)` の先頭のイベント制御がこの「感度リスト」に当たるかどうかは、明記していません。

- 読み方aでは、プロシージャの先頭にあるイベント制御をその感度リストとみなします。9.4.2.1は、カンマや `or` で区切った明示的なリストを感度リストと呼びます。9.4.2.2の注記も、`always` の先頭に置いたリストを感度リストとして扱っています。この読み方では、`v.clk` を書いた設計はコンパイル時のエラーです。
- 読み方bでは、25.9の感度リストを、`always_comb` や `@*` が推論するものと考えます。明示的なイベント制御は手続き文のタイミング制御なので、`initial` やタスクの中と同じく `v.clk` を書けます。この読み方では、設計は合法で、実行できます。

## テスト

[`test_illegal_virtual_interface_component_in_always_event_control`](../tests/ch25/test_illegal_virtual_interface_component_in_always_event_control.sv) と [`test_illegal_virtual_interface_component_in_always_ff`](../tests/ch25/test_illegal_virtual_interface_component_in_always_ff.sv) は読み方aに従い、イベント制御の行でのエラーを求めます。テストは変更せず、どちらも[読み方が割れるテストの台帳](interpretation-splits.md)に載せます。この二つのテストの不一致だけでは、シミュレータの不具合とは判断できません。

## 観測

kirimasim `053feadaa250` は読み方bに従い、[動作の一覧の D10](https://github.com/kurochan001/kirimasim/blob/053feadaa250/docs/spec/UNSPECIFIED_BEHAVIOR.ja.md) と [#208](https://github.com/kurochan001/kirimasim/issues/208) にその判断を記しています。どちらのテストも、`initial` が `v` に代入する前に待ち始めるため、時刻0に `null virtual interface` で止まり、終了コードは1です。Verilator 5.054も、この二つの設計を受け付けます。

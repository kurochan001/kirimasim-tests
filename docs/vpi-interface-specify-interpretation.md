# インターフェース内の specify と VPI

[English](vpi-interface-specify-interpretation.en.md)

<a id="interface-specify-path-ownership"></a>

## 規格上の二つの読み方

IEEE 1800-2023の37.6の図では、インターフェースからモジュールパスをたどる関係があります。37.39はインターフェースを所有者とするパスについて、`vpiInstance` がそのインターフェースを返し、互換用の `vpiModule` がNULLを返すと説明しています。

Annex A.1.6のインターフェース項目は、そこから参照する `module_common_item` を含む列挙で定義されます。Annex A.1.4では `specify_block` が `non_port_module_item` に含まれます。この構文に従うと、インターフェース内の `specify` は構文エラーになります。

汎用スイートでは、[modport の信号を端子とするパス](../tests/ch37/test_vpi_modport_specify_paths_belong_to_enclosing_module.sv)を含めて、モジュールで宣言したパスを検査します。[二つの参考入力と VPI クライアント](../tools/fixtures/vpi_interface_specify/)には、このインターフェース構文を受理する処理系向けに37.39から導いた期待値を収めています。記録した実行では、Ghost、Icarus Verilog 13.0、Verilator 5.052と5.054がこれらの入力を拒否しました。 [実行記録](../coverage/qualification/vpi-delay-ownership-20261125.json)

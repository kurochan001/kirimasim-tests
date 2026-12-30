# インターフェース内の specify と VPI

[English](vpi-interface-specify-interpretation.en.md)

<a id="interface-specify-path-ownership"></a>

## 規格上の二つの読み方

IEEE 1800-2023の37.6の図では、インターフェースからモジュールパスをたどる関係があります。37.39はインターフェースを所有者とするパスについて、`vpiInstance` がそのインターフェースを返し、互換用の `vpiModule` がNULLを返すと説明しています。

Annex A.1.6のインターフェース項目は、そこから参照する `module_common_item` を含む列挙で定義されます。Annex A.1.4では `specify_block` が `non_port_module_item` に含まれます。この構文に従うと、インターフェース内の `specify` は構文エラーになります。

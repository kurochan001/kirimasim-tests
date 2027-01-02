# 既定の減衰時間を返す VPI のプロパティ

[English](vpi-default-decay-time-interpretation.en.md)

<a id="optional-directive"></a>

## 参考の附属書に頼る値

IEEE 1800-2023 の37.5は、モジュールのプロパティとして `vpiDefDecayTime` を挙げています。既定の減衰時間を設定する手段は、附属書E.2の `` `default_decay_time `` だけです。附属書Eは参考で、そこに挙がる指令は規格の一部ではありません。指令を備えないシミュレータがどの値を返すべきかは、規格から決まりません。

- 読み方aでは、シミュレータが指令を備えると仮定します。`vpiDefDecayTime` は、各モジュールに効いている指令の値を返します。
- 読み方bでは、指令は任意の機能です。備えないシミュレータが0などの値を返しても、規格違反とは言えません。

## テスト

[`test_vpi_module_default_decay_time`](../tests/ch37/test_vpi_module_default_decay_time.sv) は読み方aに従います。120と50の指令が効く二つのモジュールを置き、それぞれの値を区別して読めることを確かめます。規格が定めていないことに頼るテストとして[台帳](interpretation-splits.md)に載せます。このテストの不一致だけでは、シミュレータの不具合とは判断できません。

この観測は、2027-01-02まで [`test_vpi_module_relations`](../tests/ch37/test_vpi_module_relations.sv) にありました。分けたことで、トップモジュール、クロッキングブロック、`alias` などの関係を、指令の有無と関係なく確かめられます。

## 観測

kirimasim 0.7.6（`52ed108f77e2`）は、指令を適用しないと警告し、どちらのモジュールでも0を返します。

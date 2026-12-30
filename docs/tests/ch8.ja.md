<a id="clause-8-classes"></a>

# 第8章：クラス

[English](ch8.md) / [日本語](ch8.ja.md)

[すべての章](README.ja.md) .テストは648本で、そのうち266本が生成されたものです。このページは、テストのメタデータから`tools/suite_catalog.py`が書きます。このページではなく、テストを編集してください。

初めて読む場合は、[実在テストを入力から期待値まで読み解く](../faq.md#q49-read-a-real-test)を参照してください。oracle欄は固定版による確認の記録です。[現在のビルドの合格を保証しない理由](../faq.md#q4-are-expected-outputs-copied-from-a-simulator)を確認してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_class_handle_argument_directions`](../../tests/ch8/test_class_handle_argument_directions.sv) |クラス変数はオブジェクトのハンドルを持ち、プロパティとメソッドを持ち、オブジェクトが入力、出力、inout、refの引数として渡されると、そのハンドルを渡す。オブジェクトのコピーではありません。| 8.2 6.15 | Verilator 5.052 ||
| [`test_class_objects_handles_and_polymorphism`](../../tests/ch8/test_class_objects_handles_and_polymorphism.sv) |クラスオブジェクトは動的に生成され、ハンドルを通してアクセスされ、オーバーライドはベースハンドルを通じて送信され、構造変数はクラスハンドルと異なります。| 8.2 8.4 8.28 | Verilator 5.052 ||
| [`test_class_objects_in_array_of_handles`](../../tests/ch8/test_class_objects_in_array_of_handles.sv) |クラス変数は null で始まり、 new でランタイムで作成されたオブジェクトのハンドルを持つ。ハンドルをコピーすると オブジェクトを共有し メソッドはハンドルを通して呼び出されます| 8.2 6.15 | Verilator 5.052 ||
| [`test_class_array_property_nonzero_range`](../../tests/ch8/test_class_array_property_nonzero_range.sv) |クラスの固定サイズ配列プロパティは、0 から始まらない範囲のすべての要素を保持します。| 8.3 7.4.5 20.7 | Verilator 5.052 ||
| [`test_class_basics`](../../tests/ch8/test_class_basics.sv) |章8：クラス| 8.3 8.4 8.12 | Icarus Verilog 13.0 ||
| [`test_class_body_parameters_local_vpi`](../../tests/ch8/test_class_body_parameters_local_vpi.sv) |クラス項目として parameter キーワードで宣言した値パラメータと型パラメータは、パラメータポートリストを持つクラスでも持たないクラスでも局所パラメータであり、クラス定義の vpiLocalParam がそれを報告する。ポートリストのパラメータは局所ではない| 8.3 37.31 |規格のみ| VPI |
| [`test_class_declaration_grammar_forms`](../../tests/ch8/test_class_declaration_grammar_forms.sv) |クラス構文はパラメータ付き仮想クラスと最終クラス、コンストラクタ引数付き拡張、実装リストと終了ラベル、各種クラスの項目とその定義子、クラス内外で宣言されたコンストラクタとその前の宣言、メソッドとプロトタイプの:initial、:extends、:finalの指定子を認めます。| 8.3 8.17 8.20 8.24 8.26 | Verilator 5.052 ||
| [`test_class_item_qualifiers_and_constraints`](../../tests/ch8/test_class_item_qualifiers_and_constraints.sv) |許可される各種修飾子を1つずつ付けた、識別子で参照するクラス項目。local randプロパティとrandcプロパティ、constプロパティ、staticプロパティ、static制約、派生クラスでオーバーライドするvirtualメソッド、および仮想クラスで宣言して派生クラスで定義するpure virtualメソッドを含む。括弧付きの配列組み込みメソッド呼出しを対象とする制約も含めて乱数化します。また、nullは定数一次式です。| 8.3 8.6 8.8 8.21 18.5 18.7 A.9.3 A.8.4 A.10 | Verilator 5.052 ||
| [`test_illegal_class_method_virtual_twice`](../../tests/ch8/test_illegal_class_method_virtual_twice.sv) |仮想限定符はクラスメソッド宣言に一度しか現れません| 8.3 |規格のみ|規格違反の設計|
| [`test_illegal_class_property_protected_and_local`](../../tests/ch8/test_illegal_class_property_protected_and_local.sv) |クラスプロパティ宣言は 保護された限定詞と ローカル限定詞を両方持つことはできません| 8.3 |規格のみ|規格違反の設計|
| [`test_illegal_class_property_rand_and_randc`](../../tests/ch8/test_illegal_class_property_rand_and_randc.sv) |クラスプロパティ宣言は rand と randc 限定詞を両方持つことはできません| 8.3 |規格のみ|規格違反の設計|
| [`test_illegal_class_property_static_twice`](../../tests/ch8/test_illegal_class_property_static_twice.sv) |静的限定語はクラスのプロパティ宣言に一度しか現れません| 8.3 |規格のみ|規格違反の設計|
| [`test_illegal_constructor_default_twice`](../../tests/ch8/test_illegal_constructor_default_twice.sv) |デフォルトキーワードはクラスコンストラクタ引数リストに 1回しか出現できません| 8.3 |規格のみ|規格違反の設計|
| [`test_illegal_override_specifier_in_interface_class`](../../tests/ch8/test_illegal_override_specifier_in_interface_class.sv) |:initial のような動的なオバーライド指定子はインタフェースクラスのメソッドに許可されていません。| 8.3 |規格のみ|規格違反の設計|
| [`test_illegal_override_specifier_outside_class`](../../tests/ch8/test_illegal_override_specifier_outside_class.sv) |:final のような動的なオバーライド指定子は クラスの外で宣言された関数には許可されません| 8.3 |規格のみ|規格違反の設計|
| [`test_illegal_pure_constraint_final`](../../tests/ch8/test_illegal_pure_constraint_final.sv) |純粋な制約は最終的な特定者で宣言できません| 8.3 |規格のみ|規格違反の設計|
| [`test_illegal_pure_virtual_method_final`](../../tests/ch8/test_illegal_pure_virtual_method_final.sv) |純粋な仮想メソッドは最終仕様で宣言できません| 8.3 |規格のみ|規格違反の設計|
| [`test_syntax_class_and_interface_class_headers`](../../tests/ch8/test_syntax_class_and_interface_class_headers.sv) |クラスヘッダには最終指定子、パラメータポートリスト、コンストラクタ引数と実装リストで拡張される、インタフェースクラスヘッダはパラメータポ ートリスト、インタフェースのクラスタイプの拡張リスト、typedef , localparam、パラメータ、空で属性付きの純粋仮想アイテムが含まれます。| 8.3 8.13 8.26.1 A.1.2 A.1.9 | Verilator 5.052 ||
| [`test_block_scoped_class_handles`](../../tests/ch8/test_block_scoped_class_handles.sv) |クラスハンドルは始点ブロックで宣言され、1つはモジュールレベルのハンドルを隠します。| 8.4 23.9 9.3.1 | Icarus Verilog 13.0 ||
| [`test_class_basic`](../../tests/ch8/test_class_basic.sv) |クラス基礎テスト| 8.4 8.6 | Icarus Verilog 13.0 ||
| [`test_class_basic_2`](../../tests/ch8/test_class_basic_2.sv) |クラスコンストラクタ、プロパティとメソッド、独立したインスタンス| 8.4 8.7 | Icarus Verilog 13.0 ||
| [`test_class_basic_edge_cases`](../../tests/ch8/test_class_basic_edge_cases.sv) |クラス基本エッジケース| 8.4 8.6 8.7 | Icarus Verilog 13.0 ||
| [`test_class_collection_leaves_foreign_allocation`](../../tests/ch8/test_class_collection_leaves_foreign_allocation.sv) |両方のクラスハンドルを外した後もC側が確保領域を管理することを確認する| 8.4 8.29 | Verilator 5.054 | DPI |
| [`test_class_compare`](../../tests/ch8/test_class_compare.sv) |テスト:クラス比較| 8.4 8.5 8.6 | Verilator 5.052 ||
| [`test_class_component_tree`](../../tests/ch8/test_class_component_tree.sv) |親から階層的な名前を構築するクラスオブジェクトの木| 8.4 8.5 7.10 | Verilator 5.052 ||
| [`test_class_edge`](../../tests/ch8/test_class_edge.sv) |クラス：構成、メソッド、ローカルメンバ、継承| 8.4 8.6 8.13 8.18 | Icarus Verilog 13.0 ||
| [`test_class_enum_property_accessors`](../../tests/ch8/test_class_enum_property_accessors.sv) |64 - bitベクトルの固定サイズのバイト配列を持つオブジェクトのメソッドは、そのプロパティを読み書きし、任意の順序で明示的な値を持つエナジーは、intに変換すると符号を保持する。| 8.4 8.5 8.6 6.19 7.4 | Verilator 5.052 ||
| [`test_class_handle_alias_and_polymorphism`](../../tests/ch8/test_class_handle_alias_and_polymorphism.sv) |クラスハンドルは共有オブジェクトを参照し、アイデンティティで比較し、抽象的なベースを通して仮想的に送信し、ダウンキャストをサポートします。| 8.4 8.28 | Verilator 5.052 ||
| [`test_class_handle_arrays_lookup`](../../tests/ch8/test_class_handle_arrays_lookup.sv) |2つのコンテナがクラスハンドルの固定サイズ配列に保持するオブジェクトは、コピーされず共有される。文字列プロパティの比較で見つけられ、一方のコンテナのメソッドによる変更は他方にも見える| 8.4 8.7 7.4 6.16 | Verilator 5.052 ||
| [`test_class_handle_default_null_and_case_equality`](../../tests/ch8/test_class_handle_default_null_and_case_equality.sv) |クラスハンドルとchandleは null で始まります。 and === と!== は同じオブジェクトに対して as == と!= を返します。同じ内容の異なるオブジェクトと null は同じ結果を返します。| 8.4 6.14 | Verilator 5.052 ||
| [`test_class_null_comparison`](../../tests/ch8/test_class_null_comparison.sv) |クラスハンドル: デフォルトは null で、null と比較して代入によってコピーされます。| 8.4 8.12 | Icarus Verilog 13.0 ||
| [`test_class_null_handle`](../../tests/ch8/test_class_null_handle.sv) |テスト: ヌルハンドル検出 (使用前にハンドルがヌルかどうかチェック)| 8.4 | Verilator 5.052 ||
| [`test_class_null_instance_access_observation`](../../tests/ch8/test_class_null_instance_access_observation.sv) |nullハンドル経由の非静的フィールドと仮想メソッドへのアクセスを観測する| 8.4 8.9 8.20 | Verilator 5.052 ||
| [`test_class_object`](../../tests/ch8/test_class_object.sv) |テストクラスオブジェクト| 8.4 8.7 | Icarus Verilog 13.0 ||
| [`test_class_prop_assign`](../../tests/ch8/test_class_prop_assign.sv) |テスト：クラスのプロパティへの代入| 8.4 8.5 8.9 | Verilator 5.052 ||
| [`test_class_register_block`](../../tests/ch8/test_class_register_block.sv) |レジスタのブロックをモデル化するクラス。読み込み、書き込み、リセット| 8.4 8.5 12.5 | Verilator 5.052 ||
| [`test_class_simple`](../../tests/ch8/test_class_simple.sv) |クラス単純テスト| 8.4 8.6 | Icarus Verilog 13.0 ||
| [`test_edge_case_classes`](../../tests/ch8/test_edge_case_classes.sv) |クラス演算のコーナーケーステスト| 8.4 8.9 8.16 8.20 | Verilator 5.052 ||
| [`test_edge_class_null_handle`](../../tests/ch8/test_edge_class_null_handle.sv) |クラスハンドルと null| 8.4 8.8 | Icarus Verilog 13.0 ||
| [`test_illegal_chandle_dereference`](../../tests/ch8/test_illegal_chandle_dereference.sv) |chandleはクラスハンドルとして 参照できません| 8.4 |規格のみ|規格違反の設計|
| [`test_illegal_chandle_increment`](../../tests/ch8/test_illegal_chandle_increment.sv) |chandleはCポインタのように増加できません| 8.4 |規格のみ|規格違反の設計|
| [`test_illegal_class_handle_assigned_unrelated_class`](../../tests/ch8/test_illegal_class_handle_assigned_unrelated_class.sv) |クラスのオブジェクトを指定するには、 クラスのオプションを指定する必要があります。関連のないクラスのオブジェクトはエラーです| 8.4 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_class_handle_equality_unrelated_classes`](../../tests/ch8/test_illegal_class_handle_equality_unrelated_classes.sv) |with == と比較したハンドルは、 それぞれのクラスが他のクラスと代入が互換性のあるクラスでなければなりません。関係のないクラスのハンドルは比較できません| 8.4 |規格のみ|規格違反の設計|
| [`test_illegal_class_handle_equality_with_int`](../../tests/ch8/test_illegal_class_handle_equality_with_int.sv) |クラスオブジェクトと比較するときは、 with == を使って int ではなく、他のクラスオブジェクトまたは null と比較する必要があります。| 8.4 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_class_handle_increment`](../../tests/ch8/test_illegal_class_handle_increment.sv) |オブジェクトハンドルは C ポインタのように増加できません| 8.4 |規格のみ|規格違反の設計|
| [`test_illegal_class_handle_relational_operator`](../../tests/ch8/test_illegal_class_handle_relational_operator.sv) |関係演算子 &lt; はオブジェクトハンドルに有効な演算子の一つではありません| 8.4 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_data_address_operator_does_not_create_chandle`](../../tests/ch8/test_illegal_data_address_operator_does_not_create_chandle.sv) |SystemVerilog変数の単項演算結果は外部ハンドルに代入できない| 8.4 |規格のみ|規格違反の設計|
| [`test_illegal_data_address_operator_does_not_create_object_handle`](../../tests/ch8/test_illegal_data_address_operator_does_not_create_object_handle.sv) |SystemVerilog変数の単項演算結果はクラスのオブジェクトハンドルに代入できない| 8.4 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_handle_arithmetic`](../../tests/ch8/test_illegal_handle_arithmetic.sv) |オブジェクトハンドルは増分のような算術演算をサポートしていません| 8.4 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_handle_cast_to_chandle`](../../tests/ch8/test_illegal_handle_cast_to_chandle.sv) |クラスオブジェクトハンドルはchandleにキャストできません| 8.4 |規格のみ|規格違反の設計|
| [`test_illegal_unrelated_handle_compare`](../../tests/ch8/test_illegal_unrelated_handle_compare.sv) |関連のないクラスのオブジェクトハンドルは 等しさのために比較できません| 8.4 |規格のみ|規格違反の設計|
| [`test_member_access_chain`](../../tests/ch8/test_member_access_chain.sv) |テスト連鎖メンバアクセス| 8.4 7.2.1 | Verilator 5.052 ||
| [`test_member_access_class`](../../tests/ch8/test_member_access_class.sv) |クラスメンバアクセスのテスト| 8.4 8.5 8.6 | Verilator 5.052 ||
| [`test_nested_member_access_2`](../../tests/ch8/test_nested_member_access_2.sv) |ネストされたメンバアクセスのテスト| 8.4 8.5 8.6 | Verilator 5.052 ||
| [`test_null_check`](../../tests/ch8/test_null_check.sv) |ヌルオブジェクトの扱いテスト| 8.4 | Verilator 5.052 ||
| [`test_null_empty_corner`](../../tests/ch8/test_null_empty_corner.sv) |空の配列、デフォルト値、nullハンドルをテストします。| 8.4 7.5 7.10 7.8 6.16 | Verilator 5.052 ||
| [`test_null_expr`](../../tests/ch8/test_null_expr.sv) |テスト null 式| 8.4 | Icarus Verilog 13.0 ||
| [`test_null_handle`](../../tests/ch8/test_null_handle.sv) |ヌルクラスハンドル操作エッジケース| 8.4 8.15 | Verilator 5.052 ||
| [`test_class_enum_and_parameters_via_handle_and_scope`](../../tests/ch8/test_class_enum_and_parameters_via_handle_and_scope.sv) |enum 定数はクラスのスコープと同様にオブジェクトハンドルを通して到達されます。クラスパラメータとローカルパラメータはハンドルを通じて公開され読み取れます。クラススコープを通じて定数式となります。| 8.5 8.18 8.23 | Verilator 5.052 ||
| [`test_class_member_access`](../../tests/ch8/test_class_member_access.sv) |IEEE 1800-2023 § 8 のテスト: クラスメンバアクセス| 8.5 8.6 8.13 | Icarus Verilog 13.0 ||
| [`test_class_prop`](../../tests/ch8/test_class_prop.sv) |クラスのプロパティテスト| 8.5 8.7 | Icarus Verilog 13.0 ||
| [`test_class_property`](../../tests/ch8/test_class_property.sv) |テストクラスのプロパティ| 8.5 8.18 | Icarus Verilog 13.0 ||
| [`test_class_scope`](../../tests/ch8/test_class_scope.sv) |テストクラスメソッドの範囲| 8.5 8.9 8.10 8.20 8.23 | Verilator 5.052 ||
| [`test_class_value_parameters_through_handles`](../../tests/ch8/test_class_value_parameters_through_handles.sv) |クラスの値パラメータと局所値パラメータは、その名前をオブジェクトハンドルで修飾して読め、そのハンドルの特殊化での値を与える| 8.5 | Verilator 5.054 ||
| [`test_illegal_handle_parameter_in_packed_dimension`](../../tests/ch8/test_illegal_handle_parameter_in_packed_dimension.sv) |オブジェクトハンドルを通して読んだクラスの値パラメータは定数式ではないので、 packed 次元の境界にできない| 8.5 |規格のみ|規格違反の設計|
| [`test_illegal_type_parameter_through_class_handle`](../../tests/ch8/test_illegal_type_parameter_through_class_handle.sv) |クラスのタイプパラメータはクラスハンドルを通じて アクセスできませんが、値パラメータは| 8.5 8.25 | Verilator 5.052 |規格違反の設計|
| [`test_nested_member_access`](../../tests/ch8/test_nested_member_access.sv) |テストケース: ネストされたクラスメンバアクセス| 8.5 8.4 | Verilator 5.052 ||
| [`test_syntax_class_item_kinds`](../../tests/ch8/test_syntax_class_item_kinds.sv) |属性、メソッド、制約、ネストされたクラス、インタフェースクラス、covergroup の前に属性を持つクラス項目;プロパティは、rand、randc、static、protected、local、const、parameter、localparam で構成されます。両方の形態の制約を外部制約ブロックで完成した制約プロトタイプ| 8.5 8.6 8.18 18.5 18.5.1 A.1.9 | Verilator 5.052 ||
| [`test_class_method`](../../tests/ch8/test_class_method.sv) |クラスメソッドは、デフォルトの構成引数を持って、プロパティを読み込み変更します。| 8.6 8.7 | Icarus Verilog 13.0 ||
| [`test_class_method_2`](../../tests/ch8/test_class_method_2.sv) |クラスメソッドテスト| 8.6 | Icarus Verilog 13.0 ||
| [`test_class_method_calls`](../../tests/ch8/test_class_method_calls.sv) |クラスメソッドテスト| 8.6 | Icarus Verilog 13.0 ||
| [`test_class_method_control_flow`](../../tests/ch8/test_class_method_control_flow.sv) |ループ、ネスト if-else、case 文から返すクラスメソッド| 8.6 13.4.1 12.8 | Icarus Verilog 13.0 ||
| [`test_class_methods`](../../tests/ch8/test_class_methods.sv) |クラスメソッド、コンストラクタデフォルト引数、継承メソッド| 8.6 8.7 8.13 | Icarus Verilog 13.0 ||
| [`test_class_methods_2`](../../tests/ch8/test_class_methods_2.sv) |クラスのインスタンス化、メソッド、構造化をテスト| 8.6 8.7 | Verilator 5.052 ||
| [`test_illegal_class_method_static_lifetime`](../../tests/ch8/test_illegal_class_method_static_lifetime.sv) |静的なメソッドとは異なり 静的な寿命を持つクラスメソッドは宣言できません| 8.6 8.10 | Verilator 5.052 |規格違反の設計|
| [`test_local_method_receiver_beats_derived_same_name_array`](../../tests/ch8/test_local_method_receiver_beats_derived_same_name_array.sv) |派生クラスに同名の配列があるときメソッド呼び出しの対象がローカルハンドルになる| 8.6 6.21 | Verilator 5.054 |出口コード|
| [`test_method_class`](../../tests/ch8/test_method_class.sv) |クラスメソッドテスト| 8.6 8.7 13.5.3 | Icarus Verilog 13.0 ||
| [`test_syntax_class_method_kinds`](../../tests/ch8/test_syntax_class_method_kinds.sv) |task、function、コンストラクタの前にメソッド修飾子を付けたクラスメソッド。ブロック項目宣言、super.new呼出し、終了ラベルを持つコンストラクタ宣言、クラス外で定義を完成させるコンストラクタプロトタイプ、ブロック外で定義するexternのtask／functionプロトタイプ、および派生クラスで実装するpure virtualのtask／functionプロトタイプを含む。| 8.6 8.7 8.14 8.21 8.24 A.1.9 | Verilator 5.052 ||
| [`test_class_construct`](../../tests/ch8/test_class_construct.sv) |クラスコンストラクタテスト| 8.7 | Icarus Verilog 13.0 ||
| [`test_class_constructor_this_and_super_order`](../../tests/ch8/test_class_constructor_this_and_super_order.sv) |これは現在のオブジェクトのプロパティを選択し、 super.new はサブクラスのボディの前に実行され、コンストラクタはシミュレーション時間を消費しません。| 8.7 8.11 8.15 8.17 | Icarus Verilog 13.0 ||
| [`test_class_local_and_protected_constructors`](../../tests/ch8/test_class_local_and_protected_constructors.sv) |コンストラクタをlocalとして宣言すると、そのクラスのstaticメソッドから呼び出せる。protectedとして宣言すると、派生クラスのコンストラクタからsuper.newで呼び出せる。| 8.7 8.18 | Verilator 5.052 ||
| [`test_class_new`](../../tests/ch8/test_class_new.sv) |クラスコンストラクタテスト| 8.7 13.5.3 | Verilator 5.052 ||
| [`test_class_new_args`](../../tests/ch8/test_class_new_args.sv) |テスト: 様々な引数タイプを持つクラスコンストラクタ| 8.7 13.5.3 | Verilator 5.052 ||
| [`test_class_property_before_initializer_observation`](../../tests/ch8/test_class_property_before_initializer_observation.sv) |派生クラスのプロパティの初期化前に基底コンストラクタへ渡る引数を観測する| 8.7 | Icarus Verilog 13.0 ||
| [`test_class_property_init_after_base_constructor`](../../tests/ch8/test_class_property_init_after_base_constructor.sv) |クラスのプロパティは、ベースコンストラクタが返ってきて、 コンストラクタの残りが実行される前に、 宣言された初期値またはデフォルト値を取得します。| 8.7 8.15 | Icarus Verilog 13.0 | x/z |
| [`test_class_property_queue_initializers_keep_element_types`](../../tests/ch8/test_class_property_queue_initializers_keep_element_types.sv) |初期化子を持つクラスのキューのプロパティの要素は、新しいオブジェクトごとにも、あとで追加した要素でも、キューの要素の型（real・shortreal・列挙・byte・構造体）を保つ| 8.7 7.10 7.10.2.7 6.12 6.19 7.2 | Verilator 5.054 ||
| [`test_class_property_string_containers_hold_full_strings`](../../tests/ch8/test_class_property_string_containers_hold_full_strings.sv) |クラスのプロパティにした文字列のキューと動的配列の要素は、初期化したものもあとで詰めたものも文字列であり、len・toupper・写しはその全体の文字列を与える| 8.7 8.9 6.16 6.16.1 6.16.4 7.5 7.10 | Verilator 5.054 ||
| [`test_illegal_constructor_delay_control`](../../tests/ch8/test_illegal_constructor_delay_control.sv) |new は関数で、ブロックしてはならないので、クラスのコンストラクタは遅延制御を含められない| 8.7 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_constructor_event_control`](../../tests/ch8/test_illegal_constructor_event_control.sv) |new は関数で、ブロックしてはならないので、クラスのコンストラクタはイベント制御を含められない| 8.7 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_constructor_wait_statement`](../../tests/ch8/test_illegal_constructor_wait_statement.sv) |new は関数で、ブロックしてはならないので、クラスのコンストラクタは wait 文を含められない| 8.7 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_static_constructor`](../../tests/ch8/test_illegal_static_constructor.sv) |コンストラクタは静的に宣言できません| 8.7 8.10 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_virtual_constructor`](../../tests/ch8/test_illegal_virtual_constructor.sv) |コンストラクタは仮想的に宣言できません| 8.7 8.20 | Verilator 5.052 |規格違反の設計|
| [`test_property_initializer_after_super_new`](../../tests/ch8/test_property_initializer_after_super_new.sv) |派生クラスのプロパティの初期化子は、ベースクラスのコンストラクタの後で、派生クラスの構造者の残りの部分の前で実行されます。| 8.7 8.17 | Icarus Verilog 13.0 ||
| [`test_syntax_class_new_assignment_targets`](../../tests/ch8/test_syntax_class_new_assignment_targets.sv) |クラス new の代入を プレーンハンドル、this.メンバ、クラススコープの静的メンバ、パッケージスコープの変数、選択された配列要素にブロックします。 new(args)、タイプされた D::new (args)、浅いコピー new h を使用します。| 8.7 8.8 8.9 8.11 8.12 A.6.2 | Verilator 5.052 ||
| [`test_a1_9_constructor_arguments_and_parameter_class_item`](../../tests/ch8/test_a1_9_constructor_arguments_and_parameter_class_item.sv) |クラスコンストラクタはコンマで区切られた tf-port 項目をデフォルト値で受け取り、クラスのパラメータ宣言は localparam である。| 8.8 8.25 A.1.9 A.10 | Verilator 5.052 ||
| [`test_class_typed_constructor_forms_and_specializations`](../../tests/ch8/test_class_typed_constructor_forms_and_specializations.sv) |コンストラクタコールはオプションの引数を持ち、そのクラスのオブジェクトを構築するためのクラスの範囲が前にある。またはパラメータ化されたクラスの特化のための式が続く。| 8.8 8.12 8.25.1 | Verilator 5.052 ||
| [`test_illegal_shallow_copy_of_non_handle`](../../tests/ch8/test_illegal_shallow_copy_of_non_handle.sv) |浅いコピーの new の後の式は オブジェクトハンドルでなければなりません| 8.8 8.12 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_typed_new_not_assignment_compatible`](../../tests/ch8/test_illegal_typed_new_not_assignment_compatible.sv) |タイプされたコンストラクタコールのクラスは ターゲットとの代入が互換性がある必要があります| 8.8 8.16 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_typed_constructor_into_base_handle`](../../tests/ch8/test_typed_constructor_into_base_handle.sv) |型付けされたコンストラクタは、ベースハンドルに直接派生オブジェクトをビルドします。| 8.8 | Verilator 5.052 ||
| [`test_class_property_initializers_of_containers_and_structures`](../../tests/ch8/test_class_property_initializers_of_containers_and_structures.sv) |クラスのstaticプロパティはinitialが動く前から初期化子の値を持ち、新しいオブジェクトごとのインスタンスプロパティもそれぞれの初期化子の値を持つ。プロパティがキュー・動的配列・整数型や文字列をキーにする連想配列・unpackedの構造体・固定配列であっても同じである| 8.9 8.7 6.8 7.5.1 7.8 7.9.1 7.10 10.9.1 10.9.2 | Verilator 5.054 ||
| [`test_class_scope_access`](../../tests/ch8/test_class_scope_access.sv) |静的クラスプロパティテスト| 8.9 8.10 8.23 | Verilator 5.052 ||
| [`test_class_singleton`](../../tests/ch8/test_class_singleton.sv) |テスト: シングルトンパターン| 8.9 8.10 8.7 | Verilator 5.052 ||
| [`test_class_static`](../../tests/ch8/test_class_static.sv) |構成されたオブジェクトを数える静的クラスプロパティ、静的メソッドを通して読み込む| 8.9 8.10 | Verilator 5.052 ||
| [`test_class_static_2`](../../tests/ch8/test_class_static_2.sv) |テスト：staticプロパティ、staticメソッド、インスタンス間の共有状態| 8.9 8.10 | Verilator 5.052 ||
| [`test_class_static_corner`](../../tests/ch8/test_class_static_corner.sv) |静的なプロパティ、メソッド、クラスレベルの状態をテスト| 8.9 8.10 8.23 | Verilator 5.052 ||
| [`test_class_static_members`](../../tests/ch8/test_class_static_members.sv) |静的クラスプロパティテスト| 8.9 8.10 | Icarus Verilog 13.0 ||
| [`test_foreach_static_members`](../../tests/ch8/test_foreach_static_members.sv) |静的キュー、動的配列、連想配列メンバを通しての反復テスト| 8.9 8.10 12.7.3 7.10 7.8 | Verilator 5.052 ||
| [`test_class_factory`](../../tests/ch8/test_class_factory.sv) |テスト: 工場パターン| 8.10 8.21 8.20 | Verilator 5.052 ||
| [`test_class_static_method`](../../tests/ch8/test_class_static_method.sv) |テスト: 静的クラスメソッド| 8.10 8.9 | Verilator 5.052 ||
| [`test_illegal_static_method_uses_property`](../../tests/ch8/test_illegal_static_method_uses_property.sv) |静的メソッドはそのクラスの非静的なプロパティを使用できません。| 8.10 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_static_virtual_method`](../../tests/ch8/test_illegal_static_virtual_method.sv) |静的クラスメソッドは仮想的に宣言できません| 8.10 | Verilator 5.052 |規格違反の設計|
| [`test_method_static`](../../tests/ch8/test_method_static.sv) |静的手法テスト| 8.10 8.9 | Verilator 5.052 ||
| [`test_static_method_through_null_handle`](../../tests/ch8/test_static_method_through_null_handle.sv) |静的メソッドと静的プロパティは、 null のクラスハンドルを通して使用できます。| 8.10 8.9 8.4 | Verilator 5.052 ||
| [`test_class_this`](../../tests/ch8/test_class_this.sv) |テスト: このキーワードの使用| 8.11 8.4 | Verilator 5.052 ||
| [`test_class_this_selects_invoking_object_members`](../../tests/ch8/test_class_this_selects_invoking_object_members.sv) |これはメソッドが呼び出されたオブジェクトのハンドルであり、 this.name は引数またはローカル変数が同じ名前のとき、そのオブジェクトのプロパティ、値パラメータまたはメソッドを選択します。| 8.11 8.5 | Verilator 5.052 ||
| [`test_class_this_super`](../../tests/ch8/test_class_this_super.sv) |これとスーパーキーワードは| 8.11 8.15 | Verilator 5.052 ||
| [`test_illegal_this_in_static_method`](../../tests/ch8/test_illegal_this_in_static_method.sv) |このハンドルは静的なクラスメソッドでは使えません| 8.11 8.10 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_type_this_outside_class`](../../tests/ch8/test_illegal_type_this_outside_class.sv) |type(this) はクラスの外で使えません| 8.11 6.23 | Verilator 5.052 |規格違反の設計|
| [`test_this_and_super_in_out_of_block_methods`](../../tests/ch8/test_this_and_super_in_out_of_block_methods.sv) |クラス宣言やブロック外のメソッド宣言 (コンストラクタと2つの関数) の中で使われる this、super、this.super は、同名の引数や派生プロパティの代わりに、現在のオブジェクトまたはそのベースクラスのプロパティを選択します。| 8.11 8.15 8.24 A.8.4 A.10 | Verilator 5.052 ||
| [`test_this_expr`](../../tests/ch8/test_this_expr.sv) |この式をテスト| 8.11 | Icarus Verilog 13.0 ||
| [`test_type_this`](../../tests/ch8/test_type_this.sv) |type(this) はサブクラスの中に含まれる クラスのタイプであり、サブクラスの名前を与えます| 8.11 6.23 |規格のみ||
| [`test_type_this_final_class_typedef`](../../tests/ch8/test_type_this_final_class_typedef.sv) |パッケージで`:final`と宣言したクラスの中で、type(this)はクラスのtypedef、varで宣言したキューのプロパティの要素の型、局所変数の型を表せ、クラスのスコープから辿るtypedefはクラスの型そのものである| 8.11 6.23 8.13 6.18 | Verilator 5.054 ||
| [`test_type_this_inherited_method_lexical_class`](../../tests/ch8/test_type_this_inherited_method_lexical_class.sv) |type(this)はそれを書いたクラスの本体のクラスを表すので、派生クラスが受け継ぐメソッドの中でも基底クラスのままである。そこでは基底クラスとの比較が成り立ち、受け継いだメソッドがtype(this)として返すハンドルは基底の型を持ち、それが非virtualのメソッドの呼出しを決めるが、virtualのメソッドは上書きしたものが動く| 8.11 6.23 8.20 | Verilator 5.054 ||
| [`test_type_this_parameterized_specialization`](../../tests/ch8/test_type_this_parameterized_specialization.sv) |パラメータ付きのクラスの中で、type(this)はそれを囲む特殊化である。その型を返すメソッドは特殊化のハンドルを返し、その型のプロパティは同じ特殊化のオブジェクトをつなぎ、特殊化ごとに自分のオブジェクトを数え、type(this)は自分の特殊化には一致するが別の特殊化には一致しない| 8.11 6.23 8.25 | Verilator 5.054 ||
| [`test_assign_class`](../../tests/ch8/test_assign_class.sv) |クラス代入テスト| 8.12 8.4 | Icarus Verilog 13.0 ||
| [`test_class_copy`](../../tests/ch8/test_class_copy.sv) |8.13 のクラスコピー (§)| 8.12 | Verilator 5.052 ||
| [`test_class_copy_2`](../../tests/ch8/test_class_copy_2.sv) |テスト: クラスコピー法| 8.12 8.7 | Verilator 5.052 ||
| [`test_class_copy_3`](../../tests/ch8/test_class_copy_3.sv) |値と固定サイズの配列メンバをコピーするユーザー作成のコピーメソッド| 8.12 8.7 | Verilator 5.052 ||
| [`test_class_copy_corner`](../../tests/ch8/test_class_copy_corner.sv) |浅いコピー、深いコピー、クローンパターンをテスト| 8.12 8.21 | Verilator 5.052 ||
| [`test_class_shallow_copy_covergroup_handles`](../../tests/ch8/test_class_shallow_copy_covergroup_handles.sv) |shallow copy は covergroup オブジェクトにハンドルを持つプロパティをコピーします。 つまり、両方のオブジェクトが covergroup を共有しますが、埋め込み covergroup のハンドルをコピー中に null にします。| 8.12 19.4 | Verilator 5.052 ||
| [`test_class_shallow_copy_members_type_no_constructor`](../../tests/ch8/test_class_shallow_copy_members_type_no_constructor.sv) |ハンドルに続くnewは、コンストラクタや宣言時初期化式を実行せず、変換元の動的クラスの別オブジェクトを作る。すべてのプロパティをコピーし、ハンドルのプロパティが参照するオブジェクトは共有する| 8.12 | Verilator 5.052 ||
| [`test_class_shallow_copy_random_state`](../../tests/ch8/test_class_shallow_copy_random_state.sv) |シャローコピーはランダムナンバー生成器の状態、 rand_modeとconstraint_modeの設定、 ソースオブジェクトの randcサイクルを引き継ぎ、 両方のオブジェクトを同じ値にランダム化します。| 8.12 18.4.2 18.8 18.9 | Verilator 5.052 ||
| [`test_copy_obj`](../../tests/ch8/test_copy_obj.sv) |テストオブジェクトのコピー| 8.12 | Icarus Verilog 13.0 ||
| [`test_illegal_typed_constructor_shallow_copy`](../../tests/ch8/test_illegal_typed_constructor_shallow_copy.sv) |タイプされたコンストラクタコールは浅いコピーには使えません| 8.12 8.8 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_shallow_copy_array_properties`](../../tests/ch8/test_shallow_copy_array_properties.sv) |newによるシャローコピーは、動的配列、キュー、および固定サイズ配列のプロパティの要素をコピーする| 8.12 7.5 7.10 | Verilator 5.052 ||
| [`test_shallow_copy_operand_handle_forms`](../../tests/ch8/test_shallow_copy_operand_handle_forms.sv) |シャローコピーのオペランドは、クラス変数、関数コール、配列要素、他のオブジェクトのプロパティなどのオブジェクトハンドルに値を値付ける式である。それぞれのコピーはハンドルが指定したオブジェクトの プロパティを持つ新しいオブジェクトです| 8.12 A.2.4 A.10 | Verilator 5.052 ||
| [`test_class_extends`](../../tests/ch8/test_class_extends.sv) |テストクラス拡張| 8.13 8.20 8.22 |規格のみ||
| [`test_class_extends_2`](../../tests/ch8/test_class_extends_2.sv) |テスト: クラス継承が拡張| 8.13 8.14 8.20 8.22 | Verilator 5.052 ||
| [`test_class_inherit`](../../tests/ch8/test_class_inherit.sv) |テスト: extends, super.new, メソッドオーバーライド, 親参照| 8.13 8.15 8.20 | Verilator 5.052 ||
| [`test_class_inherit_edge_cases`](../../tests/ch8/test_class_inherit_edge_cases.sv) |テスト: クラス継承エッジケース| 8.13 8.15 6.8 | Icarus Verilog 13.0 ||
| [`test_class_inheritance`](../../tests/ch8/test_class_inheritance.sv) |テストクラス継承| 8.13 8.20 8.22 |規格のみ||
| [`test_class_inheritance_2`](../../tests/ch8/test_class_inheritance_2.sv) |仮想メソッドのオーバーライドをベースクラスハンドルを通して見る| 8.13 8.20 | Verilator 5.052 ||
| [`test_class_inheritance_3`](../../tests/ch8/test_class_inheritance_3.sv) |テスト: クラス拡張、スーパーコール、仮想メソッド| 8.13 8.15 8.20 | Verilator 5.052 ||
| [`test_class_inheritance_corner`](../../tests/ch8/test_class_inheritance_corner.sv) |単一レベルと多重レベルの継承、メソッドのオーバーライド、スーパーバイザをテストします。| 8.13 8.15 8.20 8.21 | Verilator 5.052 ||
| [`test_class_inheritance_virtual_super`](../../tests/ch8/test_class_inheritance_virtual_super.sv) |クラス継承、スーパー、仮想メソッドのオーバーライド| 8.13 8.15 8.20 |規格のみ||
| [`test_class_multilevel_inheritance`](../../tests/ch8/test_class_multilevel_inheritance.sv) |多重レベル継承明示的に super.new () を呼び出さないコンストラクタ| 8.13 8.17 | Icarus Verilog 13.0 ||
| [`test_final_class_and_method`](../../tests/ch8/test_final_class_and_method.sv) |:final で宣言されたクラスは他のクラスを拡張して使用することができ、 :final で 宣言されたメソッドは他のメソッドと同様に継承され呼び出されます。| 8.13 8.20 | Verilator 5.052 ||
| [`test_final_class_parameterized_implements`](../../tests/ch8/test_final_class_parameterized_implements.sv) |`:final`と宣言したクラスは、パッケージの中でパラメータを持ち、抽象クラスを継承し、インタフェースクラスを実装できる。その特殊化はそれぞれ自分のstatic変数を持ち、そのオブジェクトは抽象基底とインタフェースクラスのハンドルを通して使われる| 8.13 8.3 8.25 8.26 8.21 | Verilator 5.054 ||
| [`test_illegal_class_extends_two_classes`](../../tests/ch8/test_illegal_class_extends_two_classes.sv) |クラスは単一のベースクラスを拡張します2つのクラスを拡張するのは規格違反です| 8.13 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_final_class_extended`](../../tests/ch8/test_illegal_final_class_extended.sv) |:final と宣言されたクラスは拡張できません| 8.13 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_final_class_extends`](../../tests/ch8/test_illegal_final_class_extends.sv) |決定宣言されたクラスは 延長できません| 8.13 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_final_class_specialization_extended`](../../tests/ch8/test_illegal_final_class_specialization_extended.sv) |`:final`と宣言したパラメータ付きのクラスは、どの特殊化を通しても継承できない| 8.13 8.25 | Verilator 5.054 |規格違反の設計|
| [`test_illegal_final_derived_class_in_package_extended`](../../tests/ch8/test_illegal_final_derived_class_in_package_extended.sv) |それ自身が基底クラスを継承する`:final`のクラスをパッケージで宣言すると、パッケージで修飾した名前でも継承できないが、その基底クラスは継承できる| 8.13 26.3 | Verilator 5.054 |規格違反の設計|
| [`test_lrm_class_inheritance_8`](../../tests/ch8/test_lrm_class_inheritance_8.sv) |クラス継承と多型のエッジケース| 8.13 8.15 8.20 8.21 | Verilator 5.052 ||
| [`test_base_handle_redeclared_members_and_virtual_dispatch`](../../tests/ch8/test_base_handle_redeclared_members_and_virtual_dispatch.sv) |クラスハンドルを導出オブジェクトに渡すと、再宣言されたプロパティと非仮想メソッドはベースクラスに解決され、仮想メソッドだけが導出されたオバーライドを呼び出す。| 8.14 8.20 | Verilator 5.052 ||
| [`test_base_this_hidden_associative_array_on_derived_instance`](../../tests/ch8/test_base_this_hidden_associative_array_on_derived_instance.sv) |基底メソッドは、派生オブジェクト内で同名のキューに隠れた基底側の連想配列を更新する| 8.14 8.18 7.8 | Verilator 5.054 |出口コード|
| [`test_class_super`](../../tests/ch8/test_class_super.sv) |テスト: super キーワードの使用| 8.15 8.20 8.13 | Icarus Verilog 13.0 ||
| [`test_class_super_hidden_members_and_implicit_super_new`](../../tests/ch8/test_class_super_hidden_members_and_implicit_super_new.sv) |すべてのプロパティ、メソッド、値パラメータ、 ローカルパラメータをベースクラスにアクセスします。 派生クラスが隠し、ベースが継承するものも含まれます。 super.new がないコンストラクタは、ベースコンストラクタのデフォルトの引数を使って挿入されます。| 8.15 8.7 | Verilator 5.052 ||
| [`test_constructor_default_argument`](../../tests/ch8/test_constructor_default_argument.sv) |派生クラスコンストラクタの引数リストにおけるデフォルトキーワードは、スーパークラスコンストラクタにおける引数の順序、タイプ、デフォルト値を表し、一度だけ出現する。引数のないコールは デフォルトのスーパークラスを取得し 引数のあるコールは その順番で返します| 8.15 8.16 A.10 |規格のみ||
| [`test_illegal_super_new_not_first`](../../tests/ch8/test_illegal_super_new_not_first.sv) |コンストラクタの最初の文に super.new を呼び出す必要があります。| 8.15 8.17 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_super_parameter_in_packed_dimension`](../../tests/ch8/test_illegal_super_parameter_in_packed_dimension.sv) |super で読んだ基底クラスの値パラメータは定数式ではないので、 packed 次元の境界にできない| 8.15 |規格のみ|規格違反の設計|
| [`test_illegal_super_super_member`](../../tests/ch8/test_illegal_super_super_member.sv) |スーパーはクラス1レベルまでしか 達成できないsuper.super 以上のクラスに到達するのは規格違反です| 8.15 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_cast_class`](../../tests/ch8/test_cast_class.sv) |クラスのキャストのテスト| 8.16 6.24.2 | Verilator 5.052 ||
| [`test_cast_complex_patterns`](../../tests/ch8/test_cast_complex_patterns.sv) |複雑なネストパターンを持つ $cast| 8.16 6.24.2 7.5 | Verilator 5.052 ||
| [`test_class_cast`](../../tests/ch8/test_class_cast.sv) |テスト：クラスキャスト$cast| 8.16 6.24.2 8.20 | Verilator 5.052 ||
| [`test_class_cast_edge_cases`](../../tests/ch8/test_class_cast_edge_cases.sv) |試験：クラスキャストエッジケース| 8.16 6.24.2 | Verilator 5.052 ||
| [`test_class_cast_forms_null_and_failures`](../../tests/ch8/test_class_cast_forms_null_and_failures.sv) |クラスハンドルの$castを、格納先を先頭にして関数またはタスクとして呼ぶと、アップキャスト、派生オブジェクトを指すハンドルのダウンキャスト、リテラルnullでは成功して代入する。それ以外では、無関係なクラスのnullハンドルも含め、関数形式は0で失敗し、代入しない| 8.16 6.24.2 | Verilator 5.052 ||
| [`test_class_cast_task_failure_reports_error`](../../tests/ch8/test_class_cast_task_failure_reports_error.sv) |ターゲットクラスではなくベースクラスのオブジェクトを参照するクラスハンドル上のタスクとして呼び出された $cast はランタイムエラーで失敗しました| 8.16 6.24.2 | Verilator 5.052 ||
| [`test_dynamic_cast`](../../tests/ch8/test_dynamic_cast.sv) |配役・キャスティング| 8.16 6.24.2 |規格のみ||
| [`test_illegal_base_handle_assigned_to_derived`](../../tests/ch8/test_illegal_base_handle_assigned_to_derived.sv) |クラスハンドルはサブクラス変数に直接割り当てられませんが、$castは割り当てられます。| 8.16 6.24.2 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_same_named_class_cast_preserves_package_identity`](../../tests/ch8/test_same_named_class_cast_preserves_package_identity.sv) |異なるパッケージにある同名クラスをキャストで別の型として扱う| 8.16 26.3 6.24.2 | Verilator 5.054 |出口コード|
| [`test_system_cast`](../../tests/ch8/test_system_cast.sv) |テスト$cast：動的な型キャスト| 8.16 6.24.2 | Verilator 5.052 ||
| [`test_type_check`](../../tests/ch8/test_type_check.sv) |タイプチェックテスト| 8.16 6.24.2 | Verilator 5.052 ||
| [`test_class_constructor_default_argument_expansion`](../../tests/ch8/test_class_constructor_default_argument_expansion.sv) |派生クラスのコンストラクタ引数リスト内のdefaultは、順序・方向・型・名前・既定値を含む基底コンストラクタの引数リスト全体を表します。その直後の引数はlogic型のinputになり、super.newを持たないコンストラクタにはsuper.new (default)が入ります。| 8.17 |規格のみ||
| [`test_constructor_default_empty_and_inout`](../../tests/ch8/test_constructor_default_empty_and_inout.sv) |コンストラクタの引数並びの`default`は、基底クラスのコンストラクタに引数がないとき（基底クラスに暗黙のコンストラクタしかないときや、派生クラスが`default`付きのextendsを使うときも）何にも展開されず、基底クラスのコンストラクタのinoutの引数はinoutのままにする| 8.17 8.7 |規格のみ||
| [`test_constructor_default_parameterized_superclass`](../../tests/ch8/test_constructor_default_parameterized_superclass.sv) |派生クラスがパラメータ付きのクラスの特殊化を継承するとき、コンストラクタの引数並びの`default`とextends指定の`default`は、その特殊化のコンストラクタの引数に展開され、その型はパラメータに与えた型になる| 8.17 8.25 |規格のみ||
| [`test_constructor_default_through_implicit_constructor`](../../tests/ch8/test_constructor_default_through_implicit_constructor.sv) |`default`だけを引数にして基底を継承し、コンストラクタを持たないクラスは、基底のコンストラクタの引数・名前・既定値を持つ暗黙のコンストラクタを得て、その下のfinalのクラスのコンストラクタの`default`も同じ引数に展開される| 8.17 8.13 |規格のみ||
| [`test_illegal_constructor_default_name_conflict`](../../tests/ch8/test_illegal_constructor_default_name_conflict.sv) |明示的な構成引数はデフォルトが使われるときは スーパークラス構成引数と名前を共有できません| 8.17 |規格のみ|規格違反の設計|
| [`test_illegal_constructor_default_outside_subclass`](../../tests/ch8/test_illegal_constructor_default_outside_subclass.sv) |標準のコンストラクタ引数キーワードはサブクラスでのみ有効です| 8.17 |規格のみ|規格違反の設計|
| [`test_illegal_constructor_default_repeated`](../../tests/ch8/test_illegal_constructor_default_repeated.sv) |構成引数リストにはデフォルトキーワードが二度と含まれない| 8.17 |規格のみ|規格違反の設計|
| [`test_illegal_default_depends_on_local_member`](../../tests/ch8/test_illegal_default_depends_on_local_member.sv) |ローカルメンバを参照するデフォルト式は 規格違反です| 8.17 |規格のみ|規格違反の設計|
| [`test_illegal_extends_default_without_default_argument`](../../tests/ch8/test_illegal_extends_default_without_default_argument.sv) |extends(default)を使う場合、ユーザーのコンストラクタ引数リストにdefaultが必要である| 8.17 |規格のみ|規格違反の設計|
| [`test_illegal_super_default_without_expansion`](../../tests/ch8/test_illegal_super_default_without_expansion.sv) |コンストラクタ引数リストがデフォルトを使用しない場合は super.new (デフォルト) は不正です。| 8.17 |規格のみ|規格違反の設計|
| [`test_illegal_super_new_default_with_extends_default`](../../tests/ch8/test_illegal_super_new_default_with_extends_default.sv) |extends指定が`default`だけを引数に持つとき、派生クラスのコンストラクタはそこからsuper.new（default）を得るので、自分でsuper.newを呼んではならず、super.new（default）としても呼べない| 8.17 |規格のみ|規格違反の設計|
| [`test_illegal_super_new_default_without_default`](../../tests/ch8/test_illegal_super_new_default_without_default.sv) |super.new (デフォルト) はコンストラクタの引数リストにデフォルトを必要とします。| 8.17 |規格のみ|規格違反の設計|
| [`test_illegal_super_new_with_extends_arguments`](../../tests/ch8/test_illegal_super_new_with_extends_arguments.sv) |クラスの構成要素は super.new を呼び出す必要がありません| 8.17 | Verilator 5.052 |規格違反の設計|
| [`test_super_new_default`](../../tests/ch8/test_super_new_default.sv) |構成要素の引数リストのデフォルトは、スーパークラス構成要素の 引数を受け取り、super.new (デフォルト) はそれらを渡し、default と拡張すると、暗黙的な構成要素に同じ引数を与えます。| 8.17 8.15 |規格のみ||
| [`test_class_inherited_method_uses_base_local`](../../tests/ch8/test_class_inherited_method_uses_base_local.sv) |自分のクラスの local プロパティを使う非 local のメソッドは継承され、派生クラスのオブジェクトで呼ぶと、同名の派生クラスのプロパティではなく、各オブジェクトのその local プロパティを読み書きする| 8.18 | Icarus Verilog 13.0 ||
| [`test_class_local_protected_access_and_modifier_order`](../../tests/ch8/test_class_local_protected_access_and_modifier_order.sv) |ローカルメンバはそのクラスのメソッドにより使用されます。 また、他のインスタンスで継承メソッドを通して、プロテクトされたメンバはサブクラスにより使用されます、 ローカル、プロテクト、静的、コンスト、仮想の修飾子は任意の順序で書くことができます。| 8.18 | Verilator 5.052 ||
| [`test_class_protected_members_in_subclasses`](../../tests/ch8/test_class_protected_members_in_subclasses.sv) |protected のプロパティと protected のメソッドは派生クラスに継承されて派生クラスから見えるので、1 段下と 2 段下の派生クラスのメソッドはそのプロパティを読み書きし、そのメソッドを呼べる| 8.18 | Verilator 5.054 ||
| [`test_illegal_local_member_from_subclass`](../../tests/ch8/test_illegal_local_member_from_subclass.sv) |local プロパティは派生クラスの中では見えないので、派生クラスのメソッドはそれを参照できない。継承した非 local のメソッドは引き続き参照できる| 8.18 | Verilator 5.054 |規格違反の設計|
| [`test_illegal_local_member_outside`](../../tests/ch8/test_illegal_local_member_outside.sv) |ローカルクラスのプロパティはクラスの外からアクセスできません| 8.18 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_local_protected_member`](../../tests/ch8/test_illegal_local_protected_member.sv) |メンバは 地元と保護を兼ねてはいけません| 8.18 |規格のみ|規格違反の設計|
| [`test_illegal_protected_member_outside`](../../tests/ch8/test_illegal_protected_member_outside.sv) |protected プロパティは派生クラスからは見えるが、そのクラスと派生クラスの外のコードからは隠されているので、モジュールはハンドルを通してそれを読めない| 8.18 | Verilator 5.054 |規格違反の設計|
| [`test_class_const_global_and_instance_properties`](../../tests/ch8/test_class_const_global_and_instance_properties.sv) |constクラスプロパティは、宣言時に値を指定すればグローバル定数で、staticにもできる。コンストラクタで1回代入する場合は、各オブジェクトに固有の値を持つインスタンス定数となる| 8.19 | Verilator 5.052 ||
| [`test_class_const_properties`](../../tests/ch8/test_class_const_properties.sv) |定数は、定義の中で値を取る。| 8.19 8.9 | Verilator 5.052 ||
| [`test_illegal_const_property_assigned_twice`](../../tests/ch8/test_illegal_const_property_assigned_twice.sv) |宣言時に初期化しない const プロパティには、コンストラクタ内で一度だけ代入できる。| 8.19 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_const_static_instance_constant`](../../tests/ch8/test_illegal_const_static_instance_constant.sv) |初期値がない const クラスのプロパティであるインスタンス定数は 静的に宣言できません| 8.19 8.9 |規格のみ|規格違反の設計|
| [`test_illegal_global_constant_assigned_in_constructor`](../../tests/ch8/test_illegal_global_constant_assigned_in_constructor.sv) |初期値を持つクラス定数は、コンストラクタにおいても割り当てることができません。| 8.19 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_instance_constant_assigned_in_method`](../../tests/ch8/test_illegal_instance_constant_assigned_in_method.sv) |クラスのインスタンス定数へ代入できるのは、コンストラクタ内だけである| 8.19 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_instance_constant_assigned_twice`](../../tests/ch8/test_illegal_instance_constant_assigned_twice.sv) |コンストラクタにインスタンス定数を 1回だけ代入することができ、 2回目の代入は規格違反です| 8.19 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_static_instance_const_member`](../../tests/ch8/test_illegal_static_instance_const_member.sv) |インスタンス定数クラスのプロパティは静的に宣言できません| 8.19 |規格のみ|規格違反の設計|
| [`test_illegal_static_instance_constant`](../../tests/ch8/test_illegal_static_instance_constant.sv) |クラスのインスタンス定数は静的に宣言できません| 8.19 8.9 |規格のみ|規格違反の設計|
| [`test_callback_basic`](../../tests/ch8/test_callback_basic.sv) |クラスと仮想メソッドから構築されたユーザーが書いたコールバックパターン| 8.20 8.10 7.10 | Verilator 5.052 ||
| [`test_callback_chain`](../../tests/ch8/test_callback_chain.sv) |ユーザーが書いた複数のコールバックをベースクラスハンドルを通して順番に呼び出す| 8.20 7.10 | Verilator 5.052 ||
| [`test_callback_enable_disable`](../../tests/ch8/test_callback_enable_disable.sv) |ユーザーが書いたコールバックオブジェクトを有効/無効にする| 8.20 7.10 | Verilator 5.052 ||
| [`test_class_polymorphic_access`](../../tests/ch8/test_class_polymorphic_access.sv) |派生オブジェクトへのベースクラスハンドルを通して呼び出す仮想メソッド| 8.20 8.22 | Verilator 5.052 ||
| [`test_class_polymorphism`](../../tests/ch8/test_class_polymorphism.sv) |クラス多型（§ 8.20）| 8.20 | Verilator 5.052 ||
| [`test_class_polymorphism_2`](../../tests/ch8/test_class_polymorphism_2.sv) |クラス多型性テスト| 8.20 8.22 | Verilator 5.052 ||
| [`test_class_virtual_dispatch_and_initial`](../../tests/ch8/test_class_virtual_dispatch_and_initial.sv) |仮想ベースメソッドは最近のオバーライドに ディスパッチされます 非仮想メソッドの初期オバーライドは静的に残ります| 8.20 8.26 |規格のみ||
| [`test_class_virtual_edge_cases`](../../tests/ch8/test_class_virtual_edge_cases.sv) |テスト：クラス仮想手法エッジケース| 8.20 | Verilator 5.052 ||
| [`test_class_virtual_override_of_nonvirtual_and_initial`](../../tests/ch8/test_class_virtual_override_of_nonvirtual_and_initial.sv) |仮想メソッドは非仮想メソッドを上書きし、キーワードなしの後の上書きでも仮想であり、上書きは仮想メソッドのプロトタイプに従い、:initialで宣言されたメソッドはそれによって仮想化されないので、その非仮想上書きはハンドルタイプによって選択されます。| 8.20 | Verilator 5.052 ||
| [`test_class_virtual_param`](../../tests/ch8/test_class_virtual_param.sv) |仮想メソッドオーバーライドとタイプパラメータを持つパラメータ化クラス| 8.20 8.25 | Verilator 5.052 ||
| [`test_final_method_not_virtual_vpi`](../../tests/ch8/test_final_method_not_virtual_vpi.sv) |final 指定子はメソッドを virtual にしないので、virtual なしで宣言した final のメソッドでは、新しいものも非 virtual のメソッドを上書きするものも vpiVirtual が FALSE であり、virtual かつ final と宣言したものでは TRUE である| 8.20 37.41 |規格のみ| VPI |
| [`test_illegal_extends_nonvirtual_method`](../../tests/ch8/test_illegal_extends_nonvirtual_method.sv) |extends とマークされたメソッドはベースクラスの仮想メソッドを上書きしなければなりません| 8.20 |規格のみ|規格違反の設計|
| [`test_illegal_final_method_overridden`](../../tests/ch8/test_illegal_final_method_overridden.sv) |:final で宣言されたメソッドはサブクラスで上書きできません。| 8.20 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_final_pure_virtual`](../../tests/ch8/test_illegal_final_pure_virtual.sv) |純粋な仮想メソッドは宣言できません:final| 8.20 8.21 |規格のみ|規格違反の設計|
| [`test_illegal_initial_method_overrides_pure_virtual`](../../tests/ch8/test_illegal_initial_method_overrides_pure_virtual.sv) |:initial と宣言されたメソッドは 抽象ベースクラスの 純粋仮想メソッドを上書きすることもできません| 8.20 8.21 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_initial_method_overrides_virtual`](../../tests/ch8/test_illegal_initial_method_overrides_virtual.sv) |:initial と宣言されたメソッドは ベースクラスの仮想メソッドを上書きできません| 8.20 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_method_extends_followed_by_initial_in_single_declaration`](../../tests/ch8/test_illegal_method_extends_followed_by_initial_in_single_declaration.sv) |一つの宣言で上書き指定に続けて初期宣言の指定を置けない| 8.20 A.2.7 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_method_extends_without_base`](../../tests/ch8/test_illegal_method_extends_without_base.sv) |:extends で宣言されたメソッドはベースクラスの仮想メソッドを上書きしなければなりません。| 8.20 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_method_initial_and_extends`](../../tests/ch8/test_illegal_method_initial_and_extends.sv) |:initialと:extendsの両方を宣言できません。| 8.20 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_method_initial_overrides`](../../tests/ch8/test_illegal_method_initial_overrides.sv) |:initial で宣言されたメソッドは仮想メソッドを上書きできません。| 8.20 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_method_initial_with_extends_specifier`](../../tests/ch8/test_illegal_method_initial_with_extends_specifier.sv) |:initialと:extendsは同時に使えませんが、:finalはどちらかの後に付けることができます。| 8.20 8.3 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_nonvirtual_final_method_overridden`](../../tests/ch8/test_illegal_nonvirtual_final_method_overridden.sv) |:final を宣言したメソッドは 仮想ではないサブクラスでも 上書きできません| 8.20 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_override_argument_type_mismatch`](../../tests/ch8/test_illegal_override_argument_type_mismatch.sv) |仮想関数のオバーライドは 基本プロトタイプの引数タイプを持たなければなりません| 8.20 |規格のみ|規格違反の設計|
| [`test_illegal_override_default_presence`](../../tests/ch8/test_illegal_override_default_presence.sv) |仮想のオバーライドは プロトタイプが持っているデフォルト式を 必ず持つ必要があります| 8.20 |規格のみ|規格違反の設計|
| [`test_illegal_override_return_type_mismatch`](../../tests/ch8/test_illegal_override_return_type_mismatch.sv) |仮想関数のオバーライドは 対応するタイプまたは派生クラスタイプを返さなければなりません| 8.20 |規格のみ|規格違反の設計|
| [`test_illegal_pure_virtual_final`](../../tests/ch8/test_illegal_pure_virtual_final.sv) |純粋な仮想手法は 決定的とは言えません| 8.20 |規格のみ|規格違反の設計|
| [`test_illegal_virtual_final_method_overridden_in_subclass`](../../tests/ch8/test_illegal_virtual_final_method_overridden_in_subclass.sv) |:final で宣言された仮想メソッドはサブクラスで上書きできません。 2レベル下のクラスでも、virtual というキーワードがない場合は| 8.20 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_virtual_override_changes_argument_direction`](../../tests/ch8/test_illegal_virtual_override_changes_argument_direction.sv) |仮想メソッドをオーバーライドするときに参照仮引数を入力仮引数に変えることはできない| 8.20 13.5.2 |規格のみ|規格違反の設計|
| [`test_method_initial_extends`](../../tests/ch8/test_method_initial_extends.sv) |:initial で宣言されたメソッドはメソッドを開始し、他のメソッドを上書きしません。 :extends で宣言された メソッドは仮想メソッドを上 書きし、自身が仮想です。| 8.20 | Verilator 5.052 ||
| [`test_method_initial_final_and_extends_final_are_independently_legal`](../../tests/ch8/test_method_initial_final_and_extends_final_are_independently_legal.sv) |同じ派生クラスの別メソッドでは初期宣言と上書きの指定それぞれに最終指定を加えられる| 8.20 | Verilator 5.052 ||
| [`test_method_virtual`](../../tests/ch8/test_method_virtual.sv) |仮想手法テスト| 8.20 8.15 | Verilator 5.052 ||
| [`test_package_virtual_calls_preserve_module_string_updates`](../../tests/ch8/test_package_virtual_calls_preserve_module_string_updates.sv) |順に呼び出した3つの仮想メソッドが、同じモジュール変数の文字列に追記する| 8.20 23.9 10.4.1 | Verilator 5.054 |出口コード|
| [`test_virt_method`](../../tests/ch8/test_virt_method.sv) |仮想メソッドをテスト| 8.20 8.14 | Verilator 5.052 ||
| [`test_virtual_method`](../../tests/ch8/test_virtual_method.sv) |テスト仮想メソッド| 8.20 | Verilator 5.052 ||
| [`test_virtual_prototype_protected_and_const_reference`](../../tests/ch8/test_virtual_prototype_protected_and_const_reference.sv) |オーバーライドは保護された仮想メソッドのプロトタイプと定数参照の仮引数を保つ| 8.20 13.5.2 | Verilator 5.054 ||
| [`test_abstract_class_basic`](../../tests/ch8/test_abstract_class_basic.sv) |二つの派生クラスで実装された純粋仮想メソッドを持つ抽象クラス| 8.21 8.20 | Verilator 5.052 ||
| [`test_abstract_class_chain_and_handle_array`](../../tests/ch8/test_abstract_class_chain_and_handle_array.sv) |具象クラスを拡張して、pure virtualメソッドを追加したり、メソッドをpureとして上書きしたりする抽象（virtual）クラスを定義できます。抽象クラスから抽象クラスも派生でき、抽象クラス型の変数・配列は派生クラスのオブジェクトを保持できます。| 8.21 8.22 | Verilator 5.052 ||
| [`test_class_abstract`](../../tests/ch8/test_class_abstract.sv) |8.21 の抽象クラス| 8.21 | Verilator 5.052 ||
| [`test_class_abstract_2`](../../tests/ch8/test_class_abstract_2.sv) |抽象クラスの使用| 8.21 8.20 8.9 | Verilator 5.052 ||
| [`test_class_virtual`](../../tests/ch8/test_class_virtual.sv) |テスト: 仮想クラス宣言| 8.21 8.20 | Verilator 5.052 ||
| [`test_class_virtual_2`](../../tests/ch8/test_class_virtual_2.sv) |テスト：仮想クラス（抽象化）、仮想手法、ベースハンドルを介した多型| 8.21 8.20 | Verilator 5.052 ||
| [`test_illegal_abstract_class_new`](../../tests/ch8/test_illegal_abstract_class_new.sv) |抽象 (仮想) クラスのオブジェクトは構築できません| 8.21 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_concrete_class_missing_pure_method`](../../tests/ch8/test_illegal_concrete_class_missing_pure_method.sv) |抽象クラスから派生した非抽象クラスは それが継承するすべての純粋仮想メソッドを実装しなければなりません| 8.21 8.26 | Verilator 5.052 |規格違反の設計|
| [`test_class_scope_base_members_from_derived`](../../tests/ch8/test_class_scope_base_members_from_derived.sv) |派生クラスの内部では、base_class::name はベースクラスの公開と保護されたプロパティとメソッドを選択します。派生クラスが隠しているものも含めて| 8.23 |規格のみ||
| [`test_class_scope_nested_class_and_static_access`](../../tests/ch8/test_class_scope_nested_class_and_static_access.sv) |クラスの範囲演算子は静的なプロパティを読み書きし、静的なメソッドを呼び出し、enum 定数、typedefs、ネストされたクラスとパラメータを名付け、クラスの外部から静的なイベントをトリガーします。ネストされたクラスは、外部クラスの静的なメンバを限定なしに使用し、ハンドルを通してローカルメンバを使用します。| 8.23 | Verilator 5.052 ||
| [`test_illegal_forward_class_scope_prefix_in_variable_declaration`](../../tests/ch8/test_illegal_forward_class_scope_prefix_in_variable_declaration.sv) |まだ不完全な前向きクラスをスコープ解像度演算子で選択したタイプは、typedef 、タイプ演算子またはタイプパラメータ代入でのみ使用できます。| 8.23 8.27 |規格のみ|規格違反の設計|
| [`test_illegal_interface_typedef_scope_prefix_in_variable_declaration`](../../tests/ch8/test_illegal_interface_typedef_scope_prefix_in_variable_declaration.sv) |クラスタイプをインタフェースベースの typedef で与えられた場合、スコープ解像度演算子を持つタイプは typedef 、タイプ演算子またはタイプパラメータ代入でのみ使用できます。| 8.23 6.18 |規格のみ|規格違反の設計|
| [`test_illegal_nested_class_unqualified_outer_property`](../../tests/ch8/test_illegal_nested_class_unqualified_outer_property.sv) |内包クラスは外部クラスの暗黙のハンドルを持たないので、ハンドルなしで非静的な外部プロパティを名付けることはできません。| 8.23 |規格のみ|規格違反の設計|
| [`test_illegal_scope_prefix_is_class_variable`](../../tests/ch8/test_illegal_scope_prefix_is_class_variable.sv) |左のオペランドはクラス変数ではありません| 8.23 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_scope_prefix_typedef_not_class`](../../tests/ch8/test_illegal_scope_prefix_typedef_not_class.sv) |typedef covergroup の名前は、スコープ解決演算子がクラスまたはタイプに解決する前に必要です。| 8.23 6.18 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_type_parameter_scope_prefix_in_variable_declaration`](../../tests/ch8/test_illegal_type_parameter_scope_prefix_in_variable_declaration.sv) |型パラメータプレフィックスに scope resolution 演算子を付けて選択した型は typedef 型演算子または型パラメータ代入にのみ使用できます| 8.23 6.20.3 |規格のみ|規格違反の設計|
| [`test_nested_class_access`](../../tests/ch8/test_nested_class_access.sv) |クラス内で宣言したクラスは、外部からスコープ解決演算子で利用できます。外側クラスのstatic・localメンバを使用でき、非staticメンバにはハンドル経由でアクセスします。また、2つの外側クラスがそれぞれ同名の入れ子クラスを持つこともできます。| 8.23 8.18 | Verilator 5.052 ||
| [`test_class_extern`](../../tests/ch8/test_class_extern.sv) |テスト: 外部メソッド宣言| 8.24 8.20 | Verilator 5.052 ||
| [`test_extern_method_class_type_visibility`](../../tests/ch8/test_extern_method_class_type_visibility.sv) |ブロック外メソッドはそのクラスのすべての宣言を見る。クラス型の後に宣言されたプロトタイプは、同名の外部型ではなく、そのクラス型を使用する。| 8.24 | Verilator 5.052 ||
| [`test_extern_method_prototype_qualifiers`](../../tests/ch8/test_extern_method_prototype_qualifiers.sv) |外部プロトタイプは全ての引数と仮想、保護、ローカル、最終限定詞を持ちますが、 ブロック外のボディはクラスの名前を付けて、それらを省略します| 8.24 | Verilator 5.052 ||
| [`test_extern_method_scoped_return_type`](../../tests/ch8/test_extern_method_scoped_return_type.sv) |ブロック外のメソッドは、返り型としてクラス typedef を使い、プロトタイプデフォルトを省略できる。| 8.24 |規格のみ||
| [`test_illegal_extern_argument_type_mismatch`](../../tests/ch8/test_illegal_extern_argument_type_mismatch.sv) |ブロック外のメソッド宣言の引数タイプは プロトタイプと一致しなければなりません| 8.24 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_extern_body_before_class`](../../tests/ch8/test_illegal_extern_body_before_class.sv) |ブロック外のメソッドの宣言は それぞれのクラスの宣言に従う必要があります| 8.24 8.27 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_extern_body_outside_class_scope`](../../tests/ch8/test_illegal_extern_body_outside_class_scope.sv) |ブロック外のメソッド宣言は クラス宣言の範囲内にある必要があります| 8.24 27.5 |規格のみ|規格違反の設計|
| [`test_illegal_extern_default_differs_from_prototype`](../../tests/ch8/test_illegal_extern_default_differs_from_prototype.sv) |ブロック外のメソッド宣言で繰り返されるデフォルトの引数値は プロトタイプと同じでなければなりません| 8.24 |規格のみ|規格違反の設計|
| [`test_illegal_extern_default_not_in_prototype`](../../tests/ch8/test_illegal_extern_default_not_in_prototype.sv) |ブロック外のメソッド宣言は、そのプロトタイプが持たないデフォルトの引数値を追加できません。| 8.24 |規格のみ|規格違反の設計|
| [`test_illegal_extern_header_mismatch`](../../tests/ch8/test_illegal_extern_header_mismatch.sv) |外部メソッドボディは プロトタイプの引数タイプを繰り返さなければなりません| 8.24 |規格のみ|規格違反の設計|
| [`test_illegal_extern_method_two_bodies`](../../tests/ch8/test_illegal_extern_method_two_bodies.sv) |外部メソッドは 1つ以上のブロック外宣言を持つことができません| 8.24 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_extern_return_type_mismatch`](../../tests/ch8/test_illegal_extern_return_type_mismatch.sv) |ブロック外のメソッド宣言の返すタイプは プロトタイプと一致しなければなりません| 8.24 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_extern_return_type_without_class_scope`](../../tests/ch8/test_illegal_extern_return_type_without_class_scope.sv) |返すタイプがクラスで宣言されているブロック外メソッドは クラスのスコープでそのタイプを名付けなければなりません| 8.24 |規格のみ|規格違反の設計|
| [`test_illegal_extern_type_name_resolves_differently`](../../tests/ch8/test_illegal_extern_type_name_resolves_differently.sv) |ブロック外のメソッドヘッダの識別子は プロトタイプの宣言と同じに解決しなければなりません| 8.24 |規格のみ|規格違反の設計|
| [`test_cast_between_virtual_interface_class_specializations`](../../tests/ch8/test_cast_between_virtual_interface_class_specializations.sv) |仮想インターフェースのパラメータが異なるクラス特殊化は別の型になる| 8.25 25.9 6.24.2 | Verilator 5.054 |出口コード|
| [`test_class_bounded_fifo`](../../tests/ch8/test_class_bounded_fifo.sv) |try_putとtry_getのサイズ制限を持つパラメータ化クラスFIFO| 8.25 7.10 13.5.2 | Verilator 5.052 ||
| [`test_class_param`](../../tests/ch8/test_class_param.sv) |テスト: パラメータ化されたクラス| 8.25 | Verilator 5.052 ||
| [`test_class_param_2`](../../tests/ch8/test_class_param_2.sv) |テスト：パラメータ化されたクラス、異なるタイプのインスタンス化| 8.25 | Verilator 5.052 ||
| [`test_class_typed_param`](../../tests/ch8/test_class_typed_param.sv) |テスト: クラスにパラメータを入力| 8.25 8.25.1 | Verilator 5.052 ||
| [`test_comb_param_class`](../../tests/ch8/test_comb_param_class.sv) |テスト:パラメータ化されたクラス特化| 8.25 | Verilator 5.052 ||
| [`test_comment_before_specialized_local_cast_destination`](../../tests/ch8/test_comment_before_specialized_local_cast_destination.sv) |パラメータ付きクラスのメソッド内で宣言したキャスト先の型は、呼び出された特殊化に従う| 8.25 6.24.2 | Verilator 5.054 |出口コード|
| [`test_generic_fifo`](../../tests/ch8/test_generic_fifo.sv) |パラメータ化クラス基本テスト| 8.25 7.10 | Verilator 5.052 ||
| [`test_illegal_parameterized_class_without_default_specialization`](../../tests/ch8/test_illegal_parameterized_class_without_default_specialization.sv) |標準のないパラメータを持つパラメータ化されたクラスの 単純な名前は 専門化を意味しません| 8.25 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_type_parameter_base_not_class`](../../tests/ch8/test_illegal_type_parameter_base_not_class.sv) |型パラメータをベースクラスとして使うと エラボレーション後にクラスタイプに解決しなければなりません| 8.25 8.13 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_typedef_base_not_class`](../../tests/ch8/test_illegal_typedef_base_not_class.sv) |typedef の名前をベースクラスとして使うときは クラスタイプに解決しなければなりません| 8.25 8.13 6.18 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_param_class`](../../tests/ch8/test_param_class.sv) |テストパラメータ化クラス| 8.25 | Verilator 5.052 ||
| [`test_param_class_extends_param_class`](../../tests/ch8/test_param_class_extends_param_class.sv) |クラスは、デフォルトのパラメータ、 明示的なパラメータ、 自身に依存するパラメータ、またはタイプパラメータで与えられたベースクラスを使って、他のパラメータ化されたクラスを拡張できます。| 8.25 20.6.2 | Verilator 5.052 ||
| [`test_param_class_inheritance`](../../tests/ch8/test_param_class_inheritance.sv) |パラメータ化されたクラス| 8.25 8.13 | Verilator 5.052 ||
| [`test_param_class_multiple_params`](../../tests/ch8/test_param_class_multiple_params.sv) |パラメータ化されたクラス| 8.25 | Verilator 5.052 ||
| [`test_param_class_nested`](../../tests/ch8/test_param_class_nested.sv) |パラメータ化されたクラス| 8.25 6.18 | Verilator 5.052 ||
| [`test_param_class_package_vs_module_instance_specializations`](../../tests/ch8/test_param_class_package_vs_module_instance_specializations.sv) |パッケージに宣言されたジェネリッククラスの 特化はどこでも同じタイプですが ジェネリッククラ스を宣言したモジュールの 各インスタンスは 独自のクラスを持ち それぞれの特化は独自です| 8.25 |規格のみ||
| [`test_param_class_specialization_identity_and_statics`](../../tests/ch8/test_param_class_specialization_identity_and_statics.sv) |クラスパラメータは位置または名前で上書きされる 適合するタイプと同じ値のパラメータセットは同じ特化を選択する 装飾なしのクラス名はデフォルトの特化です 各特化は独自の静的変数を持ち、パラメータ化されていないベースクラスは1つを共有します タイプパラメータは構造やクラスも含めて任意のタイプを取得します| 8.25 6.22.1 | Verilator 5.052 ||
| [`test_parameterized_class_static_per_specialization`](../../tests/ch8/test_parameterized_class_static_per_specialization.sv) |パラメータ付きクラスの各特殊化は、コンストラクタから更新する場合も含め、それぞれ固有のstaticプロパティを持つ| 8.25 8.9 | Verilator 5.052 ||
| [`test_extern_method_class_scope_current_specialization`](../../tests/ch8/test_extern_method_class_scope_current_specialization.sv) |ブロック外のブロックのボディにあるパラメータ化されたクラスのメソッドの場合、 :: の前の無装飾クラス名は、メソッドを実行する特化のパラメータを指定します。デフォルトの特化ではありません。| 8.25.1 8.24 | Verilator 5.052 ||
| [`test_illegal_unadorned_class_scope_type_parameter_outside`](../../tests/ch8/test_illegal_unadorned_class_scope_type_parameter_outside.sv) |パラメータ化されたクラスの外では、装飾なしのクラス名は、タイプパラメータのスコープ解析演算子の前置きにはなりません。| 8.25.1 8.25 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_unadorned_class_scope_value_parameter_outside`](../../tests/ch8/test_illegal_unadorned_class_scope_value_parameter_outside.sv) |パラメータ化されたクラスの外では、装飾なしのクラス名は、値パラメータのスコープ解析演算子の前置きにはなりません。| 8.25.1 8.25 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_interface_class_constraint_block`](../../tests/ch8/test_illegal_interface_class_constraint_block.sv) |インタフェースクラスには制約ブロックは含まれません| 8.26 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_interface_class_holds_covergroup`](../../tests/ch8/test_illegal_interface_class_holds_covergroup.sv) |クラスは covergroup を含めません| 8.26 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_interface_class_method_with_body`](../../tests/ch8/test_illegal_interface_class_method_with_body.sv) |インタフェースクラスには ボディがないメソッドは含まれません| 8.26 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_interface_class_nested_class`](../../tests/ch8/test_illegal_interface_class_nested_class.sv) |インタフェースクラスはネストされたクラスを含めることができません| 8.26 |規格のみ|規格違反の設計|
| [`test_illegal_interface_class_nested_in_interface_class`](../../tests/ch8/test_illegal_interface_class_nested_in_interface_class.sv) |インタフェースクラスは他のインタフェースクラスにネストできません| 8.26 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_interface_class_property`](../../tests/ch8/test_illegal_interface_class_property.sv) |インタフェースクラスには プロパティが含まれません| 8.26 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_interface_method_implemented_without_virtual`](../../tests/ch8/test_illegal_interface_method_implemented_without_virtual.sv) |インタフェースクラスのメソッドを virtual なしで宣言したメソッドで実装し、virtual な実装を継承していない非抽象クラスは違反である| 8.26 |規格のみ|規格違反の設計|
| [`test_illegal_matching_methods_without_implements`](../../tests/ch8/test_illegal_matching_methods_without_implements.sv) |インタフェースクラスのメソッドを持つが、実装と名付けていないクラスは、実装しません。| 8.26 8.22 | Verilator 5.052 |規格違反の設計|
| [`test_interface_class`](../../tests/ch8/test_interface_class.sv) |インタフェースクラスは2つのクラスで実装され、インタフェースクラスハンドルを通して呼び出されます。| 8.26 | Verilator 5.052 ||
| [`test_interface_class_implemented_by_subclass`](../../tests/ch8/test_interface_class_implemented_by_subclass.sv) |$cast はインタフェースクラスのハンドルであり、インタフェースのオブジェクトを指定することで、インタフェースを実装するクラスのサブクラスは、インタフェースオブジェクトを実装します。| 8.26 8.26.5 | Verilator 5.052 ||
| [`test_interface_class_implements`](../../tests/ch8/test_interface_class_implements.sv) |二つのパラメータ化されたインタフェースクラスを実装したクラスで、それぞれのインタフェースクラ스タイプのハンドルを通して使用されます。| 8.26 8.26.1 8.26.2 | Verilator 5.052 ||
| [`test_interface_class_inherited_virtual_implementation`](../../tests/ch8/test_interface_class_inherited_virtual_implementation.sv) |実装するクラスは、インタフェースメソッドの実装を、そのベースクラスから継承した仮想メソッドから、メソッド自体を宣言することなく取得できます。| 8.26 8.26.2 |規格のみ||
| [`test_interface_class_methods`](../../tests/ch8/test_interface_class_methods.sv) |インタフェースクラスメソッド実装テスト| 8.26 | Verilator 5.052 ||
| [`test_interface_class_multiple_extends_hiding_conflicts`](../../tests/ch8/test_interface_class_multiple_extends_hiding_conflicts.sv) |2つのパラメータ化されたインタフェースクラスを拡張するインタフェースクラ スは、それらのタイプ、パラメータ、純粋な仮想メソッドを継承し、継承された typedef を自分のもので隠し、両方から継承されたパラメータを上書きし、両方から 継承されたメソッドを再宣言し、共通のベースから両方が到達できるパラメータのコピーを1つ保持します。| 8.26 8.26.1 8.26.6.1 8.26.6.2 8.26.6.3 |規格のみ||
| [`test_interface_class_types_inherited_by_extends_only`](../../tests/ch8/test_interface_class_types_inherited_by_extends_only.sv) |別のinterface classをextendsするinterface classは、そのtypedefとパラメータを継承する。一方、それをimplementsするクラスは継承しないため、そのクラス内の同名参照は外側のモジュールの宣言を見つける。| 8.26 8.26.3 |規格のみ||
| [`test_interface_impl`](../../tests/ch8/test_interface_impl.sv) |テスト: インターフェースクラスの実装| 8.26 8.26.2 | Verilator 5.052 ||
| [`test_interface_simple_2`](../../tests/ch8/test_interface_simple_2.sv) |IEEE 1800-2023チャンネルの簡単なインタフェースクラステストを行った。8.26| 8.26 | Verilator 5.052 ||
| [`test_virtual_class_interface_prototype_forms`](../../tests/ch8/test_virtual_class_interface_prototype_forms.sv) |仮想クラスはインタフェースクラスを実装し、仮想メソッドを定義することで、純粋なプロトタイプを再宣言することで、仮想メソードを継承することで、または純粋な仮想プロトタイプを継承することで各インタフェースメソッドを満たし、その非抽象的サブクラスは、それが欠けているボディを提供します。| 8.26 8.26.2 8.26.7 8.21 |規格のみ||
| [`test_illegal_interface_class_body_parameter_override`](../../tests/ch8/test_illegal_interface_class_body_parameter_override.sv) |インタフェースクラスの本体ではキーワード parameter がローカルパラメータを宣言するので、implements リストの特殊化で名前を指定してそれに値を与えるとエラーになる| 8.26.1 6.20.4 | Verilator 5.054 |規格違反の設計|
| [`test_interface_class_shared_method_implementation`](../../tests/ch8/test_interface_class_shared_method_implementation.sv) |2つのインタフェースクラスからの純粋仮想手法のマッチングを満足する実装を示した。| 8.26.1 8.26.6.1 | Verilator 5.052 ||
| [`test_class_extends_inherits_implements_does_not`](../../tests/ch8/test_class_extends_inherits_implements_does_not.sv) |クラスをextendsし、interface classをimplementsするクラスは、extendsしたクラスのプロパティとメソッドを継承するが、interface classからは何も継承しない。interface classのメソッドは実装する必要があり、そのtypedefとパラメータにはクラススコープ演算子を使う場合だけアクセスできる。| 8.26.2 8.26 | Verilator 5.052 ||
| [`test_illegal_class_extends_interface_class`](../../tests/ch8/test_illegal_class_extends_interface_class.sv) |クラスはインタフェースクラスを拡張できません実行しなければなりません| 8.26.2 8.26 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_class_extends_two_base_classes`](../../tests/ch8/test_illegal_class_extends_two_base_classes.sv) |クラスは複数のインタフェースクラスを実装しても 最大で1つのクラスを拡張できます| 8.26.2 8.13 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_class_implements_noninterface_class`](../../tests/ch8/test_illegal_class_implements_noninterface_class.sv) |クラスはインタフェースクラスでないクラスを実装できません| 8.26.2 8.26 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_inherited_nonvirtual_method_for_interface`](../../tests/ch8/test_illegal_inherited_nonvirtual_method_for_interface.sv) |継承された非仮想メソッドは インタフェースクラスのメソッドを実装していません| 8.26.2 8.26 | Verilator 5.054 |規格違反の設計|
| [`test_illegal_interface_class_extends_class`](../../tests/ch8/test_illegal_interface_class_extends_class.sv) |インタフェースクラスは インタフェースクラ스でないクラスを拡張できません| 8.26.2 8.26 |規格のみ|規格違反の設計|
| [`test_illegal_interface_class_implements_class`](../../tests/ch8/test_illegal_interface_class_implements_class.sv) |インタフェースクラスはクラスや仮想クラスを実装できません| 8.26.2 8.26 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_interface_class_implements_interface`](../../tests/ch8/test_illegal_interface_class_implements_interface.sv) |インタフェースクラスはインタフェースクラスを拡張できますが、実装することはできません。| 8.26.2 8.26 |規格のみ|規格違反の設計|
| [`test_illegal_interface_class_unqualified_type`](../../tests/ch8/test_illegal_interface_class_unqualified_type.sv) |インタフェースクラスを実装したクラスはその typedefs を継承しません。従って、クラスのスコープなしでは使用できません。| 8.26.3 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_interface_handle_parameter_in_packed_dimension`](../../tests/ch8/test_illegal_interface_handle_parameter_in_packed_dimension.sv) |インタフェースクラスのハンドルを通して読んだパラメータは定数式ではないので、 packed 次元の境界にできない| 8.26.3 |規格のみ|規格違反の設計|
| [`test_illegal_interface_handle_type_parameter`](../../tests/ch8/test_illegal_interface_handle_type_parameter.sv) |インタフェースクラスの型パラメータは、インタフェースクラスのハンドルを通しては選べないが、クラススコープ演算子では届く| 8.26.3 | Verilator 5.054 |規格違反の設計|
| [`test_interface_class_type_access`](../../tests/ch8/test_interface_class_type_access.sv) |クラスのパラメータとタイプ定義は、それを拡張するインタフェースクラスが継承するが、それを実装するクラスは継承しない。実装するクラスがそれらに到達するには、クラスの範囲解決演算子を使う。| 8.26.3 8.26.2 8.23 | Verilator 5.052 ||
| [`test_illegal_class_implements_type_parameter`](../../tests/ch8/test_illegal_class_implements_type_parameter.sv) |クラスはインタフェースクラスの値を持つタイプパラメータを実装できません。| 8.26.4 |規格のみ|規格違反の設計|
| [`test_illegal_implements_forward_typedef`](../../tests/ch8/test_illegal_implements_forward_typedef.sv) |クラスは、その点で前方 typedef で宣言されただけのインタフェースクラスを実装できません。| 8.26.4 |規格のみ|規格違反の設計|
| [`test_illegal_implements_type_parameter`](../../tests/ch8/test_illegal_implements_type_parameter.sv) |クラスはインタフェースクラスに解決した場合でも タイプパラメータを実装できません| 8.26.4 |規格のみ|規格違反の設計|
| [`test_illegal_interface_class_extends_type_parameter`](../../tests/ch8/test_illegal_interface_class_extends_type_parameter.sv) |インタフェースクラスは、パラメータがインタフェースクラスであっても、そのタイプパラメータを拡張できません。| 8.26.4 |規格のみ|規格違反の設計|
| [`test_illegal_interface_extends_forward_typedef`](../../tests/ch8/test_illegal_interface_extends_forward_typedef.sv) |前方 typedef を通じてしか知られていないインタフェースクラスをインタフェースクラ スは拡張できません。| 8.26.4 |規格のみ|規格違反の設計|
| [`test_illegal_interface_class_construction`](../../tests/ch8/test_illegal_interface_class_construction.sv) |インタフェースクラスハンドルはインタフェースクラスオブジェクトを構築できません| 8.26.5 | Verilator 5.052 |規格違反の設計|
| [`test_interface_class_cast`](../../tests/ch8/test_interface_class_cast.sv) |インタフェースクラスハンドルとクラスハンドルの間の $cast は、オブジェクトが目的地型を実装している場合のみ成功します。| 8.26.5 8.16 8.26 8.20 |規格のみ||
| [`test_interface_class_null_handle_cast`](../../tests/ch8/test_interface_class_null_handle_cast.sv) |nullを保持するinterface classハンドルからの$castは、変換先型が変換元の静的な型に代入互換の場合だけ成功し、nullを代入する。目的物のランタイムチェックが必要なとき 失敗して 目的物は変わらない| 8.26.5 8.16 |規格のみ||
| [`test_illegal_interface_method_conflict_return_types`](../../tests/ch8/test_illegal_interface_method_conflict_return_types.sv) |1つのメソッドは 異なる返しタイプを持つ 同じ名前の2つのインタフェースメソッドを実装できません| 8.26.6.1 8.26.6 8.20 |規格のみ|規格違反の設計|
| [`test_illegal_interface_method_conflict_with_inherited`](../../tests/ch8/test_illegal_interface_method_conflict_with_inherited.sv) |実装するメソッドは 同じ名前の継承メソッドの有効なオバーライドでもなければなりません| 8.26.6.1 8.20 |規格のみ|規格違反の設計|
| [`test_interface_class_diamond`](../../tests/ch8/test_interface_class_diamond.sv) |また、同じ名前のメソッドを複数のインタフェースクラスから得るメソッドを、拡張のダイアモンドを通して実装するメソッドもある。| 8.26.6.1 8.26.6.3 8.26.2 | Verilator 5.052 ||
| [`test_illegal_interface_class_parameter_conflict`](../../tests/ch8/test_illegal_interface_class_parameter_conflict.sv) |2 つのインタフェースクラスから同じ名前のパラメータを継承するインタフェースクラ スは、それ自身を宣言しなければなりません。| 8.26.6.2 |規格のみ|規格違反の設計|
| [`test_illegal_interface_class_typedef_conflict`](../../tests/ch8/test_illegal_interface_class_typedef_conflict.sv) |2 つのインタフェースクラスから同じ typedef 名前を継承するインタフェースクラ スは、名前自体を宣言しないとエラーになります。| 8.26.6.2 |規格のみ|規格違反の設計|
| [`test_illegal_interface_param_conflict`](../../tests/ch8/test_illegal_interface_param_conflict.sv) |2つの異なるインタフェースクラスから継承されたパラメータは、2つのパラメータが一致しても使用されない場合でも衝突します。| 8.26.6.2 |規格のみ|規格違反の設計|
| [`test_interface_class_typedef_conflict_resolved`](../../tests/ch8/test_interface_class_typedef_conflict_resolved.sv) |2つのインタフェースクラスから同じ typedef 名前を継承するインタフェースクラ スは、その名前自体を宣言することで衝突を解決します。| 8.26.6.2 8.26.3 8.26.6 |規格のみ||
| [`test_illegal_interface_specialization_conflict`](../../tests/ch8/test_illegal_interface_specialization_conflict.sv) |1つのパラメータ化されたインタフェースクラスの 2つの特化は異なるタイプであるため、 それらのメソッド名は、一緒に継承されると衝突します| 8.26.6.3 |規格のみ|規格違反の設計|
| [`test_illegal_interface_specializations_parameter_conflict`](../../tests/ch8/test_illegal_interface_specializations_parameter_conflict.sv) |1 つのパラメータ付きインタフェースクラスの 2 つの別の特殊化は別のインタフェースクラスなので、他の 2 つを通して両方を継承するインタフェースクラスには、解決されないパラメータ名の衝突がある| 8.26.6.3 |規格のみ|規格違反の設計|
| [`test_interface_diamond_inherited_parameter`](../../tests/ch8/test_interface_diamond_inherited_parameter.sv) |ダイアモンドに沿って継承される同じインタフェースパラメータは単一の宣言である。| 8.26.6.3 | Verilator 5.052 ||
| [`test_illegal_virtual_class_leaves_interface_method_undeclared`](../../tests/ch8/test_illegal_virtual_class_leaves_interface_method_undeclared.sv) |インタフェースクラスを実装する仮想クラスは それぞれのメソッドを純粋に実装または再宣言しなければなりません| 8.26.7 8.26 |規格のみ|規格違反の設計|
| [`test_interface_class_partial_virtual`](../../tests/ch8/test_interface_class_partial_virtual.sv) |仮想クラスはインタフェースクラスを部分的に実装し、残りの部分を純粋に宣言し、派生クラスでそれを完了させる。| 8.26.7 8.21 8.26.8 | Verilator 5.052 ||
| [`test_interface_partial_default_argument`](../../tests/ch8/test_interface_partial_default_argument.sv) |部分的仮想実装は、定数デフォルトを保持しながらサブクラスにおける残りのメソッドを完了できる。| 8.26.7 8.26.8 | Verilator 5.052 ||
| [`test_illegal_interface_method_default_not_constant`](../../tests/ch8/test_illegal_interface_method_default_not_constant.sv) |インタフェースクラスのメソッドのデフォルトの引数値は 定数式でなければなりません| 8.26.8 |規格のみ|規格違反の設計|
| [`test_illegal_constraint_mode_via_interface_handle`](../../tests/ch8/test_illegal_constraint_mode_via_interface_handle.sv) |constraint_mode はインタフェースクラスハンドルを通して呼び出せません| 8.26.9 |規格のみ|規格違反の設計|
| [`test_illegal_interface_class_constraint`](../../tests/ch8/test_illegal_interface_class_constraint.sv) |インタフェースクラスは制約ブロックを宣言できません| 8.26.9 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_interface_class_covergroup`](../../tests/ch8/test_illegal_interface_class_covergroup.sv) |covergroup はインタフェースクラスで宣言できません| 8.26.9 | Verilator 5.052 |規格違反の設計|
| [`test_illegal_rand_mode_via_interface_handle`](../../tests/ch8/test_illegal_rand_mode_via_interface_handle.sv) |rand_mode はインタフェースクラスハンドルを通して呼び出せません| 8.26.9 |規格のみ|規格違反の設計|
| [`test_interface_class_randomize`](../../tests/ch8/test_interface_class_randomize.sv) |randomize() はインタフェースクラスハンドルを通して呼び出せます。クラスは pre_randomizeと post_randomizeのメソッドを内蔵しており、 2つのインタフェースクラスの間で名前の衝突がなく、クラスが上書きできるようになっています。| 8.26.9 18.6.2 18.6.1 |規格のみ||
| [`test_interface_handle_randomize_inline_state`](../../tests/ch8/test_interface_handle_randomize_inline_state.sv) |randomize() はインタフェースクラスハンドルを通して呼び出され、オブジェクトの制約条件下で参照するオブジェクトをランダム化します。このようなコールに対するインライン制約条件は、状態変数のみを名前付けることができ、 false のときはコールが失敗し、true のときは成功します。| 8.26.9 18.7 18.6.3 |規格のみ||
| [`test_class_typedef`](../../tests/ch8/test_class_typedef.sv) |テスト: typedef クラス前進宣言、相互参照| 8.27 | Verilator 5.052 ||
| [`test_forward_class_cycle_and_struct_value`](../../tests/ch8/test_forward_class_cycle_and_struct_value.sv) |前方クラス宣言は構造代入がその値をコピーする間にサイクリックハンドルを許可します。| 8.27 8.28 | Verilator 5.052 ||
| [`test_forward_class_typedef_parameterized`](../../tests/ch8/test_forward_class_typedef_parameterized.sv) |前向きクラス typedef は、後に位置と名前で特化されるパラメータポートリストを持つクラスを指します。| 8.27 8.5 | Verilator 5.052 ||
| [`test_illegal_forward_class_defined_in_other_scope`](../../tests/ch8/test_illegal_forward_class_defined_in_other_scope.sv) |前向きクラス宣言のクラスは 同じローカルスコープで定義されなければなりません| 8.27 6.18 | Verilator 5.052 |規格違反の設計|
| [`test_class_vs_struct_assignment`](../../tests/ch8/test_class_vs_struct_assignment.sv) |クラスハンドルを割り当てると、1つのオブジェクトを共有しますが、構造を割り当てるとその値をコピーします。| 8.28 8.12 7.2 | Verilator 5.052 ||
| [`test_illegal_cast_class_handle_to_integral`](../../tests/ch8/test_illegal_cast_class_handle_to_integral.sv) |クラスハンドルは整数型に変換できません| 8.28 6.24.1 |規格のみ|規格違反の設計|
| [`test_class_managed_storage_lifetime`](../../tests/ch8/test_class_managed_storage_lifetime.sv) |クラスオブジェクト、動的配列、連想配列、文字列の確保領域を観測する| 8.29 | Verilator 5.054 | DPI |
| [`test_object_strongly_reachable`](../../tests/ch8/test_object_strongly_reachable.sv) |アクティブスコープのハンドルがオブジェクトを参照するか、またはそのメンバにノンブロッキング代入が待ち受けている間、オブジェクトは強く到達可能に保たれ、弱い参照はクリアされません。| 8.29 8.30.3 |規格のみ||
| [`test_weak_reference_reclamation`](../../tests/ch8/test_weak_reference_reclamation.sv) |元のクラスオブジェクトが回収可能になっても弱参照ラッパーと数値キーを観測できる| 8.29 8.30.1 8.30.5 |規格のみ|複数のファイル|
| [`test_weak_reference_std_scope_and_strong_reachability`](../../tests/ch8/test_weak_reference_std_scope_and_strong_reachability.sv) |stdがweak_referenceを宣言し、他のスコープが同じ名前のクラスを宣言する場合に、アクティブスコープのハンドルがその参照者を強く到達可能に保つ。| 8.29 8.30.1 |規格のみ||
| [`test_weak_reference_prototypes`](../../tests/ch8/test_weak_reference_prototypes.sv) |std::weak_referenceは、クラス型パラメータT、T型の参照対象を受け取るコンストラクタ、clear()で参照対象がnullにされるまでT型でその参照対象を返すget()、戻り値のないclear()、およびstaticのget_id(T)を持ちます。このstaticメソッドのlongint型の結果は、nullに対して0、オブジェクトに対して0以外であり、同じオブジェクトなら呼び出しのたびに同じ値となります。| 8.30 G.7 |規格のみ||
| [`test_illegal_weak_reference_scalar_type`](../../tests/ch8/test_illegal_weak_reference_scalar_type.sv) |weak_reference にはクラスタイプパラメータが必要です| 8.30.1 |規格のみ|規格違反の設計|
| [`test_illegal_weak_reference_untyped_member_has_no_default`](../../tests/ch8/test_illegal_weak_reference_untyped_member_has_no_default.sv) |型指定を省いた弱参照のメンバー宣言は拒否される| 8.30.1 G.7 |規格のみ|規格違反の設計|
| [`test_illegal_weak_reference_without_required_type_parameter`](../../tests/ch8/test_illegal_weak_reference_without_required_type_parameter.sv) |弱参照の変数が未初期化でも参照先のクラス型を明示する必要がある| 8.30.1 G.7 |規格のみ|規格違反の設計|
| [`test_weak_reference_id_alias_after_clear`](../../tests/ch8/test_weak_reference_id_alias_after_clear.sv) |弱い包装をクリアすると、他の包装が残り、所有者が保持するオブジェクトのアイデンティティは変わりません。| 8.30.1 8.30.2 8.30.5 8.29 |規格のみ||
| [`test_weak_reference_identity_survives_base_and_derived_specialization`](../../tests/ch8/test_weak_reference_identity_survives_base_and_derived_specialization.sv) |基底クラスと派生クラスで特殊化した弱参照から、同じオブジェクトの識別子と派生クラスの振る舞いを取得する| 8.30.1 8.30.3 8.30.5 8.20 G.7 |規格のみ||
| [`test_weak_reference_parameter_sets_return_type_independently`](../../tests/ch8/test_weak_reference_parameter_sets_return_type_independently.sv) |弱参照の二つの特殊化はそれぞれ指定したクラス型のハンドルを返す| 8.30.1 G.7 |規格のみ||
| [`test_weak_reference_type_argument_resolves_after_class_forward_declaration`](../../tests/ch8/test_weak_reference_type_argument_resolves_after_class_forward_declaration.sv) |前方宣言したクラスで弱参照を特殊化し、完全なクラス定義の型を使う| 8.30.1 8.30.3 6.18 6.20.3 6.23 G.7 |規格のみ||
| [`test_weak_references_pass_through_subroutines_and_object_fields`](../../tests/ch8/test_weak_references_pass_through_subroutines_and_object_fields.sv) |弱参照をオブジェクトのフィールドとタスク引数に渡し、同じ参照ラッパーの別名と独立したラッパーを区別する。| 8.30.1 8.30.2 8.30.3 8.30.4 |規格のみ||
| [`test_weak_reference_null_referent_no_warning`](../../tests/ch8/test_weak_reference_null_referent_no_warning.sv) |null の参照先（リテラルの null、null を保持するクラスハンドル、get() が返す null）から構築した weak_reference は、get() が null を返す新しいオブジェクトであり、警告は出ない| 8.30.2 8.30.3 |規格のみ|出口コード|
| [`test_weak_get_wait_follows_selected_wrapper_in_object_array`](../../tests/ch8/test_weak_get_wait_follows_selected_wrapper_in_object_array.sv) |オブジェクト配列内の弱参照を待つとき、選択した添字の変更とそのラッパーのクリアに応じて待機を解除する。| 8.30.3 8.30.4 9.4.3 |規格のみ||
| [`test_weak_reference_get_clear`](../../tests/ch8/test_weak_reference_get_clear.sv) |weak_reference は get() からその参照を返しますが、 clear() が呼び出されるまでは返しません。その後 get() は null を返します。1つの物体に対する2つの弱い参照は 同じ参照を持つ異なる物体であり| 8.30.3 8.30.2 8.30.4 26.7 |規格のみ||
| [`test_weak_reference_wait_cleared`](../../tests/ch8/test_weak_reference_wait_cleared.sv) |weak_reference get() が null になるまで待つと、他のプロセスが参照をクリアすると再開します。| 8.30.3 8.30.4 9.4.3 |規格のみ||
| [`test_illegal_weak_reference_clear_takes_no_argument`](../../tests/ch8/test_illegal_weak_reference_clear_takes_no_argument.sv) |weak_reference の clear に引数を渡すと拒否する| 8.30.4 |規格のみ|規格違反の設計|
| [`test_illegal_weak_reference_clear_value_from_void_method`](../../tests/ch8/test_illegal_weak_reference_clear_value_from_void_method.sv) |weak_reference の clear の呼び出しを代入の値に使うことはできない| 8.30.4 13.4.1 |規格のみ|規格違反の設計|
| [`test_weak_reference_clear_has_void_function_signature_in_nested_scope`](../../tests/ch8/test_weak_reference_clear_has_void_function_signature_in_nested_scope.sv) |弱参照を消去する関数は引数を取らず強参照の別名から引き続き対象を読める| 8.30.4 G.7 |規格のみ||
| [`test_weak_reference_clear_void_no_arguments`](../../tests/ch8/test_weak_reference_clear_void_no_arguments.sv) |weak_reference の clear() は引数の無い void 関数である: 空の引数リストで文として（関数の中でも）警告なしに呼ばれ、その参照の get() だけが null を返すようにする| 8.30.4 |規格のみ|出口コード|
| [`test_weak_reference_get_id`](../../tests/ch8/test_weak_reference_get_id.sv) |weak_reference の static get_id() はオブジェクトの null と非ゼロ値に対して 0 を返します。ハンドルの各クラスタイプを通して、各呼び出しで同じ値を返します。異なるオブジェクトに対しては異なります。| 8.30.5 7.8 |規格のみ||
| [`test_weak_reference_get_id_static_longint`](../../tests/ch8/test_weak_reference_get_id_static_longint.sv) |weak_reference の get_id () は、パラメータ型 T の引数 obj を 1 つ取り longint を返す static 関数である: weak_reference オブジェクトなしにクラススコープを通して呼ばれ、引数は位置か名前 obj で結合されて派生クラスのハンドルを受け付け、結果は符号付き 64 bit の longint である| 8.30.5 |規格のみ||
| [`test_weak_reference_get_id_unique_across_types`](../../tests/ch8/test_weak_reference_get_id_unique_across_types.sv) |オブジェクトの get_id () の値は、クラスにかかわらず（ weak_reference オブジェクトを含め）同時に存在する他のどのオブジェクトの値とも異なり、他のオブジェクトを多数作っては捨てる間も変わらない| 8.30.5 |規格のみ||
| [`test_weak_reference_static_id_associative_key`](../../tests/ch8/test_weak_reference_static_id_associative_key.sv) |弱参照の静的な longint は ID 型で、ハンドルの型が異なっても同じ生存オブジェクトを特定する| 8.30.5 G.7 |規格のみ||

<a id="generated-by-generatorsclass_static_storagepy"></a>

## `generators/class_static_storage.py`が生成

テスト128本。スイートのREADMEの"Generated tests"を参照してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_gen_static_storage_w129_plain_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_plain_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_plain_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_plain_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_plain_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_plain_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_plain_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_plain_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_plain_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_plain_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_plain_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_plain_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 | Verilator 5.054 ||
| [`test_gen_static_storage_w129_plain_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_plain_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_plain_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_plain_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_type_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_type_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_type_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_type_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_type_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_type_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_type_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_type_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_value_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_type_value_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_value_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_type_value_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_value_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_type_value_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_value_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_type_value_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_value_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_type_value_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_value_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_type_value_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_value_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_type_value_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_type_value_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_type_value_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_value_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_value_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_value_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_value_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_value_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_value_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_value_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_value_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_value_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_value_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_value_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_value_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 | Verilator 5.054 ||
| [`test_gen_static_storage_w129_value_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w129_value_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w129_value_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w129_value_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_plain_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_plain_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 | Verilator 5.054 ||
| [`test_gen_static_storage_w32_plain_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_plain_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_plain_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_plain_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_plain_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_plain_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_plain_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_plain_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_plain_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_plain_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_plain_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_plain_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_plain_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_plain_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_type_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_type_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_type_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_type_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_type_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_type_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_type_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_type_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_value_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_type_value_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_value_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_type_value_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_value_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_type_value_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_value_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_type_value_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_value_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_type_value_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_value_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_type_value_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_value_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_type_value_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_type_value_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_type_value_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_value_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_value_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 | Verilator 5.054 ||
| [`test_gen_static_storage_w32_value_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_value_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_value_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_value_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_value_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_value_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_value_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_value_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_value_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_value_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_value_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w32_value_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w32_value_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w32_value_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_plain_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_plain_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_plain_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_plain_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_plain_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_plain_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_plain_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_plain_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_plain_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_plain_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_plain_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_plain_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_plain_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_plain_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_plain_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_plain_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 | Verilator 5.054 ||
| [`test_gen_static_storage_w65_type_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_type_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_type_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_type_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_type_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_type_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_type_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_type_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_type_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_value_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_type_value_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_value_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_type_value_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_value_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_type_value_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_value_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_type_value_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_value_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_type_value_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_value_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_type_value_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_value_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_type_value_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_type_value_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_type_value_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_value_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_value_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_value_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_value_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_value_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_value_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_value_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_value_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_value_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_value_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_value_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_value_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_value_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w65_value_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w65_value_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w65_value_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 | Verilator 5.054 ||
| [`test_gen_static_storage_w8_plain_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_plain_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_plain_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_plain_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_plain_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_plain_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 | Verilator 5.054 ||
| [`test_gen_static_storage_w8_plain_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_plain_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_plain_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_plain_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_plain_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_plain_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_plain_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_plain_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_plain_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_plain_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_type_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_type_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_type_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_type_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_type_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_type_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_type_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_type_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_value_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_type_value_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_value_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_type_value_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_value_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_type_value_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_value_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_type_value_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_value_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_type_value_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_value_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_type_value_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_value_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_type_value_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_type_value_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_type_value_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_value_local_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_value_local_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_value_local_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_value_local_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_value_local_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_value_local_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 | Verilator 5.054 ||
| [`test_gen_static_storage_w8_value_local_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_value_local_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_value_packages_methods_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_value_packages_methods_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_value_packages_methods_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_value_packages_methods_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_value_packages_scoped_carry`](../../tests/gen/ch8/test_gen_static_storage_w8_value_packages_scoped_carry.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||
| [`test_gen_static_storage_w8_value_packages_scoped_negative`](../../tests/gen/ch8/test_gen_static_storage_w8_value_packages_scoped_negative.sv) |クラスの静的値はtypedefや特殊化を介しても元の宣言に対応する| 8.9 8.23 8.25 |規格のみ||

<a id="generated-by-generatorsinteraction_class_arraypy"></a>

## `generators/interaction_class_array.py`が生成

テスト18本。スイートのREADMEの"Generated tests"を参照してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_gen_cross_class_array_dynamic_1_1_first_alias_source_element`](../../tests/gen/ch8/test_gen_cross_class_array_dynamic_1_1_first_alias_source_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_dynamic_1_3_first_shallow_source_resize`](../../tests/gen/ch8/test_gen_cross_class_array_dynamic_1_3_first_shallow_source_resize.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_dynamic_33_1_last_shallow_source_element`](../../tests/gen/ch8/test_gen_cross_class_array_dynamic_33_1_last_shallow_source_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_dynamic_33_3_first_alias_source_resize`](../../tests/gen/ch8/test_gen_cross_class_array_dynamic_33_3_first_alias_source_resize.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_dynamic_8_1_first_alias_copy_resize`](../../tests/gen/ch8/test_gen_cross_class_array_dynamic_8_1_first_alias_copy_resize.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_dynamic_8_3_last_shallow_copy_resize`](../../tests/gen/ch8/test_gen_cross_class_array_dynamic_8_3_last_shallow_copy_resize.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_fixed_1_1_last_shallow_source_element`](../../tests/gen/ch8/test_gen_cross_class_array_fixed_1_1_last_shallow_source_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_fixed_1_3_first_alias_source_element`](../../tests/gen/ch8/test_gen_cross_class_array_fixed_1_3_first_alias_source_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_fixed_33_1_first_alias_source_element`](../../tests/gen/ch8/test_gen_cross_class_array_fixed_33_1_first_alias_source_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_fixed_33_3_last_shallow_copy_element`](../../tests/gen/ch8/test_gen_cross_class_array_fixed_33_3_last_shallow_copy_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_fixed_8_1_first_alias_copy_element`](../../tests/gen/ch8/test_gen_cross_class_array_fixed_8_1_first_alias_copy_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_fixed_8_1_first_shallow_source_element`](../../tests/gen/ch8/test_gen_cross_class_array_fixed_8_1_first_shallow_source_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_queue_1_1_first_alias_source_resize`](../../tests/gen/ch8/test_gen_cross_class_array_queue_1_1_first_alias_source_resize.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_queue_1_3_first_shallow_copy_element`](../../tests/gen/ch8/test_gen_cross_class_array_queue_1_3_first_shallow_copy_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_queue_33_1_first_alias_source_element`](../../tests/gen/ch8/test_gen_cross_class_array_queue_33_1_first_alias_source_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_queue_33_1_last_shallow_source_resize`](../../tests/gen/ch8/test_gen_cross_class_array_queue_33_1_last_shallow_source_resize.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_queue_8_1_first_shallow_source_element`](../../tests/gen/ch8/test_gen_cross_class_array_queue_8_1_first_shallow_source_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_array_queue_8_3_last_alias_source_element`](../../tests/gen/ch8/test_gen_cross_class_array_queue_8_3_last_alias_source_element.sv) |クラスの浅いコピーで配列領域を独立させ、要素ハンドルの参照先を共有する| 8.12 8.8 7.6 7.5.1 7.10.2.5 7.10.2.7 6.11.2 | Verilator 5.052 ||

<a id="generated-by-generatorsinteraction_class_methodpy"></a>

## `generators/interaction_class_method.py`が生成

テスト36本。スイートのREADMEの"Generated tests"を参照してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_gen_cross_class_method_129_bit_known_base_nonvirtual_function_ref_1`](../../tests/gen/ch8/test_gen_cross_class_method_129_bit_known_base_nonvirtual_function_ref_1.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_method_129_bit_x_direct_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_129_bit_x_direct_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_129_bit_z_direct_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_129_bit_z_direct_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_129_logic_known_direct_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_129_logic_known_direct_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_class_method_129_logic_x_direct_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_129_logic_x_direct_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_129_logic_z_base_virtual_task_const_ref_3`](../../tests/gen/ch8/test_gen_cross_class_method_129_logic_z_base_virtual_task_const_ref_3.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_1_bit_known_direct_function_ref_3`](../../tests/gen/ch8/test_gen_cross_class_method_1_bit_known_direct_function_ref_3.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_method_1_bit_x_base_nonvirtual_task_input_3`](../../tests/gen/ch8/test_gen_cross_class_method_1_bit_x_base_nonvirtual_task_input_3.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_1_bit_z_base_virtual_task_ref_1`](../../tests/gen/ch8/test_gen_cross_class_method_1_bit_z_base_virtual_task_ref_1.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_1_logic_known_direct_function_ref_1`](../../tests/gen/ch8/test_gen_cross_class_method_1_logic_known_direct_function_ref_1.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_method_1_logic_x_direct_task_const_ref_0`](../../tests/gen/ch8/test_gen_cross_class_method_1_logic_x_direct_task_const_ref_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_1_logic_z_direct_function_const_ref_1`](../../tests/gen/ch8/test_gen_cross_class_method_1_logic_z_direct_function_const_ref_1.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_32_bit_known_base_virtual_function_const_ref_0`](../../tests/gen/ch8/test_gen_cross_class_method_32_bit_known_base_virtual_function_const_ref_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_method_32_bit_x_direct_function_const_ref_3`](../../tests/gen/ch8/test_gen_cross_class_method_32_bit_x_direct_function_const_ref_3.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_32_bit_z_base_virtual_function_input_1`](../../tests/gen/ch8/test_gen_cross_class_method_32_bit_z_base_virtual_function_input_1.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_32_logic_known_base_nonvirtual_task_ref_3`](../../tests/gen/ch8/test_gen_cross_class_method_32_logic_known_base_nonvirtual_task_ref_3.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_method_32_logic_x_base_nonvirtual_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_32_logic_x_base_nonvirtual_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_32_logic_z_base_nonvirtual_function_ref_0`](../../tests/gen/ch8/test_gen_cross_class_method_32_logic_z_base_nonvirtual_function_ref_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_33_bit_known_base_nonvirtual_function_const_ref_3`](../../tests/gen/ch8/test_gen_cross_class_method_33_bit_known_base_nonvirtual_function_const_ref_3.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_method_33_bit_x_base_virtual_function_ref_0`](../../tests/gen/ch8/test_gen_cross_class_method_33_bit_x_base_virtual_function_ref_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_33_bit_z_direct_function_input_3`](../../tests/gen/ch8/test_gen_cross_class_method_33_bit_z_direct_function_input_3.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_33_logic_known_base_nonvirtual_task_const_ref_1`](../../tests/gen/ch8/test_gen_cross_class_method_33_logic_known_base_nonvirtual_task_const_ref_1.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_method_33_logic_x_direct_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_33_logic_x_direct_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_33_logic_z_direct_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_33_logic_z_direct_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_64_bit_known_direct_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_64_bit_known_direct_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_class_method_64_bit_x_base_virtual_function_ref_3`](../../tests/gen/ch8/test_gen_cross_class_method_64_bit_x_base_virtual_function_ref_3.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_64_bit_z_base_nonvirtual_function_const_ref_0`](../../tests/gen/ch8/test_gen_cross_class_method_64_bit_z_base_nonvirtual_function_const_ref_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_64_logic_known_direct_task_input_1`](../../tests/gen/ch8/test_gen_cross_class_method_64_logic_known_direct_task_input_1.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_class_method_64_logic_x_direct_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_64_logic_x_direct_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_64_logic_z_direct_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_64_logic_z_direct_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_65_bit_known_base_virtual_task_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_65_bit_known_base_virtual_task_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_method_65_bit_x_base_virtual_function_const_ref_1`](../../tests/gen/ch8/test_gen_cross_class_method_65_bit_x_base_virtual_function_const_ref_1.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_65_bit_z_direct_task_ref_0`](../../tests/gen/ch8/test_gen_cross_class_method_65_bit_z_direct_task_ref_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 |規格のみ| x/z |
| [`test_gen_cross_class_method_65_logic_known_base_virtual_function_input_3`](../../tests/gen/ch8/test_gen_cross_class_method_65_logic_known_base_virtual_function_input_3.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Verilator 5.052 ||
| [`test_gen_cross_class_method_65_logic_x_base_nonvirtual_function_input_1`](../../tests/gen/ch8/test_gen_cross_class_method_65_logic_x_base_nonvirtual_function_input_1.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_class_method_65_logic_z_direct_function_input_0`](../../tests/gen/ch8/test_gen_cross_class_method_65_logic_z_direct_function_input_0.sv) |クラス受信者の発送と自動再帰は値と参照引数の意味を保持する| 8.6 8.20 13.5.1 13.5.2 13.3.1 13.4.2 6.11.2 | Icarus Verilog 13.0 | x/z |

<a id="generated-by-generatorsinteraction_class_selectpy"></a>

## `generators/interaction_class_select.py`が生成

テスト36本。スイートのREADMEの"Generated tests"を参照してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_gen_cross_classsel_129_bit_u_direct_conditional_z_keep`](../../tests/gen/ch8/test_gen_cross_classsel_129_bit_u_direct_conditional_z_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_129_bit_u_nonvirtual_case_known_rebind`](../../tests/gen/ch8/test_gen_cross_classsel_129_bit_u_nonvirtual_case_known_rebind.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_129_bit_u_virtual_if_x_keep`](../../tests/gen/ch8/test_gen_cross_classsel_129_bit_u_virtual_if_x_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_129_logic_s_direct_case_x_keep`](../../tests/gen/ch8/test_gen_cross_classsel_129_logic_s_direct_case_x_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_129_logic_s_direct_if_known_keep`](../../tests/gen/ch8/test_gen_cross_classsel_129_logic_s_direct_if_known_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_129_logic_s_virtual_conditional_z_rebind`](../../tests/gen/ch8/test_gen_cross_classsel_129_logic_s_virtual_conditional_z_rebind.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_1_bit_s_virtual_if_z_keep`](../../tests/gen/ch8/test_gen_cross_classsel_1_bit_s_virtual_if_z_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_1_bit_u_direct_if_known_keep`](../../tests/gen/ch8/test_gen_cross_classsel_1_bit_u_direct_if_known_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_1_bit_u_nonvirtual_conditional_x_keep`](../../tests/gen/ch8/test_gen_cross_classsel_1_bit_u_nonvirtual_conditional_x_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_1_logic_s_direct_case_known_keep`](../../tests/gen/ch8/test_gen_cross_classsel_1_logic_s_direct_case_known_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_1_logic_s_direct_conditional_x_rebind`](../../tests/gen/ch8/test_gen_cross_classsel_1_logic_s_direct_conditional_x_rebind.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_1_logic_u_virtual_case_z_keep`](../../tests/gen/ch8/test_gen_cross_classsel_1_logic_u_virtual_case_z_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_32_bit_u_direct_case_z_rebind`](../../tests/gen/ch8/test_gen_cross_classsel_32_bit_u_direct_case_z_rebind.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_32_bit_u_direct_conditional_known_keep`](../../tests/gen/ch8/test_gen_cross_classsel_32_bit_u_direct_conditional_known_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_32_bit_u_nonvirtual_if_x_rebind`](../../tests/gen/ch8/test_gen_cross_classsel_32_bit_u_nonvirtual_if_x_rebind.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_32_logic_s_direct_conditional_z_keep`](../../tests/gen/ch8/test_gen_cross_classsel_32_logic_s_direct_conditional_z_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_32_logic_s_virtual_case_x_keep`](../../tests/gen/ch8/test_gen_cross_classsel_32_logic_s_virtual_case_x_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_32_logic_s_virtual_if_known_rebind`](../../tests/gen/ch8/test_gen_cross_classsel_32_logic_s_virtual_if_known_rebind.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_33_bit_s_nonvirtual_if_known_keep`](../../tests/gen/ch8/test_gen_cross_classsel_33_bit_s_nonvirtual_if_known_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_33_bit_s_virtual_conditional_x_rebind`](../../tests/gen/ch8/test_gen_cross_classsel_33_bit_s_virtual_conditional_x_rebind.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_33_bit_u_nonvirtual_if_z_keep`](../../tests/gen/ch8/test_gen_cross_classsel_33_bit_u_nonvirtual_if_z_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_33_logic_s_nonvirtual_case_z_keep`](../../tests/gen/ch8/test_gen_cross_classsel_33_logic_s_nonvirtual_case_z_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_33_logic_u_direct_case_known_keep`](../../tests/gen/ch8/test_gen_cross_classsel_33_logic_u_direct_case_known_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_33_logic_u_direct_conditional_x_keep`](../../tests/gen/ch8/test_gen_cross_classsel_33_logic_u_direct_conditional_x_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_64_bit_s_direct_conditional_z_keep`](../../tests/gen/ch8/test_gen_cross_classsel_64_bit_s_direct_conditional_z_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_64_bit_s_virtual_case_known_rebind`](../../tests/gen/ch8/test_gen_cross_classsel_64_bit_s_virtual_case_known_rebind.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_64_bit_u_direct_case_x_keep`](../../tests/gen/ch8/test_gen_cross_classsel_64_bit_u_direct_case_x_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_64_logic_s_direct_if_z_keep`](../../tests/gen/ch8/test_gen_cross_classsel_64_logic_s_direct_if_z_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_64_logic_u_direct_if_x_rebind`](../../tests/gen/ch8/test_gen_cross_classsel_64_logic_u_direct_if_x_rebind.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_64_logic_u_nonvirtual_conditional_known_keep`](../../tests/gen/ch8/test_gen_cross_classsel_64_logic_u_nonvirtual_conditional_known_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_65_bit_s_virtual_conditional_known_keep`](../../tests/gen/ch8/test_gen_cross_classsel_65_bit_s_virtual_conditional_known_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_65_bit_u_direct_case_x_keep`](../../tests/gen/ch8/test_gen_cross_classsel_65_bit_u_direct_case_x_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_65_bit_u_nonvirtual_conditional_z_rebind`](../../tests/gen/ch8/test_gen_cross_classsel_65_bit_u_nonvirtual_conditional_z_rebind.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_65_logic_s_direct_if_known_keep`](../../tests/gen/ch8/test_gen_cross_classsel_65_logic_s_direct_if_known_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 | Verilator 5.052 ||
| [`test_gen_cross_classsel_65_logic_s_nonvirtual_case_x_keep`](../../tests/gen/ch8/test_gen_cross_classsel_65_logic_s_nonvirtual_case_x_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |
| [`test_gen_cross_classsel_65_logic_u_direct_if_z_keep`](../../tests/gen/ch8/test_gen_cross_classsel_65_logic_u_direct_if_z_keep.sv) |クラスの呼出し先と型付きの早期returnが、4値の条件選択と保持した参照先を維持する| 8.6 8.12 8.20 11.4.11 11.8.2 12.4 12.5 13.4.1 |規格のみ| x/z |

<a id="generated-by-generatorsinteraction_scopeclasspy"></a>

## `generators/interaction_scopeclass.py`が生成

テスト48本。スイートのREADMEの"Generated tests"を参照してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_gen_cross_scopeclass_gen_case_function_local_derived_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_function_local_derived_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 13.4 8.13 8.15 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_function_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_function_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 13.4 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_function_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_function_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 13.4 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_local_hier_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_local_hier_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.4 23.6 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_local_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_local_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.4 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_local_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_local_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.4 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_param_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_param_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.2 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_param_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_param_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.2 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_param_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_param_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.2 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_variable_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_variable_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.8 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_variable_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_variable_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.8 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_case_variable_local_static_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_case_variable_local_static_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.8 8.10 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_function_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_function_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 13.4 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_function_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_function_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 13.4 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_function_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_function_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 13.4 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_local_local_derived_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_local_local_derived_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 6.20.4 8.13 8.15 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_local_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_local_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 6.20.4 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_local_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_local_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 6.20.4 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_param_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_param_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 6.20.2 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_param_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_param_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 6.20.2 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_param_local_static_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_param_local_static_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 6.20.2 8.10 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_variable_hier_derived_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_variable_hier_derived_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 6.8 8.13 8.15 23.6 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_variable_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_variable_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 6.8 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_for_variable_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_for_variable_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.4 6.8 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_function_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_function_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 13.4 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_function_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_function_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 13.4 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_function_local_static_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_function_local_static_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 13.4 8.10 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_local_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_local_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.4 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_local_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_local_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.4 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_local_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_local_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.4 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_param_hier_derived_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_param_hier_derived_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.2 8.13 8.15 23.6 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_param_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_param_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.2 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_param_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_param_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.20.2 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_variable_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_variable_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.8 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_variable_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_variable_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.8 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_gen_if_variable_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_gen_if_variable_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 27.5 6.8 8.9 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_module_function_hier_derived_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_function_hier_derived_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 13.4 8.13 8.15 8.9 23.6 | Icarus Verilog 13.0 ||
| [`test_gen_cross_scopeclass_module_function_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_function_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 13.4 | Icarus Verilog 13.0 ||
| [`test_gen_cross_scopeclass_module_function_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_function_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 13.4 | Icarus Verilog 13.0 ||
| [`test_gen_cross_scopeclass_module_local_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_local_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 6.20.4 | Icarus Verilog 13.0 ||
| [`test_gen_cross_scopeclass_module_local_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_local_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 6.20.4 8.9 | Icarus Verilog 13.0 ||
| [`test_gen_cross_scopeclass_module_local_local_static_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_local_local_static_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 6.20.4 8.10 | Verilator 5.052 ||
| [`test_gen_cross_scopeclass_module_param_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_param_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 6.20.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_scopeclass_module_param_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_param_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 6.20.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_scopeclass_module_param_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_param_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 6.20.2 8.9 | Icarus Verilog 13.0 ||
| [`test_gen_cross_scopeclass_module_variable_local_instance_none`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_variable_local_instance_none.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 6.8 | Icarus Verilog 13.0 ||
| [`test_gen_cross_scopeclass_module_variable_local_instance_outer`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_variable_local_instance_outer.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 6.8 | Icarus Verilog 13.0 ||
| [`test_gen_cross_scopeclass_module_variable_local_instance_property`](../../tests/gen/ch8/test_gen_cross_scopeclass_module_variable_local_instance_property.sv) |クラスのメソッドは、クラスを宣言したスコープの名前に結合する| 8.3 23.9 23.2.1 6.8 8.9 | Icarus Verilog 13.0 ||

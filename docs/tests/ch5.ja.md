<a id="clause-5-lexical-conventions"></a>

# 第5章：字句規則

[English](ch5.md) / [日本語](ch5.ja.md)

[すべての章](README.ja.md) .テストは533本で、そのうち415本が生成されたものです。このページは、テストのメタデータから`tools/suite_catalog.py`が書きます。このページではなく、テストを編集してください。

初めて読む場合は、[実在テストを入力から期待値まで読み解く](../faq.md#q49-read-a-real-test)を参照してください。oracle欄は固定版による確認の記録です。[現在のビルドの合格を保証しない理由](../faq.md#q4-are-expected-outputs-copied-from-a-simulator)を確認してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_lexical_comments_and_keyword_identifiers`](../../tests/ch5/test_lexical_comments_and_keyword_identifiers.sv) |コメントとスペースはトークンを分離しますが、エスクアードキーワードと大文字識別子は使えます。| 5.2 5.3 5.6.2 | Icarus Verilog 13.0 ||
| [`test_lexical_stream_distinguishes_comments_strings_and_escaped_names`](../../tests/ch5/test_lexical_stream_distinguishes_comments_strings_and_escaped_names.sv) |文字列とエスケープ識別子の中のコメントに似た文字を保ち、隣接する演算子と数値を別のトークンとして扱う| 5.2 5.6.1 5.9.1 | Icarus Verilog 13.0 ||
| [`test_end_of_file_separates_tokens`](../../tests/ch5/test_end_of_file_separates_tokens.sv) |ソースファイルの終わりは空白であるため、トークンが終わった直後に新しい行が入らないファイルは完了し、最後のトークンは次のファイルの最初のトークンに入らない。| 5.3 | Icarus Verilog 13.0 |複数のファイル|
| [`test_free_format_layout`](../../tests/ch5/test_free_format_layout.sv) |空白、タブ、新しい行、フォームフィードで区切るだけで、文字列リテラル内の空白とタブは保持されます。| 5.3 5.2 5.9 | Icarus Verilog 13.0 ||
| [`test_white_space_kinds_separate_tokens`](../../tests/ch5/test_white_space_kinds_separate_tokens.sv) |空白、タブ、新しい行、フォームフィード、ファイルの終わりなどの各種の空白は、それ以外は1つのトークンを形成する2つのトークン を分離します。 つまり、 & &b は論理的な AND ではなく、縮小 AND を伴うビット単位の AND です。| 5.3 A.9.4 A.10 | Icarus Verilog 13.0 |複数のファイル|
| [`test_block_comment_not_nested`](../../tests/ch5/test_block_comment_not_nested.sv) |ブロックコメントはネストされません。最初の終了トークンは、より多くの開始トークンを持つブロックコメントを閉じます。一行のコメントトークンはブロックコメント内で意味を持たない。| 5.4 | Verilator 5.052 ||
| [`test_comment_forms`](../../tests/ch5/test_comment_forms.sv) |1 行とブロックコメント: ブロックコメントは最初の閉じる区切りで終わり、それぞれの形の区切りは互いに意味を持たない| 5.4 | Icarus Verilog 13.0 ||
| [`test_comment_text_and_end_forms`](../../tests/ch5/test_comment_text_and_end_forms.sv) |ブロックコメントには、最初の閉じ区切りまで任意の文字を含めることができ、空でも複数行にわたってもよい。1行コメントは内容の有無にかかわらず改行で終わり、次の行から再びソーステキストとなる。| 5.4 A.9.2 | Verilator 5.052 ||
| [`test_operator_token_lengths`](../../tests/ch5/test_operator_token_lengths.sv) |演算子は1、2、3文字のトークンである。単項演算子はオペランドの前、二項演算子は2つのオペランドの間に置きます。条件演算子は、3つのオペランドの間に2つの演算子文字を使います。| 5.5 11.3 11.4.10 11.4.5 11.4.6 | Icarus Verilog 13.0 ||
| [`test_operator_unary_binary_token_boundaries`](../../tests/ch5/test_operator_unary_binary_token_boundaries.sv) |隣接する一値演算子と二値演算子はそれぞれの役割を保持する| 5.5 | Icarus Verilog 13.0 ||
| [`test_A_extra_lexical_spaces`](../../tests/ch5/test_A_extra_lexical_spaces.sv) |単純識別子、システムタスク識別子、無基準無サイズリテラル、時間リテラルは埋め込みスペースなしで書かれます。 $b , $display , '0と10nsはそれぞれ1つのトークンです。| 5.6 5.7 5.9 A.10 | Icarus Verilog 13.0 ||
| [`test_identifier_1024_characters`](../../tests/ch5/test_identifier_1024_characters.sv) |識別子の長さを制限する実装は、1024 文字の名前を受け入れ、最後の文字のみが異なる場合はそれらを区別する。| 5.6 21.2.1.5 | Icarus Verilog 13.0 |複数のファイル|
| [`test_identifier_categories_in_declarations`](../../tests/ch5/test_identifier_categories_in_declarations.sv) |設計がmodule、インスタンス、net、変数、3方向すべてのポート、task、function、名前付きブロック、generateブロック、genvar、パラメータ、型、列挙値、構造体メンバ、interface、配列、動的配列、添字変数、仮引数に付ける名前は識別子であり、それぞれテストが値や効果を表示するオブジェクトを指す| 5.6 5.6.1 6.18 27.4 A.9.3 A.10 | Icarus Verilog 13.0 ||
| [`test_identifier_forms`](../../tests/ch5/test_identifier_forms.sv) |下線と大文字と小文字を混ぜた識別子を使い、ブロック名を生成します| 5.6 27.4 | Icarus Verilog 13.0 ||
| [`test_identifier_if_suffix`](../../tests/ch5/test_identifier_if_suffix.sv) |"if" "(" で終わる識別子は if キーワードではありません。| 5.6 5.6.2 | Icarus Verilog 13.0 ||
| [`test_identifier_leading_underscore`](../../tests/ch5/test_identifier_leading_underscore.sv) |_133_ や _1e5 のような下線で始まり、数字を含む識別子| 5.6 5.7.1 | Icarus Verilog 13.0 ||
| [`test_identifier_length_boundary`](../../tests/ch5/test_identifier_length_boundary.sv) |最後の文字だけが異なる名前で別々の変数を参照する| 5.6 | Icarus Verilog 13.0 ||
| [`test_identifier_simple_escaped_and_system_name_forms`](../../tests/ch5/test_identifier_simple_escaped_and_system_name_forms.sv) |文字または下線で始まり、数字、下線、ドル記号を持つ単純な一文字識別子は大小分けされます。エスケープされた識別子は、 それらを終わらせる空白 (空白、タブ、新しい行) まで印刷可能な文字を保持し、単純な識別子と同じ文字で同じオブジェクトを名付けます。システムの関数名は文字と数字と下線とドル記号を含みます| 5.6 5.6.1 5.6.3 A.9.3 | Icarus Verilog 13.0 ||
| [`test_illegal_identifier_starts_with_digit`](../../tests/ch5/test_illegal_identifier_starts_with_digit.sv) |数字で始まる単純な識別子は拒否されます| 5.6 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_keyword_as_identifier`](../../tests/ch5/test_illegal_keyword_as_identifier.sv) |変数の名前として使用された予約キーワードは拒否されました| 5.6 5.6.2 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_lexical_identifiers`](../../tests/ch5/test_lexical_identifiers.sv) |テストの項目は、IEEE 1800-2023章、5.6章、識別子とキーワードである。| 5.6 | Icarus Verilog 13.0 ||
| [`test_simple_identifier_character_set`](../../tests/ch5/test_simple_identifier_character_set.sv) |単純識別子は文字、数字、ドル記号、下線で構成され、文字または下線で始まり、大小文字を区別し、他の文字で終わります。エスクアード識別子はその文字を保持します。| 5.6 5.6.1 | Icarus Verilog 13.0 ||
| [`test_escaped_identifier_character_domain`](../../tests/ch5/test_escaped_identifier_character_domain.sv) |標準の例の多文字名とエスクアードキーワードと同様に、長い名前の中に数字記号を含む、33から126までの印刷可能なASCII文字はすべてエスクアード識別子に表示される。| 5.6.1 | Icarus Verilog 13.0 ||
| [`test_escaped_identifier_comment_chars`](../../tests/ch5/test_escaped_identifier_comment_chars.sv) |コメントの区切り文字を含むエスケープしない識別子はコメントではなく名前であり、演算子の後ろにも表示されます。| 5.6.1 11.4.1 11.4.2 | Icarus Verilog 13.0 ||
| [`test_escaped_identifier_printable_and_keywords`](../../tests/ch5/test_escaped_identifier_printable_and_keywords.sv) |ASCII 文字はすべて印刷可能で、バックスラッシュと終わりの空白は名前の一部ではなく、単純なスペルと同じで、エスクープキーワードは通常の識別子です。| 5.6.1 | Verilator 5.052 ||
| [`test_escaped_identifier_with_dot`](../../tests/ch5/test_escaped_identifier_with_dot.sv) |点を含むエスケープしない識別子は単一の単純な名前であり、同じ文字を持つ階層名とは異なります。| 5.6.1 23.6 | Icarus Verilog 13.0 ||
| [`test_illegal_system_name_space_after_dollar`](../../tests/ch5/test_illegal_system_name_space_after_dollar.sv) |システムタスクの名前とドル記号の間の空白は無視されます| 5.6.3 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_system_call_argument_forms`](../../tests/ch5/test_system_call_argument_forms.sv) |システムタスクとシステム関数は、その構文の 3 つの引数の形で呼ばれる: 省略可能な引数の並び（空の引数を含んでよい）;データ型（単独、または式を続けたもの）;そして、位置を省略した式の後にクロッキングイベントを続けたもの| 5.6.3 21.2.1 20.6.2 20.7 16.9.3 |規格のみ||
| [`test_system_function_names_cell_reset_and_attributes`](../../tests/ch5/test_system_function_names_cell_reset_and_attributes.sv) |標記関数は、セルタグと数値インスタンス属性を検査する。| 5.6.3 22.10 37.83 38.37.1 |規格のみ| VPI |
| [`test_system_name_dollar_prefix_not_escaped`](../../tests/ch5/test_system_name_dollar_prefix_not_escaped.sv) |ユーザー名は、ユーザーが指定した名前である。ユーザー名はユーザーの名前と同じである。ユーザー名は、ユーザーが指定した名称である。ユー ザ名は、ユ ーザが指定する名前である。| 5.6.3 5.6.1 | Verilator 5.052 ||
| [`test_tool_system_function_raw_simulation_time`](../../tests/ch5/test_tool_system_function_raw_simulation_time.sv) |Icarusのsimtimeは時間単位が異なるスコープでも同じtick数を返し、timeは各スコープの単位で値を返す| 5.6.3 20.3.1 | Icarus Verilog 13.0 ||
| [`test_directive_crosses_files_in_one_compilation_unit`](../../tests/ch5/test_directive_crosses_files_in_one_compilation_unit.sv) |先に読むソースファイルのマクロ定義は、同じコンパイル単位の別ファイルから参照できる| 5.6.4 3.12.1 | Icarus Verilog 13.0 |複数のファイル|
| [`test_directive_effect_from_read_point`](../../tests/ch5/test_directive_effect_from_read_point.sv) |コンパイラ指令は、読み込まれたときに効果を発揮し、他の指令が変更するまで、コンパイラユニットの残りの部分に対して、モジュール境界を超えて保持されます。| 5.6.4 22.5.1 22.5.2 | Icarus Verilog 13.0 ||
| [`test_directive_redefinition_read_order`](../../tests/ch5/test_directive_redefinition_read_order.sv) |マクロの再定義は、後での使用に影響しますが、既に読まれた宣言には影響しません| 5.6.4 22.5.1 | Icarus Verilog 13.0 ||
| [`test_directives_from_nested_include_persist_until_superseded`](../../tests/ch5/test_directives_from_nested_include_persist_until_superseded.sv) |入れ子のインクルードから来たマクロと暗黙ネット型の指定を後続の設計要素へ適用し、別の指定で置き換える。| 5.6.4 22.2 22.4 22.5.1 22.8 | Icarus Verilog 13.0 |複数のファイル、x/z|
| [`test_illegal_implicit_net_after_include_default_nettype_none`](../../tests/ch5/test_illegal_implicit_net_after_include_default_nettype_none.sv) |インクルード内の暗黙ネット禁止が、呼び出し元のファイルに戻った後も有効であることを検査する。| 5.6.4 22.2 22.8 | Icarus Verilog 13.0 |規格違反の設計 複数のファイル|
| [`test_tool_directive_controls_only_named_file`](../../tests/ch5/test_tool_directive_controls_only_named_file.sv) |Verilatorの設定指示子は指定したファイルの幅切り詰め診断を抑制する| 5.6.4 |規格のみ|複数のファイル|
| [`test_constants_edge_cases`](../../tests/ch5/test_constants_edge_cases.sv) |テスト: 定数エッジの場合| 5.7 | Icarus Verilog 13.0 ||
| [`test_ieee1800_2023_literal_edge`](../../tests/ch5/test_ieee1800_2023_literal_edge.sv) |文字の端の大文字| 5.7 5.7.1 5.7.2 5.9 6.11 6.16 10.7 | Icarus Verilog 13.0 | x/z |
| [`test_illegal_based_value_embedded_space`](../../tests/ch5/test_illegal_based_value_embedded_space.sv) |基底リテラルの値の数字の内部のスペースは拒否されます| 5.7 5.7.1 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_decimal_number_embedded_space`](../../tests/ch5/test_illegal_decimal_number_embedded_space.sv) |小数点数の数字の内側のスペースは拒否されます| 5.7 5.7.1 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_real_number_embedded_space`](../../tests/ch5/test_illegal_real_number_embedded_space.sv) |実数の指数とマンチサの間の空白は拒否されます| 5.7 5.7.2 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_time_literal_space_before_unit`](../../tests/ch5/test_illegal_time_literal_space_before_unit.sv) |時間リテラルの数字と単位の間の空白は無視されます| 5.7 5.8 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_unbased_unsized_literal_space`](../../tests/ch5/test_illegal_unbased_unsized_literal_space.sv) |基準のない無限リテラルのアポストロフと値の間の空白は無視されます| 5.7 5.7.1 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_number_grammar_every_base_digit_and_real_form`](../../tests/ch5/test_number_grammar_every_base_digit_and_real_form.sv) |各基数のサイズ指定あり／なしの整数リテラル、s／Sと基数文字の大文字／小文字、x・X・z・Z・?を含む全数字、最初の数字より後のアンダースコア、xまたはzの1桁だけの十進数、指数符号の有無を含む固定小数点／指数形式の実数、および基数・サイズ未指定リテラル| 5.7 5.7.1 5.7.2 A.8.7 | Icarus Verilog 13.0 | x/z |
| [`test_primary_literal_categories_as_operands`](../../tests/ch5/test_primary_literal_categories_as_operands.sv) |4 種の primary のリテラル、すなわち数値、時間リテラル、unbased unsized リテラル、文字列リテラルは、それぞれ式のオペランドになり、そこで自分の値を与える| 5.7 5.7.1 5.7.2 5.8 5.9 | Icarus Verilog 13.0 ||
| [`test_real_literal_syntax_forms`](../../tests/ch5/test_real_literal_syntax_forms.sv) |実数リテラルは、固定小数点形式、または小数部の有無を選べる十進仮数にe／Eと省略可能な符号付き指数を続けた形式で記述し、どちらもreal値となる| 5.7 5.7.2 | Icarus Verilog 13.0 ||
| [`test_based_literal_letters_and_tokens`](../../tests/ch5/test_based_literal_letters_and_tokens.sv) |基底文字、s 指定子、基底リテラルの十六進数数字は大小を区別しない。値の前に空白を入れ、サイズの後に空白を入れることができる。3 つのトークンはマクロから来ることができ、各基底はそれぞれ独自の数字を取る。| 5.7.1 5.7 | Icarus Verilog 13.0 | x/z |
| [`test_based_literal_size_is_exact_width`](../../tests/ch5/test_based_literal_size_is_exact_width.sv) |基数付きリテラルのサイズ定数は、値の桁がより少ないビットで表せる場合でもそのまま正確な幅になることを、 $bits 、ゼロ詰めの %b と %h の表示、サイズ付きリテラルの連結が示す| 5.7.1 | Icarus Verilog 13.0 ||
| [`test_boundary_values`](../../tests/ch5/test_boundary_values.sv) |角の場合 - 境界値| 5.7.1 6.11 11.4.3 11.4.10 | Icarus Verilog 13.0 ||
| [`test_format_hex`](../../tests/ch5/test_format_hex.sv) |フォーマット Hex テスト| 5.7.1 11.5.1 | Icarus Verilog 13.0 ||
| [`test_illegal_based_literal_apostrophe_space`](../../tests/ch5/test_illegal_based_literal_apostrophe_space.sv) |基底リテラルのアポストロフと基底文字の間の空白は無視されます| 5.7.1 5.7 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_based_literal_sign_after_base`](../../tests/ch5/test_illegal_based_literal_sign_after_base.sv) |基礎形式と基礎リテラルの値の間のマイナス記号は拒否されます| 5.7.1 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_based_literal_signed_base_space`](../../tests/ch5/test_illegal_based_literal_signed_base_space.sv) |符号付き基底指定子の s と基底文字の間の空白は無視されます| 5.7.1 5.7 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_based_literal_zero_size`](../../tests/ch5/test_illegal_based_literal_zero_size.sv) |基数付きリテラルのサイズ定数はゼロでない符号なしの十進数でなければならないので、リテラル 0'd1 はエラーになる| 5.7.1 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_decimal_literal_digit_and_x`](../../tests/ch5/test_illegal_decimal_literal_digit_and_x.sv) |普通の数字と x の数字を混ぜた小数点リテラルは拒否されます| 5.7.1 | Icarus Verilog 13.0 |規格違反のデザイン x/z|
| [`test_illegal_decimal_literal_two_unknown_digits`](../../tests/ch5/test_illegal_decimal_literal_two_unknown_digits.sv) |未知の2桁の小数点リテラルを拒否| 5.7.1 | Icarus Verilog 13.0 |規格違反のデザイン x/z|
| [`test_int_literal_edge_cases`](../../tests/ch5/test_int_literal_edge_cases.sv) |テスト: 整数リテラルの端の場合| 5.7.1 | Icarus Verilog 13.0 ||
| [`test_lexical_numbers`](../../tests/ch5/test_lexical_numbers.sv) |章5.7：数字| 5.7.1 5.7.2 | Icarus Verilog 13.0 | x/z |
| [`test_literal_base`](../../tests/ch5/test_literal_base.sv) |文字ベース形式のテスト| 5.7.1 | Icarus Verilog 13.0 ||
| [`test_literal_corner`](../../tests/ch5/test_literal_corner.sv) |様々な文字形式と表現をテスト| 5.7.1 5.7.2 5.9 6.16 | Icarus Verilog 13.0 | x/z |
| [`test_literal_format`](../../tests/ch5/test_literal_format.sv) |文字形式テスト| 5.7.1 21.2.1.1 | Icarus Verilog 13.0 ||
| [`test_literal_unsized_width_and_sign_extension`](../../tests/ch5/test_literal_unsized_width_and_sign_extension.sv) |非サイズリテラルは少なくとも32ビットであり、値と符号が必要な限り多く、integerリテラルは符号付きlogicベクトル\[ n-1:0 \]、サイズ付き符号付きまたは負のリテラルは符号なしまたは符号付きlogicターゲットに符号を拡張したものであり、単純小数点リテラルは一進符号を持つことができる。| 5.7.1 6.20.2 | Icarus Verilog 13.0 | x/z |
| [`test_literal_xz_digit_widths_and_padding`](../../tests/ch5/test_literal_xz_digit_widths_and_padding.sv) |x、z、?の1桁は、16進数では4ビット、8進数では3ビット、2進数では1ビットを設定する。xとzは大文字小文字を区別しない。指定された最左のbitがxまたはzのリテラルは、その値で埋められる。また、サイズを指定しない符号なしのリテラルは、文脈の幅までその値で拡張される。| 5.7.1 | Icarus Verilog 13.0 | x/z |
| [`test_literals_macros_specify`](../../tests/ch5/test_literals_macros_specify.sv) |基底リテラル、下線、実数と文字列リテラル、マクロ、specparam を使用する| 5.7.1 22.5.1 5.12 6.20.5 | Icarus Verilog 13.0 ||
| [`test_logic_literal_edge_cases`](../../tests/ch5/test_logic_literal_edge_cases.sv) |テスト: 論理リテラルエッジケース| 5.7.1 | Icarus Verilog 13.0 ||
| [`test_primary_literal_forms_number_time_unbased_string`](../../tests/ch5/test_primary_literal_forms_number_time_unbased_string.sv) |一次リテラルには、アンダースコアと符号を伴う2進・8進・10進・16進の数値、数値の直後に単位を置く時間リテラル、アポストロフの直後に0または1を置く基数・サイズなしリテラル、および文字列リテラルがあります。それぞれの値と幅を与えます 遅延時間の単位としては| 5.7.1 5.7.2 5.8 5.9 A.8.4 A.10 | Icarus Verilog 13.0 ||
| [`test_unbased_unsized_fill_and_self_width`](../../tests/ch5/test_unbased_unsized_fill_and_self_width.sv) |基準のない無限リテラルは、文脈に必要な bit 個の値を 0 , 1 、x または z に設定し、符号がなく、自己決定文脈において bit 個の値を持つ。| 5.7.1 | Icarus Verilog 13.0 | x/z |
| [`test_underscore_literal`](../../tests/ch5/test_underscore_literal.sv) |二進法、十六進法、十進リテラルの下線は値を変更しません| 5.7.1 | Icarus Verilog 13.0 ||
| [`test_unsized_fill_all_values`](../../tests/ch5/test_unsized_fill_all_values.sv) |単一の bit リテラル '0 , '1 , 'x と 'z は 8 - bit , 33 - bit と 65 - bit の文脈の bit を満たし、自分で決めた文脈では幅が 1 である。| 5.7.1 | Icarus Verilog 13.0 | x/z |
| [`test_unsized_fill_wide_part_select_nba`](../../tests/ch5/test_unsized_fill_wide_part_select_nba.sv) |ノンブロッキング代入において、'1 のようなサイズのないフィルリターナルは、32 ビットよりも広い部分選択の全幅を埋めます。| 5.7.1 11.6.1 10.4.2 11.5.1 | Icarus Verilog 13.0 ||
| [`test_unsized_wide_literal`](../../tests/ch5/test_unsized_wide_literal.sv) |32ビット以上が必要なサイズのない小数リテラルは、32ビットに切り離される代わりに、必要な幅を得る| 5.7.1 | Icarus Verilog 13.0 ||
| [`test_illegal_real_literal_exponent_no_leading_digit`](../../tests/ch5/test_illegal_real_literal_exponent_no_leading_digit.sv) |リテラルの意味です2e - 7 は小数点前の数字がないので拒否されます| 5.7.2 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_real_literal_exponent_no_trailing_digit`](../../tests/ch5/test_illegal_real_literal_exponent_no_trailing_digit.sv) |リテラルの4ですE3 は小数点と指数の間に数字がないので、拒否されます| 5.7.2 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_real_literal_no_leading_digit`](../../tests/ch5/test_illegal_real_literal_no_leading_digit.sv) |リテラルの意味です12 は小数点前の数字がないので拒否されます| 5.7.2 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_real_literal_no_trailing_digit`](../../tests/ch5/test_illegal_real_literal_no_trailing_digit.sv) |実数字 9. は小数点後の数字がないので、拒否されます。| 5.7.2 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_real_literal_edge_cases`](../../tests/ch5/test_real_literal_edge_cases.sv) |テスト：実数リテラルの境界ケース| 5.7.2 6.12 | Icarus Verilog 13.0 ||
| [`test_real_literal_shortreal_cast`](../../tests/ch5/test_real_literal_shortreal_cast.sv) |実数リテラルを shortreal 型に変換する。これは IEEE 754 単精度に丸めます。| 5.7.2 6.24.1 6.12 |規格のみ||
| [`test_time_literal_default_and_actual_use_their_own_scope_units`](../../tests/ch5/test_time_literal_default_and_actual_use_their_own_scope_units.sv) |既定引数と二つの呼び出し側にある同じ時刻リテラルは、それぞれを記述したスコープの単位で三つの値を取る| 5.8 13.5.3 3.14.2.2 | Verilator 5.052 ||
| [`test_time_literal_every_unit`](../../tests/ch5/test_time_literal_every_unit.sv) |時間リテラルは integer または固定点数で、次に単位 fs、ps、ns、us、ms、s のいずれかが続き、その値は現在の時間単位にスケールされます。| 5.8 3.14.2.2 | Icarus Verilog 13.0 ||
| [`test_time_literal_parameter_overrides_use_instantiating_scope_units`](../../tests/ch5/test_time_literal_parameter_overrides_use_instantiating_scope_units.sv) |モジュールパラメーターの既定値と二つのインスタンスの上書きは、それぞれのスコープの単位で同じ時刻リテラルを変換する| 5.8 23.10.2 3.14.2.2 | Verilator 5.052 ||
| [`test_time_literal_scaled_to_unit`](../../tests/ch5/test_time_literal_scaled_to_unit.sv) |遅延のタイムリテラルはモジュールの時間単位にスケールされ、$time は時間を整数単位に丸めます。$realtime は分数を保持します。| 5.8 22.7 20.3.1 20.3.3 | Icarus Verilog 13.0 ||
| [`test_time_literal_scaling`](../../tests/ch5/test_time_literal_scaling.sv) |時間リテラルは、式や遅延において、現在の時間単位にスケールした実値です。| 5.8 3.14.2.1 20.3.3 | Icarus Verilog 13.0 ||
| [`test_time_literal_units_and_fraction`](../../tests/ch5/test_time_literal_units_and_fraction.sv) |時間リテラルは、integer または固定点数値部分と、fs、ps、ns、us、ms、s の単位の一つを持ち、それぞれが現在の時間単位に変換されます。| 5.8 | Icarus Verilog 13.0 ||
| [`test_illegal_quoted_string_newline`](../../tests/ch5/test_illegal_quoted_string_newline.sv) |引用文字列にはエスクアプトされていない新しい行を含めることはできません| 5.9 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_lexical_strings`](../../tests/ch5/test_lexical_strings.sv) |章 5.9 : 文字列リテラル| 5.9 5.9.1 6.16 | Verilator 5.052 ||
| [`test_quoted_string_items_and_every_escape_form`](../../tests/ch5/test_quoted_string_items_and_every_escape_form.sv) |引用文字列は、バックスラッシュや直接のダブル引用以外の印刷可能な文字を含み、 Table 5-1 の文字の前のバックスラッシュ、他の文字の前、新しい行の前、1から3の八進数の数字の前、1から2の十六進数の数字を含む x の前のすべての形式のエスクープ文字列を含みます。| 5.9 5.9.1 A.8.8 | Icarus Verilog 13.0 ||
| [`test_raw_control_byte_string_literal`](../../tests/ch5/test_raw_control_byte_string_literal.sv) |リテラルの垂直タブをサポートする実装はエスケープ表記と同じ文字列バイト列を保持する| 5.9 5.9.1 |規格のみ||
| [`test_string_literal_cast_justification`](../../tests/ch5/test_string_literal_cast_justification.sv) |文字列リテラルを packed 型の配列に変換すると、右に並べられ、 unpacked 型の配 列に変換する場合は、左に並べられます。| 5.9 6.24.1 |規格のみ||
| [`test_string_literal_no_length_limit`](../../tests/ch5/test_string_literal_no_length_limit.sv) |引用文字列リテラルは、1024-文字の最小識別子限界 5.6 より長い 2048 文字の一つで、その正確な長さと文字数で受け入れられます。| 5.9 | Icarus Verilog 13.0 ||
| [`test_string_literal_packed_bytes_and_compare`](../../tests/ch5/test_string_literal_packed_bytes_and_compare.sv) |packed バイトの配列に保存された文字列リテラルはフラットベクトルのエンコーディングを持ち、文字列オペランドと共に使用されたリテラルは文字列に変換され、文字ごとに比較されます。| 5.9 6.16 | Icarus Verilog 13.0 ||
| [`test_string_literal_to_unpacked_byte_array`](../../tests/ch5/test_string_literal_to_unpacked_byte_array.sv) |文字列リテラルは、バイトの unpacked 配列に割り当てられ、左の要素からそれを埋め込み、残りの部分を 0 で埋め込む。| 5.9 7.4 |規格のみ||
| [`test_triple_quoted_and_quoted_string_contents`](../../tests/ch5/test_triple_quoted_and_quoted_string_contents.sv) |文字列リテラルは引用符または三重引用符の文字列です。三重引用符の文字列では、改行と二重引用符を、その連続2文字も含め通常の文字として保持します。一方、バックスラッシュは、通常の引用符付き文字列と同じエスケープシーケンスを開始します。| 5.9 5.9.1 A.8.8 | Verilator 5.052 ||
| [`test_triple_quoted_string`](../../tests/ch5/test_triple_quoted_string.sv) |三重引用符文字列は新しい行と二重引用符を保持し、その中のエスケープした新しい行は行を続けます。| 5.9 5.9.1 | Verilator 5.052 ||
| [`test_illegal_string_hex_escape_z_digit`](../../tests/ch5/test_illegal_string_hex_escape_z_digit.sv) |2 番目の数字が z の文字列リテラルにおける 16 進数のエスケープシーケンスは拒否されます| 5.9.1 |規格のみ|規格違反の設計|
| [`test_illegal_string_octal_escape_z_digit`](../../tests/ch5/test_illegal_string_octal_escape_z_digit.sv) |文字列リテラルの八進数エスクアールシーケンスは、2 番目の数字が z のときは拒否されます。| 5.9.1 |規格のみ|規格違反の設計|
| [`test_string_backslash_newline_continuation`](../../tests/ch5/test_string_backslash_newline_continuation.sv) |改行の前のバックスラッシュは文字列リテラルを継続し、改行の前の2つのバックスラッシュは1文字のバックスラッシュになります。また、三重引用符の文字列でも、\"と\nのエスケープを引き続き解釈します。| 5.9.1 5.9 | Verilator 5.052 ||
| [`test_string_escape_character_codes`](../../tests/ch5/test_string_escape_character_codes.sv) |表 5-1 の各エスクープシーケンスは固定コードを持つ1文字を返します。八進数と十六進数のエスクープはそれぞれ3桁と2桁の数字しか取れません。他の文字のエスクープはその文字のみを保持します。| 5.9.1 5.9 | Icarus Verilog 13.0 ||
| [`test_string_octal_escape_outside_byte_range`](../../tests/ch5/test_string_octal_escape_outside_byte_range.sv) |8進エスケープの377はbyteの範囲内で、上限を超える場合はツールが拒否してよい| 5.9.1 |規格のみ||
| [`test_illegal_struct_literal_flattened_array_elements`](../../tests/ch5/test_illegal_struct_literal_flattened_array_elements.sv) |各要素の括弧なしの全メンバ値をリストする構造の配列のリテラルは拒否されます。| 5.10 10.9.1 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_struct_literal_flattened_nested_member`](../../tests/ch5/test_illegal_struct_literal_flattened_nested_member.sv) |括弧を含まないネスト構造のメンバをリストする構造リテラルは拒否されます。| 5.10 10.9.2 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_nested_literal_replication_members`](../../tests/ch5/test_nested_literal_replication_members.sv) |内蔵構造と配列リテラルは次元境界と名前付きメンバを保持します| 5.10 5.11 | Verilator 5.052 ||
| [`test_array_literal_index_type_default_keys`](../../tests/ch5/test_array_literal_index_type_default_keys.sv) |配列リテラルは、要素を索引、要素や部分配列の型、default でキー付けできる;索引キーは型キーに、型キーは default に優先し、部分配列の要素にだけ合う型はそれぞれの部分配列の中で適用される| 5.11 10.9.1 |規格のみ||
| [`test_array_literal_nesting`](../../tests/ch5/test_array_literal_nesting.sv) |次元ごとに一つの括弧レベルをネストする配列リテラル、1次元内で作用する複製、インデックスとデフォルトキーを持つキャストまたは代入からリテラルのタイプを取得する。| 5.11 10.9.1 10.8 | Verilator 5.052 ||
| [`test_attrib_module`](../../tests/ch5/test_attrib_module.sv) |テスト: モジュール属性| 5.12 | Icarus Verilog 13.0 | x/z |
| [`test_attrib_signal`](../../tests/ch5/test_attrib_signal.sv) |テスト: 信号属性| 5.12 | Icarus Verilog 13.0 ||
| [`test_attribute_instance_specifications`](../../tests/ch5/test_attribute_instance_specifications.sv) |属性インスタンスは、モジュール、ネット、変数、モジュールインスタンス、ポート接続、演算子、関数コールの前に、1つ以上のコンマで区切られた属性スペックを持つ。特性は属性名または値として定数式を持つ名前であり、属性は値を変更しません| 5.12 A.9.1 | Icarus Verilog 13.0 ||
| [`test_attribute_latch_generate`](../../tests/ch5/test_attribute_latch_generate.sv) |変数 always_latch の属性と生成ループの変数| 5.12 9.2.2.3 27.4 | Icarus Verilog 13.0 ||
| [`test_attribute_prefix_positions`](../../tests/ch5/test_attribute_prefix_positions.sv) |属性のインスタンスはモジュール、宣言、モジュール項目、文、生成項目、ポート接続、ANSIポート宣言のプレフィックスとして受け入れられ、任意の属性名は値を変更しません。| 5.12 | Verilator 5.052 ||
| [`test_duplicate_attribute_advisory_sites`](../../tests/ch5/test_duplicate_attribute_advisory_sites.sv) |重複属性の任意警告は、両方の属性表記で同じ宣言内の名前の重複を対象にする| 5.12 |規格のみ||
| [`test_illegal_attribute_instance_nested`](../../tests/ch5/test_illegal_attribute_instance_nested.sv) |属性のインスタンスが他の属性のインスタンスの中に書かれた場合は拒否されます。| 5.12 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_illegal_attribute_value_contains_attribute`](../../tests/ch5/test_illegal_attribute_value_contains_attribute.sv) |属性のインスタンスを含む値式を拒否する属性| 5.12 | Verilator 5.052 |規格違反の設計|
| [`test_vpi_attribute_default_bit_and_last_value`](../../tests/ch5/test_vpi_attribute_default_bit_and_last_value.sv) |値を付けずに書いた属性は値 1 の bit であり、値を付けて書いた属性はその値の型を取る。1 つの要素が同じ属性名を、1 つの attribute instance の中でも 2 つにまたがっても複数回持つときは最後の値を保ち、最後のものが値を持たないときもそうである| 5.12 37.83 |規格のみ| VPI |
| [`test_builtin_method_forms_after_mutation`](../../tests/ch5/test_builtin_method_forms_after_mutation.sv) |括弧付きと引数なしの内蔵メソッドの形式は同じ更新オブジェクトを観察します。| 5.13 | Verilator 5.052 ||
| [`test_builtin_method_optional_parens`](../../tests/ch5/test_builtin_method_optional_parens.sv) |引数なしで呼び出された内蔵メソッド、またはデフォルトの引数のみで呼び出されたメソッドは空の括弧を省略できます。| 5.13 7.5.2 7.9.1 6.16.1 6.19.5.3 7.10.2.3 | Verilator 5.052 ||
| [`test_builtin_methods_unaffected_by_pli_systf`](../../tests/ch5/test_builtin_methods_unaffected_by_pli_systf.sv) |$size と $len を登録する VPI アプリケーションは、システム関数 $size を置き換えて $len を追加するが、動的配列とキューの組み込みメソッド size と文字列の len は自分の結果を保つ| 5.13 36.3.2 |規格のみ| VPI |
| [`test_global_system_calls_and_object_methods`](../../tests/ch5/test_global_system_calls_and_object_methods.sv) |キューのメソッドは呼び出し先のキューだけを更新する。$time はどのプロセスからも参照でき、$finish は他のプロセスも終了させる。| 5.13 20.2 20.3.1 7.10.2.4 | Icarus Verilog 13.0 ||
| [`test_illegal_method_implicit_variable_without_parentheses`](../../tests/ch5/test_illegal_method_implicit_variable_without_parentheses.sv) |結果が暗黙変数として選択された括弧のない内蔵メソッドコールは拒否されます。| 5.13 13.4.1 6.16 |規格のみ|規格違反の設計|

<a id="generated-by-generatorsinteraction_agglitpy"></a>

## `generators/interaction_agglit.py`が生成

テスト48本。スイートのREADMEの"Generated tests"を参照してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_gen_cross_agglit_default_fill1_init`](../../tests/gen/ch5/test_gen_cross_agglit_default_fill1_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.1 10.9.2 5.7.1 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_default_fillx_init`](../../tests/gen/ch5/test_gen_cross_agglit_default_fillx_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.1 10.9.2 5.7.1 6.11 10.8 6.8 |規格のみ| x/z |
| [`test_gen_cross_agglit_default_neg_typed`](../../tests/gen/ch5/test_gen_cross_agglit_default_neg_typed.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.1 10.9.2 5.7.1 10.7 10.9 13.3 |規格のみ||
| [`test_gen_cross_agglit_default_real_param`](../../tests/gen/ch5/test_gen_cross_agglit_default_real_param.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.1 10.9.2 5.7.2 6.12.1 10.8 6.20.4 |規格のみ||
| [`test_gen_cross_agglit_default_snarrow_init`](../../tests/gen/ch5/test_gen_cross_agglit_default_snarrow_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.1 10.9.2 5.7.1 10.7 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_default_wide_assign`](../../tests/gen/ch5/test_gen_cross_agglit_default_wide_assign.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.1 10.9.2 5.7.1 10.7 10.8 |規格のみ||
| [`test_gen_cross_agglit_last_type_fill1_init`](../../tests/gen/ch5/test_gen_cross_agglit_last_type_fill1_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_last_type_fillx_assign`](../../tests/gen/ch5/test_gen_cross_agglit_last_type_fillx_assign.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 6.11 10.8 |規格のみ| x/z |
| [`test_gen_cross_agglit_last_type_neg_param`](../../tests/gen/ch5/test_gen_cross_agglit_last_type_neg_param.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.7 10.8 6.20.4 |規格のみ||
| [`test_gen_cross_agglit_last_type_real_typed`](../../tests/gen/ch5/test_gen_cross_agglit_last_type_real_typed.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.2 6.12.1 10.9 13.3 |規格のみ||
| [`test_gen_cross_agglit_last_type_snarrow_init`](../../tests/gen/ch5/test_gen_cross_agglit_last_type_snarrow_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.7 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_last_type_wide_init`](../../tests/gen/ch5/test_gen_cross_agglit_last_type_wide_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.7 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_member_fill1_param`](../../tests/gen/ch5/test_gen_cross_agglit_member_fill1_param.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.8 6.20.4 | Verilator 5.052 ||
| [`test_gen_cross_agglit_member_fillx_init`](../../tests/gen/ch5/test_gen_cross_agglit_member_fillx_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 6.11 10.8 6.8 |規格のみ| x/z |
| [`test_gen_cross_agglit_member_neg_assign`](../../tests/gen/ch5/test_gen_cross_agglit_member_neg_assign.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.7 10.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_member_real_init`](../../tests/gen/ch5/test_gen_cross_agglit_member_real_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.2 6.12.1 10.8 6.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_member_snarrow_init`](../../tests/gen/ch5/test_gen_cross_agglit_member_snarrow_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.7 10.8 6.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_member_type_fill1_assign`](../../tests/gen/ch5/test_gen_cross_agglit_member_type_fill1_assign.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.8 |規格のみ||
| [`test_gen_cross_agglit_member_type_fillx_typed`](../../tests/gen/ch5/test_gen_cross_agglit_member_type_fillx_typed.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 6.11 10.9 13.3 |規格のみ| x/z |
| [`test_gen_cross_agglit_member_type_neg_param`](../../tests/gen/ch5/test_gen_cross_agglit_member_type_neg_param.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.7 10.8 6.20.4 |規格のみ||
| [`test_gen_cross_agglit_member_type_real_init`](../../tests/gen/ch5/test_gen_cross_agglit_member_type_real_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.2 6.12.1 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_member_type_snarrow_init`](../../tests/gen/ch5/test_gen_cross_agglit_member_type_snarrow_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.7 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_member_type_wide_init`](../../tests/gen/ch5/test_gen_cross_agglit_member_type_wide_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.7 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_member_wide_typed`](../../tests/gen/ch5/test_gen_cross_agglit_member_wide_typed.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.7 10.9 13.3 | Verilator 5.052 ||
| [`test_gen_cross_agglit_position_fill1_init`](../../tests/gen/ch5/test_gen_cross_agglit_position_fill1_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.8 6.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_position_fillx_typed`](../../tests/gen/ch5/test_gen_cross_agglit_position_fillx_typed.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 6.11 10.9 13.3 |規格のみ| x/z |
| [`test_gen_cross_agglit_position_neg_param`](../../tests/gen/ch5/test_gen_cross_agglit_position_neg_param.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.7 10.8 6.20.4 | Verilator 5.052 ||
| [`test_gen_cross_agglit_position_real_assign`](../../tests/gen/ch5/test_gen_cross_agglit_position_real_assign.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.2 6.12.1 10.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_position_snarrow_init`](../../tests/gen/ch5/test_gen_cross_agglit_position_snarrow_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.7 10.8 6.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_position_wide_init`](../../tests/gen/ch5/test_gen_cross_agglit_position_wide_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 5.7.1 10.7 10.8 6.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_replicate_fill1_typed`](../../tests/gen/ch5/test_gen_cross_agglit_replicate_fill1_typed.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 5.11 10.9.1 10.9.2 5.7.1 10.9 13.3 | Verilator 5.052 ||
| [`test_gen_cross_agglit_replicate_fillx_param`](../../tests/gen/ch5/test_gen_cross_agglit_replicate_fillx_param.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 5.11 10.9.1 10.9.2 5.7.1 6.11 10.8 6.20.4 |規格のみ| x/z |
| [`test_gen_cross_agglit_replicate_neg_init`](../../tests/gen/ch5/test_gen_cross_agglit_replicate_neg_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 5.11 10.9.1 10.9.2 5.7.1 10.7 10.8 6.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_replicate_real_init`](../../tests/gen/ch5/test_gen_cross_agglit_replicate_real_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 5.11 10.9.1 10.9.2 5.7.2 6.12.1 10.8 6.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_replicate_snarrow_assign`](../../tests/gen/ch5/test_gen_cross_agglit_replicate_snarrow_assign.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 5.11 10.9.1 10.9.2 5.7.1 10.7 10.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_replicate_wide_init`](../../tests/gen/ch5/test_gen_cross_agglit_replicate_wide_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 5.11 10.9.1 10.9.2 5.7.1 10.7 10.8 6.8 | Verilator 5.052 ||
| [`test_gen_cross_agglit_type_default_fill1_typed`](../../tests/gen/ch5/test_gen_cross_agglit_type_default_fill1_typed.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.9 13.3 |規格のみ||
| [`test_gen_cross_agglit_type_default_fillx_assign`](../../tests/gen/ch5/test_gen_cross_agglit_type_default_fillx_assign.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 6.11 10.8 |規格のみ| x/z |
| [`test_gen_cross_agglit_type_default_neg_init`](../../tests/gen/ch5/test_gen_cross_agglit_type_default_neg_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.7 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_type_default_real_init`](../../tests/gen/ch5/test_gen_cross_agglit_type_default_real_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.2 6.12.1 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_type_default_snarrow_param`](../../tests/gen/ch5/test_gen_cross_agglit_type_default_snarrow_param.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.7 10.8 6.20.4 |規格のみ||
| [`test_gen_cross_agglit_type_default_wide_init`](../../tests/gen/ch5/test_gen_cross_agglit_type_default_wide_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.7 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_type_fill1_assign`](../../tests/gen/ch5/test_gen_cross_agglit_type_fill1_assign.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.8 |規格のみ||
| [`test_gen_cross_agglit_type_fillx_init`](../../tests/gen/ch5/test_gen_cross_agglit_type_fillx_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 6.11 10.8 6.8 |規格のみ| x/z |
| [`test_gen_cross_agglit_type_neg_init`](../../tests/gen/ch5/test_gen_cross_agglit_type_neg_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.7 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_type_real_init`](../../tests/gen/ch5/test_gen_cross_agglit_type_real_init.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.2 6.12.1 10.8 6.8 |規格のみ||
| [`test_gen_cross_agglit_type_snarrow_typed`](../../tests/gen/ch5/test_gen_cross_agglit_type_snarrow_typed.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.7 10.9 13.3 |規格のみ||
| [`test_gen_cross_agglit_type_wide_param`](../../tests/gen/ch5/test_gen_cross_agglit_type_wide_param.sv) |構造体リテラルはキーと型で各メンバーを設定する| 5.10 10.9.2 6.22.1 5.7.1 10.7 10.8 6.20.4 |規格のみ||

<a id="generated-by-generatorsinteraction_casedigitpy"></a>

## `generators/interaction_casedigit.py`が生成

テスト24本。スイートのREADMEの"Generated tests"を参照してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_gen_cross_casedigit_bin_q_wild_unsized_casex`](../../tests/gen/ch5/test_gen_cross_casedigit_bin_q_wild_unsized_casex.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_bin_q_wild_wide_casez`](../../tests/gen/ch5/test_gen_cross_casedigit_bin_q_wild_wide_casez.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_bin_x_known_narrow_casex`](../../tests/gen/ch5/test_gen_cross_casedigit_bin_x_known_narrow_casex.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_bin_x_known_narrow_casez`](../../tests/gen/ch5/test_gen_cross_casedigit_bin_x_known_narrow_casez.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_bin_x_known_same_case`](../../tests/gen/ch5/test_gen_cross_casedigit_bin_x_known_same_case.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_bin_x_known_wide_inside`](../../tests/gen/ch5/test_gen_cross_casedigit_bin_x_known_wide_inside.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5.4 11.4.13 11.4.6 |規格のみ| x/z |
| [`test_gen_cross_casedigit_bin_z_known_narrow_case`](../../tests/gen/ch5/test_gen_cross_casedigit_bin_z_known_narrow_case.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_bin_z_known_narrow_casez`](../../tests/gen/ch5/test_gen_cross_casedigit_bin_z_known_narrow_casez.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_bin_z_wild_narrow_inside`](../../tests/gen/ch5/test_gen_cross_casedigit_bin_z_wild_narrow_inside.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5.4 11.4.13 11.4.6 |規格のみ| x/z |
| [`test_gen_cross_casedigit_dec_q_wild_narrow_inside`](../../tests/gen/ch5/test_gen_cross_casedigit_dec_q_wild_narrow_inside.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5.4 11.4.13 11.4.6 |規格のみ| x/z |
| [`test_gen_cross_casedigit_dec_q_wild_unsized_case`](../../tests/gen/ch5/test_gen_cross_casedigit_dec_q_wild_unsized_case.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_dec_x_wild_narrow_case`](../../tests/gen/ch5/test_gen_cross_casedigit_dec_x_wild_narrow_case.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_dec_z_wild_same_casex`](../../tests/gen/ch5/test_gen_cross_casedigit_dec_z_wild_same_casex.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_dec_z_wild_wide_casez`](../../tests/gen/ch5/test_gen_cross_casedigit_dec_z_wild_wide_casez.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_hex_q_known_same_casez`](../../tests/gen/ch5/test_gen_cross_casedigit_hex_q_known_same_casez.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_hex_q_known_wide_case`](../../tests/gen/ch5/test_gen_cross_casedigit_hex_q_known_wide_case.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_hex_x_wild_same_inside`](../../tests/gen/ch5/test_gen_cross_casedigit_hex_x_wild_same_inside.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5.4 11.4.13 11.4.6 |規格のみ| x/z |
| [`test_gen_cross_casedigit_hex_z_known_same_casex`](../../tests/gen/ch5/test_gen_cross_casedigit_hex_z_known_same_casex.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_hex_z_known_unsized_inside`](../../tests/gen/ch5/test_gen_cross_casedigit_hex_z_known_unsized_inside.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5.4 11.4.13 11.4.6 |規格のみ| x/z |
| [`test_gen_cross_casedigit_oct_q_known_same_inside`](../../tests/gen/ch5/test_gen_cross_casedigit_oct_q_known_same_inside.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5.4 11.4.13 11.4.6 |規格のみ| x/z |
| [`test_gen_cross_casedigit_oct_q_known_wide_casex`](../../tests/gen/ch5/test_gen_cross_casedigit_oct_q_known_wide_casex.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_oct_x_wild_narrow_casex`](../../tests/gen/ch5/test_gen_cross_casedigit_oct_x_wild_narrow_casex.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_oct_x_wild_unsized_casez`](../../tests/gen/ch5/test_gen_cross_casedigit_oct_x_wild_unsized_casez.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 12.5.1 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_casedigit_oct_z_wild_wide_case`](../../tests/gen/ch5/test_gen_cross_casedigit_oct_z_wild_wide_case.sv) |?・z・xの桁を持つcaseの項目は、リテラルとcaseの規則で一致する| 5.7.1 12.5 | Icarus Verilog 13.0 | x/z |

<a id="generated-by-generatorsinteraction_escnamepy"></a>

## `generators/interaction_escname.py`が生成

テスト29本。スイートのREADMEの"Generated tests"を参照してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_gen_cross_escname_block_escaped_same_tab`](../../tests/gen/ch5/test_gen_cross_escname_block_escaped_same_tab.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 27.5 23.6 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_block_keyword_same_many`](../../tests/gen/ch5/test_gen_cross_escname_block_keyword_same_many.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 27.5 23.6 5.6.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_block_plain_swapped_space`](../../tests/gen/ch5/test_gen_cross_escname_block_plain_swapped_space.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 27.5 23.6 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_block_special_same_newline`](../../tests/gen/ch5/test_gen_cross_escname_block_special_same_newline.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 27.5 23.6 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_inst_escaped_same_tab`](../../tests/gen/ch5/test_gen_cross_escname_inst_escaped_same_tab.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.3.2 23.6 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_inst_keyword_same_space`](../../tests/gen/ch5/test_gen_cross_escname_inst_keyword_same_space.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.3.2 23.6 5.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_inst_plain_swapped_many`](../../tests/gen/ch5/test_gen_cross_escname_inst_plain_swapped_many.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.3.2 23.6 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_inst_special_same_newline`](../../tests/gen/ch5/test_gen_cross_escname_inst_special_same_newline.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.3.2 23.6 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_module_escaped_swapped_space`](../../tests/gen/ch5/test_gen_cross_escname_module_escaped_swapped_space.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.2.1 23.3.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_module_keyword_same_tab`](../../tests/gen/ch5/test_gen_cross_escname_module_keyword_same_tab.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.2.1 23.3.2 5.6.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_module_plain_same_space`](../../tests/gen/ch5/test_gen_cross_escname_module_plain_same_space.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.2.1 23.3.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_module_plain_swapped_newline`](../../tests/gen/ch5/test_gen_cross_escname_module_plain_swapped_newline.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.2.1 23.3.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_module_special_same_many`](../../tests/gen/ch5/test_gen_cross_escname_module_special_same_many.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.2.1 23.3.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_param_escaped_same_many`](../../tests/gen/ch5/test_gen_cross_escname_param_escaped_same_many.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.10.2.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_param_keyword_same_tab`](../../tests/gen/ch5/test_gen_cross_escname_param_keyword_same_tab.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.10.2.2 5.6.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_param_plain_swapped_newline`](../../tests/gen/ch5/test_gen_cross_escname_param_plain_swapped_newline.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.10.2.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_param_special_same_space`](../../tests/gen/ch5/test_gen_cross_escname_param_special_same_space.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.10.2.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_port_escaped_same_newline`](../../tests/gen/ch5/test_gen_cross_escname_port_escaped_same_newline.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.3.2.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_port_keyword_same_many`](../../tests/gen/ch5/test_gen_cross_escname_port_keyword_same_many.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.3.2.2 5.6.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_port_plain_swapped_tab`](../../tests/gen/ch5/test_gen_cross_escname_port_plain_swapped_tab.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.3.2.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_port_special_same_space`](../../tests/gen/ch5/test_gen_cross_escname_port_special_same_space.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.3.2.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_task_escaped_same_tab`](../../tests/gen/ch5/test_gen_cross_escname_task_escaped_same_tab.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 13.3 23.6 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_task_keyword_same_newline`](../../tests/gen/ch5/test_gen_cross_escname_task_keyword_same_newline.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 13.3 23.6 5.6.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_task_plain_swapped_space`](../../tests/gen/ch5/test_gen_cross_escname_task_plain_swapped_space.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 13.3 23.6 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_task_special_same_many`](../../tests/gen/ch5/test_gen_cross_escname_task_special_same_many.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 13.3 23.6 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_var_escaped_same_newline`](../../tests/gen/ch5/test_gen_cross_escname_var_escaped_same_newline.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.6 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_var_keyword_same_many`](../../tests/gen/ch5/test_gen_cross_escname_var_keyword_same_many.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.6 5.6.2 5.3 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_var_plain_swapped_space`](../../tests/gen/ch5/test_gen_cross_escname_var_plain_swapped_space.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.6 | Icarus Verilog 13.0 ||
| [`test_gen_cross_escname_var_special_same_tab`](../../tests/gen/ch5/test_gen_cross_escname_var_special_same_tab.sv) |エスケープした識別子は\を除いた識別子として結合する| 5.6.1 23.6 5.3 | Icarus Verilog 13.0 ||

<a id="generated-by-generatorsinteraction_literalpy"></a>

## `generators/interaction_literal.py`が生成

テスト66本。スイートのREADMEの"Generated tests"を参照してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_gen_cross_literal_b_signed_exact_one_add_signed_logic_65`](../../tests/gen/ch5/test_gen_cross_literal_b_signed_exact_one_add_signed_logic_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_b_signed_exact_z_cond_logic_33`](../../tests/gen/ch5/test_gen_cross_literal_b_signed_exact_z_cond_logic_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_b_signed_exact_zero_negate_logic_33`](../../tests/gen/ch5/test_gen_cross_literal_b_signed_exact_zero_negate_logic_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_b_signed_narrow_z_negate_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_b_signed_narrow_z_negate_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_b_signed_narrow_zero_add_unsigned_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_b_signed_narrow_zero_add_unsigned_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_b_signed_truncate_one_ashr_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_b_signed_truncate_one_ashr_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_b_signed_truncate_z_add_unsigned_logic_65`](../../tests/gen/ch5/test_gen_cross_literal_b_signed_truncate_z_add_unsigned_logic_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_b_signed_truncate_zero_cond_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_b_signed_truncate_zero_cond_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_b_signed_unsized_x_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_b_signed_unsized_x_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_b_unsigned_exact_x_add_signed_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_b_unsigned_exact_x_add_signed_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_b_unsigned_narrow_one_ashr_bit_65`](../../tests/gen/ch5/test_gen_cross_literal_b_unsigned_narrow_one_ashr_bit_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_b_unsigned_narrow_x_assign_signed_33`](../../tests/gen/ch5/test_gen_cross_literal_b_unsigned_narrow_x_assign_signed_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_b_unsigned_truncate_x_cond_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_b_unsigned_truncate_x_cond_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_b_unsigned_unsized_one_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_b_unsigned_unsized_one_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_b_unsigned_unsized_z_cond_signed_33`](../../tests/gen/ch5/test_gen_cross_literal_b_unsigned_unsized_z_cond_signed_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_b_unsigned_unsized_zero_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_b_unsigned_unsized_zero_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_d_signed_narrow_one_add_unsigned_logic_33`](../../tests/gen/ch5/test_gen_cross_literal_d_signed_narrow_one_add_unsigned_logic_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_d_signed_narrow_x_negate_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_d_signed_narrow_x_negate_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_d_signed_narrow_zero_add_signed_logic_33`](../../tests/gen/ch5/test_gen_cross_literal_d_signed_narrow_zero_add_signed_logic_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_d_signed_truncate_one_assign_logic_33`](../../tests/gen/ch5/test_gen_cross_literal_d_signed_truncate_one_assign_logic_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_d_signed_unsized_x_cond_bit_65`](../../tests/gen/ch5/test_gen_cross_literal_d_signed_unsized_x_cond_bit_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_d_unsigned_exact_one_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_d_unsigned_exact_one_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_d_unsigned_exact_zero_negate_signed_8`](../../tests/gen/ch5/test_gen_cross_literal_d_unsigned_exact_zero_negate_signed_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_d_unsigned_narrow_z_ashr_logic_33`](../../tests/gen/ch5/test_gen_cross_literal_d_unsigned_narrow_z_ashr_logic_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_d_unsigned_truncate_zero_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_d_unsigned_truncate_zero_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_d_unsigned_unsized_one_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_d_unsigned_unsized_one_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_d_unsigned_unsized_z_add_unsigned_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_d_unsigned_unsized_z_add_unsigned_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_d_unsigned_unsized_zero_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_d_unsigned_unsized_zero_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_fill_unsigned_unsized_one_add_signed_logic_65`](../../tests/gen/ch5/test_gen_cross_literal_fill_unsigned_unsized_one_add_signed_logic_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_fill_unsigned_unsized_x_assign_bit_8`](../../tests/gen/ch5/test_gen_cross_literal_fill_unsigned_unsized_x_assign_bit_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_fill_unsigned_unsized_z_negate_bit_33`](../../tests/gen/ch5/test_gen_cross_literal_fill_unsigned_unsized_z_negate_bit_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_fill_unsigned_unsized_zero_add_unsigned_signed_8`](../../tests/gen/ch5/test_gen_cross_literal_fill_unsigned_unsized_zero_add_unsigned_signed_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_fill_unsigned_unsized_zero_ashr_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_fill_unsigned_unsized_zero_ashr_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_fill_unsigned_unsized_zero_cond_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_fill_unsigned_unsized_zero_cond_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_h_signed_narrow_x_ashr_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_h_signed_narrow_x_ashr_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_h_signed_narrow_z_add_signed_signed_8`](../../tests/gen/ch5/test_gen_cross_literal_h_signed_narrow_z_add_signed_signed_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_h_signed_truncate_one_negate_logic_65`](../../tests/gen/ch5/test_gen_cross_literal_h_signed_truncate_one_negate_logic_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_h_signed_unsized_zero_ashr_logic_65`](../../tests/gen/ch5/test_gen_cross_literal_h_signed_unsized_zero_ashr_logic_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_h_unsigned_exact_one_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_exact_one_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_h_unsigned_exact_x_add_unsigned_bit_33`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_exact_x_add_unsigned_bit_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_h_unsigned_exact_z_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_exact_z_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_h_unsigned_exact_zero_cond_logic_65`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_exact_zero_cond_logic_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_h_unsigned_narrow_one_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_narrow_one_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_h_unsigned_narrow_zero_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_narrow_zero_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_h_unsigned_truncate_x_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_truncate_x_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_h_unsigned_truncate_z_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_truncate_z_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_h_unsigned_truncate_zero_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_truncate_zero_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_h_unsigned_unsized_one_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_unsized_one_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_h_unsigned_unsized_x_assign_logic_65`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_unsized_x_assign_logic_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_h_unsigned_unsized_z_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_h_unsigned_unsized_z_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_signed_exact_x_add_signed_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_o_signed_exact_x_add_signed_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_signed_exact_z_ashr_logic_33`](../../tests/gen/ch5/test_gen_cross_literal_o_signed_exact_z_ashr_logic_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_signed_exact_zero_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_o_signed_exact_zero_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_o_signed_unsized_one_cond_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_o_signed_unsized_one_cond_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_o_signed_unsized_x_add_unsigned_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_o_signed_unsized_x_add_unsigned_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_signed_unsized_z_assign_logic_65`](../../tests/gen/ch5/test_gen_cross_literal_o_signed_unsized_z_assign_logic_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_unsigned_exact_one_add_unsigned_signed_65`](../../tests/gen/ch5/test_gen_cross_literal_o_unsigned_exact_one_add_unsigned_signed_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_o_unsigned_narrow_one_cond_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_o_unsigned_narrow_one_cond_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_o_unsigned_narrow_x_negate_logic_65`](../../tests/gen/ch5/test_gen_cross_literal_o_unsigned_narrow_x_negate_logic_65.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_unsigned_narrow_z_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_o_unsigned_narrow_z_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_unsigned_narrow_zero_ashr_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_o_unsigned_narrow_zero_ashr_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||
| [`test_gen_cross_literal_o_unsigned_truncate_one_negate_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_o_unsigned_truncate_one_negate_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_unsigned_truncate_x_ashr_signed_8`](../../tests/gen/ch5/test_gen_cross_literal_o_unsigned_truncate_x_ashr_signed_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_unsigned_truncate_z_add_signed_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_o_unsigned_truncate_z_add_signed_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_unsigned_truncate_zero_add_signed_bit_33`](../../tests/gen/ch5/test_gen_cross_literal_o_unsigned_truncate_zero_add_signed_bit_33.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 | x/z |
| [`test_gen_cross_literal_o_unsigned_unsized_zero_assign_logic_8`](../../tests/gen/ch5/test_gen_cross_literal_o_unsigned_unsized_zero_assign_logic_8.sv) |リテラルは運び方と式の文脈を通じてビットと符号を保つ| 5.7.1 5.8 6.20.2 10.3.2 11.3.3 11.4.10 11.6.1 11.8.1 11.8.2 22.5.1 20.6.2 | Icarus Verilog 13.0 ||

<a id="generated-by-generatorskeywordspy"></a>

## `generators/keywords.py`が生成

テスト248本。スイートのREADMEの"Generated tests"を参照してください。

|テスト|確認する内容|条項|期待出力を記録したリリース|注記|
| --- | --- | --- | --- | --- |
| [`test_gen_kw_2023_accept_on`](../../tests/gen/ch5/test_gen_kw_2023_accept_on.sv) |accept_onはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_alias`](../../tests/gen/ch5/test_gen_kw_2023_alias.sv) |aliasはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_always`](../../tests/gen/ch5/test_gen_kw_2023_always.sv) |alwaysはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_always_comb`](../../tests/gen/ch5/test_gen_kw_2023_always_comb.sv) |always_combはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_always_ff`](../../tests/gen/ch5/test_gen_kw_2023_always_ff.sv) |always_ffはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_always_latch`](../../tests/gen/ch5/test_gen_kw_2023_always_latch.sv) |always_latchはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_and`](../../tests/gen/ch5/test_gen_kw_2023_and.sv) |andはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_assert`](../../tests/gen/ch5/test_gen_kw_2023_assert.sv) |assertはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_assign`](../../tests/gen/ch5/test_gen_kw_2023_assign.sv) |assignはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_assume`](../../tests/gen/ch5/test_gen_kw_2023_assume.sv) |assumeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_automatic`](../../tests/gen/ch5/test_gen_kw_2023_automatic.sv) |automaticはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_before`](../../tests/gen/ch5/test_gen_kw_2023_before.sv) |beforeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_begin`](../../tests/gen/ch5/test_gen_kw_2023_begin.sv) |beginはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_bind`](../../tests/gen/ch5/test_gen_kw_2023_bind.sv) |bindはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_bins`](../../tests/gen/ch5/test_gen_kw_2023_bins.sv) |binsはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_binsof`](../../tests/gen/ch5/test_gen_kw_2023_binsof.sv) |binsofはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_bit`](../../tests/gen/ch5/test_gen_kw_2023_bit.sv) |bitはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_break`](../../tests/gen/ch5/test_gen_kw_2023_break.sv) |breakはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_buf`](../../tests/gen/ch5/test_gen_kw_2023_buf.sv) |bufはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_bufif0`](../../tests/gen/ch5/test_gen_kw_2023_bufif0.sv) |bufif0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_bufif1`](../../tests/gen/ch5/test_gen_kw_2023_bufif1.sv) |bufif1はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_byte`](../../tests/gen/ch5/test_gen_kw_2023_byte.sv) |byteはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_case`](../../tests/gen/ch5/test_gen_kw_2023_case.sv) |caseはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_casex`](../../tests/gen/ch5/test_gen_kw_2023_casex.sv) |casexはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_casez`](../../tests/gen/ch5/test_gen_kw_2023_casez.sv) |casezはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_cell`](../../tests/gen/ch5/test_gen_kw_2023_cell.sv) |cellはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_chandle`](../../tests/gen/ch5/test_gen_kw_2023_chandle.sv) |chandleはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_checker`](../../tests/gen/ch5/test_gen_kw_2023_checker.sv) |checkerはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_class`](../../tests/gen/ch5/test_gen_kw_2023_class.sv) |classはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_clocking`](../../tests/gen/ch5/test_gen_kw_2023_clocking.sv) |clockingはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_cmos`](../../tests/gen/ch5/test_gen_kw_2023_cmos.sv) |cmosはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_config`](../../tests/gen/ch5/test_gen_kw_2023_config.sv) |configはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_const`](../../tests/gen/ch5/test_gen_kw_2023_const.sv) |constはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_constraint`](../../tests/gen/ch5/test_gen_kw_2023_constraint.sv) |constraintはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_context`](../../tests/gen/ch5/test_gen_kw_2023_context.sv) |contextはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_continue`](../../tests/gen/ch5/test_gen_kw_2023_continue.sv) |continueはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_cover`](../../tests/gen/ch5/test_gen_kw_2023_cover.sv) |coverはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_covergroup`](../../tests/gen/ch5/test_gen_kw_2023_covergroup.sv) |covergroupはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_coverpoint`](../../tests/gen/ch5/test_gen_kw_2023_coverpoint.sv) |coverpointはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_cross`](../../tests/gen/ch5/test_gen_kw_2023_cross.sv) |crossはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_deassign`](../../tests/gen/ch5/test_gen_kw_2023_deassign.sv) |deassignはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_default`](../../tests/gen/ch5/test_gen_kw_2023_default.sv) |defaultはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_defparam`](../../tests/gen/ch5/test_gen_kw_2023_defparam.sv) |defparamはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_design`](../../tests/gen/ch5/test_gen_kw_2023_design.sv) |designはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_disable`](../../tests/gen/ch5/test_gen_kw_2023_disable.sv) |disableはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_dist`](../../tests/gen/ch5/test_gen_kw_2023_dist.sv) |distはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_do`](../../tests/gen/ch5/test_gen_kw_2023_do.sv) |doはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_edge`](../../tests/gen/ch5/test_gen_kw_2023_edge.sv) |edgeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_else`](../../tests/gen/ch5/test_gen_kw_2023_else.sv) |elseはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_end`](../../tests/gen/ch5/test_gen_kw_2023_end.sv) |endはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endcase`](../../tests/gen/ch5/test_gen_kw_2023_endcase.sv) |endcaseはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endchecker`](../../tests/gen/ch5/test_gen_kw_2023_endchecker.sv) |endcheckerはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endclass`](../../tests/gen/ch5/test_gen_kw_2023_endclass.sv) |endclassはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endclocking`](../../tests/gen/ch5/test_gen_kw_2023_endclocking.sv) |endclockingはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endconfig`](../../tests/gen/ch5/test_gen_kw_2023_endconfig.sv) |endconfigはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endfunction`](../../tests/gen/ch5/test_gen_kw_2023_endfunction.sv) |endfunctionはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endgenerate`](../../tests/gen/ch5/test_gen_kw_2023_endgenerate.sv) |endgenerateはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endgroup`](../../tests/gen/ch5/test_gen_kw_2023_endgroup.sv) |endgroupはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endinterface`](../../tests/gen/ch5/test_gen_kw_2023_endinterface.sv) |endinterfaceはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endmodule`](../../tests/gen/ch5/test_gen_kw_2023_endmodule.sv) |endmoduleはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endpackage`](../../tests/gen/ch5/test_gen_kw_2023_endpackage.sv) |endpackageはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endprimitive`](../../tests/gen/ch5/test_gen_kw_2023_endprimitive.sv) |endprimitiveはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endprogram`](../../tests/gen/ch5/test_gen_kw_2023_endprogram.sv) |endprogramはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endproperty`](../../tests/gen/ch5/test_gen_kw_2023_endproperty.sv) |endpropertyはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endsequence`](../../tests/gen/ch5/test_gen_kw_2023_endsequence.sv) |endsequenceはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endspecify`](../../tests/gen/ch5/test_gen_kw_2023_endspecify.sv) |endspecifyはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endtable`](../../tests/gen/ch5/test_gen_kw_2023_endtable.sv) |endtableはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_endtask`](../../tests/gen/ch5/test_gen_kw_2023_endtask.sv) |endtaskはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_enum`](../../tests/gen/ch5/test_gen_kw_2023_enum.sv) |enumはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_event`](../../tests/gen/ch5/test_gen_kw_2023_event.sv) |eventはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_eventually`](../../tests/gen/ch5/test_gen_kw_2023_eventually.sv) |eventuallyはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_expect`](../../tests/gen/ch5/test_gen_kw_2023_expect.sv) |expectはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_export`](../../tests/gen/ch5/test_gen_kw_2023_export.sv) |exportはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_extends`](../../tests/gen/ch5/test_gen_kw_2023_extends.sv) |extendsはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_extern`](../../tests/gen/ch5/test_gen_kw_2023_extern.sv) |externはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_final`](../../tests/gen/ch5/test_gen_kw_2023_final.sv) |finalはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_first_match`](../../tests/gen/ch5/test_gen_kw_2023_first_match.sv) |first_matchはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_for`](../../tests/gen/ch5/test_gen_kw_2023_for.sv) |forはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_force`](../../tests/gen/ch5/test_gen_kw_2023_force.sv) |forceはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_foreach`](../../tests/gen/ch5/test_gen_kw_2023_foreach.sv) |foreachはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_forever`](../../tests/gen/ch5/test_gen_kw_2023_forever.sv) |foreverはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_fork`](../../tests/gen/ch5/test_gen_kw_2023_fork.sv) |forkはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_forkjoin`](../../tests/gen/ch5/test_gen_kw_2023_forkjoin.sv) |forkjoinはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_function`](../../tests/gen/ch5/test_gen_kw_2023_function.sv) |functionはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_generate`](../../tests/gen/ch5/test_gen_kw_2023_generate.sv) |generateはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_genvar`](../../tests/gen/ch5/test_gen_kw_2023_genvar.sv) |genvarはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_global`](../../tests/gen/ch5/test_gen_kw_2023_global.sv) |globalはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_highz0`](../../tests/gen/ch5/test_gen_kw_2023_highz0.sv) |highz0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_highz1`](../../tests/gen/ch5/test_gen_kw_2023_highz1.sv) |highz1はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_if`](../../tests/gen/ch5/test_gen_kw_2023_if.sv) |ifはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_iff`](../../tests/gen/ch5/test_gen_kw_2023_iff.sv) |iffはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_ifnone`](../../tests/gen/ch5/test_gen_kw_2023_ifnone.sv) |ifnoneはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_ignore_bins`](../../tests/gen/ch5/test_gen_kw_2023_ignore_bins.sv) |ignore_binsはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_illegal_bins`](../../tests/gen/ch5/test_gen_kw_2023_illegal_bins.sv) |illegal_binsはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_implements`](../../tests/gen/ch5/test_gen_kw_2023_implements.sv) |implementsはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_implies`](../../tests/gen/ch5/test_gen_kw_2023_implies.sv) |impliesはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_import`](../../tests/gen/ch5/test_gen_kw_2023_import.sv) |importはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_incdir`](../../tests/gen/ch5/test_gen_kw_2023_incdir.sv) |incdirはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_include`](../../tests/gen/ch5/test_gen_kw_2023_include.sv) |includeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_initial`](../../tests/gen/ch5/test_gen_kw_2023_initial.sv) |initialはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_inout`](../../tests/gen/ch5/test_gen_kw_2023_inout.sv) |inoutはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_input`](../../tests/gen/ch5/test_gen_kw_2023_input.sv) |inputはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_inside`](../../tests/gen/ch5/test_gen_kw_2023_inside.sv) |insideはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_instance`](../../tests/gen/ch5/test_gen_kw_2023_instance.sv) |instanceはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_int`](../../tests/gen/ch5/test_gen_kw_2023_int.sv) |intはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_integer`](../../tests/gen/ch5/test_gen_kw_2023_integer.sv) |integerはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_interconnect`](../../tests/gen/ch5/test_gen_kw_2023_interconnect.sv) |interconnectはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_interface`](../../tests/gen/ch5/test_gen_kw_2023_interface.sv) |interfaceはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_intersect`](../../tests/gen/ch5/test_gen_kw_2023_intersect.sv) |intersectはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_join`](../../tests/gen/ch5/test_gen_kw_2023_join.sv) |joinはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_join_any`](../../tests/gen/ch5/test_gen_kw_2023_join_any.sv) |join_anyはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_join_none`](../../tests/gen/ch5/test_gen_kw_2023_join_none.sv) |join_noneはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_large`](../../tests/gen/ch5/test_gen_kw_2023_large.sv) |largeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_let`](../../tests/gen/ch5/test_gen_kw_2023_let.sv) |letはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_liblist`](../../tests/gen/ch5/test_gen_kw_2023_liblist.sv) |liblistはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_library`](../../tests/gen/ch5/test_gen_kw_2023_library.sv) |libraryはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_local`](../../tests/gen/ch5/test_gen_kw_2023_local.sv) |localはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_localparam`](../../tests/gen/ch5/test_gen_kw_2023_localparam.sv) |localparamはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_logic`](../../tests/gen/ch5/test_gen_kw_2023_logic.sv) |logicはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_longint`](../../tests/gen/ch5/test_gen_kw_2023_longint.sv) |longintはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_macromodule`](../../tests/gen/ch5/test_gen_kw_2023_macromodule.sv) |macromoduleはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_matches`](../../tests/gen/ch5/test_gen_kw_2023_matches.sv) |matchesはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_medium`](../../tests/gen/ch5/test_gen_kw_2023_medium.sv) |mediumはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_modport`](../../tests/gen/ch5/test_gen_kw_2023_modport.sv) |modportはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_module`](../../tests/gen/ch5/test_gen_kw_2023_module.sv) |moduleはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_nand`](../../tests/gen/ch5/test_gen_kw_2023_nand.sv) |nandはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_negedge`](../../tests/gen/ch5/test_gen_kw_2023_negedge.sv) |negedgeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_nettype`](../../tests/gen/ch5/test_gen_kw_2023_nettype.sv) |nettypeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_new`](../../tests/gen/ch5/test_gen_kw_2023_new.sv) |newはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_nexttime`](../../tests/gen/ch5/test_gen_kw_2023_nexttime.sv) |nexttimeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_nmos`](../../tests/gen/ch5/test_gen_kw_2023_nmos.sv) |nmosはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_nor`](../../tests/gen/ch5/test_gen_kw_2023_nor.sv) |norはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_noshowcancelled`](../../tests/gen/ch5/test_gen_kw_2023_noshowcancelled.sv) |noshowcancelledはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_not`](../../tests/gen/ch5/test_gen_kw_2023_not.sv) |notはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_notif0`](../../tests/gen/ch5/test_gen_kw_2023_notif0.sv) |notif0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_notif1`](../../tests/gen/ch5/test_gen_kw_2023_notif1.sv) |notif1はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_null`](../../tests/gen/ch5/test_gen_kw_2023_null.sv) |nullはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_or`](../../tests/gen/ch5/test_gen_kw_2023_or.sv) |orはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_output`](../../tests/gen/ch5/test_gen_kw_2023_output.sv) |outputはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_package`](../../tests/gen/ch5/test_gen_kw_2023_package.sv) |packageはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_packed`](../../tests/gen/ch5/test_gen_kw_2023_packed.sv) |packedはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_parameter`](../../tests/gen/ch5/test_gen_kw_2023_parameter.sv) |parameterはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_pmos`](../../tests/gen/ch5/test_gen_kw_2023_pmos.sv) |pmosはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_posedge`](../../tests/gen/ch5/test_gen_kw_2023_posedge.sv) |posedgeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_primitive`](../../tests/gen/ch5/test_gen_kw_2023_primitive.sv) |primitiveはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_priority`](../../tests/gen/ch5/test_gen_kw_2023_priority.sv) |priorityはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_program`](../../tests/gen/ch5/test_gen_kw_2023_program.sv) |programはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_property`](../../tests/gen/ch5/test_gen_kw_2023_property.sv) |propertyはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_protected`](../../tests/gen/ch5/test_gen_kw_2023_protected.sv) |protectedはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_pull0`](../../tests/gen/ch5/test_gen_kw_2023_pull0.sv) |pull0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_pull1`](../../tests/gen/ch5/test_gen_kw_2023_pull1.sv) |pull1はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_pulldown`](../../tests/gen/ch5/test_gen_kw_2023_pulldown.sv) |pulldownはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_pullup`](../../tests/gen/ch5/test_gen_kw_2023_pullup.sv) |pullupはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_pulsestyle_ondetect`](../../tests/gen/ch5/test_gen_kw_2023_pulsestyle_ondetect.sv) |pulsestyle_ondetectはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_pulsestyle_onevent`](../../tests/gen/ch5/test_gen_kw_2023_pulsestyle_onevent.sv) |pulsestyle_oneventはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_pure`](../../tests/gen/ch5/test_gen_kw_2023_pure.sv) |pureはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_rand`](../../tests/gen/ch5/test_gen_kw_2023_rand.sv) |randはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_randc`](../../tests/gen/ch5/test_gen_kw_2023_randc.sv) |randcはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_randcase`](../../tests/gen/ch5/test_gen_kw_2023_randcase.sv) |randcaseはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_randsequence`](../../tests/gen/ch5/test_gen_kw_2023_randsequence.sv) |randsequenceはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_rcmos`](../../tests/gen/ch5/test_gen_kw_2023_rcmos.sv) |rcmosはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_real`](../../tests/gen/ch5/test_gen_kw_2023_real.sv) |realはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_realtime`](../../tests/gen/ch5/test_gen_kw_2023_realtime.sv) |realtimeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_ref`](../../tests/gen/ch5/test_gen_kw_2023_ref.sv) |refはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_reg`](../../tests/gen/ch5/test_gen_kw_2023_reg.sv) |regはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_reject_on`](../../tests/gen/ch5/test_gen_kw_2023_reject_on.sv) |reject_onはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_release`](../../tests/gen/ch5/test_gen_kw_2023_release.sv) |releaseはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_repeat`](../../tests/gen/ch5/test_gen_kw_2023_repeat.sv) |repeatはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_restrict`](../../tests/gen/ch5/test_gen_kw_2023_restrict.sv) |restrictはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_return`](../../tests/gen/ch5/test_gen_kw_2023_return.sv) |returnはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_rnmos`](../../tests/gen/ch5/test_gen_kw_2023_rnmos.sv) |rnmosはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_rpmos`](../../tests/gen/ch5/test_gen_kw_2023_rpmos.sv) |rpmosはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_rtran`](../../tests/gen/ch5/test_gen_kw_2023_rtran.sv) |rtranはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_rtranif0`](../../tests/gen/ch5/test_gen_kw_2023_rtranif0.sv) |rtranif0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_rtranif1`](../../tests/gen/ch5/test_gen_kw_2023_rtranif1.sv) |rtranif1はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_s_always`](../../tests/gen/ch5/test_gen_kw_2023_s_always.sv) |s_alwaysはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_s_eventually`](../../tests/gen/ch5/test_gen_kw_2023_s_eventually.sv) |s_eventuallyはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_s_nexttime`](../../tests/gen/ch5/test_gen_kw_2023_s_nexttime.sv) |s_nexttimeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_s_until`](../../tests/gen/ch5/test_gen_kw_2023_s_until.sv) |s_untilはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_s_until_with`](../../tests/gen/ch5/test_gen_kw_2023_s_until_with.sv) |s_until_withはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_scalared`](../../tests/gen/ch5/test_gen_kw_2023_scalared.sv) |scalaredはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_sequence`](../../tests/gen/ch5/test_gen_kw_2023_sequence.sv) |sequenceはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_shortint`](../../tests/gen/ch5/test_gen_kw_2023_shortint.sv) |shortintはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_shortreal`](../../tests/gen/ch5/test_gen_kw_2023_shortreal.sv) |shortrealはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_showcancelled`](../../tests/gen/ch5/test_gen_kw_2023_showcancelled.sv) |showcancelledはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_signed`](../../tests/gen/ch5/test_gen_kw_2023_signed.sv) |signedはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_small`](../../tests/gen/ch5/test_gen_kw_2023_small.sv) |smallはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_soft`](../../tests/gen/ch5/test_gen_kw_2023_soft.sv) |softはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_solve`](../../tests/gen/ch5/test_gen_kw_2023_solve.sv) |solveはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_specify`](../../tests/gen/ch5/test_gen_kw_2023_specify.sv) |specifyはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_specparam`](../../tests/gen/ch5/test_gen_kw_2023_specparam.sv) |specparamはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_static`](../../tests/gen/ch5/test_gen_kw_2023_static.sv) |staticはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_string`](../../tests/gen/ch5/test_gen_kw_2023_string.sv) |stringはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_strong`](../../tests/gen/ch5/test_gen_kw_2023_strong.sv) |strongはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_strong0`](../../tests/gen/ch5/test_gen_kw_2023_strong0.sv) |strong0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_strong1`](../../tests/gen/ch5/test_gen_kw_2023_strong1.sv) |strong1はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_struct`](../../tests/gen/ch5/test_gen_kw_2023_struct.sv) |structはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_super`](../../tests/gen/ch5/test_gen_kw_2023_super.sv) |superはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_supply0`](../../tests/gen/ch5/test_gen_kw_2023_supply0.sv) |supply0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_supply1`](../../tests/gen/ch5/test_gen_kw_2023_supply1.sv) |supply1はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_sync_accept_on`](../../tests/gen/ch5/test_gen_kw_2023_sync_accept_on.sv) |sync_accept_onはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_sync_reject_on`](../../tests/gen/ch5/test_gen_kw_2023_sync_reject_on.sv) |sync_reject_onはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_table`](../../tests/gen/ch5/test_gen_kw_2023_table.sv) |tableはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_tagged`](../../tests/gen/ch5/test_gen_kw_2023_tagged.sv) |taggedはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_task`](../../tests/gen/ch5/test_gen_kw_2023_task.sv) |taskはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_this`](../../tests/gen/ch5/test_gen_kw_2023_this.sv) |thisはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_throughout`](../../tests/gen/ch5/test_gen_kw_2023_throughout.sv) |throughoutはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_time`](../../tests/gen/ch5/test_gen_kw_2023_time.sv) |timeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_timeprecision`](../../tests/gen/ch5/test_gen_kw_2023_timeprecision.sv) |timeprecisionはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_timeunit`](../../tests/gen/ch5/test_gen_kw_2023_timeunit.sv) |timeunitはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_tran`](../../tests/gen/ch5/test_gen_kw_2023_tran.sv) |tranはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_tranif0`](../../tests/gen/ch5/test_gen_kw_2023_tranif0.sv) |tranif0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_tranif1`](../../tests/gen/ch5/test_gen_kw_2023_tranif1.sv) |tranif1はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_tri`](../../tests/gen/ch5/test_gen_kw_2023_tri.sv) |triはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_tri0`](../../tests/gen/ch5/test_gen_kw_2023_tri0.sv) |tri0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_tri1`](../../tests/gen/ch5/test_gen_kw_2023_tri1.sv) |tri1はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_triand`](../../tests/gen/ch5/test_gen_kw_2023_triand.sv) |triandはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_trior`](../../tests/gen/ch5/test_gen_kw_2023_trior.sv) |triorはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_trireg`](../../tests/gen/ch5/test_gen_kw_2023_trireg.sv) |triregはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_type`](../../tests/gen/ch5/test_gen_kw_2023_type.sv) |typeはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_typedef`](../../tests/gen/ch5/test_gen_kw_2023_typedef.sv) |typedefはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_union`](../../tests/gen/ch5/test_gen_kw_2023_union.sv) |unionはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_unique`](../../tests/gen/ch5/test_gen_kw_2023_unique.sv) |uniqueはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_unique0`](../../tests/gen/ch5/test_gen_kw_2023_unique0.sv) |unique0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_unsigned`](../../tests/gen/ch5/test_gen_kw_2023_unsigned.sv) |unsignedはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_until`](../../tests/gen/ch5/test_gen_kw_2023_until.sv) |untilはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_until_with`](../../tests/gen/ch5/test_gen_kw_2023_until_with.sv) |until_withはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_untyped`](../../tests/gen/ch5/test_gen_kw_2023_untyped.sv) |untypedはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_use`](../../tests/gen/ch5/test_gen_kw_2023_use.sv) |useはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_uwire`](../../tests/gen/ch5/test_gen_kw_2023_uwire.sv) |uwireはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_var`](../../tests/gen/ch5/test_gen_kw_2023_var.sv) |varはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_vectored`](../../tests/gen/ch5/test_gen_kw_2023_vectored.sv) |vectoredはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_virtual`](../../tests/gen/ch5/test_gen_kw_2023_virtual.sv) |virtualはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_void`](../../tests/gen/ch5/test_gen_kw_2023_void.sv) |voidはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_wait`](../../tests/gen/ch5/test_gen_kw_2023_wait.sv) |waitはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_wait_order`](../../tests/gen/ch5/test_gen_kw_2023_wait_order.sv) |wait_orderはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_wand`](../../tests/gen/ch5/test_gen_kw_2023_wand.sv) |wandはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_weak`](../../tests/gen/ch5/test_gen_kw_2023_weak.sv) |weakはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_weak0`](../../tests/gen/ch5/test_gen_kw_2023_weak0.sv) |weak0はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_weak1`](../../tests/gen/ch5/test_gen_kw_2023_weak1.sv) |weak1はbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_while`](../../tests/gen/ch5/test_gen_kw_2023_while.sv) |whileはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_wildcard`](../../tests/gen/ch5/test_gen_kw_2023_wildcard.sv) |wildcardはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_wire`](../../tests/gen/ch5/test_gen_kw_2023_wire.sv) |wireはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_with`](../../tests/gen/ch5/test_gen_kw_2023_with.sv) |withはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_within`](../../tests/gen/ch5/test_gen_kw_2023_within.sv) |withinはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_wor`](../../tests/gen/ch5/test_gen_kw_2023_wor.sv) |worはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_xnor`](../../tests/gen/ch5/test_gen_kw_2023_xnor.sv) |xnorはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|
| [`test_gen_kw_2023_xor`](../../tests/gen/ch5/test_gen_kw_2023_xor.sv) |xorはbegin_keywords "1800-2023"では予約語であり、変数の名前に使えない| 5.6 B 22.14 | Icarus Verilog 13.0 |規格違反の設計|

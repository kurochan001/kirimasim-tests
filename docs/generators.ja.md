<a id="generator-catalog"></a>

# 生成器カタログ

[English](generators.md) / [日本語](generators.ja.md)

現在の211生成器から15,289件のテストを生成しています。
通常の全件数と、有限クロスモデルの短時間選択の件数は別です。各行は通常の生成件数です。

この資料は`tools/generator_catalog.py`で生成します。生成器の因子・合法条件・観測点と期待値は、各ソースと[クロス設計](interaction-verification.md)を確認してください。

| 生成器 | 章 | テスト数 | 確認する動作 |
| --- | --- | ---: | --- |
| [`aggregate_array_compare`](../generators/aggregate_array_compare.py) | 7 | 120 | アンパック配列の全体とスライスの比較120件。固定配列・動的配列・キューと、パックベクター・パック構造体を組み合わせる |
| [`ambiguous_strength_union`](../generators/ambiguous_strength_union.py) | 28 | 20 | H/Lの強度16組と、既知値のまま複数の強度を持つ範囲4組の合成。X/Z制御と、単一強度strong0・supply0の対照を含む |
| [`arithmetic_context`](../generators/arithmetic_context.py) | 11 | 90 | 63/64/65・127/128/129・255/256/257ビットの実行時演算と文脈90本。乗算、繰上がり、借り、単項マイナス、符号の混在で、直接の倍幅結果と、狭い語への保存、型変換、自己決定の連結、明示した符号の対照を比較し、全入力と上位語を観測。 |
| [`array_cond_defaults`](../generators/array_cond_defaults.py) | 11 | 210 | 配列の条件演算210件。X・Zの条件、一致する要素の保持、要素型の既定値、長さが異なる動的配列を確認 |
| [`array_element_refs`](../generators/array_element_refs.py) | 13 | 80 | 動的配列・連想配列の要素参照を、再確保・同値の全体代入・削除の前後で観測。幅1/8/32/33/65と符号の有無、即時の書込み共有・古い参照の存続・参照を保つ対照を含み、時間を分けて全要素を確認。 |
| [`array_locator_coordinates`](../generators/array_locator_coordinates.py) | 7 | 200 | 配列検索200件。宣言された添字、最初と最後の一致、反復子の添字メソッド名の指定を確認 |
| [`array_map_projections`](../generators/array_map_projections.py) | 7 | 192 | 配列mapの192件。パック構造体のフィールド、ビット幅の変換、反復子の添字、空や再確保後の配列を確認 |
| [`array_order_keys`](../generators/array_order_keys.py) | 7 | 64 | 64/65ビットの境界を含む4種類のパックされたキー幅、4種類の非パック配列、符号付き・符号なし・複合キーの4形式を組み合わせた64本。sort、rsort、reverseの各段階で全レコードと独立したコピーを照合する。 |
| [`array_shape_queries`](../generators/array_shape_queries.py) | 20 | 60 | 32/33・64/65・128/129ビットの配列形状照会60本。負・非ゼロのパック範囲、混在・typedefの段階的な次元展開、単一要素の向き、定数式の型幅、無効な次元、動的配列・キューのサイズ変更を確認。実行時のコンテナ全体のビット数照会は形状照会から分け、生きている要素の値も確認。 |
| [`assoc_locator_widths`](../generators/assoc_locator_widths.py) | 7 | 56 | 符号付きと符号なしの7種類のキー幅、4種類の一致条件を組み合わせた連想配列の探索56件。走査の両端、最初と最後の一致キー、順序に依存しない全一致キーの集合と件数を照合する。 |
| [`assoc_map_wide_keys`](../generators/assoc_map_wide_keys.py) | 7 | 60 | 連想配列mapの60件。符号付き・符号なしの幅広の添字、下位ビットが同じキー、キーの入れ替えを確認 |
| [`assoc_traversal_updates`](../generators/assoc_traversal_updates.py) | 7 | 80 | 幅の広い符号付き・符号なし整数と文字列の連想配列キーを、挿入・削除の前後で順にたどる80件 |
| [`associative_copy_modes`](../generators/associative_copy_modes.py) | 7 | 192 | 連想配列のコピー192件。文字列・int・列挙型・幅の広い整数キーと、待ち時間のあるinput・inout・ref引数を組み合わせる |
| [`bitstream_cast_frames`](../generators/bitstream_cast_frames.py) | 6 | 216 | ビットストリームキャスト216件。動的配列・キュー・アンパック構造体の再確保、先頭の可変長フィールドへの配置、2状態と4状態の変換を確認 |
| [`bitvector_queries`](../generators/bitvector_queries.py) | 20 | 48 | 32/33・64/65・128/129ビットのビット集計48本。既知値とX/Zの個数、更新後の再集計、onehot・isunknown、符号付き関数結果、パック構造体、下位1ビットが重複する広幅の可変制御引数、定数式による型の幅を確認。 |
| [`cg_option_levels`](../generators/cg_option_levels.py) | 19 | 17 | 表19-2・19-4でNoとされるcoverpoint・crossの本体でのoption・type_option代入を違法系として生成し、19.10の暗黙の構造体と照合 |
| [`class_static_storage`](../generators/class_static_storage.py) | 8 | 128 | クラスの静的プロパティ128件。同一型のtypedef、別のクラス宣言と特殊化、スコープ指定とメソッドによる更新を確認 |
| [`clog2_width_limits`](../generators/clog2_width_limits.py) | 20 | 210 | clog2の210件。2の累乗、符号ビット、ワード境界で定数評価と実行時評価を比較 |
| [`combination_aggregates`](../generators/combination_aggregates.py) | 6, 11, 13 | 18 | 境界条件18件。アンパック構造体の参照渡しと寿命、配列のinputコピー、ネストしたパック選択、文字列やネストした代入先へのストリーミングを確認 |
| [`combination_events`](../generators/combination_events.py) | 6, 9, 15 | 9 | 境界条件9件。自動変数のeventの寿命、戻り値・条件式で選択したevent、計算したイベント制御、`iff`、遅延トリガ、名前付きforkの終了処理を確認 |
| [`combination_io`](../generators/combination_io.py) | 9, 10, 21 | 13 | 境界条件13件。`$fread`の格納先とバイト順、キュー・動的配列の暗黙感度、SV内で読み戻したVCDの内容を確認 |
| [`combination_monitors`](../generators/combination_monitors.py) | 21 | 18 | 9種類の登録場所と2種類のコンテナ・記述子を組み合わせ、ファイルを読み戻して、Postponedの最終値、非選択要素、選択・置換、monitoroff、閉鎖後の出力抑止を確認する。 |
| [`combination_nba`](../generators/combination_nba.py) | 10, 13 | 16 | 境界条件16件。`ref static`経由の遅延・イベント制御付きNBA、値と添字の確定、文字列の文字要素、配列スライスのコピーアウトを確認 |
| [`concat_slice_nba`](../generators/concat_slice_nba.py) | 10 | 48 | パックベクタとアンパック配列要素の部分選択を連結した非ブロッキング代入。予約時の添字と範囲外ビットの扱いを確認 |
| [`constant_power_controls`](../generators/constant_power_controls.py) | 11 | 16 | 整数の負乗を定数と実行時で対にする16本。型を明示したlocalparamと実行時引数で、底ゼロ・一・符号付きマイナス一・符号なし三と指数幅3/8/32/65、自然幅・直接・保存後の値とbit変換をそれぞれ確認し、ケース等価でも照合。Xを要するゼロの4本と既知値の12本を分離し、広い文脈の区別を検査したとは主張しない。 |
| [`division_boundaries`](../generators/division_boundaries.py) | 11 | 72 | 63/64/65・127/128/129・255/256/257ビットの実行時除算と剰余72本。符号の有無、小さい除数、2の冪の境界、端値と固定幅の桁あふれを確認。配列への複合代入は添字の評価回数、隣の要素、直接計算の対照を観測し、記録した実行時引数をオペランドへ反映。 |
| [`dpi_packed_array_modes`](../generators/dpi_packed_array_modes.py) | 35 | 120 | DPIのパック要素を持つ開放配列120件。input・inout・output、正負の添字、1次元と2次元、bitとlogicを確認 |
| [`dynamic_resize_copies`](../generators/dynamic_resize_copies.py) | 7 | 112 | 動的配列の構築112件。別配列からのコピーと自己リサイズ、空配列、既定値による補完、独立した書き込みを確認 |
| [`enum_navigation_edges`](../generators/enum_navigation_edges.py) | 6 | 72 | 欠番のある列挙型を72件で確認。未定義の値、符号付き基底型、符号なしの移動回数を組み合わせる |
| [`enum_runtime_casts`](../generators/enum_runtime_casts.py) | 6 | 144 | 列挙型への動的キャスト144件。エンコード全体の照合、失敗時の代入先の保持、値を返す関数の評価回数を確認 |
| [`event_key_updates`](../generators/event_key_updates.py) | 7 | 24 | 直接参照・別名・配列要素・nullのイベントキーによる連想配列の更新、式の結果、他の要素を保つ削除を確認 |
| [`fgets_line_windows`](../generators/fgets_line_windows.py) | 21 | 64 | バイト容量の境界をまたぐ行読み取り64件。LF・CRLF、途中のゼロバイト、読み取り開始位置を確認 |
| [`file_pushback_isolation`](../generators/file_pushback_isolation.py) | 21 | 64 | ファイル位置を変更した記述子だけでプッシュバックが解除されるかを64件で確認。4種類の位置変更と、バイト・ワード単位の読み出しを組み合わせる |
| [`foreach_ragged_arrays`](../generators/foreach_ragged_arrays.py) | 12 | 48 | 3種類の外側配列、4種類の行サイズ、4種類のforeach形式を組み合わせた48本。走査順、長さ0の行、走査間での再確保、パックと非パックが混在する次元の省略を確認する。 |
| [`fourstate_boundaries`](../generators/fourstate_boundaries.py) | 11 | 54 | 63/64/65・127/128/129・255/256/257ビットの4値境界54本。全体の真偽、ビット演算とリダクション、等値と片側ワイルドカード、条件の併合、符号付きシフトを確認。語境界周辺のX/Z、既知値の対照、演算前と最後の2値変換を観測し、シフト量は65ビット全体を保持。 |
| [`fread_memory_windows`](../generators/fread_memory_windows.py) | 21 | 48 | 8〜65ビットの6種類の要素幅、メモリ宣言の両方向、開始番地と個数の4種類の指定を組み合わせたバイナリ読取り48本。全要素、読み取ったバイト数、現在位置、次のバイトを照合する。 |
| [`function_formal_contexts`](../generators/function_formal_contexts.py) | 13 | 60 | runtimeのoutput・inout・ref受渡し30本と、実引数をリテラル・パラメータに限定したmodule・package・static classの定数呼出し30本。5幅と符号の有無を確認 |
| [`function_result_ranges`](../generators/function_result_ranges.py) | 13 | 24 | 関数呼出し結果を直接選択する24本。非ゼロ・負・単一要素・広幅の6範囲、符号の有無、パッケージ呼出しと非nullのクラス参照の連鎖 |
| [`gate_strength_truth`](../generators/gate_strength_truth.py) | 28 | 5 | nand・or・xnor・xorの非対称な駆動強度と、pull源の例外を含む表28-2の全ゲート種別の既定強度 |
| [`gated_past_histories`](../generators/gated_past_histories.py) | 16 | 64 | 独立した2つのゲートでサンプリングした履歴を64件で確認。4種類の履歴の深さ、暗黙・明示クロック、既知値・X/Zを含む値を組み合わせる |
| [`indexed_clip_windows`](../generators/indexed_clip_windows.py) | 11 | 200 | 添字付きパック部分選択200件。正負の範囲、両方向、範囲外や不定の基点、ブロッキング代入と非ブロッキング代入を確認 |
| [`inout_array_resolution`](../generators/inout_array_resolution.py) | 23 | 96 | inoutネット配列96件。同一・オフセット・逆方向・負の添字を使い、wire・wand・worの解決結果を両端で照合 |
| [`inside_open_bounds`](../generators/inside_open_bounds.py) | 11 | 144 | 範囲への所属判定144件。ビット幅と符号を変え、片側を省略した範囲と上下限を明示した範囲を比較 |
| [`integral_real_contexts`](../generators/integral_real_contexts.py) | 6 | 80 | 5種類の幅、符号の有無、X/Zの4種類の配置、2種類の変換文脈を組み合わせた80件。符号ビットが不定のケースを含め、binary64の正確なビット列を、X/Zをゼロに置き換えた対照と比較する。 |
| [`integral_string_bytes`](../generators/integral_string_bytes.py) | 6 | 180 | 整数から文字列へのキャスト180件。ゼロバイト、端数ビット、符号付き入力、既存文字列の置き換えを確認 |
| [`interaction_agglit`](../generators/interaction_agglit.py) | 5 | 48 | 入れ子の構造体と配列を持つ構造体へ、位置・メンバー名・複製・default・型キーで値を与える。各メンバーの型への変換と、キーの優先順位を、初期値・代入・型付きの式・localparamで確かめる。 |
| [`interaction_array`](../generators/interaction_array.py) | 7 | 36 | 2組の入力を配列全体／スライスへコピーし、宣言順の対応、非選択要素の保持、コピー元変更後の独立性と、読み出した要素の符号拡張を確認する。 |
| [`interaction_arrayloop`](../generators/interaction_arrayloop.py) | 20 | 40 | 昇順・降順・オフセット・負の範囲の固定の次元、パックの次元、動的配列、キュー、空の動的配列を、変数・型の名前・2番目の次元・要素の選択から$left・$right・$low・$high・$increment・$sizeで問い合わせる。for・while・do-while・repeat・foreachで、左から右・小さい順・大きい順・個数で進むことを確かめる。 |
| [`interaction_assertctl`](../generators/interaction_assertctl.py) | 20 | 31 | Off・Kill・FailOff・PassOff・Lockの制御を、タスクと$assertcontrolの形、全体・スコープ・levels=1・名前・assertion_typeで即時・#0・final・並行のアサーションに掛ける。待ち行列の報告の残し方と消し方、levelsと型の選択、Lockの効果、戻しの制御を確かめる。 |
| [`interaction_assertion`](../generators/interaction_assertion.py) | 16 | 36 | 更新前後の既知値とX/Zで、assertionのpass/fail回数、サンプル値と1ビットの式の値、Reactiveのライブ値と最終値を観測する。型、式、エッジ、blocking/NBA、更新時点、module/interfaceを組み合わせ、サンプリング時点とaction実行時点を区別する。 |
| [`interaction_assertquery`](../generators/interaction_assertquery.py) | 16 | 32 | x・zを含む値に$onehot・$onehot0・$countones・$isunknown・$countbitsを使い、即時・#0・final・並行のアサーションで判定する。always_combの途中の値による遅延アサーションの報告の取消しと、クロックの立上りと同時のNBA、並行アサーションのサンプル値を確かめる。 |
| [`interaction_assocquery`](../generators/interaction_assocquery.py) | 20 | 18 | 連想配列の挿入・上書き・削除・再利用で、添字型の範囲と割当て済みの範囲、問い合わせのinteger変換とfirst/lastの幅・符号、要素数と全キー/値を照合する。 |
| [`interaction_binding`](../generators/interaction_binding.py) | 13 | 36 | 呼出し後に添字を同値・次要素・-1へ変更し、実引数と仮引数の複数時刻の値を観測して、元の要素への結合、inputの値コピー、refの双方向の可視性、const refのライブな読取り、復帰時の書戻しや隣接要素の破壊がないことを確認する。 |
| [`interaction_case`](../generators/interaction_case.py) | 12 | 36 | セレクタと項目値を表示し、重複項目とフォールバック項目の2回の分岐結果から、幅・符号の統一、X/Zの扱い、最初に一致した項目の優先を確認する。 |
| [`interaction_case_inside`](../generators/interaction_case_inside.py) | 12 | 34 | 値・範囲・固定配列・2値のリストを先頭項目にしたcase insideで、各項目とdefaultを狙う4組のケース式、格納後の項目値、選ばれた分岐、ケース式と数える項目の評価回数を観測し、Xの比較を不一致として後続へ進むこと、端点の拡張、unique0の評価を確認する。 |
| [`interaction_casedigit`](../generators/interaction_casedigit.py) | 5 | 24 | ?・z・xの桁を持つ二進・八進・十六進・十進のリテラルを、先頭の桁と幅を変えてcaseの項目に書き、case・casez・casex・case insideで、桁の埋め方と比べ方を確かめる。 |
| [`interaction_cast`](../generators/interaction_cast.py) | 6 | 32 | 元の値・キャスト直後の値・後続演算の結果を分けて表示し、キャストの幅と符号、演算前のX/Z変換、外側の代入コンテキストと最終変換の順序を確認する。 |
| [`interaction_cgsample`](../generators/interaction_cgsample.py) | 19 | 33 | 配列・キューの変更前後でサイズ・先頭/末尾値をsampleし、直接参照と引数、空のガード、必要ヒット数と対象/対照それぞれのbin履歴を照合する。 |
| [`interaction_checksample`](../generators/interaction_checksample.py) | 17 | 27 | checkerとmodule参照モデルで、判定・サンプル値・Reactiveの値・実行時刻を照合する。接続形式と配置を変え、2実体の独立性と出力引数の伝播も観測する。 |
| [`interaction_class_array`](../generators/interaction_class_array.py) | 8 | 18 | クラスの浅いコピーとハンドル代入を対照に、配列領域の独立性と要素ハンドルの参照先の共有を照合する。元/コピーからの要素置換・拡大/縮小、保存ハンドルの存続、コンストラクタ回数と別guardの保持を確認する。 |
| [`interaction_class_import`](../generators/interaction_class_import.py) | 26 | 34 | メソッド内のimportとクラスプロパティ、外側moduleの同名宣言の名前解決を照合する。幅・符号・状態型、function/task、別名とハンドル再束縛を交差し、package共有値・個別オブジェクト・別メソッドの更新と保持を分けて観測する。 |
| [`interaction_class_method`](../generators/interaction_class_method.py) | 8 | 36 | 2個の派生インスタンスをA/B/A順に呼び、virtual/非virtualの実行本体と所有者、再帰の入口・出口の仮引数とプロパティ、戻り値・カウンタ・ガードを観測する。inputのフレーム別コピーとref/const refの同一実体への参照、2状態変換を確認する。 |
| [`interaction_class_select`](../generators/interaction_class_select.py) | 8 | 36 | クラスの直呼びと基底ハンドル経由の呼出しで条件選択・更新先・早期returnを照合する。if/caseと条件演算子のX/Z、型付き結果の符号拡張、別名と再束縛後のオブジェクトの独立性を観測する。 |
| [`interaction_clockassert`](../generators/interaction_clockassert.py) | 16 | 18 | 既定/明示の#1step clocking入力を、そのイベントと後続の別クロックのアサーションで観測する。更新の前後とblocking/NBA、独立したエッジ極性を組み合わせ、sampled値・Reactiveの生信号・判定回数を分けて照合し、別クロックでの誤った再サンプリングを検出する。 |
| [`interaction_clockevent`](../generators/interaction_clockevent.py) | 14 | 24 | clocking入力から名前付きイベントで待機者へ通知し、受信直後と生信号変更後の採取値・生値を照合する。入力skew・エッジ・更新方式・通知方式・待機者数・幅を交差し、別イベントによる誤起床と反復時の再待機も観測する。 |
| [`interaction_clockiff`](../generators/interaction_clockiff.py) | 14 | 12 | iffで選別したclocking eventとrawエッジを別計数し、通過時の採取と不通過時のサンプル保持を照合する。ガードだけの前後の変更、33ビットの上位1、入力skew・更新方式を交差し、cbと観測器の値を比較する。 |
| [`interaction_clocking`](../generators/interaction_clocking.py) | 14 | 36 | 3組の背景値でクロック前の値と更新後の値、cbでのサンプルとライブ値、起床回数を観測し、#1step/#0、blocking/NBA、状態型、クロック方向とlocal/interface/virtual modportの参照経路の相互作用を確認する。X/Z行にも既知値の対照を保持する。 |
| [`interaction_compare`](../generators/interaction_compare.py) | 11 | 100 | 4組の入力で幅・符号の統一、未知値と既知の不一致、右辺だけのワイルドカードを確認し、1ビットの比較結果を広いlogic/bitへ直接代入して変換順序を観測する。 |
| [`interaction_compound`](../generators/interaction_compound.py) | 11 | 40 | 複合シフト代入の前後にスカラ・配列全要素・親ベクタ・拡張値と添字関数の回数を観測し、左辺の1回評価、部分選択の符号、シフト量の独立した幅と型変換を確認する。 |
| [`interaction_concat`](../generators/interaction_concat.py) | 11 | 72 | 2組の既知入力とX/Zの入力で、連結全体への拡張と分割、各項の状態変換、即時更新とNBAの値確定、各項と連結を読み出す際の符号の違いを確認する。 |
| [`interaction_cond`](../generators/interaction_cond.py) | 11 | 32 | 両分岐の入力と条件演算の結果を表示し、分岐選択・X/Zのビットごとの結合・符号拡張・代入先の幅と2状態変換を一連の式で確認する。 |
| [`interaction_config`](../generators/interaction_config.py) | 33 | 41 | configの設定・Wだけのリセット・全パラメータのリセットを、既定値・インスタンス指定・defparamと比較する。通常階層の親パラメータとconfig localparamの隠蔽、生成した幅・個数・if/case分岐、対象外の兄弟を観測する。 |
| [`interaction_constraint`](../generators/interaction_constraint.py) | 18 | 13 | 基底/派生ハンドルから3階層の継承制約を解き、同名の置換・別名の追加とpure/externの完了を照合する。一意解と矛盾を交互に与え、初回失敗時の初期値・成功後の値の保持と、別オブジェクトの独立した成功を確認する。 |
| [`interaction_cycledrive`](../generators/interaction_cycledrive.py) | 14 | 31 | サイクル遅延の##0・##1・##(式)と、右辺に##0・##1・##(式)を持つかどうかの同期ドライブを、begin-end・for・repeat・fork-join・automaticなtaskの中で、クロッキングブロックのイベントの後かエッジの間から実行する。サイクル遅延##0が待つかどうか、エッジの間のドライブと出力スキューの成熟時刻、同じRe-NBAでは最後の値だけを駆動することを確かめる。 |
| [`interaction_default`](../generators/interaction_default.py) | 13 | 36 | A/B/Aの階層呼出しで既定値の元を毎回変え、両仮引数・戻り値と宣言側/呼出し元の関数評価回数を観測する。省略・空欄・名前付き・明示0での評価抑止、呼出し時の宣言スコープへの束縛、型変換とmodule/interfaceの各インスタンスの独立性を確認する。 |
| [`interaction_deferarg`](../generators/interaction_deferarg.py) | 13 | 29 | 遅延報告の値渡しと静的な参照渡しを、登録時の取得値・報告時の生値・幅変換と照合する。関数とタスク、報告領域、更新方式、幅と符号を交差し、引数評価の副作用と実行時刻も観測する。 |
| [`interaction_deferdis`](../generators/interaction_deferdis.py) | 16 | 31 | disable対象のスコープと未成熟の遅延報告を、兄弟・別プロセスの対照、引数取得と副作用、報告時の生値・通常の制御移動・報告済み履歴の保持と照合する。 |
| [`interaction_delay`](../generators/interaction_delay.py) | 10 | 63 | 幅1のスカラと幅2以上のベクタで1/2/3個の遅延を使い、短パルスの除去と予約の取消しを観測する。bit/logic格納と反転後の値、X/Zの遅延選択、全体値の更新時刻・回数・最終変化時刻を毎tick照合する。 |
| [`interaction_delayval`](../generators/interaction_delayval.py) | 9 | 60 | 無サイズ・サイズ付き・実数・時間リテラル・x・zを含む値・負の値の遅延を、文の前・即時代入とノンブロッキング代入の中・forkの枝・task・repeatで使う。精度1nsと100psへの丸め、xとzの0、負の値が終わらないことを確かめる。 |
| [`interaction_dist`](../generators/interaction_dist.py) | 18 | 31 | 演算子の優先順位と括弧、幅・符号、distの重みと重複項目を照合する。候補値から解を一意にし、全重みゼロによる失敗時の値保持を、毎回成功する別実体と比較する。 |
| [`interaction_divide`](../generators/interaction_divide.py) | 11 | 72 | 両オペランドと演算結果を観測し、演算前の幅・符号の統一、商の0方向への丸め、剰余の符号、ゼロ除算とX/Zの伝播、最終的な2状態変換を確認する。 |
| [`interaction_dpi_array`](../generators/interaction_dpi_array.py) | 35 | 30 | 固定/動的配列/キューをopen arrayとしてDPIへ渡し、各呼出しの範囲・全要素・復帰後の書戻しを照合する。入力方向・数値順の走査方向・符号パターン・繰返し前の拡大/縮小を交差し、別のguard配列の保持も確認する。 |
| [`interaction_dpi_nba`](../generators/interaction_dpi_nba.py) | 35 | 18 | DPIのinput/output/inoutとNBA予約の前後、同じ/別の配列要素を組み合わせる。幅・符号・bit/logicからintへの変換、復帰直後の書戻し、予約後の添字・値の変更、Postponedと次時刻の全要素を照合し、NBAの値と代入先の確定を確認する。 |
| [`interaction_dpiquery`](../generators/interaction_dpiquery.py) | 20 | 16 | 同じ実引数のSV/DPI-C問い合わせを、次元番号の対応・packed範囲の正規化・各次元の範囲とincrement・呼出しごとの形状更新で照合する。 |
| [`interaction_edge`](../generators/interaction_edge.py) | 9 | 64 | 両背景で初期イベントを除外し、更新直後の値と次時刻の3カウンタを観測して、X/Z遷移、式の変化、ベクタのLSB規則、状態変換、NBAの更新時点を確認する。 |
| [`interaction_escname`](../generators/interaction_escname.py) | 5 | 29 | モジュール・インスタンス・ポート・パラメータ・変数・task・生成ブロックの名前をエスケープし、平易な形との入れ替え、+を含む名前、エスケープしたキーワード、空白・タブ・改行での終わりで結合を確かめる。 |
| [`interaction_event_rebind`](../generators/interaction_event_rebind.py) | 15 | 27 | 静的イベントをタスク呼出し前・待機登録前・登録後に再結合し、inputのコピーとref/直接参照、登録済み待機の保持、複数待機者、後着待機者、別名の独立性とActive/NBAの観測値を照合する。 |
| [`interaction_event_task`](../generators/interaction_event_task.py) | 15 | 13 | module/interfaceの別インスタンスまたはpackageの2イベントをinput/refで渡し、1/2/3待機者の時刻・回数・値を観測する。待機前のトリガの不保持、通常/NBA起床の値の可視性、トリガ経路、逆順での再待機、noiseと完了後の余計な起動を区別する。 |
| [`interaction_eventflow`](../generators/interaction_eventflow.py) | 15 | 36 | 名前付きイベントを読むforループでbreak/continueと待機開始順を交差し、受信と保持の履歴を照合する。同じタイムスロットのtriggeredとエッジ待機、NBA発火、別イベントの独立性と取消し後の再待機を観測する。 |
| [`interaction_eventlife`](../generators/interaction_eventlife.py) | 15 | 18 | 自動タスク復帰後の構造体内イベントの同一性・別名解放・遅延した待機登録と、別呼出しの独立性・全体コピー後のpayload・起床時刻を照合する。 |
| [`interaction_expr`](../generators/interaction_expr.py) | 11 | 51 | 4組の入力で加減乗算の結果を確認する。演算前の符号・ゼロ拡張、代入先からの幅の伝播、キャリー、最終的な切り捨てを組み合わせる。 |
| [`interaction_force`](../generators/interaction_force.py) | 10 | 72 | 変数・連続代入・assign・網・部分選択・wor・連結をforceし、その間と後にドライバと右辺の信号を変える。各段階の値を$display・$strobe・$monitor・@・ビット問い合わせ関数で読む。 |
| [`interaction_gatearray`](../generators/interaction_gatearray.py) | 28 | 51 | 4個のゲートの配列へ昇順・降順のベクタ、部分選択、連結、スカラをつなぎ、ビットの対応を調べる。既知値・X/Z・既知値の変化で、各出力の真理値表と立上り・立下り・ターンオフの遅延を半時刻で読む。 |
| [`interaction_gendisable`](../generators/interaction_gendisable.py) | 16 | 18 | generate内でのdefault disable iffの継承・上書き・名前解決・宣言位置と、明示条件・ゼロによる取消しを照合する。二つの実体を独立に無効化し、開始前・クロック間・終了クロックのNBAで、無効化と成功・失敗の回数を対照と比較する。 |
| [`interaction_genenum`](../generators/interaction_genenum.py) | 6 | 36 | generateの反復と分岐が列挙型の幅と値表を決め、符号・宣言順・巡回数とnext/prevの観測へ反映される。二初期状態と別要素の操作後・アイドル時の読出しで、値と保持したコピーの独立性も照合する。 |
| [`interaction_generate`](../generators/interaction_generate.py) | 27 | 36 | 2インスタンスのgenerate要素を階層名で読み、選択分岐・局所宣言・genvar定数・型幅・package定数と連続代入の値を観測する。importと明示修飾、入れ子、型と定数の隠蔽、X/Zを含む入力変更への追従と各スコープの独立性を確認する。 |
| [`interaction_genexpr`](../generators/interaction_genexpr.py) | 27 | 36 | 定数式のオペランド符号・代入文脈の幅・結果の宣言符号を分離し、生成分岐・個数・幅を照合する。$bitsによる形状、各生成要素の全幅データ、別実体の保持、X/Zと既知値への回復を観測する。 |
| [`interaction_genloop`](../generators/interaction_genloop.py) | 27 | 36 | 生成プロセスごとの配列走査とbreak/continueを、訪問数・保持数・重み・全幅の結果で照合する。一スコープの入力変更、別guardの更新、立上りでの再起動、立下りと待機中の状態保持を観測する。 |
| [`interaction_gensub`](../generators/interaction_gensub.py) | 27 | 36 | 生成スコープごとに異なる型・範囲の配列とサブルーチンを宣言し、既定引数の結合先と再評価を照合する。function/taskの入出力変換、呼出し順序、外部更新後の再呼出し、隣接要素と別スコープの状態保持を観測する。 |
| [`interaction_hiername`](../generators/interaction_hiername.py) | 21 | 65 | トップ・子・孫・インスタンス配列・ループ生成・名前付きと名前のない生成ブロックの中で、モジュール・名前付きブロック・fork・文のラベル・ループのラベル・task・function・automatic taskから%mを表示する。サブルーチンを自分のモジュール・下向き・$root・上向きから呼んでも、定義の場所の名前になることを確かめる。 |
| [`interaction_hierproc`](../generators/interaction_hierproc.py) | 23 | 42 | 下向き・入れ子・インスタンス配列・生成ブロック・$root・モジュール名による上向き・兄弟への上向きの階層名で、別のインスタンスの名前付きブロックのdisable、イベントの起動、値の書込み、taskの呼出しをする。対象が待ち始める前後で、効果が失われるか残るかを確かめる。 |
| [`interaction_ifexpr`](../generators/interaction_ifexpr.py) | 25 | 49 | 符号付き8・符号なし8・符号付き4ビットのメンバを、ポート・modport・総称ポート・配列の要素・階層名から読む。除算・算術シフト・比較・単項マイナス・乗算と、文の制御・importしたtaskによる共有の更新を確かめる。 |
| [`interaction_iff`](../generators/interaction_iff.py) | 9 | 27 | 独立した左右のイベント数と条件付きORの起床数、条件だけを変えた後の保持を観測し、iffの項ごとの結合、orとカンマの同義性、名前付きイベントの再発火、X/Zを含む条件の真偽、ブロッキング/NBAの更新時点を確認する。 |
| [`interaction_ifgenerate`](../generators/interaction_ifgenerate.py) | 27 | 36 | generate要素ごとに幅の違うinterfaceを2個置き、if/caseで選択した側をwhole/modportのwriter/readerへ接続する。bit/logicへの格納前の反転、非選択側の対照、実際の幅・識別タグ・接続先と全要素の独立性を観測する。 |
| [`interaction_ifimport`](../generators/interaction_ifimport.py) | 25 | 36 | interfaceヘッダのimportでパラメータ既定値・型・package関数を結合し、targetだけの幅/タグ変更をguardと比較する。同名の呼出し側宣言を対照に、bit/logicの仮引数変換がpackage関数の演算前に行われる順序と実際の幅・中間値を照合する。 |
| [`interaction_ifquery`](../generators/interaction_ifquery.py) | 25 | 36 | interface内の配列問い合わせが走査の開始位置・回数・方向と型付き結果を決める。全要素・両次元の境界・単一要素・別実体の保持・入力変更後の再呼出しを照合する。 |
| [`interaction_import`](../generators/interaction_import.py) | 23 | 39 | packageのwildcard/明示import、局所宣言、.*・.name・明示接続で入力の接続先と既定値を区別する。既定値0/全1の2子と独立した対照スコープを観測し、ライブ値の追従・隠蔽・型変換を確認する。 |
| [`interaction_index`](../generators/interaction_index.py) | 11 | 44 | 可変インデックスのビット列と書き込み前後の全ビットを観測し、添字の符号、範囲の始点と向き、無効な読み取りの既定値、無効な書き込み時の保持を確認する。 |
| [`interaction_inside`](../generators/interaction_inside.py) | 11 | 46 | 個別列挙・固定配列・動的配列・キューの要素とサイズ、異なる幅・符号の入力、生の判定値・拡張・bit変換・逆順リストを観測し、片側ワイルドカードとORを確認する。 |
| [`interaction_litarg`](../generators/interaction_litarg.py) | 13 | 62 | 符号付き・無サイズ・unbased unsized・実数・文字列のリテラルを、型の違う仮引数・既定値・戻り値へ渡す。代入と同じ変換と、エスケープした識別子の名前による結合を確かめる。 |
| [`interaction_literal`](../generators/interaction_literal.py) | 5 | 66 | 基数・符号・桁数・先頭桁を変えたリテラルを、直接・localparam・マクロの字句・continuous assignで運ぶ。左への詰めと切り捨て、式の文脈による拡張、代入先の幅とbitへの変換を全ビットで観測する。 |
| [`interaction_litfmt`](../generators/interaction_litfmt.py) | 21 | 91 | x・zの詰め、?、下線、unbased unsized、符号、否定、エスケープを含むリテラルを各書式で表示する。自動の桁数・幅0・幅指定と、localparam・マクロ・連結、書式のない表示タスクの扱いを確かめる。 |
| [`interaction_logic`](../generators/interaction_logic.py) | 11 | 70 | 各行で全6リダクションと論理否定の入力・実際の式・結果を観測し、支配値とX/Z、演算前後の状態変換、1ビットunsigned結果の拡張、入力の自己決定幅を確認する。 |
| [`interaction_loop_nba`](../generators/interaction_loop_nba.py) | 10 | 36 | for/while/repeat内の複数代入で、途中結果を使うblockingと旧値からNBAを予約する動作を区別する。A/B/A呼出しの各反復の値・添字、ActiveとNBA後の全要素・カウンタ・ガードを観測し、書込み順序、状態変換、module/interfaceの独立した格納先を確認する。 |
| [`interaction_loopsched`](../generators/interaction_loopsched.py) | 12 | 55 | repeat・while・for・do・foreverの制御変数を、別プロセスがNBA・#0の後・後の時刻に変える。待ちのない本体・#0・#2で、回数と$display・$strobe・$monitorが示す値を確かめる。 |
| [`interaction_macro`](../generators/interaction_macro.py) | 22 | 114 | マクロの定義の形・本体の括弧・実引数を、11の文脈とコンパイル単位の中の定義の置き方で交差する。文字として展開されるので、外側の演算子や優先順位の低い実引数の結合を値で確かめる。 |
| [`interaction_mailbox`](../generators/interaction_mailbox.py) | 15 | 36 | classハンドルをtyped/typelessのmailboxへ渡し、FIFO・get/peek・容量制限・nullメッセージと取得前後の双方向のメンバ更新を確認する。別mailboxの保持と後の更新、空の非ブロッキング戻り値も観測する。 |
| [`interaction_memfile`](../generators/interaction_memfile.py) | 21 | 36 | bit/logicと列挙型のメモリファイルを出力し、元配列の変更後に別の添字範囲へ読み込む。独立に用意した入力も読み込み、要素の値・範囲外の保持・宣言方向と読込み順・上書きを照合する。 |
| [`interaction_method`](../generators/interaction_method.py) | 7 | 72 | 固定長配列・動的配列・キューの集計を2組の背景値で観測し、with式による要素の型変換、戻り値の幅、オーバーフロー、X/Z伝播と呼出し後の拡張を確認する。 |
| [`interaction_nba`](../generators/interaction_nba.py) | 10 | 36 | 代入直後・刺激変更後・時刻1・最終結果の出力で、値と代入先の確定、隣接要素の保持、Active領域とNBA領域の順序、automaticタスクからの復帰後の更新を確認する。 |
| [`interaction_nettype`](../generators/interaction_nettype.py) | 22 | 40 | ANSI/非ANSIのポート宣言でnet型を省略し、default_nettypeによるvectorとscalarの解決値・幅を親子で照合する。vectorだけの明示wireによる上書きと、指示解除後の別moduleを同じ刺激で比較し、既定型の適用範囲を確認する。 |
| [`interaction_paramtype`](../generators/interaction_paramtype.py) | 23 | 44 | 型なし・範囲・符号付き範囲・signedだけ・int・logic・パック構造体のパラメータを、宣言・#()・defparamで上書きする。最終的な値・幅・符号と、defparamが#()より優先して型も決めることを確かめる。 |
| [`interaction_pkglookup`](../generators/interaction_pkglookup.py) | 26 | 37 | packageの変数と関数を、モジュールとブロックのwildcard import・明示のimport・lk_p::でループの範囲に使う。前後の宣言・ブロックの変数・別のpackageのimportと競わせ、26.3の探索の順序を確かめる。 |
| [`interaction_pkgnba`](../generators/interaction_pkgnba.py) | 26 | 36 | 二つのモジュールから同じpackage変数へ順にNBAを予約し、参照方法・配列添字・遅延・状態型を交差する。値と代入先の取得、予約順序、別名での読出し、隣接要素と別packageの保持をActiveとNBA後で照合する。 |
| [`interaction_pkgquery`](../generators/interaction_pkgquery.py) | 26 | 36 | 関数内のimportと修飾参照が配列問い合わせの対象を決め、開始位置・回数・方向と全幅集計を変える。非選択packageと同名ローカル配列の更新後も、対象配列の型・全要素・履歴を保持することを照合する。 |
| [`interaction_pkgwatch`](../generators/interaction_pkgwatch.py) | 26 | 36 | 同じpackage変数への複数のイベント待機とwait、関数内の外部参照を読むalways_combを照合する。全体と最下位ビットの感度、条件のX、再書込み・隣接要素・別packageの通知と起床履歴を観測する。 |
| [`interaction_port`](../generators/interaction_port.py) | 23 | 36 | 親と子の間で幅が変わる接続を使い、元の値・4状態の接続線・サンプル変数を観測して、接続方向、駆動元の符号、宣言と接続形式、最後の2状態変換を確認する。 |
| [`interaction_process`](../generators/interaction_process.py) | 9 | 36 | 宣言時初期値による時刻0の起動、data/maskと関数内部の読取りによる再実行、0/X/Zでのcombの既定値とlatchの保持を観測する。1変数ずつ変更して両インスタンスの出力・評価回数を確認し、無関係なnoiseと自己更新による余分な起動も区別する。 |
| [`interaction_progassert`](../generators/interaction_progassert.py) | 24 | 27 | programとmodule参照モデルの各クロック試行を、単周期判定・同サイクル/次サイクル含意で照合する。空虚な成功と未完了の試行を区別し、判定数と完了時のサンプル値総和を出力引数から観測する。 |
| [`interaction_progframe`](../generators/interaction_progframe.py) | 24 | 36 | 重なるautomatic taskの局所値とoutput/inoutのコピーを、programの終了範囲と復帰方法を変えて照合する。途中終了時のコピー抑止、生存する別program、符号拡張、配列の隣接要素と再呼出しの履歴を観測する。 |
| [`interaction_progif`](../generators/interaction_progif.py) | 24 | 40 | programかmoduleが時刻5に、直接・interfaceのtask・#0の後に書くtask・void function・自身のtaskを経由して、ポート・modport・階層名からinterfaceの変数をblockingかNBAで書く。書いた直後・#0の後・1後の読取りと、interfaceか受け側のmoduleで反応するalways・always_comb・連続代入・NBAが見た進捗から、書込みと反応の領域群を確かめる。 |
| [`interaction_progmod`](../generators/interaction_progmod.py) | 24 | 24 | programのインスタンスを、トップに入れ子で宣言した暗黙のインスタンス・入れ子で宣言してトップで明示したインスタンス・トップか子のmoduleで明示したインスタンス・明示しないトップレベルの暗黙のインスタンスとして1個か2個置き、既定値・インスタンスの指定・defparamのパラメータで、階層名か親の名前からトップの変数へ書く。%mの階層名、相手のprogramの変数の読取り、ポートを持つ入れ子のprogramが動かないこと、最後のprogramの終了による暗黙の$finishを確かめる。 |
| [`interaction_program`](../generators/interaction_program.py) | 24 | 18 | programの自然終了と直接/タスク内の$exit、複数initial、子/孫プロセスの待機を組み合わせる。終了前の進捗と終了後の書込み取消し、同じ待機条件を持つ別programの起床、最後のprogramによる暗黙終了を観測する。 |
| [`interaction_query`](../generators/interaction_query.py) | 20 | 60 | 引数の実ビット列・幅と各関数の結果を表示し、式の形、状態変換、X/Zの位置、制御ビットの重複除去、one-hot判定と未知値の有無を確認する。 |
| [`interaction_queue`](../generators/interaction_queue.py) | 7 | 48 | 2組の入力でサイズと全要素、取り出した値、操作前のコピーを観測し、追加位置と容量による破棄、空の既定値、型変換、値コピーの独立性を確認する。 |
| [`interaction_queue_ref`](../generators/interaction_queue_ref.py) | 7 | 60 | 3組の入力で保持中の参照値・変更後の全要素・2回の書込み後・値コピーを観測し、要素の移動後の同一性、削除・全体代入後の古い参照の存続と書込みの分離、容量超過での末尾要素の破棄、bit/logicの引数変換を確認する。 |
| [`interaction_randreduce`](../generators/interaction_randreduce.py) | 18 | 13 | 固定配列と動的配列の一意な解と矛盾を切り替え、要素型とwith式の型でのリダクション、演算前の拡張、失敗時の全要素とサイズの保持、独立した対照オブジェクトを照合する。 |
| [`interaction_range`](../generators/interaction_range.py) | 11 | 46 | 閉区間・逆順・$端点・絶対/相対許容差の範囲で、端点の格納値、各端点の前後の入力、生の判定値・拡張・bit変換と関係演算子での同じ判定を観測し、範囲の比較と集合値のワイルドカードの違い、許容差の端点の入れ替えと切り捨てを確認する。 |
| [`interaction_reactive`](../generators/interaction_reactive.py) | 24 | 36 | moduleのNBA連鎖の完了前後を、早いmodule内の対照とReactiveで動くprogramで観測する。連続代入・blocking・Re-NBAの出力と採取値、型変換、全段の値・NBA予約回数・採取した文脈を照合する。 |
| [`interaction_resize`](../generators/interaction_resize.py) | 7 | 38 | 再確保前後のサイズと全要素を観測し、別配列コピー・自己リサイズ・初期化式なしの再生成、切り詰め、追加領域の型別既定値、コピー後の独立性を確認する。 |
| [`interaction_return`](../generators/interaction_return.py) | 13 | 36 | for/while/repeat内で最初の非0ビットからreturnし、戻り値・走査回数と添字の総和・末尾到達・return後の副作用を観測する。A/B/A呼出しでインスタンス別状態とpackageの共有状態、呼出し元の同名変数の保持、X/Zの2状態変換も確認する。 |
| [`interaction_scansel`](../generators/interaction_scansel.py) | 21 | 36 | 文字列の読取りが途中で止まる位置と成功した書込みだけを、戻り値・全語・部分選択外の保持で照合する。$bitsを使う実行時書式、文字数としてのフィールド幅、既知ASCIIのX/Z数字と格納時の変換を観測する。 |
| [`interaction_scopeclass`](../generators/interaction_scopeclass.py) | 8 | 48 | 子モジュールと、そのfor・if・caseの生成ブロックでクラスを宣言し、メソッドから宣言の場所のパラメータ・局所パラメータ・変数・関数を読む。静的メソッド・派生クラス・階層名での呼出し、クラスの静的メンバーと外側の同じ名前との関係を確かめる。 |
| [`interaction_sdfpath`](../generators/interaction_sdfpath.py) | 32 | 18 | SDFの条件・注釈範囲・置換/加算と、立上り/立下りの遅延を照合する。兄弟インスタンスと別出力を対照とし、値・変化回数・最終変化時刻を観測する。 |
| [`interaction_select`](../generators/interaction_select.py) | 11 | 36 | 部分選択への書き込み前後にベクタ全体と選択範囲を表示し、添字方向・選択方向・X/Z変換に加え、選択していないビットの保持も確認する。 |
| [`interaction_sense`](../generators/interaction_sense.py) | 4 | 61 | always_comb・always_latch・@*・連続代入で読む式の形を変え、読む部分と読まない部分へ書き込む。再評価の回数と出力の値で、最長静的接頭辞と関数の中の読出しの扱いを確かめる。 |
| [`interaction_shift`](../generators/interaction_shift.py) | 11 | 56 | シフト前の値・シフト量・結果を表示し、代入先から伝わる幅、符号付きの埋め込み、X/Zの移動、未知のシフト量、最後の2状態変換を確認する。 |
| [`interaction_shortcircuit`](../generators/interaction_shortcircuit.py) | 11 | 92 | 4演算ごとに左右の関数の呼出し回数・観測値・独立した副作用を表示し、短絡による右辺の評価抑止、未知値の真偽変換、結果と最終格納先の状態変換を確認する。 |
| [`interaction_simend`](../generators/interaction_simend.py) | 20 | 42 | 時刻5に$finish・$fatal・$exitを、initial・always・forkした子・task・functionから、トップのmodule・子のインスタンス・入れ子のprogramで呼ぶ。final手続きで終了時刻と、それ以前・以後に予定した書込みを、終了コードで後の$fatalが実行されないことを確かめる。 |
| [`interaction_stream`](../generators/interaction_stream.py) | 11 | 36 | 入力ストリームと結果を比較し、ブロック順、端数ブロック、複数項目の連結、packとunpackの逆変換、2状態の格納先への変換を確認する。 |
| [`interaction_strengthfmt`](../generators/interaction_strengthfmt.py) | 21 | 31 | 2ドライバの競合・解放とtri0/tri1のpull既定値を、3種類のformat APIで値と強度を分けて照合する。強度差・更新順・極性を交差し、全11観測の上書きと独立したsupply対照を確認する。 |
| [`interaction_struct`](../generators/interaction_struct.py) | 7 | 36 | 構造体の全ビット・payload・tagと、メンバ／全体の拡張結果を観測し、配置、更新領域、NBAの値の確定、各式の符号属性を確認する。 |
| [`interaction_task`](../generators/interaction_task.py) | 13 | 36 | タスク内部・復帰直前・復帰後から実引数を観測し、コピー渡しと参照渡しの更新時点の違い、値と隣接要素の保持を確認する。 |
| [`interaction_timescope`](../generators/interaction_timescope.py) | 3 | 48 | taskの遅延の時間スコープを宣言・`timescale・$unit・入れ子で決め、効かないはずの指定も置く。遅延の換算と精度への丸めを、$time・$stime・$realtime・%tの読出しで呼出し元のスコープと比べる。 |
| [`interaction_udp`](../generators/interaction_udp.py) | 29 | 25 | 組合せUDPの配列へベクタをビット分配し、スカラーを共通接続する。単独出力・競合する別ドライバ付きの出力・名前なしの単一UDPを比較し、強度・全4状態の入力対・位置識別を照合する。 |
| [`interaction_udpstate`](../generators/interaction_udpstate.py) | 29 | 36 | generateで初期値の異なる逐次UDPをビットごとに選択し、共通/交互のクロックで個別の状態を採取・保持する。bit/logicへのX/Z格納、未知入力前の全1準備、既知値への回復、別クロックの対照の保持と後の採取を照合する。 |
| [`interaction_vif_class`](../generators/interaction_vif_class.py) | 25 | 13 | クラスのvirtual interfaceの結合を浅いコピー/ハンドル代入で比較し、再結合とnull時の書込み抑止を照合する。別に保存した参照・元/コピーの結合先・成功回数・guardを、メソッド/直接経路とfull/modport型で確認する。 |
| [`interaction_wait`](../generators/interaction_wait.py) | 9 | 36 | サイズ・先頭要素・両条件を待ち、動的配列とキューの作成・拡大・縮小・削除・同サイズ置換の前後で起床時刻・回数と全要素を観測する。無関係なコンテナ変更での早期起床を区別し、既に真の場合と、型変換後のX/Zをcase等価で待つ場合も確認する。 |
| [`keyed_array_patterns`](../generators/keyed_array_patterns.py) | 10 | 64 | 4種類の要素幅、固定配列の各次元の昇順・降順、4種類の代入パターンを組み合わせた64件。ネストした既定値、添字による上書き、型キー、繰り返し指定を、入力値の変更前後で照合する。 |
| [`keywords`](../generators/keywords.py) | 5, 22 | 496 | 不正な設計。附属書Bの各予約語を``begin_keywords "1800-2023"``の下で変数名として宣言し、22.14で各版が追加する予約語もその版の``begin_keywords``の下で宣言する。ツールは拒否する必要がある |
| [`keywords_inherited`](../generators/keywords_inherited.py) | 22 | 804 | 5種類のbegin_keywordsで継承される予約語と、1364-2001-noconfigの全予約語。既存の追加語テストと合わせ、各版の累積集合の全語を確認 |
| [`legacy_dpi_select_windows`](../generators/legacy_dpi_select_windows.py) | 35 | 120 | 旧DPI互換APIのパック配列選択120件。範囲の起点と方向、ワード境界をまたぐ読み書き、選択範囲外の保持を確認 |
| [`let_formal_conversion`](../generators/let_formal_conversion.py) | 11 | 144 | 型付きlet式144件。値の変換、入れ子の展開、引数の指定、宣言スコープの既定値を確認 |
| [`memory_address_windows`](../generators/memory_address_windows.py) | 21 | 48 | 二進・十六進メモリファイルの明示アドレス、コメント、桁区切り、昇順・降順の読み込み、範囲外アドレスでの中断を確認 |
| [`memory_file_boundaries`](../generators/memory_file_boundaries.py) | 21 | 138 | 255/256/257・511/512/513ビットの型付きメモリファイル138本。既存の作成・参照処理を23通りの固定構成で再利用し、通常語・enum、bit/logic、2進・16進、既知値・X/Z、明示した書出し・読込み範囲と逆順の読込み、未更新領域を確認。独立した正規入力と、本文がスラッシュで始まる合法なブロックコメントを扱う拡張専用のアドレス検査を使い、元の有限モデルと生成入力は維持。 |
| [`nba_boundaries`](../generators/nba_boundaries.py) | 10 | 192 | 63/64/65・127/128/129・255/256/257・511/512/513ビットの静的代入先のNBA192本。語全体・境界をまたぐ部分選択・順序のある重なり・固定配列を、bit/logicと即時・代入内遅延で確認。保存した入力、変更した実行時添字、変換済みのブロッキング対照、Activeと次の時刻の観測から、競合する書込みなしで予約と未更新領域を検査。 |
| [`negative_power_controls`](../generators/negative_power_controls.py) | 11 | 16 | 保存したランダム探索から切り出した、整数の負乗の対照16本。底がゼロ・一・符号付きマイナス一・符号なし三、独立した符号付き3/8/32/65ビットの指数、下限と隣の値を確認。実行時引数を底と指数の最下位ビットへ与え、未知値を要するゼロの4本と既知値だけの12本を分離。自然幅・直接・保存後の値と2値変換を観測し、文脈の区別を広く検査したとは主張しない。 |
| [`nested_tag_patterns`](../generators/nested_tag_patterns.py) | 12 | 64 | タグ付き共用体と構造体のパターン照合を64件で確認。パックとアンパック、名前付きと位置指定、4種類のペイロード幅を組み合わせる |
| [`nonansi_port_slices`](../generators/nonansi_port_slices.py) | 23 | 80 | 4種類のネット幅、宣言方向の昇順・降順、入力と出力、5種類のポート形式を組み合わせた80件。離れた範囲の連結、位置による接続、単一範囲の対照を2つの入力値で照合する。 |
| [`packed_lanes`](../generators/packed_lanes.py) | 7 | 192 | 32/33・64/65・128/129ビットの2次元パック要素192本。外側・内側の両向き、内側の非ゼロ・0始まりの対照、可変ビット書込み、重なる範囲コピー、全体と要素・部分の符号、要素境界での切詰め、無効・未知の添字と回復を、全体と隣接要素の値で確認。 |
| [`packed_read_controls`](../generators/packed_read_controls.py) | 7 | 96 | 256/512ビット前後の6つの幅、パック配列2次元それぞれの昇順／降順、内側のゼロ／非ゼロの起点、行／ビットを分けた読取り専用の対照96本。3行全てをリテラル／実行時の配列座標と、別に計算した平坦なベクトルの座標で観測する。値と実行時の添字は引数に依存し、全ての読み取りの前後で平坦／配列の全値を表示する。初期化後の要素書込みは行わず、従来の座標参照のヘルパーとケースは不変とする。 |
| [`pattern_lvalue_routes`](../generators/pattern_lvalue_routes.py) | 10 | 144 | 左辺の代入パターン144件。位置による対応、選択した代入先、連結したメンバー、X/Zを確認 |
| [`power_boundaries`](../generators/power_boundaries.py) | 11 | 72 | 63/64/65・127/128/129・255/256/257ビットの実行時整数べき乗72本。底の符号の有無、正と負の指数、65ビット指数全体の境界、明示した未知値を確認。直接の倍幅結果、狭い値からの保存、最後の2値変換を区別し、他のX/Zを保つ最下位ビットに実行時の依存を与える。 |
| [`primitive_array_bounds`](../generators/primitive_array_bounds.py) | 28 | 61 | ゲート配列の端子幅が不正な56本と、負・降順・非ゼロ・単一要素の範囲およびスカラ共有を確認する合法5本 |
| [`primitive_array_identity`](../generators/primitive_array_identity.py) | 28 | 15 | gate・switch・UDP配列をVPIで直接観測する15本。宣言範囲、実要素数と添字、親配列・添字検索の同一性、端子値、単独primitiveの対照 |
| [`queue_slice_composition`](../generators/queue_slice_composition.py) | 7 | 48 | 4種類のキュー長、実行時に評価する6種類の境界、2種類の代入先を組み合わせた48本。スライスのコピー、同じキューへの連結代入、その後の追加、保存コピーの保持を照合する。 |
| [`queue_survivor_refs`](../generators/queue_survivor_refs.py) | 7 | 72 | 挿入・削除・先頭の取り出しで位置が変わるキュー要素の参照を72件で確認。上限付きキューとX/Z値も含む |
| [`real_bit_roundtrip`](../generators/real_bit_roundtrip.py) | 20 | 128 | real・shortrealのビット変換128件。符号付きゼロ、非正規数と正規数の境界、定数評価と実行時評価を確認 |
| [`real_rounding_contexts`](../generators/real_rounding_contexts.py) | 6 | 48 | 6種類の大きさと正負の両方で、正確に表現できる4分の1刻みの実数を試す48件。定数キャスト、手続き代入、引数変換、ノンブロッキング代入を比較し、結果を表現できる範囲では切り捨ても照合する。 |
| [`repeat_assignment_capture`](../generators/repeat_assignment_capture.py) | 9 | 160 | 代入内イベント繰り返し160件。回数と代入先の評価時点、名前付きイベントとエッジ、固定配列とパック型の代入先を確認 |
| [`runtime_array_reductions`](../generators/runtime_array_reductions.py) | 7 | 108 | 固定配列・動的配列・キューの縮約108件。型変換による幅の拡張・縮小、符号、X/Zを確認 |
| [`scan_failure_cursor`](../generators/scan_failure_cursor.py) | 21 | 64 | 幅を指定した代入抑制、リテラル不一致、次に読み取るバイトを確認する書式付き入力64件 |
| [`scheduling`](../generators/scheduling.py) | 4 | 325 | 既存の8ビットの書き込みを、書き込み元・待機中の別プロセス・strobe・monitorから指定の時刻とイベント領域で観測する。既存の生成テストと期待値は変更しない。 |
| [`select_signed_context`](../generators/select_signed_context.py) | 11 | 112 | 添字付き部分選択112件。明示的な符号拡張、2状態の代入先への変換、ゼロとの比較を確認 |
| [`select_value_events`](../generators/select_value_events.py) | 9 | 120 | 選択範囲の値変化イベント120件。負またはゼロ始まりの配列要素・パック部分選択・フィールドへのブロッキング代入、NBA、遅延付きNBAを確認 |
| [`selected_incdec`](../generators/selected_incdec.py) | 11 | 224 | 前置・後置の加減算224件。式の結果、選択した書き込み先、隣接値、添字の評価回数を確認 |
| [`soft_union_overlay`](../generators/soft_union_overlay.py) | 7 | 96 | soft packed共用体96件。logic・bit・構造体フィールドの重なり、外側の構造体、ブロッキング代入とNBAを確認 |
| [`sparse_file_writes`](../generators/sparse_file_writes.py) | 21 | 24 | 3種類のシーク起点、4種類の間隔、空または初期データ付きのファイルを組み合わせた24本。書き込み前後のファイルサイズ、先頭データの保持、間隔がゼロで埋まること、追加したバイトを確認する。 |
| [`stream_boundaries`](../generators/stream_boundaries.py) | 11 | 96 | 63/64/65・127/128/129ビットと両方向のストリーミング96本。右側のゼロ埋めと通常の符号拡張、フィールドをまたぐ逆置換と上位ビットの消費、型・省略時の区画幅、入れ子の式、パック構造体のX/Z、降順の固定配列と明示した要素列の対照を確認。 |
| [`stream_window_layouts`](../generators/stream_window_layouts.py) | 11 | 96 | 4種類の要素幅、4種類の配列、実行時の4種類の範囲指定と個別要素を列挙した2種類の対照を組み合わせた96件。両方向のパック、独立に求めたビット列からの逆変換、選択範囲外の要素の保持を照合する。 |
| [`strength`](../generators/strength.py) | 28 | 135 | 異なる強度と値を持つ二つのドライバ。wire・tri・wand・triand・wor・trior・tri0・tri1とbufifゲートを通し、`%v`で表示 |
| [`string_argument_updates`](../generators/string_argument_updates.py) | 13 | 48 | 4種類の引数方向、3種類の文字列格納先、4種類のメソッドまたは添字による更新を組み合わせた48本。呼出し中に見える更新、復帰時のコピー、保存した値と隣接要素の保持を確認する。 |
| [`string_character_windows`](../generators/string_character_windows.py) | 6 | 64 | 文字列の読み書きと部分文字列を64件で確認。空文字列、ゼロバイトの代入、範囲内外の添字を組み合わせる |
| [`string_lexical_order`](../generators/string_lexical_order.py) | 6 | 144 | 文字列の辞書順比較144件。共通接頭辞、空文字列、上位ビットを含むバイト、ASCIIの大文字小文字を確認 |
| [`unpacked_concat_aliases`](../generators/unpacked_concat_aliases.py) | 10 | 252 | アンパック配列の連結252件。代入先と重なるスライス、空の動的配列、2状態と4状態の要素を組み合わせる |
| [`unpacked_slice_updates`](../generators/unpacked_slice_updates.py) | 10 | 72 | 固定アンパック配列の重複スライス代入72件。添字の方向、要素幅、入れ子の行、代入のタイミングを組み合わせて確認 |
| [`vpi_callback_vectors`](../generators/vpi_callback_vectors.py) | 38 | 84 | VPIのベクターコールバック84件。ネットと変数、4状態値、異なる形式や幅の値をコールバック内で取得した場合の保持を確認 |
| [`wide_array_shapes`](../generators/wide_array_shapes.py) | 20 | 60 | 255/256/257・511/512/513ビットの配列形状60本で、従来のarray_shape_queriesの10形式をそのまま使う。宣言したパック／混在／入れ子のtypedef／単一要素／定数の形状・範囲外の次元・動的配列とキューの生成／変更／削除と要素の対照を扱い、実行時のbitsは別に検証する。固定の問い合わせは型を調べ、未初期化データを読まない。任意の要素内容や次元数の網羅とはしない。 |
| [`wide_bitvector_queries`](../generators/wide_bitvector_queries.py) | 20 | 48 | 255/256/257・511/512/513ビットの問い合わせ48本で、従来のbitvector_queriesの8形式をそのまま使う。既知値と4値の個数・連続したビット書き込み・onehotと未知値の判定・関数と構造体の全体・重複した広い制御引数・定数の問い合わせで決まる型の幅を扱う。戻り値の幅も別に表示し、過去の処理と入力は変えず、全引数を網羅したとはしない。 |
| [`wide_cast_boundaries`](../generators/wide_cast_boundaries.py) | 6 | 180 | 255/256/257・511/512/513ビットの明示的な型変換180本、各幅30通りを固定。幅・符号・型付きbit/logicへの変換と、符号付きの一の加算・最終格納の順序を確認。実行時引数で既知の入力ビットをゼロから一に戻し、入力・途中・最終の全ビットと幅を表示する。元の有限モデルの行・要求対応は変えず、選んだ組合せで全ての文脈を証明したとはしない。 |
| [`wide_constant_calls`](../generators/wide_constant_calls.py) | 13 | 36 | 255/256/257・511/512/513ビットの既知値36本。module・package・staticなclassの関数と符号あり／なしの戻り値を扱う。合法な定数呼出しはリテラル・parameterの実引数を維持し、実行時引数が変数の実引数を作る。入力のコピーを変更する直接の関数と、定数／実行時のラッパーで、全ビット・符号付き十進数・宣言された戻り値の幅を観測する。従来のヘルパーとケースは不変で、入力以外の仮引数を持つ定数呼出し・任意の再帰・4値は範囲外とする。 |
| [`wide_force_boundaries`](../generators/wide_force_boundaries.py) | 10 | 108 | 255/256/257・511/512/513ビットのforce/releaseの108本で、各幅18構成を固定。変数・継続代入・手続き的な継続代入・ネット・ガード付きネット部分・wired-orの6種類を、定数・追従する信号・X/Zの強制とドライバ変更で確認。問合せだけでなく全ビットも表示し、ネット部分の両端に2ビットずつガードを残す。従来の有限の行・要求対応は変えず、強度・ユーザー定義ネット・forceの重なりは範囲外とする。 |
| [`wide_format_fields`](../generators/wide_format_fields.py) | 21 | 72 | 255/256/257・511/512/513ビットの既知値72本で、符号2種類・2進／16進／10進・最小幅3またはW+2を扱う。従来の数値の往復の作成処理をそのまま使い、埋め・拡張・正確な文字列と長さを、読み取った値・個数・元の入力の保持とは別に検証する。ファイル・浮動小数点・4値は範囲外とする。 |
| [`wide_format_roundtrips`](../generators/wide_format_roundtrips.py) | 21 | 36 | 255/256/257・511/512/513ビットの既知値36本で、符号あり／なしの2進・16進・10進の書式化と読み取りを扱う。実行時に依存する4つの値を、入力全体・最小幅の文字列と長さ・読み取った全値・変換個数・変更されない元の入力として観測する。小文字化は16進だけに適用する。従来の作成処理と期待値は不変で、任意の書式・4値・ファイル入出力は範囲外とする。 |
| [`wide_paths`](../generators/wide_paths.py) | 6, 7, 11, 13 | 91 | 63・64・65・127・128・129・200・255・256・257・511・512・513ビット、2値・4値、64ビットより上のx/z、符号の有無。広い・狭い・2値の代入先、パック配列の部分選択・スライスと書き込み、連結・反復連結、幅を超えるシフト、比較、x条件の`?:`、`$bits`、関数結果、タスク入力、output・ref引数。`%h`・`%b`・`%0d`で表示 |
| [`wide_runtime_aliases`](../generators/wide_runtime_aliases.py) | 13 | 36 | 255/256/257・511/512/513ビットの既知値36本で、output/inout/refと符号あり／なしを扱う。別のrefが同じ自動変数を参照し、復帰前に値を読むことで、refの即時の更新と復帰時のコピーを区別する。inputの対照は呼出し元を維持し、4語のpackedな戻り値・十進数・呼出し元の値・幅を全て観測する。採用する版は合法な識別子を使い、定数呼出しと入力以外の定数仮引数は含めない。 |
| [`wide_scan`](../generators/wide_scan.py) | 21 | 180 | 32/33・64/65・128/129・255/256/257ビットの数値文字列180本。10進・2進・16進・8進の読取り、整形、往復、入力フィールド幅の上限、失敗時の値の保持を確認。putcと同等の添字代入の対照で実行時の依存を与え、符号の有無と2値への変換を観測し、入力文字列は処理系の整形とは別に用意。 |
| [`wide_shift_boundaries`](../generators/wide_shift_boundaries.py) | 11 | 192 | 255/256/257・511/512/513ビットの192本、各幅32通りを固定。4種類のシフトで0/1/W-1/W/W+1/X/Zのシフト量と符号・格納先の文脈・bit/logic変換を確認。実行時の+nonce=1で既知の中央入力ビットをゼロから一へ戻し、入力・結果の全体と自然幅・シフト量の幅・格納先の幅を表示。既存の位置による参照処理と有限モデルの行・要求対応は変えず、全ての相互作用の網羅は主張しない。 |
| [`wide_value_boundaries`](../generators/wide_value_boundaries.py) | 11 | 312 | 255/256/257・511/512/513ビットの312本。各幅で条件演算32通りと比較20通りを固定し、共同の符号、格納先の幅・状態型、X/Zの分岐マージ、全10比較演算子、入力・出力全体を既存の規格モデルで確認。有限モデルの行と要求対応は変えず、最終結果が偶然既知でも4値の指定を維持する。 |
| [`width_sign`](../generators/width_sign.py) | 11 | 144 | 63〜1000ビットの符号付き・符号なしのオペランドと代入先。11.6〜11.8が結果の幅と符号を決める演算子 |
| [`xz_propagation`](../generators/xz_propagation.py) | 11 | 158 | 11.4でx/zの規則が定まる各演算子について、x/zを含むオペランド |

```sh
python3 tools/generator_catalog.py --update
python3 tools/generator_catalog.py --check
```

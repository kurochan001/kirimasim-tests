# 規格違反テストの拒否理由と対照（2026年12月30日）

[English](verilator-rejection-review-20261230.md) / [履歴](history.ja.md#2026-12-30) / [要求集計](behavior-coverage-summary.md)

Verilator 5.054 で、規格違反のある25本を指定行で拒否する理由を確認しました。違反を取り除いた対照25本はすべてビルドできました。新たに24本の `:oracle:` にこの版を登録しました。第19章の `matches -1` のテストは登録済みで、`matches 0` と同じ回で実行しました。

[シード1](../coverage/results/rejection-review-20261230-verilator5.054-seed1.json) と [シード73](../coverage/results/rejection-review-20261230-verilator5.054-seed73.json) は、それぞれ25本すべてが一致しました。新たに確認できた要求は重複を除いて26件です。構造体と共用体のパックド次元については、2本を合わせて§6.8の1件、各テストで§7.2の1件ずつを確認しました。実数の遷移ビンのテストは第19章の2件に対応します。`matches` の正数条件は2本そろって1件です。

## 対照の作り方

リンクは元のテストの診断行を指します。右の2列は対照用のコピーに加える変更です。コード中の該当箇所だけを書き換えます。拒否を期待するヘッダーは残し、対照の成否はコンパイラの終了状態で判断します。

| テストと診断行 | 違反のある箇所 | 対照での置換後 |
| --- | --- | --- |
| [`ch7/test_illegal_union_packed_dimension_without_qualifier` L31](../tests/ch7/test_illegal_union_packed_dimension_without_qualifier.sv#L31) | `union { bit` | `union packed { bit` |
| [`ch7/test_illegal_unpacked_struct_packed_dimension` L30](../tests/ch7/test_illegal_unpacked_struct_packed_dimension.sv#L30) | `struct { bit` | `struct packed { bit` |
| [`ch8/test_illegal_inherited_nonvirtual_method_for_interface` L42](../tests/ch8/test_illegal_inherited_nonvirtual_method_for_interface.sv#L42) | `bad_c extends plain_base_c` | `bad_c extends virt_base_c` |
| [`ch11/test_illegal_conditional_operands_not_equivalent` L39](../tests/ch11/test_illegal_conditional_operands_not_equivalent.sv#L39) | `sel ? ia : ba` | `sel ? ia : ib` |
| [`ch11/test_illegal_inside_unpacked_array_operand` L30](../tests/ch11/test_illegal_inside_unpacked_array_operand.sv#L30) | `r3 = arr inside` | `r3 = arr[0] inside` |
| [`ch16/test_illegal_always_bounds_reversed` L22](../tests/ch16/test_illegal_always_bounds_reversed.sv#L22) | `always[3:1] a` | `always[1:3] a` |
| [`ch16/test_illegal_assertion_expression_unpacked_array` L28](../tests/ch16/test_illegal_assertion_expression_unpacked_array.sv#L28) | `@(posedge clk) arr);` | `@(posedge clk) arr[0]);` |
| [`ch16/test_illegal_past_count_variable` L22](../tests/ch16/test_illegal_past_count_variable.sv#L22) | `$past(a, n)` | `$past(a, 2)` |
| [`ch16/test_illegal_property_flattened_delay_variable` L32](../tests/ch16/test_illegal_property_flattened_delay_variable.sv#L32) | `p_dly(k)` | `p_dly(2)` |
| [`ch16/test_illegal_repetition_upper_bound_variable` L23](../tests/ch16/test_illegal_repetition_upper_bound_variable.sv#L23) | `a[*1:n]` | `a[*1:2]` |
| [`ch18/test_illegal_constraint_foreach_dimensions` L27](../tests/ch18/test_illegal_constraint_foreach_dimensions.sv#L27) | `foreach (a[i, j, k]) a[i] == j` | `foreach (a[i, j]) a[i] == j` |
| [`ch18/test_illegal_constraint_increment` L20](../tests/ch18/test_illegal_constraint_increment.sv#L20) | `x++ == 3` | `x + 1 == 3` |
| [`ch18/test_illegal_randc_real` L21](../tests/ch18/test_illegal_randc_real.sv#L21) | `randc real r` | `rand real r` |
| [`ch19/test_illegal_cg_matches_negative` L35](../tests/ch19/test_illegal_cg_matches_negative.sv#L35) | `matches -1;` | `matches 2;` |
| [`ch19/test_illegal_cg_matches_zero` L28](../tests/ch19/test_illegal_cg_matches_zero.sv#L28) | `matches 0;` | `matches 1;` |
| [`ch19/test_illegal_cg_real_bins_with` L26](../tests/ch19/test_illegal_cg_real_bins_with.sv#L26) | `with (item > 0.5)` | 削除 |
| [`ch19/test_illegal_cg_real_no_bins` L25](../tests/ch19/test_illegal_cg_real_no_bins.sv#L25) | `coverpoint r;` | `coverpoint r { bins b = {[0.0:1.0]}; }` |
| [`ch19/test_illegal_cg_real_transition_domain` L36](../tests/ch19/test_illegal_cg_real_transition_domain.sv#L36) | `bins t = (1.0 => 2.0);` | `bins t = {[1.0:2.0]};` |
| [`ch19/test_illegal_cg_self_cross_other` L30](../tests/ch19/test_illegal_cg_self_cross_other.sv#L30) | `bins bad = X1` | `bins bad = X2` |
| [`ch19/test_illegal_cg_self_point_range` L30](../tests/ch19/test_illegal_cg_self_point_range.sv#L30) | `bins bad[] = pa` | `bins bad[] = pb` |
| [`ch19/test_illegal_cg_type_option_formal` L26](../tests/ch19/test_illegal_cg_type_option_formal.sv#L26) | `type_option.weight = w;` | `type_option.weight = 1;` |
| [`ch19/test_illegal_embedded_covergroup_new_outside_constructor` L33](../tests/ch19/test_illegal_embedded_covergroup_new_outside_constructor.sv#L33) | `cg = new;` (`reset` 内) | `;` |
| [`ch21/test_illegal_readmem_assoc_string_index` L20](../tests/ch21/test_illegal_readmem_assoc_string_index.sv#L20) | `m[string]` | `m[int]` |
| [`ch21/test_illegal_writemem_assoc_string_index` L22](../tests/ch21/test_illegal_writemem_assoc_string_index.sv#L22) | `m[string]`<br>`m["a"] = 1` | `m[int]`<br>`m[1] = 1` |
| [`ch26/test_illegal_std_package_declaration` L18](../tests/ch26/test_illegal_std_package_declaration.sv#L18) | `package std;` | `package my_std;` |

## 再検証

原本と対照を同じファイル名で、別々の空のディレクトリに置きます。各ディレクトリに入って、次のコマンドを実行します。

```sh
verilator --binary --timing --coverage-user -Wno-fatal -Wno-lint -Wno-style \
  --x-assign unique --x-initial unique -Mdir obj --prefix Vt test_illegal_*.sv
```

原本では `:expected_stderr_regex:` の位置と `:should_fail_because:` の理由を両方確かめます。たとえば [シーケンスの反復回数](../tests/ch16/test_illegal_sequence_untyped_repetition_actual_variable.sv) は、`s_r(b, n)` を定数を渡す `s_r(b, C)` に変えても拒否されました。このテストと対になる遅延のテストは今回の登録から外しました。

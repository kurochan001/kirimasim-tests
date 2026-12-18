# DPI の import 関数の呼び出し元を停止する disable

[English](dpi-function-disable-interpretation.en.md)

<a id="imported-function-disable"></a>

## 一つの状況に二つの条文

IEEE 1800-2023 の35.9は、import したタスクと関数が disable されたときの手順を定めています。disable が import したサブルーチンまたはその親を対象にすると、export したサブルーチンの呼び出しから戻った直後に、import 側は無効状態に入ります。import 関数は戻る前に `svAckDisabledState()` を呼ぶ必要があり、呼ばなければシミュレータは致命的エラーを報告しなければなりません。

import 関数が呼べるのは export した関数だけで（35.8）、関数は待つことができません。したがって、import 関数の呼び出し元に届く disable は、export した関数の中で実行されることになります。一方、9.6.2は、関数内の disable 文がその関数を呼び出したブロックやタスクを停止する場合の動作を未定義としています。

- 読み方aでは、35.9を import 関数に固有の規則とみなします。export した関数が呼び出し元のブロックを停止すると、`svIsDisabledState()` は1になり、確認の呼び出しが必要で、省けば致命的エラーです。
- 読み方bでは、9.6.2をそのまま適用します。35.9の手順が始まる前に disable 自体が未定義なので、シミュレータは disable 文の位置でエラーを報告しても構いません。

## テスト

[`test_dpi_import_function_acknowledges_disable`](../tests/ch35/test_dpi_import_function_acknowledges_disable.sv) と [`test_dpi_import_function_rejects_omitted_acknowledgement`](../tests/ch35/test_dpi_import_function_rejects_omitted_acknowledgement.sv) は読み方aに従います。テストは変更せず、どちらも[読み方が割れるテストの台帳](interpretation-splits.md)に載せます。この二つのテストの不一致だけでは、シミュレータの不具合とは判断できません。

DPI を使わない場合の9.6.2の同じ点は `SV2023-9.6.2-EXTRACT-FUNCTION-DISABLE-CALLER-UNDEFINED` で、その[テスト](../tests/ch9/test_function_disable_caller_observation.sv)は未定義の操作の結果を比較しません。

## 観測

kirimasim `9559fb63b20e` は読み方bに従います。どちらのテストも、disable 文の位置で `disable in a function of a block or task outside the function` と報告し、終了コード2で終わります。kirimasim のスケジューラ仕様は、このエラーの理由に9.6.2を挙げています。

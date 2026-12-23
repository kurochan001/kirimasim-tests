<a id="ieee-1800-2023-第34章保護エンベロープ215-要求の境界監査"></a>

# Boundary audit of the 215 requirements of IEEE 1800-2023 Clause 34 (protected envelopes)

[English](protected-envelope-boundary.en.md) / [日本語](protected-envelope-boundary.md)

> This is the audit record of the 215 requirements before the denominator review. The review merged one duplicate row; since then
> Clause 34 has had 214 requirements: 5 mapped and 209 unmapped. For the current values,
> see the [generated summary](behavior-coverage-summary.en.md).

- Date of the audit: 2026-10-28
- Scope: the 215 requirements in `coverage/behaviors.json` whose clause begins with `34` and that have neither `checks` nor `check_groups`. The text of behavior is authoritative. By `kind`, they are 205 normal, 9 error and 1 boundary.
- Tools: Icarus Verilog 13.0 and Verilator 5.052 (2026-09-05)
- Tests added: four `tests/ch34/test_34_extra_*.sv`, four `.expected` and one `tests/ch34/ch34_include/lexical_env.svh`. No existing test was changed.
- Evidence files: [`protected-envelope-boundary/`](protected-envelope-boundary/) contains the classification and reason for each requirement (`ch34-boundary.json`, "the JSON" below), the probe script (`probe.sh`) and its raw output (`probe-log.txt`).
- The text of the standard was read and cited from a local IEEE 1800-2023 PDF with `pdftotext -layout` (the text is not distributed). All citations below come from the corresponding clauses under Clause 34.

<a id="1-結果"></a>

## 1. Results

|Classification|Requirements|Test files|
|---|---:|---:|
|Tested (new)| 5 | 4 |
| not_testable | 210 | – |
|Total| 215 | 4 |

- The 5 tested requirements are 4 normal and 1 boundary (`SV2023-34.2-EXTRACT-DECRYPTION-ENVELOPE`, the only boundary requirement in Clause 34). The 210 not_testable requirements are 201 normal and 9 error.
- Icarus 13.0: `2/2 tests match; 2 known differences not counted` (the two tests for Verilator only are known, because their payload is a syntax error in Icarus).
- Verilator 5.052: `4/4 tests match` (`python3 tools/run_verilator.py --all -j 4 ... tests/ch34/*.sv`).
- `python3 tools/lint_metadata.py tests/ch34/*.sv` → `4 tests checked: 0 new problems, 0 known, 0 gone` (exit 0).

**Conclusion**: neither tool performs the "decryption" of IEEE Clause 34. Icarus ignores every `` `pragma protect ``, and Verilator only skips the base64 body of `data_block`/`key_block`. For most of the 215 requirements, the observations that the standard defines (replacement by cleartext, key selection, digest comparison, license decisions, errors) therefore cannot occur at all. Even the 5 tested requirements only show that the syntax is accepted and that a region is excluded from parsing. **They do not claim that protection worked.**

<a id="2-方法"></a>

## 2. Method

1. Extracted the 215 entries of Clause 34 with empty checks/check_groups from `coverage/behaviors.json` (the count was confirmed with `python3 -c`).
2. Read Clause 34 of the standard (34.1–34.5.32) and classified whether each behavior concerns the syntax of the input, the encrypted output, the input for decryption or an error.
3. Wrote minimal `.sv` files in a working directory and compiled, linted and ran them with both tools. The script that reproduces this is `protected-envelope-boundary/probe.sh` (it also generates the input `.sv`), and its raw output is `protected-envelope-boundary/probe-log.txt` (P0–P20). "P4" and the like in the text are section numbers of this log; `probes` in the JSON has a one-line summary of each.
4. A behavior counts as "observed" only if **output or a diagnostic specific to that rule appeared**. Nothing was made into a test merely because it compiles or because it "passes as a result of being ignored".
5. Assigned each of the 215 requirements either to the 5 tested or to the 210 not_testable (`not_testable` in the JSON gives the 210 reasons).

<a id="3-実測-2-つのツールは何をするか"></a>

## 3. Measurements: what the two tools do

### 3.1 Icarus Verilog 13.0

|Fact|Measurement|
|---|---|
|There is no option for protect or decrypt|`iverilog -h` and `vvp -h` list nothing related to protect (P0)|
|Every `` `pragma protect `` line is ignored|Even an unknown keyword compiles without a diagnostic (P1)|
|Plain text in the envelope is compiled as ordinary source|A `module` inside `begin_protected` runs and prints `SECRET RAN` (P3). `$display("inside")` in an `initial` also runs (P17)|
|A base64 body is read as "source"|`syntax error` on the line after `data_block` (P4), also through an include (P13)|
|Unmatched delimiters are not diagnosed|An isolated `end_protected` and an unclosed `begin_protected` both succeed (P12)|
|Eight levels of nesting also "succeed"|The contents are not interpreted, so this is not evidence of support for nesting (P11)|
|The old forms `` `protected `` / `` `endprotected `` do not exist either|Warning about an undefined macro and a syntax error (P18)|

To Icarus, `` `pragma `` is "a pragma line I do not know", and it parses none of the syntax of Clause 34. A Clause 34 test that passes in Icarus therefore shows only that **the line happens to be text that may correctly be ignored**.

### 3.2 Verilator 5.052

|Fact|Measurement|
|---|---|
|Only some protect keywords are tokenized|Accepts 12 of the 32 words of Table 34-1 and the nonstandard `version`, and rejects 20 words with ``Unknown '`pragma protect' error`` (P19)|
|`begin_protected`/`end_protected` are accepted|An empty pair exits with 0 (P2)|
|Plain text in the envelope is not excluded, however|A `$display` between `begin_protected` and `end_protected` runs (P17). A `module` is compiled as usual too (P3)|
|Only the base64 body of `data_block`/`key_block` is skipped|Consumes the declared number of `bytes` with the warning ``A '`pragma protected data_block' encrypted section was detected and will be skipped.`` (P4)|
|The body starts on the next line|base64 on the same line as `data_block` gives ``Unknown '`pragma protect' error`` (P16)|
|`encoding` supports only base64|`uuencode`, `quoted-printable` and `raw` give `Unsupported: only BASE64 is recognized` (P7). A `line_length` that is not a multiple of 4 is an error (P8)|
|The `bytes` of one `encoding` are shared by all blocks|`key_block` and `data_block` in one envelope fail with `BASE64 encoding (too short)` / `length mismatch` (P6). An `encoding` for each block is rejected with ``Multiple '`pragma protected encoding sections'`` (P20). A real envelope with a key block cannot be accepted|
|Nothing is decrypted|`--protect-key` does not change how an IEEE envelope is handled; the same skip warning appears (P14). A module placed in `data_block` gives `Cannot find file containing module` (P15)|
|There's no old form `` `protected ``.| `Define or directive not defined` (P18) |

The "skip" of Verilator is a **deletion**, not a decryption. The contents of `data_block` do not reach the parser, but they do not become cleartext again either. Neither the "conversion to cleartext" of 34.2 nor the "decryption" of 34.3 can therefore be observed.

<a id="33-表-34-1-のキーワード認識p19"></a>

### 3.3 Recognition of the keywords of Table 34-1 (P19)

Verilator 5.052 accepts (13):

```
end  begin_protected  end_protected  version  encrypt_agent
encrypt_agent_info  encoding  data_method  key_keyowner  key_method
key_keyname  data_block  key_block
```

Rejected with ``Unknown '`pragma protect' error`` (20):

```
begin  author  author_info  data_keyowner  data_keyname  data_public_key
data_decrypt_key  digest_keyowner  digest_key_method  digest_keyname
digest_public_key  digest_decrypt_key  digest_method  digest_block
key_public_key  decrypt_license  runtime_license  comment  reset  viewport
```

Icarus ignores all 32 words as an "unknown pragma" (this is neither acceptance nor rejection). This asymmetry is what mostly decides whether a test for Clause 34 can be written.

<a id="34-観測できた事実とできなかったこと"></a>

### 3.4 What could and could not be observed

1. The **bare spellings** `begin_protected` and `end_protected` are accepted; with an argument, Verilator rejects them (P2, P19).
2. Both tools accept eight levels of nested delimiters (P11).
3. Verilator uses the `bytes` of `encoding` to consume exactly the body of data_block, **starting on the next line**, and keeps it out of parsing (P4, P16).
4. Verilator carries the state of the envelope and the number of remaining base64 bytes across an include boundary (P13).
5. Nothing else can be observed: not decryption, key selection, digests, licenses, visibility or errors.

<a id="4-カテゴリ別の境界"></a>

## 4. Boundaries by category

The counts are a partition of the 215 requirements. `kind` is the value in behaviors.json.

|Category|Count|Of these, tested|Main blocker|
|---|---:|---:|---|
|Directive syntax| 43 | 2 |The values and defaults of keywords cannot be read; 20 keywords are not implemented|
|Envelope structure| 24 | 2 |No decryptor, so neither replacement by cleartext nor a check of the delimiters occurs|
| key block | 26 | 0 |No key store. key_block + data_block fails in Verilator too|
| digest | 38 | 0 |Verilator rejects every digest_*; Icarus ignores them|
|Encryption/encoding| 51 | 1 |No encryptor or decryptor. Nothing but base64 is supported|
|Visibility| 17 | 0 |There is no encrypted output|
|Error| 9 | 0 |The error conditions cannot be reached. The standard does not define a message|
|Implementation-defined| 7 | 0 |The standard leaves this to the implementation|
|Total| 215 | 5 ||

<a id="41-directive構文43-件テスト化-2"></a>

### 4.1 Directive syntax (43 items, 2 tested)

Scope: 32 keyword definitions and 1 default value in 34.4, 4 bare spellings in 34.5.1.1–4.1, 4 grammar requirements in 34.5.28.1/29.1/31.1/32.1 and 2 reset requirements in 34.5.31.2 (the lexical region/scope/self-containment of 34.4 belong to the envelope category).

- Observed: which spellings are accepted and which are rejected (P19). `begin_protected` is rejected with an argument and passes when bare (P2). Verilator does not read `author`, `data_keyname`, `digest_*`, `reset`, `viewport` and similar keywords.
- Not observable: the **values** that keywords carry, their defaults, and restoring them with reset. Neither tool keeps the state of keywords, and there is no encrypted output or decryption. Icarus ignores every line.
- Standard: 34.4 “The scope of protect pragma directives is completely lexical …” “In protected envelopes where a specific pragma keyword is absent, the SystemVerilog tool shall use the default value.”
- The 2 tested: 34.5.3.1 / 34.5.4.1 (bare delimiters). Representative not_testable requirements: `SV2023-34.4-EXTRACT-KEYWORD-AUTHOR`, `SV2023-34.4-EXTRACT-PROTECT-DEFAULTS` and `SV2023-34.5.31.2-EXTRACT-RESET-PROTECT`.

<a id="42-envelope構造24-件テスト化-2"></a>

### 4.2 Envelope structure (24 items, 2 tested)

Scope: 5 requirements in 34.2, 2 in 34.3, 2 in 34.3.1, 1 in 34.3.2, the 3 on lexical region/scope/self-containment in 34.4, and 11 in 34.5.1.2/2.2/3.2/4.2.

- Observed: acceptance of the delimiters (P2), eight levels of nesting (P11), state across an include (P13), and that unmatched delimiters are not diagnosed (P12).
- Not observable: "replace the decryption envelope with cleartext" of 34.3; "replace it with the decrypted text of data_block, then expand macros and decrypt nested envelopes" of 34.3.2; "put everything between begin and end into data_block" of 34.5.1.2; and encrypting an encrypted input again. All of these need an encryptor or a decryptor.
- Standard: 34.2 “Protected envelopes specify a region of text that shall be transformed prior to analysis by the source language processor.” 34.3 “Tools that process SystemVerilog source code shall perform envelope decryption for all decryption envelopes contained in the source text, where the proper key is supplied by the user.”
- The 2 tested: 34.2 (lower limit of 8 nesting levels) and 34.4 (lexical scope). The test of 34.2 can use only **empty pairs**. The case that matters in the standard, "encrypted data contains another envelope", can be constructed only with decryption. The `limitation` of the test says so.
- "Source text that is not contained in an encryption envelope shall not be modified" (34.3.1) seems observable, because both tools compile the text outside as it is. But the text inside is also left as it is, and a tool without any protection gives the same result. This does not show that the rule is implemented, so it was not made into a test (the reason is under `SV2023-34.3.1-EXTRACT-OUTSIDE-ENCRYPTION-PRESERVED` in the JSON).

<a id="43-key-block26-件テスト化-0"></a>

### 4.3 Key block (26 items, 0 tested)

Scope: 6 requirements in 34.5.14, 19 in 34.5.23–27 and the session key in 34.3.1.

- Observed: `key_block` is read as the start of a base64 body. But Verilator has only one `bytes` counter for each `encoding`, so `key_block` and `data_block` in the same envelope fail (P6).
- Not observable: key selection (key_keyowner + key_keyname / key_public_key), decrypting and expanding key_block, storing data_decrypt_key, the digital signature format, and uniqueness for each owner. There is no key store.
- Standard: 34.5.27.2 “Decode key_block then decrypt and parse its text for data_block keys …”
- Representative: `SV2023-34.5.27.2-EXTRACT-KEY-BLOCK-DECRYPT`, `SV2023-34.5.25.2-EXTRACT-KEY-NAME-DECRYPT-TEXT`.
- That Verilator cannot handle `key_block` and `data_block` together is an observed deviation from the standard. The standard does not say "make this an error", though, so it is only recorded in P6 and not made into a should_fail test.

<a id="44-digest38-件テスト化-0"></a>

### 4.4 Digest (38 items, 0 tested)

Scope: the 38 requirements in 34.5.16–22.

- Observed: nothing. `digest_block`, `digest_method`, `digest_keyowner`, `digest_key_method`, `digest_keyname`, `digest_public_key` and `digest_decrypt_key` are all unknown to Verilator (P9, P19), and Icarus ignores them.
- Not observable: generating and encrypting a digest, placing it right after data_block, and recalculating it from the decrypted data for comparison (34.5.22.2). This needs decrypted data and a digest key.
- Standard: 34.5.22.2 “Decode/decrypt the data and digest, generate a digest from decrypted data and compare; mismatch indicates modification …”
- Representative: `SV2023-34.5.22.2-EXTRACT-DIGEST-AUTHENTICATE`, `SV2023-34.5.16.2-EXTRACT-DIGEST-OWNER`.

<a id="45-暗号化encoding51-件テスト化-1"></a>

### 4.5 Encryption and encoding (51 items, 1 tested)

Scope: 12 requirements in 34.5.9, 5 in 34.5.10, 21 in 34.5.11, 4 in 34.5.12, 4 in 34.5.13, 4 in 34.5.15 and the exchange key in 34.3.1.

- Observed: base64 is the only enctype (P7), `bytes` determines the number of characters skipped (P4), `line_length` is a multiple of 4 (P8), and the body starts on the next line (P16).
- Not observable: encryption algorithms (identifiers such as aes256-cbc are never used), adding and removing the IV, key selection with data_keyowner/keyname/public_key/decrypt_key, uuencode (**Required** in Table 34-2 of the standard), quoted-printable, raw, an encoding for each field, and decryption.
- Standard: 34.5.9.2 Table 34-2 marks `uuencode` and `base64` as Required, and `quoted-printable` and `raw` as Optional. 34.5.15.2 “The data_block pragma expression indicates that a data block begins on the next line in the file.”
- The 1 tested: the output side of 34.5.15.2 (the body starts on the next line, and exactly the declared number of bytes is excluded from parsing). The encryption itself is not observed.
- Representative: `SV2023-34.5.11.2-EXTRACT-ALGORITHM-AES256-CBC`, `SV2023-34.5.9.2-EXTRACT-UUENCODE-REQUIRED`.

<a id="46-可視性17-件テスト化-0"></a>

### 4.6 Visibility (17 items, 0 tested)

Scope: 10 requirements on author/author_info/encrypt_agent/encrypt_agent_info, 4 on comment, 2 on the output of license and 1 on the object of viewport.

- Observed: nothing. There is no encrypted output, so nothing exists for comparing what appears in plain text outside data_block.
- Not observable: where author and similar directives are placed, output of comment right before data_block, unchanged output of decrypt_license/runtime_license, and inclusion in the envelope of the object that viewport names.
- Standard: 34.5.30.2 “Emit the entire comment including the initial pragma in cleartext immediately before the data_block …” 34.5.32.2 “The specified object name shall be contained within the current envelope.”
- Representative: `SV2023-34.5.5.2-EXTRACT-AUTHOR-CLEARTEXT-OUTPUT`, `SV2023-34.5.30.2-EXTRACT-COMMENT-OUTPUT`.

<a id="47-エラー9-件テスト化-0"></a>

### 4.7 Errors (9 items, 0 tested)

Scope (all `kind: error`): nested encryption in 34.5.1.2, unknown data_keyname in 34.5.12.2, invalid data_block in 34.5.15.2, unknown digest_keyname in 34.5.18.2, unknown key_keyname in 34.5.25.2, invalid key_block and contradicting multiple key_blocks in 34.5.27.2, and denied licenses in 34.5.28.2/29.2.

- Observed: not one of the errors that the standard defines occurs. The protect errors that the tools do report (unknown keyword, base64 length) have reasons of their own and are not the conditions of the standard.
- Not observable: failed key lookup, invalid input for encryption, denied licenses. Each needs an encryptor, a key store or a license manager.
- The standard does not define the **message text or value** of an error (34.5.28.2 says only "an error message that includes the return value of the entry function"). Even if the condition were reached, the expected value for a comparison would be specific to the tool.
- Representative: `SV2023-34.5.12.2-EXTRACT-NAME-SELECT`, `SV2023-34.5.28.2-EXTRACT-LICENSE-DENIAL`.

<a id="48-実装定義7-件テスト化-0"></a>

### 4.8 Implementation-defined behavior (7 items, 0 tested)

Scope: additional encryption identifiers in 34.5.11.2, additional digest identifiers in 34.5.21.2, viewport access in 34.5.32.2 and the license entry/exit in 34.5.28.2/29.2 (4 requirements).

- Observed: nothing (there is no portable expected value).
- Not observable: the meaning of additional identifiers, the calling convention of the library and the access value of viewport. Verilator rejects viewport itself as unknown, and Icarus ignores it.
- Standard: 34.5.32.2 “The access value is an implementation-specific relaxation of protection.” 34.5.9.2 “Additional identifier values and their corresponding encoding algorithms are implementation-defined.”
- Representative: `SV2023-34.5.32.2-EXTRACT-VIEWPORT-ACCESS`, `SV2023-34.5.11.2-EXTRACT-ALGORITHM-EXTENSIONS`.

<a id="5-テスト化した-5-要求4-ファイル"></a>

## 5. The five requirements turned into tests (4 files)

|Test|Requirements| `:lrm:` | `:oracle:` | Icarus | Verilator |
|---|---|---|---|---:|---:|
| `test_34_extra_envelope_keywords.sv` | 34.5.3.1, 34.5.4.1 | 34.5.3.1 34.5.4.1 34.2 | spec iverilog@13.0 verilator@5.052 | pass | pass |
| `test_34_extra_nested_envelopes.sv` | 34.2 | 34.2 34.5.3.2 34.5.4.2 | spec iverilog@13.0 verilator@5.052 | pass | pass |
| `test_34_extra_data_block_skipped.sv` | 34.5.15.2 | 34.5.15.2 34.5.9.2 34.2 | spec verilator@5.052 | known | pass |
| `test_34_extra_include_envelope.sv` | 34.4 | 34.4 22.4 34.5.3.2 34.5.15.2 | spec verilator@5.052 | known | pass |

"known" means that the expected output of the test does not come from Icarus, where the payload is a syntax error.

### 5.1 `test_34_extra_envelope_keywords.sv`

An empty `begin_protected`/`end_protected` pair stands between two `localparam` declarations; both sides elaborate and print `envelope keywords: 13`. Verilator rejects `` `pragma protect begin_protected foo `` as unknown, so accepting the bare spelling is an observation of the syntax. **Decryption is not observed.** A comment says that a pass in Icarus means no more than "the text was legal even when ignored".

### 5.2 `test_34_extra_nested_envelopes.sv`

Opens eight empty envelopes, closes them in reverse order and prints `nested envelope levels: 8`. This observes the depth of delimiters for "no less than 8" in 34.2. The case that matters in the standard, "an envelope nested inside data_block", cannot be built without decryption, so the test looks only at the depth, with empty pairs. The comment of the test and the `limitation` in the JSON say so.

### 5.3 `test_34_extra_data_block_skipped.sv`

Places 32 characters (24 bytes) of base64 under `encoding=(enctype="base64", line_length=76, bytes=24)`. Verilator consumes exactly these 24 bytes, prints `data_block skipped, bytes=24` and elaborates the module that follows. The base64 string is not a legal identifier, so this observes that it is **not read as source**. The bytes are arbitrary and not a ciphertext, and decryption is not claimed. Icarus rejects the same file with a syntax error on the payload line.

### 5.4 `test_34_extra_include_envelope.sv`

`ch34_include/lexical_env.svh` contains `begin_protected`, `encoding` and a `data_block` of 24 bytes; `end_protected` is in the including file. Verilator carries the number of remaining base64 bytes and the state of the envelope across the file boundary, consumes the 24 bytes and closes the envelope at the `end_protected` of the including file. If the state ended at the file boundary, the payload line would be read as source and give a syntax error, so this observes the lexical scope of 34.4. Nothing is decrypted.

<a id="6-not_testable-210-件の理由の型"></a>

## 6. Types of reasons for the 210 not_testable requirements

Each entry of `not_testable` in the JSON has a `reason`, `evidence` and `citation`. They fall into the following seven types (with overlap).

1. **No decryptor** (envelope structure, visibility, digest comparison, decrypting data_block). Neither tool has a way to receive a key (P0, P14).
2. **No encryptor** (encrypted output, session key, output of comment, output of author, padding, self-containment). The output itself cannot be produced.
3. **No key store** (selection by the owner, name or public_key of data, key or digest). `--protect-key` protects Verilator's own symbols and has no effect on an IEEE envelope (P14).
4. **Keywords not implemented** (20 keywords of 34.4, including all of digest, viewport, comment, license, reset and the author group). Verilator rejects them as unknown (P19).
5. **base64 is the only encoding** (uuencode is not supported although the standard marks it Required, P7).
6. **No license manager** (entry/exit of decrypt_license / runtime_license, the error when it is denied).
7. **The standard defines no value, or leaves it to the implementation** (messages and return values of errors, viewport access, additional identifiers, the implementation limit on nesting).

Representative examples (the JSON has the reason for each):

|Requirement|Type|In short|
|---|---|---|
| `SV2023-34.2-EXTRACT-ENVELOPE-TRANSFORMATION` | 1 |The region should be transformed before parsing, but no transformation occurs|
| `SV2023-34.3.2-EXTRACT-DECRYPT-THEN-EXPAND` | 1 |There is no decrypted text, so neither macro expansion nor nested decryption occurs|
| `SV2023-34.5.9.2-EXTRACT-UUENCODE-REQUIRED` | 5 |Verilator explicitly reports uuencode as Unsupported|
| `SV2023-34.5.27.2-EXTRACT-KEY-BLOCK-DECRYPT` | 3 |key_block is only skipped|
| `SV2023-34.5.22.2-EXTRACT-DIGEST-AUTHENTICATE` | 1,4 |Every digest keyword is unknown, and there is no cleartext to compare with|
| `SV2023-34.5.30.2-EXTRACT-COMMENT-OUTPUT` | 2,4 |There is no output envelope, and comment is unknown too|
| `SV2023-34.5.28.2-EXTRACT-LICENSE-DENIAL` | 6,7 |The license decision is never reached, and the standard does not define the wording|
| `SV2023-34.5.32.2-EXTRACT-VIEWPORT-ACCESS` | 7 |The standard itself says implementation-specific|

<a id="7-規格が観測値を定めない箇所テスト設計上の限界"></a>

## 7. Cases whose observable result is not specified by the standard (limits of test design)

- **Errors**: 34.5.12.2, 34.5.15.2, 34.5.18.2, 34.5.25.2 and 34.5.27.2 only say "error" and define neither a message nor an exit status. 34.5.28.2 only says "an error that includes the return value". Even if the condition were reached, only a string specific to the tool could be compared.
- Nesting count: 34.2 is “implementation-specific; however, … no less than 8”. 8 is a lower bound; 9 or greater and “decryption of encrypted nesting” are not guaranteed.
- **Encryption methods**: 34.5.11.2 links identifiers with the standards they refer to. Which identifiers an implementation supports depends on Required or Optional, and how to obtain a key is outside the standard.
- Encoding: 34.5.9.2 marks uuencode and base64 as Required and others as Optional; additional identifiers are implementation-defined.
- **Visibility**: the access of 34.5.32.2 is implementation-specific.
- **Licenses**: the entry/exit of 34.5.28.2/29.2 are calls to an external library, and its ABI is outside the standard.

<a id="8-なぜ-215-件をリンクしなかったか"></a>

## 8. Why the 215 requirements were not linked

- Most requirements of Clause 34 compare "encrypted output" or "decrypted plain text", and neither tool has either of these. A forced mapping would count "it compiled" as a pass although the text was only ignored, and would falsely claim that protection worked.
- For this reason, only 4 new files for 5 requirements were added. Two of them run on only one tool (`known`), and the other two are syntax-level observations with empty envelopes or arbitrary bytes. The `:description:` and comments of each test say that "decryption is not observed".
- No existing test was reused. No existing test targeted Clause 34, and before the audit `README.md` also said "Clause 34 … has no tests".

<a id="9-再現手順"></a>

## 9. Reproduction procedure

```sh
# ICARUS_BIN is the bin directory of Icarus Verilog 13.0, OUT is where the results go
export ICARUS_BIN=<bin directory of Icarus Verilog 13.0>
ROOT=$(pwd)
OUT=$(mktemp -d)

# 1. Probes (raw log of P0 to P20). The input .sv files are generated in the empty directory
(cd "$OUT" && sh "$ROOT/docs/protected-envelope-boundary/probe.sh" > probe-log.txt 2>&1)

# 2. New tests
python3 tools/run_icarus.py --iverilog-bin "$ICARUS_BIN" -j 4 \
  --json "$OUT/ch34-extra-icarus.json" tests/ch34/*.sv
python3 tools/run_verilator.py --all -j 4 \
  --json "$OUT/ch34-extra-verilator.json" tests/ch34/*.sv
python3 tools/lint_metadata.py tests/ch34/*.sv
```

Run these from the root of the repository. The classification JSON is a record from the audit; the script that generated it is not distributed. The probe log equals the saved one except for one line that shows the path of the script itself (the `say` problem described in section 10).

Measured values:

```
Icarus:    2/2 tests match; 2 known differences not counted
Verilator: 4/4 tests match
lint:      4 tests checked: 0 new problems, 0 known, 0 gone
```

<a id="10-残るリスクと注意"></a>

## 10. Remaining risks and cautions

- **A pass in Icarus is weak evidence.** Icarus parses none of the syntax of Clause 34, so a Clause 34 test that passes there is not evidence that "protection is correct". The comments of the tests say so.
- **The data_block tests for Verilator depend on the implementation of 5.052.** Consuming exactly `bytes`, and allowing one base64 block in one envelope (P6), are choices of the implementation, not of the standard. The expected output was recorded with 5.052 and may change in a later release.
- **The include test depends on the same restriction.** It assumes that the number of remaining base64 bytes is carried across a file boundary.
- **The correctness of encryption is not verified at all.** The bytes are arbitrary, and there is no key. No test name or description claims "decrypt" or "protect worked".
- **The keyword table of P19** was made with a shell loop in `probe.sh`. `say` swallows the backticks in the section headings, but the result lines are intact.
- **Granularity of the classification**: each requirement is assigned to one category by what it regulates. The `KEYWORD-SYNTAX` of 34.5.x.1 belongs to the clause of its field (for example, digest for digest_keyowner). Section 4 notes the cases that need a decision across clauses (the output of license, the object of viewport).
- Not audited: no requirement of clause 34 had `checks`/`check_groups`, so there is no overlap or contradiction with existing checks.

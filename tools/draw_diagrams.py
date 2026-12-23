#!/usr/bin/env python3
"""Draw the paired diagrams of docs/diagrams/ from one geometry in two languages.

--update writes the SVG files, --check fails when one of them is stale or a
text does not fit its box, and --png DIR also writes previews with rsvg-convert.
The other diagrams in that directory are edited by hand.
"""

import argparse
from pathlib import Path
import subprocess
import sys
import unicodedata
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parent.parent
OUTPUT = ROOT / "docs/diagrams"
EXAMPLE = "tests/ch10/test_declaration_initialization_is_not_driver"
FONT = "-apple-system, BlinkMacSystemFont, 'Hiragino Sans', 'Yu Gothic', Meiryo, 'Noto Sans CJK JP', 'Noto Sans JP', sans-serif"
MONO = "ui-monospace, SFMono-Regular, Menlo, Consolas, 'Noto Sans Mono', 'DejaVu Sans Mono', monospace"
KIND = {
    "main": ("#e6f0ff", "#789cc7"),
    "box": ("#ffffff", "#a9bed3"),
    "out": ("#e1f5ef", "#659c91"),
    "warn": ("#fff3df", "#b4864c"),
    "soft": ("#eef2f7", "#a9b9ca"),
}


def width(text, size, bold=False, mono=False):
    w = 0
    for c in text:
        if unicodedata.east_asian_width(c) in "WFA" and ord(c) > 0x2000:
            w += 1.0
        elif mono:
            w += 0.605
        elif c in "iljtfrI.,:;'|()[]/ -":
            w += 0.34
        elif c in "mwMW@%":
            w += 0.9
        elif c.isupper():
            w += 0.68
        else:
            w += 0.57
    return w * size * (1.05 if bold else 1)


class Doc:
    def __init__(self, name, lang, height, title, desc):
        self.name, self.lang, self.h = name, lang, height
        self.title, self.desc = title, desc
        self.lines = []
        self.texts = []
        self.problems = []

    def line(self, d, arrow=True, dash=False):
        self.lines.append(
            f'<path d="{d}"'
            + (' stroke-dasharray="6 6"' if dash else "")
            + (' marker-end="url(#arrow)"' if arrow else "")
            + "/>"
        )

    def rect(self, x, y, w, h, kind="box", rx=12, sw=1.5):
        f, k = KIND[kind]
        self.texts.append(
            f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{k}" stroke-width="{sw}"/>'
        )

    def raw(self, t):
        self.texts.append(t)

    def text(self, x, y, t, size=17, bold=False, color="#314b65", anchor=None, mono=False, limit=None):
        if limit and width(t, size, bold, mono) > limit * 0.92:
            self.problems.append(f"{self.name}.{self.lang}: {width(t, size, bold, mono):.0f} > 92% of {limit}: {t}")
        a = f' text-anchor="{anchor}"' if anchor else ""
        m = f' font-family="{MONO}" xml:space="preserve" style="white-space:pre"' if mono else ""
        self.texts.append(
            f'<text x="{x}" y="{y}"{a}{m} font-size="{size}"'
            + (' font-weight="700"' if bold else "")
            + f' fill="{color}">{escape(t)}</text>'
        )

    def box(self, x, y, w, h, head, lines=(), kind="box", hs=21, bs=16, mono=()):
        self.rect(x, y, w, h, kind)
        total = hs + len(lines) * (bs + 7)
        top = y + (h - total) / 2 + hs * 0.86
        self.text(round(x + w / 2, 1), round(top, 1), head, hs, True, "#172d46", limit=w - 16, mono=0 in mono)
        for i, t in enumerate(lines):
            self.text(
                round(x + w / 2, 1), round(top + (i + 1) * (bs + 7) + 1, 1), t, bs, limit=w - 16, mono=(i + 1) in mono
            )

    def svg(self):
        nl = "\n    "
        return f'''<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 880 {self.h}" role="img" aria-labelledby="title desc" xml:lang="{self.lang}">
  <title id="title">{escape(self.title)}</title>
  <desc id="desc">{escape(self.desc)}</desc>
  <defs>
    <marker id="arrow" viewBox="0 0 10 10" refX="8" refY="5" markerWidth="7" markerHeight="7" orient="auto-start-reverse">
      <path d="M 0 0 L 10 5 L 0 10 Z" fill="#5b7088"/>
    </marker>
  </defs>
  <rect x="1" y="1" width="878" height="{self.h - 2}" rx="22" fill="#f4f7fb" stroke="#c7d3df" stroke-width="2"/>
  <g fill="none" stroke="#5b7088" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">
    {nl.join(self.lines)}
  </g>
  <g text-anchor="middle" font-family="{FONT}">
    {nl.join(self.texts)}
  </g>
</svg>
'''


DIAGRAMS = {}


def diagram(function):
    DIAGRAMS[function.__name__.replace("_", "-")] = function
    return function


def read_lines(name):
    return (ROOT / name).read_text(encoding="utf-8").rstrip("\n").split("\n")


def mark_lines(source, starts):
    """Map line numbers to marks; every start must name exactly one line."""
    marks = {}
    for start, mark in starts.items():
        found = [number for number, line in enumerate(source, 1) if line.strip().startswith(start)]
        if len(found) != 1:
            raise ValueError(f"{EXAMPLE}.sv: {len(found)} lines start with {start}")
        marks[found[0]] = mark
    return marks


@diagram
def oracle_decision(language, t):
    d = Doc(
        "oracle-decision",
        language,
        560,
        t("How an expected output and its :oracle: are decided", "期待出力と :oracle: の決め方"),
        t(
            "The expected output is decided from the cited clauses before any simulator runs. The test then runs on the fixed Icarus Verilog release; a match is recorded as iverilog. Otherwise it runs on the fixed Verilator release with two random seeds; two matches are recorded as verilator. If neither reproduces the expectation, the oracle is spec alone. The output of a simulator never replaces the expectation.",
            "期待出力は、シミュレータを動かす前に引用条項から決めます。次に固定版の Icarus Verilog で実行し、一致すれば iverilog を記録します。一致しなければ固定版の Verilator を 2 種類の乱数シードで実行し、両方で一致すれば verilator を記録します。どちらも再現しなければ spec だけとします。シミュレータの出力で期待出力を置き換えることはしません。",
        ),
    )
    for y in (112, 244, 376):
        d.line(f"M 254 {y} V {y + 42}")
    for y in (202, 334):
        d.line(f"M 474 {y} H 562")
    d.box(
        34,
        28,
        440,
        84,
        t("1. Decide it from the clauses", "1. 条項から期待出力を決める"),
        [t("Before any simulator runs", "シミュレータを動かす前に決める")],
        "main",
    )
    d.box(
        34,
        160,
        440,
        84,
        t("2. Run the fixed Icarus Verilog", "2. 固定版の Icarus Verilog で実行"),
        [t("The same test, the same expected output", "同じテスト・同じ期待出力で照合")],
    )
    d.box(
        34,
        292,
        440,
        84,
        t("3. Run the fixed Verilator", "3. 固定版の Verilator で実行"),
        [t("Two random seeds; no dependence on x or z", "乱数シード 2 種類、x・z に依存しない場合")],
    )
    d.box(
        34,
        424,
        440,
        84,
        t("No fixed release reproduces it", "どの固定版も再現しない"),
        [t("The test comment says what the clauses require", "規格の要求をテストのコメントに書く")],
    )
    d.box(
        570,
        160,
        276,
        84,
        "spec iverilog@…",
        [t("Confirmed by Icarus Verilog", "Icarus Verilog で確認済み")],
        "out",
        hs=19,
        mono=(0,),
    )
    d.box(
        570,
        292,
        276,
        84,
        "spec verilator@…",
        [t("Confirmed by Verilator", "Verilator で確認済み")],
        "out",
        hs=19,
        mono=(0,),
    )
    d.box(570, 424, 276, 84, "spec", [t("The standard only", "規格だけを根拠とする")], "warn", hs=19, mono=(0,))
    d.line("M 474 466 H 562")
    d.text(708, 142, t("Recorded in :oracle:", ":oracle: に記録する値"), 17, True, "#334c68", limit=280)
    for y in (192, 324):
        d.text(518, y, t("match", "一致"), 15, limit=76)
    d.text(264, 275, t("no match", "一致しない"), 15, anchor="start", limit=180)
    d.text(264, 407, t("no match", "一致しない"), 15, anchor="start", limit=180)
    d.text(
        440,
        538,
        t(
            "The output of a simulator never replaces the expected output.",
            "シミュレータの出力で期待出力を置き換えることはしない。",
        ),
        16,
        limit=800,
    )
    return d


@diagram
def suite_overview(language, t):
    d = Doc(
        "suite-overview",
        language,
        640,
        t("How the suite fits together", "スイート全体の構成"),
        t(
            "The clauses of IEEE 1800-2023 decide the handwritten tests, the generated tests and the requirement registry. One runner per simulator runs the tests and compares them with the same expected results. The results are used in three ways: Check verifies the fixed releases on every change, Nightly records the development versions on the results branch, and saved runs become the evidence for requirement coverage.",
            "IEEE 1800-2023 の条項から、手書きのテスト・生成したテスト・要求の台帳を作ります。シミュレータごとのランナーが同じテストを同じ期待結果と照合します。結果の用途は 3 つです。Check は変更のたびに固定版で確認し、Nightly は開発版の結果を results ブランチに記録し、保存した実行記録は要求カバレッジの証拠になります。",
        ),
    )
    c = (152, 424, 696)
    W = 244
    d.line(f"M 424 104 V 126 H {c[0]} V 150")
    d.line("M 424 126 V 150")
    d.line(f"M 424 126 H {c[2]} V 150")
    for x in c[:2]:
        d.line(f"M {x} 236 V 274")
    d.line(f"M 288 354 V 378 H {c[0]} V 402")
    d.line(f"M 288 378 H {c[1]} V 402")
    d.line(f"M {c[1]} 378 H {c[2]} V 402")
    for x in c:
        d.line(f"M {x} 490 V 526")
    d.line("M 818 196 H 850 V 573 H 826")
    d.box(
        200,
        24,
        448,
        80,
        "IEEE 1800-2023",
        [t("The clauses decide the expected results", "条項が期待結果を決める")],
        "main",
    )
    d.box(30, 156, W, 80, t("Handwritten tests", "手書きのテスト"), ["tests/chNN/"], mono=(1,), bs=15)
    d.box(302, 156, W, 80, t("Generated tests", "生成したテスト"), ["tests/gen/chNN/"], mono=(1,), bs=15)
    d.box(574, 156, W, 80, t("Requirements", "要求の台帳"), ["coverage/behaviors.json"], mono=(1,), bs=14)
    d.box(
        30,
        280,
        516,
        74,
        t("Runners: one per simulator", "ランナー：シミュレータごとに 1 本"),
        [t("The same tests, the same expected results", "同じテストを同じ期待結果と照合する")],
        "main",
    )
    d.box(30, 408, W, 82, "Check", [t("Fixed releases, each change", "固定版。変更のたびに実行")], bs=15)
    d.box(302, 408, W, 82, "Nightly", [t("Development versions, daily", "開発版。毎日実行")], bs=15)
    d.box(574, 408, W, 82, t("Saved runs", "保存した実行記録"), ["coverage/results/*.json"], mono=(1,), bs=14)
    d.box(
        30, 532, W, 82, t("Pass or fail", "合否"), [t("Is the change consistent?", "変更に矛盾がないか")], "out", bs=15
    )
    d.box(
        302,
        532,
        W,
        82,
        t("results branch", "results ブランチ"),
        [t("Charts, per-test results", "図表とテスト別の結果")],
        "out",
        bs=15,
    )
    d.box(
        574,
        532,
        W,
        82,
        t("Requirement coverage", "要求カバレッジ"),
        [t("What has been verified?", "何を検証できたか")],
        "out",
        hs=18,
        bs=15,
    )
    return d


@diagram
def coverage_measures(language, t):
    d = Doc(
        "coverage-measures",
        language,
        490,
        t("Requirement coverage and the Nightly match rate", "要求カバレッジと Nightly の一致率"),
        t(
            "An example with invented numbers. Of 100 registered requirements, 60 have a reviewed test, so design coverage is 60 percent, and 40 have passing evidence, so execution coverage is 40 percent. Separately, of 10 tests with results, 8 match, 1 is a known difference and 1 is unsupported, so the Nightly match rate is 80 percent. The two rates count different things.",
            "説明用の数値による例です。登録した要求 100 件のうち、60 件にレビュー済みのテストがあるので設計カバレッジは 60%、40 件に成功の記録があるので実行確認率は 40% です。これとは別に、結果のあるテスト 10 本のうち 8 本が一致、1 本が既知の差、1 本が未対応なら、Nightly の一致率は 80% です。二つの割合は数える対象が違います。",
        ),
    )
    x0, w = 300, 440
    d.rect(24, 22, 832, 250, "box")
    d.rect(24, 290, 832, 176, "box")
    A = dict(anchor="start")
    d.text(
        48,
        56,
        t("Requirement coverage counts requirements", "要求カバレッジは「要求」を数える"),
        21,
        True,
        "#172d46",
        limit=780,
        **A,
    )
    d.text(48, 80, t("Example: 100 registered requirements", "例：登録した要求が 100 件"), 15, limit=780, **A)
    rows = [
        (t("Registered", "登録した要求"), 100, "#c3d2e4", "100"),
        (t("With a reviewed test", "テストを対応付けた要求"), 60, "#789cc7", "60"),
        (t("With passing evidence", "成功の記録がある要求"), 40, "#2f5f99", "40"),
    ]
    notes = [t("denominator", "分母"), t("design 60%", "設計 60%"), t("execution 40%", "実行確認 40%")]
    for i, (lab, n, c, v) in enumerate(rows):
        y = 102 + i * 54
        d.text(48, y + 23, lab, 16, limit=244, **A)
        bw = w * n / 100
        d.raw(
            f'<path d="M {x0} {y} H {x0 + bw - 4} Q {x0 + bw} {y} {x0 + bw} {y + 4} V {y + 30} Q {x0 + bw} {y + 34} {x0 + bw - 4} {y + 34} H {x0} Z" fill="{c}"/>'
        )
        if i == 0:
            d.text(x0 + 14, y + 23, t("denominator of both rates", "二つの割合の分母"), 15, limit=420, **A)
        d.text(x0 + bw + 10, y + 23, v if i == 0 else notes[i], 16, True, "#172d46", limit=850 - x0 - bw, **A)
    d.text(
        48,
        324,
        t("The Nightly match rate counts tests", "Nightly の一致率は「テスト」を数える"),
        21,
        True,
        "#172d46",
        limit=780,
        **A,
    )
    d.text(
        48,
        348,
        t(
            "Example: 10 tests with results, 1 of them a known difference and 1 unsupported",
            "例：結果のあるテストが 10 本。うち 1 本が既知の差、1 本が未対応",
        ),
        15,
        limit=780,
        **A,
    )
    y = 366
    u = 78
    x = 48
    for n, c, num in ((8, "#8fc0b4", "8"), (1, "#dcc08f", "1"), (1, "#c9d1da", "1")):
        d.raw(f'<rect x="{x}" y="{y}" width="{n * u - 2}" height="36" rx="3" fill="{c}"/>')
        d.text(x + n * u / 2 - 1, y + 24, num, 17, True, "#172d46")
        x += n * u
    d.text(48, y + 62, t("match: 8 / 10 = 80%", "一致：8 / 10 = 80%"), 18, True, "#172d46", limit=600, **A)
    for sx, c, lab in (
        (430, "#dcc08f", t("known difference", "既知の差")),
        (620, "#c9d1da", t("unsupported", "未対応")),
    ):
        d.raw(f'<rect x="{sx}" y="{y + 47}" width="16" height="16" rx="3" fill="{c}"/>')
        d.text(sx + 24, y + 60, lab, 15, limit=160, **A)
    return d


@diagram
def test_anatomy(language, t):
    # The source and the expected output come from the test itself.
    d = Doc(
        "test-anatomy",
        language,
        610,
        t("Reading one real test", "実際のテスト 1 本の読み方"),
        t(
            "The source of test_declaration_initialization_is_not_driver.sv with five numbered points: the purpose and the clause, the origin of the expected output, the input and the operation, the observation, and the comparison with the expected file, whose two lines are entry=7 and after_source_change=7.",
            "test_declaration_initialization_is_not_driver.sv のソースに、読む順に番号を付けた図です。目的と条項、期待出力の根拠、入力と操作、観測、期待ファイルとの照合の五つです。期待ファイルは entry=7 と after_source_change=7 の 2 行です。",
        ),
    )
    src = read_lines(EXAMPLE + ".sv")
    exp = read_lines(EXAMPLE + ".expected")
    d.rect(24, 22, 520, 470, "box")
    LH = 18.6
    y0 = 46
    marks = mark_lines(
        src,
        {
            ":description:": 1,
            ":lrm:": 1,
            ":oracle:": 2,
            ":spec_check:": 2,
            ":expected_stdout:": 5,
            "int source": 3,
            "int captured": 3,
            '$display("entry': 4,
            "source = ": 3,
            "#1 $display(": 4,
        },
    )
    tint = {1: "#e6f0ff", 2: "#fff3df", 3: "#e1f5ef", 4: "#efe9fa", 5: "#eef2f7"}
    for i, l in enumerate(src, 1):
        y = round(y0 + (i - 1) * LH, 1)
        if i in marks:
            d.raw(f'<rect x="54" y="{y - 13:.1f}" width="482" height="17.6" rx="3" fill="{tint[marks[i]]}"/>')
            d.raw(f'<circle cx="41" cy="{y - 4.2:.1f}" r="8.4" fill="#3d5f87"/>')
            d.text(41, y - 0.4, str(marks[i]), 11, True, "#ffffff")
        cut = l if len(l) <= 62 else l[:61] + "…"
        if cut:
            d.text(60, y, cut, 12, anchor="start", mono=True, color="#24384f", limit=520)
    notes = [
        (t("Purpose and clause", "目的と条項"), [t("What it checks, and the rule", "何を、どの規則で調べるか")]),
        (t("Basis of the result", "期待出力の根拠"), [t("Who and what confirmed it", "誰が・何で確かめたか")]),
        (t("Input and operation", "入力と操作"), [t("5 first, 40 assigned later", "5 を入れ、後で 40 を代入")]),
        (t("Observation", "観測"), [t("Printed before and after", "代入の前と後に表示")]),
        (t("Expected output", "期待出力"), [t("A file next to the test", "テストの隣のファイル")]),
    ]
    for i, (h, ls) in enumerate(notes, 1):
        y = 22 + (i - 1) * 96
        d.rect(562, y, 294, 86, "box")
        d.raw(
            f'<rect x="562" y="{y}" width="8" height="86" rx="4" fill="{tint[i]}" stroke="#a9bed3" stroke-width="1"/>'
        )
        d.raw(f'<circle cx="594" cy="{y + 31}" r="13" fill="#3d5f87"/>')
        d.text(594, y + 36.5, str(i), 16, True, "#ffffff")
        d.text(616, y + 37, h, 18, True, "#172d46", anchor="start", limit=236)
        d.text(616, y + 64, ls[0], 15, anchor="start", limit=236)
    d.line("M 284 492 V 514")
    d.rect(24, 520, 488, 66, "soft")
    d.text(44, 547, t("Expected:", "期待："), 15, True, "#172d46", anchor="start", limit=100)
    for i, l in enumerate(exp):
        d.text(134, 547 + i * 22, l, 14, anchor="start", mono=True, color="#24384f", limit=390)
    d.line("M 512 553 H 554")
    d.box(
        562,
        520,
        294,
        66,
        t("Same two lines: match", "2 行とも同じなら一致"),
        [t("42 on line 2 would differ", "2 行目が 42 なら不一致")],
        "out",
        hs=18,
        bs=15,
    )
    return d


@diagram
def random_cross_flow(language, t):
    d = Doc(
        "random-cross-flow",
        language,
        640,
        t("One random comparison case", "ランダム比較の 1 ケースの流れ"),
        t(
            "The seed and the profile choose legal conditions and concrete values. The same stimuli go to the SystemVerilog design, which the simulator runs, and to the Python reference, which computes the expected output. The normalized output is compared. Only a match is a valid pass. Any other result is kept with its stimuli, replayed without redrawing, and after review becomes a fixed regression test.",
            "シードとプロファイルから、合法な条件と具体的な値を決めます。同じ刺激を、シミュレータで実行する SystemVerilog の設計と、期待出力を計算する Python の参照モデルに渡し、正規化した出力を比べます。一致だけが有効な合格です。それ以外は刺激とともに保存し、引き直さずに再生し、レビュー後に固定の回帰テストにします。",
        ),
    )
    d.line("M 440 104 V 134")
    d.line("M 440 220 V 240 H 230 V 262")
    d.line("M 440 240 H 650 V 262")
    d.line("M 230 350 V 370 H 440 V 392")
    d.line("M 650 350 V 370 H 440", arrow=False)
    d.line("M 440 472 V 492 H 154 V 514")
    d.line("M 440 492 V 514")
    d.line("M 560 566 H 598")
    d.box(
        196,
        24,
        488,
        80,
        t("Seed and profile", "シードとプロファイル"),
        [t("Choose only legal conditions", "合法な条件だけを選ぶ")],
        "main",
    )
    d.box(
        196,
        140,
        488,
        80,
        t("Concrete stimuli", "具体的な刺激"),
        [t("Values, initial state, order of operations", "値・初期状態・操作の順序")],
        "main",
    )
    d.box(
        50,
        268,
        360,
        82,
        t("SystemVerilog design", "SystemVerilog の設計"),
        [t("Run by the simulator under test", "検査対象のシミュレータで実行")],
    )
    d.box(
        470,
        268,
        360,
        82,
        t("Python reference", "Python の参照モデル"),
        [t("Computes the expected output", "期待出力を計算する")],
    )
    d.box(196, 398, 488, 74, t("Compare the normalized output", "正規化した出力を比べる"))
    d.box(34, 520, 240, 92, t("Match", "一致"), [t("A valid pass", "有効な合格")], "out")
    d.box(
        320,
        520,
        240,
        92,
        t("Anything else", "それ以外"),
        [t("Not a pass; keep the case", "合格にせず、記録を残す")],
        "warn",
    )
    d.box(
        606,
        520,
        240,
        92,
        t("Replay and review", "再生とレビュー"),
        [t("A confirmed cause", "原因を確認できたら"), t("becomes a fixed test", "固定テストにする")],
        hs=20,
        bs=15,
    )
    return d


@diagram
def change_flow(language, t):
    d = Doc(
        "change-flow",
        language,
        640,
        t("From a change to a push", "変更してから push するまで"),
        t(
            "A changed handwritten test or generator is run on the fixed releases and its mapping to the requirements is reviewed. A changed document is updated in both languages. All three then regenerate the reports, run the checks and are pushed, and the Check workflow repeats the checks.",
            "手書きのテストか生成器を変えたら、固定版で実行し、要求との対応付けをレビューします。資料を変えたら、日英の両方を更新します。どの場合も、続けて報告を再生成し、検査を実行してから push します。Check ワークフローが同じ検査を繰り返します。",
        ),
    )
    c = (162, 440, 718)
    W = 256
    for x in c[:2]:
        d.line(f"M {x} 108 V 144")
    d.line(f"M {c[2]} 108 V 144")
    d.line("M 301 228 V 266")
    d.line("M 301 350 V 388")
    d.line(f"M {c[2]} 228 V 388")
    d.line("M 237 472 V 510")
    d.line("M 440 558 H 474")
    d.box(34, 24, W, 84, t("Handwritten test", "手書きのテスト"), ["tests/chNN/"], "main", mono=(1,), bs=15)
    d.box(312, 24, W, 84, t("Generator", "生成器"), ["generators/*.py"], "main", mono=(1,), bs=15)
    d.box(590, 24, W, 84, t("Document", "資料"), ["README, docs/"], "main", mono=(1,), bs=15)
    d.box(
        34,
        150,
        534,
        78,
        t("Run it on the fixed releases", "固定版で実行する"),
        [t("Save the results as JSON", "結果をJSONで保存する")],
    )
    d.box(
        590,
        150,
        W,
        78,
        t("Both languages", "日英の両方"),
        [t("Same headings and content", "見出しと内容をそろえる")],
        bs=15,
    )
    d.box(
        34,
        272,
        534,
        78,
        t("Review the requirement mapping", "要求との対応付けをレビュー"),
        [t("Again for every changed mapped test", "対応付け済みのテストは変更のたびに見直す")],
    )
    d.box(
        34,
        394,
        812,
        78,
        t("Regenerate the reports", "報告を再生成する"),
        [t("--update of each tool, then --record for the documents", "各ツールの --update、続けて資料の --record")],
    )
    d.box(
        34, 516, 406, 84, t("Run the checks", "検査を実行する"), [t("The same checks as in CI", "CI と同じ検査")], "out"
    )
    d.box(480, 516, 366, 84, "Push", [t("The Check workflow repeats them", "Check ワークフローが繰り返す")], "out")
    return d


def draw(name, language):
    """Return the drawing of one diagram in one language."""
    choose = (lambda en, ja: en) if language == "en" else (lambda en, ja: ja)
    return DIAGRAMS[name](language, choose)


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument("--update", action="store_true", help="write the SVG files")
    mode.add_argument("--check", action="store_true", help="fail if an SVG file is stale")
    parser.add_argument("--png", type=Path, metavar="DIR", help="also write PNG previews (needs rsvg-convert)")
    parser.add_argument("names", nargs="*", metavar="NAME", help="diagrams to draw (default: all)")
    args = parser.parse_args()
    unknown = set(args.names) - set(DIAGRAMS)
    if unknown:
        parser.error("unknown diagram: " + ", ".join(sorted(unknown)))
    problems = []
    for name in args.names or DIAGRAMS:
        for language in ("en", "ja"):
            drawing = draw(name, language)
            problems += drawing.problems
            path = OUTPUT / f"{name}.{language}.svg"
            svg = drawing.svg()
            if args.update:
                path.write_text(svg, encoding="utf-8")
            elif not path.is_file() or path.read_text(encoding="utf-8") != svg:
                problems.append(f"{path.relative_to(ROOT)} is stale; run python3 tools/draw_diagrams.py --update")
            if args.png:
                args.png.mkdir(parents=True, exist_ok=True)
                subprocess.run(
                    ["rsvg-convert", "-w", "1100", "-o", args.png / f"{name}.{language}.png"],
                    input=svg.encode(),
                    check=True,
                )
    if problems:
        print("\n".join(problems), file=sys.stderr)
        return 1
    print(f"{len(args.names or DIAGRAMS)} diagrams in two languages are current.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())

#!/usr/bin/env python3
"""Render bilingual README progress charts from one published Nightly."""
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

import argparse
import datetime as dt
import html
import json
from pathlib import Path

SIMULATORS = {
    "icarus": "Icarus Verilog", "verilator": "Verilator",
    "kirimasim": "kirimasim", "lyra": "Lyra", "ghost": "Ghost",
}
STATUSES = ("pass", "fail", "known", "unsupported")
DISPLAY_STATUSES = (*STATUSES, "contested", "not_applicable")
LABELS = {
    "en": ("Match", "Differ", "Known", "Unsupported", "Contested", "N/A"),
    "ja": ("一致", "不一致", "既知の差異", "未対応", "解釈保留", "適用対象外"),
}


def display_counts(run, sim, counts):
    """Split annotated records without changing the raw historical denominator."""
    info = run["simulators"][sim]
    scope = info.get("normative_scope")
    if scope is not None:
        display = {**counts, "contested": 0, "not_applicable": 0}
        for entry in scope["interpretation"].values():
            raw = entry["raw_status"]
            if raw is not None and entry["observation"] in ("D", "O"):
                display[raw] -= 1
                display["contested"] += 1
        for raw in scope["not_applicable"].values():
            if raw is not None:
                display[raw] -= 1
                display["not_applicable"] += 1
        if any(n < 0 for n in display.values()) or sum(display.values()) != sum(counts.values()):
            raise ValueError("Invalid interpretation scope")
        return display
    special = list(info.get("special_results", {}).values())
    contested, na = special.count("contested"), special.count("not_applicable")
    if contested > counts["known"] or na > counts["unsupported"]:
        raise ValueError("Invalid scope counts")
    return {**counts, "known": counts["known"] - contested,
            "unsupported": counts["unsupported"] - na,
            "contested": contested, "not_applicable": na}


def snapshot(history, run_url, simulators):
    """Select only simulators with artifacts in this attempt, not older results."""
    runs = json.loads((history / "history.json").read_text(encoding="utf-8"))["runs"]
    matches = [run for run in runs if run.get("run_url") == run_url]
    if len(matches) != 1:
        raise ValueError("Nightly run must identify exactly one history entry")
    run = matches[0]
    coverage = json.loads((history / "behavior-summary.json").read_text(encoding="utf-8"))
    if (not (coverage.get("source_url") or "").endswith("/blob/" + run["suite_commit"])
            or coverage["test_mapping"]["suite_test_files"] != run["tests"]):
        raise ValueError("Coverage and Nightly suite snapshot do not match")
    if not simulators or not simulators <= run["simulators"].keys():
        raise ValueError("Nightly artifacts do not match history")
    rows = {sim: run["simulators"][sim]["counts"] for sim in simulators
            if sim in SIMULATORS}
    for counts in rows.values():
        if (set(counts) != set(STATUSES)
                or any(type(n) is not int or n < 0 for n in counts.values())
                or not sum(counts.values())):
            raise ValueError("Invalid simulator result counts")
    registered, mapped, executed = (coverage[key] for key in ("registered", "mapped", "executed"))
    if not 0 <= executed <= mapped <= registered:
        raise ValueError("Invalid requirement coverage counts")
    return run, coverage, rows


def render(run, coverage, rows, language):
    ja = language == "ja"

    def tr(en, jp):
        return jp if ja else en

    def text(x, y, value, cls="sub", anchor="start"):
        return (f'<text x="{x}" y="{y}" class="{cls}" text-anchor="{anchor}">'
                f'{html.escape(str(value))}</text>')

    def percent(part, whole):
        return f"{100 * part / whole:.2f}%" if whole else "—"

    def rect(x, y, w, h, cls, rx=0):
        return f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" class="{cls}"/>'

    registered = coverage["registered"]
    title = tr("SystemVerilog conformance progress", "SystemVerilog 適合性テストの進捗")
    time = dt.datetime.fromisoformat(run["time"].replace("Z", "+00:00"))
    if time.tzinfo is None:
        time = time.replace(tzinfo=dt.timezone.utc)
    jst = time.astimezone(dt.timezone(dt.timedelta(hours=9))).strftime("%Y-%m-%d %H:%M")
    stamp = f'{jst} JST · {tr("suite", "スイート")} {run["suite_commit"][:8]}'
    run_id = run["run_url"].rstrip("/").rsplit("/", 1)[-1]
    cards = [
        (tr("Suite inventory", "収録テスト"), f'{run["tests"]:,}',
         tr(f'{len(run["chapters"])} chapters', f'{len(run["chapters"])}章')),
        (tr("Requirements with tests", "テストを対応付けた要求"),
         percent(coverage["mapped"], registered), f'{coverage["mapped"]:,} / {registered:,}'),
        (tr("Requirements confirmed (Nightly)", "今回の実行証跡で確認した要求"),
         percent(coverage["executed"], registered), f'{coverage["executed"]:,} / {registered:,}'),
    ]
    labels = LABELS[language]
    raw_rows = rows
    rows = {sim: display_counts(run, sim, counts) for sim, counts in raw_rows.items()}
    descriptions = [f"{label}: {value} ({detail})" for label, value, detail in cards]
    for sim, name in SIMULATORS.items():
        counts = rows.get(sim)
        descriptions.append(name + ": " + (tr("No result", "欠測") if counts is None else
                            " / ".join(f"{counts[k]:,} {label}" for k, label in zip(DISPLAY_STATUSES, labels))))
        if counts is not None:
            scope = run["simulators"][sim].get("normative_scope")
            if scope is not None:
                descriptions.append(f"{name} normative: {scope['match']}/{scope['total']}")
    desc = html.escape(stamp + " · Run " + run_id + ". " + ". ".join(descriptions))
    body = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<!-- SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception -->',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="675" viewBox="0 0 880 675" role="img" aria-labelledby="title desc" xml:lang="{language}">',
        f'<title id="title">{html.escape(title)}</title>', f'<desc id="desc">{desc}</desc>',
        """<style>
text { font-family: system-ui, -apple-system, "Segoe UI", "Hiragino Sans", "Yu Gothic", "Noto Sans JP", sans-serif; fill: #162d46; }
.title { font-size: 27px; font-weight: 700; }
.section { font-size: 21px; font-weight: 700; }
.value { font-size: 31px; font-weight: 700; fill: #156a60; }
.label, .row { font-size: 15px; font-weight: 650; }
.summary { font-size: 13px; font-weight: 600; }
.sub { font-size: 14px; fill: #405871; }
.card { fill: #fff; stroke: #cad8e8; }
.track { fill: #e1e7ef; }
.pass { fill: #18796b; } .fail { fill: #ae442d; }
.known { fill: #c7832e; } .unsupported { fill: #5869a5; }
.contested { fill: #a97a29; } .not_applicable { fill: #a1a8b2; }
</style>""",
        '<rect x="1" y="1" width="878" height="673" rx="20" fill="#f3f6fb" stroke="#d5e0ee"/>',
        text(28, 44, title, "title"), text(28, 67, "kirimasim-tests · IEEE 1800-2023"),
    ]
    for i, (label, value, detail) in enumerate(cards):
        x = 28 + 280 * i
        body.extend([rect(x, 87, 264, 104, "card", 11), text(x + 16, 113, label, "label"),
                     text(x + 16, 151, value, "value"), text(x + 16, 175, detail)])
    body.extend([rect(28, 209, 824, 442, "card", 11),
                 text(47, 240, tr("Nightly simulation results", "Nightly のシミュレーション結果"), "section"),
                 text(47, 263, stamp + " · Run " + run_id)])
    for i, (sim, name) in enumerate(SIMULATORS.items()):
        y = 287 + 59 * i
        counts = rows.get(sim)
        body.extend([text(47, y, name, "row"), rect(47, y + 24, 786, 9, "track", 4)])
        if counts is None:
            body.append(text(833, y, tr("No result in this run", "今回の結果なし（欠測）"), "summary", "end"))
            continue
        total = sum(counts.values())
        raw = raw_rows[sim]
        scope = run["simulators"][sim].get("normative_scope")
        # Preserve the historical raw match ratio even if a D is moved
        # out of the displayed match bar and into the interpretation segment.
        summary = (f'{raw["pass"]:,}/{total:,} {tr("raw match", "従来の一致")} '
                   f'({percent(raw["pass"], total)})')
        summary += " · " + " · ".join(f"{raw[k]:,} {label}" for k, label in zip(STATUSES[1:], labels[1:4]))
        body.append(text(833, y, summary, "summary", "end"))
        if scope is not None:
            states = [e["observation"] for e in scope["interpretation"].values()]
            checks = list(scope["normative_checks"].values())
            detail = (f'{tr("Normative", "規範的一致")} {scope["match"]:,}/{scope["total"]:,} '
                      f'({percent(scope["match"], scope["total"])}) · '
                      f'D={states.count("D")} O={states.count("O")} '
                      f'{tr("unexpected", "異常")}={states.count("unexpected")} '
                      f'{tr("unsupported", "未対応")}={states.count("unsupported")} '
                      f'{tr("missing", "欠測")}={states.count("missing")} · N/A={len(scope["not_applicable"])} · '
                      f'{tr("new probes P/F/U/M", "追加試験 P/F/U/M")}='
                      + "/".join(str(checks.count(k)) for k in ("pass", "fail", "unsupported", "missing")))
            body.append(text(47, y + 18, detail, "summary"))
        else:
            body.append(text(47, y + 18, tr("Normative rate not recorded", "規範的一致率の記録なし"), "summary"))
        x = 47.0
        for key in DISPLAY_STATUSES:
            w = 786 * counts[key] / total
            if w:
                body.append(rect(f"{x:.4f}", y + 24, f"{w:.4f}", 9, key))
            x += w
    for x, key, label in zip((47, 155, 258, 415, 570, 705), DISPLAY_STATUSES, labels):
        body.extend([rect(x, 583, 12, 12, key, 3), text(x + 19, 594, label)])
    body.extend([text(47, 616, tr("Raw rates retain all records; bars separate exact D/O and N/A. Normative rates exclude designated probes and N/A.",
                                 "従来の一致率は全記録。棒グラフはD/O・N/Aを分離。規範的一致率は指定観測とN/Aを除外。")),
                 text(47, 637, tr("D/O are observations, not normative passes. P/F/U/M = pass/fail/unsupported/missing.",
                                  "D/Oは観測結果で合格ではありません。P/F/U/M＝一致／不一致／未対応／欠測。")),
                 "</svg>"])
    return "\n".join(body) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--history", type=Path, required=True)
    parser.add_argument("--run-url", required=True)
    parser.add_argument("--results", type=Path, nargs="+", required=True)
    args = parser.parse_args()
    simulators = [json.loads(path.read_text(encoding="utf-8"))["simulator"]
                  for path in args.results]
    if len(simulators) != len(set(simulators)):
        raise ValueError("Duplicate simulator artifacts")
    run, coverage, rows = snapshot(args.history, args.run_url, set(simulators))
    charts = args.history / "charts"
    charts.mkdir(parents=True, exist_ok=True)
    for language in ("en", "ja"):
        (charts / f"suite-progress.{language}.svg").write_text(
            render(run, coverage, rows, language), encoding="utf-8")


if __name__ == "__main__":
    main()

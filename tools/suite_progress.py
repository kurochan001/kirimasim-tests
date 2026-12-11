#!/usr/bin/env python3
"""Render bilingual README progress charts from one published Nightly."""
# SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception

import argparse
import datetime as dt
import html
import json
from pathlib import Path
import re

from program_vpi_scope import metrics

SIMULATORS = {
    "icarus": "Icarus Verilog", "verilator": "Verilator",
    "kirimasim": "kirimasim", "lyra": "Lyra", "ghost": "Ghost", "xezim": "Xezim",
}
STATUSES = ("pass", "fail", "known", "unsupported")
DISPLAY_STATUSES = (*STATUSES, "contested", "not_applicable")
# Each simulator row is this many pixels high: the name and counts, the bar
# and a line with the version, commit and time of the results.
ROW = 58
JST = dt.timezone(dt.timedelta(hours=9))
RELEASE = re.compile(r"(\d+(?:\.\d+)+)(?: (\(devel\)|devel))?")
COMMIT = re.compile(r"\(commit ([0-9a-f]{7,40})\)|-g([0-9a-f]{7,40})\b")
BUILD = re.compile(r"^private build ([0-9a-f]{7,64})$")
LABELS = {
    "en": ("Match", "Differ", "Known", "Unsupported", "Contested", "N/A"),
    "ja": ("一致", "不一致", "既知の差異", "未対応", "解釈保留", "適用対象外"),
}


def display_counts(run, sim, counts):
    """Split annotated records without changing the raw historical denominator."""
    special = list(run["simulators"][sim].get("special_results", {}).values())
    contested, na = special.count("contested"), special.count("not_applicable")
    if contested > counts["known"] or na > counts["unsupported"]:
        raise ValueError("Invalid scope counts")
    return {**counts, "known": counts["known"] - contested,
            "unsupported": counts["unsupported"] - na,
            "contested": contested, "not_applicable": na}


def jst(value):
    """Return an ISO 8601 time as `YYYY-MM-DD HH:MM JST`, or None."""
    try:
        time = dt.datetime.fromisoformat(str(value).replace("Z", "+00:00"))
    except ValueError:
        return None
    if time.tzinfo is None:
        time = time.replace(tzinfo=dt.timezone.utc)
    return time.astimezone(JST).strftime("%Y-%m-%d %H:%M") + " JST"


def describe(version, updated, language):
    """One line naming a simulator's release, commit or build and results time.

    The release is the first dotted number of the version string (with
    `devel`), the commit the hash after `commit` or a `git describe` `-g`,
    cut to 12 digits. Ghost records only the hash of its private build. A
    version in another form is shown as it is."""
    ja = language == "ja"
    version = " ".join(str(version or "").split())
    parts = []
    build = BUILD.match(version)
    if build:
        parts.append(("非公開ビルド " if ja else "private build ") + build.group(1)[:12])
    else:
        release, commit = RELEASE.search(version), COMMIT.search(version)
        if release:
            parts.append(" ".join(filter(None, release.groups())))
        if commit:
            parts.append(("コミット " if ja else "commit ") + (commit.group(1) or commit.group(2))[:12])
        if not parts and version:
            parts.append(version if len(version) <= 60 else version[:59] + "…")
    if updated:
        parts.append(("結果の更新 " if ja else "results updated ") + updated)
    return " · ".join(parts)


def details(paths, run):
    """Version and results time of each simulator from this run's artifacts."""
    found = {}
    for path in paths:
        data = json.loads(path.read_text(encoding="utf-8"))
        found[data["simulator"]] = {"version": data.get("version"),
                                    "updated": jst(data.get("generated_at"))}
    for sim, entry in run["simulators"].items():
        item = found.setdefault(sim, {"version": None, "updated": None})
        item["version"] = item["version"] or entry.get("version")
        item["updated"] = item["updated"] or jst(run["time"])
    return found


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


def render(run, coverage, rows, language, info=None):
    ja = language == "ja"
    info = info or {}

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
    stamp = f'{tr("published", "公開")} {jst(run["time"])} · {tr("suite", "スイート")} {run["suite_commit"][:8]}'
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
    rows = {sim: display_counts(run, sim, counts) for sim, counts in rows.items()}
    descriptions = [f"{label}: {value} ({detail})" for label, value, detail in cards]
    lines = {sim: describe(info[sim]["version"], info[sim]["updated"], language)
             for sim in rows if sim in info}
    for sim, name in SIMULATORS.items():
        counts = rows.get(sim)
        descriptions.append(name + (f" ({lines[sim]})" if lines.get(sim) else "") + ": "
                            + (tr("No result", "欠測") if counts is None else
                               " / ".join(f"{counts[k]:,} {label}" for k, label in zip(DISPLAY_STATUSES, labels))))
    scoped = any("normative_scope" in run["simulators"][sim] for sim in rows)
    # The layout was drawn for five simulator rows of 41 pixels; the rows are
    # now ROW pixels high, and each further simulator adds one of them to the
    # results and a row of 25 pixels to the normative rates.
    extra = ROW * len(SIMULATORS) - 41 * 5
    scope_extra = 25 * (len(SIMULATORS) - 5)
    height = (845 + extra + scope_extra) if scoped else (585 + extra)
    for sim in rows:
        s = run["simulators"][sim].get("normative_scope")
        if s:
            descriptions.append(f"{SIMULATORS[sim]}: normative {s['numerator']}/{s['denominator']}, "
                                f"D/O/error/unsupported/missing={metrics(s)}, N/A={len(s['not_applicable'])}"
                                + ("; incomplete" if not s["complete"] else ""))
    desc = html.escape(stamp + " · Run " + run_id + ". " + ". ".join(descriptions))
    body = [
        '<?xml version="1.0" encoding="UTF-8"?>',
        '<!-- SPDX-License-Identifier: Apache-2.0 WITH LLVM-exception -->',
        f'<svg xmlns="http://www.w3.org/2000/svg" width="880" height="{height}" viewBox="0 0 880 {height}" role="img" aria-labelledby="title desc" xml:lang="{language}">',
        f'<title id="title">{html.escape(title)}</title>', f'<desc id="desc">{desc}</desc>',
        """<style>
text { font-family: system-ui, -apple-system, "Segoe UI", "Hiragino Sans", "Yu Gothic", "Noto Sans JP", sans-serif; fill: #162d46; }
.title { font-size: 27px; font-weight: 700; }
.section { font-size: 21px; font-weight: 700; }
.value { font-size: 31px; font-weight: 700; fill: #156a60; }
.label, .row { font-size: 15px; font-weight: 650; }
.summary { font-size: 13px; font-weight: 600; }
.sub { font-size: 14px; fill: #405871; }
.meta { font-size: 12.5px; fill: #52677f; }
.rule { stroke: #e3e9f1; stroke-width: 1; }
.card { fill: #fff; stroke: #cad8e8; }
.track { fill: #e1e7ef; }
.pass { fill: #18796b; } .fail { fill: #ae442d; }
.known { fill: #c7832e; } .unsupported { fill: #5869a5; }
.contested { fill: #a97a29; } .not_applicable { fill: #a1a8b2; }
</style>""",
        f'<rect x="1" y="1" width="878" height="{height - 2}" rx="20" fill="#f3f6fb" stroke="#d5e0ee"/>',
        text(28, 44, title, "title"), text(28, 67, "kirimasim-tests · IEEE 1800-2023"),
    ]
    for i, (label, value, detail) in enumerate(cards):
        x = 28 + 280 * i
        body.extend([rect(x, 87, 264, 104, "card", 11), text(x + 16, 113, label, "label"),
                     text(x + 16, 151, value, "value"), text(x + 16, 175, detail)])
    body.extend([rect(28, 209, 824, 352 + extra, "card", 11),
                 text(47, 240, tr("Nightly simulation results", "Nightly のシミュレーション結果"), "section"),
                 text(47, 263, stamp + " · Run " + run_id)])
    for i, (sim, name) in enumerate(SIMULATORS.items()):
        y = 287 + ROW * i
        counts = rows.get(sim)
        if i:
            # A thin rule between rows, halfway between the previous row's
            # version line and this row's name.
            body.append(f'<line x1="47" y1="{y - 17}" x2="833" y2="{y - 17}" class="rule"/>')
        body.extend([text(47, y, name, "row"), rect(47, y + 6, 786, 9, "track", 4)])
        if lines.get(sim):
            body.append(text(47, y + 31, lines[sim], "meta"))
        if counts is None:
            body.append(text(833, y, tr("No result in this run", "今回の結果なし（欠測）"), "summary", "end"))
            continue
        total = sum(counts.values())
        summary = f'{counts["pass"]:,}/{total:,} {labels[0]} ({percent(counts["pass"], total)})'
        summary += " · " + " · ".join(f"{counts[k]:,} {label}" for k, label in zip(DISPLAY_STATUSES[1:], labels[1:])
                                      if counts[k] or k in STATUSES)
        body.append(text(833, y, summary, "summary", "end"))
        x = 47.0
        for key in DISPLAY_STATUSES:
            w = 786 * counts[key] / total
            if w:
                body.append(rect(f"{x:.4f}", y + 6, f"{w:.4f}", 9, key))
            x += w
    for x, key, label in zip((47, 155, 258, 415, 570, 705), DISPLAY_STATUSES, labels):
        body.extend([rect(x, 493 + extra, 12, 12, key, 3), text(x + 19, 504 + extra, label)])
    body.extend([text(47, 525 + extra, tr("Matches include expected compiler rejections.",
                                 "一致には、期待どおりコンパイル時に拒否されたテストも含みます。")),
                 text(47, 546 + extra, tr("Contested = verified alternative reading; N/A = tool-specific expectation. Totals include both.",
                                  "解釈保留＝別解釈と一致、適用対象外＝他ツール固有。総数には両方を含みます。")),
                 ])
    if scoped:
        body.extend([rect(28, 574 + extra, 824, 247 + scope_extra, "card", 11),
                     text(47, 604 + extra, tr("Normative test match rate", "規格適合テスト一致率"), "section"),
                     text(47, 625 + extra, tr("Applicable core + 2 independent probes; real unsupported stays in denominator.",
                                      "適用可能な既存テスト＋独立2件。規格機能の未対応も分母に含みます。")),
                     text(833, 647 + extra, tr("D / O / error / unsupported / missing · N/A",
                                        "D / O / 異常 / 未対応 / 欠測 · N/A"), "summary", "end")])
        for i, (sim, name) in enumerate(SIMULATORS.items()):
            y = 670 + extra + i * 25
            body.append(text(47, y, name, "row"))
            s = run["simulators"].get(sim, {}).get("normative_scope") if sim in rows else None
            if s is None:
                body.append(text(833, y, tr("No scoped result", "集計なし"), "summary", "end"))
                continue
            rate = percent(s["numerator"], s["denominator"]) if s["complete"] else "—"
            label = f"{s['numerator']:,}/{s['denominator']:,} ({rate})"
            body.append(text(425, y, label, "summary", "end"))
            obs = " / ".join(map(str, metrics(s)))
            body.append(text(833, y, f"{obs} · {len(s['not_applicable'])}", "summary", "end"))
        body.append(text(47, 809 + extra + scope_extra, tr("D/O are interpretation observations, not passes. — = incomplete scope.",
                                     "D/Oは解釈の観測であり合格ではありません。— は欠測。")))
    body.append("</svg>")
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
    info = details(args.results, run)
    charts = args.history / "charts"
    charts.mkdir(parents=True, exist_ok=True)
    for language in ("en", "ja"):
        (charts / f"suite-progress.{language}.svg").write_text(
            render(run, coverage, rows, language, info), encoding="utf-8")


if __name__ == "__main__":
    main()

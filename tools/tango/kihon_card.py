"""基本単語カード（途中から入った子に1回渡す）pdf/tango_ao_kihon_card.pdf を作る。

  python3 tools/tango/kihon_card.py

単語は kihon.py の CORE（青のセット1〜3 ＋ be動詞・do・have・can の形 ＋ 疑問詞）。A4 1枚。
"""
import html
import json
from pathlib import Path

from playwright.sync_api import sync_playwright

import kihon

HERE = Path(__file__).resolve().parent
OUT = HERE.parent.parent / "pdf" / "tango_ao_kihon_card.pdf"
yomi = json.loads((HERE / "yomi.json").read_text(encoding="utf-8"))
esc = lambda s: html.escape(s or "")

VERB = ["am", "is", "are", "be", "was", "were", "do", "does", "did", "have", "has", "had", "can", "not"]
WH = ["what", "who", "where", "when", "how", "which", "why"]
core = kihon.CORE
key = lambda r: r["en"].lower().rstrip(".")
groups = [
    ("人・もの（だれ・なに）", [r for r in core if r["pos"].startswith("代") and key(r) not in WH]),
    ("be動詞・do・have・can", sorted([r for r in core if key(r) in VERB], key=lambda r: VERB.index(key(r)))),
    ("たずねる言葉（疑問詞）", sorted([r for r in core if key(r) in WH], key=lambda r: WH.index(key(r)))),
]
used = {r["en"] for _, g in groups for r in g}
groups.append(("そのほかの単語", [r for r in core if r["en"] not in used]))

def table(rs):
    return "<table>" + "".join(
        f'<tr><td class="e">{esc(r["en"])}</td><td class="y">{esc(yomi.get(r["en"], ""))}</td><td class="j">{esc(r["ja"])}</td></tr>'
        for r in rs) + "</table>"

# 2段組み（ブラウザが左右に分ける）
col = lambda gs: "".join(f'<h2>{esc(t)}</h2>{table(rs)}' for t, rs in gs)

CSS = """
@page { size: A4; margin: 9mm 11mm; }
body { font-family: 'Noto Sans CJK JP', sans-serif; color: #222; margin: 0; }
.head { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.5px solid #2b6cb0; padding-bottom: 4px; margin-bottom: 6px; }
h1 { font-size: 18pt; margin: 0; } .sub { font-size: 9pt; color: #555; }
.name { font-size: 10.5pt; } .name span { display: inline-block; border-bottom: 1px solid #333; width: 40mm; }
.cols2 { columns: 2; column-gap: 7mm; }
h2 { break-after: avoid; } tr { break-inside: avoid; }
h2 { font-size: 10.5pt; margin: 5px 0 2px; color: #fff; background: #2b6cb0; border-radius: 3px; padding: 1px 6px; }
table { border-collapse: collapse; width: 100%; }
td { border-bottom: 1px solid #ddd; padding: 0.6px 3px; font-size: 8.8pt; vertical-align: top; line-height: 1.25; }
td.e { font-family: "Liberation Sans", Arial, sans-serif; font-weight: 700; font-size: 10.5pt; white-space: nowrap; width: 21mm; }
td.y { color: #888; font-size: 7.5pt; white-space: nowrap; width: 17mm; }
"""
doc = (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>'
       f'<div class="head"><div><h1>基本単語カード</h1><div class="sub">英文によく出る{len(core)}語。手元に置いて、わからない単語があったら見よう。'
       f'（青のセット1〜3の単語＋be動詞・do・have・can・たずねる言葉）</div></div><div class="name">名前 <span></span></div></div>'
       f'<div class="cols2">{col(groups)}</div></body></html>')

with sync_playwright() as p:
    b = p.chromium.launch(); pg = b.new_page(); pg.set_content(doc)
    pg.pdf(path=str(OUT), format="A4", print_background=True); b.close()
print("done", OUT, {t: len(rs) for t, rs in groups})

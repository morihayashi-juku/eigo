"""中3（青＋緑＋熟語）のセットのプリントと解答を作る（12/24）。

  python3 tools/tango/print_chu3.py 5      … セット5
  python3 tools/tango/print_chu3.py         … 全セット

pdf/tango_c3_{2けた}.pdf（5ページ）と pdf/tango_c3_{2けた}_answers.pdf（解答）を書き出す。
ページの順は青と同じ：①前のセットの単語テスト → ②④リスト → ③テスト → ⑤フラッシュ解答用紙 → ⑥英文7つ（＋ヒント欄）。
青とちがうところ：1セット30〜31語なのでリストとテストを小さめにする／③は「英語→意味」に「意味→英語（つづり）」5問をまぜる。
単語とセット分けは data/tango.json の中3（build_data.py が chu3_words.json から作る）。英文は sentences_chu3.json。
"""
import html
import json
import random
import re
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
sys.path.insert(0, str(HERE))
import kihon  # noqa: E402

L = next(l for l in json.loads((ROOT / "data" / "tango.json").read_text(encoding="utf-8"))["lists"] if l["id"] == "chu3")
SETS = L["sets"]
NSET = len(SETS)
SENT = json.loads((HERE / "sentences_chu3.json").read_text(encoding="utf-8"))
esc = lambda s: html.escape(s or "")
N_SPELL = 5  # ③で つづりを書く問題の数

CSS = """
@page { size: A4; margin: 11mm 13mm; }
* { box-sizing: border-box; }
body { font-family: 'Noto Sans CJK JP', sans-serif; color: #222; margin: 0; }
.page { page-break-after: always; }
.page:last-child { page-break-after: auto; }
.head { display: flex; justify-content: space-between; align-items: flex-end; border-bottom: 2.5px solid #b7791f; padding-bottom: 4px; margin-bottom: 7px; }
.title { font-size: 17pt; font-weight: 700; } .sub { font-size: 9.5pt; color: #555; margin-top: 1px; }
.name { font-size: 10.5pt; text-align: right; line-height: 1.8; } .name span { display: inline-block; border-bottom: 1px solid #333; width: 40mm; }
.tag { display: inline-block; background: #b7791f; color: #fff; border-radius: 4px; padding: 1px 8px; font-size: 10pt; margin-right: 6px; }
.tag.g { background: #2f855a; } .tag.b { background: #2c7a7b; } .tag.o { background: #c05621; } .tag.p { background: #6b46c1; }
.note { font-size: 9.5pt; color: #444; margin: 3px 0 6px; }
table { border-collapse: collapse; width: 100%; }
.list td { border-bottom: 1px solid #bbb; padding: 0 5px; height: 7.9mm; vertical-align: middle; }
.list .no { width: 9mm; color: #888; font-size: 8.5pt; text-align: center; }
.list .en { width: 58mm; font-weight: 700; line-height: 1.1; }
.list .yo { width: 34mm; font-size: 7.8pt; color: #666; line-height: 1.15; }
.list .ja { font-size: 10pt; border-left: 2px dashed #999; padding-left: 8px; line-height: 1.25; }
.kind { font-size: 7.5pt; color: #b7791f; }
.cols { display: flex; gap: 6mm; } .cols > div { flex: 1; }
.test td { border-bottom: 1px solid #bbb; vertical-align: top; padding: 2.2mm 3px 0; }
.test .q { font-size: 8.5pt; color: #888; width: 7mm; }
.test .en { font-weight: 700; line-height: 1.15; }
.test .en small { display: block; font-size: 7.5pt; font-weight: 400; color: #777; }
.test .chk { width: 8mm; text-align: center; }
.box { display: inline-block; width: 5.5mm; height: 5.5mm; border: 1.3px solid #555; border-radius: 2px; }
.score { float: right; font-size: 11pt; border: 1.5px solid #333; padding: 2px 10px; border-radius: 4px; }
.sp h4 { font-size: 11pt; margin: 3mm 0 0; }
.sp td { border-bottom: 1px solid #bbb; height: 10mm; vertical-align: top; padding: 2mm 3px 0; font-size: 10.5pt; }
.fl .q { font-size: 13pt; font-weight: 700; color: #2c7a7b; width: 10mm; }
.sent { margin-bottom: 3.6mm; } .sent .s { font-size: 14pt; font-weight: 600; } .sent .n { font-size: 9pt; color: #666; margin-left: 4px; }
.sent .line { border-bottom: 1px solid #999; height: 10mm; }
.hint { margin-top: 4mm; border-top: 2px dashed #999; padding-top: 2.5mm; }
.hint .ht { font-size: 10pt; font-weight: 700; color: #555; margin-bottom: 1.5mm; } .hint .ht small { font-weight: 400; font-size: 8pt; color: #777; }
.hint .hg { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1.2mm 5mm; font-size: 9pt; color: #444; }
.hint .hg b { font-size: 10.5pt; margin-right: 4px; color: #222; } .hint .hy { font-size: 7.5pt; color: #888; margin-right: 4px; }
.ans td { border-bottom: 1px solid #ddd; padding: 1.2px 4px; font-size: 9pt; line-height: 1.3; } .ans .en { font-weight: 700; width: 36mm; }
h3 { font-size: 11.5pt; margin: 6px 0 3px; }
"""


def head(title, sub, name=True):
    nm = '<div class="name">月　　日<br>名前 <span></span></div>' if name else ""
    return f'<div class="head"><div><div class="title">{title}</div><div class="sub">{sub}</div></div>{nm}</div>'


def fsz(en, sizes):  # 長い熟語ほど小さく
    n = len(en)
    return sizes[0] if n <= 10 else sizes[1] if n <= 16 else sizes[2] if n <= 24 else sizes[3]


def order(n, seed):
    idx = list(range(n)); rnd = random.Random(seed)
    for _ in range(500):
        rnd.shuffle(idx)
        if sum(i == v for i, v in enumerate(idx)) == 0 and sum(b == a + 1 for a, b in zip(idx, idx[1:])) <= 1:
            break
    return idx


# ⑥のヒント：中3の単語（どのセットのものでも）で、今のセットになく、基本単語でもない語
WORD = {}
for x in SETS:
    for w in x["words"]:
        if " " not in w["en"] and "～" not in w["en"]:
            WORD.setdefault(w["en"].lower().rstrip("."), w)


def lookup(t):
    cands = [t]
    if t.endswith("ies"): cands.append(t[:-3] + "y")
    if t.endswith("ied"): cands.append(t[:-3] + "y")
    if t.endswith("es"): cands.append(t[:-2])
    if t.endswith("s"): cands.append(t[:-1])
    if t.endswith("ed"): cands += [t[:-2], t[:-1]]
    if t.endswith("ing"): cands += [t[:-3], t[:-3] + "e"]
    return next((WORD[c] for c in cands if c in WORD), None)


def hints(cur, sentences):
    here = {w["en"].lower().rstrip(".") for w in cur["words"]}
    words_here = " ".join(w["en"].lower() for w in cur["words"])
    out, seen = [], set()
    for s in sentences:
        notes = " ".join(s.get("notes", [])).lower()
        for tok in re.findall(r"[A-Za-z']+", s["en"]):
            for t in kihon.CONTR.get(tok.lower(), [tok.lower()]):
                if t in kihon.SKIP or t in notes or t in kihon.CORE_EN:
                    continue
                w = lookup(t)
                if not w or w["en"].lower().rstrip(".") in here or w["en"].lower() in kihon.CORE_EN:
                    continue
                if re.search(r"\b" + re.escape(t) + r"\b", words_here):  # 今のセットの熟語の中にある語
                    continue
                if w["en"] not in seen:
                    seen.add(w["en"]); out.append(w)
    return out


def build(no):
    cur = SETS[no - 1]
    prev = SETS[no - 2] if no > 1 else SETS[-1]
    rows, prows = cur["words"], prev["words"]
    label = f'中3　セット{no}（No.{cur["from"]}〜{cur["to"]}）　{cur.get("when", "")}'
    plabel = f'中3　セット{prev["no"]}（No.{prev["from"]}〜{prev["to"]}）の単語'
    sent = SENT[str(no)]

    # ②④ リスト
    trs = "".join(
        f'<tr><td class="no">{cur["from"] + i}</td><td class="en" style="font-size:{fsz(w["en"], (14, 12, 10, 9))}pt">{esc(w["en"])}</td>'
        f'<td class="yo">{esc(w.get("yomi", ""))}</td><td class="ja">{esc(w["ja"])}'
        f'{"" if not w.get("kind") else f"<div class=kind>{esc(w["kind"])}</div>"}</td></tr>' for i, w in enumerate(rows))
    p_list = (f'<div class="page">{head("<span class=tag>②④ 覚える</span>英単語リスト", label, name=False)}'
              f'<div class="note">点線のところで右側を折ると、意味がかくれます。かくして言えるか確かめよう。</div><table class="list">{trs}</table></div>')

    # ③ テスト：英語→意味（つづりの5問以外）＋ 意味→英語 5問（1語の単語から）
    rnd = random.Random(no * 7 + 3)
    single = [i for i, w in enumerate(rows) if re.fullmatch(r"[a-z]{3,9}", w["en"]) and not w.get("kind")]
    spell = sorted(rnd.sample(single, min(N_SPELL, len(single))))
    rest = [i for i in range(len(rows)) if i not in spell]
    oA = [rest[k] for k in order(len(rest), no * 100 + 1)]
    oB = order(len(prows), prev["no"] * 100 + 2)

    def en_col(ws, idx, start, h):
        t = ""
        for k, i in enumerate(idx):
            w = ws[i]
            t += (f'<tr style="height:{h}mm"><td class="q">{start + k}</td><td class="en" style="font-size:{fsz(w["en"], (13, 11, 9.5, 8.5))}pt">{esc(w["en"])}'
                  f'<small>{esc(w.get("yomi", ""))}</small></td><td style="width:33mm"></td><td class="chk"><span class="box"></span></td></tr>')
        return f'<table class="test">{t}</table>'

    def two_cols(ws, idx, h):
        half = (len(idx) + 1) // 2
        return f'<div class="cols"><div>{en_col(ws, idx[:half], 1, h)}</div><div>{en_col(ws, idx[half:], half + 1, h)}</div></div>'

    sp_rows = "".join(f'<tr><td class="q" style="width:7mm;color:#888;font-size:8.5pt">{len(oA) + k + 1}</td><td style="width:60mm">{esc(rows[i]["ja"])}</td>'
                      f'<td></td><td class="chk" style="width:8mm;text-align:center"><span class="box"></span></td></tr>' for k, i in enumerate(spell))
    p_test = (f'<div class="page">{head("<span class=\'tag g\'>③ テスト</span>意味を書こう・英語を書こう", label)}'
              f'<div class="note">1〜{len(oA)}は英語の意味を書こう。{len(oA) + 1}〜{len(rows)}は意味を見て英語（つづり）を書こう。まちがえたら□に✓。'
              f'<span class="score">　　　／{len(rows)}</span></div>{two_cols(rows, oA, 11.2)}'
              f'<div class="sp"><h4>意味を見て、英語を書こう</h4><table>{sp_rows}</table></div></div>')
    p_prev = (f'<div class="page">{head("<span class=\'tag p\'>① はじめに</span>前回の単語テスト", plabel)}'
              f'<div class="note">前回（セット{prev["no"]}）覚えた単語です。意味を書こう。まちがえたら□に✓。<span class="score">　　　／{len(prows)}</span></div>'
              f'{two_cols(prows, oB, 15.2)}</div>')

    # ⑤ フラッシュ解答用紙
    n = len(rows); half = (n + 1) // 2
    fcol = lambda a, b: '<table class="test fl">' + "".join(
        f'<tr style="height:15mm"><td class="q">{k}</td><td style="border-bottom:1px solid #bbb"></td><td class="chk"><span class="box"></span></td></tr>' for k in range(a, b + 1)) + "</table>"
    p_flash = (f'<div class="page">{head("<span class=\'tag b\'>⑤ フラッシュ</span>解答用紙", label)}'
               f'<div class="note">画面に出た番号のところに意味を書こう（4つから選ぶときは ア〜エ）。まちがえたら□に✓。<span class="score">　　　／{n}</span></div>'
               f'<div class="cols"><div>{fcol(1, half)}</div><div>{fcol(half + 1, n)}</div></div></div>')

    # ⑥ 英文＋ヒント
    def note(s):
        return f'<span class="n">（注）{esc("　".join(s["notes"]))}</span>' if s.get("notes") else ""
    ss = "".join(f'<div class="sent"><div><span class="s">{k}. {esc(s["en"])}</span>{note(s)}</div><div class="line"></div></div>'
                 for k, s in enumerate(sent, 1))
    hs = hints(cur, sent)
    hint = ("" if not hs else
            '<div class="hint"><div class="ht">ヒント：ほかのセットの単語　<small>わからないときだけ見よう（点線で折ると かくせます）。'
            'I・you・he・my・is・what などは「基本単語カード」を見よう。</small></div><div class="hg">'
            + "".join(f'<div><b>{esc(w["en"])}</b><span class="hy">{esc(w.get("yomi", ""))}</span>{esc(w["ja"])}</div>' for w in hs) + "</div></div>")
    p_sent = (f'<div class="page">{head("<span class=\'tag o\'>⑥ 文章</span>英文の意味を書こう", label)}'
              f'<div class="note">今日覚えた単語を使った文です。日本語の意味を書こう。（注）は、単語リストにない単語です。</div>{ss}{hint}</div>')

    student = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{p_prev}{p_list}{p_test}{p_flash}{p_sent}</body></html>'

    # 解答
    def ans(ws, idx, start=1):
        half = (len(idx) + 1) // 2
        col = lambda part, st: '<table class="ans">' + "".join(
            f'<tr><td style="width:7mm;color:#888">{st + k}</td><td class="en">{esc(ws[i]["en"])}</td><td>{esc(ws[i]["ja"])}</td></tr>' for k, i in enumerate(part)) + "</table>"
        return f'<div class="cols"><div>{col(idx[:half], start)}</div><div>{col(idx[half:], start + half)}</div></div>'
    sa = "".join(f'<tr><td style="width:7mm;color:#888">{k}</td><td>{esc(s["en"])}<br><b>{esc(s["ja"])}</b></td></tr>' for k, s in enumerate(sent, 1))
    answer = (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="page">{head("解答", label, name=False)}'
              f'<h3>① 前回の単語テスト（セット{prev["no"]}の単語）</h3>{ans(prows, oB)}'
              f'<h3>③ テスト（1〜{len(oA)}：意味）</h3>{ans(rows, oA)}'
              f'<h3>③ テスト（{len(oA) + 1}〜{len(rows)}：英語）</h3><table class="ans">'
              + "".join(f'<tr><td style="width:7mm;color:#888">{len(oA) + k + 1}</td><td style="width:60mm">{esc(rows[i]["ja"])}</td><td class="en">{esc(rows[i]["en"])}</td></tr>' for k, i in enumerate(spell))
              + f'</table><h3>⑥ 英文の意味を書こう</h3><table class="ans">{sa}</table></div></body></html>')
    return student, answer


if __name__ == "__main__":
    targets = [int(a) for a in sys.argv[1:]] or list(range(1, NSET + 1))
    with sync_playwright() as p:
        b = p.chromium.launch()
        for no in targets:
            st, an = build(no)
            for suffix, doc in (("", st), ("_answers", an)):
                pg = b.new_page(); pg.set_content(doc)
                pg.pdf(path=str(ROOT / "pdf" / f"tango_c3_{no:02d}{suffix}.pdf"), format="A4", print_background=True); pg.close()
        b.close()
    print("done", targets)

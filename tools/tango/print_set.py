"""英単語回転リスト（青）セットごとのプリントを作る。
使い方: python3 tools/tango/print_set.py 1　（引数なしなら全セット）
pdf/tango_ao_{2けた}.pdf（プリント5ページ）と pdf/tango_ao_{2けた}_answers.pdf（解答1ページ）を書き出す。
"""
import json, random, sys, html
from pathlib import Path
HERE = Path(__file__).resolve().parent
PDF = HERE.parent.parent / 'pdf'
from playwright.sync_api import sync_playwright

SET = int(sys.argv[1]) if len(sys.argv) > 1 else 1
ALL = json.load(open(HERE / 'ao_words.json'))
NSET = max(r['set'] for r in ALL)
PREV = SET - 1 if SET > 1 else NSET
rows = [r for r in ALL if r['set'] == SET]
prows = [r for r in ALL if r['set'] == PREV]
first_no = ALL.index(rows[0]) + 1
pfirst = ALL.index(prows[0]) + 1
yomi = json.load(open(HERE / 'yomi.json'))
sent = json.load(open(HERE / 'sentences.json'))[str(SET)]
sys.path.insert(0, str(HERE))
import kihon                                  # 基本単語カードの単語と、⑥のヒント欄（12/22）

def order(seed, n=None):
    idx = list(range(n if n else len(rows)))
    rnd = random.Random(seed)
    while True:
        rnd.shuffle(idx)
        # 元の並びと同じ位置・同じ隣どうしが少なくなるように
        same = sum(1 for i, v in enumerate(idx) if i == v)
        adj = sum(1 for a, b in zip(idx, idx[1:]) if b == a + 1)
        if same == 0 and adj <= 1:
            return idx

oA = order(SET * 100 + 1)
oB = order(PREV * 100 + 2, len(prows))  # 前回のセットの単語

CSS = """
@page { size: A4; margin: 13mm 14mm; }
* { box-sizing: border-box; }
body { font-family: 'Noto Sans CJK JP', sans-serif; color: #222; margin: 0; }
.page { page-break-after: always; }
.page:last-child { page-break-after: auto; }
.head { display: flex; justify-content: space-between; align-items: flex-end;
        border-bottom: 2.5px solid #2b6cb0; padding-bottom: 5px; margin-bottom: 10px; }
.title { font-size: 19pt; font-weight: 700; }
.sub { font-size: 10pt; color: #555; margin-top: 2px; }
.name { font-size: 11pt; text-align: right; line-height: 1.9; }
.name span { display: inline-block; border-bottom: 1px solid #333; width: 42mm; }
.tag { display: inline-block; background: #2b6cb0; color: #fff; border-radius: 4px;
       padding: 1px 8px; font-size: 10.5pt; margin-right: 6px; }
.tag.g { background: #2f855a; } .tag.b { background: #2c7a7b; }
.test.fl .ln { border-bottom: 1px solid #bbb; }
.test.fl .q { font-size: 15pt; font-weight: 700; color: #2c7a7b; width: 11mm; padding-top: 3mm; } .tag.o { background: #c05621; } .tag.p { background: #6b46c1; }
.note { font-size: 10pt; color: #444; margin: 4px 0 8px; }
table { border-collapse: collapse; width: 100%; }
.list td { border-bottom: 1px solid #bbb; padding: 0 6px; height: 11.2mm; vertical-align: middle; }
.list .no { width: 9mm; color: #888; font-size: 9.5pt; text-align: center; }
.list .en { width: 46mm; white-space: nowrap; font-size: 17pt; font-weight: 700; }
.list .yo { width: 34mm; font-size: 9pt; white-space: nowrap; color: #555; }
.list .ja { font-size: 11.5pt; border-left: 2px dashed #999; padding-left: 10px; }
.list .ps { width: 10mm; font-size: 9pt; color: #777; text-align: center; }
.kind { font-size: 8.5pt; color: #b7791f; }
.cols { display: flex; gap: 6mm; }
.cols > div { flex: 1; }
.test td { border-bottom: 1px solid #bbb; height: 21.5mm; vertical-align: bottom; padding: 0 3px 3px; }
.test .q { font-size: 9pt; color: #888; width: 7mm; vertical-align: top; padding-top: 4mm; }
.test .en { font-size: 15pt; font-weight: 700; vertical-align: top; padding-top: 2.5mm; }
.test .en small { display: block; white-space: nowrap; font-size: 8.5pt; font-weight: 400; color: #777; }
.test .chk { width: 9mm; text-align: center; vertical-align: top; padding-top: 3mm; }
.box { display: inline-block; width: 6mm; height: 6mm; border: 1.3px solid #555; border-radius: 2px; }
.score { float: right; font-size: 12pt; border: 1.5px solid #333; padding: 3px 10px; border-radius: 4px; }
.sent { margin-bottom: 4.5mm; }
.sent .s { font-size: 15.5pt; font-weight: 600; }
.sent .n { font-size: 9.5pt; color: #666; margin-left: 4px; }
.sent .line { border-bottom: 1px solid #999; height: 11mm; }
.hint { margin-top: 6mm; border-top: 2px dashed #999; padding-top: 3mm; }
.hint .ht { font-size: 10.5pt; font-weight: 700; color: #555; margin-bottom: 2mm; }
.hint .ht small { font-weight: 400; font-size: 8.5pt; color: #777; }
.hint .hg { display: grid; grid-template-columns: 1fr 1fr 1fr; gap: 1.5mm 5mm; font-size: 9.5pt; color: #444; }
.hint .hg b { font-size: 11pt; margin-right: 4px; color: #222; }
.hint .hy { font-size: 8pt; color: #888; margin-right: 4px; }
.ans td { border-bottom: 1px solid #ddd; padding: 1.5px 4px; font-size: 9.5pt; line-height: 1.35; }
.ans .en { font-weight: 700; width: 20mm; }
h3 { font-size: 12pt; margin: 8px 0 4px; }
.foot { font-size: 9pt; color: #777; margin-top: 6px; }
"""

def head(title, sub, name=True):
    nm = '<div class="name">月　　日<br>名前 <span></span></div>' if name else ''
    return f'<div class="head"><div><div class="title">{title}</div><div class="sub">{sub}</div></div>{nm}</div>'

def esc(s): return html.escape(s or '')

def fs(en, big, mid, small):
    n = len(en)
    return big if n <= 10 else (mid if n <= 15 else small)

label = f'青　セット{SET}（No.{first_no}〜{first_no + len(rows) - 1}）'
plabel = f'青　セット{PREV}（No.{pfirst}〜{pfirst + len(prows) - 1}）の単語'

# 1. 覚える用リスト
trs = ''
for i, r in enumerate(rows):
    kind = '' if r['kind'] == '単語' else f'<div class="kind">{esc(r["kind"])}</div>'
    trs += (f'<tr><td class="no">{first_no + i}</td><td class="en" style="font-size:{fs(r["en"],17,13,11)}pt">{esc(r["en"])}</td>'
            f'<td class="yo">{esc(yomi.get(r["en"], ""))}</td>'
            f'<td class="ja">{esc(r["ja"])}{kind}</td><td class="ps">{esc(r["pos"])}</td></tr>')
p1 = (f'<div class="page">{head("<span class=tag>②④ 覚える</span>英単語リスト", label, name=False)}'
      f'<div class="note">点線のところで右側を折ると、意味がかくれます。かくして言えるか確かめよう。</div>'
      f'<table class="list">{trs}</table></div>')

def test_page(o, tagcls, tag, title, note, rows=rows, label=label):
    half = (len(o) + 1) // 2
    def col(part, start):
        t = ''
        for k, i in enumerate(part):
            r = rows[i]
            t += (f'<tr><td class="q">{start + k}</td><td class="en" style="font-size:{fs(r["en"],15,12,10.5)}pt;white-space:nowrap">{esc(r["en"])}'
                  f'<small>{esc(yomi.get(r["en"], ""))}</small></td>'
                  f'<td style="width:48mm"></td><td class="chk"><span class="box"></span></td></tr>')
        return f'<table class="test">{t}</table>'
    return (f'<div class="page">{head(f"<span class=\'tag {tagcls}\'>{tag}</span>{title}", label)}'
            f'<div class="note">{note}<span class="score">　　　／{len(o)}</span></div>'
            f'<div class="cols"><div>{col(o[:half], 1)}</div><div>{col(o[half:], half + 1)}</div></div></div>')

p2 = test_page(oA, 'g', '③ テスト', '意味を書こう',
               '英語の意味を書こう。まちがえた単語は右の□に✓。④ではそこを重点的に覚えよう。')
p4 = test_page(oB, 'p', '① はじめに', '前回の単語テスト',
               f'前回（セット{PREV}）覚えた単語です。意味を書こう。まちがえた単語は右の□に✓。', rows=prows, label=plabel)

# 3. 文章問題
ss = ''
for k, s in enumerate(sent, 1):
    n = '　'.join(s.get('notes', []))
    ss += (f'<div class="sent"><div><span class="s">{k}. {esc(s["en"])}</span>'
           f'{f"<span class=n>（注）{esc(n)}</span>" if n else ""}</div><div class="line"></div></div>')
hs = kihon.hints(SET, sent)
hint = ''
if hs:
    hint = ('<div class="hint"><div class="ht">ヒント：前のセットの単語　<small>わからないときだけ見よう（点線で折ると かくせます）。'
            'I・you・he・my・is・what などは「基本単語カード」を見よう。</small></div><div class="hg">'
            + ''.join(f'<div><b>{esc(r["en"])}</b><span class="hy">{esc(yomi.get(r["en"], ""))}</span>{esc(r["ja"])}</div>' for r in hs)
            + '</div></div>')
p3 = (f'<div class="page">{head("<span class=\'tag o\'>⑥ 文章</span>英文の意味を書こう", label)}'
      f'<div class="note">今日覚えた単語を使った文です。日本語の意味を書こう。（注）は、まだ習っていない単語です。</div>'
      f'{ss}{hint}</div>')

# ⑤ フラッシュの解答用紙（順番はフラッシュのたびに変わるので、番号と書く欄だけ。答え合わせはフラッシュの最後の一覧で）
def flash_page():
    n = len(rows)
    half = (n + 1) // 2
    def col(a, b):
        return '<table class="test fl">' + ''.join(
            f'<tr><td class="q">{k}</td><td class="ln"></td><td class="chk"><span class="box"></span></td></tr>'
            for k in range(a, b + 1)) + '</table>'
    return (f'<div class="page">{head("<span class=\'tag b\'>⑤ フラッシュ</span>解答用紙", label)}'
            f'<div class="note">画面に出た番号のところに意味を書こう（4つから選ぶときは ア〜エ）。まちがえたら□に✓。<span class="score">　　　／{n}</span></div>'
            f'<div class="cols"><div>{col(1, half)}</div><div>{col(half + 1, n)}</div></div></div>')

p5 = flash_page()
student = f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body>{p4}{p1}{p2}{p5}{p3}</body></html>'

# 解答
def ans_table(o, rows=rows):
    half = (len(o) + 1) // 2
    def col(part, start):
        return '<table class="ans">' + ''.join(
            f'<tr><td style="width:7mm;color:#888">{start + k}</td><td class="en">{esc(rows[i]["en"])}</td>'
            f'<td>{esc(rows[i]["ja"])}</td></tr>' for k, i in enumerate(part)) + '</table>'
    return f'<div class="cols"><div>{col(o[:half], 1)}</div><div>{col(o[half:], half + 1)}</div></div>'

sa = ''.join(f'<tr><td style="width:7mm;color:#888">{k}</td><td>{esc(s["en"])}<br><b>{esc(s["ja"])}</b></td></tr>'
             for k, s in enumerate(sent, 1))
answer = (f'<html><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="page">'
          f'{head("解答", label, name=False)}'
          f'<h3>① 前回の単語テスト（セット{PREV}の単語）</h3>{ans_table(oB, prows)}'
          f'<h3>③ テスト（意味を書こう）</h3>{ans_table(oA)}'
          f'<h3>⑥ 英文の意味を書こう</h3><table class="ans">{sa}</table>'
          f'<div class="foot">意味は、だいたい合っていれば○にしてOK（例：「私は」「私が」のどちらか一方でも○）。</div>'
          f'</div></body></html>')

out = PDF / f'tango_ao_{SET:02d}'
with sync_playwright() as p:
    b = p.chromium.launch()
    for name, doc in (('', student), ('_answers', answer)):
        pg = b.new_page(); pg.set_content(doc); pg.pdf(path=f'{out}{name}.pdf', format='A4', print_background=True)
    b.close()
print('done', out)

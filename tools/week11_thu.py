"""11週目の木曜（12/17）：10週目の木曜と同じ形。単語をおぼえるのがメイン、語順（3つの箱）がサブの授業プリント（4ページ）＋単語の小テスト

先生の希望（12/9）：木曜も「単語を覚えること」がメイン、「語順（文法）」はサブ。
  1ページ目 単語20個を読む（先生のあと → 先生が英語を言って意味を言う）
  2ページ目 見て → おってかくして → 意味を書く（まちがえやすい12個）
  3ページ目 単語ビンゴ（A・Bの2まい。先生が日本語の意味を言い、英語の単語に ○）
  4ページ目 サブ：語順「だれが → どうする／です → あと」の3つの箱（4問）
小テスト（A4に上下2人分）：今週の15個＋これまでの単語5個＝20問、意味を書く。7〜8割（14〜16点）なら来週25個、半分以下（10点以下）なら15個。

  python3 tools/week11_thu.py
"""
from eigolib import cn, esc, header, html_doc, rb, sec, shuffled, write_pdfs
from week11 import MEAN, NEW, QS, boxes, en_cards, BOX_CSS

W = 11
TITLE = "単語20個をおぼえよう ②"
UNIT = "単語メイン ＋ 語順（3つの箱）"
# これまでの単語5個＝10週目の単語から（まちがえた単語がわかったら入れかえる）
OLD5 = [("go", "行く"), ("write", "書く"), ("open", "開ける"), ("come", "来る"), ("big", "大きい")]
MEAN2 = MEAN | dict(OLD5)

CSS = """<style>
table.wl { width: 100%; border-collapse: collapse; font-size: 10.4pt; }
table.wl td { border: 1px solid #c7ced6; padding: .4mm 3mm; height: 9.8mm; }
table.wl td.w { font-family: "Liberation Sans", sans-serif; font-weight: 700; font-size: 17pt; }
table.wl td.b { color: #9aa3ad; letter-spacing: 1.4mm; width: 30mm; text-align: center; font-size: 11pt; }
table.wl th { background: #eef1f5; font-size: 8pt; padding: 1mm; border: 1px solid #c7ced6; }
table.lc { width: 100%; border-collapse: collapse; }
table.lc td { border: 1px solid #c7ced6; height: 14.4mm; padding: 0 2.4mm; font-size: 11pt; }
table.lc td.w { font-family: "Liberation Sans", sans-serif; font-weight: 700; font-size: 17pt; width: 36mm; }
table.lc td.m { width: 34mm; border-right: 2.4px dashed #e8711a; }
table.lc td.wr { font-weight: 700; }
table.lc th { background: #eef1f5; font-size: 8.4pt; padding: 1.2mm; border: 1px solid #c7ced6; }
table.lc th.fold { border-right: 2.4px dashed #e8711a; color: #e8711a; }
.bingo { display: grid; grid-template-columns: repeat(4, 1fr); border: 2px solid #333; }
.bingo div { border: 1px solid #9aa3ad; height: 30mm; display: flex; align-items: center; justify-content: center;
  font-family: "Liberation Sans", sans-serif; font-weight: 700; font-size: 15pt; text-align: center; }
.bingo .free { background: #fdebdf; font-family: "Noto Sans CJK JP", sans-serif; font-size: 11pt; color: #c2410c; }
.bcard h3 { margin: 0 0 1.4mm; font-size: 12pt; }
.call { border: 1px solid #c7ced6; border-radius: 2mm; padding: 2mm 3mm; font-size: 8.6pt; color: #5d6670; }
.qz { display: grid; grid-template-columns: 1fr 1fr; grid-auto-flow: column; grid-template-rows: repeat(10, auto); gap: 0 6mm; }
.qi { display: grid; grid-template-columns: 6mm 26mm 1fr; align-items: end; column-gap: 1.6mm; min-height: 9.4mm; }
.qi .en { font-size: 14pt; font-weight: 700; }
.qi .ln { border-bottom: 1px solid #555; height: 7mm; display: flex; align-items: flex-end; padding: 0 1mm .4mm; font-size: 10pt; font-weight: 700; }
</style>"""


def hd(i):
    return header("thu", "木曜<br>じゅぎょう", W, UNIT, f"（{i}/4）", TITLE)


def p_words():
    half = 10
    rows = lambda ws: "".join(f'<tr><td class="w">{esc(w)}</td><td>{esc(r)}</td><td>{esc(m)}</td><td class="b">□□□</td><td class="b">□□□</td></tr>' for w, r, m, _ in ws)
    head = "<tr><th>英語</th><th>読み</th><th>意味</th><th>読めた</th><th>意味が言えた</th></tr>"
    return f"""<div class="page thu">{CSS}{BOX_CSS}{hd(1)}
{sec("1", "単語20個：先生のあとについて読もう → 先生が英語を言ったら、意味を言おう", "できたら □ にチェック（3回まで）")}
<table class="wl">{head}{rows(NEW)}</table>
<div class="tip" style="border:1.6px dashed #2c7a52;border-radius:3mm;padding:3mm 4mm;font-size:10.4pt;line-height:1.9">
<b>おぼえかたのコツ</b>：① 声に出して読む → ② 意味を言う → ③ 意味を見ないで言えるか ためす。<b>言えなかった単語に ○</b> をつけておこう。宿題の火曜日にもう一度出てくるよ。</div>
</div>"""


LC = ["close", "ride", "draw", "picture", "jump", "sit", "stand", "meet", "visit", "teach", "cut", "small"]


def p_lookcover():
    order = shuffled(LC, "lc", keep_not_first=True)
    rows = "".join(f'<tr><td class="w">{rb(w)}</td><td class="m">{esc(MEAN[w])}</td><td class="wr"><span class="fill">{esc(MEAN[w])}</span></td></tr>' for w in order)
    return f"""<div class="page thu">{hd(2)}
{sec("2", "見て → おってかくして → 意味を書こう", "オレンジの点線で うしろにおると、意味がかくれる。書いたら開いて丸つけ")}
<table class="lc"><tr><th>英語（声に出して読む）</th><th class="fold">意味（見ておぼえる）</th><th>意味を書く（かくしてから）</th></tr>{rows}</table>
<div class="small" style="margin-top:2mm">まちがえた単語は、もう一度 声に出して読んでから、右のあいているところに もう一度書こう。</div>
</div>"""


def bingo_card(seed, label):
    ws = shuffled([w for w, *_ in NEW], seed)[:15]
    cells = ws[:7] + ["FREE"] + ws[7:]
    html = "".join(('<div class="free">フリー</div>' if w == "FREE" else f"<div>{rb(w)}</div>") for w in cells)
    return f'<div class="bcard"><h3>ビンゴ {label}</h3><div class="bingo">{html}</div></div>'


def p_bingo():
    call = "・".join(f"{m}" for m in shuffled([m for _, _, m, _ in NEW], "call"))
    return f"""<div class="page thu">{hd(3)}
{sec("3", "単語ビンゴ：先生が日本語の意味を言うよ。その英語の単語を見つけて ○", "たて・よこ・ななめ、4つそろったらビンゴ！ 1人1まい（A か B）")}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:6mm">{bingo_card("bA", "A")}{bingo_card("bB", "B")}</div>
<div class="call"><b>先生用：読み上げる順（例）</b>　{esc(call)}<br>
○ をつけた単語を、ビンゴのあとに声に出して読もう。読めなかったら ×。</div>
<div style="font-size:10pt">ビンゴになった数：　Ａ <span class="blank"></span>　　Ｂ <span class="blank"></span></div>
</div>"""


def p_order():
    return f"""<div class="page thu">{hd(4)}
{sec("4", "語順：英語は「だれが → どうする／です → あと」", "サブ。先生といっしょに")}
{boxes([rb("I"), rb("ride"), rb("my bike.")], big=True, show=True)}
<div style="font-size:9.6pt;line-height:1.8">日本語は「わたしは　わたしの自転車に　乗ります。」→ 英語は「どうする（ride）」が<b>2番目</b>。am・are・is（です）も2番目の箱に入るよ。</div>
{sec("5", "英語のカードを、3つの箱に入れよう", "カードの記号（ア・イ・ウ）を箱に書く → 声に出して読む")}
<div style="display:grid;gap:3mm">{en_cards([QS["draw"], QS["visit"], QS["small"], QS["close"]], "o")}</div>
</div>"""


def quiz_half():
    ws = shuffled([w for w, *_ in NEW], "qz")[:15] + [w for w, _ in OLD5]
    ws = shuffled(ws, "qz2", keep_not_first=True)
    items = "".join(f'<div class="qi">{cn(i)}<span class="en">{rb(w)}</span><span class="ln"><span class="fill">{esc(MEAN2[w])}</span></span></div>'
                    for i, w in enumerate(ws, 1))
    h = header("thu", "木曜<br>小テスト", W, "単語の小テスト", "何も見ないで・意味を書こう（つづりは書かない）", "単語20問テスト")
    return f"""<div class="half">{h}
<div class="small">声に出して読んでから書こう。今週の単語15個 ＋ これまでの単語5個。</div>
<div class="qz">{items}</div>
<div class="scorebox">点数 <span class="blank"></span> / 20</div></div>"""


if __name__ == "__main__":
    pages = [p_words(), p_lookcover(), p_bingo(), p_order()]
    q = quiz_half()
    quiz = [f'<div class="page thu">{CSS}{q}<div class="cut"><span>きりとり</span></div>{q}</div>']
    write_pdfs({"w11_9_Thu_tango.pdf": html_doc(pages), "w11_10_Thu_tango_answers.pdf": html_doc(pages + quiz, answers=True),
                "w11_2_Thu_quiz.pdf": html_doc(quiz)})

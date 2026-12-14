"""新しく入った子 n04 の授業プリント「三人称単数をもう一度」（木 12/17）。

n03（12/3）の記録「まだ三人称単数が何かを覚えていない」から、同じ4ページの形で単語・文を変えてもう一度。
見分け → s のつけ方 → 主語をかえて書く・does の否定文と疑問文 → まとめ。n03_lesson.py をコピーしてデータを書きかえた。

  python3 tools/n04_lesson.py          → pdf/n04_sanshou2.pdf, pdf/n04_sanshou2_answers.pdf
  python3 tools/n04_lesson.py --html   → 確認用 HTML も tools/out/ に
"""
from __future__ import annotations

import html
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
PDF_DIR = ROOT / "pdf"
OUT = "n04_sanshou2"
FOOT = "中1英語　三人称単数をもう一度（n04）"


def esc(s: str) -> str:
    return html.escape(str(s), quote=True)


# ---------------------------------------------------------------- 部品
def ch(*opts, ok: str) -> str:
    """( A / B ) の2択。こたえでは正解を赤丸で囲む。"""
    assert ok in opts, (opts, ok)
    inner = " / ".join(f'<span class="o{" c" if o == ok else ""}">{esc(o)}</span>' for o in opts)
    return f'<span class="par">( {inner} )</span>'


def bg(ok: str) -> str:
    return ch("be動詞", "一般動詞", ok={"be": "be動詞", "do": "一般動詞"}[ok])


def line(answer: str, label: str = "", short: bool = False) -> str:
    lab = f'<span class="lab">{esc(label)}</span>' if label else ""
    return (f'<div class="ln{" short" if short else ""}">{lab}<div class="u"><span class="a">{esc(answer)}</span></div></div>')


def sec(n: int, text: str, s: str = "") -> str:
    return (f'<div class="sec"><span class="n">{n}</span><span>{text}</span>'
            + (f'<span class="s">{s}</span>' if s else "") + "</div>")


def item(no: int, body: str, after: str = "") -> str:
    return f'<div class="it"><span class="no">{no}.</span><div class="b"><div class="q">{body}</div>{after}</div></div>'


def side_box(title: str, body: str, cls: str = "") -> str:
    return f'<div class="box {cls}"><div class="bt">{title}</div>{body}</div>'


def words(ws) -> str:
    rows = "".join(f'<span class="en we">{esc(e)}</span><span>{esc(r)}　{esc(j)}</span>' for e, r, j in ws)
    return f'<div class="box plain"><div class="bt">使う単語</div><div class="wl">{rows}</div></div>'


def page(no: int, title: str, sub: str, left: str, side: str) -> str:
    return f"""<div class="page">
<div class="hd"><span class="tag">三人称単数<br>{no}</span>
<div class="tt"><div class="ttl">{esc(title)}</div><div class="sub">{esc(sub)}</div></div>
<div class="nm"><div>月　　日（　）</div><div>名前</div></div></div>
<div class="main"><div class="left">{left}</div><div class="side">{side}</div></div>
<div class="foot">{FOOT}　{no}／4</div></div>"""



# ---------------------------------------------------------------- 1ページ目：三人称単数ってなに？
P1_OX = [("he", "○"), ("you", "×"), ("my brother", "○"), ("they", "×"), ("Mai", "○"), ("I", "×"),
         ("my dog", "○"), ("we", "×"), ("Ken and I", "×"), ("it", "○"), ("your mother", "○"), ("Aya and Mai", "×")]
P1_WHO = [  # (A, B, s がつくほう, うしろ)
    ("You", "Ken", "Ken", "plays the piano."),
    ("She", "They", "She", "has a cat."),
    ("We", "My mother", "My mother", "makes lunch."),
    ("He", "I", "I", "like dogs."),
    ("They", "Aya", "Aya", "goes to school."),
    ("My sister", "You and I", "You and I", "study math."),
]


def p1() -> str:
    ox = "".join(f'<div class="oxi"><span class="no">({i})</span><span class="en big">{esc(s)}</span>'
                 f'<span class="ob"><span class="a">{a}</span></span></div>' for i, (s, a) in enumerate(P1_OX, 1))
    who = "".join(item(i, f'<span class="en big">{ch(a, b, ok=ok)} {esc(rest)}</span>')
                  for i, (a, b, ok, rest) in enumerate(P1_WHO, 1))
    left = (sec(1, "主語が「三人称単数」なら ○，ちがえば × を書こう。", "I と you 以外の「1人・1つ」が三人称単数")
            + f'<div class="ox">{ox}</div>'
            + '<div class="ex"><div class="exh">一般動詞の文では，主語が三人称単数のとき <b>動詞に s</b> がつく</div>'
              '<div class="en exs">I <b>play</b> tennis.<br>They <b>play</b> tennis.<br>Ken <b class="r">plays</b> tennis.　← Ken は三人称単数</div></div>'
            + sec(2, "動詞に s がついている。主語になるのはどっち？ ○ でかこもう。")
            + f'<div class="list tight">{who}</div>')
    side = (side_box("人称ってなに？",
                     '<table class="mt"><tr><th></th><th>1人・1つ</th><th>2人以上</th></tr>'
                     '<tr><td>一人称<br><small>自分</small></td><td>I</td><td>we</td></tr>'
                     '<tr><td>二人称<br><small>相手</small></td><td>you</td><td>you</td></tr>'
                     '<tr><td>三人称<br><small>それ以外</small></td><td class="hl">he / she / it<br>Ken<br>my mother<br>this cat</td><td>they<br>Ken and Mai</td></tr></table>'
                     '<div style="margin-top:1mm">赤いところ＝<b>三人称単数</b></div>')
            + side_box("見分け方", "① I か you？ → ちがう<br>② 2人以上？<br>（and・they・we）→ ちがう<br>③ のこりの1人・1つ → <b>三人称単数</b>", "warn")
            + side_box("be動詞とくらべよう", "be動詞の文で is を使う主語と<br>同じ！<br><span class=\"en\">Ken <b>is</b> tall. / Ken <b>plays</b> ～.</span>")
            + words([("brother", "ブラザー", "兄・弟"), ("piano", "ピアノ", "ピアノ"), ("make", "メイク", "作る"),
                     ("lunch", "ランチ", "昼ごはん"), ("it", "イット", "それ")]))
    return page(1, "三人称単数を見分けよう", "もう一度：主語が「I と you 以外の 1人・1つ」のとき，一般動詞に s がつく", left, side)


# ---------------------------------------------------------------- 2ページ目：s のつけ方
P2_FORM = [("walk", "walks"), ("make", "makes"), ("wash", "washes"), ("do", "does"), ("drink", "drinks"), ("use", "uses"),
           ("study", "studies"), ("have", "has"), ("write", "writes"), ("watch", "watches"), ("go", "goes"), ("play", "plays")]
P2_FILL = [  # (前, 動詞, うしろ, こたえ)
    ("Ken", "wash", "the car.", "washes"),
    ("Mai", "drink", "milk every day.", "drinks"),
    ("We", "walk", "to school.", "walk"),
    ("He", "study", "English.", "studies"),
    ("My mother", "make", "curry.", "makes"),
    ("You", "have", "a bike.", "have"),
]


def p2() -> str:
    vf = "".join(f'<div class="vfi"><span class="no">({i})</span><span class="en big vb">{esc(v)}</span><span class="arr">→</span>'
                 f'<span class="vu"><span class="a">{esc(a)}</span></span></div>' for i, (v, a) in enumerate(P2_FORM, 1))
    fill = "".join(item(i, f'<span class="en big">{esc(a)} <span class="bl wide"><span class="a">{esc(x)}</span></span> {esc(b)}</span>'
                        f'　<span class="yn-tag">（<span class="en">{esc(v)}</span>）</span>')
                   for i, (a, v, b, x) in enumerate(P2_FILL, 1))
    left = (sec(1, "主語が三人称単数のときの形を書こう。", "右の「s のつけ方」を見ながら")
            + f'<div class="vf">{vf}</div>'
            + sec(2, "（　）の動詞を，正しい形にして ＿＿ に書こう。", "主語が三人称単数でなければ，そのままの形")
            + f'<div class="list tight">{fill}</div>')
    side = (side_box("s のつけ方",
                     '<div class="fm"><b>① ふつうは s</b><br><span class="en">play → play<span class="r">s</span>　like → like<span class="r">s</span></span></div>'
                     '<div class="fm"><b>② ch・sh・o で終わる → es</b><br><span class="en">watch → watch<span class="r">es</span><br>go → go<span class="r">es</span>　teach → teach<span class="r">es</span></span></div>'
                     '<div class="fm"><b>③ y で終わる → y を i にして es</b><br><span class="en">study → stud<span class="r">ies</span></span><br>'
                     '<small>※ play は ① のまま（plays）</small></div>'
                     '<div class="fm"><b>④ とくべつ</b><br><span class="en">have → <span class="r">has</span></span></div>')
            + side_box("読み方", '<span class="en">washes</span> ウォッシズ<br><span class="en">does</span> ダズ<br>'
                       '<span class="en">goes</span> ゴウズ<br><span class="en">has</span> ハズ', "warn")
            + words([("walk", "ウォーク", "歩く"), ("wash", "ウォッシュ", "洗う"), ("do", "ドゥー", "する"),
                     ("drink", "ドリンク", "飲む"), ("milk", "ミルク", "牛乳")]))
    return page(2, "s のつけ方をもう一度", "ふつうは s。es・ies・has に気をつける", left, side)


# ---------------------------------------------------------------- 3ページ目：書きかえ・否定文と疑問文
P3_CHANGE = [  # (文, 新しい主語, こたえ)
    ("I walk to school.", "Mai", "Mai walks to school."),
    ("We have a dog.", "Ken", "Ken has a dog."),
    ("You wash the car.", "My father", "My father washes the car."),
    ("I study math.", "She", "She studies math."),
    ("We drink milk.", "My sister", "My sister drinks milk."),
]
P3_NQ = [  # (文, 指示, こたえ1, 答え)
    ("Mai likes cats.", "否定文", "Mai doesn't like cats.", None),
    ("Ken has a bike.", "疑問文（No）", "Does Ken have a bike?", "No, he doesn't."),
    ("My mother makes curry.", "否定文", "My mother doesn't make curry.", None),
    ("Aya studies English.", "疑問文（Yes）", "Does Aya study English?", "Yes, she does."),
]


def p3() -> str:
    chg = "".join(item(i, f'<span class="en big">{esc(s)}</span>　<span class="yn-tag">（<span class="en">{esc(n)}</span> に）</span>', line(a))
                  for i, (s, n, a) in enumerate(P3_CHANGE, 1))
    nq = ""
    for i, (s, k, a, ans) in enumerate(P3_NQ, 1):
        after = line(a)
        if ans:
            yn = ans.split(",")[0]
            after += (f'<div class="ln short"><span class="lab en">— {yn},</span><div class="u"><span class="a">{esc(ans[len(yn) + 2:])}</span></div></div>')
        nq += item(i, f'<span class="en big">{esc(s)}</span>　<span class="yn-tag">→ {k}</span>', after)
    left = (sec(1, "主語を（　）にかえて，文全体を書こう。", "動詞の形もかえる")
            + f'<div class="list">{chg}</div>'
            + sec(2, "否定文・疑問文にしよう。", "n01 でやった doesn't / Does。s はどうなる？")
            + f'<div class="list">{nq}</div>')
    side = (side_box("s は does にお引っこし",
                     '<span class="en">Ken play<span class="r">s</span> tennis.</span><br>'
                     '<span class="en">Ken <span class="r">does</span>n\'t <b>play</b> tennis.</span><br>'
                     '<span class="en"><span class="r">Does</span> Ken <b>play</b> tennis?</span><br>'
                     '<div style="margin-top:1mm">does / doesn\'t を使ったら，<br>動詞は<b>もとの形</b>にもどす</div>', "warn")
            + side_box("もとの形にもどす",
                       '<span class="en">has → have</span><br><span class="en">makes → make</span><br>'
                       '<span class="en">washes → wash</span><br><span class="en">studies → study</span>')
            + side_box("答え方", '<span class="en">Does Aya ～? → she does / she doesn\'t</span><br>'
                       '<span class="en">Does Ken ～? → he does / he doesn\'t</span>')
            + words([("car", "カー", "車"), ("father", "ファーザー", "父"), ("math", "マス", "数学"),
                     ("cat", "キャット", "ねこ")]))
    return page(3, "主語をかえて書こう", "三人称単数にしたら s。否定文・疑問文は does", left, side)


# ---------------------------------------------------------------- 4ページ目：まとめ
P4_FIX = [
    ("Mai walk to school.", "walk", "Mai walks to school."),
    ("Ken washs the car.", "washs", "Ken washes the car."),
    ("We has a cat.", "has", "We have a cat."),
    ("Does he plays tennis?", "plays", "Does he play tennis?"),
    ("My sister is studies math.", "is", "My sister studies math."),
]
P4_JE = [
    ("わたしの兄は毎日牛乳を飲みます。", "My brother drinks milk every day.", None),
    ("ケンは自転車を持っていません。", "Ken doesn't have a bike.", None),
    ("アヤは歩いて学校へ行きます。", "Aya walks to school.", None),
    ("あなたのお母さんはカレーを作りますか。 ― いいえ，作りません。", "Does your mother make curry?", "No, she doesn't."),
]
CHECK = [
    "三人称単数を見分けられた（I と you 以外の1人・1つ）",
    "s・es・ies・has を正しく書けた",
    "doesn't / Does のあと，動詞をもとの形にもどせた",
    "三人称単数でない主語（I・we・they）に s をつけなかった",
]


def p4() -> str:
    fix = ""
    for i, (w, mark, ok) in enumerate(P4_FIX, 1):
        shown = esc(w).replace(esc(mark), f'<span class="mk">{esc(mark)}</span>', 1)
        fix += item(i, f'<span class="en big">{shown}</span>', line(ok, "正しくは"))
    je = ""
    for i, (jp, en, a) in enumerate(P4_JE, 1):
        after = line(en)
        if a:
            yn = a.split(",")[0]
            after += (f'<div class="ln short"><span class="lab en">— {yn},</span><div class="u"><span class="a">{esc(a[len(yn) + 2:])}</span></div></div>')
        je += item(i, f'<span class="jp">{esc(jp)}</span>', after)
    chk = "".join(f"<div>□ {esc(c)}</div>" for c in CHECK)
    left = (sec(1, "まちがいが1つずつある。正しい文を書こう。")
            + f'<div class="list">{fix}</div>'
            + sec(2, "日本語を英語にしよう。")
            + f'<div class="list">{je}</div>'
            + sec(3, "ふりかえり　できたら □ に ✓")
            + f'<div class="chk">{chk}</div>')
    side = (side_box("書く前に3つチェック",
                     '<div class="st">① be動詞？ 一般動詞？</div><div class="ar">▼</div>'
                     '<div class="st">② 主語は三人称単数？</div><div class="ar">▼</div>'
                     '<div class="st">③ 否定文・疑問文？<br><small>→ does を使って動詞はもとの形</small></div>')
            + side_box("よくあるまちがい", '<div class="ng en">× Ken washs ～ → washes<br>× She studys ～ → studies<br>'
                       '× We has ～ → have<br>× Does he plays → play<br>× Mai is walks → walks</div>', "warn")
            + words([("every day", "エヴリ デイ", "毎日"), ("bike", "バイク", "自転車"), ("walk to school", "ウォーク トゥ スクール", "歩いて学校へ行く"),
                     ("curry", "カレー", "カレー")]))
    return page(4, "まとめ", "まちがい直しと英作文", left, side)


EXTRA_CSS = r"""
.ox { display: grid; grid-template-columns: repeat(3, 1fr); gap: 2mm 3mm; padding-left: 6.4mm; }
.oxi { display: flex; align-items: center; gap: 1.2mm; white-space: nowrap; }
.oxi .big { font-size: 10.6pt; }
.oxi .no { font-size: 8.6pt; color: #444; }
.oxi .ob { margin-left: auto; flex: none; width: 8mm; height: 7.4mm; border: 1px solid #555; border-radius: 1.4mm; display: inline-flex; align-items: center; justify-content: center; }
.oxi .ob .a { font-size: 12pt; }
.ex { border: 1.4px solid var(--c); border-radius: 2.4mm; padding: 2mm 3.4mm; margin: 1.4mm 0 0 6.4mm; }
.exh { font-weight: 700; font-size: 9.4pt; margin-bottom: .8mm; }
.exs { font-size: 11pt; line-height: 1.6; }
.vf { display: grid; grid-template-columns: 1fr 1fr; gap: 3mm 6mm; padding-left: 6.4mm; }
.vfi { display: flex; align-items: flex-end; gap: 2mm; }
.vfi .no { font-size: 8.6pt; color: #444; width: 6mm; padding-bottom: .6mm; }
.vfi .vb { width: 16mm; }
.vfi .arr { color: #777; }
.vfi .vu { flex: 1; border-bottom: 1px solid #555; height: 8.4mm; display: flex; align-items: flex-end; padding: 0 1.5mm .6mm; }
.bl.wide { min-width: 26mm; }
.mt td.hl { background: #fde8e4; color: var(--red); font-weight: 700; }
.mt td:first-child, .mt th { white-space: nowrap; }
.mt td small { font-family: "Noto Sans CJK JP"; font-size: 6.6pt; color: #666; }
"""


# ---------------------------------------------------------------- 見た目
CSS = r"""
@page { size: A4; margin: 0; }
* { box-sizing: border-box; }
html, body { margin: 0; padding: 0; }
body { font-family: "Noto Sans CJK JP", sans-serif; color: #1b1f24; font-size: 10pt; line-height: 1.5;
  -webkit-print-color-adjust: exact; print-color-adjust: exact; --c: #2c6e4f; --soft: #eef5f0; --red: #e11d2e; }
.en { font-family: "Liberation Sans", "Noto Sans CJK JP", sans-serif; }
.page { width: 210mm; height: 297mm; padding: 10mm 12mm 9mm; position: relative; overflow: hidden;
  page-break-after: always; break-after: page; display: flex; flex-direction: column; gap: 3mm; }
.page:last-child { page-break-after: auto; break-after: auto; }
.hd { display: flex; align-items: center; gap: 4mm; border-bottom: 2px solid var(--c); padding-bottom: 2.4mm; flex: none; }
.hd .tag { background: var(--c); color: #fff; font-weight: 900; font-size: 8.6pt; line-height: 1.25; padding: 1.4mm 3.2mm; border-radius: 1.8mm; text-align: center; }
.hd .ttl { font-size: 16pt; font-weight: 900; line-height: 1.2; }
.hd .sub { font-size: 7.8pt; color: #5d6670; }
.hd .nm { margin-left: auto; width: 52mm; font-size: 8pt; display: grid; gap: 2.2mm; }
.hd .nm div { border-bottom: 1px solid #333; padding-bottom: .3mm; }
.answers .hd .nm { visibility: hidden; }
.answers .page::before { content: "【こたえ】"; position: absolute; top: 3.4mm; right: 12mm; color: var(--red); font-weight: 900; font-size: 9pt; }
.main { flex: 1; min-height: 0; display: grid; grid-template-columns: 1fr 56mm; gap: 5mm; }
.left { display: flex; flex-direction: column; gap: 2.2mm; min-height: 0; overflow: hidden; }
.side { background: var(--soft); border-left: 2px solid var(--c); border-radius: 0 3mm 3mm 0; padding: 3mm 3mm; display: flex; flex-direction: column; gap: 2.6mm; font-size: 8.2pt; line-height: 1.55; overflow: hidden; }
.foot { position: absolute; bottom: 4mm; right: 12mm; font-size: 7pt; color: #8a939d; }

.sec { display: flex; gap: 2mm; align-items: baseline; font-weight: 700; font-size: 10pt; line-height: 1.4; flex-wrap: wrap; margin-top: 1mm; }
.sec .n { flex: none; display: inline-flex; width: 5.4mm; height: 5.4mm; border-radius: 50%; background: var(--c); color: #fff; font-size: 8.4pt; font-weight: 900; align-items: center; justify-content: center; transform: translateY(.8mm); }
.sec .s { font-weight: 400; font-size: 7.8pt; color: #5d6670; flex-basis: 100%; padding-left: 7.4mm; margin-top: -.6mm; }
.list { display: grid; gap: 2.8mm; padding-left: 1mm; }
.list.tight { gap: 3.6mm; }
.list.ans { gap: 1.8mm; }
.it { display: grid; grid-template-columns: 5.4mm 1fr; align-items: start; }
.it .no { font-size: 9pt; color: #444; padding-top: .5mm; }
.it .q { font-size: 9.6pt; display: flex; flex-wrap: wrap; align-items: baseline; gap: 1mm 2mm; }
.big { font-size: 12pt; }
.jp { font-size: 10pt; }
.par { white-space: nowrap; font-size: 9pt; }
.big .par { font-size: 12pt; }
.o { padding: 0 1.2mm; border-radius: 99px; }
.answers .o.c { box-shadow: 0 0 0 1.4px var(--red); color: var(--red); }
.yn-tag { font-size: 8.4pt; color: #555; }

.ln { display: flex; align-items: flex-end; gap: 2mm; margin-top: .8mm; }
.ln .lab { flex: none; font-size: 7.6pt; color: var(--c); font-weight: 700; width: 11mm; padding-bottom: .8mm; }
.ln .lab.en { font-size: 10.5pt; color: #1b1f24; font-weight: 400; width: auto; }
.ln .u { flex: 1; border-bottom: 1px solid #555; height: 10.6mm; display: flex; align-items: flex-end; padding: 0 1.5mm .6mm; }
.ln.short .u { flex: 0 0 56mm; height: 9.4mm; }
.a { visibility: hidden; font-family: "Liberation Sans", "Noto Sans CJK JP", sans-serif; font-size: 11pt; color: var(--red); font-weight: 700; }
.answers .a { visibility: visible; }
.bl { display: inline-block; min-width: 20mm; border-bottom: 1px solid #333; text-align: center; }
.bl .a { font-size: 11pt; }
.pool { border: 1px dashed #9aa3ad; border-radius: 2mm; padding: 1mm 3mm; font-size: 11pt; text-align: center; letter-spacing: .02em; margin-left: 6.4mm; }
.mk { }
.answers .mk { text-decoration: underline; text-decoration-color: var(--red); text-decoration-thickness: 1.6px; text-underline-offset: 1mm; }
.cards { display: inline-flex; flex-wrap: wrap; gap: 1.4mm; margin-left: 1mm; }
.card { border: 1px solid #8b949e; border-radius: 1.2mm; padding: 0 2mm; font-size: 11pt; background: #fff; box-shadow: 0 .4mm 0 #c9d0d8; }
.answers .card.x { text-decoration: line-through; text-decoration-color: var(--red); text-decoration-thickness: 1.6px; color: var(--red); }
.chk { border: 1.4px solid var(--c); border-radius: 2.4mm; padding: 2mm 4mm; display: grid; grid-template-columns: 1fr; gap: 1.2mm; font-size: 9.4pt; }

.box { background: #fff; border-radius: 2mm; padding: 2mm 2.6mm; }
.box .bt { color: var(--c); font-weight: 900; font-size: 8.6pt; border-bottom: 1px dashed var(--c); margin-bottom: 1.2mm; }
.box.plain { background: transparent; padding: 0; }
.box.warn { background: #fff4ef; border: 1px solid #f0b8a5; }
.box.warn .bt { color: #c2410c; border-color: #e0a58f; }
.r { color: var(--red); font-weight: 700; }
.yn { display: grid; grid-template-columns: 1fr 1fr; gap: 1.4mm; margin-top: 1.2mm; text-align: center; }
.yn div { border-radius: 1.6mm; padding: 1mm; font-size: 7.8pt; }
.yn .y { background: #fde8e4; } .yn .n { background: #e6eef9; }
.fm { margin-bottom: 1.2mm; font-size: 7.8pt; }
.mt { width: 100%; border-collapse: collapse; font-size: 7.6pt; font-family: "Liberation Sans", "Noto Sans CJK JP", sans-serif; }
.mt th { background: #eef1f5; font-family: "Noto Sans CJK JP"; font-weight: 700; padding: .4mm; }
.mt td { border-top: 1px solid #dde2e8; padding: .6mm .8mm; }
.sw { display: grid; grid-template-columns: auto auto 1fr; gap: .4mm 1.4mm; }
.ng { margin-top: 1mm; color: var(--red); font-size: 8.2pt; }
.st { border: 1px solid var(--c); border-radius: 1.6mm; padding: .8mm 2mm; text-align: center; font-size: 8pt; background: #fff; }
.st small { font-size: 7pt; color: #555; }
.ar { text-align: center; color: var(--c); font-size: 7pt; line-height: 1.2; }
.wl { display: grid; grid-template-columns: auto 1fr; gap: .2mm 2mm; font-size: 7.8pt; }
.we { font-weight: 700; }
"""


def doc(answers: bool) -> str:
    pages = [p1(), p2(), p3(), p4()]
    return (f'<!doctype html><html lang="ja"><head><meta charset="utf-8"><title>n04 三人称単数をもう一度</title><style>{CSS}{EXTRA_CSS}</style></head>'
            f'<body class="{"answers" if answers else ""}">' + "".join(pages) + "</body></html>")


def main():
    keep_html = "--html" in sys.argv
    jobs = {f"{OUT}.pdf": doc(False), f"{OUT}_answers.pdf": doc(True)}
    from playwright.sync_api import sync_playwright
    out_html = Path(__file__).resolve().parent / "out"
    with sync_playwright() as p:
        b = p.chromium.launch()
        pg = b.new_page()
        for name, h in jobs.items():
            if keep_html:
                out_html.mkdir(exist_ok=True)
                (out_html / name.replace(".pdf", ".html")).write_text(h, encoding="utf-8")
            pg.set_content(h, wait_until="load")
            pg.evaluate("document.fonts.ready")
            over = pg.evaluate("""() => [...document.querySelectorAll('.page, .left, .side')]
                .map(e=>[e.className, e.scrollHeight - e.clientHeight]).filter(x=>x[1]>1)""")
            if over:
                print(f"  !! {name}: はみ出し {over}")
            pg.pdf(path=str(PDF_DIR / name), format="A4", print_background=True,
                   margin={"top": "0", "bottom": "0", "left": "0", "right": "0"})
            print("  wrote", name)
        b.close()


if __name__ == "__main__":
    main()

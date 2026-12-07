"""10週目の月曜（12/7）：先生が教える授業「単語20個を読もう」（4ページ・2人とも同じ）

12/4 の方針（単語の意味 → ぼんやり読める → 並び替え）の「単語の意味」と「読む」の回。
並び替え（3つの箱）は木曜のプリント（w10_1_Thu_lesson.pdf）でやるので、ここでは入れない。
「知っている単語に ○ → つなげて、だいたいの意味」という読み方を練習する。

  python3 tools/week10_mon.py
"""
from eigolib import cn, esc, header, html_doc, opt, rb, sec, shuffled, write_pdfs
from week10 import MEAN, NEW

W = 10
TITLE = "単語20個を読もう"
UNIT = "単語の意味と、英文を読む"

CSS = """<style>
table.wl { width: 100%; border-collapse: collapse; font-size: 9.8pt; }
table.wl td { border: 1px solid #c7ced6; padding: .6mm 2mm; height: 12.6mm; font-size: 10.4pt; }
table.wl td.w { font-family: "Liberation Sans", sans-serif; font-weight: 700; font-size: 17pt; }
table.wl td.b { color: #9aa3ad; letter-spacing: 1.2mm; width: 18mm; text-align: center; }
.c3 { display: grid; grid-template-columns: 1fr 1fr; gap: 5mm 6mm; }
.wq { display: grid; grid-template-columns: 6mm 26mm 1fr; align-items: center; column-gap: 1.6mm; min-height: 13mm; font-size: 10.4pt; }
.wq .en, .ww .en { font-size: 16pt; font-weight: 700; }
.ww { display: grid; grid-template-columns: 6mm 26mm 1fr; align-items: end; column-gap: 1.6mm; min-height: 14mm; }
.ww .ln { border-bottom: 1px solid #555; height: 8mm; display: flex; align-items: flex-end; padding: 0 1mm .4mm; font-size: 10.5pt; font-weight: 700; }
.rq { display: grid; grid-template-columns: 6mm 1fr; column-gap: 2mm; row-gap: 1mm; }
.rq .en { font-size: 16pt; }
.rq .ch { font-size: 10pt; margin-left: 4mm; line-height: 1.9; }
.story { border: 1.6px solid #8b6bd1; background: #f6f2fd; border-radius: 3mm; padding: 3mm 5mm; font-size: 15pt; line-height: 2.5; }
.mt { display: grid; grid-template-columns: 6mm 62mm 16mm 1fr; align-items: center; column-gap: 2mm; min-height: 12mm; font-size: 10pt; }
.mt .en { font-size: 14pt; }
.mt .box { border: 1.4px solid #333; border-radius: 1.4mm; height: 9mm; display: flex; align-items: center; justify-content: center; font-weight: 700; font-size: 12pt; }
.tip { border: 1.6px dashed var(--c); border-radius: 3mm; padding: 4mm 5mm; font-size: 11pt; line-height: 2.2; margin-top: 2mm; }
.tip .en { font-size: 15pt; }
</style>"""


def hd(i):
    return header("mon", "月曜<br>じゅぎょう", W, UNIT, f"（{i}/4）先生といっしょに", TITLE)


def word_rows(ws):
    return "".join(f'<tr><td class="w">{esc(w)}</td><td>{esc(r)}</td><td>{esc(m)}</td><td class="b">□□□</td></tr>' for w, r, m, _ in ws)


def choose3(words, seed):
    allm = [m for _, _, m, _ in NEW]
    out = ""
    for i, w in enumerate(words, 1):
        m = MEAN[w]
        ch = shuffled([x for x in allm if x != m], f"{seed}{w}")[:2]
        ch.insert(i % 3, m)
        out += f'<div class="wq">{cn(i)}<span class="en">{rb(w)}</span><span class="par">（ {" ／ ".join(opt(x, x == m) for x in ch)} ）</span></div>'
    return out


def write_mean(words, start):
    return "".join(f'<div class="ww">{cn(i)}<span class="en">{rb(w)}</span><span class="ln"><span class="fill">{esc(MEAN[w])}</span></span></div>'
                   for i, w in enumerate(words, start))


READ_Q = [  # (英文, 正しい意味, まちがいの意味)
    ("I go to school.", "わたしは 学校に 行きます。", "わたしは 学校に 来ます。"),
    ("You open the window.", "あなたは まどを 開けます。", "あなたは まどを 洗います。"),
    ("You sing a song.", "あなたは 歌を 歌います。", "あなたは 手紙を 書きます。"),
    ("I help my friend.", "わたしは 友だちを 手伝います。", "わたしは 友だちに 手紙を書きます。"),
    ("The dog is big.", "その犬は 大きいです。", "その犬は かわいいです。"),
    ("I sleep.", "わたしは ねむります。", "わたしは 走ります。"),
]
STORY = "Hi! I am Taku. I live in Kushima. I have a dog. My dog is cute. I walk to the park. I sing a song."
STORY_Q = [("タクが 住んでいるのは？", ("串間", "公園"), "串間"),
           ("タクの犬は どんな犬？", ("大きい", "かわいい"), "かわいい"),
           ("タクが 公園に行って することは？", ("歌を歌う", "手紙を書く"), "歌を歌う")]
MATCH = [("I run.", "わたしは 走ります。"), ("You wash the dog.", "あなたは その犬を 洗います。"),
         ("I live in Kushima.", "わたしは 串間に 住んでいます。"), ("You come to school.", "あなたは 学校に 来ます。"),
         ("I write a letter.", "わたしは 手紙を 書きます。")]
MATCH2 = [("My dog is big.", "わたしの犬は 大きいです。"), ("I go to the park.", "わたしは 公園に 行きます。"),
          ("You sleep.", "あなたは ねむります。"), ("You walk to school.", "あなたは 学校に 歩いて行きます。"),
          ("I sing a song.", "わたしは 歌を 歌います。")]


def reading():
    out = ""
    for i, (en, ok, ng) in enumerate(READ_Q, 1):
        a, b = (ok, ng) if i % 2 else (ng, ok)
        out += (f'<div class="rq">{cn(i)}<div><div class="en">{rb(en)}</div>'
                f'<div class="ch">{opt("ア", a == ok)} {esc(a)}<br>{opt("イ", b == ok)} {esc(b)}</div></div></div>')
    return out


def matching(pairs=MATCH, seed="mt"):
    MATCH = pairs
    jp = shuffled([j for _, j in MATCH], seed, keep_not_first=True)
    lab = {j: "アイウエオ"[k] for k, j in enumerate(jp)}
    left = "".join(f'<div class="mt">{cn(i)}<span class="en">{rb(e)}</span><span class="box"><span class="fill">{lab[j]}</span></span><span></span></div>'
                   for i, (e, j) in enumerate(MATCH, 1))
    right = "".join(f'<div style="font-size:10.4pt;min-height:8mm"><b>{"アイウエオ"[k]}</b>　{esc(j)}</div>' for k, j in enumerate(jp))
    return f'<div style="display:grid;grid-template-columns:1.25fr 1fr;gap:4mm;align-items:start"><div>{left}</div><div style="border:1px solid #c7ced6;border-radius:2mm;padding:2mm 3mm">{right}</div></div>'


def pages():
    half = 10
    p1 = f"""<div class="page mon">{CSS}{hd(1)}
{sec("1", "今週の単語20個：先生のあとについて読もう", "読めたら □ に1つチェック（3回まで）。宿題と同じ単語")}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:4mm"><table class="wl">{word_rows(NEW[:half])}</table><table class="wl">{word_rows(NEW[half:])}</table></div>
<div class="tip"><b>英文の読みかた</b>：① 知っている単語に ○ をつける → ② ○ の単語の意味をつなげる → ③ だいたいの意味でOK！<br>
れい：{rb("I")} {rb("walk")} {rb("to")} {rb("school.")}　→　I＝わたし、walk＝歩く、school＝学校　→「わたしは 学校に 歩いて行く」かな？</div>
</div>"""
    p2 = f"""<div class="page mon">{hd(2)}
{sec("2", "意味はどれ？ ○ でかこもう", "声に出して読んでから", "1点×10")}
<div class="c3">{choose3(["go", "write", "buy", "open", "help", "come", "sing", "live", "wash", "run"], "c")}</div>
{sec("3", "意味を書こう", "声に出して読んでから。上の問題を見ないで", "1点×10")}
<div class="c3">{write_mean(shuffled(["walk", "sleep", "school", "song", "letter", "window", "dog", "park", "cute", "big"], "w"), 1)}</div>
</div>"""
    p3 = f"""<div class="page mon">{hd(3)}
{sec("4", "英文を読もう：知っている単語に ○ → 意味はどっち？ ア・イ を ○", "ぼんやりでOK", "1点×6")}
<div style="display:grid;gap:3.6mm">{reading()}</div>
</div>"""
    qs = "".join(f'<div class="rq" style="grid-template-columns:6mm 70mm 1fr;align-items:center;font-size:10.4pt">{cn(i)}<span>{esc(q)}</span>'
                 f'<span>（ {opt(a, a == ok)} ／ {opt(b, b == ok)} ）</span></div>' for i, (q, (a, b), ok) in enumerate(STORY_Q, 1))
    p4 = f"""<div class="page mon">{hd(4)}
{sec("5", "お話を読もう：先生といっしょに声に出して読んでから、質問に答えよう", pt="1点×3")}
<div class="story">{rb(STORY)}</div>
<div style="display:grid;gap:2.6mm;padding:0 2mm">{qs}</div>
{sec("6", "英文に合う日本語を えらんで、記号を □ に書こう", pt="1点×5")}
{matching()}
{sec("7", "もう1回！ 英文に合う日本語を えらんで、記号を □ に書こう", pt="1点×5")}
{matching(MATCH2, "mt2")}
<div class="scorebox" style="font-size:12pt">点数 <span class="blank"></span> / 39</div>
</div>"""
    return [p1, p2, p3, p4]


if __name__ == "__main__":
    p = pages()
    write_pdfs({"w10_3_Mon_lesson.pdf": html_doc(p), "w10_4_Mon_answers.pdf": html_doc(p, answers=True)})

"""11週目：「単語20個と並び替え ②」（12/14〜。10週目と同じ形で単語を新しくした）

10週目からの方針（12/4）のまま。12/10 の単語テストの結果はまだ記録がないので、単語は20個のまま。

2人（K・U）の当面の目標：単語の意味を覚える → ぼんやりでも英文が読める → 並び替えができる。
be動詞と一般動詞の区別は後回し（中2までの目標としては残す）。否定文・疑問文は並び替えができてから。

宿題（金〜水の6日分・1日5分・半ページ・A4 3枚）
  金〜月：新しい単語を1日5個（読みと意味を見て3回声に出す）→ 表をかくして意味を書く（今日の5個＋前の日の復習）
  火：まちがえやすい単語（にている単語）＋ 先生が月曜に書きこむ単語
  水：20個のまとめテスト
  英語を見て日本語の意味を書く（つづりは書かせない）。カタカナの読みを付け、声に出してから答える。
  先生が回収して丸つけ（こたえは先生用だけ）。
木曜の授業：並び替え「だれが → どうする／です → あと」の3つの箱。am などの be動詞も、play などの動詞も、2番目の箱。

  python3 tools/week10.py [--html]
"""
import sys

from eigolib import READ, cn, esc, header, html_doc, opt, rb, sec, shuffled, write_pdfs

W = 11
TITLE = "単語20個と並び替え ②"

# ---------------------------------------------------------------- 今週の単語（これまでのプリントに出ていない20個）
NEW = [  # (英語, 読み, 意味, 品詞)
    ("listen", "リッスン", "聞く", "v"), ("close", "クローズ", "閉める", "v"), ("ride", "ライド", "乗る", "v"),
    ("bike", "バイク", "自転車", "n"), ("door", "ドア", "ドア", "n"),
    ("draw", "ドロー", "（絵を）かく", "v"), ("picture", "ピクチャー", "絵", "n"), ("dance", "ダンス", "おどる", "v"),
    ("jump", "ジャンプ", "とぶ", "v"), ("cat", "キャット", "ねこ", "n"),
    ("sit", "シット", "すわる", "v"), ("stand", "スタンド", "立つ", "v"), ("meet", "ミート", "会う", "v"),
    ("visit", "ヴィジット", "訪ねる", "v"), ("house", "ハウス", "家", "n"),
    ("teach", "ティーチ", "教える", "v"), ("cut", "カット", "切る", "v"), ("car", "カー", "車", "n"),
    ("small", "スモール", "小さい", "a"), ("new", "ニュー", "新しい", "a"),
]
for w, r, _, _ in NEW:
    READ.setdefault(w, r)
READ.update({"to": "トゥ", "the": "ザ", "in": "イン", "kushima": "クシマ", "park": "パーク", "school": "スクール", "dog": "ドッグ",
             "big": "ビッグ", "your": "ユア", "go": "ゴー", "come": "カム", "write": "ライト", "open": "オープン", "live": "リヴ"})
OLD = {"write": "書く", "open": "開ける", "come": "来る", "big": "大きい"}  # 火曜のにている単語に使う（10週目の単語）
MEAN = {w: m for w, _, m, _ in NEW} | OLD
DAYS_NEW = [NEW[0:5], NEW[5:10], NEW[10:15], NEW[15:20]]   # 金・土・日・月
REVIEW = [[], ["listen", "bike", "door"], ["draw", "jump", "cat"], ["sit", "meet", "house"]]
TUE = ["draw", "write", "close", "open", "sit", "stand", "meet", "visit", "small", "big"]

# ---------------------------------------------------------------- 宿題
HW_CSS = """<style>
.hw { --c: #a35d0b; --soft: #fbefdc; }
.day { border: 1.6px solid var(--c); border-radius: 3mm; padding: 2.6mm 4mm 3mm; display: flex; flex-direction: column; gap: 1.8mm; flex: 1; }
.dayhd { display: flex; align-items: center; gap: 3mm; }
.dayhd .dn { background: var(--c); color: #fff; font-weight: 900; border-radius: 99px; padding: .3mm 4mm; font-size: 10.5pt; }
.dayhd .dd, .dayhd .ok { font-size: 9pt; } .dayhd .ok { margin-left: auto; }
.hwsec { font-weight: 700; font-size: 9.6pt; display: flex; gap: 2mm; align-items: baseline; }
.hwsec .k { color: var(--c); } .hwsec .s { font-size: 7.8pt; color: #5d6670; font-weight: 400; }
table.nw { width: 100%; border-collapse: collapse; font-size: 9.6pt; }
table.nw td { border: 1px solid #c7ced6; padding: .6mm 2mm; height: 7.6mm; }
table.nw td.w { font-family: "Liberation Sans", sans-serif; font-weight: 700; font-size: 14pt; width: 28mm; }
table.nw td.r { width: 26mm; } table.nw td.b { width: 22mm; color: #9aa3ad; letter-spacing: 1.2mm; text-align: center; }
.wr { display: grid; grid-template-columns: 1fr 1fr; gap: 1.2mm 6mm; }
.wi { display: grid; grid-template-columns: 6mm 25mm 1fr; align-items: end; column-gap: 1.6mm; min-height: 9mm; }
.wi .en { font-size: 14pt; font-weight: 700; }
.wi .ln { border-bottom: 1px solid #555; height: 7mm; display: flex; align-items: flex-end; padding: 0 1mm .4mm; font-size: 10pt; }
.wi .ln .fill { font-weight: 700; }
.blankw { border-bottom: 1px dashed #9aa3ad; height: 7mm; }
.score { margin-left: auto; border: 1.6px solid var(--c); border-radius: 2mm; padding: .6mm 3mm; font-weight: 900; font-size: 10pt; }
</style>"""


def new_table(words):
    rows = "".join(
        f'<tr><td class="w">{esc(w)}</td><td class="r">{esc(r)}</td><td>{esc(m)}</td><td class="b">□□□</td></tr>'
        for w, r, m, _ in words)
    return f'<table class="nw">{rows}</table>'


def write_items(words, start=1):
    out = ""
    for i, w in enumerate(words, start):
        out += (f'<div class="wi">{cn(i)}<span class="en">{rb(w)}</span>'
                f'<span class="ln"><span class="fill">{esc(MEAN[w])}</span></span></div>')
    return out


def blank_items(n, start):
    return "".join(f'<div class="wi">{cn(i)}<span class="blankw"></span><span class="ln"></span></div>'
                   for i in range(start, start + n))


def hw_day(n, dow, body):
    return f"""<div class="day">
<div class="dayhd"><span class="dn">{n}日目（{dow}）</span><span class="dd">やった日　　月　　日</span><span class="ok">□ できた（5分）</span></div>
{body}</div>"""


def new_day(k):
    words = DAYS_NEW[k]
    todays = shuffled([w for w, *_ in words], f"d{k}", keep_not_first=True)
    body = f"""<div class="hwsec"><span class="k">①</span>新しい単語：読みと意味を見ながら、声に出して3回読もう<span class="s">読んだら □ に1つチェック</span></div>
{new_table(words)}
<div class="hwsec"><span class="k">②</span>①の表を手でかくして、意味を書こう<span class="s">声に出して読んでから書く。つづりは書かなくてよい</span></div>
<div class="wr">{write_items(todays + REVIEW[k])}</div>"""
    return hw_day(k + 1, "金土日月"[k], body)


def tue_day():
    body = f"""<div class="hwsec"><span class="k">①</span>にている単語に気をつけて、意味を書こう<span class="s">声に出して読んでから書く</span></div>
<div class="wr">{write_items(TUE)}</div>
<div class="hwsec"><span class="k">②</span>先生が書いた単語の意味を書こう<span class="s">月曜に先生が、まちがえた単語を書いておくよ（なければ空らんでOK）</span></div>
<div class="wr">{blank_items(4, 11)}</div>"""
    return hw_day(5, "火", body)


def wed_day():
    ws = shuffled([w for w, *_ in NEW], "wed", keep_not_first=True)
    body = f"""<div class="hwsec"><span class="k">★</span>20個のまとめテスト：何も見ないで、意味を書こう<span class="s">声に出して読んでから書く</span><span class="score">　　／20</span></div>
<div class="wr" style="grid-auto-flow:column;grid-template-rows:repeat(10,auto)">{write_items(ws)}</div>"""
    return hw_day(6, "水", body)


def homework_pages():
    days = [new_day(0), new_day(1), new_day(2), new_day(3), tue_day(), wed_day()]
    names = ["金・土", "日・月", "火・水"]
    pages = []
    for k in range(3):
        hd = header("thu", "宿題", W, "単語の意味をおぼえよう", f"{k + 1}枚目（{names[k]}）　1日5分・月曜と木曜に持ってこよう", TITLE, dow="　")
        pages.append(f'<div class="page hw">{HW_CSS if k == 0 else ""}{hd}{days[2 * k]}{days[2 * k + 1]}</div>')
    return pages


# ---------------------------------------------------------------- 木曜：並び替え（3つの箱）
BOX_CSS = """<style>
.bx3 { display: grid; grid-template-columns: 1fr 1fr 1.25fr; gap: 2mm; }
.bx { border: 1.8px solid var(--bc); border-radius: 2mm; min-height: 12mm; position: relative; display: flex; align-items: center; justify-content: center;
  font-family: "Liberation Sans", "Noto Sans CJK JP", sans-serif; font-size: 13pt; padding: 3.2mm 1mm 1mm; }
.bx .lb { position: absolute; top: -.2mm; left: 1.6mm; font-family: "Noto Sans CJK JP", sans-serif; font-size: 7pt; font-weight: 700; color: var(--bc); }
.b1 { --bc: #2c7a52; background: #f1f8f4; } .b2 { --bc: #c2410c; background: #fdf3ec; } .b3 { --bc: #2a5ca6; background: #eef3fb; }
.bx .fill { font-size: 13pt; }
.big3 .bx { min-height: 22mm; font-size: 15pt; }
.big3 .bx .lb { font-size: 9.5pt; top: .6mm; }
.nq { display: grid; grid-template-columns: 6mm 1fr; column-gap: 2mm; row-gap: 1.4mm; align-items: start; }
.chips { display: flex; flex-wrap: wrap; gap: 2.4mm; align-items: flex-end; font-size: 10pt; }
.chip { border: 1px solid #8b949e; border-radius: 1.4mm; padding: .2mm 2mm .4mm; background: #fff; box-shadow: 0 .4mm 0 #c9d0d8; }
.chip b { color: #6b7480; margin-right: 1.4mm; font-size: 8.5pt; }
.chip .en { font-size: 13pt; }
.arrow { color: #8b949e; font-size: 10pt; align-self: center; }
.rd { display: grid; grid-template-columns: 6mm 70mm 1fr; column-gap: 2mm; align-items: center; min-height: 12mm; font-size: 10pt; }
.rd .en { font-size: 14pt; }
table.wl { width: 100%; border-collapse: collapse; font-size: 9.4pt; }
table.wl td { border: 1px solid #c7ced6; padding: .4mm 2mm; height: 7.4mm; }
table.wl td.w { font-family: "Liberation Sans", sans-serif; font-weight: 700; font-size: 13pt; }
table.wl td.b { color: #9aa3ad; letter-spacing: 1mm; width: 14mm; text-align: center; }
</style>"""


class Q:
    """並び替え1問：日本語、英語の3つのかたまり（だれが・どうする/です・あと）、日本語のかたまり（だれが・あと・どうする）"""

    def __init__(self, jp_parts, en_parts):
        self.jp_parts = jp_parts      # [だれが, あと, どうする]（日本語の順）
        self.en = en_parts            # [だれが, どうする/です, あと]（英語の順。あとが空なら ""）

    @property
    def jp(self):
        out = ""
        for p in self.jp_parts:
            if p:
                out += (p if p.startswith("です") or not out else " " + p)
        return out


QS = {
    "ride": Q(["わたしは", "わたしの自転車に", "乗ります。"], ["I", "ride", "my bike."]),
    "close": Q(["あなたは", "ドアを", "閉めます。"], ["You", "close", "the door."]),
    "draw": Q(["わたしは", "絵を", "かきます。"], ["I", "draw", "a picture."]),
    "listen": Q(["わたしは", "音楽を", "聞きます。"], ["I", "listen", "to music."]),
    "meet": Q(["あなたは", "わたしの友だちに", "会います。"], ["You", "meet", "my friend."]),
    "visit": Q(["わたしは", "串間を", "訪ねます。"], ["I", "visit", "Kushima."]),
    "teach": Q(["あなたは", "英語を", "教えます。"], ["You", "teach", "English."]),
    "dance": Q(["わたしは", "", "おどります。"], ["I", "dance.", ""]),
    "jump": Q(["あなたは", "", "とびます。"], ["You", "jump.", ""]),
    "small": Q(["わたしのねこは", "小さい", "です。"], ["My cat", "is", "small."]),
    "new": Q(["わたしの自転車は", "新しい", "です。"], ["My bike", "is", "new."]),
    "house": Q(["あなたの家は", "大きい", "です。"], ["Your house", "is", "big."]),
    "car": Q(["その車は", "新しい", "です。"], ["The car", "is", "new."]),
    "cat": Q(["わたしは", "ねこが", "ほしいです。"], ["I", "want", "a cat."]),
    "student": Q(["わたしは", "生徒", "です。"], ["I", "am", "a student."]),
}
LABELS = ["だれが", "どうする／です", "あと"]
KANA = "アイウ"


def boxes(fills, big=False, show=False):
    """show=True は見本（問題の版でも中身を見せる）。ふつうは こたえの版だけ中身が出る"""
    cls = "" if show else "fill"
    cells = "".join(f'<div class="bx b{i + 1}"><span class="lb">{LABELS[i]}</span><span class="{cls}">{f}</span></div>' for i, f in enumerate(fills))
    return f'<div class="bx3{" big3" if big else ""}">{cells}</div>'


def jp_split(qs, seed):
    """日本語のかたまり（ア・イ・ウ）を、3つの箱に入れる（記号を書く）"""
    out = ""
    for n, q in enumerate(qs, 1):
        parts = [p for p in q.jp_parts if p]
        order = shuffled(list(range(len(parts))), f"{seed}{n}") if n > 1 else list(range(len(parts)))
        lab = {idx: KANA[j] for j, idx in enumerate(order)}
        chips = "".join(f'<span class="chip"><b>{lab[i]}</b>{esc(parts[i])}</span>' for i in order)
        # 日本語の順：だれが(0)・あと(1)・どうする(2)／あとが空なら だれが(0)・どうする(1)
        if len(parts) == 3:
            fill = [lab[0], lab[2], lab[1]]
        else:
            fill = [lab[0], lab[1], "（なし）"]
        out += f'<div class="nq">{cn(n)}<div><div class="chips">{chips}</div><div style="margin-top:1.4mm">{boxes(fill)}</div></div></div>'
    return out


def en_cards(qs, seed, copy=False):
    """英語のカード（ア・イ・ウ）を3つの箱に入れる。copy=True なら単語を箱に書き写す"""
    out = ""
    for n, q in enumerate(qs, 1):
        parts = [p for p in q.en if p]
        order = shuffled(list(range(len(parts))), f"{seed}{n}", keep_not_first=True)
        lab = {idx: KANA[j] for j, idx in enumerate(order)}
        chips = "".join(f'<span class="chip"><b>{"" if copy else lab[i]}</b>{rb(parts[i])}</span>' for i in order)
        fill = [(esc(p) if copy else lab[i]) if p else "（なし）" for i, p in enumerate(q.en)]
        out += (f'<div class="nq">{cn(n)}<div><div style="display:flex;gap:4mm;align-items:flex-end;justify-content:space-between">'
                f'<span style="font-size:10pt">{esc(q.jp)}</span><div class="chips">{chips}</div></div>'
                f'<div style="margin-top:1.4mm">{boxes(fill)}</div></div></div>')
    return out


def reading(qs, seed):
    out = ""
    for n, q in enumerate(qs, 1):
        en = " ".join(p for p in q.en if p)
        right = q.jp
        # まちがいの選択肢：「あと」をかえる／動きをかえる
        wrong = {"ride": "わたしは わたしの車に 乗ります。", "draw": "わたしは 絵を 見ます。", "small": "わたしのねこは 大きいです。",
                 "meet": "あなたは わたしの友だちを 教えます。", "close": "あなたは ドアを 開けます。",
                 "new": "わたしの自転車は 小さいです。"}[q.key]
        a, b = (right, wrong) if n % 2 else (wrong, right)
        out += f'<div class="rd">{cn(n)}{rb(en)}<span>{opt("ア", a == right)} {esc(a)}<br>{opt("イ", b == right)} {esc(b)}</span></div>'
    return out


for k, q in QS.items():
    q.key = k


def thu_hd(i):
    return header("thu", "木曜<br>じゅぎょう", W, "並び替え（3つの箱）", f"（{i}/4）", TITLE)


def lesson_pages():
    half = (len(NEW) + 1) // 2
    rows = lambda ws: "".join(f'<tr><td class="w">{esc(w)}</td><td>{esc(r)}</td><td>{esc(m)}</td><td class="b">□□</td></tr>' for w, r, m, _ in ws)
    p1 = f"""<div class="page thu">{BOX_CSS}{thu_hd(1)}
{sec("単語", "今週の20個：先生のあとについて読もう", "読めたら □ にチェック。月曜に読んだ単語")}
<div style="display:grid;grid-template-columns:1fr 1fr;gap:4mm"><table class="wl">{rows(NEW[:half])}</table><table class="wl">{rows(NEW[half:])}</table></div>
<div class="point" style="margin-top:2mm"><span class="lab">ポイント</span>
<div class="big">英語は いつも「だれが → どうする／です → あと」の じゅんばん！</div>
{boxes([rb("I"), rb("play"), rb("tennis.")], big=True, show=True)}
<div style="height:2mm"></div>
{boxes([rb("I"), rb("am"), rb("busy.")], big=True, show=True)}
<div class="why">
<div><span class="ic">!</span><b>日本語とちがう！</b>「わたしは　テニスを　します。」日本語は「どうする」が<b>さいご</b>。英語は「どうする」が<b>2番目</b>。</div>
<div><span class="ic">!</span><b>2番目の箱</b>には、<b>ride・draw・listen</b> のような「どうする」の単語か、<b>am・are・is</b>（です）が入る。</div>
<div><span class="ic">?</span><b>あとの箱</b>には、のこりの単語が入る。「わたしは おどります。」→ {rb("I")} ／ {rb("dance.")} ／（なし）のように、からっぽのときもある。</div>
</div></div>
</div>"""
    p2 = f"""<div class="page thu">{thu_hd(2)}
{sec("1", "日本語を3つに分けて、英語の じゅんばんの箱に入れよう", "カードの記号（ア・イ・ウ）を箱に書く。1番は先生といっしょに")}
<div style="display:grid;gap:3mm">{jp_split([QS["ride"], QS["draw"], QS["small"], QS["visit"], QS["dance"], QS["listen"], QS["cat"], QS["house"]], "j")}</div>
</div>"""
    p3 = f"""<div class="page thu">{thu_hd(3)}
{sec("2", "英語のカードを、3つの箱に入れよう", "カードの記号（ア・イ・ウ）を箱に書く → 英文を声に出して読む")}
<div style="display:grid;gap:3mm">{en_cards([QS["close"], QS["teach"], QS["new"], QS["meet"], QS["student"]], "e")}</div>
</div>"""
    p4 = f"""<div class="page thu">{thu_hd(4)}
{sec("3", "カードの英語を、箱の中に書き写そう", "書けたら、左の箱から声に出して読む")}
<div style="display:grid;gap:3mm">{en_cards([QS["listen"], QS["visit"], QS["car"], QS["jump"]], "c", copy=True)}</div>
{sec("4", "英文を読んで、意味はどっち？ ア・イ を ○", "ぼんやりでOK。知っている単語をつなげて読もう")}
<div style="display:grid;gap:1mm">{reading([QS["ride"], QS["draw"], QS["small"], QS["meet"]], "r")}</div>
</div>"""
    return [p1, p2, p3, p4]


def main():
    les, hw = lesson_pages(), homework_pages()
    f = lambda n: f"w{W}_{n}.pdf"
    write_pdfs({
        f("1_Thu_lesson"): html_doc(les),
        f("6_answers"): html_doc(les, answers=True),
        f("7_homework"): html_doc(hw),
        f("8_homework_answers"): html_doc(hw, answers=True),
    }, keep_html="--html" in sys.argv)


if __name__ == "__main__":
    main()

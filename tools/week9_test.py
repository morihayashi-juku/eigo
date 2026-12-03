"""単元② 否定文の確認テスト（9週目に作成・10問・10分・1人1枚）

単元①の確認テスト（w4_2_Thu_kakunin_test.pdf）と同じ形：問1 見分け3／問2 えらぶ3／問3 まちがい直し2／問4 意味2。
ヒント（be・一般の○、ポイント欄）はなし。10問のうち4問（★）が「好き・ほしい」の問題。
こたえの版にだけ ★ と「★＿/4・それ以外＿/6」の記録らんが出る（どこでまちがえたかを見るため）。

  python3 tools/week9_test.py
"""
from eigolib import DONT, cn, esc, header, html_doc, opt, rb, sec, shuffled, write_pdfs
from week9 import L, UNIT

TITLE = "単元② 否定文の確認テスト"
Q1 = L("want_comp_you", "happy_he", "swim_you")        # ★ 1つ
Q2 = L("tall_she", "like_curry_i", "milk_i")           # ★ 1つ
Q3 = L("want_ramen_i", "like_soccer_you")              # ★ 2つ
Q4 = L("sleepy_she", "english_you")                    # ★ なし
STAR = '<span class="fill" style="margin-left:1.5mm">★</span>'

CSS = """<style>
.kq { display: grid; grid-template-columns: 6mm 1fr 52mm; align-items: center; column-gap: 2mm; font-size: 10.4pt; min-height: 10mm; }
.kc { display: grid; grid-template-columns: 6mm 62mm 1fr; align-items: end; column-gap: 2mm; font-size: 10.4pt; min-height: 14mm; }
.kc .en, .kf .en, .km .en { font-size: 14pt; }
.kf { display: grid; grid-template-columns: 6mm 1fr; column-gap: 2mm; font-size: 10.4pt; }
.km { display: grid; grid-template-columns: 6mm 60mm 1fr; column-gap: 2mm; align-items: center; font-size: 10pt; min-height: 13mm; }
.rec { display: none; }
.answers .rec { display: block; border: 1.6px solid #e11d2e; border-radius: 2mm; padding: 2mm 4mm; color: #e11d2e; font-size: 9.6pt; font-weight: 700; }
</style>"""


def star(x):
    return STAR if x.sukihoshi else ""


def q1():
    return "".join(
        f'<div class="kq">{cn(i)}<span>{esc(x.jp)}{star(x)}</span>'
        f'<span class="par">（ {opt("be動詞＋not", x.kind == "be")} ／ {opt(DONT, x.kind == "do")} ）</span></div>'
        for i, x in enumerate(Q1, 1))


def q2():
    out = ""
    for i, x in enumerate(Q2, 1):
        opts, ok = x.choices3()
        opts = shuffled(opts, f"k2-{i}")
        cells = " ／ ".join(opt(o, o == ok, en=True) for o in opts)
        out += (f'<div class="kc">{cn(i)}<span>{esc(x.jp)}{star(x)}</span>'
                f'<span class="en">{rb(x.subj)} <span class="par">( {cells} )</span> {rb(x.rest)}</span></div>')
    return out


def q3():
    out = ""
    for i, x in enumerate(Q3, 1):
        a, b = (x.en, x.other_wrong()) if i % 2 else (x.other_wrong(), x.en)
        out += (f'<div class="kf">{cn(i)}<div><div style="display:grid;grid-template-columns:66mm 1fr;align-items:end">'
                f'<span>{esc(x.jp)}{star(x)}</span><span class="en"><span class="ng">× </span>{rb(x.wrong())}</span></div>'
                f'<div class="en" style="margin-top:1.6mm">→ <span style="font-size:9.6pt">正しいのは</span>　'
                f'{opt("ア", a == x.en)} {rb(a)}　　{opt("イ", b == x.en)} {rb(b)}</div></div></div>')
    return out


def q4():
    out = ""
    for i, x in enumerate(Q4, 1):
        a, b = (x.pos_jp, x.jp) if i % 2 else (x.jp, x.pos_jp)
        out += (f'<div class="km">{cn(i)}{rb(x.en)}<span>{opt("ア", a == x.jp)} {esc(a)}<br>{opt("イ", b == x.jp)} {esc(b)}</span></div>')
    return out


def page():
    hd = header("thu", "確認<br>テスト", 9, UNIT, "何も見ないでとこう（10分）", TITLE)
    return f"""<div class="page thu">{CSS}{hd}
{sec("1", "否定文にするとき、どっちを使う？ ○ でかこもう", pt="1点×3")}
<div>{q1()}</div>
{sec("2", "日本語に合うほうを ○ でかこもう", pt="1点×3")}
<div style="display:grid;gap:2mm">{q2()}</div>
{sec("3", "次の英文は間違っています。正しいのはどっち？ ○ でかこもう", pt="1点×2")}
<div style="display:grid;gap:4mm">{q3()}</div>
{sec("4", "英文を読んで、意味はどっち？ ア・イ を ○", pt="1点×2")}
<div style="display:grid;gap:1.6mm">{q4()}</div>
<div class="rec">先生用：★＝「好き・ほしい」の問題（4問）。　★ ＿＿／4　　それ以外 ＿＿／6<br>
8点以上で 単元③（疑問文）へ。★を2つ以上まちがえたら、合計が8点以上でも 好き・ほしいをもう少し続ける。</div>
<div class="scorebox" style="font-size:12pt">点数 <span class="blank"></span> / 10</div>
</div>"""


if __name__ == "__main__":
    p = [page()]
    assert sum(x.sukihoshi for x in Q1 + Q2 + Q3 + Q4) == 4
    write_pdfs({"w9_9_hitei_kakunin_test.pdf": html_doc(p),
                "w9_10_hitei_kakunin_answers.pdf": html_doc(p, answers=True)})

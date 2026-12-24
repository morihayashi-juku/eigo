"""英単語（回転式）の一覧 data/tango.json を作る。

  python3 tools/tango/build_data.py

- 青（中1・中2）… ao_words.json（23セット・20語ずつ）。プリントは pdf/tango_ao_{2けた}.pdf と _answers.pdf
- 中3（青＋緑＋熟語）… chu3_words.json（1025語）を30〜31語ずつ34セットに分ける（2か月で1周：週4セット）
- 読み（カタカナ）は yomi.json。中3の緑・熟語には読みがないものもある（その単語は読みを出さない）
"""
import json
import re
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent.parent
yomi = json.loads((HERE / "yomi.json").read_text(encoding="utf-8"))


def pages(f):
    out = subprocess.run(["pdfinfo", str(ROOT / "pdf" / f)], capture_output=True, text=True).stdout
    m = re.search(r"^Pages:\s+(\d+)", out, re.M)
    return int(m.group(1)) if m else 0


def word(en, ja, kind, pos=""):
    w = {"en": en, "ja": ja}
    if pos:
        w["pos"] = pos           # 品詞（フラッシュの4択で、まちがいの選択肢を同じ品詞から選ぶのに使う）
    if yomi.get(en):
        w["yomi"] = yomi[en]
    if kind and kind != "単語":
        w["kind"] = kind
    return w


# ---- 青
ao = json.loads((HERE / "ao_words.json").read_text(encoding="utf-8"))
ao_sets = []
no = 0
for s in range(1, max(r["set"] for r in ao) + 1):
    ws = [r for r in ao if r["set"] == s]
    first = no + 1
    no += len(ws)
    prev = s - 1 if s > 1 else max(r["set"] for r in ao)
    f, a = f"tango_ao_{s:02d}.pdf", f"tango_ao_{s:02d}_answers.pdf"
    ao_sets.append({
        "no": s, "from": first, "to": no,
        "words": [word(r["en"], r["ja"], r["kind"], r["pos"]) for r in ws],
        "print": {"file": f, "title": f"青 セット{s} プリント", "pages": pages(f),
                  "note": f"①前回（セット{prev}）のテスト・②④リスト・③テスト・⑤フラッシュ解答用紙・⑥英文"},
        "answers": {"file": a, "title": f"青 セット{s} 解答", "pages": pages(a), "note": "先生用"},
    })

# ---- 中3（No. で 34 セットに分ける：はじめの5セットは31語、あとは30語）
c3 = json.loads((HERE / "chu3_words.json").read_text(encoding="utf-8"))
N, S = len(c3), 34
sizes = [N // S + (1 if i < N % S else 0) for i in range(S)]
slots = ["月・授業", "月・宿題", "木・授業", "木・宿題"]
c3_sets, i = [], 0
for s, n in enumerate(sizes, 1):
    part = c3[i:i + n]
    c3_sets.append({
        "no": s, "from": i + 1, "to": i + n,
        "when": f"{(s - 1) // 4 + 1}週目 {slots[(s - 1) % 4]}",
        "words": [dict(word(r[2], r[3], r[5], r[4]), src=r[6]) for r in part],
    })
    f, a = f"tango_c3_{s:02d}.pdf", f"tango_c3_{s:02d}_answers.pdf"
    if (ROOT / "pdf" / f).exists():   # プリントは print_chu3.py で作る（12/24〜）
        prev = s - 1 if s > 1 else len(sizes)
        c3_sets[-1]["print"] = {"file": f, "title": f"中3 セット{s} プリント", "pages": pages(f),
                                "note": f"①前回（セット{prev}）のテスト・②④リスト・③テスト（つづり5問つき）・⑤フラッシュ解答用紙・⑥英文"}
        c3_sets[-1]["answers"] = {"file": a, "title": f"中3 セット{s} 解答", "pages": pages(a), "note": "先生用"}
    i += n

data = {
    "_memo": "英単語（回転式）の一覧。tools/tango/build_data.py で作る（手で書きかえない）。フラッシュ（flash/）と英単語の画面が読む。",
    "lists": [
        {"id": "ao", "name": "青", "longName": "青（中1・中2）", "about": "必須400語。be動詞→一般動詞→疑問詞・can の順。過去形はセット9から少しずつ。授業＋宿題で回す。",
         "extras": [{"file": "tango_ao_kihon_card.pdf", "title": "基本単語カード", "pages": pages("tango_ao_kihon_card.pdf"),
                     "note": "途中から入った子に1回渡す。英文によく出る76語（セット1〜3＋be動詞・do・have・can・疑問詞）"}],
         "sets": ao_sets},
        {"id": "chu3", "name": "中3", "longName": "中3（青＋緑＋熟語）", "about": "青・緑・熟語◎をランダムにまぜた1025語。週4セット（月・木の授業と宿題）で2か月で1周。プリントは青と同じ5ページ（③にはつづりを書く問題5問）。",
         "sets": c3_sets},
    ],
}
(ROOT / "data" / "tango.json").write_text(json.dumps(data, ensure_ascii=False, indent=1), encoding="utf-8")
print("data/tango.json:", {l["id"]: (len(l["sets"]), sum(len(s["words"]) for s in l["sets"])) for l in data["lists"]})

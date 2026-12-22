"""基本単語（途中から入った子に「基本単語カード」で渡す単語）と、⑥の英文の「ヒント」欄に出す単語を決める。

- 基本単語 ＝ 青のセット1〜3 ＋ be動詞・do・have・can の形 ＋ 疑問詞。英文に何度も出てくるので、カードで1回渡す。
- ヒント ＝ そのセットの英文に出てくる「前のセットの単語」のうち、基本単語でないもの（そのセットの単語はリストにある、
  まだ習っていない単語は（注）がある、前置詞・冠詞は1語では出さない）。
"""
import json
import re
from pathlib import Path

HERE = Path(__file__).resolve().parent
ALL = json.loads((HERE / "ao_words.json").read_text(encoding="utf-8"))

EXTRA_CORE = ["am", "is", "are", "was", "were", "do", "does", "did", "have", "has", "had", "can",
              "what", "who", "where", "when", "how", "which", "why"]
SKIP = {"a", "an", "the", "to", "in", "on", "at", "for", "of", "with", "by", "about", "as", "from"}

# 1語の単語（変化形もそれぞれ1語）→ そのエントリー
WORD = {}
for r in ALL:
    if " " not in r["en"] and "～" not in r["en"]:
        WORD.setdefault(r["en"].lower().rstrip("."), r)
CORE = [r for r in ALL if r["set"] <= 3] + [WORD[w] for w in EXTRA_CORE if WORD[w]["set"] > 3]
CORE_EN = {r["en"].lower().rstrip(".") for r in CORE}

CONTR = {"i'm": ["i", "am"], "don't": ["do", "not"], "doesn't": ["does", "not"], "didn't": ["did", "not"],
         "can't": ["can", "not"], "it's": ["it", "is"], "let's": ["let's"], "that's": ["that", "is"]}


def lookup(tok):
    """英文の1語 → 単語リストのエントリー（なければ None）。複数形・過去形・-ing はもとの形で探す。"""
    t = tok.lower()
    cands = [t]
    if t.endswith("ies"): cands.append(t[:-3] + "y")
    if t.endswith("ied"): cands.append(t[:-3] + "y")
    if t.endswith("es"): cands.append(t[:-2])
    if t.endswith("s"): cands.append(t[:-1])
    if t.endswith("ed"): cands += [t[:-2], t[:-1]]
    if t.endswith("ing"): cands += [t[:-3], t[:-3] + "e"]
    for c in cands:
        if c in WORD:
            return WORD[c]
    # かたまり（at seven など）の中の語
    for r in ALL:
        if " " in r["en"] and t in r["en"].lower().split():
            return r
    return None


def hints(set_no, sentences):
    """セット set_no の英文で、ヒント欄に出す前のセットの単語（出てきた順・重なりなし）"""
    out, seen = [], set()
    for s in sentences:
        notes = " ".join(s.get("notes", [])).lower()
        for tok in re.findall(r"[A-Za-z']+", s["en"]):
            for t in CONTR.get(tok.lower(), [tok.lower()]):
                if t in SKIP or t in notes:
                    continue
                r = lookup(t)
                if not r or r["set"] >= set_no or r["en"].lower().rstrip(".") in CORE_EN or r["set"] <= 3:
                    continue
                if " " in r["en"] and t in SKIP:
                    continue
                if r["en"] not in seen:
                    seen.add(r["en"]); out.append(r)
    return out

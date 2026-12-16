#!/usr/bin/env python3
"""scriptcheck.py - check an Indonesian/EN storytelling Shorts script is natural and human-ready.

    python3 scriptcheck.py script.json --mode story
    python3 scriptcheck.py script.txt --mode news --words 110-180
    python3 scriptcheck.py script.json --json
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from hookscore import score as hookscore  # noqa: E402

FORMATS = {
    "short": (100, 200),
}

COMMON = set("""a an and as at but by for from he her his i if in into is it its no nor not of on or our she so that the
their them then there they this those though to was we were what when where which while who why with you your yet
ada adalah agar akan aku atau bahkan bahwa banyak baru beberapa belum bersama bisa bukan bulan dalam dan dari dengan
di dia dua empat enam gue gak nggak hanya hari harus hingga ini itu jadi jangan jika juga kalau kami kamu kalian
karena ke kedua kemudian ketika kita kurang lagi lalu lebih lima lo lu malam maka masih mereka namun nanti oleh pada
pagi paling para pernah pertama puluh ratusan ribu saat satu sampai saya sebab sebelum sedang sejak sekarang selain
semua sendiri sepuluh seratus seribu setelah setiap siapa sudah tahun tak tapi tanpa telah tentang tetapi tiga tidak
tujuh untuk waktu yang""".split())

# Only flag symbols that clutter human reading or come from raw markdown/drafting leaks.
# Normal digits (1998, 50%) and normal quotes are allowed for human-read Shorts scripts.
BAD = re.compile(r"[;\[\]—]|--|(?<=\w)-(?=\s)|(?<=\s)-(?=\w)")
MID_TURN = re.compile(r"\b(but|yet|however|tapi|tetapi|namun|padahal|ternyata|justru|masalahnya|anehnya)\b", re.I)
REHOOK_TURN = re.compile(r"\b(but|yet|however|although|except|turns out|instead|therefore|tapi|tetapi|namun|padahal|ternyata|meskipun|walau|walaupun|justru|masalahnya|anehnya|parahnya|ujung-ujungnya)\b", re.I)
FLAT_CONNECTORS = re.compile(r"\b(lalu|kemudian|selanjutnya|setelah itu|and then)\b", re.I)
STIFF_ARTICLE = re.compile(
    r"\b(merupakan|hal ini|hal tersebut|oleh sebab itu|oleh karena itu|selain itu|pada dasarnya|dapat disimpulkan|"
    r"secara signifikan|berdampak pada|dalam konteks ini|perlu diketahui bahwa|saya|anda|"
    r"furthermore|moreover|additionally|consequently|in conclusion|it is (?:important|worth) noting|in summary)\b",
    re.I,
)
WHEN_WHERE_OPEN = re.compile(
    r"^\s*(kemarin|minggu lalu|bulan lalu|tahun lalu|suatu hari|pada suatu hari|waktu itu|dulu|"
    r"yesterday|last (?:week|month|year)|one day|a few (?:days|weeks) ago)\b"
    r"[^.?!]{0,40}\b(di|ke|pas|saat|ketika|at|in|went to|was at)\b",
    re.I,
)
ENCYCLOPEDIA_FILLER = re.compile(
    r"\b(sebagaimana kita ketahui|seperti yang (?:kita|sudah kita) (?:ketahui|tahu)|"
    r"secara definisi|menurut kamus|secara geografis|terletak di (?:provinsi|kabupaten|wilayah)|"
    r"memiliki luas|didirikan pada (?:tahun|tanggal)|lahir pada (?:tahun|tanggal)|menempuh pendidikan di|"
    r"sejak zaman dahulu kala|pernahkah kalian mendengar|"
    r"as we all know|as everyone knows|by definition|according to the dictionary|"
    r"geographically speaking|located in the (?:province|state|region) of|covers an area of|"
    r"was founded in|was born (?:on|in)|graduated from|since the dawn of time)\b",
    re.I,
)
AI_SLOP = re.compile(
    r"\b(bukan (?:cuma|hanya)[^.?!]{1,45}\b(?:tapi|melainkan) juga|"
    r"di balik[^.?!]{1,45}\btersimpan|"
    r"bayangkan jika|mari kita (?:bedah|telusuri)|yuk kita bahas|kali ini kita akan membahas|"
    r"fakta yang (?:lebih )?(?:mengejutkan|mencengangkan|mengerikan)|"
    r"yang bikin (?:merinding|geleng-geleng|ngeri)|"
    r"pada akhirnya,?\s*(?:kita|semua kembali|dapat kita|ini menjadi)|"
    r"di (?:era|dunia) yang (?:serba )?(?:cepat|modern|digital) ini|tak bisa dipungkiri|"
    r"not only[^.?!]{1,45}\bbut also|"
    r"beneath the surface|behind closed doors|imagine a world where|"
    r"let'?s (?:dive (?:deep )?into|unpack)|the terrifying truth is|"
    r"here is the kicker|at the end of the day|in today'?s fast-paced world|little did they know)\b",
    re.I,
)


def load(path):
    if path.endswith(".json"):
        d = json.load(open(path, encoding="utf-8"))
        return d.get("text", ""), d.get("names", []), d.get("sources", [])
    return open(path, encoding="utf-8-sig").read(), [], []


def check(text, names=(), sources=(), lo=100, hi=200, hook_min=60, mode="story", require_sources=True):
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    errors, warns = [], []
    total = sum(len(p.split()) for p in paras)
    if not lo <= total <= hi:
        errors.append(f"length {total} words; target {lo}-{hi} words (~45-60s Short)")
    names = set(names)
    seen = {}
    stiff, stiff_count = [], 0
    filler_hits = []
    slop_hits = []
    sent_lens = []
    for i, p in enumerate(paras):
        n = len(p.split())
        if not 12 <= n <= 75:
            errors.append(f"paragraph {i}: {n} words (keep 12-75 for snappy Short beats)")
        bad = sorted(set(m.group(0) for m in BAD.finditer(p)))
        if bad:
            errors.append(f"paragraph {i}: {' '.join(bad)} - remove messy symbols like brackets, semicolons, or em-dashes")
        if not p.rstrip().endswith((".", "?", "!", '"', "”")):
            errors.append(f"paragraph {i}: ends mid-sentence")
        for s in re.split(r"(?<=[.?!])\s+", p):
            sw = len(s.split())
            if sw:
                sent_lens.append(sw)
            if sw > 26:
                warns.append(f"paragraph {i}: a {sw}-word sentence - split it for faster spoken delivery: '{s[:50]}...'")
        for w in re.findall(r"(?<=[a-z,] )([A-Z][a-z']+)", p):
            base = w[:-2] if w.endswith("'s") else w
            if base not in names and base.lower() not in COMMON:
                warns.append(f"paragraph {i}: '{base}' is capitalised but not in names")
            seen.setdefault(base.lower().rstrip("aeh"), set()).add(base)
        for m in STIFF_ARTICLE.finditer(p):
            stiff_count += 1
            phr = m.group(0).lower()
            if phr not in stiff:
                stiff.append(phr)
        for m in ENCYCLOPEDIA_FILLER.finditer(p):
            phr = m.group(0).lower()
            if phr not in filler_hits:
                filler_hits.append(phr)
        for m in AI_SLOP.finditer(p):
            phr = re.sub(r"\s+", " ", m.group(0).lower()).strip()
            if phr not in slop_hits:
                slop_hits.append(phr)
    if stiff_count >= 1:
        warns.append(f"stiff article/formal phrasing ({', '.join(stiff[:4])}) - rewrite into casual spoken Indonesian (gue/lo/kalian)")
    if filler_hits:
        warns.append(f"boring encyclopedia/background filler ({', '.join(filler_hits[:4])}) - cut trivia and jump straight to the tension")
    if slop_hits:
        warns.append(f"AI-slop template phrasing ({', '.join(slop_hits[:3])}) - replace clichés with honest human reactions")
    if len(sent_lens) >= 6 and not any(sw <= 5 for sw in sent_lens):
        mean = sum(sent_lens) / len(sent_lens)
        stdev = (sum((sw - mean) ** 2 for sw in sent_lens) / len(sent_lens)) ** 0.5
        if stdev < 2.6:
            warns.append("flat robotic rhythm - sentences feel uniform; mix in 1-4 word human punches")
    for k, forms in seen.items():
        if len(forms) > 1:
            warns.append(f"spelled more than one way: {', '.join(sorted(forms))}")
    if paras:
        hook = []
        for sent in re.split(r"(?<=[.?!])\s+", paras[0]):
            hook.append(sent)
            if len(" ".join(hook).split()) >= 14:
                break
        _, verdict, _, _ = hookscore(" ".join(hook), mode=mode)
        if verdict < hook_min:
            errors.append(f"opening scores {verdict} on hookscore.py (need {hook_min}): '{' '.join(hook)[:70]}'")
        if WHEN_WHERE_OPEN.search(paras[0]):
            warns.append("opening starts with 'When & Where' - open with the core anomaly, conflict, or stakes instead")
        if len(paras) >= 3:
            mid = paras[max(1, len(paras) // 3): max(2, (len(paras) * 2) // 3 + 1)]
            if not any("?" in p or MID_TURN.search(p) for p in mid):
                warns.append("no turn in the middle - add a twist or reversal ('tapi', 'ternyata', 'padahal') to keep retention")
        if len(paras) >= 3:
            flat_hits = sum(len(FLAT_CONNECTORS.findall(p)) for p in paras[1:])
            rehook_hits = sum(len(REHOOK_TURN.findall(p)) for p in paras[1:])
            if flat_hits >= 2 and flat_hits > rehook_hits:
                warns.append("linear connector chain - replace 'lalu'/'kemudian' with causal/reversal turns ('tapi', 'ternyata', 'padahal', 'masalahnya')")
    if require_sources and not sources:
        warns.append("no sources listed (every factual Short needs verified sources)")
    return {"words": total, "paragraphs": len(paras), "errors": errors, "warnings": warns}


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("script")
    ap.add_argument("--format", choices=list(FORMATS), default="short", help="short (~45-60s)")
    ap.add_argument("--words", help="explicit target range, e.g. 110-180 (overrides --format)")
    ap.add_argument("--mode", choices=["auto", "creator", "story", "news"], default="story")
    ap.add_argument("--hook-min", type=int, default=60)
    ap.add_argument("--no-sources", action="store_true", help="skip missing-sources warning")
    ap.add_argument("--json", action="store_true")
    a = ap.parse_args()
    if not os.path.exists(a.script):
        ap.error(f"no such file: {a.script}")
    lo, hi = (int(x) for x in a.words.split("-")) if a.words else FORMATS[a.format]
    text, names, sources = load(a.script)
    r = check(text, names, sources, lo, hi, a.hook_min, mode=a.mode, require_sources=not a.no_sources)
    if a.json:
        print(json.dumps(r, indent=1, ensure_ascii=False))
        sys.exit(1 if r["errors"] else 0)
    print(f"\n  {a.script}: {r['words']} words, {r['paragraphs']} paragraphs, {len(r['errors'])} errors, {len(r['warnings'])} warnings\n")
    for e in r["errors"]:
        print(f"    x  {e}")
    for w in r["warnings"]:
        print(f"    !  {w}")
    print()
    sys.exit(1 if r["errors"] else 0)


if __name__ == "__main__":
    main()

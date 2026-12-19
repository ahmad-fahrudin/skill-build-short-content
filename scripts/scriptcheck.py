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
    "short": (115, 165),   # ~45-55s @ ~170 WPM (ideal 125-155)
    "reel":  (170, 260),   # ~60-90s @ ~170 WPM
    "deep":  (290, 520),   # ~2-3 min @ ~170 WPM
}

COMMON = set("""a an and as at but by for from he her his i if in into is it its no nor not of on or our she so that the
their them then there they this those though to was we were what when where which while who why with you your yet
ada adalah agar akan aku atau bahkan bahwa banyak baru beberapa belum bersama bisa bukan bulan dalam dan dari dengan
di dia dua empat enam gak nggak enggak hanya hari harus hingga ini itu jadi jangan jika juga kalau kalo kami kamu kalian
karena ke kedua kemudian ketika kita kurang lagi lalu lebih lima malam maka masih mereka namun nanti oleh pada
pagi paling para pernah pertama puluh ratusan ribu saat satu sampai sebab sebelum sedang sejak sekarang selain
semua sendiri sepuluh seratus seribu setelah setiap siapa sudah tahun tak tapi tanpa telah tentang tetapi tiga tidak
tujuh untuk waktu yang udah sih lho kan nih tuh gua gue lu lo bro bang teman coy anjir waduh damn bullshit
gimmick gimik slop bansos cuan simpel ai gpt vps umkm php node llm api js ts""".split())

# Only flag symbols that clutter human reading or come from raw markdown/drafting leaks.
# Normal digits (1998, 50%) and normal quotes are allowed for human-read Shorts scripts.
BAD = re.compile(r"[;\[\]—]|--|(?<=\w)-(?=\s)|(?<=\s)-(?=\w)")
BANNED_PRONOUN = re.compile(r"\b(aku|kamu|saya|anda)\b", re.I)
META_NEWS_OPEN = re.compile(
    r"\b(kasus viral|fenomena ini|berita terbaru|berita viral|cerita ini|kisah ini|"
    r"fakta unik|fakta menarik|topik ini|kejadian ini|video viral|heboh di media sosial)\b",
    re.I,
)
LEADERBOARD_HOOK = re.compile(
    r"\b((?:ngalahin|mengalahkan).{0,55}\b(?:leaderboard|benchmark|riset)\b|"
    r"di satu leaderboard|skor benchmark|nilai benchmark)\b",
    re.I,
)
AI_TRANSLATE = re.compile(
    r"\b(menyenangkan manusia|memberi probabilitas|mengasih probabilitas|"
    r"meneruskan pesan ke bagian sesuai|konsekuensinya adalah|dalam hal ini|"
    r"dengan kata lain|memainkan peran penting|secara efektif|secara keseluruhan)\b",
    re.I,
)
NEWS_REPORTING = re.compile(
    r"\b(menurut (?:pengelola|kepala|polisi|saksi|keterangan|laporan)|"
    r"berdasarkan (?:keterangan|data|laporan)|seperti dikutip(?: dari)?|"
    r"kata (?:pengelola|kepala|polisi)|netizen (?:ramai|heboh)|"
    r"warganet (?:ramai|heboh)|di media sosial (?:ramai|banyak yang))\b",
    re.I,
)
QUOTED_SPEECH = re.compile(r'"[^"]*"|“[^”]*”')
MID_TURN = re.compile(r"\b(but|yet|however|tapi|tetapi|namun|padahal|ternyata|justru|masalahnya|anehnya|makanya|pertanyaannya|ujungnya|yang benar tuh)\b", re.I)
REHOOK_TURN = re.compile(r"\b(but|yet|however|although|except|turns out|instead|therefore|tapi|tetapi|namun|padahal|ternyata|meskipun|walau|walaupun|justru|masalahnya|anehnya|parahnya|ujungnya|ujung-ujungnya|makanya|pertanyaannya|intinya)\b", re.I)
FLAT_CONNECTORS = re.compile(r"\b(lalu|kemudian|selanjutnya|setelah itu|and then)\b", re.I)
STIFF_ARTICLE = re.compile(
    r"\b(merupakan|hal ini|hal tersebut|oleh sebab itu|oleh karena itu|selain itu|pada dasarnya|dapat disimpulkan|"
    r"secara signifikan|berdampak pada|dalam konteks ini|perlu diketahui bahwa|"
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


def check(text, names=(), sources=(), lo=115, hi=165, hook_min=60, mode="story", require_sources=True):
    paras = [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]
    errors, warns = [], []
    total = sum(len(p.split()) for p in paras)
    if not lo <= total <= hi:
        errors.append(f"length {total} words; target {lo}-{hi} words (~170 WPM Bang David pace)")
    names = set(names)
    seen = {}
    stiff, stiff_count = [], 0
    filler_hits = []
    slop_hits = []
    translate_hits = []
    banned_pron_hits = []
    news_rep_hits = []
    sent_lens = []
    beat_hi = 110 if hi > 200 else 80
    for i, p in enumerate(paras):
        n = len(p.split())
        if not 8 <= n <= beat_hi:
            errors.append(f"beat {i}: {n} words (keep 8-{beat_hi} for crisp ~170 WPM beats)")
        bad = sorted(set(m.group(0) for m in BAD.finditer(p)))
        if bad:
            errors.append(f"beat {i}: {' '.join(bad)} - remove messy symbols like brackets, semicolons, or em-dashes")
        if not p.rstrip().endswith((".", "?", "!", '"', "”")):
            errors.append(f"beat {i}: ends mid-sentence")
        unquoted = QUOTED_SPEECH.sub(" ", p)
        for m in BANNED_PRONOUN.finditer(unquoted):
            pr = m.group(0).lower()
            if pr not in banned_pron_hits:
                banned_pron_hits.append(pr)
        if i == 0:
            meta = sorted(set(m.group(0).lower() for m in META_NEWS_OPEN.finditer(p)))
            if meta:
                errors.append(f"opening uses meta-news/clickbait wrapper ({', '.join(meta)}) - start with consequence contrast, napkin math, or bullshit callout")
            lb = sorted(set(re.sub(r"\s+", " ", m.group(0).lower()).strip() for m in LEADERBOARD_HOOK.finditer(p)))
            if lb:
                warns.append(f"abstract leaderboard/benchmark hook ({', '.join(lb)}) - switch to concrete everyday consequence or napkin math")
        for m in NEWS_REPORTING.finditer(p):
            phr = m.group(0).lower()
            if phr not in news_rep_hits:
                news_rep_hits.append(phr)
        consec_short = 0
        staccato_warned = False
        for line in p.splitlines():
            ls = line.strip()
            lw = len(ls.split()) if ls else 0
            if lw > 26:
                errors.append(f"beat {i}: a {lw}-word breath line will leave the speaker out of breath - split into 2 natural 8-17 word sentences: '{ls[:50]}...'")
            elif lw > 20:
                warns.append(f"beat {i}: a {lw}-word line is long for one breath - aim for 8-17 words per line: '{ls[:50]}...'")
            if 0 < lw <= 7:
                consec_short += 1
                if consec_short >= 3 and not staccato_warned:
                    warns.append(f"beat {i}: choppy staccato / pantun-like rhythm (3+ consecutive short lines) - merge related thoughts into natural 10-17 word spoken sentences")
                    staccato_warned = True
            elif lw > 7:
                consec_short = 0
        for s in re.split(r"(?<=[.?!])\s+", re.sub(r"\s+", " ", p)):
            sw = len(s.split())
            if sw:
                sent_lens.append(sw)
            if sw > 22:
                warns.append(f"beat {i}: a {sw}-word sentence feels breathless when spoken - split into shorter natural sentences: '{s[:50]}...'")
            elif s.count(",") >= 3 or len(re.findall(r"\b(sementara|sedangkan|sehingga|dimana|di mana|yang mana)\b", s, re.I)) >= 2:
                warns.append(f"beat {i}: nested clauses/comma chain in one breath - break into separate natural spoken sentences: '{s[:50]}...'")
        proper_in_beat = set()
        for w in re.findall(r"(?<=[a-z,] )([A-Z][a-z']+)", p):
            base = w[:-2] if w.endswith("'s") else w
            if base not in names and base.lower() not in COMMON:
                warns.append(f"beat {i}: '{base}' is capitalised but not in names")
            if base.lower() not in COMMON:
                proper_in_beat.add(base)
            seen.setdefault(base.lower().rstrip("aeh"), set()).add(base)
        if len(proper_in_beat) >= 5:
            warns.append(f"beat {i}: dense proper-noun/place stack ({len(proper_in_beat)} entities) - keep administrative details in research.md")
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
        for m in AI_TRANSLATE.finditer(p):
            phr = re.sub(r"\s+", " ", m.group(0).lower()).strip()
            if phr not in translate_hits:
                translate_hits.append(phr)
    if banned_pron_hits:
        errors.append(f"uses banned pronoun ({', '.join(banned_pron_hits)}) - rewrite in Bang David style using gua/lu/kalian")
    if news_rep_hits:
        errors.append(f"newspaper-style attribution/summary ({', '.join(news_rep_hits[:3])}) - tell the human story directly instead of reporting like news")
    if stiff_count >= 1:
        warns.append(f"stiff article/formal phrasing ({', '.join(stiff[:4])}) - rewrite into spoken Bang David Indonesian (gua/lu/kalian)")
    if translate_hits:
        warns.append(f"AI-translate Indonesian phrasing ({', '.join(translate_hits[:4])}) - rewrite naturally as spoken out loud")
    if filler_hits:
        warns.append(f"boring encyclopedia/background filler ({', '.join(filler_hits[:4])}) - cut trivia and jump straight to the tension")
    if slop_hits:
        warns.append(f"AI-slop template phrasing ({', '.join(slop_hits[:3])}) - replace clichés with honest human reactions")
    if len(sent_lens) >= 6:
        mean = sum(sent_lens) / len(sent_lens)
        short_ratio = sum(1 for sw in sent_lens if sw <= 7) / len(sent_lens)
        if mean < 8.5 or short_ratio >= 0.55:
            warns.append("choppy staccato / pantun-like rhythm across script - combine short fragments into natural 10-17 word conversational sentences")
        elif not any(sw <= 5 for sw in sent_lens):
            stdev = (sum((sw - mean) ** 2 for sw in sent_lens) / len(sent_lens)) ** 0.5
            if stdev < 2.6:
                warns.append("flat robotic rhythm - sentences feel uniform; mix in an occasional short punch")
    for k, forms in seen.items():
        if len(forms) > 1:
            warns.append(f"spelled more than one way: {', '.join(sorted(forms))}")
    if paras:
        hook = []
        for sent in re.split(r"(?<=[.?!])\s+", re.sub(r"\s+", " ", paras[0])):
            hook.append(sent)
            if len(" ".join(hook).split()) >= 12:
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
    ap.add_argument("--format", choices=list(FORMATS), default="short", help="short (45-55s), reel (60-90s), deep (2-3m)")
    ap.add_argument("--words", help="explicit target range, e.g. 120-160 (overrides --format)")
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

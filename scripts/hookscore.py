#!/usr/bin/env python3
"""hookscore.py - score an opening line before you record it (bilingual EN/ID + story & news modes).

    python3 hookscore.py hooks.txt                  # auto mode, one hook per line, ranked
    python3 hookscore.py hooks.txt --mode story     # tuned for storytelling / documentary cold opens
    python3 hookscore.py hooks.txt --mode news      # tuned for Topic-First news & research openings
    python3 hookscore.py --hook "one line"          # score a single hook
    python3 hookscore.py --json hooks.txt           # machine-readable

Supports English and Indonesian wordlists (filler, vague hype, spelled-out numbers, stakes,
curiosity markers, scene-immersion anchors, and Topic-First news/research clarity). Heuristic
scores highlight weak openings — never treat a numeric score as a view guarantee.
"""
import argparse, json, os, re, sys

HERE = os.path.dirname(os.path.abspath(__file__))
FORMULAS = json.load(open(os.path.join(HERE, "hooks.json"), encoding="utf-8"))["hooks"]

FILLER = {
    # English
    "basically", "actually", "literally", "just", "really", "very", "so", "kind", "sort", "like",
    "guys", "hey", "welcome", "today", "video", "subscribe", "channel",
    # Indonesian
    "halo", "hai", "guys", "selamat", "datang", "kembali", "konten", "kali", "ini", "subscribe",
    "dukung", "pokoknya", "sebenernya", "sebenarnya", "basa", "basi",
}
VAGUE = {
    # English
    "amazing", "incredible", "insane", "crazy", "huge", "massive", "game", "changer", "secret",
    "powerful", "ultimate", "best", "revolutionary", "mind", "blowing", "unbelievable",
    # Indonesian
    "luar", "biasa", "heboh", "dahsyat", "rahasia", "terbaik", "terhebat",
    "menggemparkan", "epik", "spektakuler", "terbongkar", "fenomenal",
}

# Concrete numbers and units (EN + ID)
CONCRETE = re.compile(
    r"(?<![\w$])[$£€Rp]?\d[\d,.]*"
    r"(\s?(%|persen\b|k\b|m\b|x\b|h\b|ms\b|"
    r"(second|minute|hour|day|week|month|year|meter|kilometer|foot|feet|mile)s?\b|"
    r"(detik|menit|jam|hari|minggu|bulan|tahun|meter|kilometer|kaki|mil|dolar|ribu|juta|miliar|triliun|rb)\b))?",
    re.I,
)
SPELLED = re.compile(
    r"\b(one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|thirteen|fourteen|"
    r"fifteen|sixteen|seventeen|eighteen|nineteen|twenty|thirty|forty|fifty|sixty|seventy|"
    r"eighty|ninety|hundred|thousand|million|billion|half|dozen|"
    r"satu|dua|tiga|empat|lima|enam|tujuh|delapan|sembilan|sepuluh|sebelas|dua belas|"
    r"puluh|ratus|seratus|ribu|seribu|juta|miliar|triliun|setengah|lusin)\b",
    re.I,
)
YOU = re.compile(r"\b(you|your|you're|youre|yourself|gua|gue|lu|lo|kalian|kita|teman-teman|bayangin|bayangkan|imagine)\b", re.I)
BANNED_PRONOUN = re.compile(r"\b(aku|kamu|saya|anda)\b", re.I)
LEADERBOARD_HOOK = re.compile(
    r"\b((?:ngalahin|mengalahkan).{0,55}\b(?:leaderboard|benchmark|riset)\b|"
    r"di satu leaderboard|skor benchmark|nilai benchmark)\b",
    re.I,
)
META_NEWS = re.compile(
    r"\b(kasus viral|fenomena ini|berita terbaru|berita viral|cerita ini|kisah ini|fakta unik|fakta menarik|"
    r"topik ini|kejadian ini|video viral|heboh di media sosial|bikin geleng-geleng|netizen ramai|warganet heboh|"
    r"menurut laporan|kata pengelola)\b",
    re.I,
)
CONTRAST_TURN = re.compile(r"\b(tapi|padahal|ternyata|malah|justru|bukan|sebelum lu|sebelum lo|sebelum kalian|makanya)\b", re.I)
SCENE_ANCHOR = re.compile(
    r"\b(at|in|inside|beneath|under|before|during|midnight|dawn|"
    r"di|pada|dalam|bawah|atas|tengah|saat|ketika|menjelang|sebelum|pukul|jam|malam|dini)\b",
    re.I,
)
STAKE = re.compile(
    r"\b(lose|lost|wasting|waste|quit|fail|failed|broke|cost|risk|before|stop|never|die|dying|dead|"
    r"collapse|collapsed|sink|sank|vanished|fatal|trapped|disappear|disappeared|flood|sirens?|breach|"
    r"burst|cracked|exploded|explosion|emergency|disaster|crisis|threat|blackout|killed|murder|"
    r"impact|affect|affected|change|changed|replace|replaced|ban|banned|drop|dropped|cut|halved|crash|"
    r"hilang|kehilangan|menghilang|lenyap|gagal|hancur|mati|tewas|runtuh|tenggelam|terjebak|rugi|kerugian|"
    r"bahaya|berbahaya|fatal|terlambat|musnah|nyawa|korban|risiko|bencana|terputus|padam|karam|banjir|sirene|"
    r"alarm|jebol|bocor|retak|meledak|terbakar|darurat|krisis|ancaman|mengancam|terancam|meletus|gempa|badai|terkunci|"
    r"dampak(?:nya)?|berdampak|mengubah|berubah|turun|menurun(?:kan)?|penurunan|naik|kenaikan|pangkas|memangkas|"
    r"dilarang|melarang|ketar-ketir|tergantikan|menggantikan|terpaksa|mempengaruhi|berhenti|"
    r"biaya|ongkos|bayar|membayar|keluar|mengeluarkan|taruhan|nekat|"
    r"untung|margin|potongan|dimakan|komisi|boncos|boros|token|protes|refund|wewenang|ngaco|gimik|gimmick|slop|bullshit|bohong|cuan)\b",
    re.I,
)
NEWS_SIGNAL = re.compile(
    r"\b(baru saja|resmi|riset|penelitian|studi|peneliti|ilmuwan|survei|laporan|berita|kasus|fakta|"
    r"merilis|rilis|mengumumkan|menemukan|menunjukkan|mengungkap|membocorkan|memutuskan|melarang|terbukti|"
    r"just|officially|released|announced|confirmed|discovered|found|revealed|leaked|banned|study|research|"
    r"researchers|scientists|report|survey|data|update)\b",
    re.I,
)
CURIOSITY = re.compile(
    r"\b(why|how|what|which|until|before|but|yet|nobody|almost|except|reason|actually|oddly|strangely|"
    r"suddenly|without|secretly|final|last|impossible|unexplained|"
    r"kenapa|mengapa|ngapain|bagaimana|apa|siapa|kapan|sampai|hingga|sebelum|tapi|tetapi|namun|padahal|"
    r"ternyata|anehnya|janggal|kejanggalan|misteri|misterius|sebenarnya|kecuali|justru|tak|tidak|"
    r"tanpa|mustahil|terakhir|mendadak|tiba-tiba|seketika|drastis|diam-diam)\b",
    re.I,
)
CLOSED = re.compile(r"\b(because|so that|which means|karena|sebab|dikarenakan|artinya)\b", re.I)


def words(t):
    return re.findall(r"[^\W_]+(?:['’.%][^\W_]+)*%?|[$£€]\d[\d,.]*", t.lower())


def specificity(t):
    w = words(t)
    if not w:
        return 0
    nums = len(CONCRETE.findall(t)) + len(SPELLED.findall(t))
    vague = sum(1 for x in w if x in VAGUE)
    filler = sum(1 for x in w if x in FILLER)
    meta = len(META_NEWS.findall(t))
    lb_pen = len(LEADERBOARD_HOOK.findall(t)) * 18
    s = 34 + nums * 22 - vague * 16 - filler * 5 - meta * 20 - lb_pen
    toks = t.split()
    proper_cnt = sum(1 for x in toks[1:] if x[:1].isupper())
    if toks and re.match(r"^[A-Z]{2,5}\b", toks[0]):
        proper_cnt += 1
    s += min(18, 6 * proper_cnt)
    return max(0, min(100, s))


def address(t, mode="auto", formula_mode="creator"):
    n = len(YOU.findall(t))
    first = 30 if YOU.search(" ".join(t.split()[:6])) else 0
    pron_pen = len(BANNED_PRONOUN.findall(t)) * 22
    direct = max(0, min(100, 26 + n * 20 + first - pron_pen))
    use_story = mode == "story" or (mode == "auto" and formula_mode == "story")
    if not use_story:
        return direct
    w = words(t)
    filler_penalty = sum(1 for x in w if x in FILLER) * 12 + len(META_NEWS.findall(t)) * 16 + pron_pen
    anchors = len(SCENE_ANCHOR.findall(t))
    proper = sum(1 for x in t.split()[1:] if x[:1].isupper())
    nums = len(CONCRETE.findall(t)) + len(SPELLED.findall(t))
    immersion = max(0, min(100, 32 + anchors * 18 + min(24, proper * 12) + min(20, nums * 14) - filler_penalty))
    return max(direct, immersion)


def stakes(t):
    n = len(STAKE.findall(t))
    return max(0, min(100, 22 + n * 26 + (14 if CONCRETE.search(t) or SPELLED.search(t) else 0)))


def curiosity(t, story_hit=False):
    n = len(CURIOSITY.findall(t))
    q = 18 if t.strip().endswith("?") else 0
    story_bonus = 14 if story_hit else 0
    closed = -18 if CLOSED.search(t) else 0
    lb_pen = len(LEADERBOARD_HOOK.findall(t)) * 16
    return max(0, min(100, 24 + n * 17 + q + story_bonus + closed - lb_pen))


def news_clarity(t):
    w = words(t)
    if not w:
        return 0
    filler_penalty = sum(1 for x in w if x in FILLER) * 14 + len(META_NEWS.findall(t)) * 18 + len(BANNED_PRONOUN.findall(t)) * 18
    vague_penalty = sum(1 for x in w if x in VAGUE) * 14
    signals = len(NEWS_SIGNAL.findall(t)) + (1 if CONTRAST_TURN.search(t) else 0)
    proper = sum(1 for x in t.split()[1:] if x[:1].isupper()) + (1 if t.split() and t.split()[0][:1].isupper() else 0)
    nums = len(CONCRETE.findall(t)) + len(SPELLED.findall(t))
    return max(0, min(100, 30 + min(36, signals * 18) + min(24, proper * 8) + min(18, nums * 12) - filler_penalty - vague_penalty))


def brevity(t, max_words=20):
    n = len(words(t))
    if n == 0:
        return 0
    if 8 <= n <= max_words:
        return 100
    if n < 8:
        return max(30, 100 - (8 - n) * 11)
    return max(10, 100 - (n - max_words) * 7)


def classify(t):
    """The formula whose patterns match most; on a tie, the one listed first in hooks.json."""
    best, hits = None, 0
    for f in FORMULAS:
        n = sum(1 for p in f["match"] if re.search(p, t, re.I))
        if n > hits:
            best, hits = f, n
    return (best["name"] if best else "Unclassified"), hits, (best.get("mode", "creator") if best else "creator")


def score(t, mode="auto"):
    name, hits, fmode = classify(t)
    is_news = mode == "news" or (mode == "auto" and fmode == "news")
    is_story = (mode == "story" or (mode == "auto" and fmode == "story")) and not is_news
    if is_news:
        w = words(t)
        vague_pen = sum(1 for x in w if x in VAGUE) * 14 + sum(1 for x in w if x in FILLER) * 12 + len(META_NEWS.findall(t)) * 20 + len(BANNED_PRONOUN.findall(t)) * 18
        has_impact = 18 if (STAKE.search(t) or CURIOSITY.search(t) or YOU.search(t)) else 0
        directness = max(0, min(100, 42 + min(30, len(NEWS_SIGNAL.findall(t)) * 15) + has_impact + (10 if hits > 0 else 0) - vague_pen))
        parts = {
            "SPECIFICITY": specificity(t),
            "CLARITY": news_clarity(t),
            "STAKES": stakes(t),
            "DIRECTNESS": directness,
            "BREVITY": brevity(t, max_words=22),
        }
    else:
        parts = {
            "SPECIFICITY": specificity(t),
            "IMMERSION" if is_story else "ADDRESS": address(t, mode, fmode),
            "STAKES": stakes(t),
            "CURIOSITY": curiosity(t, story_hit=(hits > 0 and fmode == "story")),
            "BREVITY": brevity(t),
        }
    vals = list(parts.values())
    penalty = len(META_NEWS.findall(t)) * 14 + len(BANNED_PRONOUN.findall(t)) * 12 + len(LEADERBOARD_HOOK.findall(t)) * 14
    verdict = max(0, round(0.6 * (sum(vals) / len(vals)) + 0.4 * min(vals)) - penalty)
    return parts, verdict, name, hits


def band(v):
    return "STRONG" if v >= 72 else "WORKABLE" if v >= 55 else "WEAK"


FIX = {
    "SPECIFICITY": "swap one adjective for a number, a name, a place, or a date",
    "ADDRESS": "use Bang David's pronouns ('gua'/'lu'/'kalian') early or switch to --mode story for cold-open immersion",
    "CLARITY": "name the exact subject, study/source, and what happened in the first sentence",
    "IMMERSION": "anchor a concrete place, time, person, or sensory detail in the first line",
    "STAKES": "name what is at risk, lost, changed, or impacted by this event",
    "CURIOSITY": "cut the half of the sentence that answers itself",
    "DIRECTNESS": "drop filler/vague hype and state the core finding plus why it matters now",
    "BREVITY": "aim for 8 to 20 words (up to 22 in news mode) so it flows in one natural spoken breath",
}


def report(t, parts, verdict, name, hits):
    print(f"\n  {t.strip()}")
    print(f"  {'-' * min(72, max(20, len(t.strip())))}")
    for k, v in parts.items():
        print(f"    {k:<12} {v:3d}  {'#' * (v // 5)}")
    print(f"    {'VERDICT':<12} {verdict:3d}  {band(verdict)}")
    print(f"    formula      {name}" + (f"  ({hits} pattern{'s' if hits != 1 else ''} matched)" if hits else "  (no formula matched - check if this reads like a summary)"))
    low = min(parts, key=parts.get)
    print(f"    weakest      {low} - {FIX[low]}")


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("file", nargs="?", help="one hook per line")
    p.add_argument("--hook", help="score a single hook")
    p.add_argument("--mode", choices=["auto", "creator", "story", "news"], default="auto")
    p.add_argument("--json", action="store_true")
    a = p.parse_args()
    if a.hook:
        lines = [a.hook]
    elif a.file and os.path.exists(a.file):
        lines = [l for l in open(a.file, encoding="utf-8-sig").read().splitlines() if l.strip()]
    else:
        p.error(f"no such file: {a.file}" if a.file else "give a file of hooks or --hook \"one line\"")
    if not lines:
        p.error("no hooks in that file")
    out = []
    for t in lines:
        parts, verdict, name, hits = score(t, mode=a.mode)
        out.append({"hook": t.strip(), "properties": parts, "verdict": verdict,
                    "band": band(verdict), "formula": name, "matched": hits})
    out.sort(key=lambda r: -r["verdict"])
    if a.json:
        print(json.dumps([{k: v for k, v in r.items() if k != "matched"} for r in out], indent=1, ensure_ascii=False))
        return
    for r in out:
        report(r["hook"], r["properties"], r["verdict"], r["formula"], r["matched"])
    if len(out) > 1:
        print(f"\n  winner: {out[0]['hook'].strip()}  ({out[0]['verdict']}, {out[0]['band']})\n")


if __name__ == "__main__":
    main()

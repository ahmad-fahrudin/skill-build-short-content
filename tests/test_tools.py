"""Regression + bilingual EN/ID storytelling tests for yt-storytelling tools.

    python3 -m unittest discover -s tests -v
"""
import json, os, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
FIX = os.path.join(ROOT, "tests", "fixtures")
sys.path.insert(0, SCRIPTS)

import deadair, hookscore, title, chapters, retention, swipe, shorts, sourcekit, scriptcheck  # noqa: E402


def run(tool, *args):
    r = subprocess.run([sys.executable, os.path.join(SCRIPTS, tool), *args], capture_output=True,
                       text=True, cwd=FIX, encoding="utf-8")
    return r.returncode, r.stdout, r.stderr


def fixture(name):
    return os.path.join(FIX, name)


class DeadAir(unittest.TestCase):
    def setUp(self):
        self.cues = deadair.load(fixture("talk.srt"))

    def test_finds_each_kind(self):
        kinds = {c["kind"] for c in deadair.edl(self.cues)}
        self.assertEqual(kinds, {"DEAD", "FILLER", "REPEAT"})

    def test_shorter_abandoned_take_is_a_restart(self):
        self.assertTrue(deadair.restarted("I think the fix is", "I think the fix is to say the promise"))
        self.assertFalse(deadair.restarted("I think so", "I think the fix is"))
        self.assertFalse(deadair.restarted("so", "so"))

    def test_restart_cuts_the_first_take(self):
        rep = [c for c in deadair.edl(self.cues) if c["kind"] == "REPEAT"]
        self.assertEqual(len(rep), 1)
        kept = [c for c in self.cues if c[0] == rep[0]["start"]]
        self.assertEqual(kept[0][2], "I think the fix is")

    def test_youtube_auto_captions_are_clean(self):
        cues = deadair.load(fixture("auto.vtt"))
        text = " ".join(c[2] for c in cues)
        self.assertNotIn("<", text)
        self.assertEqual(len(cues), 4)
        self.assertTrue(cues[0][2].startswith("Most channels lose"))

    def test_indonesian_and_multilingual_fillers(self):
        for s in ("ee...", "anu", "gitu ya", "jadi gini", "nah...", "bueno, o sea...", "matlab, toh", "ani ta"):
            self.assertTrue(deadair.FILLER_ONLY.match(s), s)
        for s in ("jadi gini ceritanya", "nah itu dia masalahnya", "bueno saber eso", "tomato"):
            self.assertFalse(deadair.FILLER_ONLY.match(s), s)

    def test_cli_json(self):
        code, out, _ = run("deadair.py", "talk.srt", "--floor", "0.5", "--json")
        self.assertEqual(code, 0)
        d = json.loads(out)
        self.assertLess(d["out"], d["duration"])


class HookScore(unittest.TestCase):
    def test_units_stay_with_figures(self):
        found = [m.group(0) for m in hookscore.CONCRETE.finditer("$500 in 3 days, 97% and 3x")]
        self.assertEqual(found, ["$500", "3 days", "97%", "3x"])

    def test_bad_hook_below_good_hook(self):
        good = hookscore.score("You are losing 40% of viewers in 30 seconds and the reason is not your topic.")[1]
        bad = hookscore.score("Hey guys welcome back to the channel, today is going to be amazing.")[1]
        self.assertGreater(good, bad)

    def test_indonesian_story_hook_scores_high(self):
        good_id = hookscore.score(
            "Lima puluh meter di bawah jalanan Tokyo, sirene banjir mulai berbunyi padahal langit di atas kering?",
            mode="story",
        )
        bad_id = hookscore.score("Halo guys selamat datang kembali di channel saya hari ini luar biasa sekali.", mode="story")
        self.assertGreater(good_id[1], bad_id[1])
        self.assertGreaterEqual(good_id[1], 70)
        self.assertIn("IMMERSION", good_id[0])

    def test_classify_tie_goes_to_first_listed(self):
        self.assertEqual(hookscore.classify("Stop wasting your mornings")[0], "The Mistake")

    def test_thirty_one_formulas(self):
        self.assertEqual(len(hookscore.FORMULAS), 31)
        self.assertEqual(len({f["id"] for f in hookscore.FORMULAS}), 31)

    def test_news_topic_first_hook_scores_high(self):
        good_news = hookscore.score(
            "Riset terbaru dari MIT menemukan bahwa mengandalkan AI terus-terusan menurunkan aktivitas otak lima puluh persen, dan dampaknya mulai terasa.",
            mode="news",
        )
        bad_news = hookscore.score(
            "Halo guys hari ini kita bakal bahas sebuah berita yang sangat menggemparkan dan luar biasa banget.",
            mode="news",
        )
        self.assertGreater(good_news[1], bad_news[1])
        self.assertGreaterEqual(good_news[1], 70)
        self.assertIn("CLARITY", good_news[0])

    def test_cli_missing_file_fails(self):
        code, _, err = run("hookscore.py", "nope.txt")
        self.assertNotEqual(code, 0)
        self.assertIn("no such file", err)


class Title(unittest.TestCase):
    def test_four_word_thumbnail_flagged(self):
        r = title.check("Why your 2026 channel stalls", "IT WAS THE HOOK")
        self.assertIn("thumb-length", [k for k, _ in r["issues"]])

    def test_three_word_thumbnail_ok(self):
        r = title.check("Why your 2026 channel stalls", "ONE BAD LINE")
        self.assertNotIn("thumb-length", [k for k, _ in r["issues"]])

    def test_indonesian_duplicate_and_vague(self):
        r = title.check("Rahasia Gila Terowongan 50 Meter Tokyo", "TEROWONGAN TOKYO")
        kinds = [k for k, _ in r["issues"]]
        self.assertIn("duplicate", kinds)
        self.assertIn("vague", kinds)

    def test_arabic(self):
        r = title.check("ليه التطبيق واقع على السيرفر؟", "السيرفر واقع")
        kinds = [k for k, _ in r["issues"]]
        self.assertIn("duplicate", kinds)
        self.assertNotIn("front-load", kinds)
        self.assertIn("open question in the title", r["good"])


class Chapters(unittest.TestCase):
    def test_valid_and_on_section_breaks(self):
        ch, ok = chapters.chapter(deadair.load(fixture("talk.srt")), target=5)
        self.assertTrue(ok)
        self.assertEqual(ch[0]["label"], "00:00")

    def test_indonesian_stopwords_filtered(self):
        kw = chapters.keywords("Terowongan bawah tanah di Tokyo yang sangat dalam")
        self.assertNotIn("yang", kw)
        self.assertNotIn("sangat", kw)
        self.assertIn("terowongan", kw)


class Retention(unittest.TestCase):
    def test_percent_with_duration_cli(self):
        code, out, _ = run("retention.py", "--duration", "600", "retention_pct.csv", "--json")
        self.assertEqual(code, 0, out)
        self.assertEqual(json.loads(out)["cliffs"][0]["at_seconds"], 234.0)


class Swipe(unittest.TestCase):
    def test_same_label_as_hookscore(self):
        for t in ("Stop wasting your mornings", "I tried posting daily for 30 days", "Why nobody opens this?"):
            self.assertEqual(swipe.classify(t), hookscore.classify(t)[0])


class Shorts(unittest.TestCase):
    def test_finds_self_contained_spans(self):
        kept = shorts.pick(shorts.candidates(deadair.load(fixture("talk.srt"))), top=5)
        self.assertGreaterEqual(len(kept), 3)
        self.assertIn("padahal", shorts.DANGLING)


class SourceKit(unittest.TestCase):
    def test_indonesian_headings(self):
        txt = "BAB I.\nPasal 1. Awal.\n\nIsi paragraf pertama.\n\nBAB II.\nPasal 1. Akhir.\n\nIsi kedua.\n"
        with tempfile.NamedTemporaryFile("w", suffix=".txt", delete=False, encoding="utf-8") as f:
            f.write(txt)
            path = f.name
        try:
            heads = sourcekit.index(sourcekit.read(path))
            self.assertEqual([h["title"] for h in heads], ["BAB I.", "Pasal 1. Awal.", "BAB II.", "Pasal 1. Akhir."])
            out = sourcekit.show(path, "BAB II > Pasal 1")
            self.assertTrue(any("Isi kedua" in l for l in out))
        finally:
            os.unlink(path)


class ScriptCheck(unittest.TestCase):
    PARA_ID = (
        "Pada malam itu semua sensor di ruang kendali menunjukkan angka normal. "
        "Tidak ada satu pun petugas yang menduga bahwa pipa utama di bawah bendungan sudah retak sejak dua jam sebelumnya."
    )

    def test_indonesian_story_script_passes(self):
        hook = "Tiga menit sebelum bendungan itu jebol, ruang kendali justru mencatat tekanan air turun drastis. " + self.PARA_ID
        mid = "Namun catatan kotak hitam menunjukkan hal yang sama sekali berbeda dari laporan resmi mereka pada malam itu."
        text = "\n\n".join([hook, self.PARA_ID, mid + " " + self.PARA_ID[:70].rstrip() + ".", self.PARA_ID, self.PARA_ID])
        r = scriptcheck.check(text, names=[], sources=[], lo=100, hi=500, mode="story", require_sources=False)
        self.assertEqual(r["errors"], [])
        self.assertEqual(r["warnings"], [])

    def test_formats_cli(self):
        self.assertEqual(scriptcheck.FORMATS["short"], (100, 240))
        self.assertEqual(scriptcheck.FORMATS["mini"], (750, 1300))
        self.assertEqual(scriptcheck.FORMATS["deep"], (1500, 3500))

    def test_warns_when_where_opening_and_flat_arc(self):
        boring = "Kemarin aku di kantor dan meeting berjalan sangat membosankan tanpa ada satu pun keputusan penting yang diambil oleh tim."
        flat = "Semua orang duduk diam mendengarkan penjelasan panjang dari awal sampai akhir acara berlangsung tanpa ada perubahan sama sekali."
        paras = [boring] + [flat] * 7
        r = scriptcheck.check("\n\n".join(paras), names=[], sources=[], lo=100, hi=500, hook_min=0, mode="story", require_sources=False)
        joined = "\n".join(r["warnings"])
        self.assertIn("When & Where", joined)
        self.assertIn("flat arc (kora-kora)", joined)

    def test_warns_flat_linear_connectors_and_accepts_3c_connectors(self):
        hook = "Tiga menit sebelum bendungan itu jebol, ruang kendali justru mencatat tekanan air turun drastis. " + self.PARA_ID
        flat_b1 = "Lalu petugas berjalan ke panel utama untuk melihat catatan harian yang masih kosong tanpa ada perubahan berarti sama sekali pada malam itu."
        flat_b2 = "Kemudian mereka memanggil teknisi jaga yang sedang beristirahat di pos utara sambil membawa senter kecil untuk memeriksa saluran air di bawah gedung."
        flat_b3 = "Lalu semua orang kembali ke ruang kendali untuk menunggu laporan pagi tanpa mengetahui bahwa katup pembuangan sudah retak sejak lama sekali."
        r_flat = scriptcheck.check("\n\n".join([hook, flat_b1, flat_b2, flat_b3]), names=[], sources=[], lo=100, hi=500, mode="story", require_sources=False)
        self.assertIn("linear connector chain", "\n".join(r_flat["warnings"]))

        bridge_b1 = "Tapi petugas justru menemukan catatan harian yang hilang dari meja kendali utama. " + self.PARA_ID
        bridge_b2 = "Oleh karena itu mereka langsung memanggil teknisi jaga untuk memeriksa katup pembuangan utama. " + self.PARA_ID
        bridge_b3 = "Ternyata katup pembuangan sudah retak sejak lama dan tidak pernah dilaporkan dalam inspeksi bulanan. " + self.PARA_ID
        r_3c = scriptcheck.check("\n\n".join([hook, bridge_b1, bridge_b2, bridge_b3]), names=[], sources=[], lo=100, hi=500, mode="story", require_sources=False)
        self.assertEqual(r_3c["errors"], [])
        self.assertEqual(r_3c["warnings"], [])

    def test_warns_stiff_article_phrasing(self):
        hook = "Tiga menit sebelum bendungan itu jebol, ruang kendali justru mencatat tekanan air turun drastis. " + self.PARA_ID
        stiff_b1 = "Kebocoran tersebut merupakan kegagalan teknis yang berdampak pada seluruh sistem kendali utama di ruang mesin malam itu."
        stiff_b2 = "Selain itu, hal tersebut terjadi karena tim pemeliharaan tidak memeriksa katup utama selama enam bulan berturut turut."
        stiff_b3 = "Tapi petugas akhirnya menemukan catatan cadangan yang menyelamatkan warga desa di sekitar lembah sungai sebelum air meluap."
        r = scriptcheck.check("\n\n".join([hook, stiff_b1, stiff_b2, stiff_b3]), names=[], sources=[], lo=100, hi=500, mode="story", require_sources=False)
        joined = "\n".join(r["warnings"])
        self.assertIn("stiff article phrasing", joined)
        self.assertIn("merupakan", joined)

    def test_warns_encyclopedia_filler(self):
        hook = "Tiga menit sebelum bendungan itu jebol, ruang kendali justru mencatat tekanan air turun drastis. " + self.PARA_ID
        boring_b1 = "Sebagaimana kita ketahui, perusahaan pengelola bendungan didirikan pada tahun seribu sembilan ratus delapan puluh dua di wilayah pegunungan utara."
        boring_b2 = "Tapi petugas akhirnya menemukan catatan cadangan yang menyelamatkan warga desa sebelum air meluap ke lembah." + " " + self.PARA_ID[:55].rstrip() + "."
        r = scriptcheck.check("\n\n".join([hook, boring_b1, boring_b2, self.PARA_ID]), names=[], sources=[], lo=100, hi=500, mode="story", require_sources=False)
        joined = "\n".join(r["warnings"])
        self.assertIn("boring encyclopedia/background filler", joined)
        self.assertIn("didirikan pada tahun", joined)

    def test_warns_ai_slop_and_robotic_rhythm(self):
        hook = "Riset terbaru MIT menemukan bahwa penggunaan AI pasif menurunkan daya ingat pelajar hingga lima puluh persen. " + self.PARA_ID
        slop_b1 = "Di balik kemudahannya yang luar biasa, teknologi ini tersimpan bahaya besar yang tidak cuma mengancam pelajar tapi juga masa depan kerja."
        slop_b2 = "Pada akhirnya semua kembali ke cara kita memakainya setiap hari di era yang serba cepat ini tanpa ada batas yang jelas."
        r_slop = scriptcheck.check("\n\n".join([hook, slop_b1, slop_b2, self.PARA_ID]), names=[], sources=[], lo=100, hi=500, mode="news", require_sources=False)
        self.assertIn("AI-slop template phrasing", "\n".join(r_slop["warnings"]))

        # Uniform 13-word sentences across 10 sentences with zero short punches
        mono_s = "Teknologi baru ini mulai dipakai oleh banyak tim desain di kota besar sekarang."
        mono_p = " ".join([mono_s] * 3)
        r_mono = scriptcheck.check("\n\n".join([hook, mono_p, mono_p, mono_p, mono_p]), names=[], sources=[], lo=100, hi=500, mode="news", require_sources=False)
        self.assertIn("flat robotic rhythm", "\n".join(r_mono["warnings"]))


if __name__ == "__main__":
    unittest.main()

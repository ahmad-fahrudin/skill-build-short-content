"""Regression + Indonesian Shorts storytelling tests for build-short-content tools.

    python3 -m unittest discover -s tests -v
"""
import json, os, subprocess, sys, tempfile, unittest

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS)

import hookscore, sourcekit, scriptcheck  # noqa: E402


def run(tool, *args):
    r = subprocess.run([sys.executable, os.path.join(SCRIPTS, tool), *args], capture_output=True,
                       text=True, cwd=ROOT, encoding="utf-8")
    return r.returncode, r.stdout, r.stderr


class HookScore(unittest.TestCase):
    def test_units_stay_with_figures(self):
        found = [m.group(0) for m in hookscore.CONCRETE.finditer("$500 in 3 days, 97% and 3x")]
        self.assertEqual(found, ["$500", "3 days", "97%", "3x"])

    def test_bad_hook_below_good_hook(self):
        good = hookscore.score("Lo bakal kehilangan 40% fokus dalam 30 detik kalau salah satu langkah ini?", mode="creator")[1]
        bad = hookscore.score("Halo guys selamat datang kembali di channel saya hari ini luar biasa sekali.", mode="story")[1]
        self.assertGreater(good, bad)

    def test_indonesian_story_hook_scores_high(self):
        good_id = hookscore.score(
            "Lima puluh meter di bawah jalanan Tokyo, sirene banjir mulai berbunyi padahal langit di atas kering?",
            mode="story",
        )
        bad_id = hookscore.score("Halo guys selamat datang kembali di channel saya hari ini luar biasa sekali.", mode="story")
        self.assertGreater(good_id[1], bad_id[1])
        self.assertGreaterEqual(good_id[1], 70)

    def test_news_topic_first_hook_scores_high(self):
        good_news = hookscore.score(
            "Riset terbaru dari MIT menemukan bahwa mengandalkan AI terus-terusan menurunkan aktivitas otak 50%, dan dampaknya mulai terasa.",
            mode="news",
        )
        bad_news = hookscore.score(
            "Halo guys hari ini kita bakal bahas sebuah berita yang sangat menggemparkan dan luar biasa banget.",
            mode="news",
        )
        self.assertGreater(good_news[1], bad_news[1])
        self.assertGreaterEqual(good_news[1], 70)

    def test_cli_missing_file_fails(self):
        code, _, err = run("hookscore.py", "nope.txt")
        self.assertNotEqual(code, 0)
        self.assertIn("no such file", err)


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
    def test_casual_indonesian_short_with_digits_passes(self):
        p1 = (
            "Tahun 1998, ada 1 kapal selam riset yang mendadak hilang sinyal di kedalaman 400 meter "
            "padahal kondisi laut lagi tenang banget. Kru di atas kapal sempat ngira itu cuma gangguan biasa."
        )
        p2 = (
            "Masalahnya, log radio terakhir mereka ternyata nyatet suara ketukan logam berulang setiap 3 menit sekali "
            "dari bagian lambung kapal yang seharusnya kosong. Nggak masuk akal."
        )
        p3 = (
            "Tapi pas tim penyelamat turun 12 jam kemudian, mereka nemu katup utamanya sengaja dikunci dari dalam "
            "dan semua catatan perjalanannya udah hilang tanpa jejak."
        )
        p4 = (
            "Sampai hari ini kasusnya nggak pernah ditutup resmi, karena nggak ada yang bisa jelasin siapa yang "
            "ngunci pintu itu dari dalam."
        )
        text = "\n\n".join([p1, p2, p3, p4])
        r = scriptcheck.check(text, names=[], sources=["https://example.com/report"], mode="story")
        self.assertEqual(r["errors"], [])
        self.assertEqual(r["warnings"], [])

    def test_formats_cli(self):
        self.assertEqual(scriptcheck.FORMATS["short"], (100, 200))

    def test_warns_when_where_opening_and_missing_mid_turn(self):
        p1 = "Kemarin aku di kantor dan meeting berjalan sangat membosankan tanpa ada keputusan penting dari bos sama sekali."
        p2 = "Semua orang duduk diam mendengarkan penjelasan panjang dari awal sampai akhir acara berlangsung dengan sangat tenang."
        p3 = "Setelah acara selesai semua karyawan langsung pulang ke rumah masing masing untuk beristirahat sampai besok pagi."
        r = scriptcheck.check("\n\n".join([p1, p2, p3]), names=[], sources=["https://example.com"], lo=50, hi=250, hook_min=0, mode="story")
        joined = "\n".join(r["warnings"])
        self.assertIn("When & Where", joined)
        self.assertIn("no turn in the middle", joined)

    def test_warns_stiff_formal_and_ai_slop(self):
        p1 = "Tahun 1998 kapal itu tenggelam dalam waktu 10 menit di tengah laut yang tenang dan bikin semua ahli bingung?"
        p2 = "Kebocoran tersebut merupakan kegagalan teknis yang berdampak pada seluruh sistem kendali utama di ruang mesin malam itu."
        p3 = "Di balik desainnya yang megah, kapal ini tersimpan bahaya besar yang tidak cuma mengancam kru tapi juga penumpang."
        p4 = "Tapi ternyata catatan kotaknya baru ketemu 5 tahun kemudian dan ngebuka semuanya dengan sangat jelas sekali."
        r = scriptcheck.check("\n\n".join([p1, p2, p3, p4]), names=[], sources=["https://example.com"], lo=50, hi=250, mode="story")
        joined = "\n".join(r["warnings"])
        self.assertIn("stiff article/formal phrasing", joined)
        self.assertIn("AI-slop template phrasing", joined)

    def test_warns_encyclopedia_filler_and_robotic_rhythm(self):
        p1 = "Riset terbaru MIT menemukan penggunaan AI terus menerus menurunkan aktivitas otak 50% dalam waktu singkat, dan efeknya nyata."
        p2 = "Sebagaimana kita ketahui, kampus ini didirikan pada tahun 1861 untuk melatih banyak ilmuwan muda dari seluruh penjuru dunia."
        mono = " ".join(["Teknologi baru ini mulai dipakai oleh banyak tim desain di kota besar sekarang."] * 3)
        p4 = "Tapi hasilnya bikin peneliti kaget karena skor fokus peserta malah turun jauh banget."
        r = scriptcheck.check("\n\n".join([p1, p2, mono, p4]), names=[], sources=["https://example.com"], lo=50, hi=250, mode="news")
        joined = "\n".join(r["warnings"])
        self.assertIn("boring encyclopedia/background filler", joined)
        self.assertIn("flat robotic rhythm", joined)


if __name__ == "__main__":
    unittest.main()

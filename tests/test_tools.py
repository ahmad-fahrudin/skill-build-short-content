"""Regression + Indonesian Shorts storytelling tests for create-script-short tools.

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
        good = hookscore.score("Kamu bakal kehilangan 40% fokus dalam 30 detik kalau lewatkan satu langkah ini?", mode="creator")[1]
        bad = hookscore.score("Halo guys selamat datang kembali di channel saya hari ini luar biasa sekali.", mode="story")[1]
        self.assertGreater(good, bad)

    def test_meta_news_hook_penalized_below_concrete_contrast(self):
        sharp = hookscore.score(
            "Tiket Gunung Sumbing cuma 50 ribu, tapi pendaki ini keluar lebih dari 30 juta biar ditandu sampai puncak.",
            mode="story",
        )[1]
        meta = hookscore.score(
            "Kasus viral di Gunung Sumbing ini aneh banget, tiket masuknya 50 ribu tapi pendaki keluar 30 juta.",
            mode="story",
        )[1]
        self.assertGreater(sharp, meta)
        self.assertGreaterEqual(sharp, 65)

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
            "Tahun 1998, ada 1 kapal selam riset mendadak hilang sinyal.\n"
            "Kedalamannya 400 meter, padahal laut di atas lagi tenang banget.\n"
            "Kru di atas kapal sempat ngira itu cuma gangguan biasa."
        )
        p2 = (
            "Masalahnya, log radio terakhir mereka nyatet suara ketukan logam.\n"
            "Bunyinya berulang tiap 3 menit dari lambung kapal yang kosong.\n"
            "Nggak masuk akal."
        )
        p3 = (
            "Tapi pas tim penyelamat turun 12 jam kemudian, katup utamanya terkunci.\n"
            "Semua catatan perjalanan juga udah hilang tanpa jejak."
        )
        p4 = (
            "Sampai hari ini kasusnya nggak pernah ditutup resmi oleh otoritas setempat.\n"
            "Nggak ada yang bisa jelasin siapa yang ngunci pintu itu dari dalam.\n"
            "Dan suara ketukan itu masih bikin aku merinding."
        )
        text = "\n\n".join([p1, p2, p3, p4])
        r = scriptcheck.check(text, names=[], sources=["https://example.com/report"], mode="story")
        self.assertEqual(r["errors"], [])
        self.assertEqual(r["warnings"], [])

    def test_formats_cli(self):
        self.assertEqual(scriptcheck.FORMATS["short"], (100, 165))

    def test_rejects_banned_pronouns_and_meta_news_reporting(self):
        b1 = "Kasus viral di Gunung ini bikin gue kaget karena lo pasti nggak nyangka harganya 30 juta."
        b2 = "Menurut pengelola taman itu, kemarin dia sempat jalan kaki bareng suaminya sampai pos air saja."
        b3 = "Padahal kata pengelola, sekarang dia justru sewa puluhan kru biar bisa sampai puncak dengan tenang."
        r = scriptcheck.check("\n\n".join([b1, b2, b3]), names=["Gunung"], sources=["https://example.com"], lo=40, hi=250, hook_min=0, mode="story")
        joined = "\n".join(r["errors"])
        self.assertIn("banned pronoun", joined)
        self.assertIn("meta-news", joined)
        self.assertIn("newspaper-style attribution", joined)

    def test_breath_line_beats_and_aku_kamu_pass(self):
        b1 = (
            "Tiket naik gunung itu cuma 50 ribu.\n"
            "Tapi perempuan ini malah bayar 30 juta lebih biar ditandu ke puncak.\n"
            "Sebelum kamu mikir dia lagi cedera, bukan.\n"
            "Dia sehat."
        )
        b2 = (
            "Di jalur yang bikin dengkul gemeter, aku lihat puluhan orang bekerja buat satu tamu.\n"
            "Sepuluh orang khusus pikul tandu, ditambah 15 porter lokal yang bawa tenda dan logistik."
        )
        b3 = (
            "Kenapa sampai segitunya?\n"
            "Ternyata dulu dia pernah coba jalan kaki di jalur yang sama, tapi cuma kuat sampai pos air.\n"
            "Jadi kali ini dia balik bawa 18 juta khusus tim tandu dan ratusan ribu buat porter."
        )
        b4 = (
            "Aku aja masih nggak habis pikir, karena kabarnya setelah turun dia ngincar puncak gunung berikutnya."
        )
        r = scriptcheck.check("\n\n".join([b1, b2, b3, b4]), names=[], sources=["https://example.com"], mode="story")
        self.assertEqual(r["errors"], [])
        self.assertEqual(r["warnings"], [])

    def test_rejects_breathless_long_lines_and_comma_chains(self):
        b1 = "Anthropic baru saja membongkar jaringan penipuan lowongan sopir berbonus 15 ribu dolar di 20 negara yang terus mengancam nyawa para pelamar kerja sipil ke medan perang Ukraina."
        b2 = "Pelamar disuruh unduh aplikasi visa di luar toko resmi, lalu kamera, lokasi, dan pesan HP disadap, sementara paspornya ditarik agen lokal untuk dikirim."
        b3 = "Sekarang akun mereka udah diblokir, tapi bikin merinding lihat chatbot seramah itu dipakai membujuk orang butuh kerja."
        r = scriptcheck.check("\n\n".join([b1, b2, b3]), names=["Anthropic", "HP"], sources=["https://example.com"], lo=40, hi=250, hook_min=0, mode="news")
        self.assertTrue(any("out of breath" in e for e in r["errors"]))
        self.assertTrue(any("breathless" in w or "comma chain" in w for w in r["warnings"]))
        self.assertGreater(hookscore.brevity("Chatbot AI menjebak pelamar kerja lewat bonus 15 ribu dolar.", max_words=20),
                           hookscore.brevity(b1, max_words=20))

    def test_warns_choppy_pantun_staccato_rhythm(self):
        b1 = "Anthropic baru ungkap jebakan Rusia.\nBonusnya 15 ribu dolar.\nUjungnya bukan kerja.\nTapi perang Ukraina."
        b2 = "Targetnya 20 negara.\nTermasuk Indonesia juga.\nIklannya jadi sopir.\nGajinya 2.500 dolar.\nBalasannya ramah.\nPadahal AI."
        b3 = "Korban disuruh instal aplikasi.\nIsinya ternyata penyadap.\nPaspor lalu ditarik.\nKontraknya militer 1 tahun."
        r = scriptcheck.check("\n\n".join([b1, b2, b3]), names=["Anthropic", "AI"], sources=["https://example.com"], lo=40, hi=250, hook_min=0, mode="news")
        self.assertTrue(any("pantun-like rhythm" in w for w in r["warnings"]))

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

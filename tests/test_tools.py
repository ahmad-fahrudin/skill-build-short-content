"""Regression + Bang David style & standalone GPU TTS tests for create-script-short.

    python3 -m unittest discover -s tests -v
"""
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SCRIPTS = os.path.join(ROOT, "scripts")
sys.path.insert(0, SCRIPTS)

import generate_vo, hookscore, scriptcheck, sourcekit  # noqa: E402


def run(tool, *args):
    r = subprocess.run([sys.executable, os.path.join(SCRIPTS, tool), *args], capture_output=True,
                       text=True, cwd=ROOT, encoding="utf-8")
    return r.returncode, r.stdout, r.stderr


class HookScore(unittest.TestCase):
    def test_units_stay_with_figures(self):
        found = [m.group(0) for m in hookscore.CONCRETE.finditer("$500 in 3 days, 97%, 18 ms and 3x")]
        self.assertEqual(found, ["$500", "3 days", "97%", "18 ms", "3x"])

    def test_consequence_contrast_beats_abstract_leaderboard(self):
        david = hookscore.score(
            "AI salah jawab, lu masih bisa protes. Tapi kalau AI salah proses refund pelanggan, yang protes finance.",
            mode="story",
        )
        leaderboard = hookscore.score(
            "AI baru ini ngalahin GPT 5 sama Gemini 3 di satu leaderboard riset dan nggak bisa diajak ngobrol.",
            mode="story",
        )
        self.assertGreater(david[1], leaderboard[1])
        self.assertEqual(david[2], "Consequence Contrast (David)")
        self.assertGreaterEqual(david[1], 65)

    def test_napkin_math_and_bs_callout_score_strong(self):
        math_hook = hookscore.score(
            "Kalau margin kalian 20% dan potongan marketplace 15%, itu 75% untung kalian udah dimakan.",
            mode="news",
        )
        bs_hook = hookscore.score(
            "Kalau dia beneran cuan miliaran dari AI, ngapain jualan kelas 300 ribu?",
            mode="story",
        )
        self.assertGreaterEqual(math_hook[1], 65)
        self.assertGreaterEqual(bs_hook[1], 60)

    def test_aku_kamu_and_saya_anda_penalized(self):
        good = hookscore.score(
            "Kalau margin kalian 20% dan potongan marketplace 15%, 75% untung lu udah dimakan.",
            mode="news",
        )[1]
        old = hookscore.score(
            "Kalau margin kamu 20% dan potongan marketplace 15%, 75% untung aku udah dimakan.",
            mode="news",
        )[1]
        self.assertGreater(good, old)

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
    def test_formats_match_david_wpm(self):
        self.assertEqual(scriptcheck.FORMATS["short"], (115, 165))
        self.assertEqual(scriptcheck.FORMATS["reel"], (170, 260))
        self.assertEqual(scriptcheck.FORMATS["deep"], (290, 520))

    def test_bang_david_short_passes_cleanly(self):
        b1 = (
            "AI salah jawab, lu masih bisa protes.\n"
            "Tapi kalau AI salah proses refund pelanggan, yang protes finance.\n"
            "Makanya AI jago ngomong belum tentu boleh dikasih wewenang."
        )
        b2 = (
            "Kalian pernah nggak lihat orang pamerin gedung karyawan AI 100% otomatis.\n"
            "Katanya kita tinggal duduk santai, tapi ujungnya gimik jualan kelas."
        )
        b3 = (
            "Masalahnya, model LLM bansos 10 dolar tuh udah cukup buat ngerjain tugas harian kalian.\n"
            "Teman-teman bayangin aja, kalau dia beneran cuan miliaran dari AI, ngapain jualan kelas 300 ribu.\n"
            "Bullshit itu."
        )
        b4 = (
            "Yang benar tuh kasih tiap agent 1 tugas simpel dengan pengawasan manusia yang jelas.\n"
            "Anjir, fundamental aja nggak punya tapi jualan mimpi ke kalian semua tiap hari.\n"
            "Itu sama kayak tukang kayu jualan PC gaming buat bikin konten."
        )
        r = scriptcheck.check("\n\n".join([b1, b2, b3, b4]), names=["LLM", "AI", "PC"], sources=["https://example.com"], mode="story")
        self.assertEqual(r["errors"], [])
        self.assertEqual(r["warnings"], [])

    def test_bang_david_reel_and_deep_ranges(self):
        beat = (
            "Kalau margin kalian 20% dan potongan marketplace 15%, itu 75% untung kalian udah dimakan.\n"
            "Misalnya nih lu jual 100.000 dengan modal 80.000, jadi selisih awalnya cuma 20.000.\n"
            "Begitu dipotong biaya platform 15.000, sisa 5.000 doang.\n"
            "Boncos pelan-pelan.\n"
            "Masalahnya banyak penjual nggak sadar hitungan kasar ini sebelum iklan mereka jalan terus.\n"
            "Padahal kalian bisa arahin pembeli lama ke toko sendiri biar marginnya tetap sehat."
        )
        reel_text = "\n\n".join([beat] * 3)
        r_reel = scriptcheck.check(reel_text, names=[], sources=["https://example.com"], lo=170, hi=260, mode="news")
        self.assertEqual(r_reel["errors"], [])
        self.assertEqual(r_reel["warnings"], [])

        deep_text = "\n\n".join([beat] * 6)
        r_deep = scriptcheck.check(deep_text, names=[], sources=["https://example.com"], lo=290, hi=520, mode="news")
        self.assertEqual(r_deep["errors"], [])
        self.assertEqual(r_deep["warnings"], [])

    def test_rejects_aku_kamu_and_saya_anda_and_meta_news(self):
        b1 = "Kasus viral ini bikin aku kaget karena kamu pasti nggak nyangka harganya 30 juta menurut pengelola."
        b2 = "Saya rasa Anda juga tahu kalau kemarin dia sudah jalan kaki bareng suaminya sampai pos air."
        b3 = "Padahal kata pengelola, sekarang dia justru sewa puluhan kru biar bisa sampai puncak tenang."
        r = scriptcheck.check("\n\n".join([b1, b2, b3]), names=[], sources=["https://example.com"], lo=40, hi=250, hook_min=0, mode="story")
        joined = "\n".join(r["errors"])
        self.assertIn("banned pronoun", joined)
        for pron in ("aku", "kamu", "saya", "anda"):
            self.assertIn(pron, joined)
        self.assertIn("meta-news", joined)
        self.assertIn("newspaper-style attribution", joined)

    def test_warns_leaderboard_hook_and_ai_translate(self):
        b1 = "AI baru ini ngalahin GPT 5 sama Gemini 3 di satu leaderboard riset tanpa ampun."
        b2 = "Model ini dilatih buat menyenangkan manusia dan memberi probabilitas ke sistem belakang."
        b3 = "Tapi kenyataannya bahasa kaku begitu malah bikin penonton langsung kabur dari video kalian."
        r = scriptcheck.check("\n\n".join([b1, b2, b3]), names=["AI", "GPT", "Gemini"], sources=["https://example.com"], lo=30, hi=200, hook_min=0, mode="news")
        joined = "\n".join(r["warnings"])
        self.assertIn("leaderboard/benchmark hook", joined)
        self.assertIn("AI-translate Indonesian phrasing", joined)

    def test_rejects_breathless_long_lines_and_comma_chains(self):
        b1 = "Anthropic baru saja membongkar jaringan penipuan lowongan sopir berbonus 15 ribu dolar di 20 negara yang terus mengancam nyawa para pelamar kerja sipil ke medan perang Ukraina."
        b2 = "Pelamar disuruh unduh aplikasi visa di luar toko resmi, lalu kamera, lokasi, dan pesan HP disadap, sementara paspornya ditarik agen lokal untuk dikirim."
        b3 = "Sekarang akun mereka udah diblokir, tapi bikin merinding lihat chatbot seramah itu dipakai membujuk orang butuh kerja."
        r = scriptcheck.check("\n\n".join([b1, b2, b3]), names=["Anthropic", "HP"], sources=["https://example.com"], lo=40, hi=250, hook_min=0, mode="news")
        self.assertTrue(any("out of breath" in e for e in r["errors"]))
        self.assertTrue(any("breathless" in w or "comma chain" in w for w in r["warnings"]))

    def test_warns_choppy_pantun_staccato_rhythm(self):
        b1 = "Anthropic baru ungkap jebakan Rusia.\nBonusnya 15 ribu dolar.\nUjungnya bukan kerja.\nTapi perang Ukraina."
        b2 = "Targetnya 20 negara.\nTermasuk Indonesia juga.\nIklannya jadi sopir.\nGajinya 2.500 dolar.\nBalasannya ramah.\nPadahal AI."
        b3 = "Korban disuruh instal aplikasi.\nIsinya ternyata penyadap.\nPaspor lalu ditarik.\nKontraknya militer 1 tahun."
        r = scriptcheck.check("\n\n".join([b1, b2, b3]), names=["Anthropic", "AI"], sources=["https://example.com"], lo=40, hi=250, hook_min=0, mode="news")
        self.assertTrue(any("pantun-like rhythm" in w for w in r["warnings"]))

    def test_warns_when_where_opening_and_missing_mid_turn(self):
        p1 = "Kemarin gua di kantor dan meeting berjalan sangat membosankan tanpa ada keputusan penting dari bos sama sekali."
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


class GenerateVO(unittest.TestCase):
    def test_presets_present_and_standalone_gpu_only(self):
        for k in ("id-david", "id-david-rant", "id-david-story"):
            self.assertIn(k, generate_vo.PRESETS)
        src = Path(SCRIPTS, "generate_vo.py").read_text(encoding="utf-8")
        self.assertNotIn("create-video-content", src)
        self.assertNotIn('device="cpu"', src)
        self.assertNotIn("use_cuda=False", src)
        self.assertIn("use_cuda=True", src)
        self.assertIn('device="cuda"', src)

    def test_parse_markdown_strips_wrapper_and_tags(self):
        md = (
            "# Judul Tajam Banget\n\n"
            "**Caption:** Tes caption #ai\n\n"
            "---\n\n"
            "[mood tegas] AI salah jawab, lu masih bisa protes. [pause 0.5]\n\n"
            "Tapi kalau salah proses refund, yang protes finance.\n\n"
            "---\n\n"
            "## Sumber\n"
            "- [Contoh](https://example.com)\n"
        )
        with tempfile.NamedTemporaryFile("w", suffix=".md", delete=False, encoding="utf-8") as f:
            f.write(md)
            path = Path(f.name)
        try:
            beats = generate_vo.parse_script(path)
            self.assertEqual(len(beats), 2)
            self.assertEqual(beats[0]["text"], "AI salah jawab, lu masih bisa protes.")
            self.assertAlmostEqual(beats[0]["pause_after"], 0.5)
            self.assertEqual(beats[0]["rate"], "+14%")
            self.assertEqual(beats[1]["text"], "Tapi kalau salah proses refund, yang protes finance.")
        finally:
            path.unlink()


if __name__ == "__main__":
    unittest.main()

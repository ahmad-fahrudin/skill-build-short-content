---
name: create-script-short
description: >-
  Indonesian factual storytelling & tech/business Shorts scriptwriter in Bang David
  Alfa Sunarna's authentic style (gua/lu/kalian, blak-blakan, anti-gimmick,
  napkin math, everyday consequence hooks) with deep multi-source research,
  3 duration formats (~170 WPM: short 45-55s, reel 60-90s, deep 2-3m), and
  standalone NVIDIA GPU TTS audio preview (`scripts/generate_vo.py`) so the user
  hears the exact tone and pacing before recording.
---

# Bang David Style Shorts Scriptwriter (`create-script-short`)

Workflow khusus untuk riset fakta mendalam, penulisan naskah **YouTube Shorts / Reels / TikTok ala Bang David Alfa Sunarna** (`gua / lu / kalian` + `teman-teman`, blak-blakan, tajam, berbasis angka & analogi membumi), **plus audio preview TTS standalone full-GPU** supaya kamu bisa langsung dengar nada, jeda, dan tempo baca (~170 WPM) sebelum rekaman.

`SKILL_DIR` = `~/.gemini/config/skills/create-script-short` (simpan semua hasil kerja seperti `research.md`, file naskah `.md`, dan audio preview `.wav` di folder proyek aktif user, bukan di `$SKILL_DIR`). Skill ini **100% standalone** — tidak bergantung pada kode dari skill lain.

## Prinsip Utama

1. **Suara Bang David 100% ([voice.md](voice.md) & [references/voice-and-humor.md](references/voice-and-humor.md))**: Selalu baca `$SKILL_DIR/voice.md` sebelum menulis. Wajib pakai **`gua / lu / kalian`** (+ `kita` dan `teman-teman` secukupnya; `gue / lo` boleh sesekali). **Dilarang keras** memakai `aku / kamu` (gaya lama sudah dihapus) maupun gaya kaku `saya / Anda`. Pembawaan blak-blakan, skeptis sehat, logis, cepat (~170 WPM), dan membumi (*enggak, udah, aja, nih, tuh, kan, banget, gimmick, slop, bansos, cuan*). Ekspresi blak-blakan (*anjir, waduh, damn, bullshit, bohong*) boleh dipakai tepat sasaran saat mengkritik omong kosong/gimmick—jangan pernah dipakai bercanda soal korban atau tragedi.
2. **Riset Dalam Dulu, Kunci 1 Angle + Sikap Tegas ([references/research-and-factcheck.md](references/research-and-factcheck.md))**: Kumpulkan fakta dari **minimal 2–3 sumber primer/kredibel** lewat `search_web` (atau `sourcekit.py` untuk teks panjang) ke **`research.md`**, termasuk **bahan hitungan kasar** (harga, margin, latensi, rasio) dan **contoh dunia nyata**. Sebelum menulis, kunci **1 Angle + 1 Sikap (Stance)** tegas—jangan netral seperti berita koran.
3. **Hook Konsekuensi Harian / Hitungan Kasar, Bukan Leaderboard / Meta-Berita**: Mulai langsung dengan kontras konsekuensi sehari-hari (*"AI salah jawab, lu masih bisa protes. Tapi kalau AI salah proses refund..."*), hitungan kasar (*"margin 20%, potongan 15%, 75% untung lu dimakan"*), atau *BS call-out* (*"kalau beneran cuan miliaran, ngapain jualan kelas?"*). **Dilarang** membuka dengan meta-berita (*"Kasus viral..."*, *"Fenomena ini..."*), kutipan wartawan (*"Menurut pengelola..."*), atau hook leaderboard/press-release abstrak (*"ngalahin GPT X di satu leaderboard riset"*).
4. **Aliran Napas Cepat Mengalir (~170 WPM) & Nol Arahan Visual**: Tulis dalam **5 beat mengalir** dengan baris **8–17 kata** per tarikan napas (sesekali kalimat pendek 3–6 kata buat hantaman punchline). **Dilarang** kalimat marathon (> 20 kata / 3+ koma) maupun potongan staccato kaku ala pantun/robot. Jangan taruh arahan kamera, `[ON SCREEN]`, `[SFX]`, `[DELIVERY]`, skor hook, atau jargon framework di output akhir.
5. **Nol Karangan & Nol Bahasa Terjemahan AI**: Jangan pernah mengarang angka, benchmark, kutipan, atau motif. Hindari kalimat kaku rasa terjemahan AI (*"menyenangkan manusia"*, *"memberi probabilitas"*, *"konsekuensinya adalah"*). Setiap klaim wajib cocok 100% dengan `research.md`.

## Format Durasi (Tempo Asli Bang David ~170 WPM)

| `--format` | Durasi Target | Rentang Kata (`scriptcheck.py`) | Ideal |
|---|---|---|---|
| `short` *(default)* | ~45–55 detik | `115–165` kata | `125–155` kata |
| `reel` | ~60–90 detik | `170–260` kata | `190–240` kata |
| `deep` | ~2–3 menit | `290–520` kata | `340–460` kata |

## Alur Kerja

### 1. Deep Content Research → `research.md`
Ikuti protokol di [references/research-and-factcheck.md](references/research-and-factcheck.md):
- Riset multi-sumber (`search_web` / `sourcekit.py`) untuk mengunci kronologi, angka pemukul (biaya, margin, latensi, skala), **contoh dunia nyata**, dan cek **anti-hoaks / mitos vs fakta**.
- Simpan bank fakta lengkap ke **`research.md`** di folder proyek user.

### 2. Kunci 1 Angle, Sikap Tegas (Stance), & Analogi Inti (Diam-Diam)
Sebelum menyusun hook, kunci secara internal:
- **Angle tunggal & stance**: Posisi tegas gua apa? (Contoh: *gimmick vs proses fundamental*, *solusi udah ada tapi nggak mau*, *hitungan margin yang bikin boncos*, *peluang unik yang nggak kelihatan*).
- **Analogi membumi**: Jargon rumit ini mau diterjemahkan ke perumpamaan warung/kehidupan sehari-hari apa?
- Buang 80% detail administratif dari `research.md` yang tidak melayani angle tersebut.

### 3. Uji Hook Terkuat (Diam-Diam)
Buat beberapa kandidat pembuka (0–4 detik pertama) yang langsung menohok konsekuensi nyata, hitungan kasar, atau *call-out* gimmick—tanpa salam, tanpa meta-berita, dan tanpa hook leaderboard abstrak.
Uji diam-diam pakai `hookscore.py`:

```bash
python3 $SKILL_DIR/scripts/hookscore.py hooks.txt --mode story  # cerita nyata, opini, misteri, tokoh
python3 $SKILL_DIR/scripts/hookscore.py hooks.txt --mode news   # berita tech/bisnis, riset, temuan baru
```

Pakai hook pemenang sebagai baris pembuka naskah (jangan tampilkan skor atau daftar kandidat di output akhir).

### 4. Tulis 5 Beat Mengalir & Cek Otomatis (`scriptcheck.py`)
Tulis naskah mengikuti [voice.md](voice.md) dan [references/voice-and-humor.md](references/voice-and-humor.md):
- **Beat 1 (Hook)**: Kontras konsekuensi harian / hitungan kasar / *BS call-out*.
- **Beat 2 (Konteks & Analogi)**: Jelaskan istilah ribet pakai analogi sehari-hari yang langsung nangkep.
- **Beat 3 (Masalahnya / Twist & Bukti)**: Masuk pakai `masalahnya`, `tapi`, `padahal`, `ternyata`, lempar angka/bukti konkret dari `research.md`.
- **Beat 4 (Contoh Dunia Nyata)**: Tunjukkan kejadian atau simulasi nyata yang jelas (bukan teori ngawang).
- **Beat 5 (Punchline / Takeaway Tajam)**: Tutup pakai 1–2 kalimat sikap tegas atau ironi yang nempel di kepala.
- **Format angka**: Angka biasa (`1998`, `18 ms`, `75%`, `10 dolar`, `100.000`). Hindari `;`, `[`, `]`, `—`, `--`.

Jalankan pemeriksaan otomatis secara diam-diam:

```bash
python3 $SKILL_DIR/scripts/scriptcheck.py script.json --mode story --format short
# Pilihan lain: --mode news, --format reel, --format deep
```

Perbaiki semua error/warning dan lakukan **Fact-Check Gate** (cocokkan setiap klaim dengan `research.md`).

### 5. Generate Audio Preview Nada Baca (Standalone Full-GPU TTS)
Setelah naskah `.md` final ditulis mengikuti [templates/script-output.md](templates/script-output.md), langsung buatkan file audio preview menggunakan **`scripts/generate_vo.py`** (standalone, memakai `~/.editorial-raea/venv/bin/python` agar akses `onnxruntime-gpu` + `piper_tts` CUDA aktif):

```bash
# Default: 100% offline full-GPU (Piper CUDA + faster-whisper CUDA, tanpa fallback CPU)
~/.editorial-raea/venv/bin/python $SKILL_DIR/scripts/generate_vo.py \
  --script path/to/naskah.md \
  --out path/to/vo_preview.wav \
  --preset id-david

# Opsional: cloud gratis ekspresif (edge-tts id-ID-ArdiNeural, bukan GPU lokal)
~/.editorial-raea/venv/bin/python $SKILL_DIR/scripts/generate_vo.py \
  --script path/to/naskah.md \
  --out path/to/vo_preview.wav \
  --preset id-david \
  --engine edge-tts
```

File `.md` otomatis dibersihkan (judul `#`, `**Caption:**`, dan `## Sumber` dilewati). Output menghasilkan `vo_preview.wav` (48 kHz stereo PCM), `vo_preview.beats.json` (durasi per beat + **WPM aktual** terhadap target ~170 WPM), dan `vo_preview.words.json`.

> **Mandatory NVIDIA GPU Policy:** Mode `--engine piper` wajib memakai `use_cuda=True` (`CUDAExecutionProvider`) dan `faster-whisper` wajib `device="cuda"` — dilarang keras menambahkan fallback CPU. Jika CUDA/VRAM/model gagal, laporkan error aslinya dan berhenti.

### 6. Kirim Hasil Akhir yang Bersih
Simpan naskah final ke file `.md` di folder proyek mengikuti [templates/script-output.md](templates/script-output.md):
- **1 Judul tajam** + **Caption singkat**
- **Naskah siap baca** (baris pendek per napas, murni teks cerita tanpa catatan visual/scene)
- **Daftar Sumber terverifikasi** di bagian bawah

Di balasan chat, cukup tautkan file `naskah.md`, `research.md`, dan `vo_preview.wav`, beri ringkasan 1–2 baris (judul + jumlah kata + durasi/WPM audio preview), dan tanyakan apakah ada bagian atau nada yang mau diubah.

---
name: build-short-content
description: >-
  Indonesian factual storytelling Shorts scriptwriter (~45–60 seconds) with deep
  multi-source content research. Researches primary sources, cross-checks dates,
  numbers, and hoaxes into a separate `research.md` fact bank, then distills the
  sharpest verified story into a natural, human-sounding (`gue/lo/kalian`) spoken
  Short script—without visual/scene directions or framework bloatware. Use when the
  user asks to research and write a factual YouTube Short / TikTok / Reels storytelling
  script.
---

# Factual Storytelling Shorts (`build-short-content`)

Workflow khusus untuk riset fakta mendalam dan penulisan naskah **YouTube Shorts / Reels / TikTok berbasis cerita nyata (~45–60 detik)** dalam Bahasa Indonesia kasual yang terasa benar-benar seperti manusia.

`SKILL_DIR` = `~/.gemini/config/skills/build-short-content` (simpan file hasil kerja seperti `research.md` dan file naskah `.md` di folder proyek aktif user, bukan di `$SKILL_DIR`).

## Prinsip Utama

1. **Suara Manusia Tongkrongan (`voice.md` & [references/voice-and-humor.md](references/voice-and-humor.md))**: Selalu baca `$SKILL_DIR/voice.md` sebelum menulis. Pakai **`gue / lo / kalian`** yang cepat, ekspresif, ada reaksi emosional jujur (*geregetan, kaget, nggak habis pikir, merinding, kagum*), ritme pendek-panjang yang variatif, dan bebas gaya artikel atau template AI-slop.
2. **Riset Mendalam Dulu, Naskah Padat Kemudian ([references/research-and-factcheck.md](references/research-and-factcheck.md))**: Kumpulkan fakta dari **minimal 2–3 sumber primer/kredibel** lewat `search_web` (atau `sourcekit.py` untuk teks panjang), cek kronologi, angka pasti, kejanggalan, dan mitos/hoaks—lalu simpan bank fakta lengkap ke **`research.md`** di folder proyek.
3. **Nol Karangan & Anti-Boring**: Jangan pernah mengarang angka, kutipan, atau tanggal. Naskah Short hanya mengambil 20% fakta paling tajam yang memicu rasa penasaran; fakta administratif/ensiklopedia yang membosankan cukup disimpan di `research.md`.
4. **Cerita Saja, Tanpa Arahan Scene/Visual**: Jangan menulis arahan kamera, `[ON SCREEN]`, `> *Visual:*`, `[SFX]`, atau `[DELIVERY]`. Naskah fokus 100% ke kekuatan cerita yang dibacakan.
5. **Hasil Bersih Tanpa Bloatware**: Jangan mencetak skor hook/judul, ID formula, jargon framework, atau checklist audit ke file akhir maupun chat.

## Alur Kerja

### 1. Deep Content Research → `research.md`
Ikuti protokol lengkap di [references/research-and-factcheck.md](references/research-and-factcheck.md):
- Lakukan pencarian multi-sumber (`search_web` / `sourcekit.py`) untuk mengunci:
  - Kronologi kejadian dan angka pasti (tanggal, jam, jumlah, jarak, biaya).
  - Detail emas / ironi / *plot twist* nyata yang paling jarang diketahui orang.
  - Verifikasi **anti-hoaks / mitos vs fakta** agar tidak ikut menyebarkan klaim keliru.
- Simpan bank fakta terverifikasi ke **`research.md`** di folder proyek user.

### 2. Pilih Hook Terkuat (Diam-Diam)
Buat beberapa kandidat kalimat pembuka (0–5 detik pertama yang langsung masuk ke kejanggalan, kontradiksi, atau temuan utama—tanpa salam pembuka atau basa-basi *kapan & di mana*).
Uji diam-diam pakai `hookscore.py` agar pembukanya tajam:

```bash
python3 $SKILL_DIR/scripts/hookscore.py hooks.txt --mode story  # cerita sejarah, misteri, tragedi, tokoh
python3 $SKILL_DIR/scripts/hookscore.py hooks.txt --mode news   # berita atau temuan riset terbaru
```

Langsung pakai hook pemenang sebagai **paragraf 1** naskah (jangan tampilkan skor atau daftar kandidat hook di hasil akhir kecuali user minta).

### 3. Tulis & Cek Naskah Short (~45–60 Detik)
Tulis naskah mengikuti [voice.md](voice.md) dan [references/voice-and-humor.md](references/voice-and-humor.md):
- **Target panjang**: ~110–180 kata (batas `scriptcheck.py`: `100–200` kata) dalam 3–5 paragraf pendek yang enak dibaca sekali tarik napas.
- **Format baca manusia**: Pakai angka normal (`1998`, `50%`, `3 jam`) agar gampang dibaca cepat saat rekaman. Hindari simbol berantakan (`;`, `[`, `]`, `—`, `--`).
- **Alur ketegangan**: Jangan datar pakai *"lalu... kemudian..."*—selalu balik ekspektasi di tengah pakai `tapi`, `ternyata`, `padahal`, `masalahnya`, atau `justru`, lalu tutup dengan 1 kalimat pemungkas yang nempel di kepala.

Jalankan pemeriksaan otomatis secara diam-diam:

```bash
python3 $SKILL_DIR/scripts/scriptcheck.py script.json --mode story
# Gunakan --mode news untuk topik berita/studi terbaru
```

Perbaiki semua error/warning dan lakukan **Fact-Check Gate** (pastikan setiap detail di naskah cocok 100% dengan `research.md`).

### 4. Kirim Hasil Akhir yang Bersih
Simpan naskah final ke file `.md` di folder proyek mengikuti [templates/script-output.md](templates/script-output.md):
- **1 Judul tajam** + **Caption singkat**
- **Naskah Short siap baca** (murni teks cerita, tanpa catatan visual/scene)
- **Daftar Sumber terverifikasi** di bagian bawah

Di balasan chat, cukup tautkan file naskah + `research.md`, beri ringkasan 1–2 baris (judul + jumlah kata), dan tanyakan apakah ada bagian yang mau diubah.

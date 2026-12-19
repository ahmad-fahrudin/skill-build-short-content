---
name: create-script-short
description: >-
  Indonesian factual storytelling Shorts scriptwriter (~45–55 seconds) with deep
  multi-source content research. Researches primary sources, cross-checks dates,
  numbers, and hoaxes into a separate `research.md` fact bank, locks one sharp
  story angle, then distills it into a natural, human-sounding (`aku/kamu`)
  spoken Short script in breathable short lines—without news-summary bloat or
  visual/scene directions. Use when the user asks to research and write a factual
  YouTube Short / TikTok / Reels storytelling script.
---

# Factual Storytelling Shorts (`create-script-short`)

Workflow khusus untuk riset fakta mendalam dan penulisan naskah **YouTube Shorts / Reels / TikTok berbasis cerita nyata (~45–55 detik)** dalam Bahasa Indonesia kasual `aku / kamu` yang terasa hangat, ekspresif, dan benar-benar seperti teman yang lagi cerita.

`SKILL_DIR` = `~/.gemini/config/skills/create-script-short` (simpan file hasil kerja seperti `research.md` dan file naskah `.md` di folder proyek aktif user, bukan di `$SKILL_DIR`).

## Prinsip Utama

1. **Suara Teman Cerita (`voice.md` & [references/voice-and-humor.md](references/voice-and-humor.md))**: Selalu baca `$SKILL_DIR/voice.md` sebelum menulis. Wajib pakai **`aku / kamu`** (boleh pakai `kita`, dan `kalian` hanya sesekali jika menyapa ramai-ramai; **dilarang keras** `gue/lo/lu/saya/Anda`). Pembawaan santai, ekspresif, penuh rasa penasaran atau heran yang jujur, dan pakai bahasa lisan sehari-hari (*nggak, udah, sih, lho, kan*).
2. **Riset Dalam Dulu, Kunci 1 Angle Cerita Kemudian ([references/research-and-factcheck.md](references/research-and-factcheck.md))**: Kumpulkan fakta dari **minimal 2–3 sumber primer/kredibel** lewat `search_web` (atau `sourcekit.py` untuk teks panjang) ke **`research.md`**. Sebelum menulis satu kata pun, **wajib pilih 1 Angle Cerita & Emosi Inti** (misalnya ironi, motif manusia, atau kontras paling tajam). Jangan merangkum semua kronologi berita atau menumpuk detail administratif (kecamatan, nama instansi rutin, tanggal lengkap) ke dalam naskah.
3. **Adegan Nyata, Bukan Pembaca Berita**: Mulai langsung dari adegan, kontras, atau tindakan nyata—**dilarang** membuka dengan meta-berita (*"Kasus viral..."*, *"Fenomena ini..."*, *"Berita terbaru..."*) atau menumpuk kutipan koran (*"Menurut pengelola..."*, *"Berdasarkan keterangan..."*, *"Netizen ramai debat..."*).
4. **Aliran Napas Natural & Nol Arahan Visual**: Tulis dalam **baris per tarikan napas yang mengalir wajar** (idealnya **8–17 kata** per kalimat, total **115–150 kata**) supaya enak diucapkan seperti teman ngobrol—tidak terlalu panjang sampai kehabisan napas, tapi juga **tidak terputus-putus kaku seperti pantun atau robot**. Jangan menulis arahan kamera, `[ON SCREEN]`, `[SFX]`, `[DELIVERY]`, skor hook, atau jargon framework ke file akhir maupun chat.
5. **Nol Karangan**: Jangan pernah mengarang angka, kutipan, motif yang tidak terbukti, atau tanggal. Setiap klaim wajib cocok 100% dengan `research.md`.

## Alur Kerja

### 1. Deep Content Research → `research.md`
Ikuti protokol lengkap di [references/research-and-factcheck.md](references/research-and-factcheck.md):
- Lakukan pencarian multi-sumber (`search_web` / `sourcekit.py`) untuk mengunci kronologi, angka pasti, detail emas / motif manusia, serta verifikasi **anti-hoaks / mitos vs fakta**.
- Simpan bank fakta lengkap ke **`research.md`** di folder proyek user.

### 2. Kunci 1 Angle & Emosi Inti (Diam-Diam)
Sebelum menyusun hook, tentukan secara internal:
- **Angle tunggal**: Cerita ini mau menyorot apa? (Contoh: *motif tersembunyi di balik tindakan nekat*, *ironi biaya vs hasil*, atau *satu keputusan kecil yang memicu kejadian besar*).
- **Emosi inti**: Rasa apa yang ingin ditularkan ke penonton (*heran, geregetan, salut, merinding, atau geli karena ironi*).
- Buang 80% detail administratif dari `research.md` yang tidak melayani angle tersebut.

### 3. Uji Hook Terkuat (Diam-Diam)
Buat beberapa kandidat kalimat pembuka (0–4 detik pertama) yang langsung masuk ke kontras atau adegan nyata—tanpa salam, tanpa meta-berita (*"kasus viral"*, *"fakta unik"*), dan tanpa basa-basi *kapan & di mana*.
Uji diam-diam pakai `hookscore.py`:

```bash
python3 $SKILL_DIR/scripts/hookscore.py hooks.txt --mode story  # cerita nyata, misteri, sejarah, tokoh
python3 $SKILL_DIR/scripts/hookscore.py hooks.txt --mode news   # berita terkini atau temuan riset
```

Pakai hook pemenang sebagai baris pembuka naskah (jangan tampilkan skor atau daftar kandidat di output akhir).

### 4. Tulis dalam Format Beat Mengalir & Cek Otomatis (~45–55 Detik)
Tulis naskah mengikuti [voice.md](voice.md) dan [references/voice-and-humor.md](references/voice-and-humor.md):
- **Target panjang**: **115–150 kata** (batas toleransi `scriptcheck.py`: `100–165` kata) agar punya ruang jeda napas alami di durasi 45–55 detik tanpa harus ngebut.
- **Aliran napas lisan (bukan pantun)**: Susun dalam **4–5 blok alur (beat)**. Setiap baris idealnya **8–17 kata** (satu gagasan utuh yang enak diucapkan dalam 1 napas santai). Jangan memaksa memecah kalimat normal jadi potongan 3–6 kata terus-menerus karena hasilnya akan terdengar kaku seperti pantun atau robot—cukup selipkan kalimat pendek sesekali (1–2 kali) saat ada kejutan tajam.
- **Hindari kalimat marathon**: Jika satu kalimat tembus **> 20 kata** atau punya 3+ koma dan anak kalimat bertingkat (*yang... sementara... sehingga...*), pecah jadi dua kalimat wajar agar tidak kehabisan napas.
- **Intuisi suara lisan**: Pilih kata yang ringan di lidah saat diucapkan langsung (*nggak, udah, sih, lho, kan, tuh*).
- **Format angka**: Pakai angka biasa (`1998`, `50%`, `3 jam`, `30 juta`) agar gampang dibaca cepat. Hindari simbol berantakan (`;`, `[`, `]`, `—`, `--`).
- **Alur ketegangan**: Jangan datar pakai *"lalu... kemudian..."*—balik ekspektasi di tengah pakai `tapi`, `ternyata`, `padahal`, `masalahnya`, atau `anehnya`, lalu tutup dengan 1 kalimat pemungkas yang nempel di kepala.

Jalankan pemeriksaan otomatis secara diam-diam:

```bash
python3 $SKILL_DIR/scripts/scriptcheck.py script.json --mode story
# Gunakan --mode news untuk topik berita/studi terbaru
```

Perbaiki semua error/warning dan lakukan **Fact-Check Gate** (cocokkan setiap detail di naskah dengan `research.md`).

### 5. Kirim Hasil Akhir yang Bersih
Simpan naskah final ke file `.md` di folder proyek mengikuti [templates/script-output.md](templates/script-output.md):
- **1 Judul tajam** + **Caption singkat**
- **Naskah Short siap baca** (baris pendek per napas, murni teks cerita tanpa catatan visual/scene)
- **Daftar Sumber terverifikasi** di bagian bawah

Di balasan chat, cukup tautkan file naskah + `research.md`, beri ringkasan 1–2 baris (judul + jumlah kata), dan tanyakan apakah ada bagian yang mau diubah.

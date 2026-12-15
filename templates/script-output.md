# [Judul Proyek / Working Title]

- **Genre & Hook Mode**: `dark_doc` | `horror_mystery` | `history_myth` | `fiction_philosophy` | `creator_story` — Hook Mode: `story` | `news` (Topic-First Direct untuk berita/riset) | `creator`
- **Narrator Stance & Rasa**: Emosi/sikap utama pembawaan narator (*geregetan / kagum / skeptis / miris / sarkas halus*) — agar naskah punya jiwa, bukan rangkuman netral ala AI.
- **Bahasa**: Indonesia (`aku/kamu/kita`, lisan natural) / English
- **Format & Estimasi Durasi**: `short` / `mini` / `deep` (~X menit, ~Y kata @ 150 wpm)
- **Mode Produksi**: Talking-head (kamera sendiri) / Faceless (`create-video-content`)
- **Message Statement (One Sentence Authority)**: 1 kalimat inti (*Problem → Solution* atau *Before → After*) — apa isi video ini dan kenapa audiens harus peduli.
- **Audience Centric Zero→Hero (Khusus `creator_story`, Opsional)**: Siapa (`...`) | Kenapa/Zero (`...`) → Mau Apa/Hero (`...`) | Biar Apa (`...`) | Problem (`...`).
- **Story Framing (Modern & Authority Storytelling)**:
  - **Hero vs Villain**: Siapa Hero (audiens/tokoh) vs apa "Villain" (hambatan/konflik utama), dan peran Creator sebagai Guide (khusus `creator_story`).
  - **What-Why Stakes**: Apa yang terjadi + kenapa penonton harus peduli sekarang (bukan pembuka *Kapan & Di Mana*).
  - **Value Documentation (Opsional `creator_story`)**: Kegagalan nyata, ketidaksempurnaan, atau proses belajar aktif yang ditunjukkan secara jujur untuk membangun *trust*.

---

## 1. Packaging (Judul & Thumbnail)

**Top 3 Judul (hasil lint `title.py`)**:
1. `[Skor/100]` — **Judul Utama** *(Mobile ~40 char preview: `...`)*
2. `[Skor/100]` — **Alternatif 2**
3. `[Skor/100]` — **Alternatif 3**

**Konsep Thumbnail (maks. 3 kata, tidak mengulang judul)**:
- **Teks Thumbnail**: `...`
- **Visual Frame**: Deskripsi 1 objek/ekspresi/kontras utama yang tetap terbaca di ukuran feed HP.

---

## 2. Hook Lab (Top 2 dari 5 Kandidat `hookscore.py --mode story`)

1. **Dipilih (`[Skor]` — `[Nama Formula]`)**:
   > "..."
2. **Alternatif (`[Skor]` — `[Nama Formula]`)**:
   > "..."

---

## 3. Naskah Lengkap (Siap Baca Kamera & Arahan Visual)

### Babak 1 — The 3-Second Rule & What-Why Combo (00:00)

Paragraf pembuka 30–75 kata tanpa angka digit, dash panjang, tanda kurung, atau titik koma agar mulus dibaca di depan kamera maupun TTS. Tulis seperti ngobrol langsung dengan satu orang—variasikan kalimat pendek 2–5 kata untuk *punch* dan langsung kunci dengan **What & Why** (hindari gaya artikel kaku, latar ensiklopedia yang membosankan, maupun pembuka *Kapan & Di Mana*).

`[ON SCREEN — SHOT 1 (0–3 s) | STOP-SCROLL HERO: Wajib lolos Mute-Test! DILARANG stock video internet atau gambar Nano Banana. Gunakan Ilustrasi 2D bergerak (`2d_anim` SVG/HTML5 atau `anim2d`), `compare` wipe (*Klaim vs Fakta*), `collage` sobekan kertas (`paper`/`paper_dark`), atau `presenter`/`character` `behind: true` (`wall_dim`). Jelaskan objek 2D/bukti yang terlihat dan gerakannya agar penonton langsung paham & penasaran.]`
`[ON SCREEN — SHOT 2 (3–10 s) | CREDIBLE PROOF & CLARITY: Bukti sumber primer (`reference` screenshot berita/jurnal/dokumen asli via `capture_ref.py` + `auto_zoom` + `stabilo` kuning + badge `domain · tahun`) atau diagram 2D sebab-akibat (`2d_anim` / `chart` / `counter`) agar audiens paham & percaya.]`
`[SFX / AUDIO: Hentakan pembuka untuk mengunci perhatian (mis. sub_boom / riser / tape_stop / silence drop 0.4s sebelum punchline)]`
`[DELIVERY: Tempo tegas, jeda setengah detik setelah klaim pembuka (opsional talking-head)]`

---

### Babak 2 — 3C Conflict Bridge & Rollercoaster Rehooking

Paragraf berikutnya... Bangun jembatan **Context → Conflict → Conclusion** dan setiap satu poin atau konflik kecil selesai, segera lempar *rehook* baru (`tapi`, `namun`, `ternyata`, `oleh karena itu`, `but`, `turns out`, `therefore`) agar grafik ketegangan menyerupai *rollercoaster*, bukan rantai linear datar `lalu` / `dan` / *kora-kora*.

`[ON SCREEN: ...]`
`[DELIVERY: Naikkan tempo pada eskalasi, pelankan pada titik konflik utama]`

---

### Babak 3 — Titik Balik (~45% Durasi) & Hero vs Villain

Paragraf midpoint turn yang membalik asumsi atau memperdalam konflik melawan "Villain" utama...

`[ON SCREEN: ...]`

---

### Babak 4 — Klimaks & Easy-to-Share Ending (Payoff)

Paragraf klimaks dan penyelesaian yang menjawab langsung janji di pembuka, lalu ditutup dengan **satu kalimat pemungkas** (*Easy-to-Share Ending*) yang simpel, kuat, layak di-*screenshot*, dan mudah diceritakan ulang saat ngopi.

`[ON SCREEN: ...]`

---

## 4. Export Siap `create-video-content` (`script.txt`, Opsional untuk Faceless/AI)

<details>
<summary>Klik untuk salin versi bertag [pause] / [mood] untuk create-video-content</summary>

```text
[mood tense] Paragraf pembuka... [pause 0.8]

---

Paragraf berikutnya... [pause 0.6]
```

</details>

---

## 5. Sumber, Triage Riset & Catatan Fakta (`brief.md` / `factcheck.md`)

- **Sumber Primer / Referensi**:
  - ...
- **Fakta Riset yang Sengaja Dibuang (*Anti-Boring Kill List*)**:
  - Catat 2–4 info membosankan/trivia hasil riset yang sengaja tidak dibahas (mis. tanggal berdiri rutin, biografi masa kecil, detail administratif) agar naskah tetap padat ketegangan.
- **Catatan Kehati-hatian**:
  - Klaim/bagian yang masih diperdebatkan atau tradisi lisan dicatat jelas di sini.

---

## 6. Cek Pra-Rekam (*Anti-AI-Slop*, *Ada Rasa*, *Anti-Boring*, *Mute-Test* & *Voice Memo*)

- [ ] **Topic-First Clarity (Khusus Berita/Riset)**: Dalam 1–2 kalimat pertama, penonton langsung paham *video ini membahas apa* (subjek + inti temuan/berita), tanpa teka-teki bertele-tele.
- [ ] **Anti-AI-Slop & Ada Rasa**: Terdengar seperti manusia yang punya sikap emosi jelas (bebas pola simetris `bukan cuma... tapi juga`, `di balik... tersimpan`, `mari kita bedah`, `pada akhirnya`, dan bebas ritme kalimat seragam tanpa jeda pendek).
- [ ] **Zero Stock Video & Zero Nano Banana**: Semua arahan `[ON SCREEN]` hanya memakai **Ilustrasi 2D (`2d_anim`/`anim2d`) + Sumber Referensi Kredibel (`reference` + `stabilo` / `chart` / `counter`) + `presenter`/`character`**—tanpa stock video internet atau gambar AI Nano Banana.
- [ ] **Scene 1 Mute-Test (Visual Badass)**: Jika Babak 1 ditonton tanpa suara selama 3 detik pertama, kombinasi ilustrasi 2D + bukti referensi di `[ON SCREEN]` terlihat hidup, jelas maknanya, dan bikin penasaran (bebas background hitam polos atau teks slide statis).
- [ ] **Anti-Boring (No Irrelevant Research)**: Bebas basa-basi ensiklopedia, tanggal admin, atau trivia riset yang tidak menggerakkan konflik (*hal yang tidak perlu dibahas sudah dibuang*).
- [ ] **Anti-Artikel & Humor Natural**: Terdengar seperti manusia berkarakter yang sedang bercerita (bebas diksi kaku seperti `merupakan`, `hal tersebut`, `selain itu`, `furthermore`), ritme kalimat bervariasi, dan punya momen *wit*/humor yang pas dengan genre.
- [ ] **Edit to Kill**: Untuk setiap bagian naskah, uji: *"Kalau bagian ini dihapus, apakah ceritanya tetap nyambung?"* DAN *"Apakah ini menaikkan ketegangan atau cuma pamer riset?"* Jika tidak menaikkan ketegangan, potong.
- [ ] **Voice Memo Self-Test (Talking-Head)**: Rekam draf sekali di voice note HP dan dengarkan ulang — variasi naik-turun volume, tempo, dan jeda agar tidak terdengar datar seperti robot.

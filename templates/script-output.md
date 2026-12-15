# [Judul Proyek / Working Title]

- **Genre Otomatis**: `dark_doc` | `horror_mystery` | `history_myth` | `fiction_philosophy` | `creator_story`
- **Bahasa**: Indonesia / English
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

Paragraf pembuka 30–75 kata tanpa angka digit, dash panjang, tanda kurung, atau titik koma agar mulus dibaca di depan kamera maupun TTS. Tulis seperti ngobrol langsung dengan satu orang—variasikan kalimat pendek 2–5 kata untuk *punch* dan langsung kunci dengan **What & Why** (hindari gaya artikel kaku maupun pembuka *Kapan & Di Mana*).

`[ON SCREEN: Visual pembuka yang unik/kontras untuk menghentikan scroll dalam 3 detik pertama]`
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

## 5. Sumber & Catatan Fakta (`brief.md` / `factcheck.md`)

- **Sumber Primer / Referensi**:
  - ...
- **Catatan Kehati-hatian**:
  - Klaim/bagian yang masih diperdebatkan atau tradisi lisan dicatat jelas di sini.

---

## 6. Cek Pra-Rekam (*Anti-Artikel*, *Edit-to-Kill* & *Voice Memo Self-Test*)

- [ ] **Anti-Artikel & Humor Natural**: Terdengar seperti manusia berkarakter yang sedang bercerita (bebas diksi kaku seperti `merupakan`, `hal tersebut`, `selain itu`, `furthermore`), ritme kalimat bervariasi, dan punya momen *wit*/humor yang pas dengan genre.
- [ ] **Edit to Kill**: Untuk setiap bagian naskah, uji: *"Kalau bagian ini dihapus, apakah ceritanya tetap nyambung?"* Jika ya, potong.
- [ ] **Voice Memo Self-Test (Talking-Head)**: Rekam draf sekali di voice note HP dan dengarkan ulang — variasi naik-turun volume, tempo, dan jeda agar tidak terdengar datar seperti robot.

# [Judul Proyek / Working Title]

- **Genre Otomatis**: `dark_doc` | `horror_mystery` | `history_myth` | `fiction_philosophy` | `creator_story`
- **Bahasa**: Indonesia / English
- **Format & Estimasi Durasi**: `short` / `mini` / `deep` (~X menit, ~Y kata @ 150 wpm)
- **Mode Produksi**: Talking-head (kamera sendiri) / Faceless (`create-video-content`)
- **Story Framing (Modern Storytelling)**:
  - **Hero vs Villain**: Siapa Hero (audiens/tokoh) vs apa "Villain" (hambatan/konflik utama), dan peran Creator sebagai Guide (khusus `creator_story`).
  - **What-Why Stakes**: Apa yang terjadi + kenapa penonton harus peduli sekarang (bukan pembuka *Kapan & Di Mana*).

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

Paragraf pembuka 30–75 kata tanpa angka digit, dash panjang, tanda kurung, atau titik koma agar mulus dibaca di depan kamera maupun TTS. Rebut perhatian dalam 3 detik pertama, lalu langsung kunci dengan **What & Why** (hindari pembuka datar *Kapan & Di Mana*).

`[ON SCREEN: Visual pembuka yang unik/kontras untuk menghentikan scroll dalam 3 detik pertama]`

---

### Babak 2 — Eskalasi & Rollercoaster Rehooking

Paragraf berikutnya... Setiap satu poin atau konflik kecil selesai, segera lempar *rehook* baru (`tapi`, `namun`, `ternyata`, `but`, `turns out`) agar grafik ketegangan menyerupai *rollercoaster*, bukan *kora-kora*.

`[ON SCREEN: ...]`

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

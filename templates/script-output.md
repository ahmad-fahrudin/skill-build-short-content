# [Judul Proyek / Working Title]

- **Genre Otomatis**: `dark_doc` | `horror_mystery` | `history_myth` | `fiction_philosophy`
- **Bahasa**: Indonesia / English
- **Format & Estimasi Durasi**: `short` / `mini` / `deep` (~X menit, ~Y kata @ 150 wpm)
- **Mode Produksi**: Talking-head (kamera sendiri) / Faceless (`create-video-content`)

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

### Babak 1 — Pembuka & Janji Cerita (00:00)

Paragraf pembuka 30–75 kata tanpa angka digit, dash panjang, tanda kurung, atau titik koma agar mulus dibaca di depan kamera maupun TTS.

`[ON SCREEN: Deskripsi visual konkret yang muncul selama paragraf ini]`

---

### Babak 2 — Eskalasi

Paragraf berikutnya...

`[ON SCREEN: ...]`

---

### Babak 3 — Titik Balik (~45% Durasi)

Paragraf midpoint turn yang membalik asumsi atau memperdalam misteri...

`[ON SCREEN: ...]`

---

### Babak 4 — Klimaks & Penutup (Payoff)

Paragraf klimaks dan penyelesaian yang menjawab langsung janji di pembuka, ditutup dengan satu kalimat penutup yang membekas.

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

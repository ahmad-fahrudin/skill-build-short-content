# Badass Scene 1 & 2D Illustration + Reference Playbook (`[ON SCREEN: ...]`)

Babak 1 (0–10 detik pertama) menentukan apakah penonton lanjut menonton atau langsung *skip*.
Di sistem ini, **DILARANG TOTAL menggunakan stock video B-roll dari internet (`fetch_media` / Mixkit / Pexels / Pixabay / yt-dlp) maupun gambar AI statis (`image-generator` / Nano Banana)**.

Semua B-roll harus berasal dari dua pilar agar penonton **paham secara visual**, **percaya pada faktanya**, dan **tidak bosan**:
1. **Ilustrasi 2D Dinamis (`2d_anim` bespoke SVG/HTML5 motion clip atau `anim2d.tsx`)** — memvisualkan alur cerita, mekanisme, perbandingan, metafora, atau kronologi supaya audiens langsung *ngeh*.
2. **Sumber Referensi Kredibel (`reference` via `capture_ref.py` / `ocr_highlight.py` + `stabilo` kuning + badge `domain · year`, plus `chart` / `counter` / `hud`)** — membuktikan bahwa klaimmu bukan karangan.

---

## 1. The Mute-Test & Larangan Klise Visual

**The Mute-Test (Wajib untuk Babak 1):**
> *Kalau video diputar **tanpa suara** selama 3–5 detik pertama, apakah kombinasi **Ilustrasi 2D + Bukti Referensi** di layar tetap terlihat tajam, dinamis, dan bikin orang mikir: "Tunggu, ini apaan sih?"*
> Jika jawabannya tidak, **ganti konsep ilustrasi/referensinya**.

### Visual yang DILARANG di Semua Babak (Terutama Scene 1)
- **DILARANG stock video internet** (*orang mengetik di laptop*, *drone kota*, *koridor server generik*, klip Mixkit/Pexels/Pixabay).
- **DILARANG gambar AI statis (`image-generator` / Nano Banana)** atau slideshow gambar diam.
- **DILARANG talking-head polos > 3 detik di Babak 1** tanpa teks `behind: true`, ilustrasi 2D, atau kartu bukti.
- **DILARANG kartu teks PowerPoint statis di atas background hitam polos** — selalu lapisi dengan latar kertas taktil (`paper` / `paper_dark`) atau animasi 2D bergerak!

---

## 2. Blueprint 3-Lapis Visual Babak 1 (Wajib)

Di **Babak 1**, pecah arahan visual menjadi **2–3 layer konkret** yang langsung siap dieksekusi oleh `create-video-content` atau `editor-film-pro`:

1. **`[ON SCREEN — SHOT 1 (0–3 s) | STOP-SCROLL HERO]`**:
   - Gunakan **Ilustrasi 2D Motion yang kontras/ekstrem** (`2d_anim` bespoke SVG/HTML5 atau `anim2d`), **Torn-Paper `collage`** dari 2–3 kartu referensi + potongan ilustrasi 2D, **Interactive `compare` wipe** (*Klaim vs Fakta* / *Ekspektasi vs Realita*), atau **`presenter` / `character` `behind: true` + `wall_dim`**.
   - Sebutkan: **Konsep ilustrasi 2D / bukti apa yang muncul + gerakan/transisi + warna latar (`paper` / `paper_dark` / `dark_doc`)**.
2. **`[ON SCREEN — SHOT 2 (3–10 s) | CREDIBLE PROOF & CLARITY]`**:
   - Tunjukkan **bukti sumber primer (`reference` screenshot artikel/jurnal/berita asli + `auto_zoom` + `stabilo` kuning + label `domain · tahun`)** ATAU **diagram 2D sebab-akibat (`2d_anim` / `chart` / `counter`)** yang membuat penonton langsung paham dan percaya.
3. **`[SFX / AUDIO]`** *(Opsional tapi sangat disarankan untuk Babak 1)*:
   - Tandai hentakan suara pengunci perhatian: `sub_boom`, `riser`, `tape_stop`, `marker_swipe`, `impact`, atau `silence drop 0.4s sebelum punchline`.

---

## 3. Contoh Buruk vs. Badass (100% 2D Illustration + Reference) per Genre

| Genre | Klise Buruk (JANGAN DIPAKAI) | Rekomendasi Badass: Ilustrasi 2D + Referensi Kredibel (PAKAI INI) |
|---|---|---|
| `dark_doc` | *"Stock video badai + teks putih di layar hitam."* | **Shot 1 (0–3 s):** `2d_anim` potongan melintang (*cross-section*) pipa bawah tanah berwarna gelap di atas `paper_dark`: air biru pekat menekan katup merah sampai bergetar dan retak (`shake_in`, `letterbox`), disertai badge `hud` `PRESSURE 4.2x LIMIT`.<br>**Shot 2 (3–10 s):** `reference` screenshot laporan investigasi resmi (`capture_ref` + `auto_zoom` + `stabilo` kuning pada angka kegagalan + label `ntsb.gov · 2024`) di atas latar blur ilustrasi 2D.<br>**SFX:** `sub_boom` + `marker_swipe`. |
| `horror_mystery` | *"Stock video lorong gelap atau gambar AI hantu."* | **Shot 1 (0–3 s):** `2d_anim` denah ruangan minimalis di atas `paper_dark` dengan garis lintasan titik merah bergerak ke pintu yang seharusnya terkunci, cut ke `chat_pop` / log timestamp `03:14` berkedip (`horror_crimson`, `scanlines`).<br>**Shot 2 (3–10 s):** Torn-paper `collage` dokumen arsip kasus asli (`capture_ref` / PDF pengadilan) + `doodle` lingkaran merah pada 1 kejanggalan + `stamp` `"UNEXPLAINED"`.<br>**SFX:** `eerie_sting` lalu `silence drop`. |
| `history_myth` | *"Slideshow lukisan AI / Nano Banana atau teks di background polos."* | **Shot 1 (0–3 s):** `compare` slider wipe di atas `paper`: sisi kiri ilustrasi 2D mitos populer vs sisi kanan garis waktu/peta vektor 2D rute asli dengan stempel `"MITOS"` vs `"CATATAN PRIMER"`.<br>**Shot 2 (3–10 s):** `reference` arsip manuskrip / jurnal sejarah (`capture_ref` + `auto_zoom` + `stabilo` kuning + badge `archive.org · 1923`) yang membuktikan versi aslinya.<br>**SFX:** `cinematic_woosh` + `marker_swipe`. |
| `fiction_philosophy` | *"Stock video orang melamun di kafe."* | **Shot 1 (0–3 s):** `2d_anim` metafora vektor ekspresif di atas `paper_dark` (mis. satu roda gigi kecil berputar melawan ratusan roda gigi raksasa hingga memercik garis emas, `philosophy_dark`).<br>**Shot 2 (3–10 s):** `quote_audio` / ilustrasi 2D dual-panel kontras pilihan manusia + `doodle` panah kausal.<br>**SFX:** `tape_stop` tepat sebelum kalimat pembuka. |
| `creator_story` / Berita & Riset | *"Stock orang ngetik laptop atau talking-head polos 10 detik."* | **Shot 1 (0–3 s):** `presenter` / `character` dengan headline raksasa `behind: true` (`wall_dim`), 1.2 detik langsung whip-cut ke `reference` berita/studi asli (`capture_ref` + `auto_zoom` + `stabilo` kuning + `domain · tahun`) atau `counter` lonjakan angka.<br>**Shot 2 (3–10 s):** `2d_anim` diagram alur simpel (*sebab → akibat*) di atas `paper` + `doodle` tanda panah/silang agar penonton awam langsung paham intinya dalam 4 detik.<br>**SFX:** `whip` + `marker_swipe` + `pop`. |

---

## 4. Ritme Visual Anti-Membosankan Setelah Babak 1

Agar video berbasis **Ilustrasi 2D + Referensi** terasa hidup seperti dokumenter editorial premium (bukan presentasi slide):
- **Ganti jenis visual tiap 2.0–4.5 detik**: jangan menaruh 2 adegan sejenis berturut-turut.
- **Rotasi format**:
  `2d_anim` (ilustrasi konsep/proses bergerak) <-> `reference` (screenshot sumber asli + `stabilo` + `auto_zoom`) <-> `collage` (sobekan kertas `paper`/`paper_dark` berisi 2–3 klip 2D & potongan bukti, maks 1–3x/video) <-> `compare` (wipe *Klaim vs Fakta* / *Sebelum vs Sesudah*) <-> `chart`/`counter`/`chat_pop` <-> `presenter`/`character` (`behind: true` + `pip`).
- **Backdrop Wajib Hidup**: Setiap kartu `reference`, `collage`, atau `character` harus memakai **`paper` / `paper_dark`** taktil atau **`backdrop: "blur"` dari loop animasi 2D** — jangan pernah membiarkan background hitam kosong.
- **Setiap Ilustrasi 2D Harus Menjelaskan Sesuatu**: Jangan buat animasi hiasan abstrak tanpa arti. Setiap `[ON SCREEN: 2d_anim ...]` harus menjawab *"Apa yang perlu digambarkan supaya penonton langsung paham kalimat ini?"*

# Deep Content Research, Hitungan Kasar & Fact-Check Gate (`research.md`)

Cerita fakta dan opini tajam bergaya Bang David butuh **riset jauh lebih dalam** daripada rangkuman berita biasa — karena kekuatan utamanya ada di **angka pemukul, hitungan kasar yang akurat, dan contoh dunia nyata** yang nggak bisa dibantah.

Jangan pernah langsung menulis naskah dari ingatan atau merangkum 1 artikel. Jalankan protokol riset berikut.

---

## 1. Protokol Riset Mendalam (Multi-Sumber & Primer)

Saat mendapat topik (berita tech/AI, bisnis/UMKM, sejarah, misteri, kasus nyata, atau fenomena viral):
1. **Cari Sumber Primer, Bukan Rangkuman Sekunder**:
   - Utamakan laporan resmi (NTSB, Kemendag, KBRI, BPS, dokumen teknis, arsip pengadilan, release note resmi), jurnal ilmiah/peer-reviewed, atau wawancara langsung narasumber di media kredibel.
   - Hindari menjadikan video YouTube lain, postingan TikTok, atau blog clickbait sebagai sumber utama.
2. **Aturan Minimal 2–3 Sumber Kredibel per Klaim Kunci**:
   - Lakukan beberapa kueri `search_web` dengan sudut berbeda (kronologi, **angka harga/biaya/margin/latensi/skala**, kasus nyata di lapangan, dan bantahan/klarifikasi).
   - Cocokkan tanggal, angka, nama tokoh, lokasi, dan sebab-akibat di minimal 2–3 sumber independen sebelum dianggap valid.
3. **Jika Sumber Berupa Teks Panjang / PDF / Laporan (`source.txt`)**:
   - Gunakan `sourcekit.py` agar kutipan dan nomor barisnya akurat:

```bash
python3 $SKILL_DIR/scripts/sourcekit.py index source.txt
python3 $SKILL_DIR/scripts/sourcekit.py find source.txt "kata kunci"
python3 $SKILL_DIR/scripts/sourcekit.py show source.txt 1200-1320
```

---

## 2. Simpan Bank Fakta ke `research.md`

Sebelum menyusun naskah, susun `research.md` di folder proyek dengan struktur padat berikut:

1. **Inti Kasus / Topik**: 2–3 kalimat rangkuman kejadian nyata.
2. **Kronologi & Angka Pasti** *(setiap poin wajib punya sumber)*:
   - Waktu/tanggal pasti, angka teknis (kedalaman, latensi `ms`, kapasitas, biaya, komisi, jumlah korban/populasi), dan urutan kejadian.
3. **Bahan Hitungan Kasar (*Napkin Math*) & Rasio Pemukul**:
   - Kumpulkan pasangan angka yang bisa diadu langsung di naskah (contoh: *harga langganan 10 dolar vs 100 dolar*, *margin 20% − potongan 15% = 75% untung dimakan*, *deteksi 18 ms dari 1.000 ms*).
4. **Detail Emas, Contoh Dunia Nyata & Motif Manusia**:
   - Kumpulkan 1–2 cerita mikro / contoh konkret yang langsung nyambung ke pengalaman penonton (bukan teori abstrak), plus alasan sebenarnya di balik kejadian.
5. **Cek Anti-Hoaks / Mitos vs Fakta**:
   - Catat klaim populer atau gimmick marketing yang sering beredar tapi **salah atau belum terbukti** — bahan bagus buat *BS call-out*!
6. **Daftar Sumber**: URL lengkap + nama institusi/media + tahun.

---

## 3. Kunci 1 Angle, Sikap Tegas (Stance) & Filter 80/20

`research.md` menyimpan **semua** fakta lengkap, tapi naskah **bukan rangkuman `research.md`**. Sebelum menulis hook:
- **Pilih 1 Angle + 1 Sikap Tegas**: Mau nyorot apa dan posisi gua di mana? (*misal: gimmick jualan kelas tanpa fundamental, hitungan margin yang bikin boncos, peluang unik yang diabaikan*).
- **Saring Detail Administratif**: Asal desa/kecamatan, nama lengkap instansi bertele-tele, dan tanggal rinci cukup tinggal di `research.md` — kecuali detail itu sendiri adalah kejutan utama ceritanya.
- **Ubah Kutipan Berita jadi Cerita & Hitungan Langsung**: Jangan menulis *"Menurut pengelola basecamp X..."* — ambil inti faktanya saja selama tetap akurat.

---

## 4. Gerbang Verifikasi Fakta (*Fact-Check Gate*)

Setelah draf naskah selesai, cek silang baris demi baris:
- Cocokkan **setiap** angka, hasil hitungan kasar, persentase, perbandingan biaya, dan klaim motif dengan `research.md`.
- Perbaiki langsung jika ada:
  - Hitungan kasar yang meleset secara matematis atau klaim yang melebih-lebihkan kepastian.
  - Motif/perasaan tokoh yang tidak ada di sumber.
  - Angka benchmark/skala yang tidak terverifikasi.

**Aturan Mutlak**: Nol karangan. Lebih baik blak-blakan tapi 100% akurat daripada dramatis tapi mengada-ada.

# Deep Content Research & Fact-Check Gate (`research.md`)

Cerita fakta untuk Shorts berdurasi 45–60 detik justru butuh **riset jauh lebih dalam** daripada durasi panjang—karena dari puluhan fakta, lo cuma bakal ambil **20% emas paling gila, tajam, dan terverifikasi** untuk masuk ke naskah.

Jangan pernah langsung menulis naskah dari ingatan atau 1 artikel blog saja. Jalankan protokol riset 4 lapis berikut dan simpan hasilnya ke file **`research.md`** di folder proyek.

---

## 1. Protokol Riset Mendalam (Multi-Sumber & Primer)

Saat mendapat topik (sejarah, misteri, sains, kasus nyata, tokoh, atau berita riset):
1. **Cari Sumber Primer, Bukan Rangkuman Sekunder**:
   - Utamakan laporan resmi (NTSB, NOAA, arsip pengadilan, dokumen polisi), jurnal ilmiah/peer-reviewed, arsip museum/koran lama (`archive.org`, berita investigatif kredibel), atau transkrip asli.
   - Hindari menjadikan video YouTube lain, postingan TikTok, atau blog clickbait sebagai sumber utama.
2. **Aturan Minimal 2–3 Sumber Kredibel per Klaim Kunci**:
   - Lakukan beberapa kueri `search_web` dengan sudut berbeda (kronologi, angka teknis, laporan investigasi, dan bantahan/klarifikasi).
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

Sebelum menulis naskah Short, susun `research.md` di folder proyek dengan struktur padat berikut:

1. **Inti Kasus / Topik**: 2–3 kalimat rangkuman kejadian nyata.
2. **Kronologi & Angka Pasti** *(setiap poin wajib punya sumber)*:
   - Waktu/tanggal pasti, lokasi, angka teknis (kedalaman, jarak, biaya, durasi, jumlah korban/dampak), dan urutan kejadian.
3. **Detail Emas & Plot Twist (Bahan Naskah Short)**:
   - Kumpulkan detail paling spesifik, ironis, atau tidak terduga yang langsung memancing rasa penasaran (*misal: 1 keputusan sepele yang memicu bencana, 1 catatan radio terakhir, 1 angka kontradiktif*).
4. **Cek Anti-Hoaks / Mitos vs Fakta**:
   - Catat klaim populer yang sering beredar di internet tapi **salah atau belum terbukti** menurut sumber primer—agar tidak ikut menyebarkan hoaks di naskah.
5. **Daftar Sumber**: URL lengkap + nama institusi/media + tahun.

**Filter 80/20 Sebelum Masuk Naskah**:
- `research.md` menyimpan **semua** fakta penting agar naskah akurat dan lo punya amunisi kuat.
- Naskah Short **hanya** mengambil fakta yang langsung mendorong rasa penasaran atau ketegangan cerita. Info rutin (tahun berdiri perusahaan, biografi masa kecil, detail administratif membosankan) tetap disimpan di `research.md`, **jangan dimasukkan ke naskah Short**.

---

## 3. Gerbang Verifikasi Fakta (*Fact-Check Gate*)

Setelah draf naskah Short selesai, lakukan pemeriksaan silang baris demi baris (atau pakai `research` subagent terpisah agar objektif):

- Cocokkan **setiap** angka, tanggal, nama, kutipan, dan klaim sebab-akibat di naskah dengan `research.md`.
- Tandai dan perbaiki langsung jika ada:
  - Klaim yang **tidak ada di sumber** (hapus atau cari buktinya dulu).
  - Klaim yang **melebih-lebihkan kepastian** (misal rumor atau teori disebut seolah fakta resmi—ubah menjadi jujur: *"Menurut dugaan penyelidik..."* atau *"Catatan resminya nggak pernah nemu..."*).
  - Angka atau urutan waktu yang **melenceng** dari sumber primer.

**Aturan Mutlak**: Nol karangan. Lebih baik naskah sedikit lebih sederhana tapi 100% akurat daripada dramatis tapi mengarang detail.

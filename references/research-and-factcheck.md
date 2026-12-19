# Deep Content Research, Story Angle & Fact-Check Gate (`research.md`)

Cerita fakta untuk Shorts berdurasi 45–55 detik butuh **riset jauh lebih dalam** daripada video panjang—karena dari puluhan fakta, kamu cuma bakal menyaring **20% emas paling hidup dan tajam** untuk masuk ke naskah.

Jangan pernah langsung menulis naskah dari ingatan atau merangkum 1 artikel berita. Jalankan protokol riset dan penyaringan cerita berikut.

---

## 1. Protokol Riset Mendalam (Multi-Sumber & Primer)

Saat mendapat topik (berita viral, sejarah, misteri, sains, kasus nyata, atau tokoh):
1. **Cari Sumber Primer, Bukan Rangkuman Sekunder**:
   - Utamakan laporan resmi (NTSB, NOAA, arsip pengadilan, dokumen polisi), jurnal ilmiah/peer-reviewed, arsip koran, atau wawancara langsung narasumber di media kredibel.
   - Hindari menjadikan video YouTube lain, postingan TikTok, atau blog clickbait sebagai sumber utama.
2. **Aturan Minimal 2–3 Sumber Kredibel per Klaim Kunci**:
   - Lakukan beberapa kueri `search_web` dengan sudut berbeda (kronologi, angka teknis, motif pelaku/tokoh, dan bantahan/klarifikasi).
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

Sebelum menyusun naskah Short, susun `research.md` di folder proyek dengan struktur padat berikut:

1. **Inti Kasus / Topik**: 2–3 kalimat rangkuman kejadian nyata.
2. **Kronologi & Angka Pasti** *(setiap poin wajib punya sumber)*:
   - Waktu/tanggal pasti, lokasi lengkap, angka teknis (kedalaman, jarak, biaya, durasi, jumlah kru/korban), dan urutan kejadian.
3. **Detail Emas & Motif Manusia (Bahan Naskah Short)**:
   - Kumpulkan detail paling manusiawi, ironis, atau tidak terduga (*misal: alasan pribadi di balik keputusan aneh, 1 catatan radio terakhir, kontras sebelum vs sesudah*).
4. **Cek Anti-Hoaks / Mitos vs Fakta**:
   - Catat klaim populer yang sering beredar di internet tapi **salah atau belum terbukti**—agar naskah tidak ikut menyebarkan hoaks.
5. **Daftar Sumber**: URL lengkap + nama institusi/media + tahun.

---

## 3. Kunci 1 Angle Cerita & Emosi Inti (Filter 80/20)

`research.md` menyimpan **semua** fakta lengkap, tapi naskah Short **bukan rangkuman `research.md`**. Sebelum menulis hook:
- **Pilih 1 Angle Tunggal**: Jangan menceritakan semuanya! Pilih satu benang merah paling kuat (misal: *motif balas dendam/kegagalan sebelumnya*, *kontras absurd antara biaya dan hasil*, atau *satu keputusan kecil yang memicu bencana*).
- **Saring Detail Administratif**: Asal desa/kecamatan, nama resmi instansi, jabatan narasumber, dan tanggal rinci hampir selalu cukup tinggal di `research.md`—kecuali kalau detail itu sendiri adalah kejutan utama ceritanya.
- **Ubah Kutipan Berita jadi Cerita Langsung**: Jangan menulis *"Menurut pengelola basecamp X, dulu..."*. Ambil intinya saja (*"Ternyata dulu dia pernah..."*) selama faktanya tetap setia pada sumber.

---

## 4. Gerbang Verifikasi Fakta (*Fact-Check Gate*)

Setelah draf naskah Short selesai, lakukan pemeriksaan silang baris demi baris:

- Cocokkan **setiap** angka, jarak, biaya, sebab-akibat, dan klaim motif di naskah dengan `research.md`.
- Tandai dan perbaiki langsung jika ada:
  - Klaim atau motif yang **tidak ada di sumber** (hapus atau cari buktinya dulu—jangan menebak perasaan/pikiran tokoh kalau tidak disebut di sumber).
  - Klaim yang **melebih-lebihkan kepastian** (ubah rumor atau rencana menjadi jujur: *"kabarnya..."*, *"menurut dugaan..."*).
  - Angka atau urutan waktu yang **melenceng** dari sumber primer.

**Aturan Mutlak**: Nol karangan. Lebih baik naskah sederhana tapi akurat dan hidup daripada dramatis tapi mengarang detail.

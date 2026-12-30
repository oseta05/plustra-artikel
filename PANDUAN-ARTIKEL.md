# Panduan artikel Plus 'Tra (untuk Claude)

Repo ini adalah sumber halaman `/artikel/` di https://plustracoatings.com.
Server cPanel menarik repo ini setiap jam (cron `git pull`) lalu menyalin `site/artikel/` dan `site/sitemap-artikel.xml` ke website. Tidak ada login yang diperlukan.

## Tugas setiap jadwal (Senin & Kamis, 1 artikel)
1. Baca `TOPIK.md`. Ambil topik `[ ]` paling atas.
2. Riset singkat dengan web search (2–4 sumber tepercaya: produsen cat besar, standar teknis, lembaga resmi) supaya isi akurat dan terkini. Jangan menyalin kalimat sumber; tulis ulang dengan kata sendiri.
3. Tulis artikel sebagai file `src/YYYY-MM-DD-<slug>.json` (tanggal hari ini, zona Asia/Jakarta). Contoh format: lihat file yang sudah ada di `src/`.
   - Field wajib: slug, title, desc (140–160 karakter), date, kategori, jenis (`edukasi`/`produk`), body (HTML: p, h2, h3, ul, ol, li, table, b, i, a).
   - Opsional: menit, faq (2–4 pasang), produk_terkait (maks 3, hanya URL yang ada di bawah).
4. Jalankan `python3 tools/build.py`. Harus keluar `OK`.
5. Ubah baris topik di `TOPIK.md` menjadi `[x] YYYY-MM-DD slug (...)`.
6. Commit dan push ke `main` dengan pesan `Artikel: <judul>`.

## Aturan isi (WAJIB)
- Bahasa Indonesia yang jelas dan praktis, 800–1.300 kata, untuk pemilik pabrik mebel, kontraktor, dan pemilik bangunan.
- Komposisi: ±3 edukasi umum : 1 produk/value Plus 'Tra (sudah diatur di `TOPIK.md`).
- Artikel edukasi tidak berjualan. Cukup satu kalimat penutup yang wajar plus `produk_terkait`.
- **Jangan mengarang data Plus 'Tra.** Fakta yang boleh dipakai hanya ini:
  - Berdiri 2000 (UD. Lestari) → CV. Putra Mandiri Indonesia, merek Plus 'Tra. Pabrik di Piyungan, Bantul, Yogyakarta.
  - Kapasitas 80 ton/hari warna dasar, 40 ton/hari warna custom. Basis water, solvent, oil.
  - Ekspor ke Filipina dan Australia. Teknologi coating water-based dari Jerman (Multi Substrate Coatings: satu produk, tanpa thinner).
  - Fireproof Paint (intumescent): formulasi diuji ASTM E-119 (UL 263) dan E-84 (UL 723), 2,5 jam pada DFT 1 mm, di laboratorium independen terakreditasi.
  - Layanan: custom warna, mock-up sebelum produksi, menyesuaikan budget, technical support sampai lapangan. Plus 'Tra memasok produk; aplikasi dikerjakan kontraktor/aplikator.
  - Proyek: Bulgari Resort Bali (decking kolam), Alila Villas Uluwatu (kayu eksterior), Eka Hospital (cat tembok, furniture, panel), Auriga Basketball Court Yogyakarta dan Knight Stadium Semarang (recoating parket), Sekolah Rakyat (cat tembok, lantai selasar, lapangan), Vaughan Benz Furniture (furniture untuk Hilton El Conquistador, Four Seasons Kyoto, Grand Wailea, Wilshire Grand).
- Jangan menulis angka teknis produk Plus 'Tra (daya sebar, waktu kering, VOC, harga, garansi) karena belum ada TDS resmi. Arahkan ke "minta TDS via WhatsApp".
- Angka teknis umum (bukan produk Plus 'Tra) hanya boleh bila didukung sumber riset, dan ditulis sebagai kisaran umum.
- Tidak menjelekkan merek lain dan tidak menyebut merek pesaing.
- Tidak memakai gambar dari internet. Tidak menyalin konten.
- Hindari judul yang mirip dengan artikel yang sudah ada.

## URL produk yang boleh ditautkan
/multi-substrate-coatings/, /cat-furniture-kayu/, /cat-tahan-api/, /cat-tembok-waterproofing/,
/produk/polyurethane-1-komponen-water-based/, /produk/aqua-wood-lacquer/, /produk/acid-curing/,
/produk/parquet-maintenance-coating/, /produk/waterproofing/, /masalah-finishing/, /minta-sampel/, /katalog/, /proyek/

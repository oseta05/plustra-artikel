# plustra-artikel

Sumber halaman artikel https://plustracoatings.com/artikel/.
Isi publik (sama dengan yang tampil di website). Jangan simpan password, token, atau data rahasia di repo ini.

- `src/` artikel (JSON)
- `tools/build.py` membangun `site/`
- `site/` hasil yang disalin server ke website
- `TOPIK.md` antrian topik, `PANDUAN-ARTIKEL.md` aturan penulisan

## Isi site/
- `site/index.html` dan halaman utama (`/multi-substrate-coatings/`, `/cat-furniture-kayu/`, `/cat-tahan-api/`, `/cat-tembok-waterproofing/`, `/katalog/`, `/kartu-warna/`, `/masalah-finishing/`, `/minta-sampel/`, `/proyek/`, `/kontak/`, `/export/`, `/eceran-distributor-agen/`) dan `site/assets/halaman.css`. Sejak 30 Nov 2026 repo ini sumber tunggalnya: edit di sini, jangan di cPanel (akan tertimpa cron).
- `tools/situs.py` menjaga menu Solusi, footer, dan blok "Panduan terkait" tetap seragam; otomatis jalan di akhir `build.py` dan `produk_build.py`.
- `site/artikel/` artikel (dibangun `tools/build.py`)
- `site/produk/` halaman produk (`tools/produk_build.py`)
- `site/lp/` landing page Google Ads, noindex (`tools/lp.py`)
- `site/assets/lp.js` tombol WA + form sampel + pelacakan konversi

Server menjalankan cron tiap jam: `git pull` lalu menyalin isi `site/` ke `public_html/` (hanya menambah/menimpa, tidak menghapus).

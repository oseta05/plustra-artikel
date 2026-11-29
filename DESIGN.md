# DESIGN.md — plustracoatings.com v2 (30 Nov 2026)

Versi lama: branch `versi-lama-2026-11-30` (commit 2ced5b0) dan arsip beranda `/_arsip/beranda-v1-2026-11-30/`.

## Brief
- Subjek: Plus 'Tra (CV. Putra Mandiri Indonesia), produsen cat & coating sejak 2000, pabrik di Piyungan, Bantul.
- Audiens: pabrik mebel & eksportir furniture, kontraktor gedung/hotel/RS, struktur baja (cat tahan api), distributor.
- Tugas situs: membuat kontak WhatsApp / permintaan sampel. Bilingual ID/EN di beranda.
- Stack: situs statis yang sudah ada (HTML + CSS + JS polos), GSAP 3.15 + ScrollTrigger + Lenis 1.3 di-vendor di `/assets/vendor/`. Alasan: hosting cPanel statis + deploy cron dari repo; tidak ada build step.

## Konsep (dipilih dari 3)
1. **Panel uji** (dipilih). Anchor: Plus 'Tra membuat mock-up/sampel sebelum produksi dan melapisi banyak substrat. Orisinal 4, cocok 5, bisa dibuat 4, portabilitas 2.
2. Kipas kartu warna (anchor: 40 t/hari warna custom). Orisinal 3, cocok 4, portabilitas 4 (merek cat mana pun).
3. Pita pelangi logo yang "mengalir" turun halaman. Orisinal 3, cocok 4, portabilitas 3.

```
Idea:        Pengunjung menguas sendiri coating Plus 'Tra di atas permukaan mentah dan melihat hasil jadinya.
Metaphor:    Panel uji di lab pabrik cat: satu papan, dikuas setengah, dibandingkan sebelum/sesudah.
Signature:   Hero canvas "panel uji": geser/seret untuk menguas; pilih substrat (kayu, metal, rotan, beton) dan warna. Kuas otomatis saat diam.
Emotion:     Taktil dan puas, "eh, saya bisa ngecat".
Motion verb: "dikuas": reveal menyapu kiri ke kanan dengan tepi lembut, sekali sapuan, tidak memantul.
Screenshot:  Judul besar "Adding Color to Every Life." di samping papan kayu yang setengah terlapis merah mengilap.
```

## Sistem
- Palet: ground `#F4EFE6` (kertas label kaleng), ink `#16131C`, muted `#5E5A66`, line `#E2DACB`, accent `#D11F1F` (merah merek), curtain `#16131C`. Pelangi merek (oranye, kuning, hijau, biru, ungu) hanya untuk penanda kategori dan pilihan warna, bukan dekorasi bebas.
- Tipe: Archivo (Google, sumbu lebar 62–125) lebar 125 berat 800–900 untuk display dan label kaleng (huruf besar, tracking positif kecil); DM Sans untuk teks. Display: tracking −0.03em, leading 0.92.
- Grid: 12 kolom, wrap 1240 px, gutter 20 px. Label spesifikasi gaya kaleng (LOT, BASIS, PERMUKAAN) membawa informasi nyata.
- Bentuk: radius 4 px untuk elemen data/label, 999 px hanya untuk tombol dan chip.
- Motion: satu ease `cubic-bezier(.22,1,.36,1)` (expo-out), durasi 0.9 s untuk judul, 0.5 s untuk kartu, stagger 60 ms. Satu jam: ticker GSAP (canvas hero ikut ticker). Reduced motion: tanpa Lenis, tanpa scrub, canvas statis setengah terlapis.
- Hover tombol utama: isian warna disapu dari kiri ("dikuas"). Hover kartu: garis warna kategori disapu penuh + angkat 4 px. Link teks: garis bawah tetap ada.

## Komposisi beranda
```
[nav label kaleng]                                         [ID/EN] [Minta penawaran]
HERO  | H1 raksasa kiri  | CANVAS PANEL UJI kanan (bleed)  | label spesifikasi + chip substrat + chip warna
MARQUEE proyek (ink)
MULAI  4 jalur (grid 4)
TENTANG / produk / alat / layanan / proyek / ekspor (ink chapter) / sertifikat / artikel / faq / kontak (struktur lama, dikuliti ulang)
```

## Genericness test
- Hero gradient blob lama diganti panel uji (tidak umum, khas produsen cat).
- Kartu dengan bayangan lembut diganti kartu bergaris kategori + label kaleng.

## Pass 3 (30 Nov, riset)
- Acuan: Q-Industrial (produsen coating industri, Awwwards SOTD 7,26) dan panduan situs jasa cat: foto proyek asli ditampilkan besar, permukaan/industri sebagai teaser visual, testimoni dekat CTA.
- Ditambah: seksi `#lapangan` (foto asli Bulgari, Alila, Auriga, Sekolah Rakyat; grid editorial di layar gelap; foto "dikuas" masuk + parallax halus), kutipan Vaughan Benz besar, perbaikan kontras.

## Pass 4 (30 Nov, masukan Jose)
- Hero panel-cat dihapus (dinilai kurang relevan). Diganti showcase "Hasil di lapangan / Finishes in the field": 4 proyek nyata (Bulgari, Alila, Auriga, Sekolah Rakyat) dengan tab aplikasi, putar otomatis 6 dtk + bar progres, tombol Jeda, geser di HP, panah keyboard. Transisi foto tetap "dikuas" (clip-path kiri ke kanan).
- Baris kredensial untuk buyer luar negeri (Ekspor, Warna custom, Uji api) + link ke /export/ (English).
- Bahasa otomatis: browser non-Indonesia/Melayu langsung tampil English (pilihan manual tetap disimpan).
- Tidak ada lagi seksi berlatar hitam penuh: galeri #lapangan dihapus (fotonya pindah ke hero), #alat, marquee, dan band CTA halaman dalam jadi terang. Hitam hanya di footer.

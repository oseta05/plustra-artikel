#!/usr/bin/env python3
"""Landing page iklan (Google Ads) Plus 'Tra -> site/lp/<slug>/index.html + site/assets/lp.js"""
import html, json, os, sys
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import WAICO  # noqa
ROOT = os.path.dirname(HERE)
OUT = os.path.join(ROOT, "site")
E = html.escape
BASE = "https://plustracoatings.com"
C5 = ["--red", "--org", "--yel", "--grn", "--blu"]

LPS = [
 dict(slug="multi-substrate-coatings", name="Multi Substrate Coatings", canon="/multi-substrate-coatings/",
  eyebrow="Teknologi coating water-based dari Jerman",
  h1='Satu coating untuk <span class="hl">banyak permukaan</span>. Tanpa thinner.',
  lead="Multi Substrate Coatings dari Plus 'Tra: cukup satu produk, tanpa thinner dan tanpa bahan pencampur. Berbasis air, tidak menyengat, dan bisa custom warna untuk proyek Anda.",
  bullets=["Tanpa thinner, langsung pakai", "Berbasis air, ramah lingkungan", "Custom warna + mock-up sebelum produksi"],
  benefits=[("Satu produk", "Menyederhanakan stok dan proses aplikasi."), ("Tanpa thinner", "Tidak perlu pengencer dan pencampur tambahan."), ("Berbasis air", "Bau ringan, nyaman untuk ruang tertutup."), ("Custom warna", "Diracik sesuai sampel atau kode warna Anda."), ("Mock-up dulu", "Lihat dan setujui hasil sebelum produksi."), ("Didampingi teknis", "Tim kami mendampingi sampai ke lapangan.")],
  proof=[("Vaughan Benz Furniture", "Finishing furniture untuk Hilton El Conquistador, Four Seasons Kyoto, Grand Wailea, Wilshire Grand."), ("Bulgari Resort Bali", "Finishing decking kayu area kolam renang."), ("Eka Hospital", "Cat tembok, finishing furniture, panel dekoratif.")],
  material="Kayu / furniture",
  faq=[("Permukaan apa saja yang bisa dilapisi?", "Dirancang untuk banyak jenis permukaan. Ceritakan material Anda; tim kami memastikan kecocokannya dan menyiapkan sampel."), ("Apakah bisa custom warna?", "Bisa. Kirim sampel atau kode warna; kami buatkan mock-up untuk Anda setujui sebelum produksi.")]),
 dict(slug="finishing-furniture", name="Finishing Furniture & Kayu", canon="/cat-furniture-kayu/",
  eyebrow="Untuk pabrik mebel & industri kayu",
  h1='Finishing furniture <span class="hl">kelas hotel bintang 5</span>, langsung dari pabrik',
  lead="Stain, sealer, NC, PU, acid curing, water based, teak oil, sampai wax dari satu produsen di Yogyakarta. Dipercaya Vaughan Benz (Los Angeles, sejak 1986) selama 4 tahun untuk furniture proyek Hilton, Four Seasons, dan Grand Wailea.",
  trust=[("4 tahun", " mitra Vaughan Benz"), ("25+", " tahun, sejak 2000"), ("Ekspor", " Filipina &amp; Australia")],
  testi=("They are giving best results and quality of finishes to our products.", "Archelis Unabia", "Southeast Asia Operations Manager, Vaughan Benz Furniture"),
  bullets=["Water, solvent & oil base lengkap", "Custom warna sesuai sampel buyer", "Kapasitas warna custom 40 ton/hari"],
  benefits=[("Satu sistem", "Stain sampai top coat saling cocok, warna tidak bergeser."), ("Standar ekspor", "Dipakai untuk furniture hotel bintang 5 di luar negeri."), ("Custom warna", "Disamakan dengan sampel atau kode warna buyer."), ("Mock-up dulu", "Panel sampel disetujui sebelum produksi."), ("Kapasitas besar", "80 ton/hari warna dasar, 40 ton/hari custom."), ("Tim teknis", "Mendampingi uji coba di lini produksi Anda.")],
  proof=[("Vaughan Benz Furniture", "“They are giving best results and quality of finishes to our products.”"), ("Hotel bintang 5", "Hilton El Conquistador, Four Seasons Kyoto, Grand Wailea, Wilshire Grand."), ("Alila Villas Uluwatu", "Finishing elemen kayu eksterior.")],
  material="Kayu / furniture",
  faq=[("Melayani pabrik di luar Yogyakarta?", "Ya, kami melayani pabrik furniture di seluruh Indonesia dan pesanan ekspor."), ("Bisa pesan dalam jumlah kecil dulu?", "Bisa. Mulai dari sampel dan pesanan kecil untuk uji coba di lini produksi.")]),
 dict(slug="cat-besi", name="Cat Besi & Metal", canon="/katalog/",
  eyebrow="Untuk bengkel las, fabrikasi & industri metal",
  h1='Cat <span class="hl">besi &amp; metal</span> langsung dari pabrik, bisa custom warna',
  lead="Epoxy, PU, sampai water based untuk besi, baja, dan stainless. Cocok untuk pagar, kanopi, rangka, furniture besi, dan produk fabrikasi. Warna disamakan dengan sampel atau kode warna Anda.",
  bullets=["Epoxy, PU & water based", "Custom warna sesuai sampel", "Bisa mulai dari pesanan kecil"],
  benefits=[("Pilihan sistem", "Epoxy, PU, atau water based sesuai pemakaian indoor maupun outdoor."), ("Custom warna", "Disamakan dengan sampel atau kode warna Anda."), ("Mock-up dulu", "Panel sampel disetujui sebelum produksi."), ("Water based tersedia", "Bau ringan, tanpa thinner, nyaman untuk area kerja tertutup."), ("Kapasitas besar", "80 ton/hari warna dasar, 40 ton/hari custom."), ("Tim teknis", "Membantu memilih sistem dan cara aplikasi di bengkel Anda.")],
  proof=[("Industri metal & stainless", "Memasok cat finishing untuk pembuat produk stainless dan fabrikasi metal."), ("25+ tahun", "Produsen cat & coating sejak 2000 untuk kayu, metal, rotan, dan properti."), ("Ekspor", "Produk Plus \'Tra dikirim ke Filipina & Australia.")],
  material="Metal",
  faq=[("Bisa untuk besi di luar ruangan?", "Bisa. Ceritakan kondisi pemakaiannya; tim kami menyarankan sistem cat dan jumlah lapisan yang sesuai."), ("Bisa pesan sedikit dulu untuk dicoba?", "Bisa. Mulai dari sampel dan pesanan kecil untuk uji coba di bengkel Anda.")]),
 dict(slug="cat-tahan-api", name="Cat Tahan Api Intumescent", canon="/cat-tahan-api/",
  eyebrow="Fireproof paint untuk struktur baja",
  h1='Cat <span class="hl">tahan api</span> intumescent, perlindungan 2,5 jam*',
  lead="Cat intumescent untuk kolom dan balok baja. Formulasi diuji metode ASTM E-119 (UL 263) dan ASTM E-84 (UL 723) di laboratorium independen terakreditasi. Laporan uji tersedia untuk konsultan dan kontraktor.",
  bullets=["2,5 jam pada DFT 1 mm*", "Laporan uji ASTM tersedia", "Didampingi tim teknis per proyek"],
  benefits=[("Mengembang saat panas", "Membentuk lapisan arang yang menghambat panas ke baja."), ("Mengulur waktu", "Waktu lebih untuk evakuasi dan pemadaman."), ("Data uji", "ASTM E-119 & E-84 dari lab independen terakreditasi."), ("Tampil seperti cat", "Bisa dikombinasikan dengan top coat."), ("Untuk proyek", "Gedung, gudang, pabrik, fasilitas umum."), ("Produsen langsung", "Pabrik di Piyungan, Bantul, Yogyakarta.")],
  proof=[("Laporan uji", "ASTM E-119 (UL 263) & ASTM E-84 (UL 723), laboratorium independen terakreditasi."), ("25+ tahun", "Produsen cat & coating sejak 2000."), ("Proyek publik", "Hotel, rumah sakit, sekolah, fasilitas olahraga.")],
  material="Baja (proteksi api)", note="*Berdasarkan formulasi yang diuji ASTM E-119 (UL 263) dan ASTM E-84 (UL 723): perlindungan 2,5 jam pada ketebalan film kering 1 mm. Sistem dan ketebalan untuk proyek Anda ditentukan bersama tim teknis.",
  faq=[("Apakah laporan uji bisa saya terima?", "Bisa. Salinan laporan uji kami kirimkan atas permintaan kepada pemilik proyek, konsultan, dan kontraktor."), ("Berapa ketebalan yang dibutuhkan?", "Ditentukan per proyek bersama tim teknis, sesuai kebutuhan proteksi dan kondisi struktur.")]),
 dict(slug="waterproofing", name="Waterproofing Anti Bocor", canon="/produk/waterproofing/",
  eyebrow="Pelapis anti bocor berbasis air",
  h1='<span class="hl">Waterproofing</span> anti bocor untuk dak, dinding & atap',
  lead="Lindungi bangunan dari rembesan sebelum musim hujan. Waterproofing Plus 'Tra berbasis air, praktis diaplikasikan, untuk proyek kontraktor maupun rumah.",
  bullets=["Dak beton, dinding, atap", "Berbasis air, tidak menyengat", "Proyek & pembelian perorangan"],
  benefits=[("Anti bocor", "Lapisan pelindung yang menahan rembesan air."), ("Berbasis air", "Praktis, alat cukup dicuci dengan air."), ("Satu supplier", "Bisa sekalian cat tembok interior & eksterior."), ("Proyek & retail", "Melayani kontraktor maupun perorangan."), ("Tim teknis", "Bantu tentukan sistem dan jumlah lapisan."), ("Langsung pabrik", "Produsen sejak 2000 di Yogyakarta.")],
  proof=[("Sekolah Rakyat", "Satu supplier untuk cat tembok, coating lantai selasar, dan lapangan."), ("Eka Hospital", "Cat tembok, dinding, ceiling & atrium."), ("25+ tahun", "Produsen cat & coating sejak 2000.")],
  material="Tembok",
  faq=[("Bisa beli untuk rumah sendiri?", "Bisa. Kami melayani pembelian perorangan. Tanyakan kemasan dan harga lewat WhatsApp."), ("Berapa liter yang saya butuhkan?", "Tergantung luas dan jumlah lapisan. Kirim ukuran area Anda, tim kami hitungkan.")]),
 dict(slug="coating-lapangan-basket", name="Coating Lapangan Basket & Lantai Parket", canon="/produk/parquet-maintenance-coating/",
  eyebrow="Recoating lantai kayu & lapangan",
  h1='Coating <span class="hl">lapangan basket</span> &amp; lantai parket',
  lead="Kembalikan lapangan kayu Anda rapi dan terlindungi tanpa ganti lantai. Sudah dipakai untuk recoating Auriga Basketball Court (Yogyakarta) dan Knight Stadium (Semarang).",
  bullets=["Recoating, bukan ganti lantai", "Terbukti di 2 lapangan basket", "Didampingi dari survei sampai aplikasi"],
  benefits=[("Hemat biaya", "Jauh lebih murah dibanding mengganti lantai."), ("Melindungi kayu", "Lapisan baru menahan gesekan dan kotoran."), ("Tampilan rapi", "Lantai kembali bersih dan seragam."), ("Berbasis air", "Bau ringan untuk ruang indoor."), ("Terbukti", "Auriga Basketball Court & Knight Stadium."), ("Tim teknis", "Survei kondisi dan rekomendasi sistem.")],
  proof=[("Auriga Basketball Court", "Recoating lantai parket lapangan basket, Yogyakarta."), ("Knight Stadium", "Recoating lantai parket lapangan basket, Semarang."), ("Sekolah Rakyat", "Coating lapangan olahraga dan lantai selasar.")],
  material="Lantai parket / lapangan",
  faq=[("Apakah Plus 'Tra yang mengaplikasikan?", "Plus 'Tra memasok produk dan mendampingi secara teknis. Aplikasi dikerjakan kontraktor atau aplikator pilihan Anda."), ("Seberapa sering perlu recoating?", "Tergantung intensitas pemakaian. Tim kami bisa membantu menilai kondisi lapangan Anda.")]),
 dict(slug="cat-tembok-proyek", name="Cat Tembok untuk Proyek", canon="/cat-tembok-waterproofing/",
  eyebrow="Untuk kontraktor, hotel & developer",
  h1='Cat tembok <span class="hl">langsung dari pabrik</span> untuk proyek Anda',
  lead="Cat tembok interior & eksterior, waterproofing, cat atap, dan coating lantai dari satu produsen. Warna dasar 80 ton/hari, custom warna 40 ton/hari, dengan mock-up sebelum produksi.",
  bullets=["Kapasitas 80 ton/hari", "Custom warna + mock-up", "Menyesuaikan budget proyek"],
  benefits=[("Satu supplier", "Cat tembok, waterproofing, atap, lantai."), ("Kapasitas besar", "Siap untuk volume proyek."), ("Custom warna", "Sesuai spesifikasi arsitek dan owner."), ("Sesuai budget", "Solusi disesuaikan anggaran proyek."), ("Dokumen vendor", "Company profile siap untuk tender."), ("Tim teknis", "Mendampingi sampai ke lapangan.")],
  proof=[("Eka Hospital", "Cat tembok, finishing furniture, panel dekoratif, ceiling & atrium."), ("Sekolah Rakyat", "Cat tembok interior & eksterior, coating lantai dan lapangan."), ("Bulgari Resort Bali", "Finishing decking kayu area kolam renang.")],
  material="Tembok",
  faq=[("Bisa untuk tender dan pendaftaran vendor?", "Bisa. Company profile 2026 siap diunduh, dan dokumen lain kami kirimkan atas permintaan."), ("Apakah harga bisa disesuaikan volume?", "Bisa. Ceritakan luas dan jadwal proyek, kami siapkan penawaran yang sesuai.")]),
]

CSS = """<style>
.lp-top{position:sticky;top:0;z-index:50;background:#fff;border-bottom:1px solid #eee}
.lp-top .wrap{display:flex;align-items:center;justify-content:space-between;padding-top:10px;padding-bottom:10px}
.lp-bul{list-style:none;padding:0;margin:18px 0 0}.lp-bul li{padding-left:28px;position:relative;margin:8px 0;font-weight:600}
.lp-bul li:before{content:"✓";position:absolute;left:0;top:0;color:#fff;background:var(--grn);width:20px;height:20px;border-radius:50%;display:grid;place-items:center;font-size:.75rem}
.lp-testi{margin:20px 0 0;padding:14px 18px;background:#fff;border-left:4px solid var(--red);border-radius:10px;box-shadow:0 4px 18px rgba(0,0,0,.06);max-width:560px}
.lp-testi blockquote{margin:0;font-style:italic;color:#222}.lp-testi figcaption{margin-top:8px;font-size:.85rem;color:#666}.lp-testi figcaption b{color:#222}
.lp-trust{display:flex;flex-wrap:wrap;gap:10px 26px;margin-top:22px;color:#444;font-size:.95rem}.lp-trust b{color:var(--red)}
.lp-form{background:#fff;border-radius:18px;padding:24px;box-shadow:0 10px 40px rgba(0,0,0,.08);border-top:5px solid var(--red)}
.lp-form h2{font-size:1.35rem;margin:0 0 4px}.lp-form p.s{margin:0 0 14px;color:#666;font-size:.95rem}
.lp-form label{display:block;font-weight:700;font-size:.88rem;margin:10px 0 4px}
.lp-form input,.lp-form select,.lp-form textarea{width:100%;padding:11px 12px;border:1px solid #ddd;border-radius:10px;font:inherit;background:#fff;box-sizing:border-box}
.lp-form .row{display:grid;grid-template-columns:1fr 1fr;gap:0 12px}.lp-form .btn{width:100%;justify-content:center;margin-top:16px}
.lp-form .hint{font-size:.8rem;color:#888;margin-top:10px}.lp-err{color:var(--red);font-size:.85rem;margin-top:8px;display:none}
.lp-hero-grid{display:grid;grid-template-columns:1.1fr .9fr;gap:40px;align-items:start}
.lp-bar{display:none}
@media(max-width:860px){.lp-hero-grid{grid-template-columns:1fr}.lp-form .row{grid-template-columns:1fr}
.lp-bar{display:flex;position:fixed;left:0;right:0;bottom:0;z-index:60;background:#fff;box-shadow:0 -4px 20px rgba(0,0,0,.12);padding:10px;gap:8px}
.lp-bar a{flex:1;justify-content:center;padding:12px 8px;font-size:.95rem}body{padding-bottom:72px}.wa-float{display:none}}
</style>"""

def form_html(material, title="Minta sampel / mock-up"):
    mats = ["Kayu / furniture", "Rotan", "Metal", "Tembok", "Lantai parket / lapangan", "Baja (proteksi api)", "Lainnya"]
    opts = "".join(f'<option{" selected" if m == material else ""}>{E(m)}</option>' for m in mats)
    return f'''<form class="lp-form" id="sampel" onsubmit="return false" novalidate>
  <h2>{E(title)}</h2>
  <p class="s">Isi singkat, WhatsApp Anda akan terbuka dengan pesan yang sudah siap kirim.</p>
  <div class="row"><div><label for="f-n">Nama *</label><input id="f-n" autocomplete="name" required></div><div><label for="f-c">Perusahaan / usaha</label><input id="f-c" autocomplete="organization"></div></div>
  <div class="row"><div><label for="f-k">Kota *</label><input id="f-k" autocomplete="address-level2" required></div><div><label for="f-m">Material</label><select id="f-m">{opts}</select></div></div>
  <label for="f-v">Kebutuhan (luas, volume, atau warna)</label><textarea id="f-v" rows="2" placeholder="Contoh: 200 m² dinding eksterior, warna putih tulang"></textarea>
  <label for="f-a">Alamat pengiriman sampel</label><textarea id="f-a" rows="2"></textarea>
  <button class="btn btn-wa" type="button" id="f-send">{WAICO}Kirim permintaan via WhatsApp</button>
  <div class="lp-err" id="f-err">Mohon isi nama dan kota.</div>
  <p class="hint">Data tidak disimpan di website. Isinya hanya dipakai untuk menyusun pesan WhatsApp ke tim Plus 'Tra.</p>
 </form>'''

def page(lp):
    path = f"/lp/{lp['slug']}/"
    wa_txt = f"Halo Plus 'Tra, saya tertarik dengan {lp['name']} dan ingin info harga & sampel."
    import urllib.parse
    wa = "https://wa.me/62816650592?text=" + urllib.parse.quote(wa_txt, safe="")
    ben = "".join(f'<div class="card" style="--c:var({C5[i%5]})"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(lp["benefits"]))
    prf = "".join(f'<div class="card" style="--c:var({C5[(i+2)%5]})"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(lp["proof"]))
    faq = "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>" for q, a in lp["faq"])
    note = f'<p class="note" style="margin-top:14px">{E(lp["note"])}</p>' if lp.get("note") else ""
    tr = lp.get("trust") or [("25+", " tahun, sejak 2000"), ("80 ton", "/hari kapasitas"), ("Ekspor", " Filipina &amp; Australia")]
    trust = "".join(f"<span><b>{a}</b>{b}</span>" for a, b in tr)
    testi = ""
    if lp.get("testi"):
        q, n, r = lp["testi"]
        testi = f'<figure class="lp-testi"><blockquote>“{E(q)}”</blockquote><figcaption><b>{E(n)}</b><br>{E(r)}</figcaption></figure>'
    title = f"{lp['name']} | Plus 'Tra"
    return path, f'''<!DOCTYPE html><html lang="id"><head><meta charset="UTF-8">
<script async src="https://www.googletagmanager.com/gtag/js?id=G-V4H6TQDCKC"></script>
<script>window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments);}}gtag('js',new Date());gtag('config','G-V4H6TQDCKC');</script>
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{E(title)}</title>
<meta name="description" content="{E(lp['lead'][:158])}">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{BASE}{lp['canon']}">
<meta name="theme-color" content="#D11F1F">
<link rel="icon" type="image/png" href="/img/favicon-plus.png">
<link rel="preconnect" href="https://fonts.googleapis.com/"><link rel="preconnect" href="https://fonts.gstatic.com/" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=DM+Sans:opsz,wght@9..40,400;9..40,500;9..40,700;9..40,800;9..40,900&amp;display=swap" rel="stylesheet">
<link rel="stylesheet" href="/assets/halaman.css?v=9">
{CSS}
</head>
<body style="--acc:var(--red)" data-lp="{E(lp['slug'])}" data-produk="{E(lp['name'])}">
<div class="lp-top"><div class="wrap"><a href="/" aria-label="Plus 'Tra"><img src="/img/Logo_PlusTra_transparan_HD.png" alt="Plus 'Tra" width="120" height="40"></a>
<a class="btn btn-wa btn-sm lp-wa" href="{E(wa)}" target="_blank" rel="noopener">{WAICO}Chat WhatsApp</a></div></div>
<main>
<section class="hero"><div class="wrap lp-hero-grid">
 <div>
  <span class="eyebrow">{E(lp['eyebrow'])}</span>
  <h1>{lp['h1']}</h1>
  <p class="lead">{E(lp['lead'])}</p>
  <ul class="lp-bul">{"".join(f"<li>{E(b)}</li>" for b in lp['bullets'])}</ul>
  <div class="cta" style="margin-top:22px"><a class="btn btn-wa lp-wa" href="{E(wa)}" target="_blank" rel="noopener">{WAICO}Tanya harga via WhatsApp</a><a class="btn btn-ghost" href="#sampel">Minta sampel ↓</a></div>
  <div class="lp-trust">{trust}</div>
  {testi}
  {note}
 </div>
 {form_html(lp['material'])}
</div></section>
<section class="sec" style="background:#fff"><div class="wrap"><span class="eyebrow">Kenapa Plus 'Tra</span><h2>Keunggulan {E(lp['name'])}</h2><div class="cards c3">{ben}</div></div></section>
<section class="sec"><div class="wrap"><span class="eyebrow">Bukti</span><h2>Dipercaya proyek &amp; buyer</h2><div class="cards c3">{prf}</div></div></section>
<section class="sec" style="padding-top:0"><div class="wrap narrow"><span class="eyebrow">FAQ</span><h2>Pertanyaan singkat</h2><div class="faq">{faq}</div></div></section>
<section class="band"><div class="wrap band-in"><div><h2>Siap minta harga atau sampel?</h2><p>Tim kami membalas di jam kerja. Produsen langsung, Piyungan, Bantul, Yogyakarta.</p></div>
<div class="cta"><a class="btn btn-wa lp-wa" href="{E(wa)}" target="_blank" rel="noopener">{WAICO}Chat WhatsApp</a><a class="btn btn-light" href="#sampel">Minta sampel</a></div></div></section>
</main>
<div class="rainbow"></div>
<footer><div class="wrap fgrid"><div><h4 style="font-size:1.3rem">Plus 'Tra</h4><p>CV. Putra Mandiri Indonesia. Kws. Industri Banyakan, Jl. Banyakan 1, Sitimulyo, Piyungan, Bantul, Yogyakarta 55792</p></div>
<div><h4>Info lengkap</h4><p><a href="{lp['canon']}">Halaman produk</a><br><a href="/proyek/">Proyek</a><br><a href="/kontak/">Kontak</a></p></div><div class="copy">© 2026 CV. Putra Mandiri Indonesia · Plus 'Tra®</div></div></footer>
<div class="lp-bar"><a class="btn btn-wa lp-wa" href="{E(wa)}" target="_blank" rel="noopener">{WAICO}WhatsApp</a><a class="btn btn-red" href="#sampel">Minta sampel</a></div>
<script src="/assets/lp.js?v=1"></script>
</body></html>'''

LPJS = r"""/* Landing page iklan Plus 'Tra: tombol WA + form sampel + pelacakan konversi.
   Untuk Google Ads: isi ADS_ID dan label konversi di bawah (dari akun Google Ads), atau impor
   event GA4 'klik_whatsapp' dan 'kirim_form_sampel' sebagai konversi. */
var ADS_ID = '';            // contoh: 'AW-123456789'
var ADS_LABEL_WA = '';      // contoh: 'AbCdEfGhIj'
var ADS_LABEL_FORM = '';
(function(){
 var b=document.querySelector('[data-lp]');if(!b)return;var lp=b.getAttribute('data-lp'), produk=b.getAttribute('data-produk');
 var q=new URLSearchParams(location.search), src=q.get('gclid')||q.get('gbraid')||q.get('wbraid')?'Google Ads':(q.get('utm_source')||'');
 if(window.gtag&&ADS_ID){gtag('config',ADS_ID);}
 function conv(label){if(window.gtag&&ADS_ID&&label)gtag('event','conversion',{send_to:ADS_ID+'/'+label});}
 var tag=' [LP: '+lp+(src?' | '+src:'')+']';
 document.querySelectorAll('a.lp-wa').forEach(function(a){
  var u=new URL(a.href);u.searchParams.set('text',(u.searchParams.get('text')||'')+tag);a.href=u.toString();
  a.addEventListener('click',function(){if(window.gtag)gtag('event','klik_whatsapp',{halaman:location.pathname,lp:lp});conv(ADS_LABEL_WA);});
 });
 var s=document.getElementById('f-send');
 s&&s.addEventListener('click',function(){
  var v=function(i){return (document.getElementById(i).value||'').trim()};
  if(!v('f-n')||!v('f-k')){document.getElementById('f-err').style.display='block';return;}
  document.getElementById('f-err').style.display='none';
  var m='Halo Plus \'Tra, saya ingin minta sampel / mock-up.\n\nProduk: '+produk+'\nNama: '+v('f-n')+(v('f-c')?'\nPerusahaan: '+v('f-c'):'')+'\nKota: '+v('f-k')+'\nMaterial: '+v('f-m')+(v('f-v')?'\nKebutuhan: '+v('f-v'):'')+(v('f-a')?'\nAlamat kirim: '+v('f-a'):'')+'\n'+tag;
  if(window.gtag){gtag('event','kirim_form_sampel',{metode:'whatsapp',halaman:location.pathname,lp:lp});gtag('event','generate_lead',{lp:lp});}
  conv(ADS_LABEL_FORM);
  window.open('https://wa.me/62816650592?text='+encodeURIComponent(m),'_blank','noopener');
 });
})();
"""

def main():
    for lp in LPS:
        path, h = page(lp)
        p = os.path.join(OUT, path.strip("/"), "index.html")
        os.makedirs(os.path.dirname(p), exist_ok=True)
        open(p, "w", encoding="utf-8").write(h)
    os.makedirs(os.path.join(OUT, "assets"), exist_ok=True)
    open(os.path.join(OUT, "assets", "lp.js"), "w", encoding="utf-8").write(LPJS)
    print("LP OK:", len(LPS))

if __name__ == "__main__":
    main()

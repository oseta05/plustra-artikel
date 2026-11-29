#!/usr/bin/env python3
"""Bangun semua halaman artikel Plus 'Tra dari src/*.json ke site/.

Jalankan: python3 tools/build.py
Output:
  site/artikel/index.html            daftar artikel
  site/artikel/<slug>/index.html     tiap artikel
  site/artikel/latest.json           5 artikel terbaru (dipakai beranda)
  site/artikel/feed.xml              RSS
  site/sitemap-artikel.xml           sitemap artikel
"""
import glob, html, json, os, re, sys, datetime
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
from common import render, faq_html, faq_schema, BASE, E  # noqa

ROOT = os.path.dirname(HERE)
SRC = os.path.join(ROOT, "src")
OUT = os.path.join(ROOT, "site")
REQ = ["slug", "title", "desc", "date", "kategori", "jenis", "body"]
KAT_COLOR = {"Finishing kayu": "--org", "Cat tembok & bangunan": "--blu", "Cat tahan api": "--red",
             "Metal & multi substrate": "--grn", "Bisnis & proyek": "--yel", "Plus 'Tra": "--red"}
BULAN = ["Januari", "Februari", "Maret", "April", "Mei", "Juni", "Juli", "Agustus", "September", "Oktober", "November", "Desember"]

def tgl(d):
    y, m, dd = map(int, d.split("-"))
    return f"{dd} {BULAN[m-1]} {y}"

def load():
    arts = []
    for f in sorted(glob.glob(os.path.join(SRC, "*.json"))):
        a = json.load(open(f, encoding="utf-8"))
        miss = [k for k in REQ if not a.get(k)]
        if miss:
            sys.exit(f"{f}: field kosong {miss}")
        if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*", a["slug"]):
            sys.exit(f"{f}: slug tidak valid")
        datetime.date.fromisoformat(a["date"])
        if a["jenis"] not in ("edukasi", "produk"):
            sys.exit(f"{f}: jenis harus edukasi/produk")
        if re.search(r"<script|<iframe|on\w+=", a["body"], re.I):
            sys.exit(f"{f}: body berisi tag terlarang")
        arts.append(a)
    slugs = [a["slug"] for a in arts]
    if len(slugs) != len(set(slugs)):
        sys.exit("slug ganda")
    today = (datetime.datetime.now(datetime.timezone.utc) + datetime.timedelta(hours=7)).date().isoformat()  # Asia/Jakarta
    arts = [a for a in arts if a["date"] <= today]  # jadwal ke depan tidak diterbitkan
    arts.sort(key=lambda a: (a["date"], a["slug"]), reverse=True)
    return arts

CSS = """<style>
.art{max-width:760px;margin:0 auto}.art h2{margin:34px 0 10px}.art h3{margin:24px 0 8px}
.art p,.art li{font-size:1.06rem;line-height:1.75}.art ul,.art ol{padding-left:1.25em}
.art table{width:100%;border-collapse:collapse;margin:16px 0;background:#fff}.art th,.art td{border:1px solid #e6e6e6;padding:9px 12px;text-align:left;vertical-align:top}
.art th{background:#faf7f2}.art .tip{background:#fff;border-left:4px solid var(--acc);padding:14px 18px;border-radius:8px;margin:18px 0}
.meta{color:#666;font-size:.95rem;margin-top:8px}.alist{display:grid;grid-template-columns:repeat(auto-fill,minmax(280px,1fr));gap:18px}
.acard{display:block;background:#fff;border-radius:14px;padding:20px 22px;border-top:4px solid var(--c);text-decoration:none;color:inherit;box-shadow:0 1px 3px rgba(0,0,0,.06)}
.acard:hover{box-shadow:0 6px 20px rgba(0,0,0,.08)}.acard small{color:#777;display:block;margin-bottom:6px}.acard b{display:block;font-size:1.1rem;line-height:1.35;margin-bottom:8px}
.acard span{color:#555;font-size:.95rem;line-height:1.5}.kat{display:inline-block;font-size:.8rem;font-weight:700;padding:3px 10px;border-radius:99px;background:#f3f3f3;margin-right:6px}
</style>"""

WA_UMUM = "Halo Plus 'Tra, saya baru membaca artikel di website dan ingin konsultasi."

def art_page(a, arts):
    path = f"/artikel/{a['slug']}/"
    acc = KAT_COLOR.get(a["kategori"], "--red")
    others = [x for x in arts if x["slug"] != a["slug"]]
    same = [x for x in others if x["kategori"] == a["kategori"]][:3]
    more = (same + [x for x in others if x not in same])[:3]
    rel = "".join(f'<a href="/artikel/{x["slug"]}/"><b>{E(x["title"])}</b><span>{E(x["desc"][:110])}…</span></a>' for x in more)
    for t, u in a.get("produk_terkait", [])[:3]:
        rel += f'<a href="{E(u)}"><b>{E(t)}</b><span>Halaman produk Plus \'Tra</span></a>'
    faq = a.get("faq", [])
    main = f'''<section class="hero" style="padding-bottom:20px"><div class="wrap"><div class="art">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Beranda</a> <span>›</span> <a href="/artikel/">Artikel</a> <span>›</span> <b>{E(a["kategori"])}</b></nav>
 <span class="eyebrow">{E(a["kategori"])}</span>
 <h1>{E(a["title"])}</h1>
 <p class="lead">{E(a["desc"])}</p>
 <p class="meta">Tim Plus 'Tra · {tgl(a["date"])} · {a.get("menit", 5)} menit baca</p>
</div></div></section>
<section class="sec" style="padding-top:10px"><div class="wrap"><article class="art">
{a["body"]}
<div class="tip"><b>Butuh rekomendasi untuk proyek Anda?</b> Kirim foto permukaan, material, dan hasil yang diinginkan. Tim teknis Plus 'Tra membantu memilih sistem yang tepat. <a href="/minta-sampel/">Minta sampel / mock-up →</a></div>
</article></div></section>
{"" if not faq else '<section class="sec"><div class="wrap narrow"><span class="eyebrow">FAQ</span><h2>Pertanyaan yang sering ditanyakan</h2><div class="faq">' + faq_html(faq) + '</div></div></section>'}
<section class="sec" style="padding-top:0"><div class="wrap"><span class="eyebrow">Baca juga</span><h2>Artikel &amp; produk terkait</h2><div class="rel">{rel}</div>
<div class="cta" style="margin-top:20px"><a class="btn btn-ghost" href="/artikel/">Semua artikel →</a></div></div></section>'''
    schema = [{"@type": "BlogPosting", "@id": BASE + path + "#artikel", "headline": a["title"], "description": a["desc"],
               "datePublished": a["date"], "dateModified": a.get("updated", a["date"]), "inLanguage": "id",
               "mainEntityOfPage": BASE + path, "image": BASE + "/img/og-plustra.png",
               "author": {"@type": "Organization", "name": "Tim Plus 'Tra", "url": BASE + "/"},
               "publisher": {"@id": BASE + "/#org"}, "articleSection": a["kategori"]}]
    if faq:
        schema.append(faq_schema(faq))
    return path, render(path=path, title=a["title"] + " | Plus 'Tra", desc=a["desc"], acc=acc, main=main,
                        schema_extra=schema, crumbs=[("Beranda", "/"), ("Artikel", "/artikel/"), (a["title"], path)],
                        wa_text=WA_UMUM, bandh="Punya pertanyaan soal finishing?",
                        bandp="Tim teknis Plus 'Tra siap membantu memilih produk dan sistem finishing. Kami membalas di jam kerja.",
                        ogtype="article", onprod=False, extracss=CSS)

def index_page(arts):
    path = "/artikel/"
    kats = sorted({a["kategori"] for a in arts})
    filt = '<button type="button" class="kat" data-k="">Semua</button>' + "".join(f'<button type="button" class="kat" data-k="{E(k)}">{E(k)}</button>' for k in kats)
    cards = "".join(f'<a class="acard" data-k="{E(a["kategori"])}" href="/artikel/{a["slug"]}/" style="--c:var({KAT_COLOR.get(a["kategori"], "--red")})"><small>{E(a["kategori"])} · {tgl(a["date"])}</small><b>{E(a["title"])}</b><span>{E(a["desc"])}</span></a>' for a in arts)
    main = f'''<section class="hero" style="padding-bottom:20px"><div class="wrap">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Beranda</a> <span>›</span> <b>Artikel</b></nav>
 <span class="eyebrow">Artikel &amp; panduan</span>
 <h1>Panduan <span class="hl">cat &amp; finishing</span></h1>
 <p class="lead">Tips praktis dari tim teknis Plus 'Tra untuk pabrik furniture, kontraktor, dan pemilik bangunan: memilih produk, menghindari masalah finishing, dan merawat hasilnya.</p>
</div></section>
<section class="sec" style="padding-top:10px"><div class="wrap">
 <div style="margin-bottom:18px" id="kf">{filt}</div>
 <div class="alist" id="al">{cards or "<p>Artikel pertama segera terbit.</p>"}</div>
</div></section>
<script>(function(){{var b=document.querySelectorAll('#kf .kat'),c=document.querySelectorAll('#al .acard');b.forEach(function(x){{x.addEventListener('click',function(){{var k=x.getAttribute('data-k');c.forEach(function(a){{a.style.display=(!k||a.getAttribute('data-k')===k)?'':'none'}})}})}})}})();</script>'''
    schema = [{"@type": "CollectionPage", "@id": BASE + path + "#page", "url": BASE + path, "name": "Artikel & panduan cat dan finishing | Plus 'Tra", "inLanguage": "id"}]
    return path, render(path=path, title="Artikel & Panduan Cat dan Finishing | Plus 'Tra",
                        desc="Panduan cat dan finishing dari tim teknis Plus 'Tra: finishing kayu, cat tembok, waterproofing, cat tahan api, dan tips proyek.",
                        acc="--red", main=main, schema_extra=schema, crumbs=[("Beranda", "/"), ("Artikel", path)],
                        wa_text=WA_UMUM, bandh="Punya pertanyaan soal finishing?",
                        bandp="Tim teknis Plus 'Tra siap membantu memilih produk dan sistem finishing.", onprod=False, extracss=CSS)

def write(rel, s):
    p = os.path.join(OUT, rel.lstrip("/"))
    if p.endswith("/"):
        p += "index.html"
    os.makedirs(os.path.dirname(p), exist_ok=True)
    open(p, "w", encoding="utf-8").write(s)

def main():
    arts = load()
    for a in arts:
        path, h = art_page(a, arts)
        assert h.count("</html>") == 1
        write(path, h)
    write(*index_page(arts))
    write("/artikel/latest.json", json.dumps([{"t": a["title"], "d": a["desc"], "u": f"/artikel/{a['slug']}/", "k": a["kategori"], "tg": tgl(a["date"])} for a in arts[:6]], ensure_ascii=False))
    urls = [("/artikel/", arts[0]["date"] if arts else "2026-11-27")] + [(f"/artikel/{a['slug']}/", a.get("updated", a["date"])) for a in arts]
    write("/sitemap-artikel.xml", '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + "".join(f"<url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod></url>\n" for u, d in urls) + "</urlset>\n")
    items = "".join(f"<item><title>{E(a['title'])}</title><link>{BASE}/artikel/{a['slug']}/</link><guid>{BASE}/artikel/{a['slug']}/</guid><pubDate>{datetime.datetime.fromisoformat(a['date']).strftime('%a, %d %b %Y 08:00:00 +0700')}</pubDate><description>{E(a['desc'])}</description></item>" for a in arts[:20])
    write("/artikel/feed.xml", f'<?xml version="1.0" encoding="UTF-8"?><rss version="2.0"><channel><title>Artikel Plus \'Tra</title><link>{BASE}/artikel/</link><description>Panduan cat dan finishing</description><language>id</language>{items}</channel></rss>')
    # hapus folder artikel yang sudah tidak ada sumbernya
    keep = {a["slug"] for a in arts}
    for d in glob.glob(os.path.join(OUT, "artikel", "*", "")):
        if os.path.basename(os.path.dirname(d)) not in keep:
            import shutil; shutil.rmtree(d)
    print(f"OK: {len(arts)} artikel")
    # menu, footer, dan blok "Panduan terkait" di halaman utama ikut diperbarui
    import situs
    situs.refresh()

if __name__ == "__main__":
    main()

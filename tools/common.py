import json, html, os, urllib.parse
BASE = "https://plustracoatings.com"
TPL = open(os.path.join(os.path.dirname(__file__), "tpl.html")).read()
WAICO = '<svg class="wa-ico" viewBox="0 0 32 32" aria-hidden="true"><path fill="currentColor" d="M16 3a13 13 0 0 0-11.2 19.6L3 29l6.6-1.7A13 13 0 1 0 16 3zm0 23.6c-2 0-4-.6-5.7-1.6l-.4-.2-3.9 1 1-3.8-.3-.4A10.6 10.6 0 1 1 16 26.6zm5.8-7.9c-.3-.2-1.9-.9-2.2-1s-.5-.2-.7.2-.8 1-1 1.2-.4.2-.7 0a8.7 8.7 0 0 1-4.3-3.8c-.3-.6.3-.5.9-1.7.1-.2 0-.4 0-.5l-1-2.4c-.3-.6-.5-.5-.7-.5h-.6a1.2 1.2 0 0 0-.9.4 3.7 3.7 0 0 0-1.1 2.7 6.4 6.4 0 0 0 1.3 3.4 14.6 14.6 0 0 0 5.6 5c2.1.9 2.9 1 4 .8a3.4 3.4 0 0 0 2.2-1.6 2.8 2.8 0 0 0 .2-1.6c-.1-.1-.3-.2-.6-.4z"></path></svg>'
E = html.escape

def wa(num, text):
    return f"https://wa.me/{num}?text=" + urllib.parse.quote(text, safe="")

def org():
    return {"@type": "Organization", "@id": BASE + "/#org", "name": "Plus 'Tra",
            "legalName": "CV. Putra Mandiri Indonesia", "url": BASE + "/",
            "logo": BASE + "/img/logo-square.png", "email": "sales@plustra.com", "foundingDate": "2000",
            "address": {"@type": "PostalAddress", "streetAddress": "Kws. Industri Banyakan, Jl. Banyakan 1, Sitimulyo, Piyungan",
                        "addressLocality": "Bantul", "addressRegion": "DI Yogyakarta", "postalCode": "55792", "addressCountry": "ID"}}

def render(*, path, title, desc, acc, main, schema_extra, crumbs, wa_text, bandh, bandp, ogtype="website", onprod=True, extracss=""):
    url = BASE + path
    graph = [org(),
             {"@type": "BreadcrumbList", "itemListElement": [
                 {"@type": "ListItem", "position": i + 1, "name": n, "item": BASE + u} for i, (n, u) in enumerate(crumbs)]}]
    graph += schema_extra
    schema = json.dumps({"@context": "https://schema.org", "@graph": graph}, ensure_ascii=False, indent=1)
    out = TPL
    rep = {"{{TITLE}}": E(title), "{{DESC}}": E(desc), "{{URL}}": url, "{{OGTYPE}}": ogtype, "{{ACC}}": acc,
           "{{SCHEMA}}": schema, "{{MAIN}}": main, "{{WA}}": E(wa("6285186061710", wa_text)),
           "{{WAH}}": E(wa("628122700841", wa_text)), "{{WAICO}}": WAICO, "{{BANDH}}": E(bandh),
           "{{BANDP}}": E(bandp), "{{ONPROD}}": " on" if onprod else "", "{{EXTRACSS}}": extracss}
    for k, v in rep.items():
        out = out.split(k).join(v) if False else v.join(out.split(k))
    assert "{{" not in out, [l for l in out.splitlines() if "{{" in l][:3]
    return out

def faq_html(faq):
    return "".join(f"<details><summary>{E(q)}</summary><p>{E(a)}</p></details>\n" for q, a in faq)

def faq_schema(faq):
    return {"@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in faq]}

COLORS = ["--red", "--org", "--yel", "--grn", "--blu"]

def product_page(p):
    path = f"/produk/{p['slug']}/"
    wa_text = f"Halo Plus 'Tra, saya ingin info, TDS, dan penawaran produk {p['name']}."
    crumbs = [("Beranda", "/"), (p["cat_name"], p["cat_url"]), (p["name"], path)]
    checks = "".join(f'<div style="--c:var({COLORS[i%5]})"><b>{E(a)}</b>{E(b)}</div>' for i, (a, b) in enumerate(p["uses"]))
    cards = "".join(f'<div class="card" style="--c:var({COLORS[i%5]})"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(p["benefits"]))
    steps = "".join(f"<li><b>{E(a)}</b> {E(b)}</li>" for a, b in p["steps"])
    specs = "".join(f"<tr><th>{E(a)}</th><td>{E(b)}</td></tr>" for a, b in p["specs"])
    proj = ""
    if p.get("projects"):
        proj = ('<section class="sec" style="padding-top:0"><div class="wrap"><span class="eyebrow">Sudah dipakai di</span><h2>Proyek terkait</h2><div class="cards c3">'
                + "".join(f'<div class="card" style="--c:var({COLORS[i%5]})"><h3>{E(a)}</h3><p>{E(b)}</p></div>' for i, (a, b) in enumerate(p["projects"]))
                + '</div><div class="cta" style="margin-top:20px"><a class="btn btn-ghost" href="/proyek/">Lihat semua proyek →</a></div></div></section>')
    rel = "".join(f'<a href="{u}"><b>{E(a)}</b><span>{E(b)}</span></a>' for a, b, u in p["related"])
    main = f'''<section class="hero">
 <div class="wrap hero-grid">
  <div>
   <nav class="crumbs" aria-label="Breadcrumb"><a href="/">Beranda</a> <span>›</span> <a href="{p['cat_url']}">{E(p['cat_name'])}</a> <span>›</span> <b>{E(p['name'])}</b></nav>
   <span class="eyebrow">{E(p['eyebrow'])}</span>
   <h1>{p['h1']}</h1>
   <p class="lead">{E(p['lead'])}</p>
   <div class="cta">
    <a class="btn btn-wa" href="{E(wa('6285186061710', wa_text))}" target="_blank" rel="noopener">{WAICO}Tanya harga &amp; TDS</a>
    <a class="btn btn-ghost" href="/minta-sampel/">Minta sampel / mock-up</a>
   </div>
   <div class="chips">{"".join(f'<span class="chip">{E(c)}</span>' for c in p['chips'])}</div>
  </div>
  <div class="hero-vis mode-stat"><svg class="ribbon" viewBox="0 0 500 620" preserveAspectRatio="xMidYMid slice" aria-hidden="true"><defs><radialGradient id="gl" cx="50%" cy="55%" r="55%"><stop offset="0" stop-color="#FFF3D6"></stop><stop offset="1" stop-color="#FFFFFF" stop-opacity="0"></stop></radialGradient></defs><circle cx="250" cy="340" r="260" fill="url(#gl)"></circle><g fill="none" stroke-linecap="round" stroke-width="40">{"".join(f'<path d="M-60 560 C 90 520, 150 380, 260 330 S 430 250, 560 90" stroke="{c}" transform="translate(0,{t})"></path>' for c, t in zip(p['ribbon'], [-125,-75,-25,25,75]))}</g></svg><div class="big-stat"><b>{p['stat_big']}</b><span>{E(p['stat_small'])}</span></div></div>
 </div>
</section>
<section class="sec">
 <div class="wrap">
  <div class="split">
   <div>
    <span class="eyebrow">Tentang produk</span>
    <h2>{E(p['about_h'])}</h2>
    {"".join(f"<p>{E(x)}</p>" for x in p['about'])}
   </div>
   <div class="checks">{checks}</div>
  </div>
 </div>
</section>
<section class="sec" style="background:#fff">
 <div class="wrap">
  <span class="eyebrow">Keunggulan</span>
  <h2>Kenapa memilih {E(p['name'])}?</h2>
  <div class="cards c3">{cards}</div>
 </div>
</section>
<section class="sec">
 <div class="wrap">
  <div class="split">
   <div>
    <span class="eyebrow">Panduan umum</span>
    <h2>Langkah aplikasi</h2>
    <ol class="steps-ol">{steps}</ol>
    <p class="note">Panduan umum. Jumlah lapisan, pengenceran, dan waktu kering mengikuti TDS produk dan kondisi lapangan. Tim teknis kami siap mendampingi uji coba.</p>
   </div>
   <div>
    <span class="eyebrow">Data produk</span>
    <h2>Spesifikasi singkat</h2>
    <table class="spec"><tbody>{specs}</tbody></table>
    <div class="cta" style="margin-top:18px"><a class="btn btn-red" href="{E(wa('6285186061710', f"Halo Plus 'Tra, saya ingin minta TDS dan MSDS produk {p['name']}."))}" target="_blank" rel="noopener">Minta TDS &amp; MSDS</a></div>
   </div>
  </div>
 </div>
</section>
{proj}
<section class="sec" style="padding-top:0">
 <div class="wrap">
  <span class="eyebrow">Halaman terkait</span>
  <h2>Lihat juga</h2>
  <div class="rel">{rel}</div>
 </div>
</section>
<section class="sec">
 <div class="wrap narrow">
  <span class="eyebrow">FAQ</span>
  <h2>Pertanyaan yang sering ditanyakan</h2>
  <div class="faq">
{faq_html(p['faq'])}  </div>
 </div>
</section>'''
    product = {"@type": "Product", "@id": BASE + path + "#product", "name": p["name"] + " Plus 'Tra",
               "description": p["desc"], "brand": {"@type": "Brand", "name": "Plus 'Tra"},
               "manufacturer": {"@id": BASE + "/#org"}, "category": p["cat_name"], "url": BASE + path,
               "image": BASE + "/img/og-plustra.png"}
    extracss = '<style>.steps-ol{padding-left:1.2em;margin:10px 0 0}.steps-ol li{margin:0 0 10px;line-height:1.55}.spec{width:100%;border-collapse:collapse;background:#fff;border-radius:12px;overflow:hidden}.spec th,.spec td{padding:11px 14px;border-bottom:1px solid #eee;text-align:left;vertical-align:top;font-size:.95rem}.spec th{width:42%;color:#555;font-weight:700}</style>'
    return path, render(path=path, title=p["title"], desc=p["desc"], acc=p["acc"], main=main,
                        schema_extra=[{"@type": "WebPage", "@id": BASE + path + "#page", "url": BASE + path, "name": p["title"],
                                       "inLanguage": "id", "isPartOf": {"@type": "WebSite", "url": BASE + "/", "name": "Plus 'Tra"},
                                       "about": {"@id": BASE + path + "#product"}}, product, faq_schema(p["faq"])],
                        crumbs=crumbs, wa_text=wa_text, bandh="Butuh harga atau sampel " + p["name"] + "?",
                        bandp="Ceritakan material, luas atau volume, dan hasil akhir yang diinginkan. Tim kami membalas di jam kerja.",
                        extracss=extracss)

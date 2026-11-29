"""Menjaga halaman statis website Plus 'Tra tetap konsisten.

Halaman utama (beranda, kategori, katalog, dll.) sekarang ada di repo ini (site/...)
dan ikut tersalin ke server oleh cron, sama seperti artikel.

Dijalankan otomatis di akhir tools/build.py dan tools/produk_build.py:
  - menu Solusi dan footer di semua halaman selalu punya link Artikel
  - menu yang sedang dibuka diberi tanda (class "cur")
  - blok "Panduan terkait" di halaman kategori, produk, dan halaman lain
    diisi ulang dari artikel terbaru sesuai kategori

Bisa juga dijalankan langsung: python3 tools/situs.py
"""
import glob, html, json, os, re

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = os.path.join(ROOT, "site")
SRC = os.path.join(ROOT, "src")
E = html.escape

# halaman -> kategori artikel yang paling relevan (None = artikel terbaru apa pun)
PAGES = {
    "/": None,
    "/multi-substrate-coatings/": ["Metal & multi substrate", "Finishing kayu"],
    "/cat-furniture-kayu/": ["Finishing kayu"],
    "/cat-tahan-api/": ["Cat tahan api", "Bisnis & proyek"],
    "/cat-tembok-waterproofing/": ["Cat tembok & bangunan"],
    "/masalah-finishing/": ["Finishing kayu"],
    "/katalog/": None,
    "/kartu-warna/": ["Finishing kayu", "Plus 'Tra"],
    "/proyek/": ["Bisnis & proyek", "Plus 'Tra"],
    "/minta-sampel/": ["Plus 'Tra", "Finishing kayu"],
    "/eceran-distributor-agen/": ["Bisnis & proyek", "Plus 'Tra"],
    "/kontak/": None,
    "/export/": "skip",          # halaman berbahasa Inggris, artikel berbahasa Indonesia
}
PRODUK_KAT = {
    "polyurethane-1-komponen-water-based": ["Finishing kayu"],
    "aqua-wood-lacquer": ["Finishing kayu"],
    "acid-curing": ["Finishing kayu"],
    "parquet-maintenance-coating": ["Finishing kayu", "Cat tembok & bangunan"],
    "waterproofing": ["Cat tembok & bangunan"],
}
KAT_COLOR = {"Finishing kayu": "--org", "Cat tembok & bangunan": "--blu", "Cat tahan api": "--red",
             "Metal & multi substrate": "--grn", "Bisnis & proyek": "--ink", "Plus 'Tra": "--red"}
BULAN = "Januari Februari Maret April Mei Juni Juli Agustus September Oktober November Desember".split()

# Desain v2 "Panel uji" (30 Nov 2026). Ubah ke False lalu jalankan tools/situs.py untuk kembali ke tampilan lama.
V2 = True
V2_HEAD = ('<!--v2--><link rel="preconnect" href="https://fonts.gstatic.com/" crossorigin>'
           '<link href="https://fonts.googleapis.com/css2?family=Archivo:wdth,wght@62..125,500..900&amp;display=swap" rel="stylesheet">'
           '<link rel="stylesheet" href="/assets/v2.css?v=1"><!--/v2-->')
V2_BODY = ('<!--v2--><script src="/assets/vendor/gsap.min.js" defer></script><script src="/assets/vendor/ScrollTrigger.min.js" defer></script>'
           '<script src="/assets/vendor/lenis.min.js" defer></script><script src="/assets/v2.js?v=1" defer></script><!--/v2-->')


def v2(t):
    t = re.sub(r'<!--v2-->.*?<!--/v2-->\n?', '', t, flags=re.S)
    if not V2:
        return t
    t = t.replace('</head>', V2_HEAD + '\n</head>', 1)
    i = t.rfind('</body>')
    return t[:i] + V2_BODY + '\n' + t[i:] if i != -1 else t


ART_ITEM_ID = ('<a href="/artikel/" role="menuitem" style="--c:var(--blu)"><i></i><span><b>Artikel &amp; panduan</b>'
               '<small>Tips finishing dan cat</small></span></a>')
ART_ITEM_EN = ('<a href="/artikel/" role="menuitem" style="--c:var(--blu)"><i></i><span><b>Articles &amp; guides</b>'
               '<small>Finishing and paint tips (Indonesian)</small></span></a>')
ART_ITEM_HOME = ('<a href="/artikel/" role="menuitem" style="--c:var(--blu)"><i></i><span><b data-en="Articles &amp; guides">Artikel &amp; panduan</b>'
                 '<small data-en="Finishing and paint tips">Tips finishing dan cat</small></span></a>')


def tgl(d):
    y, m, dd = d.split("-")
    return f"{int(dd)} {BULAN[int(m) - 1]} {y}"


def articles():
    arts = [json.load(open(f)) for f in glob.glob(os.path.join(SRC, "*.json"))]
    return sorted(arts, key=lambda a: (a["date"], a["slug"]), reverse=True)


def pick(arts, kats, n=3):
    """Artikel paling relevan; kalau kurang, diisi artikel terbaru lain."""
    if not kats:
        return arts[:n], False
    hit = [a for a in arts if a["kategori"] in kats]
    if len(hit) >= n:
        return hit[:n], True
    rest = [a for a in arts if a not in hit]
    return (hit + rest)[:n], bool(hit)


def terkait_block(arts, kats, judul_kat=None):
    sel, cocok = pick(arts, kats)
    if not sel:
        return ""
    head = "Panduan terkait" if cocok else "Panduan terbaru"
    tepat = bool(kats) and any(a["kategori"] == kats[0] for a in sel)
    sub = (f"Bacaan singkat dari tim teknis seputar {E(judul_kat.lower())}." if (tepat and judul_kat)
           else "Bacaan singkat dari tim teknis Plus 'Tra untuk proyek finishing Anda.")
    cards = "".join(
        f'<a class="tk-card" href="/artikel/{a["slug"]}/" style="--c:var({KAT_COLOR.get(a["kategori"], "--red")})">'
        f'<small>{E(a["kategori"])} · {a.get("menit", 5)} menit baca</small><b>{E(a["title"])}</b>'
        f'<span>{E(a["desc"][:120].rsplit(" ", 1)[0])}…</span><em>Baca panduan →</em></a>'
        for a in sel)
    return (f'<!--terkait--><section class="sec tk" aria-labelledby="tk-h"><div class="wrap">'
            f'<div class="tk-head"><div><span class="eyebrow">Solusi &amp; artikel</span><h2 id="tk-h">{head}</h2><p>{sub}</p></div>'
            f'<a class="btn btn-ghost" href="/artikel/">Semua artikel →</a></div>'
            f'<div class="tk-grid">{cards}</div></div></section><!--/terkait-->')


def fix_menu(t, path, home=False):
    # 1. menu Solusi selalu punya Artikel & panduan
    if 'href="/artikel/" role="menuitem"' not in t:
        anchor = re.search(r'<a href="/masalah-finishing/" role="menuitem"[^>]*>.*?</a>', t, re.S)
        if anchor:
            item = ART_ITEM_HOME if home else (ART_ITEM_EN if path == "/export/" else ART_ITEM_ID)
            t = t[:anchor.end()] + item + t[anchor.end():]
    # 2. footer selalu punya Artikel
    fm = re.search(r'<footer.*?</footer>', t, re.S)
    if fm and 'href="/artikel/"' not in fm.group(0):
        f = fm.group(0)
        label = "Articles" if path == "/export/" else "Artikel"
        f2 = re.sub(r'(<a href="/proyek/">[^<]*</a><br>)', r'\1<a href="/artikel/">' + label + '</a><br>', f, count=1)
        t = t.replace(f, f2)
    # 3. tandai menu yang sedang dibuka
    if not home:
        m = re.search(r'<a href="%s" role="menuitem"[^>]*>' % re.escape(path), t)
        if m and 'aria-current' not in m.group(0):
            tag = m.group(0)
            if 'class="' in tag:
                tag2 = tag.replace('class="', 'class="cur ', 1).replace('class="cur cur"', 'class="cur"')[:-1] + ' aria-current="page">'
            else:
                tag2 = tag[:-1] + ' class="cur" aria-current="page">'
            t = t[:m.start()] + tag2 + t[m.end():]
    return t


def put_block(t, block):
    t = re.sub(r'<!--terkait-->.*?<!--/terkait-->\n?', '', t, flags=re.S)
    if not block:
        return t
    # sebelum FAQ; kalau tidak ada, sebelum band CTA penutup; kalau tidak ada, sebelum </main>
    faq = re.search(r'<section[^>]*>\s*<div class="wrap">\s*(?:<span class="eyebrow">[^<]*</span>\s*)?<h2[^>]*>(?:Pertanyaan yang sering|Frequently asked)', t)
    if faq:
        return t[:faq.start()] + block + "\n" + t[faq.start():]
    for marker in ('<section class="band"', '</main>'):
        i = t.rfind(marker)
        if i != -1:
            return t[:i] + block + "\n" + t[i:]
    return t


def fill_jalur(t, arts):
    """Beranda: tiap kartu 'Mulai dari kebutuhan Anda' menampilkan panduan terbaru kategorinya."""
    def rep(m):
        kat = html.unescape(m.group(1))
        a = next((x for x in arts if x["kategori"] == kat), None)
        inner = (f'<a class="j-art" href="/artikel/{a["slug"]}/"><small data-en="Guide (Indonesian)">Panduan</small>{E(a["title"])}</a>'
                 if a else '<a class="j-art" href="/artikel/"><small data-en="Guides">Panduan</small><span data-en="Finishing &amp; paint guides">Artikel &amp; panduan teknis</span></a>')
        return f'<!--jalur:{m.group(1)}-->{inner}<!--/jalur-->'
    return re.sub(r'<!--jalur:([^>]*?)-->.*?<!--/jalur-->', rep, t, flags=re.S)


def refresh(verbose=True):
    arts = articles()
    done = []
    for path, kats in PAGES.items():
        f = os.path.join(SITE, path.strip("/"), "index.html") if path != "/" else os.path.join(SITE, "index.html")
        if not os.path.exists(f):
            continue
        t0 = open(f, encoding="utf-8").read()
        t = fix_menu(t0, path, home=(path == "/"))
        if path == "/":
            t = fill_jalur(t, arts)
        t = v2(t)
        if path != "/" and kats != "skip":
            judul = None
            if kats:
                judul = {"/multi-substrate-coatings/": "coating multi substrate", "/cat-furniture-kayu/": "finishing kayu",
                         "/cat-tahan-api/": "cat tahan api dan proyek baja", "/cat-tembok-waterproofing/": "cat tembok dan anti bocor",
                         "/masalah-finishing/": "masalah finishing"}.get(path)
            t = put_block(t, terkait_block(arts, kats, judul))
        if t != t0:
            open(f, "w", encoding="utf-8").write(t)
            done.append(path)
    for slug, kats in PRODUK_KAT.items():
        f = os.path.join(SITE, "produk", slug, "index.html")
        if not os.path.exists(f):
            continue
        t0 = open(f, encoding="utf-8").read()
        t = v2(put_block(t0, terkait_block(arts, kats, None)))
        if t != t0:
            open(f, "w", encoding="utf-8").write(t)
            done.append(f"/produk/{slug}/")
    # artikel & LP juga ikut tampilan v2
    for f in glob.glob(os.path.join(SITE, "artikel", "**", "index.html"), recursive=True) + glob.glob(os.path.join(SITE, "lp", "*", "index.html")):
        t0 = open(f, encoding="utf-8").read(); t = v2(t0)
        if t != t0:
            open(f, "w", encoding="utf-8").write(t); done.append(f)
    if verbose:
        print(f"situs: {len(done)} halaman diperbarui")
    return done


if __name__ == "__main__":
    refresh()

#!/usr/bin/env python3
"""Bangun halaman produk -> site/produk/<slug>/index.html (dengan form sampel)."""
import os, sys
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, HERE)
from common import product_page, E
from data_produk import PRODUK
from lp import form_html, CSS as LPCSS
OUT = os.path.join(os.path.dirname(HERE), "site")
MAT = {"waterproofing": "Tembok", "parquet-maintenance-coating": "Lantai parket / lapangan"}
for p in PRODUK:
    path, h = product_page(p)
    sec = (f'<section class="sec" style="background:#fff" id="form-sampel"><div class="wrap" style="max-width:720px" '
           f'data-lp="produk-{p["slug"]}" data-produk="{E(p["name"])}">{form_html(MAT.get(p["slug"], "Kayu / furniture"), "Minta sampel / mock-up " + p["name"])}</div></section>\n')
    anchor = '<section class="sec">\n <div class="wrap narrow">\n  <span class="eyebrow">FAQ</span>'
    assert h.count(anchor) == 1
    h = h.replace(anchor, sec + anchor)
    h = h.replace('<a class="btn btn-ghost" href="/minta-sampel/">Minta sampel / mock-up</a>', '<a class="btn btn-ghost" href="#form-sampel">Minta sampel / mock-up ↓</a>')
    css = LPCSS.replace(".lp-bar{display:none}", "").replace("body{padding-bottom:72px}.wa-float{display:none}", "")
    h = h.replace("</head>", css + "\n</head>", 1).replace("</body>", '<script src="/assets/lp.js?v=1"></script>\n</body>', 1)
    d = os.path.join(OUT, path.strip("/")); os.makedirs(d, exist_ok=True)
    open(os.path.join(d, "index.html"), "w", encoding="utf-8").write(h)
print("Produk OK:", len(PRODUK))
import situs
situs.refresh()

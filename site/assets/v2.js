/* Plus 'Tra v2 — motion engine + "panel uji" (30 Nov 2026). Satu jam: ticker GSAP. Lihat DESIGN.md. */
(function () {
  "use strict";
  var doc = document.documentElement;
  var RM = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  var G = window.gsap, ST = window.ScrollTrigger;
  doc.classList.add("v2");
  if (G && ST) G.registerPlugin(ST);

  /* ---------- skip link + progress strip ---------- */
  var main = document.querySelector("main") || document.querySelector("#tentang") || document.body;
  if (main && !main.id) main.id = "isi";
  if (!document.querySelector(".skip")) {
    var sk = document.createElement("a");
    sk.className = "skip"; sk.href = "#" + (main.id || "isi");
    sk.textContent = doc.lang === "en" ? "Skip to content" : "Langsung ke isi";
    document.body.insertBefore(sk, document.body.firstChild);
  }
  var prog = document.createElement("div");
  prog.className = "v2-prog"; prog.setAttribute("aria-hidden", "true");
  document.body.appendChild(prog);

  /* ---------- intro ---------- */
  function intro() {
    var h = document.querySelector(".hero2, .hero");
    if (h) h.classList.add("intro-in");
    var items = document.querySelectorAll("[data-intro]");
    items.forEach(function (el, i) { setTimeout(function () { el.classList.add("in"); }, RM ? 0 : 260 + i * 70); });
  }

  /* ---------- smooth scroll (Lenis on GSAP ticker) ---------- */
  var lenis = null;
  if (!RM && window.Lenis && G) {
    lenis = new Lenis({ duration: 1.05, easing: function (t) { return 1 - Math.pow(1 - t, 4); }, smoothWheel: true });
    if (ST) lenis.on("scroll", ST.update);
    G.ticker.add(function (t) { lenis.raf(t * 1000); });
    G.ticker.lagSmoothing(0);
    // anchor links lewat Lenis (offset header)
    document.addEventListener("click", function (e) {
      var a = e.target.closest && e.target.closest('a[href^="#"], a[href^="/#"]');
      if (!a) return;
      var href = a.getAttribute("href"), id = href.replace(/^\/?#/, "");
      if (href.indexOf("/#") === 0 && location.pathname !== "/") return;
      var tgt = id && document.getElementById(id);
      if (!tgt) return;
      e.preventDefault();
      lenis.scrollTo(tgt, { offset: -70 });
      history.replaceState(null, "", "#" + id);
    });
  }

  /* ---------- header: menyingkir saat turun, kembali saat naik ---------- */
  var header = document.querySelector("header");
  if (G && ST) {
    ST.create({
      start: 0, end: "max",
      onUpdate: function (s) {
        G.set(prog, { scaleX: s.progress });
        if (!header) return;
        var y = s.scroll();
        var menuOpen = document.querySelector(".menu.open, .dd.open");
        header.classList.toggle("v2-hide", !menuOpen && s.direction === 1 && y > 260);
      }
    });
  }

  /* ---------- reveal "dikuas" untuk judul ---------- */
  var heads = document.querySelectorAll("main h2, section h2, .hero:not(.hero2) h1");
  heads.forEach(function (h) {
    if (h.closest(".dd-panel, .uji, footer, .panel, details")) return;
    h.setAttribute("data-brush", "");
  });
  if (RM || !("IntersectionObserver" in window)) {
    document.querySelectorAll("[data-brush]").forEach(function (h) { h.classList.add("brushed"); });
  } else {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("brushed"); io.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -12% 0px" });
    document.querySelectorAll("[data-brush]").forEach(function (h) { io.observe(h); });
  }

  /* ---------- foto "dikuas" masuk + parallax halus ---------- */
  var wipes = document.querySelectorAll("[data-wipe]");
  if (RM || !("IntersectionObserver" in window)) wipes.forEach(function (w) { w.classList.add("wiped"); });
  else {
    var iow = new IntersectionObserver(function (es) {
      es.forEach(function (en) { if (en.isIntersecting) { en.target.classList.add("wiped"); iow.unobserve(en.target); } });
    }, { rootMargin: "0px 0px -10% 0px" });
    wipes.forEach(function (w) { iow.observe(w); });
    if (G && ST) wipes.forEach(function (w) {
      var img = w.querySelector("img"); if (!img) return;
      G.fromTo(img, { yPercent: -4 }, { yPercent: 4, ease: "none", scrollTrigger: { trigger: w, start: "top bottom", end: "bottom top", scrub: true } });
    });
  }

  /* ---------- kartu proyek / jalur: masuk bertahap ---------- */
  if (G && ST && !RM) {
    document.querySelectorAll(".j-grid, .tk-grid, .cards, .rel").forEach(function (grid) {
      var kids = Array.prototype.filter.call(grid.children, function (k) { return !k.classList.contains("reveal"); });
      if (!kids.length) return;
      G.from(kids, { y: 36, opacity: 0, duration: .8, ease: "expo.out", stagger: .06,
        scrollTrigger: { trigger: grid, start: "top 85%", once: true } });
    });
  }

  /* =====================================================================
     HASIL DI LAPANGAN (hero beranda): tab + putar otomatis
     ===================================================================== */
  var sh = document.getElementById("sh");
  if (sh) showcase(sh);
  function showcase(root) {
    var slides = root.querySelectorAll(".sh-slide"), tabs = root.querySelectorAll(".sh-tab");
    var pauseBtn = document.getElementById("sh-pause");
    var cur = 0, DUR = 6, t = 0, paused = RM, hover = false, visible = true, prev = -1;
    function bar(i, p) { var b = tabs[i] && tabs[i].querySelector(".sh-bar"); if (b) b.style.transform = "scaleX(" + p + ")"; }
    function go(i, user) {
      i = (i + slides.length) % slides.length;
      if (i === cur && user) return;
      slides.forEach(function (s) { s.classList.remove("out"); });
      if (i !== cur) { slides[cur].classList.add("out"); prev = cur; }
      slides[cur].classList.remove("on");
      bar(cur, 0);
      cur = i; t = 0;
      slides[cur].classList.add("on");
      slides.forEach(function (s, k) { s.setAttribute("aria-hidden", k === cur ? "false" : "true"); });
      tabs.forEach(function (b, k) { var on = k === cur; b.classList.toggle("on", on); b.setAttribute("aria-selected", on); b.tabIndex = on ? 0 : -1; });
      if (prev > -1) { var pv = prev; setTimeout(function () { if (pv !== cur) slides[pv].classList.remove("out"); }, 1150); }
      var nx = slides[(cur + 1) % slides.length].querySelector("img"); if (nx && nx.loading === "lazy") nx.loading = "eager";
      if (user && window.gtag) gtag("event", "hero_proyek_dipilih", { proyek: (slides[cur].querySelector("b") || {}).textContent });
    }
    tabs.forEach(function (b, k) {
      b.addEventListener("click", function () { go(k, true); });
      b.addEventListener("keydown", function (e) {
        if (e.key === "ArrowRight" || e.key === "ArrowLeft") { e.preventDefault(); var n = (k + (e.key === "ArrowRight" ? 1 : -1) + tabs.length) % tabs.length; go(n, true); tabs[n].focus(); }
      });
    });
    function setPause(p) {
      paused = p; if (pauseBtn) { pauseBtn.setAttribute("aria-pressed", p); var sp = pauseBtn.querySelector("span"); var en = doc.lang === "en";
        if (sp) { sp.setAttribute("data-id", p ? "Putar" : "Jeda"); sp.setAttribute("data-en", p ? "Play" : "Pause"); sp.textContent = en ? (p ? "Play" : "Pause") : (p ? "Putar" : "Jeda"); } }
    }
    if (pauseBtn) pauseBtn.addEventListener("click", function () { setPause(!paused); });
    root.addEventListener("pointerenter", function (e) { if (e.pointerType === "mouse") hover = true; });
    root.addEventListener("pointerleave", function () { hover = false; });
    root.addEventListener("focusin", function () { hover = true; });
    root.addEventListener("focusout", function () { hover = false; });
    // geser di HP
    var sx = null, stage = root.querySelector(".sh-stage");
    stage.addEventListener("touchstart", function (e) { sx = e.touches[0].clientX; }, { passive: true });
    stage.addEventListener("touchend", function (e) { if (sx === null) return; var dx = e.changedTouches[0].clientX - sx; if (Math.abs(dx) > 40) go(cur + (dx < 0 ? 1 : -1), true); sx = null; });
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(root);
    go(0); setPause(paused);
    function step(dt) {
      if (paused || hover || !visible) return;
      t += dt; bar(cur, Math.min(1, t / DUR));
      if (t >= DUR) go(cur + 1);
    }
    if (G) G.ticker.add(function (time, dtms) { step(Math.min(dtms, 100) / 1000); });
  }

  /* =====================================================================
     PANEL UJI
     ===================================================================== */
  var board = document.getElementById("uji-cv");
  if (board) panelUji(board);

  function panelUji(cv) {
    var fig = document.getElementById("uji");
    var wrap = cv.parentNode;
    var ctx = cv.getContext("2d");
    var DPR = Math.min(window.devicePixelRatio || 1, 1.5);
    var W = 0, H = 0, R = 40;
    var raw = document.createElement("canvas"), coat = document.createElement("canvas"),
        paint = document.createElement("canvas"), comp = document.createElement("canvas"),
        stamp = document.createElement("canvas"), brush = document.createElement("canvas");
    var sub = "kayu", color = "#D11F1F", dirty = true, painted = 0, used = false;
    var last = null, lastInput = 0, auto = null, visible = true, t0 = 0;
    var NAMES = { kayu: ["Kayu", "Wood"], metal: ["Metal", "Metal"], rotan: ["Rotan", "Rattan"], beton: ["Beton", "Concrete"] };
    var ORDER = ["kayu", "metal", "rotan", "beton"];
    var SWS = Array.prototype.slice.call(document.querySelectorAll(".uji-sw"));

    function rnd(a) { // deterministik per substrat supaya tekstur stabil
      var s = a; return function () { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646; };
    }
    function size() {
      var r = wrap.getBoundingClientRect();
      var w = Math.max(200, Math.round(r.width * DPR)), h = Math.max(160, Math.round(r.height * DPR));
      if (w === W && h === H) return;
      var keep = null;
      if (W && painted) { keep = document.createElement("canvas"); keep.width = W; keep.height = H; keep.getContext("2d").drawImage(paint, 0, 0); }
      W = w; H = h;
      [cv, raw, coat, paint, comp].forEach(function (c) { c.width = W; c.height = H; });
      R = Math.round(Math.min(W, H) * 0.085);
      makeBrush(); drawRaw(); drawCoat();
      if (keep) paint.getContext("2d").drawImage(keep, 0, 0, W, H);
      dirty = true;
    }

    /* ---- tekstur prosedural ---- */
    function drawRaw() {
      var c = raw.getContext("2d"), r = rnd(ORDER.indexOf(sub) * 977 + 11), i, x, y;
      c.globalCompositeOperation = "source-over"; c.globalAlpha = 1;
      if (sub === "kayu") {
        var g = c.createLinearGradient(0, 0, W, H); g.addColorStop(0, "#d7b58c"); g.addColorStop(1, "#c39467");
        c.fillStyle = g; c.fillRect(0, 0, W, H);
        for (i = 0; i < 170; i++) {
          y = r() * H; var amp = 4 + r() * 22, f = 0.002 + r() * 0.006, ph = r() * 6.28;
          c.strokeStyle = "rgba(" + (90 + r() * 40 | 0) + "," + (55 + r() * 25 | 0) + ",30," + (0.05 + r() * 0.16) + ")";
          c.lineWidth = (0.6 + r() * 2.6) * DPR; c.beginPath();
          for (x = -10; x <= W + 10; x += 8) { var yy = y + Math.sin(x * f + ph) * amp + Math.sin(x * f * 3.1 + ph) * amp * .25; x < 0 ? c.moveTo(x, yy) : c.lineTo(x, yy); }
          c.stroke();
        }
        for (i = 0; i < 2; i++) { // mata kayu
          x = W * (0.25 + r() * 0.5); y = H * (0.2 + r() * 0.6);
          for (var k = 9; k > 0; k--) { c.strokeStyle = "rgba(95,58,28," + (0.08 + k * 0.012) + ")"; c.lineWidth = 1.4 * DPR; c.beginPath(); c.ellipse(x, y, k * 7 * DPR, k * 2.6 * DPR, 0, 0, 6.28); c.stroke(); }
        }
      } else if (sub === "metal") {
        var gm = c.createLinearGradient(0, 0, W, H); gm.addColorStop(0, "#b9bec4"); gm.addColorStop(.5, "#8d939a"); gm.addColorStop(1, "#a9aeb4");
        c.fillStyle = gm; c.fillRect(0, 0, W, H);
        for (i = 0; i < 2600; i++) { y = r() * H; x = r() * W; c.fillStyle = r() > .5 ? "rgba(255,255,255," + r() * .18 + ")" : "rgba(40,44,50," + r() * .14 + ")"; c.fillRect(x, y, 40 + r() * 220, Math.max(1, DPR * .7)); }
      } else if (sub === "rotan") {
        c.fillStyle = "#7a5a2e"; c.fillRect(0, 0, W, H);
        var s = Math.round(Math.min(W, H) / 9), b = s * .82;
        for (y = -s; y < H + s; y += s) for (x = -s; x < W + s; x += s) {
          var hor = (((x / s) | 0) + ((y / s) | 0)) % 2 === 0;
          var gx = hor ? c.createLinearGradient(0, y, 0, y + b) : c.createLinearGradient(x, 0, x + b, 0);
          gx.addColorStop(0, "#b48a52"); gx.addColorStop(.45, "#e2c48e"); gx.addColorStop(1, "#9c7440");
          c.fillStyle = gx; c.fillRect(x + (s - b) / 2, y + (s - b) / 2, b, b);
          c.strokeStyle = "rgba(90,60,25,.25)"; c.lineWidth = DPR;
          for (var q = 1; q < 4; q++) { c.beginPath(); if (hor) { c.moveTo(x + 3, y + (s - b) / 2 + b * q / 4); c.lineTo(x + s - 3, y + (s - b) / 2 + b * q / 4); } else { c.moveTo(x + (s - b) / 2 + b * q / 4, y + 3); c.lineTo(x + (s - b) / 2 + b * q / 4, y + s - 3); } c.stroke(); }
        }
      } else {
        c.fillStyle = "#aaa59c"; c.fillRect(0, 0, W, H);
        for (i = 0; i < 9000; i++) { c.fillStyle = r() > .55 ? "rgba(60,58,54," + r() * .3 + ")" : "rgba(235,232,226," + r() * .35 + ")"; var d = (r() * 2.2 + .4) * DPR; c.fillRect(r() * W, r() * H, d, d); }
        for (i = 0; i < 40; i++) { c.fillStyle = "rgba(70,66,60,.35)"; c.beginPath(); c.arc(r() * W, r() * H, (1 + r() * 3) * DPR, 0, 6.28); c.fill(); }
      }
    }
    function drawCoat() {
      var c = coat.getContext("2d");
      c.globalCompositeOperation = "source-over"; c.globalAlpha = 1;
      c.clearRect(0, 0, W, H);
      c.drawImage(raw, 0, 0);
      var teak = color === "#6B3F1D";
      c.globalAlpha = teak ? .62 : .94; c.fillStyle = color; c.fillRect(0, 0, W, H);
      c.globalAlpha = teak ? .55 : .22; c.globalCompositeOperation = "overlay"; c.drawImage(raw, 0, 0);
      c.globalCompositeOperation = "source-over"; c.globalAlpha = 1;
      var g = c.createLinearGradient(0, 0, 0, H); g.addColorStop(0, "rgba(255,255,255,.16)"); g.addColorStop(.5, "rgba(255,255,255,0)"); g.addColorStop(1, "rgba(0,0,0,.12)");
      c.fillStyle = g; c.fillRect(0, 0, W, H);
    }
    function makeBrush() {
      var d = R * 2; brush.width = brush.height = stamp.width = stamp.height = d;
      var b = brush.getContext("2d"), r = rnd(7);
      var g = b.createRadialGradient(R, R, R * .5, R, R, R);
      g.addColorStop(0, "rgba(0,0,0,1)"); g.addColorStop(.86, "rgba(0,0,0,1)"); g.addColorStop(1, "rgba(0,0,0,0)");
      b.fillStyle = g; b.fillRect(0, 0, d, d);
      b.globalCompositeOperation = "destination-out"; // bulu kuas: garis tipis kosong
      for (var i = 0; i < 34; i++) { b.fillStyle = "rgba(0,0,0," + (.1 + r() * .25) + ")"; b.fillRect(0, r() * d, d, Math.max(1, r() * 1.6 * DPR)); }
      b.globalCompositeOperation = "source-over";
    }

    /* ---- menguas ---- */
    function dab(x, y) {
      var s = stamp.getContext("2d"), sx = Math.round(x - R), sy = Math.round(y - R);
      s.globalCompositeOperation = "source-over"; s.clearRect(0, 0, R * 2, R * 2);
      s.drawImage(coat, sx, sy, R * 2, R * 2, 0, 0, R * 2, R * 2);
      s.globalCompositeOperation = "destination-in"; s.drawImage(brush, 0, 0);
      paint.getContext("2d").drawImage(stamp, sx, sy);
    }
    function strokeTo(x, y) {
      if (!last) { dab(x, y); last = { x: x, y: y }; return; }
      var dx = x - last.x, dy = y - last.y, dist = Math.hypot(dx, dy), step = R * .22, n = Math.max(1, Math.floor(dist / step));
      for (var i = 1; i <= n; i++) dab(last.x + dx * i / n, last.y + dy * i / n);
      painted += dist / W; last = { x: x, y: y }; dirty = true;
    }
    function pos(e) { var r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) * W / r.width, y: (e.clientY - r.top) * H / r.height }; }
    function userStroke(e) {
      lastInput = performance.now(); auto = null;
      if (!used) { used = true; fig.classList.add("used"); if (window.gtag) gtag("event", "panel_uji_dikuas", { permukaan: sub }); }
      var p = pos(e); strokeTo(p.x, p.y);
    }
    var down = false;
    cv.parentNode.addEventListener("pointerdown", function (e) { down = true; last = null; userStroke(e); });
    cv.parentNode.addEventListener("pointermove", function (e) {
      if (e.pointerType === "mouse" || down) userStroke(e); // mouse: menguas saat digeser; sentuh: saat diseret
    });
    ["pointerup", "pointercancel", "pointerleave"].forEach(function (ev) { cv.parentNode.addEventListener(ev, function () { down = false; last = null; }); });

    /* ---- kuas otomatis saat diam (idle) ---- */
    function newAuto() {
      var row = (painted * 1.7) % 1;
      var y0 = H * (0.18 + row * 0.64), dir = Math.random() > .5 ? 1 : -1;
      return { t: 0, dur: 1.5, y0: y0, amp: H * (.04 + Math.random() * .05), dir: dir, ph: Math.random() * 6 };
    }
    function runAuto(dt) {
      if (!auto) { auto = newAuto(); last = null; }
      auto.t += dt / auto.dur;
      var k = Math.min(1, auto.t), e = 1 - Math.pow(1 - k, 3);
      var x = auto.dir > 0 ? -R + (W + 2 * R) * e : W + R - (W + 2 * R) * e;
      var y = auto.y0 + Math.sin(e * 3.2 + auto.ph) * auto.amp;
      strokeTo(x, y);
      if (k >= 1) { auto = null; last = null; if (painted > 7.5) { cycle(); } }
    }
    function cycle() { // panel penuh: ganti permukaan + warna berikutnya, mulai dari mentah lagi
      var ni = (ORDER.indexOf(sub) + 1) % ORDER.length, cur = SWS.findIndex(function (b) { return b.classList.contains("on"); });
      setSub(ORDER[ni], true); if (SWS.length) pickColor(SWS[(cur + 1) % SWS.length], true);
    }

    /* ---- kontrol ---- */
    function setLabel() {
      var en = doc.lang === "en", rot = document.getElementById("rot"), cn = document.getElementById("uji-cn"), on = SWS.find(function (b) { return b.classList.contains("on"); });
      if (rot) rot.textContent = NAMES[sub][en ? 1 : 0];
      if (cn && on) cn.textContent = en ? on.getAttribute("data-ne") : on.getAttribute("data-n");
      fig.style.setProperty("--uc", color);
    }
    function clearPaint() { paint.getContext("2d").clearRect(0, 0, W, H); painted = 0; last = null; auto = null; dirty = true; }
    function setSub(s, quiet) {
      sub = s; document.querySelectorAll(".uji-sub").forEach(function (b) { var on = b.getAttribute("data-sub") === s; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); });
      drawRaw(); drawCoat(); clearPaint(); setLabel();
      if (!quiet) lastInput = 0; // langsung beri satu sapuan contoh
    }
    function pickColor(btn, quiet) {
      color = btn.getAttribute("data-c");
      SWS.forEach(function (b) { var on = b === btn; b.classList.toggle("on", on); b.setAttribute("aria-pressed", on); });
      drawCoat(); setLabel(); if (!quiet) { lastInput = performance.now() - 2400; }
    }
    document.querySelectorAll(".uji-sub").forEach(function (b) { b.addEventListener("click", function () { setSub(b.getAttribute("data-sub")); }); });
    SWS.forEach(function (b) { b.addEventListener("click", function () { pickColor(b); }); });
    var rs = document.getElementById("uji-reset"); if (rs) rs.addEventListener("click", function () { clearPaint(); lastInput = performance.now(); });
    document.querySelectorAll('.lang button').forEach(function (b) { b.addEventListener("click", function () { setTimeout(setLabel, 0); }); });

    /* ---- render (satu jam: ticker GSAP) ---- */
    function render(time) {
      var c = comp.getContext("2d");
      ctx.globalCompositeOperation = "source-over";
      ctx.drawImage(raw, 0, 0);
      c.globalCompositeOperation = "source-over"; c.clearRect(0, 0, W, H); c.drawImage(paint, 0, 0);
      if (!RM) { // kilap basah yang pelan bergeser = gerak saat diam
        var p = ((time * 0.06) % 1.6) - .3, x = p * W;
        var g = c.createLinearGradient(x - W * .35, 0, x + W * .35, H * .6);
        g.addColorStop(0, "rgba(255,255,255,0)"); g.addColorStop(.5, "rgba(255,255,255,.28)"); g.addColorStop(1, "rgba(255,255,255,0)");
        c.globalCompositeOperation = "source-atop"; c.fillStyle = g; c.fillRect(0, 0, W, H);
      }
      ctx.drawImage(comp, 0, 0);
      dirty = false;
    }
    function tick(time, dt) {
      if (!visible) return;
      if (!RM && performance.now() - lastInput > 2600) runAuto(Math.min(dt, 50) / 1000);
      render(time);
    }

    size(); setLabel();
    if (RM) { // versi statis: setengah panel sudah terlapis
      for (var yy = R; yy < H; yy += R * 1.2) { last = null; for (var xx = 0; xx < W * .55; xx += R * .5) strokeTo(xx, yy + Math.sin(xx / 60) * 6); }
      render(0);
    }
    if ("ResizeObserver" in window) new ResizeObserver(function () { size(); if (RM) render(0); }).observe(wrap);
    if ("IntersectionObserver" in window) new IntersectionObserver(function (es) { visible = es[0].isIntersecting; }).observe(wrap);
    if (!RM) {
      lastInput = performance.now() - 1800; // sapuan pertama muncul ~0,8 dtk setelah halaman tampil
      if (G) G.ticker.add(tick);
      else { var pt = 0; (function loop(ts) { tick(ts / 1000, ts - pt); pt = ts; requestAnimationFrame(loop); })(0); }
    }
  }

  if (document.readyState === "complete") intro(); else window.addEventListener("load", intro);
  setTimeout(intro, 1200); // jangan tunggu font/gambar terlalu lama
})();

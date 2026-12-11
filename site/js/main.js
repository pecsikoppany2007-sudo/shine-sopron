/* Shine Mongol Bistro: az oldal saját szkriptje.
   Egérrel: puha görgetés (Safarin natív), finom parallaxis a teljes képes szakaszokon.
   Érintőn: natív görgetés, egyszeri megjelenések.
   Közös: fejléc, nyitókép, mongol írás föntről lefelé, étlap-kereső és képpanel, foglaló időpontjai. */
(function () {
  'use strict';
  var K = window.KIT, $ = K.$, $$ = K.$$, html = K.html;
  var G = !!(window.gsap && window.ScrollTrigger);
  if (G) {
    gsap.registerPlugin(ScrollTrigger);
    ScrollTrigger.config({ ignoreMobileResize: true });
    K.onResize(function () { ScrollTrigger.refresh(); });
  }
  K.setLang(K.lang, false);
  if (K.renderHours) K.renderHours();

  var ua = navigator.userAgent;
  var safari = /^((?!chrome|chromium|android|crios|fxios|edg).)*safari/i.test(ua);
  var rich = K.canHover && !K.reduced;
  if (rich && !safari) K.startSmooth();
  if (K.canHover) html.classList.add('van-gyuru');
  var IO = 'IntersectionObserver' in window;
  function pad(n) { return ('0' + n).slice(-2); }

  /* ---------- fejléc: a nyitókép alatt filcszínű sáv ---------- */
  var nyito = $('.nyito');
  if (IO && nyito) {
    new IntersectionObserver(function (e) { html.classList.toggle('fej-tomor', !e[0].isIntersecting); },
      { rootMargin: '-70px 0px 0px 0px' }).observe(nyito);
  }

  /* ---------- nyitókép: a kép leülepszik, a logó előjön, a mongol köszönés föntről lefelé íródik ---------- */
  if (nyito) requestAnimationFrame(function () { requestAnimationFrame(function () { nyito.classList.add('is-kesz'); }); });

  /* ---------- megjelenések (nem mind ugyanaz: szöveg úszik, írás lefelé nyílik, fotó leülepszik) ---------- */
  var be = [];
  $$('.bemutat__szoveg > *, .kult__szoveg > div > *, .iras__szoveg > *, .szo, .fogl__fej > *, .urlap, .latog__adat > *, .latog__eler, .etlap__fej, .etk__cim').forEach(function (el) {
    el.setAttribute('data-be', ''); be.push(el);
  });
  /* testvérek kis késéssel egymás után */
  be.forEach(function (el) {
    var i = Array.prototype.indexOf.call(el.parentNode.children, el);
    if (i > 0 && i < 6) el.style.setProperty('--k', (i * 0.09).toFixed(2) + 's');
  });
  $$('.mn:not(.nyito__mn)').forEach(function (el) { el.setAttribute('data-iras', ''); be.push(el); });
  $$('.kifut').forEach(function (el) { if (el.querySelector('picture')) { el.setAttribute('data-kep-be', ''); be.push(el); } });
  if (IO) {
    var io = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting) { e.target.classList.add('is-in'); io.unobserve(e.target); } });
    }, { rootMargin: '0px 0px -10% 0px' });
    be.forEach(function (el) { io.observe(el); });
  } else be.forEach(function (el) { el.classList.add('is-in'); });

  /* ---------- parallaxis (csak egérrel) ---------- */
  if (G && rich) {
    gsap.to('.nyito__kep', { yPercent: 14, ease: 'none', scrollTrigger: { trigger: '.nyito', start: 'top top', end: 'bottom top', scrub: true } });
    gsap.to('.nyito__logo svg, .nyito__mn', { yPercent: -22, ease: 'none', scrollTrigger: { trigger: '.nyito', start: 'top top', end: 'bottom top', scrub: true } });
    ['.iras', '.fogl'].forEach(function (s) {
      if (!$(s)) return;
      gsap.fromTo(s + '__kep', { yPercent: -5.5 }, { yPercent: 5.5, ease: 'none', scrollTrigger: { trigger: s, start: 'top bottom', end: 'bottom top', scrub: true } });
    });
  }

  /* ---------- étlap: képpanel (gépen) és kis képek (telefonon) ---------- */
  var kepek = $$('.etlap__p'), etelek = $$('.etel'), most = 'bodz';
  function mutat(k) {
    if (!k || k === most) return; most = k;
    kepek.forEach(function (p) { p.classList.toggle('is-on', p.getAttribute('data-k') === k); });
  }
  var szeles = matchMedia('(min-width: 1000px)');
  etelek.forEach(function (el) {
    var k = el.getAttribute('data-kep'); if (!k) return;
    el.addEventListener('mouseenter', function () { if (szeles.matches) mutat(k); });
    el.addEventListener('focusin', function () { mutat(k); });
  });
  if (IO) {
    var io2 = new IntersectionObserver(function (es) {
      es.forEach(function (e) { if (e.isIntersecting && szeles.matches) mutat(e.target.getAttribute('data-kep')); });
    }, { rootMargin: '-46% 0px -46% 0px' });
    etelek.forEach(function (el) { if (el.getAttribute('data-kep')) io2.observe(el); });
  }
  var klon = false;
  function kisKepek() {
    if (klon || szeles.matches) return; klon = true;
    etelek.forEach(function (el) {
      var k = el.getAttribute('data-kep'), p = k && $('.etlap__p[data-k="' + k + '"]');
      if (!p) return;
      var d = document.createElement('div'); d.className = 'etel__kis'; d.setAttribute('aria-hidden', 'true');
      var c = p.cloneNode(true); c.className = ''; c.removeAttribute('data-k');
      $$('source', c).forEach(function (s) { s.setAttribute('sizes', '100vw'); });
      var im = $('img', c); if (im) { im.setAttribute('sizes', '100vw'); im.loading = 'lazy'; im.alt = ''; }
      d.appendChild(c); el.insertBefore(d, el.firstChild);
    });
  }
  kisKepek();
  if (szeles.addEventListener) szeles.addEventListener('change', kisKepek);

  /* ---------- étlap-kereső: magyarul, latin és cirill mongolul, németül, angolul ---------- */
  var ker = $('#kereso'), nincs = $('[data-nincs]'), lista = $('[data-lista]');
  function norm(s) { return String(s).toLowerCase().normalize('NFD').replace(/[̀-ͯ]/g, '').replace(/\s+/g, ' ').trim(); }
  var adat = etelek.map(function (el) {
    var n = $('.etel__nev', el);
    return { el: el, s: norm(el.getAttribute('data-s') || ''), n: n, nt: n ? n.textContent : '' };
  });
  function jelol(o, q) {
    if (!o.n) return;
    var t = o.nt, nt = norm(t), i = q ? nt.indexOf(q) : -1;
    /* a normalizált szöveg hossza egyezik az eredetivel (az ékezet csak levált), így az index jó */
    if (i < 0 || nt.length !== t.length) { o.n.textContent = t; return; }
    o.n.innerHTML = K.esc(t.slice(0, i)) + '<mark>' + K.esc(t.slice(i, i + q.length)) + '</mark>' + K.esc(t.slice(i + q.length));
  }
  function szur() {
    var q = norm(ker.value), sz = q ? q.split(' ') : [], db = 0;
    adat.forEach(function (o) {
      var ok = sz.every(function (w) { return o.s.indexOf(w) > -1; });
      o.el.classList.toggle('is-rejt', !ok); if (ok) db++;
      jelol(o, ok ? sz[0] : '');
    });
    $$('.etk').forEach(function (k) { k.classList.toggle('is-rejt', !$('.etel:not(.is-rejt)', k)); });
    if (nincs) nincs.hidden = db > 0;
    if (q && lista && lista.getBoundingClientRect().top < 0) {
      var y = window.scrollY + lista.getBoundingClientRect().top - 150;
      if (K.lenis) K.lenis.scrollTo(y, { immediate: true }); else window.scrollTo(0, y);
    }
    if (G) ScrollTrigger.refresh();
    var elso = $('.etel:not(.is-rejt)[data-kep]'); if (q && elso && szeles.matches) mutat(elso.getAttribute('data-kep'));
  }
  var tmr;
  if (ker) {
    ker.addEventListener('input', function () { clearTimeout(tmr); tmr = setTimeout(szur, 90); });
    ker.addEventListener('keydown', function (e) { if (e.key === 'Escape' && ker.value) { ker.value = ''; szur(); } });
    ker.addEventListener('search', szur);
  }

  /* ---------- asztalfoglalás: nap és időpont a valódi nyitvatartásból ---------- */
  var nap = $('#f-nap'), ido = $('#f-ido'), fo = $('#f-fo');
  var NY = K.cfg.nyitvatartas || [];
  function perc(s) { if (!s) return -1; var p = s.split(':'); return +p[0] * 60 + +p[1]; }
  function ymd(ms) { var d = new Date(ms); return d.getUTCFullYear() + '-' + pad(d.getUTCMonth() + 1) + '-' + pad(d.getUTCDate()); }
  function opt(v, t, sel) { var o = document.createElement('option'); o.value = v; o.textContent = t; if (sel) o.selected = true; ido.appendChild(o); }
  function idopontok() {
    if (!nap || !ido) return;
    var elozo = ido.value, v = nap.value;
    ido.innerHTML = '';
    if (!v) { opt('', K.t('uIdoV')); return; }
    var d = new Date(v + 'T12:00:00Z').getUTCDay(), h = NY[d] || [], b = K.bud();
    if (!h[0]) { opt('', K.t('uZarva')); return; }
    var t0 = perc(h[0]), t1 = perc(h[1]) - 60, ma = v === ymd(b.t), n = 0;
    opt('', K.t('uIdoK'));
    for (var m = t0; m <= t1; m += 30) {
      if (ma && m < b.m + 60) continue;
      var s = Math.floor(m / 60) + ':' + pad(m % 60); opt(s, s, s === elozo); n++;
    }
    if (!n) { ido.innerHTML = ''; opt('', K.t('uMaNem')); }
  }
  if (nap) {
    var b0 = K.bud(); nap.min = ymd(b0.t); nap.max = ymd(b0.t + 90 * 864e5);
    nap.addEventListener('change', idopontok); nap.addEventListener('input', idopontok);
    K.onLang(idopontok);
  }
  var sok = $('[data-sok]');
  if (fo && sok) fo.addEventListener('change', function () { sok.hidden = fo.value !== '9+'; });

  K.runIntro(function () {
    if (G) ScrollTrigger.refresh();
    window.__kitReady = true;
  });
})();

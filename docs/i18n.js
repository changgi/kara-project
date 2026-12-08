/*!
 * KO/EN bilingual switch — dictionary overlay, zero network requests. (v3)
 *
 *   <script src="i18n.js" data-theme="light" data-slot=".topbar__inner" defer></script>
 *
 * Language choice, in order:
 *   1) ?lang=ko|en
 *   2) localStorage pick of a manual toggle
 *   3) automatic: Asia/Seoul timezone or a Korean browser locale -> ko, otherwise en
 * Writes <html lang="en" data-lang="en"> so hub-nav.js follows.
 * The KO/EN control sits in the page header (data-slot) and falls back to a fixed pill.
 * Dictionary keys are Korean strings exactly as rendered; values are the English edition.
 */
(function () {
  'use strict';

  var DICT = {
"# 1) 웹사이트 미리보기": "# 1) preview the website",
"# 2) 데이터베이스 기동": "# 2) start the database",
"# 3) 문서 읽는 순서": "# 3) reading order for the documents",
"# POSTGRES_PASSWORD 지정": "# set POSTGRES_PASSWORD",
"# pgAdmin 5050 · ES 9200": "# pgAdmin 5050 · ES 9200",
"01 / FEATURES 기획만이 아니라, 제안 패키지 전체 문서·스키마·API·발표물이 한 저장소에": "01 / FEATURES<br>Not just a plan — the whole proposal package<br>Documents, schema, API and presentation in one repository",
"02 / STRUCTURE 구조와 규모": "02 / STRUCTURE<br>Structure and scale",
"03 / GET STARTED 문서부터 DB까지, 5분 안에 Claude Code로 이어서 작업할 수 있는 구조": "03 / GET STARTED<br>From documents to database in five minutes<br>Built so Claude Code can pick the work up",
"13장 발표 자료": "13-slide presentation",
"15차원": "15 dimensions",
"15차원 메타데이터": "15-dimension metadata",
"3.1": "3.1",
"5,000,000+": "5,000,000+",
"5,000,000+ (NLK 3,254,748 + 신규 2,000,000)": "5,000,000+ (NLK 3,254,748 + 2,000,000 new)",
"5분 발표 스크립트, 학술논문 초록, 다큐멘터리 시놉시스, 정부제안서 보완자료.": "A five-minute script, a paper abstract, a documentary synopsis and supplementary material for the government proposal.",
"5분 발표 원고": "Five-minute presentation script",
"6개 경로 (한/영·모바일·논문·제안)": "6 routes (KO/EN, mobile, papers, proposal)",
"6년": "6 years",
"ARCHIVE": "ARCHIVE",
"Claude 웹세션 산출물을 정리한 공개 아카이브 · 원본 저장소 changgi/kara-project · GitHub Pages(docs/)로 게시": "A public archive of Claude web-session output · source repository changgi/kara-project · published on GitHub Pages (docs/)",
"Claude 웹세션 아카이브 · 정책 포트폴리오 · 2026-12-06": "Claude web-session archive · policy portfolio · 6 Dec 2026",
"DB": "DB",
"GitHub 저장소": "GitHub repository",
"KARA Project v2.1": "KARA Project v2.1",
"KARA(Korean Archives Recovery from America)는 미국 국립문서기록관리청(NARA) 등 해외 문서고에 남아 있는 한국 관련 1차 사료를 발굴해 디지털화하고, 15차원 메타데이터로 재카탈로깅해 공개하는 사업 설계입니다. 국가서지 3,254,748쪽에 신규 200만 쪽을 더해 500만 페이지 규모를 상정합니다.": "KARA (Korean Archives Recovery from America) is a programme design that discovers and digitises Korean-related primary sources held at the U.S. National Archives (NARA) and other overseas repositories, re-catalogues them with 15-dimension metadata and makes them public. It builds on 3,254,748 pages of national bibliography and adds two million new pages to reach a projected five million.",
"OpenAPI 3.1": "OpenAPI 3.1",
"OpenAPI 명세": "OpenAPI spec",
"PPTX 13장 · 학회 포스터 1800×2800": "13 PPTX slides · conference poster 1800×2800",
"PostgreSQL 18.4 + PostGIS": "PostgreSQL 18.4 + PostGIS",
"PostgreSQL 18.4 · PostGIS 3.6 · pgAdmin 9 · Elasticsearch": "PostgreSQL 18.4 · PostGIS 3.6 · pgAdmin 9 · Elasticsearch",
"README · 문서": "README · docs",
"README · 문서 ↗": "README · docs ↗",
"README 전문": "Full README",
"ULTIMATE GUIDE·MASTER DOCUMENT·PROJECT_CONTEXT로 인수인계까지 한 번에 이어지는 문서 체계.": "ULTIMATE GUIDE, MASTER DOCUMENT and PROJECT_CONTEXT carry the work through to handover in one chain.",
"ULTIMATE GUIDE·MASTER·발표·논문·다큐·제안서 10종": "ULTIMATE GUIDE, MASTER, presentation, paper, documentary and proposal — 10 in all",
"api/": "api/",
"api/openapi.yaml": "api/openapi.yaml",
"assets/": "assets/",
"assets/presentation.pptx": "assets/presentation.pptx",
"cp .env.example .env # POSTGRES_PASSWORD 지정": "cp .env.example .env      # set POSTGRES_PASSWORD",
"database/": "database/",
"docker compose up -d": "docker compose up -d",
"docs/": "docs/",
"docs/발표스크립트_5분.md": "docs/발표스크립트_5분.md",
"docs/학술논문초록_패키지.md": "docs/학술논문초록_패키지.md",
"site/": "site/",
"terminal": "terminal",
"© 2026 송창기 · 공개 아카이브 저장소": "© 2026 Song Chang-gi · public archive repository",
"검색·메타데이터·분류·통계 API를 명세로 고정해 구현과 무관하게 계약을 유지.": "Search, metadata, classification and statistics APIs are fixed as a contract that outlives any implementation.",
"검색·분류·통계 API 계약": "Search, classification and statistics API contract",
"공간 질의·전문 검색(Elasticsearch/Mecab-ko)까지 docker compose 한 줄로.": "Spatial queries and full-text search (Elasticsearch/Mecab-ko) in a single docker compose command.",
"공개 전 전수 스캔에서 실제 API 키·토큰·개인정보는 발견되지 않았습니다. DB 비밀번호는 .env.example의 자리표시자만 남겼습니다. 이 저장소는 public이며 소스와 문서를 모두 열람할 수 있습니다.": "A full scan before publication found no real API keys, tokens or personal data. The database password is only a placeholder in .env.example. This repository is public and both the source and the documents are open to read.",
"공개 전 점검": "Pre-publication check",
"구조": "Structure",
"기능": "Features",
"내용": "Content",
"메타데이터 스키마": "metadata schema",
"문서 산출": "Documents produced",
"미국 NARA 한국 기록 500만 페이지 발굴·디지털 아카이브": "Five million pages of Korean records at the U.S. NARA — discovery and digital archive",
"미국에 잠든 한국 기록을, 500만 페이지 지식으로.": "Korean records asleep in America,<br>recovered as five million pages of knowledge.",
"바로 보는 것": "Where to look first",
"발표·학술 패키지": "Presentation & academic package",
"발표물": "Presentation material",
"버전 v1.0.0 · 최종 갱신 2026-12-06": "Version v1.0.0 · last updated 6 Dec 2026",
"변경 이력": "Change log",
"본문으로 건너뛰기": "Skip to content",
"사업 로드맵": "roadmap",
"사업 소개 웹사이트 (한국어·영어·모바일)": "Programme website (Korean, English, mobile)",
"사업 총괄 가이드": "Programme master guide",
"사이트": "Site",
"상정 페이지 규모": "projected pages",
"상태": "Status",
"설계·시연 산출물 (실서비스 코드 아님)": "Design and demonstration output (not production service code)",
"송창기": "Song Chang-gi",
"송창기 · Archive": "Song Chang-gi · Archive",
"실측 규모": "Measured scale",
"실행": "Run",
"실행 안내": "How to run",
"웹사이트 보기": "Open the site",
"웹사이트 보기 ↗": "Open the site ↗",
"웹사이트·포스터": "Website & poster",
"이 페이지는 docs/의 정적 쇼케이스입니다. 저장소를 클론한 뒤 위 03 / GET STARTED의 명령과 README.md 절차를 그대로 따르면 됩니다.": "This page is a static showcase of docs/. Clone the repository and follow the commands in 03 / GET STARTED above and the steps in README.md.",
"자료": "Material",
"저장소 · 문서": "Repository & documents",
"정적 사이트 6개 페이지와 90×140cm 인쇄용 학회 포스터, 인포그래픽.": "Six static-site pages, a 90×140cm print conference poster and an infographic.",
"주요 섹션": "Main sections",
"출처 · 고지": "Source & notice",
"출처·소장처·생산자·연대·언어·권리까지 15개 축으로 재카탈로깅하는 설계.": "Re-cataloguing across 15 axes: provenance, holding institution, creator, date, language and rights.",
"페이지": "Pages",
"포트폴리오": "Portfolio",
"학술 초록 패키지": "Academic abstract package",
"항목": "Item",
"🎤": "🎤",
"🔌": "🔌",
"🖼️": "🖼️",
"🗄️": "🗄️",
"🗺️": "🗺️",
"🧬": "🧬"
};
  var RULES = [["#\\s*프로젝트 지침·불변 수치·디자인 토큰", "g", "# project rules · fixed figures · design tokens"], ["#\\s*기획·발표·학술·다큐·제안서 10종", "g", "# 10 planning / presentation / academic / documentary / proposal docs"], ["#\\s*인수인계 문서", "g", "# handover document"], ["#\\s*정적 사이트 \\(/, /v2\\.1, /mobile, /papers\\)", "g", "# static site (/, /v2.1, /mobile, /papers)"], ["#\\s*PPTX 13장 · 포스터 · 인포그래픽", "g", "# 13 PPTX slides · poster · infographic"], ["#\\s*재생성 파이프라인", "g", "# regeneration pipeline"]];
  var TITLE_EN = "KARA Project v2.1 — 5 Million Pages of Korean Records in the U.S. NARA";
  var META_EN = {"description": "A six-year national-project portfolio to discover, digitise and re-catalogue five million pages of Korean-related records held at the U.S. NARA and other overseas repositories. OpenAPI 3.1, PostgreSQL 18.4 schema, and the planning, presentation and academic document set.", "og:title": "KARA Project v2.1 — 5 Million Pages of Korean Records in the U.S. NARA", "og:description": "A six-year national-project portfolio to discover, digitise and re-catalogue five million pages of Korean-related records held overseas. OpenAPI 3.1, PostgreSQL 18.4 schema and the full document package.", "og:locale": "en_US"};
  var SITE_CSS = "";

  var KO = /[\uac00-\ud7af]/;
  var KO_G = /[\uac00-\ud7af]/g;
  var script = document.currentScript || document.querySelector('script[src*="i18n.js"]');
  var ds = (script && script.dataset) || {};
  var theme = ds.theme || 'light';
  var slotSel = ds.slot || '';
  var LS_KEY = ds.ls || 'pickle-lang';

  var params;
  try { params = new URLSearchParams(location.search); } catch (e) { params = null; }

  function stored() {
    try {
      var v = localStorage.getItem(LS_KEY);
      return v === 'ko' || v === 'en' ? v : '';
    } catch (e) { return ''; }
  }
  function remember(l) { try { localStorage.setItem(LS_KEY, l); } catch (e) {} }

  function detect() {
    var p = params && String(params.get('lang') || '').toLowerCase();
    if (p === 'ko' || p === 'en') return { lang: p, source: 'url' };
    var s = stored();
    if (s) return { lang: s, source: 'stored' };
    try {
      var tz = (Intl.DateTimeFormat().resolvedOptions().timeZone || '');
      var nl = String(navigator.language || navigator.userLanguage || '').toLowerCase();
      if (tz === 'Asia/Seoul' || /^ko\b/.test(nl) || /^ko-/.test(nl)) return { lang: 'ko', source: 'auto' };
    } catch (e) {}
    return { lang: 'en', source: 'auto' };
  }

  var pick = detect();
  var isEN = pick.lang === 'en';

  function norm(s) { return String(s == null ? '' : s).replace(/\s+/g, ' ').trim(); }

  function lookup(s) {
    var k = norm(s);
    if (!k || !KO.test(k)) return null;
    return Object.prototype.hasOwnProperty.call(DICT, k) ? DICT[k] : null;
  }

  /* Dynamic strings (counts, dates, numbers) — an ordered rule list per site. */
  function eok(n) {
    if (!isFinite(n)) return null;
    var v, u;
    if (n >= 10000) { v = n / 10000; u = 'tn'; }
    else if (n >= 10) { v = n / 10; u = 'bn'; }
    else { v = n * 100; u = 'm'; }
    var d = v >= 100 ? 0 : 1;
    return 'KRW ' + v.toFixed(d).replace(/\.0$/, '') + u;
  }

  function ruleify(s) {
    if (!KO.test(s)) return null;
    /* the DOM may use non-breaking spaces; rules are written with plain ones */
    s = String(s).replace(/[\u00a0\u2007\u202f]/g, ' ').replace(/\s+/g, ' ').trim();
    var out = s;
    for (var i = 0; i < RULES.length; i++) {
      var r = RULES[i], fmt = r[3] || '';
      try {
        if (fmt === 'eok') {
          out = out.replace(new RegExp(r[0], r[1] || 'g'), function (m, g1) {
            var t = eok(parseFloat(String(g1).replace(/,/g, '')));
            return t == null ? m : t;
          });
        } else if (fmt === 'map') {
          /* replacement $n pulls capture n through the dictionary (station names…) */
          out = out.replace(new RegExp(r[0], r[1] || 'g'), function () {
            var caps = Array.prototype.slice.call(arguments, 1, -2);
            return String(r[2]).replace(/\$(\d)/g, function (_, d) {
              var g = caps[Number(d) - 1];
              if (g == null) return '';
              var t = lookup(g);
              return t != null ? t : g;
            });
          });
        } else {
          out = out.replace(new RegExp(r[0], r[1] || 'g'), r[2]);
        }
      } catch (e) { /* noop */ }
    }
    if (out === s) return null;
    var before = (s.match(KO_G) || []).length, after = (out.match(KO_G) || []).length;
    return !after || after <= before * 0.4 ? out : null;
  }

  var ATTRS = ['placeholder', 'aria-label', 'title', 'alt', 'aria-description'];

  function applyAttrs(root) {
    var els = root.querySelectorAll('[placeholder],[aria-label],[title],[alt],[aria-description]');
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      for (var j = 0; j < ATTRS.length; j++) {
        var a = ATTRS[j], v = el.getAttribute(a);
        if (!v || !KO.test(v)) continue;
        var t = lookup(v) || ruleify(v);
        if (t != null && t !== v) el.setAttribute(a, t);
      }
    }
  }

  /* A text node inside <pre>/<code> can hold several lines; translate line by line so the
     terminal layout and its indentation survive. */
  function applyLines(n) {
    var raw = n.nodeValue;
    if (raw.indexOf('\n') < 0) return null;
    var lines = raw.split('\n'), hit = false;
    for (var i = 0; i < lines.length; i++) {
      var m = lines[i].match(/^(\s*)([\s\S]*?)(\s*)$/);
      if (!m || !KO.test(m[2])) continue;
      var t = lookup(m[2]) || ruleify(m[2]);
      if (t != null) { lines[i] = m[1] + t + m[3]; hit = true; }
    }
    return hit ? lines.join('\n') : null;
  }

  function applyTextNodes(root) {
    var walker = document.createTreeWalker(root, NodeFilter.SHOW_TEXT, null);
    var jobs = [], n, t, r;
    while ((n = walker.nextNode())) {
      if (!n.nodeValue || !KO.test(n.nodeValue)) continue;
      var p = n.parentElement;
      if (p && p.closest('script,style,noscript')) continue;
      t = lookup(n.nodeValue);
      if (t != null) { jobs.push([n, t, 1]); continue; }
      var pl = applyLines(n);
      if (pl != null) { jobs.push([n, pl, 0]); continue; }
      r = ruleify(n.nodeValue);
      if (r != null) jobs.push([n, r, 0]);
    }
    for (var i = 0; i < jobs.length; i++) {
      var node = jobs[i][0], val;
      if (jobs[i][2]) {
        var raw = node.nodeValue;
        var lead = (raw.match(/^\s*/) || [''])[0];
        var trail = (raw.match(/\s*$/) || [''])[0];
        val = lead + jobs[i][1] + trail;
      } else {
        val = jobs[i][1];
      }
      /* writing the same text back would still queue a mutation and spin the observer */
      if (val !== node.nodeValue) node.nodeValue = val;
    }
  }

  /* Block pass: a sentence split by inline markup (<b>, <br>, <em>) is matched whole.
     Interactive or media descendants are never replaced unless the EN edition carries
     its own matching markup, so links, buttons, images and players keep working. */
  var BLOCK_SEL = 'h1,h2,h3,h4,h5,h6,p,li,td,th,summary,figcaption,dt,dd,blockquote,caption,label,div,strong,em,b,small';
  var GUARD = 'a,button,input,select,textarea,img,svg,video,iframe,audio,[role="button"],[onclick]';

  function applyBlocks(root) {
    var els = root.querySelectorAll(BLOCK_SEL);
    for (var i = 0; i < els.length; i++) {
      var el = els[i];
      if (!el.children.length) continue;
      if (!KO.test(el.textContent)) continue;
      var t = lookup(el.innerText) || lookup(el.textContent);
      if (t == null) continue;
      if (el.querySelector(GUARD) && t.indexOf('<a ') === -1 && t.indexOf('<button') === -1) continue;
      /* never throw away ids, tables, lists, lists of charts or media — the page's own
         scripts look these up after load */
      if (el.querySelector('[id],table,ul,ol,svg,canvas,pre,img,video,iframe,audio,input,select,textarea')
          && t.indexOf('id=') < 0) continue;
      /* idempotent: a translation that still holds Korean (a source filename, a hanja cell)
         must not be re-applied on every pass, or the observer would spin forever */
      if (el.getAttribute('data-ls-en') === t) continue;
      el.setAttribute('data-ls-en', t);
      el.innerHTML = t;
    }
  }

  function setMeta() {
    if (!isEN) return;
    if (TITLE_EN && document.title !== TITLE_EN) document.title = TITLE_EN;
    for (var k in META_EN) {
      if (!Object.prototype.hasOwnProperty.call(META_EN, k)) continue;
      var el = document.querySelector('meta[name="' + k + '"],meta[property="' + k + '"]');
      if (el) el.setAttribute('content', META_EN[k]);
    }
  }

  function applyAll() {
    applyBlocks(document.body);
    applyTextNodes(document.body);
    applyAttrs(document.body);
    setMeta();
    document.documentElement.lang = 'en';
    document.documentElement.setAttribute('data-lang', 'en');
  }

  /* ── KO/EN control — header slot, fixed pill as fallback ─────────────────── */
  var CSS = '' +
    '.ls{--ls-line:rgba(127,127,127,.42);--ls-hover:rgba(127,127,127,.14);--ls-on:rgba(127,127,127,.20);' +
    '--ls-ink:#0f172a;color:var(--ls-ink);' +
    'display:inline-flex;align-items:center;gap:0;flex:0 0 auto;padding:2px;border:1px solid var(--ls-line);' +
    'border-radius:999px;font:800 12px/1 ui-sans-serif,system-ui,-apple-system,"Segoe UI",Roboto,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;' +
    'letter-spacing:.04em;vertical-align:middle}' +
    '.ls[data-ink="light"]{--ls-ink:#f5f7fa;--ls-line:rgba(255,255,255,.30);--ls-hover:rgba(255,255,255,.12);--ls-on:rgba(255,255,255,.18)}' +
    '.ls a{display:inline-flex;align-items:center;justify-content:center;min-width:44px;min-height:44px;padding:0 10px;' +
    'border-radius:999px;color:var(--ls-ink);text-decoration:none;transition:background-color .18s,color .18s}' +
    '.ls a:hover{background:var(--ls-hover)}' +
    '.ls a:focus-visible{outline:2px solid currentColor;outline-offset:2px}' +
    '.ls a[aria-current="true"]{background:var(--ls-on);text-decoration:underline;text-underline-offset:3px;text-decoration-thickness:2px}' +
    '.ls-sep{width:1px;height:14px;background:var(--ls-line)}' +
    '.ls .ls-d{display:contents}' +
    '.ls .ls-m{display:none}' +
    '@media (max-width:640px){.ls .ls-d{display:none}.ls .ls-m{display:inline-flex}}' +
    '#ls-fixed{position:fixed;left:12px;bottom:calc(12px + env(safe-area-inset-bottom));z-index:2147483000;' +
    'background:rgba(18,22,30,.86);color:#f8fafc;--ls-ink:#f8fafc;--ls-line:rgba(255,255,255,.32);' +
    '--ls-hover:rgba(255,255,255,.14);--ls-on:rgba(255,255,255,.22);' +
    '-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);box-shadow:0 6px 22px rgba(0,0,0,.28)}' +
    '#ls-fixed[data-inv="1"]{background:rgba(255,255,255,.92);color:#0f172a;--ls-ink:#0f172a;' +
    '--ls-line:rgba(15,23,42,.18);--ls-hover:rgba(15,23,42,.06);--ls-on:rgba(15,23,42,.12)}' +
    '#ls-fixed{box-sizing:border-box}' +
    '@media print{.ls,#ls-fixed{display:none}}';

  function hrefFor(lang) {
    var u;
    try { u = new URL(location.href); } catch (e) { return lang === 'en' ? '?lang=en' : '?lang=ko'; }
    u.searchParams.set('lang', lang);
    return u.pathname + (u.search || '') + u.hash;
  }

  function esc(s) { return String(s).replace(/"/g, '%22').replace(/</g, '%3C'); }

  function buildSwitch() {
    if (document.getElementById('ls-fixed') || document.querySelector('.ls')) return;
    var st = document.createElement('style');
    st.textContent = CSS + SITE_CSS;
    document.head.appendChild(st);

    var box = document.createElement('div');
    box.className = 'ls';
    box.setAttribute('data-ink', ds.ink || 'dark');
    box.setAttribute('role', 'group');
    box.setAttribute('aria-label', isEN ? 'Language' : 'Language / 언어');
    box.innerHTML =
      '<span class="ls-d">' +
      '<a href="' + esc(hrefFor('ko')) + '" lang="ko" hreflang="ko" data-set-lang="ko"' + (isEN ? '' : ' aria-current="true"') + '>KO</a>' +
      '<span class="ls-sep" aria-hidden="true"></span>' +
      '<a href="' + esc(hrefFor('en')) + '" lang="en" hreflang="en" data-set-lang="en"' + (isEN ? ' aria-current="true"' : '') + '>EN</a>' +
      '</span>' +
      '<a class="ls-m" href="' + esc(hrefFor(isEN ? 'ko' : 'en')) + '" lang="' + (isEN ? 'ko' : 'en') + '"' +
      ' hreflang="' + (isEN ? 'ko' : 'en') + '" data-set-lang="' + (isEN ? 'ko' : 'en') + '"' +
      ' aria-label="' + (isEN ? 'View in Korean' : 'View in English') + '">' + (isEN ? 'KO' : 'EN') + '</a>';

    var host = null;
    if (slotSel) {
      try { host = document.querySelector(slotSel); } catch (e) { host = null; }
    }
    if (host) host.appendChild(box);
    else { box.id = 'ls-fixed'; document.body.appendChild(box); }

    box.addEventListener('click', function (ev) {
      var a = ev.target.closest ? ev.target.closest('[data-set-lang]') : null;
      if (a) remember(a.getAttribute('data-set-lang'));
    });
  }

  function start() {
    if (isEN) applyAll();
    buildSwitch();
    if (!isEN) return;
    /* run as soon as the page rewrites itself (live dashboards redraw every tick), but
       never re-enter from our own edits */
    /* Re-apply from a macrotask, never from a microtask: a page that redraws itself must be
       allowed to paint, and a cheap periodic sweep covers live dashboards that rewrite text
       between mutations. */
    var timer = null;
    function pass() {
      timer = null;
      try { applyAll(); } catch (e) { /* noop */ }
    }
    function schedule() { if (!timer) timer = setTimeout(pass, 24); }
    var obs = new MutationObserver(schedule);
    obs.observe(document.body, { childList: true, subtree: true, characterData: true });
    var sweeps = 0;
    var sweep = setInterval(function () {
      pass();
      if (++sweeps > 24) clearInterval(sweep);   /* ~10 s of cover for live redraws */
    }, 400);
  }

  function boot() {
    var delay = Number(ds.delay || 0);
    if (ds.when === 'load') setTimeout(start, delay || 150);
    else start();
  }
  if (document.readyState === 'complete') boot();
  else if (ds.when === 'load') window.addEventListener('load', boot);
  else if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', boot);
  else boot();

  window.__lsPick = pick;
})();

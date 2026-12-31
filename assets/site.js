/* The shell around the Markdown pages: menu, parts of a topic, questions, progress and search.
   Docsify turns each Markdown file into HTML; everything else is here. */
(function () {
  'use strict';
  var NAV = window.NAV, $ = function (id) { return document.getElementById(id); };
  var esc = function (s) { return String(s).replace(/[&<>"]/g, function (c) { return { '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]; }); };
  function load(k, d) { try { return JSON.parse(localStorage.getItem('np:' + k)) || d; } catch (e) { return d; } }
  function save(k, v) { try { localStorage.setItem('np:' + k, JSON.stringify(v)); } catch (e) { /* private window: progress lasts for this visit only */ } }
  var done = load('done', {});

  /* ---- Old addresses ---- */
  var MOVED = {"/beginner/unit-03/03-programming-in-c":"/paper-2/unit-03/03-programming-in-c","/beginner/unit-03/05-programming-in-c":"/paper-2/unit-03/05-programming-in-cpp","/paper-2/unit-01/03-counting-induction-probability":"/paper-2/unit-01/03-counting-and-induction","/paper-2/unit-01/04-group-theory":"/paper-2/unit-01/05-group-theory","/paper-2/unit-01/05-graph-theory":"/paper-2/unit-01/06-graph-theory","/paper-2/unit-01/06-boolean-algebra":"/paper-2/unit-01/07-boolean-algebra","/paper-2/unit-01/07-optimization":"/paper-2/unit-01/08-optimization","/paper-2/unit-02/01-digital-logic":"/paper-2/unit-02/01-logic-gates-and-boolean-algebra","/paper-2/unit-02/02-data-representation-arithmetic":"/paper-2/unit-02/04-data-representation","/paper-2/unit-02/03-basic-computer-and-control":"/paper-2/unit-02/05-register-transfer-and-microoperations","/paper-2/unit-02/04-cpu-pipeline-vector":"/paper-2/unit-02/08-central-processing-unit","/paper-2/unit-02/05-io-memory-multiprocessors":"/paper-2/unit-02/10-input-output-organization","/paper-2/unit-03/01-language-design-and-types":"/paper-2/unit-03/01-language-design-and-translation","/paper-2/unit-03/02-programming-in-c":"/paper-2/unit-03/03-programming-in-c","/paper-2/unit-03/03-oop-cpp-web":"/paper-2/unit-03/04-object-oriented-programming","/paper-2/unit-03/04-graphics-basics-and-2d":"/paper-2/unit-03/07-graphics-basics","/paper-2/unit-03/05-graphics-3d":"/paper-2/unit-03/09-3-d-graphics","/paper-2/unit-04/01-concepts-and-data-modelling":"/paper-2/unit-04/01-database-concepts-and-architecture","/paper-2/unit-04/02-sql":"/paper-2/unit-04/03-sql","/paper-2/unit-04/03-normalisation":"/paper-2/unit-04/04-normalisation","/paper-2/unit-04/04-query-processing-indexing":"/paper-2/unit-04/06-query-processing-and-optimization","/paper-2/unit-04/05-transactions-recovery-security":"/paper-2/unit-04/05-transactions-and-concurrency","/paper-2/unit-04/06-enhanced-data-models":"/paper-2/unit-04/07-enhanced-data-models","/paper-2/unit-04/07-warehousing-mining-bigdata-nosql":"/paper-2/unit-04/08-data-warehousing-and-mining","/paper-2/unit-05/01-system-software-and-os-basics":"/paper-2/unit-05/01-system-software","/paper-2/unit-05/02-processes-threads-synchronisation":"/paper-2/unit-05/03-process-management","/paper-2/unit-05/03-cpu-scheduling-and-deadlocks":"/paper-2/unit-05/05-cpu-scheduling","/paper-2/unit-05/04-memory-management":"/paper-2/unit-05/07-memory-management","/paper-2/unit-05/05-storage-files-io":"/paper-2/unit-05/08-storage-and-files","/paper-2/unit-05/06-security-vm-linux-windows-distributed":"/paper-2/unit-05/09-security-and-virtual-machines","/paper-2/unit-06/01-process-models":"/paper-2/unit-06/01-software-process-models","/paper-2/unit-06/02-requirements-and-design":"/paper-2/unit-06/02-requirements","/paper-2/unit-06/03-quality-risk-estimation":"/paper-2/unit-06/04-software-quality","/paper-2/unit-06/04-testing-and-configuration":"/paper-2/unit-06/06-testing","/paper-2/unit-07/01-linear-structures":"/paper-2/unit-07/01-arrays-stacks-queues-linked-lists","/paper-2/unit-07/02-trees-and-heaps":"/paper-2/unit-07/02-trees","/paper-2/unit-07/03-hashing-searching-sorting":"/paper-2/unit-07/03-graphs-and-hashing","/paper-2/unit-07/04-analysis-and-recurrences":"/paper-2/unit-07/04-performance-analysis","/paper-2/unit-07/05-design-techniques":"/paper-2/unit-07/06-design-techniques","/paper-2/unit-07/06-graph-algorithms":"/paper-2/unit-07/03-graphs-and-hashing","/paper-2/unit-07/07-lower-bounds-and-complexity":"/paper-2/unit-07/08-complexity-theory","/paper-2/unit-07/08-selected-and-advanced-topics":"/paper-2/unit-07/09-advanced-algorithms","/paper-2/unit-08/01-regular-languages":"/paper-2/unit-08/01-theory-of-computation-basics","/paper-2/unit-08/02-context-free-languages":"/paper-2/unit-08/03-context-free-languages","/paper-2/unit-08/03-turing-machines-and-undecidability":"/paper-2/unit-08/04-turing-machines","/paper-2/unit-08/04-syntax-analysis":"/paper-2/unit-08/06-lexical-and-syntax-analysis","/paper-2/unit-08/05-semantics-runtime-code":"/paper-2/unit-08/07-semantic-analysis","/paper-2/unit-09/02-networks-and-models":"/paper-2/unit-09/02-networks-and-topologies","/paper-2/unit-09/03-data-link-and-lans":"/paper-2/unit-09/04-functions-of-the-layers","/paper-2/unit-09/04-network-and-transport":"/paper-2/unit-09/05-protocols-and-addressing","/paper-2/unit-09/05-www-and-security":"/paper-2/unit-09/05-protocols-and-addressing","/paper-2/unit-09/06-mobile-cloud-iot":"/paper-2/unit-09/07-mobile-technology","/paper-2/unit-10/01-search-and-games":"/paper-2/unit-10/01-approaches-to-ai","/paper-2/unit-10/02-knowledge-and-uncertainty":"/paper-2/unit-10/03-knowledge-representation","/paper-2/unit-10/03-planning-nlp-agents":"/paper-2/unit-10/04-planning","/paper-2/unit-10/04-fuzzy-and-genetic":"/paper-2/unit-10/07-fuzzy-sets","/paper-2/unit-10/05-neural-networks":"/paper-2/unit-10/09-artificial-neural-networks","/practice/most-asked/01-sets-and-relations":"/paper-2/unit-01/02-sets-and-relations?id=practice","/practice/most-asked/02-data-representation":"/paper-2/unit-02/04-data-representation?id=practice","/practice/most-asked/01-mathematical-logic":"/paper-2/unit-01/01-mathematical-logic?id=practice","/practice/most-asked/06-testing":"/paper-2/unit-06/06-testing?id=practice","/practice/most-asked/09-network-models":"/paper-2/unit-09/03-network-models?id=practice","/practice/most-asked/05-process-management":"/paper-2/unit-05/03-process-management?id=practice","/practice/most-asked/05-memory-management":"/paper-2/unit-05/07-memory-management?id=practice","/practice/most-asked/06-software-design":"/paper-2/unit-06/03-software-design?id=practice","/practice/most-asked/09-functions-of-the-layers":"/paper-2/unit-09/04-functions-of-the-layers?id=practice","/practice/most-asked/10-artificial-neural-networks":"/paper-2/unit-10/09-artificial-neural-networks?id=practice","/practice/most-asked/04-data-modelling":"/paper-2/unit-04/02-data-modelling?id=practice","/practice/most-asked/08-lexical-and-syntax-analysis":"/paper-2/unit-08/06-lexical-and-syntax-analysis?id=practice","/practice/most-asked/08-turing-machines":"/paper-2/unit-08/04-turing-machines?id=practice","/practice/most-asked/06-software-process-models":"/paper-2/unit-06/01-software-process-models?id=practice","/practice/most-asked/05-storage-and-files":"/paper-2/unit-05/08-storage-and-files?id=practice","/practice/most-asked/04-sql":"/paper-2/unit-04/03-sql?id=practice","/practice/most-asked/01-counting-and-induction":"/paper-2/unit-01/03-counting-and-induction?id=practice","/practice/most-asked/02-memory-hierarchy":"/paper-2/unit-02/11-memory-hierarchy?id=practice","/practice/most-asked/08-context-free-languages":"/paper-2/unit-08/03-context-free-languages?id=practice","/practice/most-asked/09-network-security":"/paper-2/unit-09/06-network-security?id=practice","/practice/most-asked/03-programming-in-c":"/paper-2/unit-03/03-programming-in-c?id=practice","/practice/most-asked/07-graph-algorithms":"/paper-2/unit-07/07-graph-algorithms?id=practice","/practice/most-asked/10-problem-solving-and-search":"/paper-2/unit-10/02-problem-solving-and-search?id=practice","/practice/most-asked/08-regular-languages":"/paper-2/unit-08/02-regular-languages?id=practice","/practice/most-asked/10-knowledge-representation":"/paper-2/unit-10/03-knowledge-representation?id=practice","/practice/most-asked/04-normalisation":"/paper-2/unit-04/04-normalisation?id=practice","/practice/most-asked/09-protocols-and-addressing":"/paper-2/unit-09/05-protocols-and-addressing?id=practice","/practice/most-asked/07-trees":"/paper-2/unit-07/02-trees?id=practice","/beginner/README":"/paper-2/README","/practice/README":"/mock-tests/README","/practice/paper-2-newer-topics":"/paper-2/README","/syllabus/detailed-notes":"/syllabus/README","/math-tricks/01-squares":"/paper-1/unit-05/04-squares","/previous-papers/sessions/december-2016-paper-2":"/previous-papers/2016?id=december-2016-paper-2","/previous-papers/sessions/december-2016-paper-3":"/previous-papers/2016?id=december-2016-paper-3","/previous-papers/sessions/november-2017-paper-2":"/previous-papers/2017?id=november-2017-paper-2","/previous-papers/sessions/july-2018-paper-2":"/previous-papers/2018?id=july-2018-paper-2","/previous-papers/sessions/december-2018":"/previous-papers/2018?id=december-2018","/previous-papers/sessions/june-2019":"/previous-papers/2019?id=june-2019","/previous-papers/sessions/december-2019":"/previous-papers/2019?id=december-2019","/previous-papers/sessions/november-2020":"/previous-papers/2020?id=november-2020","/previous-papers/sessions/november-2021":"/previous-papers/2021?id=november-2021","/previous-papers/sessions/september-2022":"/previous-papers/2022?id=september-2022","/previous-papers/sessions/december-2022-shift-i":"/previous-papers/2022?id=december-2022-shift-i","/previous-papers/sessions/december-2022-shift-ii":"/previous-papers/2022?id=december-2022-shift-ii","/previous-papers/sessions/june-2023":"/previous-papers/2023?id=june-2023","/previous-papers/sessions/december-2023":"/previous-papers/2023?id=december-2023","/previous-papers/sessions/june-2024-re-exam-august":"/previous-papers/2024?id=june-2024-re-exam-august","/previous-papers/sessions/december-2024":"/previous-papers/2024?id=december-2024","/previous-papers/sessions/june-2025":"/previous-papers/2025?id=june-2025","/previous-papers/sessions/december-2025-held-january-2026":"/previous-papers/2025?id=december-2025-held-january-2026","/previous-papers/sessions/june-2026":"/previous-papers/2026?id=june-2026","/previous-papers/questions-by-lesson":"/previous-papers/README"};
  function moved() {
    var m = location.hash.match(/^#([^?]*)(\?.*)?$/); if (!m) return false;
    var p = decodeURI(m[1]).replace(/\.md$/, ''), to = MOVED[p] || MOVED[p.replace(/\/$/, '/README')], x;
    if (!to && (x = p.match(/^\/practice\/units\/paper-(\d)-unit-(\d+)$/) || p.match(/^\/beginner\/()unit-(\d+)$/))) to = NAV.papers[(x[1] || 2) - 1].units[x[2] - 1].p;
    if (!to && /^\/beginner\/unit-\d+\//.test(p)) to = p.replace('/beginner/', '/paper-2/');
    if (!to) return false;
    location.replace('#' + to + (to.indexOf('?') < 0 && m[2] || ''));
    return true;
  }
  moved();

  /* ---- Lists made from the menu ---- */
  var topics = [], at = {}, sectionOf = {};
  NAV.papers.forEach(function (p, pi) {
    sectionOf[p.p] = pi;
    p.units.forEach(function (u) {
      sectionOf[u.p] = pi; at[u.p] = { unit: u, paper: p };
      u.topics.forEach(function (t) { sectionOf[t[1]] = pi; at[t[1]] = { unit: u, paper: p, i: topics.length }; topics.push(t); });
    });
  });
  NAV.sections.forEach(function (s, i) { s.g.forEach(function (g) { g[1].forEach(function (x) { sectionOf[x[1]] = i + 2; }); }); });
  function norm(p) { p = decodeURI(p || '/').replace(/\.md$/, ''); return p !== '/' && /\/$/.test(p) ? p + 'README' : p; }

  /* ---- Top bar and side menu ---- */
  function mainLinks(cur) {
    return NAV.papers.map(function (p, i) { return [p.t, p.p, i]; }).concat(NAV.sections.map(function (s, i) { return [s.t, s.g[0][1][0][1], i + 2]; }))
      .map(function (x) { return '<a href="#' + x[1] + '"' + (x[2] === cur ? ' class="on" aria-current="true"' : '') + '>' + x[0] + '</a>'; }).join('');
  }
  function dot(path) { return '<span class="dot' + (done[path] ? ' full' : '') + '" title="' + (done[path] ? 'Done' : 'Not done yet') + '"></span>'; }
  function link(path, cur, inner) { return '<a href="#' + path + '"' + (path === cur ? ' class="on" aria-current="page"' : '') + '>' + inner + '</a>'; }
  function drawMenu(path) {
    var s = sectionOf[path];
    var h = '<nav class="main" aria-label="Sections">' + mainLinks(s) + '</nav><button type="button" class="look">Design</button>';
    $('tabs').innerHTML = mainLinks(s);
    if (s < 2) {
      var here = at[path] && at[path].unit;
      h += '<h2>' + NAV.papers[s].t + '</h2><ul>' + NAV.papers[s].units.map(function (u) {
        var c = u.topics.filter(function (t) { return done[t[1]]; }).length;
        return '<li class="unit">' + link(u.p, path, '<span class="no">' + u.n + '</span><span>' + esc(u.t) + '</span><span class="of">' + (c ? c + '/' : '') + u.topics.length + '</span>') +
          (u === here ? '<ul>' + u.topics.map(function (t) { return '<li>' + link(t[1], path, dot(t[1]) + '<span>' + esc(t[0]) + '</span>') + '</li>'; }).join('') + '</ul>' : '') + '</li>';
      }).join('') + '</ul>';
    } else if (s !== undefined) {
      var sec = NAV.sections[s - 2];
      h += '<h2>' + sec.t + '</h2>' + sec.g.map(function (g) { return (g[0] ? '<h3>' + g[0] + '</h3>' : '') + '<ul>' + g[1].map(function (x) { return '<li>' + link(x[1], path, esc(x[0])) + '</li>'; }).join('') + '</ul>'; }).join('');
    }
    var rail = $('rail'), top = rail.scrollTop; rail.innerHTML = h; rail.scrollTop = top;
    var on = rail.querySelector('ul a.on');
    if (on && rail.scrollHeight > rail.clientHeight) { var r = on.getBoundingClientRect(), b = rail.getBoundingClientRect(); if (r.top < b.top + 40 || r.bottom > b.bottom - 40) rail.scrollTop += r.top - b.top - b.height / 3; }
    document.body.classList.toggle('bare', s === undefined);
  }
  function drawer(open) {
    document.body.classList.toggle('open', open); document.body.classList.toggle('locked', open);
    $('menu').setAttribute('aria-expanded', open); if (open) { var a = $('rail').querySelector('a'); if (a) a.focus(); }
  }
  $('menu').onclick = function () { drawer(!document.body.classList.contains('open')); };
  $('shade').onclick = function () { drawer(false); };
  $('rail').addEventListener('click', function (e) { if (e.target.closest('a')) drawer(false); });
  $('skip').onclick = function (e) { e.preventDefault(); var h = document.querySelector('.markdown-section h1'); if (h) { h.tabIndex = -1; h.focus(); } };

  /* ---- The answer sheet: a bubble for each topic ---- */
  function sheet(p) {
    var c = 0, n = 0;
    var rows = p.units.map(function (u) {
      return '<div class="row"><span class="no">' + u.n + '</span><a href="#' + u.p + '">' + esc(u.t) + '</a><span class="bubs">' + u.topics.map(function (t, i) {
        n++; if (done[t[1]]) c++;
        return '<a class="bub' + (done[t[1]] ? ' full' : '') + '" href="#' + t[1] + '" title="' + esc(t[0]) + '" aria-label="' + esc(t[0]) + (done[t[1]] ? ', done' : '') + '">' + (i + 1) + '</a>';
      }).join('') + '</span></div>';
    }).join('');
    return '<p>' + c + ' of ' + n + ' topics done</p><div class="rows">' + rows + '</div>';
  }
  function home(art) {
    var last = load('last', ''), t = at[last] && topics[at[last].i], c = Object.keys(done).length;
    var first = NAV.papers[1].units[0].topics[0];
    art.innerHTML = '<div class="hero"><div><h1>One page for every UGC NET topic</h1><p>Each page starts with the basics from zero, then has the lesson, practice questions with answers and, in Paper 2, exam notes and past papers. Finish a topic and its bubble fills in.</p></div>' +
      '<a class="btn solid" href="#' + (t ? t[1] : first[1]) + '">' + (t ? 'Continue: ' + esc(t[0]) : 'Start with ' + esc(first[0])) + '</a></div>' +
      [1, 0].map(function (i) { return '<section class="sheet"><h2>' + ['Paper 1: Teaching and Research Aptitude', 'Paper 2: Computer Science and Applications'][i] + '</h2>' + sheet(NAV.papers[i]) + '</section>'; }).join('') +
      '<h2>When you are ready to test yourself</h2><ul class="links"><li><a href="#/examples">Worked examples</a><span>Sets of 20 with hidden working, from Boolean algebra to subnets</span></li><li><a href="#/questions/README">Questions by unit</a><span>Every practice question, topic by topic</span></li><li><a href="#/mock-tests/README">Tests</a><span>20 unit tests and 3 mock tests</span></li><li><a href="#/previous-papers/README">Past papers by year</a><span>2016 to 2026, with a practice paper for each session</span></li><li><a href="#/previous-papers/most-asked-topics">Most asked topics</a><span>Counted in 19 Paper 2 papers</span></li><li><a href="#/revision/formula-sheet">Formula sheet</a><span>Every formula in one place</span></li><li><a href="#/study-plan">Study plan</a><span>90 days, or 30 days for revision</span></li></ul>';
  }

  /* ---- Parts of a page, shown one at a time ---- */
  var PARTS = ['Basics', 'Learn', 'Examples', 'Exam notes', 'Practice', 'Past papers', 'Topics', 'Revision notes', 'Unit test'];
  var YEAR = /^\/previous-papers\/\d{4}$/, UNITQ = /^\/questions\/paper-/;   // a year shows one session at a time; a question page has one set for each topic
  function inPath(path, id) { return '#' + path + '?id=' + id; }
  function hashId() { var m = location.hash.match(/[?&]id=([^&]*)/); return m ? decodeURIComponent(m[1]) : ''; }
  function makeParts(art, path) {
    var hs = [].filter.call(art.children, function (e) { return e.tagName === 'H2' && (YEAR.test(path) || PARTS.indexOf(e.textContent.trim()) >= 0); });
    document.body.classList.toggle('parted', hs.length > 1);
    if (hs.length < 2) return;
    var bar = document.createElement('nav'); bar.className = 'parts'; bar.setAttribute('aria-label', 'Parts of this page');
    art.insertBefore(bar, hs[0]);
    hs.forEach(function (h, i) {
      var s = document.createElement('section'); s.className = 'part'; art.insertBefore(s, h);
      while (h && h !== hs[i + 1]) { var nx = h.nextSibling; s.appendChild(h); h = nx; }
      var a = document.createElement('a'); a.href = inPath(path, hs[i].id); a.textContent = hs[i].textContent.trim(); a.dataset.id = hs[i].id; bar.appendChild(a);
    });
  }
  function showPart(path) {
    var art = document.querySelector('.markdown-section'); if (!art) return;
    var parts = [].slice.call(art.querySelectorAll('.part')), id = hashId(), el = id && $(id);
    var part = el && el.closest('.part') || parts[0];
    parts.forEach(function (p) { p.hidden = p !== part; });
    art.querySelectorAll('.parts a').forEach(function (a) {
      var on = !!part && a.dataset.id === part.querySelector('h2').id; a.classList.toggle('on', on);
      if (on) a.setAttribute('aria-current', 'true'); else a.removeAttribute('aria-current');
    });
    toc(part || art, path); diagrams(part || art);
  }
  function toc(box, path) {
    document.querySelectorAll('.toc-m').forEach(function (e) { e.remove(); });
    var hs = [].filter.call(box.querySelectorAll(box.classList.contains('part') ? 'h3' : 'h2'), function (h) { return h.id && !h.closest('details'); });
    var html = hs.length > 2 ? hs.map(function (h) { return '<a href="' + inPath(path, h.id) + '">' + esc(h.textContent) + '</a>'; }).join('') : '';
    $('toc').innerHTML = html && '<h2>On this page</h2>' + html;
    if (!html || document.body.classList.contains('bare')) return;
    var d = document.createElement('details'); d.className = 'toc-m'; d.innerHTML = '<summary>On this page: ' + hs.length + ' headings</summary>' + html;
    d.onclick = function (e) { if (e.target.tagName === 'A') d.open = false; };
    var at0 = box.classList.contains('part') ? box.children[1] : hs[0]; while (at0.parentNode !== box) at0 = at0.parentNode;   // on question pages a heading sits inside its set
    box.insertBefore(d, at0);
  }
  var tick; window.addEventListener('scroll', function () {
    if (tick) return; tick = requestAnimationFrame(function () {
      tick = 0; var links = $('toc').querySelectorAll('a'), on = null;
      links.forEach(function (a) { var h = $(decodeURIComponent(a.hash.split('id=')[1])); if (h && h.getBoundingClientRect().top < 150) on = a; });
      links.forEach(function (a) { a.classList.toggle('on', a === on); });
    });
  }, { passive: true });

  /* Docsify measures a heading before the parts are made, so this file does all the scrolling. */
  var go = window.scrollTo.bind(window); window.scrollTo = function () {};
  /* A clicked link without a heading starts at the top; Back keeps the browser's own place.
     Docsify's auto2top must stay off: it runs after land() and would undo it. */
  var clicked = false;
  document.addEventListener('click', function (e) { var a = e.target.closest('a[href]'); if (a && a.hash && !a.target) clicked = true; }, true);
  function land() {
    var id = hashId(), el = id && $(id), top = clicked && !id; clicked = false;
    if (top) go(0, 0);
    if (!el) return;
    if (el.parentNode.classList.contains('part') && el.tagName === 'H2') {
      var bar = document.querySelector('.parts'), y = el.parentNode.getBoundingClientRect().top + window.pageYOffset - 56 - bar.offsetHeight - 24;
      if (window.pageYOffset > y) go(0, y);
    } else go(0, el.getBoundingClientRect().top + window.pageYOffset - (document.querySelector('.parts') ? 124 : 76));
  }

  /* ---- Diagrams: the library is large, so it loads only when a part has one ---- */
  var ready;
  function paintDiagrams() {
    var s = getComputedStyle(document.documentElement), v = function (n, d) { return s.getPropertyValue('--' + n).trim() || d; }, rose = v('rose'), ink = v('ink'), paper = v('paper'), night = window.DESIGN === 'night';
    var t = { pie1: '#e8a3c0', pie2: '#a9b4e0', pie3: '#f3d9a4', pie4: '#a8d5c2', pieOpacity: '1', pieSectionTextColor: '#1c2552', xyChart: { backgroundColor: 'transparent', plotColorPalette: rose }, primaryColor: v('tint'), primaryBorderColor: rose, primaryTextColor: ink, lineColor: ink, secondaryColor: v('mist', '#eef0fa'), tertiaryColor: paper, edgeLabelBackground: paper, fontSize: '16px' };
    if (night) {
      t.darkMode = true; t.background = paper; t.noteBkgColor = '#4a4322'; t.noteTextColor = ink; t.noteBorderColor = '#8c7f40';
      ['x', 'y'].forEach(function (a) { ['Label', 'Title', 'Tick', 'Line'].forEach(function (k) { t.xyChart[a + 'Axis' + k + 'Color'] = ink; }); });
    }
    mermaid.initialize({ startOnLoad: false, theme: 'base', flowchart: { rankSpacing: 30, nodeSpacing: 26, padding: 11 }, fontFamily: '"Playbook Sans", "Playbook Symbols", system-ui, sans-serif', themeVariables: t });
  }
  function diagrams(box, stay) {
    var nodes = box.querySelectorAll('.mermaid:not([data-processed])'); if (!nodes.length) return;
    ready = ready || new Promise(function (ok, no) {
      var s = document.createElement('script'); s.src = 'assets/mermaid.min.js'; s.onerror = no;
      s.onload = function () {
        paintDiagrams();
        ok();
      };
      document.head.appendChild(s);
    });
    var still = true, stop = function () { still = false; };
    ['wheel', 'touchmove', 'keydown', 'pointerdown'].forEach(function (e) { window.addEventListener(e, stop, { once: true, passive: true }); });
    var natural = function (n) { var v = n.querySelector('svg'); return v ? v.viewBox.baseVal.width : 0; };
    Promise.all([ready, document.fonts ? document.fonts.ready : 0]).then(function () {
      nodes = [].slice.call(nodes).filter(function (n) { return !n.hasAttribute('data-processed'); });
      nodes.forEach(function (n) { n.dataset.src = n.textContent; });
      return nodes.length && mermaid.run({ nodes: nodes });
    }).then(function () {
      // A flow chart that is wider than the screen is drawn again in the other direction; the narrower one stays.
      var wide = [].filter.call(nodes, function (n) { return /^\s*flowchart (TD|TB|LR)/.test(n.dataset.src || '') && natural(n) * .78 > n.clientWidth; });
      wide.forEach(function (n) {
        n.oldSvg = n.innerHTML; n.oldWidth = natural(n); n.removeAttribute('data-processed');
        n.textContent = n.dataset.src.replace(/flowchart (TD|TB|LR)/, function (m, d) { return 'flowchart ' + (d === 'LR' ? 'TD' : 'LR'); });
      });
      return wide.length && mermaid.run({ nodes: wide }).then(function () {
        wide.forEach(function (n) { if (natural(n) > n.oldWidth * .92) n.innerHTML = n.oldSvg; });
      });
    }).then(function () {
      // Keep the words in a wide diagram readable on a phone: let it scroll sideways instead of shrinking.
      [].forEach.call(nodes, function (n) { var v = n.querySelector('svg'), w = natural(n); if (w && w * .78 > n.clientWidth * 1.13) v.style.minWidth = Math.round(w * .78) + 'px'; });
      [].forEach.call(nodes, function (n) { n.style.minHeight = ''; });
      if (still && !stay) land();
    }).catch(function (e) { if ([].some.call(nodes, function (n) { return n.isConnected; })) throw e; });   // the reader moved on before the drawing was ready
  }

  /* ---- Designs: the looks a reader can choose (assets/designs.css) ---- */
  var DESIGNS = [['sheet', 'Answer sheet', 'The first design: pink print and blue pen'], ['docs', 'Clean docs', 'White and blue, clear lines, rounded boxes'], ['material', 'Colour bar', 'A strong blue bar on top, light headings'], ['book', 'Reading book', 'Cream paper and book letters for long reading'], ['cards', 'Cards', 'Soft grey and green, each part in its own box'], ['night', 'Night', 'Dark background for study in the evening']];
  var pick = $('designs');
  function setDesign(d) {
    var y = window.pageYOffset; window.DESIGN = d; save('design', d);
    if (d === 'sheet') delete document.documentElement.dataset.design; else document.documentElement.dataset.design = d;
    [].forEach.call(pick.querySelectorAll('.pick'), function (b) { b.setAttribute('aria-pressed', b.dataset.pick === d); });
    if (window.mermaid) {
      paintDiagrams();
      document.querySelectorAll('.mermaid[data-processed]').forEach(function (n) { if (!n.dataset.src) return; n.style.minHeight = n.offsetHeight + 'px'; n.removeAttribute('data-processed'); n.textContent = n.dataset.src; });
      var p = [].filter.call(document.querySelectorAll('.part'), function (x) { return !x.hidden; })[0] || document.querySelector('.markdown-section');
      if (p) diagrams(p, true);
    }
    go(0, y);
  }
  pick.innerHTML = '<header><h2 id="designs-h">Choose a design</h2><button type="button" class="shut">Close</button></header><p>The page changes at once. This browser remembers your choice.</p>' + DESIGNS.map(function (d) {
    return '<button type="button" class="pick" data-pick="' + d[0] + '" aria-pressed="' + (d[0] === window.DESIGN) + '"><span class="mini" data-design="' + d[0] + '" aria-hidden="true"><i></i><i></i><i></i><i></i><i></i><i></i></span><span><b>' + d[1] + '</b><small>' + d[2] + '</small></span></button>';
  }).join('');
  pick.onclick = function (e) { var b = e.target.closest('.pick'); if (b) setDesign(b.dataset.pick); else if (e.target === pick || e.target.closest('.shut')) pick.close(); };
  document.addEventListener('click', function (e) { if (e.target.closest('.look')) { drawer(false); pick.showModal(); pick.querySelector('[aria-pressed=true]').focus(); } });

  /* ---- Questions: options become bubbles ---- */
  var LET = /^\s*\(([A-H])\)\s*/;
  function questions(box, path, test) {
    var ps = [].filter.call(box.querySelectorAll('p'), function (p) { var b = p.firstElementChild; return b && b === p.firstChild && b.tagName === 'STRONG' && /^Q\d+\.$/.test(b.textContent); });
    if (!ps.length) return 0;
    var key = {}, qs = [], store = 'ans:' + path + (test ? ':test' : ''), ans = load(store, {});
    box.querySelectorAll('ol').forEach(function (ol) {
      [].forEach.call(ol.children, function (li, i) { var b = li.querySelector('strong'), m = b && b.textContent.match(LET); if (m) key[(ol.start || 1) + i] = { a: m[1], h: li.innerHTML }; });
    });
    if (test) box.querySelectorAll('p > strong:first-child, li > strong:first-child').forEach(function (b) {
      var m = b.textContent.match(/^Q(\d+)\.? \(([A-H])\)$/); if (m) key[m[1]] = { a: '(' + m[2] + ')', h: b.parentNode.innerHTML.replace(/Q\d+\.? /, '') };
    });
    var skip = +ps[0].firstElementChild.textContent.slice(1, -1) - 1;
    ps.forEach(function (p) {
      var n = +p.firstElementChild.textContent.slice(1, -1), wrap = document.createElement('div'); wrap.className = 'q';
      p.parentNode.insertBefore(wrap, p); var e = p, ul = null, det = null;
      while (e && !(e !== p && (/^H[1-6]$/.test(e.tagName) || ps.indexOf(e) >= 0 || e.tagName === 'HR'))) {
        var nx = e.nextElementSibling; wrap.appendChild(e);
        if (e.tagName === 'UL' && e.children.length > 1 && [].every.call(e.children, function (li) { return LET.test(li.textContent); })) ul = e;
        if (e.tagName === 'DETAILS') { det = e; break; }
        e = nx;
      }
      var a = det ? (det.querySelector('strong') || {}).textContent : key[n] && key[n].a; if (a && a.length > 1) a = (a.match(LET) || [])[1];
      if (!ul || !a) return;
      var g = document.createElement('div'); g.className = 'opts'; g.setAttribute('role', 'group'); g.setAttribute('aria-label', 'Options for question ' + n);
      [].forEach.call(ul.children, function (li) {
        var L = li.textContent.match(LET)[1], b = document.createElement('button'); b.type = 'button'; b.className = 'opt'; b.dataset.l = L;
        b.innerHTML = '<span class="b">' + L + '</span><span class="x">' + li.innerHTML.replace(/^\s*(<p>)?\s*\([A-H]\)\s*/, '$1') + '</span><span class="r"></span>'; g.appendChild(b);
        b.onclick = function () { ans[n - skip] = L; save(store, ans); paint(q); bar(); };
      });
      ul.replaceWith(g);
      var q = { n: n - skip, a: a, g: g, det: det, wrap: wrap, h: key[n] && key[n].h }; qs.push(q);
    });
    if (!qs.length) return 0;
    function paint(q) {
      var mine = ans[q.n], show = test ? ans.end : !!mine;
      [].forEach.call(q.g.children, function (b) {
        var L = b.dataset.l, r = '';
        b.classList.toggle('picked', L === mine); b.setAttribute('aria-pressed', L === mine);
        b.classList.toggle('good', !!show && L === q.a); b.classList.toggle('bad', !!show && L === mine && L !== q.a);
        if (show && L === q.a) r = 'Right answer'; else if (show && L === mine) r = 'Your answer';
        b.lastChild.textContent = r; b.disabled = !!show;
      });
      if (q.det) { q.det.open = !!show; }
      var w = q.wrap.querySelector('.why');
      if (test && show && !w && q.h) { w = document.createElement('div'); w.className = 'why'; w.innerHTML = q.h; q.wrap.appendChild(w); }
      if (w && !show) w.remove();
    }
    var sc = document.createElement('div'); sc.className = 'score' + (test ? ' test' : ''); qs[0].wrap.parentNode.insertBefore(sc, qs[0].wrap);
    function bar() {
      var got = qs.filter(function (q) { return ans[q.n]; }), ok = got.filter(function (q) { return ans[q.n] === q.a; }).length, end = test && ans.end;
      sc.innerHTML = '<p role="status">' + (end ? '<b>' + ok + ' right out of ' + qs.length + '.</b> ' + (got.length - ok) + ' wrong, ' + (qs.length - got.length) + ' left blank.' : test ? got.length + ' of ' + qs.length + ' answered' : got.length ? '<b>' + ok + ' right</b> out of ' + got.length + ' answered. ' + (qs.length - got.length) + ' to go.' : 'Tap an option to check it. ' + qs.length + ' questions.') + '</p>';
      if (test && !end) add('Finish and see the score', 'btn solid', function () { ans.end = 1; save(store, ans); qs.forEach(paint); bar(); sc.scrollIntoView({ block: 'center' }); });
      else if (got.length || end) add('Clear my answers', 'btn', function () { ans = {}; save(store, ans); qs.forEach(paint); bar(); });
    }
    function add(t, c, f) { var b = document.createElement('button'); b.type = 'button'; b.className = c; b.textContent = t; b.onclick = f; sc.appendChild(b); }
    qs.forEach(paint); bar(); return qs.length;
  }

  /* ---- Each page, after its Markdown is on the screen ---- */
  function page(vm) {
    var path = norm(vm.route.path), art = document.querySelector('.markdown-section'), me = at[path];
    if (!art) return;
    if (path === '/' || path === '/home') { drawMenu('/'); document.body.classList.remove('parted'); $('toc').innerHTML = ''; home(art); document.title = 'UGC NET Playbook'; return; }
    drawMenu(path);
    var h1 = art.querySelector('h1'); document.title = (h1 ? h1.textContent + ' | ' : '') + 'UGC NET Playbook';
    var paper = NAV.papers.filter(function (p) { return p.p === path; })[0];
    if (paper) { var tb = art.querySelector('table'); if (tb) { var s = document.createElement('div'); s.className = 'sheet'; s.innerHTML = sheet(paper); tb.replaceWith(s); } }
    if (me && h1) {
      var up = h1.nextElementSibling; if (up && up.tagName === 'P' && up.children.length === 1 && up.firstChild.tagName === 'A') up.remove();
      var c = document.createElement('p'); c.className = 'crumb';
      c.innerHTML = '<a href="#' + me.paper.p + '">' + me.paper.t + '</a>' + (me.i === undefined ? '' : ' / <a href="#' + me.unit.p + '">Unit ' + me.unit.n + ', ' + esc(me.unit.t) + '</a>');
      art.insertBefore(c, h1);
    } else if (h1 && h1.nextElementSibling && /^Back to/.test(h1.nextElementSibling.textContent)) h1.nextElementSibling.remove();
    var film = NAV.videos && NAV.videos[path];
    if (film && h1) h1.insertAdjacentHTML('afterend', '<p class="watch"><a href="#' + film[0] + '?topic=' + film[1] + '">Watch the video</a> ' + film[2] + ' min</p>');
    makeParts(art, path); cinema(art);
    art.querySelectorAll('.part').forEach(function (p) {
      var name = p.querySelector('h2').textContent.trim(), n = 0;
      if (name === 'Practice') n = questions(p, path, false); if (name === 'Unit test') n = questions(p, path, true);
      if (n) art.querySelector('.parts a[data-id="' + p.querySelector('h2').id + '"]').insertAdjacentHTML('beforeend', '<span class="n">' + n + '</span>');
    });
    if (/^\/(mock-tests\/mock-test|previous-papers\/practice\/)/.test(path)) questions(art, path, true);
    if (YEAR.test(path)) {
      var ses = [].slice.call(art.querySelectorAll('.part')); if (!ses.length) questions(art, path, false);
      ses.forEach(function (p) { questions(p, path + '/' + p.querySelector('h2').id, false); });
    }
    var cls = path === '/class-questions';
    if (UNITQ.test(path) || cls) [].filter.call(art.children, function (e) { return e.tagName === 'H2'; }).forEach(function (h) {
      var s = document.createElement('section'), nx; art.insertBefore(s, h);
      do { nx = h.nextSibling; s.appendChild(h); h = nx; } while (h && h.tagName !== 'H2');
      var a = s.querySelector('p a'); if (cls) questions(s, path + '/' + s.querySelector('h2').id, false); else if (a) questions(s, norm(a.hash.slice(1).split('?')[0]), false);
    });
    if (me) ending(art, path, me);
    showPart(path); land();
  }
  /* A video page: the player (assets/lesson.js) loads only here. ?topic=3 opens the third topic. */
  function cinema(art) {
    var box = art.querySelector('.lesson'); if (!box) return;
    var start = function () { if (box.isConnected) window.playLesson(box, { diagrams: diagrams, load: load, save: save, scroll: go }); };
    if (window.playLesson) return start();
    var s = document.createElement('script'); s.src = 'assets/lesson.js'; s.onload = start;
    s.onerror = function () { box.textContent = 'The player did not load. Check the internet connection and open the page again.'; s.remove(); };
    document.head.appendChild(s);
  }
  function ending(art, path, me) {
    var e = document.createElement('div'); e.className = 'end'; var b = '', prev, next;
    if (me.i !== undefined) {
      save('last', path); prev = topics[me.i - 1]; next = topics[me.i + 1];
    } else next = me.unit.topics[0];
    e.innerHTML = (me.i !== undefined ? '<button type="button" class="btn donebtn"></button>' : '') + '<nav aria-label="Next and previous topic">' +
      (prev ? '<a href="#' + prev[1] + '"><small>Previous</small><b>' + esc(prev[0]) + '</b></a>' : '') + (next ? '<a href="#' + next[1] + '"><small>' + (me.i === undefined ? 'First topic' : 'Next') + '</small><b>' + esc(next[0]) + '</b></a>' : '') + '</nav>';
    b = e.querySelector('button');
    if (b) {
      var draw = function () { b.innerHTML = dot(path) + (done[path] ? 'Topic done' : 'Mark topic as done'); b.setAttribute('aria-pressed', !!done[path]); }; draw();
      b.onclick = function () { if (done[path]) delete done[path]; else done[path] = 1; save('done', done); draw(); drawMenu(path); };
    }
    art.appendChild(e);
  }

  /* ---- Search ---- */
  var data, dlg = $('search');
  function openSearch() {
    drawer(false); if (dlg.open) return; dlg.showModal(); $('q').focus(); $('q').select();
    if (!data) { $('hits').innerHTML = '<p>Loading the search…</p>'; fetch('assets/search.json').then(function (r) { return r.json(); }).then(function (d) { data = d.map(function (x) { return { e: x, t: x[0].toLowerCase(), h: x[1].toLowerCase(), x: x[4].toLowerCase() }; }); hunt(); }).catch(function () { data = null; $('hits').innerHTML = '<p>The search did not load. Check your connection, close this box and open it again.</p>'; }); }
  }
  function hunt() {
    if (!data) return; var w = $('q').value.toLowerCase().replace(/[’']/g, "'").split(/\s+/).filter(Boolean), box = $('hits');
    if (!w.length) { box.innerHTML = '<p>Type a word, for example "deadlock" or "de Morgan".</p>'; return; }
    var phrase = w.join(' '), hits = [];
    data.forEach(function (d) {
      var s = 0; for (var i = 0; i < w.length; i++) { var a = d.t.indexOf(w[i]) >= 0, b = d.h.indexOf(w[i]) >= 0, c = d.x.indexOf(w[i]); if (!a && !b && c < 0) return; s += (a ? 6 : 0) + (b ? 10 : 0) + (c >= 0 ? 1 : 0); }
      if (d.h.indexOf(phrase) >= 0) s += 12; if (d.t.indexOf(phrase) >= 0) s += d.h ? 3 : 16; if (d.x.indexOf(phrase) >= 0) s += 4; if (d.e[3] === 'Learn') s += 2;
      hits.push([s, d]);
    });
    hits.sort(function (a, b) { return b[0] - a[0]; });
    var mk = w.filter(function (x) { return x.length > 2; }); if (w.length > 1) mk.unshift(phrase); if (!mk.length) mk = w;
    var re = new RegExp('(' + mk.map(function (x) { return esc(x).replace(/[.*+?^${}()|[\]\\]/g, '\\$&'); }).join('|') + ')', 'gi');
    box.innerHTML = hits.length ? hits.slice(0, 30).map(function (h) {
      var e = h[1].e, i = Math.max(0, h[1].x.indexOf(phrase) >= 0 ? h[1].x.indexOf(phrase) : h[1].x.indexOf(w[0])), st = i > 50 ? e[4].indexOf(' ', i - 50) + 1 : 0, tx = (st ? '… ' : '') + e[4].slice(st, st + 150);
      return '<a href="#' + e[2] + '"><small>' + esc(e[1] ? e[0] + (e[3] ? ', ' + e[3] : '') : 'Page') + '</small><b>' + esc(e[1] || e[0]) + '</b><br>' + esc(tx).replace(re, '<mark>$1</mark>') + '</a>';
    }).join('') : '<p>Nothing found for "' + esc($('q').value) + '". Try one word, or a shorter form of it.</p>';
  }
  $('find').onclick = openSearch; $('q').oninput = hunt;
  $('q').onkeydown = function (e) { if (e.key === 'Enter') { e.preventDefault(); var a = $('hits').querySelector('a'); if (a) a.click(); } };
  $('hits').addEventListener('click', function (e) { if (e.target.closest('a')) dlg.close(); });
  document.addEventListener('keydown', function (e) {
    if (e.key === '/' && !/INPUT|TEXTAREA/.test(document.activeElement.tagName) && !e.ctrlKey && !e.metaKey) { e.preventDefault(); openSearch(); }
    if (e.key === 'Escape' && document.body.classList.contains('open')) { drawer(false); $('menu').focus(); }
  });

  /* This listener is added before Docsify's, so an old address never reaches Docsify. */
  var here;
  window.addEventListener('hashchange', function (e) {
    if (moved()) { e.stopImmediatePropagation(); return; }
    var p = norm(location.hash.slice(1).split('?')[0]); if (p === here) { showPart(p); land(); }
  });
  window.$docsify = {
    name: 'UGC NET Playbook', homepage: 'home.md', hideSidebar: true, loadSidebar: false, loadNavbar: false, relativePath: true, auto2top: false, noEmoji: true, maxLevel: 5,
    notFoundPage: false,
    markdown: { renderer: { code: function (code, lang) {
      if (lang === 'mermaid') { var d = document.createElement('div'); d.textContent = code; return '<div class="mermaid">' + d.innerHTML + '</div>'; }
      return this.origin.code.apply(this, arguments);
    } } },
    plugins: [function (hook, vm) { hook.doneEach(function () { here = norm(vm.route.path); page(vm); }); }]
  };
})();

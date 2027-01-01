/* Knowledge Vault — behaviour for generated pages: lesson slides, quizzes,
   embedded simulations, diagrams, and hub filters. Classic script; needs kit.js. */
(function () {
  "use strict";

  function isDark() {
    var t = document.documentElement.getAttribute("data-theme");
    return t === "dark"; /* light unless the reader chose dark */
  }
  function typing(t) {
    return t && (/^(INPUT|TEXTAREA|SELECT)$/.test(t.tagName) || t.isContentEditable);
  }

  /* ---------- diagrams ---------- */

  var diagrams = {
    ready: false,
    init: function () {
      if (!window.mermaid) return;
      Array.prototype.forEach.call(document.querySelectorAll("pre.mermaid"), function (pre) {
        pre.setAttribute("data-src", pre.textContent);
      });
      this.configure();
      this.ready = true;
    },
    configure: function () {
      window.mermaid.initialize({
        startOnLoad: false, securityLevel: "strict", theme: isDark() ? "dark" : "neutral",
        fontFamily: getComputedStyle(document.body).fontFamily, flowchart: { htmlLabels: true }
      });
    },
    render: function (root) {
      if (!this.ready) return;
      var nodes = root.querySelectorAll("pre.mermaid:not([data-processed])");
      if (nodes.length) window.mermaid.run({ nodes: nodes }).catch(function (e) { console.warn(e); });
    },
    reset: function (visible) {
      if (!this.ready) return;
      this.configure();
      Array.prototype.forEach.call(document.querySelectorAll("pre.mermaid"), function (pre) {
        pre.removeAttribute("data-processed");
        pre.textContent = pre.getAttribute("data-src");
      });
      this.render(visible || document);
    }
  };

  /* ---------- lesson ---------- */

  function lesson() {
    var slides = Array.prototype.slice.call(document.querySelectorAll(".slide"));
    var links = Array.prototype.slice.call(document.querySelectorAll(".toc a[data-i]"));
    var toc = document.getElementById("toc");
    var toggle = document.querySelector(".toc-toggle");
    var bar = document.querySelector(".progress-bar");
    var count = document.querySelector(".deck-count");
    var prev = document.querySelector("[data-go='-1']");
    var next = document.querySelector("[data-go='1']");
    var deck = document.getElementById("main");
    var current = -1;

    var fa = document.documentElement.lang === "fa";
    function digits(n) { return fa ? String(n).replace(/[0-9]/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; }) : String(n); }
    function indexOf(id) {
      try { id = decodeURIComponent(id); } catch (e) { /* keep it as written */ }
      for (var i = 0; i < slides.length; i++) if (slides[i].id === id) return i;
      return -1;
    }
    function show(i, focus) {
      i = Math.max(0, Math.min(slides.length - 1, i));
      if (i === current) return;
      current = i;
      slides.forEach(function (s, k) {
        if (k !== i && !s.hidden) Array.prototype.forEach.call(s.querySelectorAll(".widget-frame iframe[src]"), function (f) {
          try { f.contentWindow.postMessage({ kvPause: true }, "*"); } catch (err) { /* not loaded */ }
        });
        s.hidden = k !== i;
      });
      links.forEach(function (a, k) {
        if (k === i) a.setAttribute("aria-current", "step"); else a.removeAttribute("aria-current");
      });
      bar.style.width = ((i + 1) / slides.length * 100) + "%";
      count.textContent = digits(i + 1) + (fa ? " از " : " / ") + digits(slides.length);
      prev.disabled = i === 0;
      next.disabled = i === slides.length - 1;
      if (history.replaceState) history.replaceState(null, "", "#" + slides[i].id);
      window.scrollTo(0, 0);
      requestAnimationFrame(function () { window.scrollTo(0, 0); }); // after any native #hash jump
      diagrams.render(slides[i]);
      // Simulations load when their slide is first shown, then size themselves.
      Array.prototype.forEach.call(slides[i].querySelectorAll(".widget-frame iframe"), function (f) {
        if (!f.getAttribute("src")) f.setAttribute("src", f.getAttribute("data-src"));
        else measure(f);
      });
      if (focus) deck.focus({ preventScroll: true });
      var link = links[i];
      /* a folded book section opens when one of its slides is shown */
      var fold = link && link.closest("details");
      if (fold && !fold.open) fold.open = true;
      if (link && link.scrollIntoView && toc.scrollHeight > toc.clientHeight) link.scrollIntoView({ block: "nearest" });
    }
    function setToc(open) {
      toc.classList.toggle("open", open);
      toggle.setAttribute("aria-expanded", String(open));
    }

    prev.addEventListener("click", function () { show(current - 1, true); });
    next.addEventListener("click", function () { show(current + 1, true); });
    toggle.addEventListener("click", function () { setToc(!toc.classList.contains("open")); });
    links.forEach(function (a, k) {
      a.addEventListener("click", function (e) { e.preventDefault(); show(k, true); setToc(false); });
    });
    document.addEventListener("keydown", function (e) {
      if (e.metaKey || e.ctrlKey || e.altKey || typing(e.target)) return;
      var rtl = document.documentElement.dir === "rtl"; // in a right-to-left lesson, ← moves forward
      var fwd = rtl ? "ArrowLeft" : "ArrowRight", back = rtl ? "ArrowRight" : "ArrowLeft";
      if (e.key === fwd || e.key === "PageDown") { e.preventDefault(); show(current + 1, true); }
      else if (e.key === back || e.key === "PageUp") { e.preventDefault(); show(current - 1, true); }
      else if (e.key === "Escape") setToc(false);
    });
    window.addEventListener("hashchange", function () {
      var k = indexOf(location.hash.slice(1));
      if (k >= 0) show(k);
    });

    var start = indexOf(location.hash.slice(1));
    show(Math.max(start, 0));
  }

  /* ---------- quizzes ---------- */

  /* Options in a new order each time, so the right one cannot be learned by its place; an option that
     speaks of the others ("none of these") stays last. The inputs keep their values, so marking is unaffected. */
  function shuffleOptions(fs) {
    var labels = Array.prototype.slice.call(fs.querySelectorAll("label")), after = fs.querySelector(".verdict");
    var last = labels.filter(function (l) { return /^(هیچ‌?کدام|همه‌?ی (موارد|این)|none of|all of)/i.test(l.textContent.trim()); });
    var rest = labels.filter(function (l) { return last.indexOf(l) < 0; });
    for (var i = rest.length - 1; i > 0; i--) { var k = Math.floor(Math.random() * (i + 1)), x = rest[i]; rest[i] = rest[k]; rest[k] = x; }
    rest.concat(last).forEach(function (l) { fs.insertBefore(l, after); });
  }

  function quizzes(within) {
    Array.prototype.forEach.call((within || document).querySelectorAll(".mcq"), function (fs) {
      var answer = parseInt(fs.getAttribute("data-answer"), 10);
      var labels = Array.prototype.slice.call(fs.querySelectorAll("label"));
      var verdict = fs.querySelector(".verdict");
      shuffleOptions(fs); // `labels` keeps the written order, which the values follow
      fs.addEventListener("change", function (e) {
        var chosen = parseInt(e.target.value, 10);
        var right = chosen === answer;
        labels.forEach(function (l, k) {
          l.classList.toggle("right", k === answer);
          l.classList.toggle("wrong", k === chosen && !right);
        });
        verdict.hidden = false;
        verdict.className = "verdict " + (right ? "is-right" : "is-wrong");
        var fa = document.documentElement.lang === "fa";
        verdict.querySelector(".verdict-head").textContent = right ? (fa ? "درست است." : "Correct.")
          : (fa ? "نه کاملاً؛ گزینه‌ی مشخص‌شده درست است." : "Not quite — the highlighted answer is right.");
      });
    });
  }

  /* ---------- embedded simulations ---------- */

  var all = [];
  function sendTheme(f) {
    try { f.contentWindow.postMessage({ kvTheme: isDark() ? "dark" : "light" }, "*"); } catch (err) { /* not loaded */ }
  }
  function measure(f) {
    try { f.contentWindow.postMessage({ kvMeasure: true }, "*"); } catch (err) { /* not loaded */ }
  }
  function frames() {
    all = Array.prototype.slice.call(document.querySelectorAll(".widget-frame iframe"));
    window.addEventListener("message", function (e) {
      if (!e.data || typeof e.data.kvHeight !== "number") return;
      all.forEach(function (f) {
        if (f.contentWindow !== e.source) return;
        // A stage simulation fills the slide (CSS sizes it); others grow to their content.
        f.parentNode.classList.toggle("fill", !!e.data.kvStage);
        // kvHeight is then the least height at which nothing in the stage is squeezed.
        if (e.data.kvStage) { f.style.height = ""; f.style.minHeight = e.data.kvHeight ? Math.ceil(e.data.kvHeight) + "px" : ""; }
        else { f.style.minHeight = ""; if (e.data.kvHeight > 100) f.style.height = Math.ceil(e.data.kvHeight) + 8 + "px"; }
      });
    });
    // The kit reports height on its own; asking again on load covers a report sent before we listened.
    all.forEach(function (f) {
      f.addEventListener("load", function () { sendTheme(f); measure(f); });
    });
  }

  /* ---------- hubs ---------- */

  /* a book's review page: five questions at random, a new five on demand; nothing is stored */
  function review() {
    var list = document.querySelector("[data-review]");
    if (!list) return;
    var items = Array.prototype.slice.call(list.children), more = document.querySelector("[data-review-more]");
    var status = document.querySelector(".review-status"), fa = document.documentElement.lang === "fa";
    var queue = [];
    function draw() {
      if (queue.length < 5) {
        var rest = items.filter(function (li) { return queue.indexOf(li) < 0; });
        for (var i = rest.length - 1; i > 0; i--) { var k = Math.floor(Math.random() * (i + 1)), x = rest[i]; rest[i] = rest[k]; rest[k] = x; }
        queue = queue.concat(rest);
      }
      var pick = queue.splice(0, Math.min(5, items.length));
      items.forEach(function (li) {
        li.hidden = pick.indexOf(li) < 0;
        Array.prototype.forEach.call(li.querySelectorAll("input"), function (inp) { inp.checked = false; });
        Array.prototype.forEach.call(li.querySelectorAll("label"), function (l) { l.classList.remove("right", "wrong"); });
        Array.prototype.forEach.call(li.querySelectorAll(".verdict"), function (v) { v.hidden = true; });
        Array.prototype.forEach.call(li.querySelectorAll("details"), function (d) { d.open = false; });
      });
      pick.forEach(function (li) { list.appendChild(li); Array.prototype.forEach.call(li.querySelectorAll(".mcq"), shuffleOptions); });
      var n = items.length, show = function (v) { return fa ? String(v).replace(/[0-9]/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; }) : v; };
      status.textContent = fa ? show(pick.length) + " پرسش از " + show(n) : pick.length + " of " + n + " questions";
    }
    more.hidden = items.length <= 5;
    more.addEventListener("click", function () { draw(); list.querySelector("li:not([hidden]) input, li:not([hidden]) summary").focus(); });
    draw();
  }

  /* review.html: five questions from different sources (review-data.js). The chosen sources and kinds live in
     the address (#books=ddia,tds&kinds=turn), so a bookmark keeps them; nothing is stored. */
  function mixedReview() {
    var list = document.querySelector("[data-mixed]"), form = document.querySelector("[data-mixed-filter]");
    if (!list || !window.KV_REVIEW) return;
    var fa = function (v) { return String(v).replace(/[0-9]/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; }); };
    var status = document.querySelector(".review-status"), more = document.querySelector("[data-mixed-more]");
    var boxes = function (name) { return Array.prototype.slice.call(form.querySelectorAll("input[name=" + name + "]")); };
    var on = function (name) { return boxes(name).filter(function (b) { return b.checked; }).map(function (b) { return b.value; }); };
    var names = {};
    boxes("book").forEach(function (b) { names[b.value] = b.getAttribute("data-short"); });
    var seen = {}; // this visit only: a question comes back when the others are used up
    function shuffle(a) {
      for (var i = a.length - 1; i > 0; i--) { var k = Math.floor(Math.random() * (i + 1)), x = a[i]; a[i] = a[k]; a[k] = x; }
      return a;
    }
    function readHash() {
      location.hash.slice(1).split("&").forEach(function (part) {
        var kv = part.split("="), name = { books: "book", kinds: "kind" }[kv[0]];
        if (!name || !kv[1]) return;
        var want = decodeURIComponent(kv[1]).toLowerCase().split(",");
        var hit = boxes(name).filter(function (b) { return want.indexOf(b.value) >= 0 || want.indexOf((b.getAttribute("data-short") || "").toLowerCase()) >= 0; });
        if (hit.length) boxes(name).forEach(function (b) { b.checked = hit.indexOf(b) >= 0; });
      });
    }
    function writeHash() {
      var parts = [];
      if (on("book").length < boxes("book").length) parts.push("books=" + on("book").join(","));
      if (on("kind").length < boxes("kind").length) parts.push("kinds=" + on("kind").join(","));
      history.replaceState(null, "", parts.length ? "#" + parts.join("&") : location.pathname + location.search);
    }
    function draw() {
      var books = on("book"), kinds = on("kind"), by = {}, total = 0, pick = [];
      window.KV_REVIEW.forEach(function (r, i) {
        if (books.indexOf(r[1]) < 0 || kinds.indexOf(r[0]) < 0) return;
        (by[r[1]] = by[r[1]] || []).push(i); total++;
      });
      var fresh = 0;
      Object.keys(by).forEach(function (b) { by[b].forEach(function (i) { if (!seen[i]) fresh++; }); });
      if (fresh < Math.min(5, total)) seen = {};
      Object.keys(by).forEach(function (b) { by[b] = shuffle(by[b].filter(function (i) { return !seen[i]; })); });
      // one question from each source in turn, so neighbours come from different books
      while (pick.length < 5) {
        var round = shuffle(Object.keys(by).filter(function (b) { return by[b].length; }));
        if (!round.length) break;
        for (var j = 0; j < round.length && pick.length < 5; j++) pick.push(by[round[j]].pop());
      }
      list.innerHTML = "";
      pick.forEach(function (i, n) {
        var r = window.KV_REVIEW[i], li = document.createElement("li");
        seen[i] = 1;
        li.className = "review-item";
        li.innerHTML = r[6];
        var qn = li.querySelector(".qn"), d = li.querySelector("details, fieldset");
        if (qn) { qn.textContent = fa(n + 1); qn.removeAttribute("aria-hidden"); }
        var back = document.createElement("p"), a = document.createElement("a"), b = document.createElement("bdi");
        back.className = "review-back"; b.textContent = names[r[1]];
        a.href = r[4]; a.textContent = r[2] + " · " + r[3] + (r[5] && r[5] !== r[3] ? " · " + r[5] : "");
        back.appendChild(b); back.appendChild(document.createTextNode(" · ")); back.appendChild(a);
        li.appendChild(back);
        list.appendChild(li);
        if (d && d.classList.contains("mcq")) quizzes(li);
      });
      status.textContent = total ? fa(pick.length) + " پرسش از " + fa(total) : "با این انتخاب پرسشی نیست.";
      more.disabled = !total;
      var n = books.length, all = boxes("book").length;
      form.querySelector("[data-mixed-books]").textContent = "(" + (n === all ? "همه" : fa(n) + " از " + fa(all)) + ")";
    }
    function changed() { writeHash(); draw(); }
    form.addEventListener("change", changed);
    form.addEventListener("submit", function (e) { e.preventDefault(); });
    [["[data-mixed-all]", true], ["[data-mixed-none]", false]].forEach(function (x) {
      form.querySelector(x[0]).addEventListener("click", function () { boxes("book").forEach(function (b) { b.checked = x[1]; }); changed(); });
    });
    more.addEventListener("click", function () { draw(); var f = list.querySelector("input, summary"); if (f) f.focus(); });
    window.addEventListener("hashchange", function () { readHash(); draw(); });
    readHash(); draw();
  }

  function hubs() {
    /* the concepts page: show only the ideas more than one book defines */
    Array.prototype.forEach.call(document.querySelectorAll("[data-shared-only]"), function (box) {
      var list = document.querySelector(".concept-list");
      box.addEventListener("change", function () { list.classList.toggle("only-shared", box.checked); });
    });
    Array.prototype.forEach.call(document.querySelectorAll("[data-filter]"), function (input) {
      var rows = document.querySelectorAll(input.getAttribute("data-filter"));
      input.addEventListener("input", function () {
        var q = input.value.trim().toLowerCase();
        Array.prototype.forEach.call(rows, function (r) {
          r.hidden = q && r.textContent.toLowerCase().indexOf(q) < 0;
        });
      });
    });
  }

  /* ---------- report pages: the map marks the section being read ---------- */

  function reportSpy() {
    var nav = document.querySelector(".report-nav");
    if (!nav) return;
    var links = Array.prototype.slice.call(nav.querySelectorAll("a[href^='#']"));
    var items = links.map(function (a) {
      var id = a.getAttribute("href").slice(1);
      try { id = decodeURIComponent(id); } catch (e) { /* keep it as written */ }
      return { a: a, el: document.getElementById(id) };
    }).filter(function (x) { return x.el; });
    if (!items.length) return;
    var box = nav.querySelector("details") || nav;
    var current = null, ticking = false;
    function mark() {
      ticking = false;
      var line = Math.min(window.innerHeight * 0.3, 160), hit = items[0];
      for (var i = 0; i < items.length; i++) {
        if (items[i].el.getBoundingClientRect().top <= line) hit = items[i]; else break;
      }
      /* at the very bottom the last heading may never reach the line */
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) hit = items[items.length - 1];
      if (hit === current) return;
      if (current) current.a.removeAttribute("aria-current");
      current = hit;
      hit.a.setAttribute("aria-current", "location");
      /* keep the marked link visible inside the sticky map, without moving the page */
      if (nav.scrollHeight > nav.clientHeight && box.open !== false) {
        var r = hit.a.getBoundingClientRect(), n = nav.getBoundingClientRect();
        if (r.top < n.top + 24 || r.bottom > n.bottom - 24) nav.scrollTop += r.top - n.top - n.height / 3;
      }
    }
    window.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(mark); }
    }, { passive: true });
    window.addEventListener("resize", mark);
    mark();
  }

  /* ---------- vault-wide search: search-index.js (generated) is loaded on first use ---------- */

  var FA_KINDS = { lesson: "درس", framework: "چارچوب", sim: "شبیه‌سازی", lab: "آزمایش", concept: "مفهوم", problem: "مسئله", "case": "پرونده",
                   metric: "متریک", report: "گزارش", book: "کتاب" };
  var EN_KINDS = { lesson: "Lesson", framework: "Framework", sim: "Simulation", lab: "Experiment", concept: "Concept", problem: "Problem", "case": "Case",
                   metric: "Metric", report: "Report", book: "Book" };
  var KIND_BONUS = { book: 3, problem: 3, "case": 2.5, concept: 2, metric: 1, report: 1 };

  /* One spelling for Persian text: Arabic ي/ك, ZWNJ, tatweel and diacritics, digits. */
  function norm(s) {
    return String(s).toLowerCase()
      .replace(/[يى]/g, "ی").replace(/ك/g, "ک").replace(/[ۀة]/g, "ه").replace(/[أإآ]/g, "ا")
      .replace(/[‌‍‎‏ـً-ٰٟ]/g, "")
      .replace(/[۰-۹]/g, function (d) { return String("۰۱۲۳۴۵۶۷۸۹".indexOf(d)); })
      .replace(/[٠-٩]/g, function (d) { return String("٠١٢٣٤٥٦٧٨٩".indexOf(d)); })
      .replace(/[٬,]/g, "").replace(/٫/g, ".");
  }

  /* A line with any Persian letter reads right to left, even when it opens with a Latin term. */
  function dirOf(s) { return /[\u0600-\u06ff]/.test(s) ? "rtl" : "ltr"; }

  /* Ranking. A first pass needs every word; when it finds nothing, a second one (symptoms typed as a sentence)
     drops stop words and needs half of the rest. */
  var STOP = ("a an the is are was were be been am do does did how why what when where which who can could should would " +
              "i me my we our you your it its this that these those there in on of to for from with by at as and or " +
              "not no after before " +
              "و در به از که را با این آن یک است هست شد شده میشود شود برای تا یا هم چرا چطور چگونه من ما").split(" ");
  /* Latin words lose a plural, -ed or -ing; the stem is a prefix, so it still matches the other forms. */
  function stem(w) {
    if (!/^[a-z]+$/.test(w)) return w;
    var s = w.replace(/(ing|ed)$/, "");
    if (s !== w && s.length >= 3) return /([bdgmnprt])\1$/.test(s) ? s.slice(0, -1) : s;
    return w.length > 3 && /[^s]s$/.test(w) ? w.slice(0, -1) : w;
  }
  function looseWords(q) {
    var words = q.split(/[\s\-_.,:;?!؟،؛«»()"'\/]+/).filter(function (w) { return w && STOP.indexOf(w) < 0; }).map(stem);
    return words.filter(function (w, i) { return words.indexOf(w) === i; });
  }
  /* indexOf; with `start`, a Latin word must begin there ("row" is not in "arrow") */
  function find(s, t, start) {
    var i = s.indexOf(t);
    while (start && i > 0 && /[a-z0-9]/.test(s.charAt(i - 1))) i = s.indexOf(t, i + 1);
    return i;
  }
  /* title, then symptoms (never shown), then context, then text */
  function score(it, toks, start) {
    var total = 0;
    for (var i = 0; i < toks.length; i++) {
      var t = toks[i], at = find(it.nt, t, start);
      if (at === 0) total += 8;
      else if (at > 0) total += /[\s\-(«/·]/.test(it.nt.charAt(at - 1)) ? 6 : 4;
      else if (find(it.nk, t, start) >= 0) total += 3.5;
      else if (find(it.nc, t, start) >= 0) total += 1.5;
      else if (find(it.nx, t, start) >= 0) total += 1;
      else return 0;
    }
    if (it.nt === toks.join(" ")) total += 10;
    return total + (KIND_BONUS[it.kind] || 0) * (total >= toks.length * 4 ? 1 : 0) - it.nt.length / 400;
  }
  /* Report pages and their figures come after lessons, concepts and problems unless the query names a
     company, or a metric by its title (all of it, or its Latin acronym). */
  function namer(items, q) {
    var padded = " " + q + " ";
    var companies = items.filter(function (it) { return it.kind === "report" && /^content\/reports\/[^/]+\/[^/]+\/index\.html$/.test(it.url); })
      .map(function (it) { return it.nt; }).filter(function (c) { return padded.indexOf(" " + c + " ") >= 0; });
    var acronyms = q.split(/\s+/).every(function (w) { return /^[a-z0-9]{2,}$/.test(w); });
    return function (it) {
      if (it.kind !== "metric" && it.kind !== "report") return true;
      if (companies.some(function (c) { return (" " + it.nt + " " + it.nc + " ").indexOf(" " + c + " ") >= 0; })) return true;
      if (it.nt.split(/\s*[(،:]/)[0] === q) return true;
      var title = " " + it.nt.replace(/[^a-z0-9]+/g, " ") + " ";
      return it.kind === "metric" && acronyms && q.split(/\s+/).every(function (w) { return title.indexOf(" " + w + " ") >= 0; });
    };
  }
  /* -> { hits: items in order, close: true for the second pass, words: what to mark in an excerpt } */
  function rank(items, q) {
    var toks = q.split(/\s+/), named = namer(items, q), hits = [], close = false;
    items.forEach(function (it) {
      var sc = score(it, toks);
      if (sc > 0) hits.push([named(it) ? 1 : 0, 0, sc, it]);
    });
    if (!hits.length) {
      toks = looseWords(q);
      var need = Math.min(toks.length, Math.max(2, Math.ceil(toks.length / 2)));
      close = true;
      items.forEach(function (it) {
        var n = 0, sum = 0;
        toks.forEach(function (w) { var sc = score(it, [w], true); if (sc > 0) { n++; sum += sc; } });
        if (n && n >= need) hits.push([named(it) ? 1 : 0, n, sum, it]);
      });
    }
    hits.sort(function (a, b) { return b[0] - a[0] || b[1] - a[1] || b[2] - a[2]; });
    return { hits: hits.map(function (h) { return h[3]; }), close: close, words: toks };
  }
  function entry(r) {
    return { kind: r[0], title: r[1], ctx: r[2], url: r[3], text: r[4],
             nt: norm(r[1]), nc: norm(r[2]), nx: norm(r[4]), nk: norm(r[5] || "") };
  }

  function search() {
    var openers = document.querySelectorAll("[data-search-open]");
    var rootEl = document.querySelector("[data-search-root]");
    if (!openers.length || !rootEl) return;
    var root = rootEl.getAttribute("data-search-root");
    var fa = document.documentElement.lang === "fa";
    var kinds = fa ? FA_KINDS : EN_KINDS;
    var L = fa ? { ph: "دنبال چه می‌گردید؟ مثلاً compaction، تراکنش، ARPAC", none: "چیزی پیدا نشد.", hint: "درس‌ها، مفهوم‌ها، شبیه‌سازی‌ها، آزمایش‌ها و متریک‌های گزارش‌ها",
                   count: function (n, all) { return (all > n ? "بهترین " + digits(n) + " از " : "") + digits(all) + " نتیجه"; },
                   loading: "در حال بار کردن فهرست…", failed: "فهرست جست‌وجو بار نشد؛ scripts/build.py را اجرا کنید.", keys: "↑ ↓ جابه‌جایی · Enter باز کردن · Esc بستن", close_: "نتیجه‌ی نزدیک", label: "جست‌وجو در vault", close: "بستن" }
                 : { ph: "Search lessons, concepts, simulations, metrics", none: "No results.", hint: "Lessons, concepts, simulations, experiments and report metrics",
                   count: function (n, all) { return (all > n ? "Top " + n + " of " : "") + all + " results"; },
                   loading: "Loading the index…", failed: "The search index did not load; run scripts/build.py.", keys: "↑ ↓ move · Enter open · Esc close", close_: "Close matches", label: "Search the vault", close: "Close" };
    function digits(n) { return fa ? String(n).replace(/[0-9]/g, function (d) { return "۰۱۲۳۴۵۶۷۸۹"[d]; }) : String(n); }

    var dlg = document.createElement("dialog");
    dlg.className = "search-dialog";
    dlg.setAttribute("aria-label", L.label);
    dlg.innerHTML = '<div class="search-box"><span class="search-btn-icon" aria-hidden="true"></span>' +
      '<input type="search" role="combobox" aria-expanded="true" aria-controls="kv-results" aria-autocomplete="list" autocomplete="off" spellcheck="false">' +
      '<button class="btn search-close" type="button"></button></div>' +
      '<p class="search-status" aria-live="polite"></p><ul class="search-results" id="kv-results" role="listbox"></ul>' +
      '<p class="search-keys" aria-hidden="true"></p>';
    document.body.appendChild(dlg);
    var input = dlg.querySelector("input"), list = dlg.querySelector(".search-results"), status = dlg.querySelector(".search-status");
    input.placeholder = L.ph; input.setAttribute("aria-label", L.label);
    dlg.querySelector(".search-close").textContent = L.close;
    dlg.querySelector(".search-keys").textContent = L.keys;
    var items = null, active = -1, shown = [], timer = 0;

    function load() {
      if (items || window.KV_SEARCH_LOADING) return;
      if (window.KV_SEARCH) { prepare(); return; }
      window.KV_SEARCH_LOADING = true;
      status.textContent = L.loading;
      var s = document.createElement("script");
      s.src = root + "search-index.js";
      s.onload = function () { prepare(); run(); };
      s.onerror = function () { status.textContent = L.failed; window.KV_SEARCH_LOADING = false; };
      document.head.appendChild(s);
    }
    function prepare() {
      items = (window.KV_SEARCH || []).map(entry);
    }
    /* The part of a result's text to show: around the first searched word found only in the text, else its opening. */
    function excerpt(it, toks) {
      var SIZE = 180, LEAD = 50, at = -1, raw = it.text.toLowerCase();
      for (var i = 0; i < toks.length && at < 0; i++) {
        if (it.nt.indexOf(toks[i]) >= 0 || it.nx.indexOf(toks[i]) < 0) continue;
        at = raw.indexOf(toks[i]);
        if (at < 0) { // spelled differently (digits, ZWNJ): walk to the same place in the original
          var goal = it.nx.indexOf(toks[i]), seen = 0;
          for (at = 0; at < it.text.length && seen < goal; at++) seen += norm(it.text.charAt(at)).length;
        }
      }
      var from = at > LEAD ? it.text.indexOf(" ", at - LEAD) + 1 : 0;
      if (from > at) from = Math.max(at, 0); // no space before the word
      var to = from + SIZE < it.text.length ? Math.max(it.text.lastIndexOf(" ", from + SIZE), from + SIZE / 2) : it.text.length;
      return (from ? "… " : "") + it.text.slice(from, to) + (to < it.text.length ? " …" : "");
    }
    function run() {
      if (!items) return;
      var q = norm(input.value).trim();
      list.innerHTML = ""; active = -1; shown = [];
      input.removeAttribute("aria-activedescendant");
      if (!q) { status.textContent = L.hint; return; }
      var found = rank(items, q), hits = found.hits, toks = found.words;
      shown = hits.slice(0, 60);
      status.textContent = hits.length ? (found.close ? L.close_ + " · " : "") + L.count(shown.length, hits.length) : L.none;
      var frag = document.createDocumentFragment();
      shown.forEach(function (it, k) {
        var li = document.createElement("li");
        li.id = "kv-r" + k; li.setAttribute("role", "option"); li.className = "sr-" + it.kind;
        var a = document.createElement("a");
        a.href = root + it.url; a.tabIndex = -1;
        var head = document.createElement("span"); head.className = "sr-head";
        var kind = document.createElement("span"); kind.className = "sr-kind"; kind.textContent = kinds[it.kind] || it.kind;
        var title = document.createElement("span"); title.className = "sr-title"; title.textContent = it.title; title.dir = dirOf(it.title);
        head.appendChild(kind); head.appendChild(title);
        var ctx = document.createElement("span"); ctx.className = "sr-ctx"; ctx.textContent = it.ctx; ctx.dir = dirOf(it.ctx);
        a.appendChild(head); a.appendChild(ctx);
        if (it.text) { var tx = document.createElement("span"); tx.className = "sr-text"; tx.textContent = excerpt(it, toks); tx.dir = dirOf(it.text); a.appendChild(tx); }
        li.appendChild(a);
        li.addEventListener("mousemove", function () { if (active !== k) mark(k, false); });
        frag.appendChild(li);
      });
      list.appendChild(frag);
      if (shown.length) mark(0, false);
    }
    function mark(k, scroll) {
      var old = list.querySelector("[aria-selected='true']");
      if (old) old.removeAttribute("aria-selected");
      active = k;
      var li = document.getElementById("kv-r" + k);
      if (!li) return;
      li.setAttribute("aria-selected", "true");
      input.setAttribute("aria-activedescendant", li.id);
      if (scroll) li.scrollIntoView({ block: "nearest" });
    }
    function open() {
      if (dlg.open) return;
      dlg.showModal();
      input.select();
      load();
      if (items) run(); else if (!window.KV_SEARCH_LOADING) status.textContent = L.hint;
    }

    input.addEventListener("input", function () { clearTimeout(timer); timer = setTimeout(run, 80); });
    input.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown" && shown.length) { e.preventDefault(); mark(Math.min(shown.length - 1, active + 1), true); }
      else if (e.key === "ArrowUp" && shown.length) { e.preventDefault(); mark(Math.max(0, active - 1), true); }
      else if (e.key === "Enter" && active >= 0) {
        e.preventDefault();
        var a = document.querySelector("#kv-r" + active + " a");
        if (e.metaKey || e.ctrlKey) window.open(a.href); else location.href = a.href;
      }
    });
    dlg.querySelector(".search-close").addEventListener("click", function () { dlg.close(); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); }); /* the backdrop */
    /* a result inside this page (a lesson's other slide) only changes the hash: close the dialog */
    list.addEventListener("click", function () { setTimeout(function () { if (dlg.open) dlg.close(); }, 0); });
    Array.prototype.forEach.call(openers, function (b) { b.addEventListener("click", open); });
    document.addEventListener("keydown", function (e) {
      if ((e.key === "k" || e.key === "K") && (e.metaKey || e.ctrlKey) && !e.altKey) { e.preventDefault(); open(); }
      else if (e.key === "/" && !e.metaKey && !e.ctrlKey && !e.altKey && !typing(e.target)) { e.preventDefault(); open(); }
    });
  }

  document.addEventListener("DOMContentLoaded", function () {
    diagrams.init();
    quizzes();
    frames();
    review();
    mixedReview();
    search();
    var isLesson = document.body.classList.contains("lesson");
    if (isLesson) lesson();
    else { hubs(); diagrams.render(document); }
    /* a report page's map starts folded on a narrow screen, where it sits above the text */
    var map = document.querySelector(".report-nav details");
    if (map && window.matchMedia("(max-width: 900px)").matches) map.removeAttribute("open");
    reportSpy();
    /* the metric tree: open or fold every branch at once */
    Array.prototype.forEach.call(document.querySelectorAll(".mtree [data-mtree]"), function (b) {
      b.addEventListener("click", function () {
        var open = b.getAttribute("data-mtree") === "open";
        Array.prototype.forEach.call(b.closest(".mtree").querySelectorAll("details"), function (d) { d.open = open; });
      });
    });
    new MutationObserver(function () {
      all.forEach(sendTheme);
      diagrams.reset(isLesson ? document.querySelector(".slide:not([hidden])") : document);
    }).observe(document.documentElement, { attributes: true, attributeFilter: ["data-theme"] });
  });
})();

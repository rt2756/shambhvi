/* Vocabulary quiz — self-marking rounds of 10, built from the same files the flashcards
   use (content/vocab/manifest.json -> *.md), so a word added there is quizzed automatically.

   vocab-quiz.html          the hub: one row per level with known / learning / new counts
   vocab-quiz.html?l=<file> one round: answer, Submit, then marks + the right answer + why

   Question kinds (picked per word, easier ones while a word is new):
     meaning  "What does X mean?"            options: meanings of other words
     word     "Which word means …?"          options: other words
     blank    the example sentence, gapped   options: other words
     syn      "Closest in meaning to X?"     one trap is X's own opposite
     ant      "Opposite of X?"               one trap is X's own synonym
   Roots (a "### -bio- &nbsp; (life)" heading) get "what does it mean?" and "which word
   comes from it?". Distractors never come from the word's own synonym family, so two
   options can't both be right.

   Spaced repetition (light Leitner boxes) lives in localStorage "vocab-srs":
     { "w:curious": { b: box 0-5, d: day it is next due, k: 1 if marked known } }
   Right -> next box, due later (1, 3, 7, 14, 30 days); wrong -> box 0, due today.
   Box 4+ or "✓ I know this" counts as known; known words leave the rounds until all
   of a level is known. The current round is kept in "vquiz:<file>" so a reload keeps it. */
(function () {
  "use strict";

  var DIR = "content/vocab/";
  var ROUND = 10;
  var GAPS = [0, 1, 3, 7, 14, 30];   // days until due again, by box
  var KNOWN_BOX = 4;
  var SRS_KEY = "vocab-srs";

  function el(tag, cls, html) {
    var e = document.createElement(tag);
    if (cls) e.className = cls;
    if (html != null) e.innerHTML = html;
    return e;
  }
  function esc(s) {
    return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
  }
  // **bold** / *italic* -> HTML (the only markdown inside a field)
  function inline(s) {
    return esc(s).replace(/\*\*([^*]+)\*\*/g, "<strong>$1</strong>").replace(/\*([^*]+)\*/g, "<em>$1</em>");
  }
  function plain(s) { return String(s).replace(/\*+/g, "").trim(); }

  function load(key) {
    try { return JSON.parse(window.localStorage.getItem(key) || "null"); } catch (e) { return null; }
  }
  function save(key, v) {
    try { window.localStorage.setItem(key, JSON.stringify(v)); } catch (e) {}
  }
  function today() {
    var d = new Date();
    return Math.floor(Date.UTC(d.getFullYear(), d.getMonth(), d.getDate()) / 86400000);
  }

  function getText(url) {
    return fetch(url, { cache: "no-cache" }).then(function (r) {
      if (!r.ok) throw new Error(url + " " + r.status);
      return r.text();
    });
  }
  function showError(mount, err) {
    mount.innerHTML = '<div class="empty"><div class="big">📭</div>' +
      "<strong>Couldn’t load the words</strong>" +
      "Open the site with a local server (<code>python3 -m http.server</code>) or check the link.</div>";
    if (window.console) console.error("[vocab-quiz]", err);
  }

  /* ---------- reading the markdown ---------- */

  function list(s) {
    return (s || "").replace(/\.\s*$/, "").split(/[,;]/).map(function (x) {
      return x.replace(/\([^)]*\)/g, "").trim().toLowerCase();
    }).filter(function (x) { return x && !/^[—–\-]+$/.test(x); });
  }

  // -> { title, short, items:[{key, word, pos, meaning, example, syn[], ant[], root?, words?}] }
  function parse(md) {
    var title = (md.match(/^#\s+(.+)$/m) || [, "Words"])[1].trim();
    var items = [];
    md.split(/\n### /).slice(1).forEach(function (chunk) {
      var lines = chunk.split("\n");
      var head = lines[0].trim();
      var f = {};
      lines.forEach(function (ln) {
        var m = ln.match(/^>\s*\*\*(\w+):\*\*\s*(.*)$/);
        if (m) f[m[1].toLowerCase()] = m[2].trim();
      });
      var rootHead = head.match(/^(.+?)\s*&nbsp;\s*\(([^)]+)\)/);
      if (rootHead) {
        var words = [];
        (f.words || "").replace(/\*\*([^*]+)\*\*/g, function (_, w) { words.push(w.toLowerCase()); });
        items.push({ key: "r:" + rootHead[1], root: rootHead[1], word: rootHead[1],
          meaning: rootHead[2], words: words, wordsText: f.words || "", example: f.example || "" });
        return;
      }
      var pos = (chunk.match(/^\*([a-z ]+)\*\s*$/m) || [, ""])[1];
      if (!f.meaning) return;
      items.push({ key: "w:" + head.toLowerCase(), word: head, pos: pos, meaning: f.meaning,
        example: f.example || "", syn: list(f.synonyms), ant: list(f.antonyms) });
    });
    return { title: title, short: title.split(/\s[—–-]\s/)[0], items: items };
  }

  /* ---------- spaced repetition ---------- */

  function srs() { return load(SRS_KEY) || {}; }
  function isKnown(s) { return !!s && (s.k || s.b >= KNOWN_BOX); }
  function counts(items, S) {
    var c = { known: 0, learning: 0, fresh: 0 };
    items.forEach(function (it) {
      var s = S[it.key];
      if (isKnown(s)) c.known++; else if (s) c.learning++; else c.fresh++;
    });
    return c;
  }

  function shuffle(a) {
    for (var j = a.length - 1; j > 0; j--) {
      var k = Math.floor(Math.random() * (j + 1));
      var t = a[j]; a[j] = a[k]; a[k] = t;
    }
    return a;
  }

  // Due words first (weakest box first), then new words in list order (a little
  // shuffled so rounds vary), then words not yet due; known words only to fill up.
  function pickWords(items, S) {
    var t = today(), due = [], fresh = [], later = [], known = [];
    items.forEach(function (it) {
      var s = S[it.key];
      if (isKnown(s)) known.push(it);
      else if (!s) fresh.push(it);
      else if (s.d <= t) due.push(it);
      else later.push(it);
    });
    due.sort(function (a, b) { return S[a.key].b - S[b.key].b; });
    later.sort(function (a, b) { return S[a.key].d - S[b.key].d; });
    var pick = shuffle(due.slice(0, ROUND));
    pick = pick.concat(shuffle(fresh.slice(0, 3 * ROUND)).slice(0, ROUND - pick.length));
    pick = pick.concat(later.slice(0, ROUND - pick.length));
    pick = pick.concat(shuffle(known).slice(0, ROUND - pick.length));
    return shuffle(pick);
  }

  /* ---------- building questions ---------- */

  // Every word in the same synonym family as `it` (its synonyms, and the synonyms of any
  // entry sharing one) — none of these may be offered as a wrong answer.
  function family(set, all) {
    var out = {};
    Object.keys(set).forEach(function (w) { out[w] = 1; });
    all.forEach(function (e) {
      if (!e.syn) return;
      var group = [e.word.toLowerCase()].concat(e.syn);
      if (group.some(function (w) { return set[w]; })) group.forEach(function (w) { out[w] = 1; });
    });
    return out;
  }
  function setOf(arr) { var o = {}; arr.forEach(function (w) { o[w] = 1; }); return o; }
  function pickOne(a) { return a[Math.floor(Math.random() * a.length)]; }

  // up to n distinct values from pool, none in `ban` (lower-cased), none equal to each other
  function distract(pool, ban, n) {
    var out = [], seen = {};
    shuffle(pool.slice()).forEach(function (v) {
      var k = String(v).toLowerCase();
      if (out.length < n && !ban[k] && !seen[k]) { seen[k] = 1; out.push(v); }
    });
    return out;
  }

  function gapExample(it) {
    var m = it.example.match(/\*\*([^*]+)\*\*/);
    if (!m || m[1].toLowerCase() !== it.word.toLowerCase()) return null;
    return inline(it.example.replace(m[0], "@@GAP@@")).replace("@@GAP@@", "<span class=\"vq-gap\">______</span>");
  }

  function why(it) {
    if (it.root) {
      return "<strong>" + esc(it.root) + "</strong> means <em>" + esc(it.meaning) + "</em>. " +
        inline(it.wordsText);
    }
    var s = "<strong>" + esc(it.word) + "</strong>" + (it.pos ? " <em>(" + esc(it.pos) + ")</em>" : "") +
      ": " + inline(it.meaning);
    if (it.example) s += "<br>" + inline(it.example);
    if (it.syn.length) s += "<br>Similar: " + esc(it.syn.join(", ")) + ".";
    if (it.ant.length) s += " Opposite: " + esc(it.ant.join(", ")) + ".";
    return s;
  }

  // Root meanings that are too close to offer against each other ("see" vs "look").
  var CLOSE = [["see", "look", "watch"], ["write", "draw"], ["water", "sea"], ["earth", "land"],
    ["voice", "sound", "say", "speak", "call", "hear"], ["small", "tiny"], ["far", "distant"],
    ["not", "opposite", "without", "wrongly", "badly"], ["under", "below"], ["study", "one who"]];
  function meaningTags(m) {
    var tags = {}, low = m.toLowerCase();
    low.split(/[^a-z]+/).forEach(function (w) { if (w.length > 2 && w !== "the" && w !== "able") tags[w] = 1; });
    CLOSE.forEach(function (g, i) { if (g.some(function (w) { return low.indexOf(w) >= 0; })) tags["#" + i] = 1; });
    return tags;
  }
  function rootStems(root) {
    var out = [];
    root.split("/").forEach(function (part) {
      var st = part.replace(/[-\s]/g, "").toLowerCase();
      if (st) out.push(st.length > 4 ? st.slice(0, 4) : st);
    });
    return out;
  }

  function makeQuestion(it, items, box) {
    var others = items.filter(function (o) { return o !== it && !o.root === !it.root; });
    var q = { key: it.key, e: why(it) };

    if (it.root) {
      var stems = rootStems(it.root);
      var kinds = it.words.length ? ["meaning", "word"] : ["meaning"];
      var kind = pickOne(kinds);
      if (kind === "meaning") {
        q.t = "What does the word part <strong>" + esc(it.root) + "</strong> mean?";
        var mine = meaningTags(it.meaning);
        q.o = [it.meaning].concat(distract(others.filter(function (o) {
          var t = meaningTags(o.meaning);
          return !Object.keys(t).some(function (k) { return mine[k]; });
        }).map(function (o) { return o.meaning; }), setOf([it.meaning.toLowerCase()]), 3));
      } else {
        var ban = setOf(it.words);
        var pool = [];
        others.forEach(function (o) {
          o.words.forEach(function (w) {
            if (!stems.some(function (st) { return w.indexOf(st) >= 0; })) pool.push(w);
          });
        });
        q.t = "Which word is built from <strong>" + esc(it.root) + "</strong> (<em>" + esc(it.meaning) + "</em>)?";
        q.o = [pickOne(it.words)].concat(distract(pool, ban, 3));
      }
      return q;
    }

    var self = setOf([it.word.toLowerCase()].concat(it.syn));
    var fam = family(self, items);
    var opp = family(setOf(it.ant), items);
    var samePos = others.filter(function (o) { return o.pos === it.pos; });
    if (samePos.length < 6) samePos = others;

    var gapped = gapExample(it);
    var kinds = box < 2 ? ["meaning", "word", "meaning", "word"] : ["meaning", "word", "syn", "ant"];
    if (gapped) kinds.push("blank", box < 2 ? "word" : "blank");
    if (!it.syn.length) kinds = kinds.filter(function (k) { return k !== "syn"; });
    if (!it.ant.length) kinds = kinds.filter(function (k) { return k !== "ant"; });
    var kind = pickOne(kinds);

    if (kind === "meaning") {
      q.t = "What does <strong>" + esc(it.word) + "</strong> mean?";
      q.o = [plain(it.meaning)].concat(distract(
        samePos.filter(function (o) { return !fam[o.word.toLowerCase()]; }).map(function (o) { return plain(o.meaning); }),
        setOf([plain(it.meaning).toLowerCase()]), 3));
    } else if (kind === "word" || kind === "blank") {
      q.t = kind === "word"
        ? "Which word means: <em>" + inline(it.meaning) + "</em>"
        : "Which word fits the gap best?<br>" + gapped;
      q.o = [it.word].concat(distract(samePos.map(function (o) { return o.word; }), fam, 3));
    } else if (kind === "syn") {
      var trapS = it.ant.length ? [pickOne(it.ant)] : [];
      var poolS = [];
      samePos.forEach(function (o) { poolS = poolS.concat(o.syn); });
      q.t = "Which word is closest in meaning to <strong>" + esc(it.word) + "</strong>?";
      q.o = [pickOne(it.syn)].concat(trapS, distract(poolS, family(setOf([it.word.toLowerCase()].concat(it.syn, it.ant)), items), 3 - trapS.length));
    } else {
      var trapA = it.syn.length ? [pickOne(it.syn)] : [];
      var poolA = [];
      samePos.forEach(function (o) { poolA = poolA.concat(o.ant); });
      var banA = family(setOf(it.ant.concat(it.syn, [it.word.toLowerCase()])), items);
      Object.keys(opp).forEach(function (w) { banA[w] = 1; });
      q.t = "Which word is the <strong>opposite</strong> of <strong>" + esc(it.word) + "</strong>?";
      q.o = [pickOne(it.ant)].concat(trapA, distract(poolA, banA, 3 - trapA.length));
    }
    return q;
  }

  function makeRound(level) {
    var S = srs();
    return pickWords(level.items, S).map(function (it) {
      var q = makeQuestion(it, level.items, (S[it.key] || {}).b || 0);
      // remember where the right option (index 0) lands after shuffling
      var order = shuffle(q.o.map(function (_, i) { return i; }));
      q.o = order.map(function (i) { return q.o[i]; });
      q.a = order.indexOf(0);
      return q;
    });
  }

  /* ---------- pages ---------- */

  function loadLevels() {
    return fetch(DIR + "manifest.json", { cache: "no-cache" })
      .then(function (r) { if (!r.ok) throw new Error("manifest " + r.status); return r.json(); })
      .then(function (files) {
        return Promise.all(files.map(function (name) {
          return getText(DIR + name).then(function (md) {
            var lv = parse(md);
            lv.file = name.replace(/\.md$/, "");
            return lv;
          });
        }));
      });
  }

  function initHub(mount, levels) {
    var S = srs();
    mount.innerHTML = "";
    mount.appendChild(el("p", "test-intro",
      "Pick a level. Each round is <strong>10 questions</strong> on the words you most need: " +
      "ones you got wrong come back first, new ones next, and words you know well rest for a while. " +
      "A word counts as <strong>known</strong> after four right answers on different days, or when you tap " +
      "<em>✓ I know this</em>."));
    var listEl = el("div", "test-list");
    levels.forEach(function (lv) {
      var c = counts(lv.items, S);
      var row = el("div", "test-row");
      row.appendChild(el("div", "test-chapter")).textContent = lv.title;
      var bar = el("div", "vq-bar");
      var n = lv.items.length || 1;
      [["known", c.known], ["learning", c.learning]].forEach(function (p) {
        var seg = el("span", "vq-seg-" + p[0]);
        seg.style.width = (100 * p[1] / n) + "%";
        bar.appendChild(seg);
      });
      row.appendChild(bar);
      var info = el("div", "vq-counts");
      info.textContent = "✅ " + c.known + " known · 📖 " + c.learning + " learning · 🆕 " + c.fresh + " new · " + lv.items.length + " in all";
      row.appendChild(info);
      var round = load("vquiz:" + lv.file);
      var a = el("a", "test-btn vq-start");
      a.href = "vocab-quiz.html?l=" + encodeURIComponent(lv.file);
      var last = load("vquiz-last:" + lv.file);
      a.innerHTML = '<span class="test-name">' +
        (round && !round.done ? "▶ Continue round" : "▶ Start a round") + "</span>" +
        (last ? '<span class="test-score">last: ' + last.score + " / " + last.of + "</span>" : "");
      row.appendChild(a);
      listEl.appendChild(row);
    });
    mount.appendChild(listEl);

    var reset = el("button", "toggle-all vq-reset");
    reset.type = "button";
    reset.textContent = "Reset all quiz progress";
    var armed = false;
    reset.addEventListener("click", function () {
      if (!armed) { armed = true; reset.textContent = "Tap again to erase every score"; return; }
      try {
        Object.keys(window.localStorage).forEach(function (k) {
          if (k === SRS_KEY || k.indexOf("vquiz") === 0) window.localStorage.removeItem(k);
        });
      } catch (e) {}
      initHub(mount, levels);
    });
    var actions = el("div", "test-actions");
    actions.appendChild(reset);
    mount.appendChild(actions);
  }

  function initRound(mount, level) {
    var key = "vquiz:" + level.file;
    var state = load(key);
    if (!state || !state.qs || !state.qs.length) {
      state = { qs: makeRound(level), answers: {} };
      save(key, state);
    }
    var Q = state.qs;
    var byKey = {};
    level.items.forEach(function (it) { byKey[it.key] = it; });

    document.title = level.short + " — vocabulary quiz";
    var h = document.getElementById("vq-title");
    if (h) h.textContent = level.short + " quiz";

    mount.innerHTML = "";
    mount.appendChild(el("p", "test-intro",
      "<strong>" + esc(level.title) + "</strong> · " + Q.length +
      " questions · 1 mark each · no time limit. Answers save as you go. " +
      "Press <strong>Submit</strong> to see your marks and what every word means."));
    var result = el("div", "test-result");
    result.hidden = true;
    mount.appendChild(result);

    var form = el("form", "test-form");
    form.addEventListener("submit", function (e) { e.preventDefault(); });
    Q.forEach(function (q, i) {
      var card = el("div", "qcard tq");
      card.appendChild(el("span", "qnum")).textContent = i + 1;
      var body = el("div", "qbody");
      body.appendChild(el("p", "tq-text", q.t));
      q.o.forEach(function (opt, pos) {
        var label = el("label", "opt");
        var input = el("input");
        input.type = "radio"; input.name = "q" + i; input.value = pos;
        if (String(state.answers[i]) === String(pos)) input.checked = true;
        label.appendChild(input);
        label.appendChild(el("span", "opt-text", "(" + "abcd"[pos] + ") " + esc(opt)));
        body.appendChild(label);
      });
      body.appendChild(el("div", "fb"));
      card.appendChild(body);
      form.appendChild(card);
    });
    mount.appendChild(form);

    var bar = el("div", "test-actions");
    var progress = el("span", "test-progress");
    var submitBtn = el("button", "test-submit");
    submitBtn.type = "button"; submitBtn.textContent = "Submit";
    var nextBtn = el("button", "test-submit");
    nextBtn.type = "button"; nextBtn.textContent = "Next round →"; nextBtn.hidden = true;
    var hubLink = el("a", "toggle-all"); hubLink.href = "vocab-quiz.html"; hubLink.textContent = "← All levels";
    var cards = el("a", "toggle-all"); cards.href = "vocabulary.html"; cards.textContent = "🔤 Flashcards";
    bar.appendChild(progress); bar.appendChild(submitBtn); bar.appendChild(nextBtn);
    bar.appendChild(hubLink); bar.appendChild(cards);
    mount.appendChild(bar);

    function collect() {
      var answers = {};
      Q.forEach(function (q, i) {
        var c = form.querySelector('input[name="q' + i + '"]:checked');
        if (c) answers[i] = c.value;
      });
      return answers;
    }
    function syncProgress() {
      progress.textContent = "Answered " + Object.keys(state.answers).length + " / " + Q.length;
    }

    function knownButton(q) {
      var S = srs(), s = S[q.key] || { b: 0, d: today() };
      var btn = el("button", "vq-known");
      btn.type = "button";
      function sync() {
        var k = !!(S[q.key] && S[q.key].k);
        btn.textContent = k ? "✓ Marked as known — tap to undo" : "✓ I know this — stop quizzing me";
        btn.classList.toggle("on", k);
      }
      btn.addEventListener("click", function () {
        S = srs(); s = S[q.key] || { b: 0, d: today() };
        if (s.k) delete s.k; else s.k = 1;
        S[q.key] = s; save(SRS_KEY, S); sync();
      });
      sync();
      return btn;
    }

    function mark(fresh) {
      var score = 0, blank = 0, S = srs(), t = today();
      Q.forEach(function (q, i) {
        var card = form.children[i], fb = card.querySelector(".fb");
        var given = state.answers[i];
        var ok = given != null && String(given) === String(q.a);
        if (given == null) blank++;
        if (ok) score++;
        if (fresh && byKey[q.key]) {
          var s = S[q.key] || { b: 0, d: t };
          s.b = ok ? Math.min(s.b + 1, GAPS.length - 1) : 0;
          s.d = t + GAPS[s.b];
          S[q.key] = s;
        }
        card.classList.add(ok ? "right" : "wrong");
        fb.innerHTML =
          (ok ? '<b class="ok">✓ Correct · 1 mark</b>'
              : '<b class="bad">✗ ' + (given == null ? "Not answered" : "Wrong") + " · 0 marks</b>") +
          '<div class="fb-answer">Answer: <strong>(' + "abcd"[q.a] + ") " + esc(q.o[q.a]) + "</strong></div>" +
          '<div class="fb-why"><strong>Why:</strong> ' + q.e + "</div>";
        if (ok) fb.appendChild(knownButton(q));
      });
      if (fresh) save(SRS_KEY, S);
      Array.prototype.forEach.call(form.querySelectorAll("input"), function (x) { x.disabled = true; });
      var pct = Math.round(100 * score / Q.length);
      var cheer = pct === 100 ? "Perfect! 🌟" : pct >= 80 ? "Great work! 🎉" :
                  pct >= 50 ? "Good try — the red ones will come back soon." :
                              "Read each meaning below — these words will come back in the next rounds.";
      var c = counts(level.items, S);
      result.innerHTML = '<div class="test-marks">' + score + " / " + Q.length + "</div>" +
        "<div>" + cheer + (blank ? " · Left blank: " + blank : "") + "</div>" +
        '<div class="vq-counts">' + esc(level.short) + ": ✅ " + c.known + " known · 📖 " + c.learning +
        " learning · 🆕 " + c.fresh + " new</div>";
      result.hidden = false;
      submitBtn.hidden = true; nextBtn.hidden = false;
      progress.textContent = "Marks: " + score + " / " + Q.length;
      state.done = true; state.score = score;
      save(key, state);
      save("vquiz-last:" + level.file, { score: score, of: Q.length });
      if (fresh) result.scrollIntoView({ behavior: "smooth", block: "center" });
    }

    function onEdit() {
      if (state.done) return;
      state.answers = collect();
      save(key, state);
      syncProgress();
    }
    form.addEventListener("change", onEdit);
    submitBtn.addEventListener("click", function () {
      if (state.done) return;
      state.answers = collect();
      mark(true);
    });
    nextBtn.addEventListener("click", function () {
      save(key, null);
      initRound(mount, level);
      window.scrollTo(0, 0);
    });

    syncProgress();
    if (state.done) mark(false);
  }

  function init() {
    var mount = document.getElementById("vquiz");
    if (!mount) return;
    var want = (new URLSearchParams(location.search).get("l") || "").replace(/[^a-z0-9.\-]/gi, "");
    loadLevels().then(function (levels) {
      var lv = levels.filter(function (x) { return x.file === want; })[0];
      if (lv) initRound(mount, lv); else initHub(mount, levels);
    }).catch(function (err) { showError(mount, err); });
  }
  // exposed for tools/check_vocab_quiz (headless round-building check)
  window.VocabQuiz = { parse: parse, makeQuestion: makeQuestion, family: family };
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init);
  else init();
})();

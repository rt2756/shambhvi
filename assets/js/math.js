/* Typeset maths for the class 11–12 pages (KaTeX, loaded only when a page asks for it).
   Write $...$ for maths inside a line and $$...$$ for maths on its own line; \$ is a plain dollar.
   Chemistry: $\ce{H2SO4}$, $\ce{2H2 + O2 -> 2H2O}$ (KaTeX's mhchem add-on sets the small numbers).
     SiteMath.hide(text)   before Markdown runs: swaps each formula for a token, so Markdown can't
                           touch its _ * \ or |
     SiteMath.show(html)   after: turns tokens into <span class="tex"> holding the raw formula
     SiteMath.render(el)   typesets every .tex span inside el (call it when el becomes visible)
   KaTeX 0.16.11 and mhchem are kept in assets/vendor/katex/, so no other site is needed.
   If they can't load, the raw formula stays readable. */
(function () {
  "use strict";
  var DIR = "assets/vendor/katex/";
  var RE = /\\\$|\$\$([\s\S]+?)\$\$|\$((?:\\[\s\S]|[^$\\\n])+?)\$/g;
  document.documentElement.classList.add("has-math");   // style.css: wrapping table cells
  var store = [], loading = null;

  function esc(s) {
    return s.replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function hide(text) {
    return String(text).replace(RE, function (all, block, inline) {
      if (all === "\\$") return "$";
      store.push({ tex: (block || inline).trim(), block: !!block });
      return "" + (store.length - 1) + "";
    });
  }
  function show(html) {
    return html.replace(/(\d+)/g, function (_, i) {
      var f = store[+i];
      return '<span class="tex"' + (f.block ? ' data-block="1"' : "") + ">" + esc(f.tex) + "</span>";
    });
  }
  function load() {
    if (loading) return loading;
    loading = new Promise(function (resolve, reject) {
      var css = document.createElement("link");
      css.rel = "stylesheet"; css.href = DIR + "katex.min.css";
      document.head.appendChild(css);
      function script(file, next) {
        var js = document.createElement("script");
        js.src = DIR + file;
        js.onload = next; js.onerror = reject;
        document.head.appendChild(js);
      }
      script("katex.min.js", function () { script("mhchem.min.js", resolve); });
    });
    return loading;
  }
  // A line can break on either side of a formula, leaving a full stop or bracket alone. Move punctuation
  // that touches a formula into its first or last unbreakable piece.
  function stick(s) {
    var bases = s.querySelectorAll(".katex-html > .base"), prev = s.previousSibling, next = s.nextSibling, m;
    if (!bases.length) return;
    function piece(text) { var p = document.createElement("span"); p.className = "tex-punct"; p.textContent = text; return p; }
    if (next && next.nodeType === 3 && (m = /^[.,;:!?)\]\u2019\u201d]+/.exec(next.data))) {
      bases[bases.length - 1].appendChild(piece(m[0])); next.data = next.data.slice(m[0].length);
    }
    if (prev && prev.nodeType === 3 && (m = /[(\[\u2018\u201c]+$/.exec(prev.data))) {
      bases[0].insertBefore(piece(m[0]), bases[0].firstChild); prev.data = prev.data.slice(0, -m[0].length);
    }
  }
  function render(root) {
    if (!root.querySelector(".tex")) return Promise.resolve();
    return load().then(function () {
      Array.prototype.forEach.call(root.querySelectorAll(".tex"), function (s) {
        var block = s.dataset.block === "1";
        window.katex.render(s.textContent, s, { displayMode: block, throwOnError: false, errorColor: "#cc0001", strict: "ignore" });
        s.className = block ? "tex-done tex-block" : "tex-done";
        if (!block) stick(s);
      });
    }).catch(function (e) { if (window.console) console.error("[math]", e); });
  }
  window.SiteMath = { hide: hide, show: show, render: render };
})();

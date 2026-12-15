/* Typeset maths for the class 11–12 pages (KaTeX, loaded only when a page asks for it).
   Write $...$ for maths inside a line and $$...$$ for maths on its own line; \$ is a plain dollar.
   Chemistry: $\ce{H2SO4}$, $\ce{2H2 + O2 -> 2H2O}$ (KaTeX's mhchem add-on sets the small numbers).
     SiteMath.hide(text)   before Markdown runs: swaps each formula for a token, so Markdown can't
                           touch its _ * \ or |
     SiteMath.show(html)   after: turns tokens into <span class="tex"> holding the raw formula
     SiteMath.render(el)   typesets every .tex span inside el (call it when el becomes visible)
   If KaTeX can't load (offline), the raw formula stays readable. */
(function () {
  "use strict";
  var CDN = "https://cdn.jsdelivr.net/npm/katex@0.16.11/dist/";
  var JS_HASH = "sha384-7zkQWkzuo3B5mTepMUcHkMB5jZaolc2xDwL6VFqjFALcbeS9Ggm/Yr2r3Dy4lfFg";
  var CSS_HASH = "sha384-nB0miv6/jRmo5UMMR1wu3Gz6NLsoTkbqJghGIsx//Rlm+ZU03BU6SQNC66uf4l5+";
  var CHEM_HASH = "sha384-ifpG+NlgMq0kvOSGqGQxW1mJKpjjMDmZdpKGq3tbvD3WPhyshCEEYClriK/wRVU0";
  var RE = /\\\$|\$\$([\s\S]+?)\$\$|\$((?:\\[\s\S]|[^$\\\n])+?)\$/g;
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
      css.rel = "stylesheet"; css.href = CDN + "katex.min.css";
      css.integrity = CSS_HASH; css.crossOrigin = "anonymous";
      document.head.appendChild(css);
      function script(file, hash, next) {
        var js = document.createElement("script");
        js.src = CDN + file; js.integrity = hash; js.crossOrigin = "anonymous";
        js.onload = next; js.onerror = reject;
        document.head.appendChild(js);
      }
      script("katex.min.js", JS_HASH, function () { script("contrib/mhchem.min.js", CHEM_HASH, resolve); });
    });
    return loading;
  }
  function render(root) {
    if (!root.querySelector(".tex")) return Promise.resolve();
    return load().then(function () {
      Array.prototype.forEach.call(root.querySelectorAll(".tex"), function (s) {
        var block = s.dataset.block === "1";
        window.katex.render(s.textContent, s, { displayMode: block, throwOnError: false, errorColor: "#cc0001", strict: "ignore" });
        s.className = block ? "tex-done tex-block" : "tex-done";
      });
    }).catch(function (e) { if (window.console) console.error("[math]", e); });
  }
  window.SiteMath = { hide: hide, show: show, render: render };
})();

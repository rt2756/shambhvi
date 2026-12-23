#!/usr/bin/env python3
"""Check the chapter-test data files: structure + answer keys.

    python3 tools/check_tests.py            # every class
    python3 tools/check_tests.py 7          # one class
    python3 tools/check_tests.py grammar    # the class-free grammar set
    python3 tools/check_tests.py grammar-early  # the class 2-4 English set
    python3 tools/check_tests.py 7-science  # one class's science tests
    python3 tools/check_tests.py 11-physics # class 11-12 also have <N>-physics and <N>-chemistry

Structure: every file in the manifest exists, has 4 tests of 10 questions, each question is
either multiple choice ("o", right answer first, no duplicate options) or numeric ("n"), and
has an explanation ("e"). Class 11-12 questions may also have "m" (the first m options are all
right), "tol" (allowed error for "n"), "p" + "pn" (a passage shared by pn questions), and
"img" + "alt" / "pimg" + "palt" (a figure under the question / passage; the file must exist).

Answer keys: a question may carry "k" — a Python formula for its answer (F = Fraction).
The script works it out and compares it with "n", or with the number at the start of the
right option. So a wrong key, or a slip while editing, is caught here rather than in a test.
"""
import glob, json, math, os, re, sys
from fractions import Fraction as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import jee_lint

def lead_number(s):
    """'−3', '₹1,250', '2 3/4 m', '3/8', '12.5%' -> Fraction, else None."""
    s = re.sub(r"<[^>]+>", "", str(s)).replace("−", "-").replace("₹", "").replace(",", "").strip()
    for glyph, frac in (("½", "1/2"), ("¼", "1/4"), ("¾", "3/4"), ("⅓", "1/3"), ("⅔", "2/3")):   # '1½' -> '1 1/2'
        s = re.sub(r"(\d)" + glyph, r"\1 " + frac, s).replace(glyph, frac)
    m = re.match(r"^(-?\d+) (\d+)/(\d+)", s)
    if m:
        w = int(m.group(1)); f = F(int(m.group(2)), int(m.group(3)))
        return w - f if m.group(1).startswith("-") else w + f
    m = re.match(r"^(-?\d+(?:\.\d+)?)\s*/\s*(\d+)", s)
    if m:
        return F(m.group(1)) / int(m.group(2))
    m = re.match(r"^-?\d+(?:\.\d+)?", s) or re.search(r"\d+(?:\.\d+)?", s)   # else: first number in the text
    return F(m.group(0)) if m else None

def check_jee_fields(q, qi, count, where, problems, jee):
    """The extra class 11-12 fields: m, tol, p/pn, a formula for every number answer, and correct notation."""
    used = [k for k in ("m", "tol", "p", "pn", "img", "alt", "pimg", "palt") if k in q]
    if used and not jee: problems.append(f"{where}: {used} only allowed in class 11-12 tests")
    if "m" in q and ("o" not in q or not isinstance(q["m"], int) or not 1 <= q["m"] <= len(q["o"])):
        problems.append(f"{where}: m must count right options among o")
    if "m" in q and "k" in q: problems.append(f"{where}: k can't check a question with m")
    if "tol" in q and ("n" not in q or not 0 < q["tol"] <= max(0.5, abs(q["n"]) * 0.05)):
        problems.append(f"{where}: tol needs n, and must be small")
    if ("p" in q) != ("pn" in q): problems.append(f"{where}: p and pn go together")
    if "pn" in q and not 1 <= q["pn"] <= count - qi + 1: problems.append(f"{where}: pn runs past the last question")
    for src, alt in (("img", "alt"), ("pimg", "palt")):
        if (src in q) != (alt in q): problems.append(f"{where}: {src} and {alt} go together")
        if src in q:
            if not re.fullmatch(r"assets/img/class1[12]/[\w./-]+\.svg", q[src]): problems.append(f"{where}: {src} must be an SVG under assets/img/class<N>/")
            elif not os.path.exists(os.path.join(ROOT, q[src])): problems.append(f"{where}: {src} not found: {q[src]}")
            if "$" in str(q.get(alt, "")) or not str(q.get(alt, "")).strip(): problems.append(f"{where}: {alt} must be plain words")
    if "pimg" in q and "p" not in q: problems.append(f"{where}: pimg needs p")
    if jee:
        if "n" in q and "k" not in q: problems.append(f"{where}: a number answer needs k, a formula that recomputes it")
        for part in [q.get("t", ""), q.get("e", ""), q.get("p", "")] + list(q.get("o", [])):
            problems += [f"{where}: {p}" for p in jee_lint.lint(str(part), q.get("ub", False))]
            if "**" in str(part): problems.append(f"{where}: ** shows as asterisks in a test; use <b>...</b>")
        # options are shuffled on the page, so an explanation can't point at one by its place
        place = re.search(r"\b(the|in the) (first|second|third|fourth|last)( one| two| three| option| statement| choice)s?\b|\bthe last (system|set|pair|graph|matrix|function|reaction|compound|list|formula|expression)\b|\boption [A-D]\b|<b>[1-4](, [1-4])*( and [1-4])?:", str(q.get("e", "")), re.I)
        if "o" in q and place: problems.append(f"{where}: explanation says {place.group(0)!r}, but options are shuffled; name the option's content")

def check_file(path, problems):
    name = os.path.relpath(path, ROOT)
    jee = bool(re.search(r"class1[12]/", name.replace(os.sep, "/")))
    data = json.load(open(path, encoding="utf-8"))
    checked = 0
    if not data.get("title"): problems.append(f"{name}: no title")
    tests = data.get("tests", [])
    if len(tests) != 4: problems.append(f"{name}: {len(tests)} tests, want 4")
    for ti, test in enumerate(tests, 1):
        qs = test.get("q", [])
        if len(qs) != 10: problems.append(f"{name} T{ti}: {len(qs)} questions, want 10")
        for qi, q in enumerate(qs, 1):
            where = f"{name} T{ti} Q{qi}"
            if not q.get("t") or not q.get("e"): problems.append(f"{where}: missing t or e")
            check_jee_fields(q, qi, len(qs), where, problems, jee)
            if "o" in q:
                o = q["o"]
                if not 2 <= len(o) <= 4: problems.append(f"{where}: {len(o)} options")
                if len(set(o)) != len(o): problems.append(f"{where}: duplicate options {o}")
                target = lead_number(o[0])
            elif "n" in q:
                target = F(str(q["n"]))
            else:
                problems.append(f"{where}: needs o or n"); continue
            if "k" in q:
                try:
                    got = eval(q["k"], {"F": F, "math": math, "__builtins__": {"abs": abs, "round": round, "sum": sum, "min": min, "max": max, "sorted": sorted, "len": len, "pow": pow, "int": int, "range": range, "all": all, "str": str, "set": set}})
                except Exception as ex:
                    problems.append(f"{where}: k failed: {ex}"); continue
                if target is None:
                    problems.append(f"{where}: k given but option has no number: {q['o'][0]!r}")
                elif "tol" in q:
                    if abs(float(got) - float(target)) > q["tol"]: problems.append(f"{where}: key says {target}, formula gives {got}")
                elif (F(str(round(got, 9))) if isinstance(got, float) else F(got)) != target:   # floats come from square roots
                    problems.append(f"{where}: key says {target}, formula gives {got}")
                checked += 1
    return sum(len(t.get("q", [])) for t in tests), checked

def main():
    # a set is a class number (content/class<N>/tests) or a class-free name (content/<name>/tests)
    # a subject set is "<N>-science", "<N>-physics" or "<N>-chemistry" (content/class<N>/<subject>-tests)
    sets = sys.argv[1:] or sorted(
        re.search(r"content/(?:class)?([^/]+)/tests", d.replace(os.sep, "/")).group(1)
        for d in glob.glob(os.path.join(ROOT, "content/*/tests"))) + sorted(
        "-".join(re.search(r"content/class(\d+)/(\w+)-tests", d.replace(os.sep, "/")).groups())
        for d in glob.glob(os.path.join(ROOT, "content/class*/*-tests")))
    problems, total, checked = [], 0, 0
    for c in sets:
        sub = re.fullmatch(r"(\d+)-(science|physics|chemistry)", c)
        label = f"class{sub.group(1)}/{sub.group(2)}-tests" if sub else (f"class{c}/tests" if c.isdigit() else f"{c}/tests")
        d = os.path.join(ROOT, f"content/{label}")
        manifest = json.load(open(os.path.join(d, "manifest.json")))
        on_disk = {os.path.basename(p) for p in glob.glob(os.path.join(d, "*.json"))
                   if not os.path.basename(p).startswith("manifest")}   # manifest-class<N>.json are per-class views
        for extra in sorted(on_disk - set(manifest)): problems.append(f"{label}: {extra} not in manifest")
        for f in manifest:
            p = os.path.join(d, f)
            if not os.path.exists(p): problems.append(f"{label}: manifest lists missing {f}"); continue
            try:
                n, k = check_file(p, problems); total += n; checked += k
            except json.JSONDecodeError as ex:
                problems.append(f"{label}/{f}: bad JSON: {ex}")
    for p in problems: print("✗", p)
    print(f"{total} questions, {checked} answer keys recomputed, {len(problems)} problems")
    sys.exit(1 if problems else 0)

if __name__ == "__main__":
    main()

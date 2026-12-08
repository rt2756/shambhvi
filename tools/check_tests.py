#!/usr/bin/env python3
"""Check the chapter-test data files: structure + answer keys.

    python3 tools/check_tests.py            # every class
    python3 tools/check_tests.py 7          # one class
    python3 tools/check_tests.py grammar    # the class-free grammar set
    python3 tools/check_tests.py grammar-early  # the class 2-4 English set
    python3 tools/check_tests.py 7-science  # one class's science tests

Structure: every file in the manifest exists, has 4 tests of 10 questions, each question is
either multiple choice ("o", right answer first, no duplicate options) or numeric ("n"), and
has an explanation ("e").

Answer keys: a question may carry "k" — a Python formula for its answer (F = Fraction).
The script works it out and compares it with "n", or with the number at the start of the
right option. So a wrong key, or a slip while editing, is caught here rather than in a test.
"""
import glob, json, math, os, re, sys
from fractions import Fraction as F

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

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

def check_file(path, problems):
    name = os.path.relpath(path, ROOT)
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
                elif (F(str(round(got, 9))) if isinstance(got, float) else F(got)) != target:   # floats come from square roots
                    problems.append(f"{where}: key says {target}, formula gives {got}")
                checked += 1
    return sum(len(t.get("q", [])) for t in tests), checked

def main():
    # a set is a class number (content/class<N>/tests) or a class-free name (content/<name>/tests)
    # a science set is "<N>-science" (content/class<N>/science-tests)
    sets = sys.argv[1:] or sorted(
        re.search(r"content/(?:class)?([^/]+)/tests", d.replace(os.sep, "/")).group(1)
        for d in glob.glob(os.path.join(ROOT, "content/*/tests"))) + sorted(
        re.search(r"content/class(\d+)/science-tests", d.replace(os.sep, "/")).group(1) + "-science"
        for d in glob.glob(os.path.join(ROOT, "content/class*/science-tests")))
    problems, total, checked = [], 0, 0
    for c in sets:
        sci = re.fullmatch(r"(\d+)-science", c)
        label = f"class{sci.group(1)}/science-tests" if sci else (f"class{c}/tests" if c.isdigit() else f"{c}/tests")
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

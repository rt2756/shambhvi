#!/usr/bin/env python3
"""Add a finished class 11-12 chapter to the shared lists, safely when several sessions run at once.

    python3 tools/jee_add.py class11/math/10.conic-sections CHECK EXERCISES "what was counted"

Puts <name>.md in the notes manifest and <name>.json in the tests manifest (sorted by chapter number,
only if the file exists), and sets the chapter's line in tools/notes_coverage.json. Run it again to update.
Never edit those three files by hand while other sessions are working.
"""
import fcntl, json, os, re, sys
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))


def add_to(manifest, name):
    items = json.load(open(manifest, encoding="utf-8"))
    if name not in items: items.append(name)
    items.sort(key=lambda f: int(f.split(".")[0]))
    with open(manifest, "w", encoding="utf-8") as out: out.write(json.dumps(items, indent=2, ensure_ascii=False) + "\n")


def main():
    if len(sys.argv) != 5: sys.exit(__doc__)
    path, check, exercises, book = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
    m = re.fullmatch(r"(class1[12])/(math|physics|chemistry)/(\d+\.[a-z0-9-]+)", path)
    if not m: sys.exit(f"bad chapter path: {path}")
    cls, subject, name = m.groups()
    tests = "tests" if subject == "math" else subject + "-tests"
    os.makedirs(os.path.join(ROOT, "tmp"), exist_ok=True)
    with open(os.path.join(ROOT, "tmp", "jee_add.lock"), "w") as lock:
        fcntl.flock(lock, fcntl.LOCK_EX)
        for folder, ext in ((subject, ".md"), (tests, ".json")):
            base = os.path.join(ROOT, "content", cls, folder)
            if os.path.exists(os.path.join(base, name + ext)): add_to(os.path.join(base, "manifest.json"), name + ext)
            else: print(f"note: {cls}/{folder}/{name}{ext} does not exist yet, so it is not listed")
        cov = os.path.join(ROOT, "tools", "notes_coverage.json")
        data = json.load(open(cov, encoding="utf-8"))
        data[path + ".md"] = {"check": check, "exercises": exercises, "book": book}
        lines = [f"  {json.dumps(k, ensure_ascii=False)}: {json.dumps(v, ensure_ascii=False)}" for k, v in data.items()]
        with open(cov, "w", encoding="utf-8") as out: out.write("{\n" + ",\n".join(lines) + "\n}\n")
    print("added", path)


if __name__ == "__main__":
    main()

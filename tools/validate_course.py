"""Maintainer check for the whole course: python tools/validate_course.py

For every lesson: required files exist; the STARTER fails check.py with the documented score
(tools/expected.json); the REFERENCE SOLUTION (solution/ copied over the lab) passes with a
full score; relative Markdown links resolve; no key-like strings are committed.
Standard library only. Pass --links to also open external URLs (needs network).

The labs of module E10 need packages. Without them, everything about E10 is checked except running
its labs, and the last line says so. To run them: install e10-*/*/lab/requirements.txt, then
python tools/validate_course.py --e10 [number ...]   (only E10; for example --e10 01 04)
"""
import concurrent.futures, json, os, pathlib, re, shutil, subprocess, sys, tempfile

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXPECTED = json.loads((ROOT / "tools" / "expected.json").read_text(encoding="utf-8"))
REQUIRED = ["README.md", "exercises.md", "solutions.md", "lab/README.md", "lab/check.py", "lab/requirements.txt"]  # and lab/fakellm.py, except in E10
E10 = "--e10" in sys.argv
PICK = [a for a in sys.argv[1:] if re.fullmatch(r"\d\d", a)]
not_run = []
IGN = shutil.ignore_patterns("__pycache__", "*.pyc")
bad = []


def fail(msg):
    bad.append(msg)
    print("FAIL", msg)


def run_check(d):
    r = subprocess.run([sys.executable, "-B", "check.py"], cwd=d, capture_output=True, text=True, encoding="utf-8", errors="replace", timeout=300)
    m = re.findall(r"Score: (\d+)/(\d+)", r.stdout)
    return r.returncode, (tuple(map(int, m[-1])) if m else None)


lessons = sorted(p.parent.parent for p in ROOT.glob("e[01]*/*/lab/check.py")) + sorted(p.parent.parent for p in ROOT.glob("capstone/lab/check.py"))
found = {str(p.relative_to(ROOT)).replace("\\", "/") for p in lessons}
if found != set(EXPECTED):
    fail(f"lessons on disk differ from tools/expected.json: {sorted(found ^ set(EXPECTED))}")


def check_lesson(les):
    rel = str(les.relative_to(ROOT)).replace("\\", "/")
    tools = rel.startswith("e10")  # needs packages
    req = REQUIRED + ([] if tools else ["lab/fakellm.py"]) if rel != "capstone" else ["README.md", "lab/README.md", "lab/check.py", "lab/fakellm.py", "solutions.md"]
    for f in req:
        if not (les / f).exists():
            fail(f"{rel}: missing {f}")
    if not (les / "solution").is_dir():
        fail(f"{rel}: missing solution/")
        return
    # every score written in the lesson must match the real number of checks
    total = (EXPECTED.get(rel) or [0, 0])[1]
    for md in (les / "README.md", les / "lab" / "README.md", les / "solutions.md"):
        text = md.read_text(encoding="utf-8")
        for a, b in re.findall(r"(?:Score:|until|passes with)\W*(\d+)/(\d+)", text):
            if a in ("0", b) and int(b) != total:  # 4/5 can be an example of a judge's reply
                fail(f"{rel}: {md.name} says {a}/{b}, but the lab has {total} checks")
    # solutions.md repeats the reference files: the two copies must be the same
    notes = (les / "solutions.md").read_text(encoding="utf-8")
    for src in sorted((les / "solution").iterdir()):
        if src.is_file() and src.read_text(encoding="utf-8").strip() not in notes:
            fail(f"{rel}: solutions.md does not contain the current solution/{src.name}")
    if tools != E10 or E10 and PICK and les.name[:2] not in PICK:
        not_run.append(rel)
        return
    tmp = pathlib.Path(tempfile.mkdtemp(prefix="vc_"))
    try:
        lab = tmp / "lab"
        shutil.copytree(les / "lab", lab, ignore=IGN)
        code, got = run_check(lab)
        exp = tuple(EXPECTED.get(rel) or ())
        ok = code != 0 and got == exp
        print("ok  " if ok else "FAIL", rel, "starter", got, "expected", exp)
        if not ok:
            bad.append(rel + " starter")
        shutil.copytree(les / "solution", lab, ignore=IGN, dirs_exist_ok=True)
        code, got = run_check(lab)
        ok = code == 0 and got and got[0] == got[1] == exp[1]
        print("ok  " if ok else "FAIL", rel, "reference", got)
        if not ok:
            bad.append(rel + " reference")
    finally:
        shutil.rmtree(tmp, ignore_errors=True)


with concurrent.futures.ThreadPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
    list(pool.map(check_lesson, lessons))



def anchors(md):
    """The #names GitHub gives to the headings of a file."""
    text = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8", errors="replace"), flags=re.S)
    names = set(re.findall(r"<a (?:id|name)=\"([^\"]+)\"", text))
    for h in re.findall(r"^#{1,6} +(.+?) *$", text, re.M):
        h = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", h).lower()
        name = re.sub(r"[^\w\- ]", "", h).replace(" ", "-")
        n = 0
        while (name if n == 0 else f"{name}-{n}") in names:
            n += 1
        names.add(name if n == 0 else f"{name}-{n}")
    return names


link = re.compile(r"\[[^\]]*\]\(([^)#\s]*)(#[^)\s]*)?\)")
for md in ROOT.rglob("*.md"):
    if ".git" in md.parts or md.parts[-3:-1] == ("study", "src"):  # sources of built pages: their links fit the built page
        continue
    body = re.sub(r"```.*?```", "", md.read_text(encoding="utf-8", errors="replace"), flags=re.S)  # code is not links
    for t, name in link.findall(body):
        if re.match(r"[a-z]+:", t):
            continue
        goal = md.parent / t if t else md
        if not goal.exists():
            fail(f"broken link {md.relative_to(ROOT)} -> {t}")
        elif name and goal.suffix == ".md" and name[1:] not in anchors(goal):
            fail(f"no such heading {md.relative_to(ROOT)} -> {t}{name}")

pat = re.compile(r"(sk-[A-Za-z0-9]{16,}|AKIA[0-9A-Z]{12,}|ghp_[A-Za-z0-9]{20,}|BEGIN (RSA|OPENSSH|PRIVATE))")
for f in ROOT.rglob("*"):
    if f.is_dir() or ".git" in f.parts or f.suffix in (".pyc", ".png"):
        continue
    for line in f.read_text(encoding="utf-8", errors="ignore").splitlines():
        if pat.search(line) and "FAKE" not in line.upper():
            fail(f"key-like string in {f.relative_to(ROOT)}: {line[:60]}")

if "--links" in sys.argv:
    import urllib.request
    urls = set()
    for md in ROOT.rglob("*.md"):
        if ".git" not in md.parts:
            urls |= set(re.findall(r"\]\((https?://[^)\s]+)\)", md.read_text(encoding="utf-8", errors="replace")))
    for u in sorted(urls):
        try:
            req = urllib.request.Request(u, headers={"User-Agent": "course-link-check"})
            code = urllib.request.urlopen(req, timeout=20).status
        except Exception as e:
            code = getattr(e, "code", str(e)[:40])
        if code != 200:
            print("LINK", code, u)

print(f"\nChecked {len(lessons)} lessons and ran {len(lessons) - len(not_run)} labs: {len(bad)} problems")
if not_run:
    print(f"NOT RUN: {len(not_run)} labs" + (" (only the chosen E10 labs were asked for)" if E10 else " of module E10, which need packages; see --e10 at the top of this file"))
sys.exit(1 if bad else 0)

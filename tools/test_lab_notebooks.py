"""Run the lab notebooks as a learner would: python tools/test_lab_notebooks.py [--e10] [--alone] [E04-01 ...]

Each notebook runs in a temporary folder next to a copy of its lab. The first check must give the
score of the starter (tools/expected.json). Then the cells that write a file get the reference
solution, and the last check must be complete. Needs: pip install nbclient ipykernel uv
(uv first: several notebooks at a time must not install it into the same environment)

--e10    also the labs of module E10 (each installs its own packages: minutes, and a network)
--alone  without the lab next to the notebook, as in Colab: it must clone the course from GitHub.
         This tests what is on GitHub, not your working folder
"""
import concurrent.futures, json, os, pathlib, re, shutil, sys, tempfile

import nbformat
from nbclient import NotebookClient

ROOT = pathlib.Path(__file__).resolve().parent.parent
EXPECTED = json.loads((ROOT / "tools" / "expected.json").read_text(encoding="utf-8"))
PICK = {a for a in sys.argv[1:] if re.fullmatch(r"E\d\d-\d\d", a)}
SKIP = shutil.ignore_patterns("__pycache__", ".venv")


def run(path):
    les = path.parent
    rel = les.relative_to(ROOT).as_posix()
    nb = nbformat.read(path, as_version=4)
    for cell in nb.cells:
        m = re.match(r"%%writefile (\S+)\n", cell.source)
        if m:
            cell.source = m[0] + (les / "solution" / m[1]).read_text(encoding="utf-8")
    work = pathlib.Path(tempfile.mkdtemp(prefix="nb_"))
    try:
        if "--alone" not in sys.argv:
            shutil.copytree(les / "lab", work / "lab", ignore=SKIP)
        NotebookClient(nb, timeout=600, kernel_name="python3", resources={"metadata": {"path": str(work)}}).execute()
        text = ["".join(o.get("text", "") for o in c.get("outputs", [])) for c in nb.cells if c.cell_type == "code"]
        scores = [tuple(map(int, s)) for t in text for s in re.findall(r"Score: (\d+)/(\d+)", t)]
        start = tuple(EXPECTED[rel])
        zipped = list((work / "my-lab").glob("*-my-work.zip"))
        ok = len(scores) >= 2 and scores[0] == start and scores[-1] == (start[1], start[1]) and zipped
        return ok, f"{rel}: starter {scores[:1]}, solution {scores[-1:]}, saved {len(zipped)} file" + ("" if ok else "\n" + "\n".join(text)[-1500:])
    except Exception as e:  # noqa: BLE001 - one broken notebook must not hide the others
        return False, f"{rel}: {type(e).__name__}: {str(e)[-1500:]}"
    finally:
        shutil.rmtree(work, ignore_errors=True)


todo = [p for p in sorted(ROOT.glob("e[01]*/*/lab.ipynb"))
        if (f"{p.parts[-3][:3].upper()}-{p.parts[-2][:2]}" in PICK if PICK else "--e10" in sys.argv or not p.parts[-3].startswith("e10"))]
with concurrent.futures.ThreadPoolExecutor(min(4, os.cpu_count() or 1)) as pool:
    results = []
    for ok, line in pool.map(run, todo):
        print("ok  " if ok else "FAIL", line, flush=True)
        results.append(ok)
print(f"\n{len(results)} notebooks, {results.count(False)} problems")
sys.exit(0 if results and all(results) else 1)

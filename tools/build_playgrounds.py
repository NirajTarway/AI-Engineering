"""Maintainer tool: build every playground.ipynb, real_data.ipynb, images/picture.png and their README sections.

    python tools/build_playgrounds.py            build everything (needs a network connection for two notebooks)
    python tools/build_playgrounds.py E04-02     build one lesson
    python tools/build_playgrounds.py --check    build nothing; run all code, move every slider to both ends,
                                                 and compare the result with the committed files
    python tools/build_playgrounds.py --online   run only the notebooks that download data

Sources: tools/playgrounds/<lesson>.txt and <lesson>-real.txt. Edit those, never the notebooks.
Needs: pip install -r tools/playgrounds/requirements.txt (the labs themselves need nothing).
Building (not checking) a lesson with a 3D view also needs: pip install kaleido, and Chrome or Edge for the still image.
"""
import base64, concurrent.futures, contextlib, io, itertools, json, os, pathlib, re, sys

os.environ["MPLBACKEND"] = "Agg"
import matplotlib.pyplot as plt

ROOT = pathlib.Path(__file__).resolve().parent.parent
SRC = ROOT / "tools" / "playgrounds"
SETUP = (SRC / "setup_cell.py").read_text(encoding="utf-8").strip()
COLAB = "https://colab.research.google.com/github/NirajTarway/ai-engineering/blob/main/"
BADGE = "https://colab.research.google.com/assets/colab-badge.svg"
SETUP3D = (SRC / "setup3d_cell.py").read_text(encoding="utf-8").strip()
KIND = {
    "calculated": "**Where the numbers come from:** calculated with the formulas in the code below. Nothing was measured on a real model.",
    "simulated": "**Where the numbers come from:** a simulation with random numbers and a fixed seed. Nothing was measured on a real model.",
    "measured": "**Where the numbers come from:** measured, by running the code below on the small examples inside it. No real model was called.",
}
problems = []


def lesson_dirs():
    out = {}
    for md in ROOT.glob("e0*/*/README.md"):
        m = re.match(r"# (E\d\d-\d\d): (.+)", md.read_text(encoding="utf-8"))
        if m:
            out[m[1]] = (md.parent, m[2])
    return out


def cell(kind, text, outputs=None):
    c = {"cell_type": kind, "id": "", "metadata": {}, "source": text.strip("\n").splitlines(keepends=True)}
    if kind == "code":
        c |= {"execution_count": None, "outputs": outputs or []}
    return c


def run(code, space):
    """Run one cell and return its outputs the way Jupyter stores them."""
    images, text = [], io.StringIO()

    def show(*_, **__):
        for n in plt.get_fignums():
            buf = io.BytesIO()
            plt.figure(n).savefig(buf, format="png", dpi=110, metadata={"Software": None})
            images.append(buf.getvalue())
        plt.close("all")

    plt.show, old = show, plt.show
    try:
        with contextlib.redirect_stdout(text):
            exec(compile(code, "<cell>", "exec"), space)
    finally:
        plt.show = old
    out = []
    if text.getvalue():
        out.append({"name": "stdout", "output_type": "stream", "text": text.getvalue().splitlines(keepends=True)})
    for png in images:
        out.append({"data": {"image/png": base64.b64encode(png).decode(), "text/plain": ["<Figure>"]}, "metadata": {}, "output_type": "display_data"})
    return out, images


def notebook(cells):
    for i, c in enumerate(cells):
        c["id"] = f"cell-{i:02d}"
    n = 0
    for c in cells:
        if c["cell_type"] == "code" and c["outputs"]:
            n += 1
            c["execution_count"] = n
    meta = {"kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"}, "language_info": {"name": "python"}}
    return json.dumps({"cells": cells, "metadata": meta, "nbformat": 4, "nbformat_minor": 5}, ensure_ascii=False, indent=1) + "\n"


def without_images(text):
    return re.sub(r'"image/png": "[^"]*"', '"image/png": ""', text)


def put(path, text, check):
    if check:
        old = path.read_text(encoding="utf-8") if path.exists() else ""
        if without_images(old) != without_images(text):
            problems.append(f"{path.relative_to(ROOT).as_posix()} is not up to date")
    else:
        path.write_text(text, encoding="utf-8", newline="\n")


def section(text, name, body, before):
    """Replace the marked section, or put it before the first heading that matches."""
    block = f"<!-- {name}: made by tools/build_playgrounds.py -->\n{body.strip()}\n<!-- end {name} -->\n\n"
    pat = re.compile(rf"<!-- {name}: .*?<!-- end {name} -->\n\n", re.S)
    if pat.search(text):
        return pat.sub(lambda _: block, text)
    m = re.search(before, text, re.M)
    if not m:
        raise SystemExit(f"no place for {name}")
    return text[: m.start()] + block + text[m.start():]


def lists(value):
    return "\n".join("- " + v.strip() for v in value.split(" | "))


def playground(lid, folder, title, check):
    head, *parts = re.split(r"^%% (\w+)\n", (SRC / f"{lid}.txt").read_text(encoding="utf-8"), flags=re.M)
    h = dict(l.split(": ", 1) for l in head.strip().splitlines())
    s = dict(zip(parts[::2], parts[1::2]))
    space = {"__name__": "playground"}
    run(SETUP, space)
    run(s["model"], space)
    pic_out, images = run(s["picture"] + "\npicture()\nplt.show()", space)
    res_out, _ = run(s["results"] + "\ntable(*results())", space)
    header, rows = space["results"]()
    if space["interact"] is None:
        raise SystemExit("ipywidgets is missing: pip install -r tools/playgrounds/requirements.txt")
    controls = eval(f"dict({s['controls'].strip()})", space)
    if check:  # every combination of slider ends must draw without an error
        for ends in itertools.product(*[(c.min, c.max) if hasattr(c, "min") else (c.options[0], c.options[-1]) for c in controls.values()]):
            values = [e[1] if isinstance(e, tuple) else e for e in ends]
            space["picture"](**dict(zip(controls, values)))
            plt.gcf().canvas.draw()
            plt.close("all")
    path = folder.relative_to(ROOT).as_posix()
    badge = f"[![Open in Colab]({BADGE})]({COLAB}{path}/playground.ipynb)"
    ctrl = re.sub(r",\s+(\w+=(?:Float|Int)Slider|\w+=Dropdown)", r",\n    \1", s["controls"].strip())
    slider = f"if interact:\n    interact(\n        picture,\n        " + ctrl.replace("\n", "\n    ") + ",\n    );"
    cells = [
        cell("markdown", f"# {lid} playground: {h['QUESTION']}\n\n{badge}\n\nThis belongs to the lesson [{title}]({COLAB.replace('colab.research.google.com/github', 'github.com')}{path}/README.md). Run all cells (in Colab: *Runtime, Run all*), then move the sliders at the end. No account with a model provider, no key and no GPU are needed.\n\n{KIND[h['KIND']]}"),
        cell("markdown", "## Predict first\n\nWrite your answers down before you scroll. A wrong guess teaches you more than a right one.\n\n" + lists(h["PREDICT"])),
        cell("code", SETUP),
        cell("markdown", "## The model behind the picture"),
        cell("code", s["model"]),
        cell("markdown", "## The picture"),
        cell("code", s["picture"].rstrip() + "\n\n\npicture()\nplt.show()", pic_out),
        cell("markdown", h["CAPTION"]),
        cell("markdown", "## The numbers"),
        cell("code", s["results"].rstrip() + "\n\n\ntable(*results())", res_out),
        cell("markdown", "## Now you: move the sliders\n\nChange one thing at a time, and say what you expect before you let go."),
        cell("code", slider),
        cell("markdown", "## What to notice\n\n" + lists(h["NOTICE"])),
        cell("markdown", "## Where this picture is wrong\n\n" + h["LIMIT"]),
    ]
    still = None
    if "view3d" in s:
        run(SETUP3D, space)
        run(s["view3d"], space)
        fig = space["view3d"]()
        fig.to_json()  # fails if a value cannot be drawn
        still = b"" if check else fig.to_image(format="png", scale=1)
        image = [{"data": {"image/png": base64.b64encode(still).decode(), "text/plain": ["<Figure>"]}, "metadata": {}, "output_type": "display_data"}]
        cells += [
            cell("markdown", "## In 3D: turn it around\n\nRun the two cells below (on GitHub you see only a still image). **Drag** to turn, **scroll** to zoom, **hover** to read values, and move the slider under the figure.\n\n" + h["AXES"]),
            cell("code", SETUP3D),
            cell("code", s["view3d"].rstrip() + "\n\n\nview3d().show()", image),
            cell("markdown", h["FOUND"] + "\n\n**What this view hides:** " + h["HIDES"]),
        ]
    put(folder / "playground.ipynb", notebook(cells), check)
    if check:
        if not (folder / "images" / "picture.png").exists():
            problems.append(f"{path}/images/picture.png is missing")
    else:
        (folder / "images").mkdir(exist_ok=True)
        (folder / "images" / "picture.png").write_bytes(images[0])
    if still is not None:
        if not check:
            (folder / "images" / "view3d.png").write_bytes(still)
        elif not (folder / "images" / "view3d.png").exists():
            problems.append(f"{path}/images/view3d.png is missing")
    md = (folder / "README.md").read_text(encoding="utf-8")
    md = section(md, "picture", f"## The picture\n\n![{h['QUESTION']}](images/picture.png)\n\n{h['CAPTION']}\n\n**Play with it:** {badge} or open [playground.ipynb](playground.ipynb) in your editor. Answer its \"Predict first\" questions, then move the sliders. *({h['KIND'].capitalize()}, not measured on a real model.)*".replace("Measured, not measured on a real model", "Measured on small examples, without a real model"), r"^## Why it matters")
    tab = "\n".join("| " + " | ".join(str(v).replace("|", "\\|") for v in r) + " |" for r in [header, ["---"] * len(header), *rows])
    md = section(md, "results", f"## Results from the playground\n\n{tab}\n\n{lists(h['NOTICE'])}\n\n**Where this picture is wrong:** {h['LIMIT']}", r"^## In practice")
    if still is not None:
        md = section(md, "3d", f"## In 3D\n\n[![A still image of the 3D view](images/view3d.png)](playground.ipynb)\n\n{h['AXES']}\n\n**Turn it yourself:** the last part of {badge} or of [playground.ipynb](playground.ipynb). This page can show only a still image.\n\n<details><summary>What there is to see</summary>\n\n{h['FOUND']}\n\n**What this view hides:** {h['HIDES']}\n\n</details>", r"^## In practice")
    return md


def real(lid, folder, title, check, online):
    text = (SRC / f"{lid}-real.txt").read_text(encoding="utf-8")
    head, *parts = re.split(r"^%% (md|code)\n", text, flags=re.M)
    h = dict(l.split(": ", 1) for l in head.strip().splitlines())
    path = folder.relative_to(ROOT).as_posix()
    badge = f"[![Open in Colab]({BADGE})]({COLAB}{path}/real_data.ipynb)"
    downloads = "The notebook downloads it" in text
    cells, space = [cell("markdown", f"# {lid} with real data: {h['TITLE']}\n\n{badge}")], {"__name__": "real"}
    offline_check = check and downloads and not online
    for kind, body in zip(parts[::2], parts[1::2]):
        out = []
        if kind == "code" and not offline_check:
            cwd = os.getcwd()
            os.chdir(folder)
            try:
                out, _ = run(body, space)
            finally:
                os.chdir(cwd)
        cells.append(cell("markdown" if kind == "md" else "code", body, out))
    new = notebook(cells)
    target = folder / "real_data.ipynb"
    if offline_check:  # cannot run it here: compare the cells without their outputs
        old = json.loads(target.read_text(encoding="utf-8")) if target.exists() else {"cells": []}
        if [c["source"] for c in old["cells"]] != [c["source"] for c in cells]:
            problems.append(f"{path}/real_data.ipynb is not up to date")
    else:
        put(target, new, check)
    body = f"## With real data\n\n{h['FINDING']}\n\n**Do it yourself:** {badge} or open [real_data.ipynb](real_data.ipynb)."
    return body


def lesson(job):
    """Build or check one lesson; return its problems."""
    problems.clear()
    lid, folder, title, check, online = job
    has_real = (SRC / f"{lid}-real.txt").exists()
    if online:
        if has_real:
            real(lid, folder, title, True, True)
        return list(problems)
    md = playground(lid, folder, title, check)
    if has_real:
        md = section(md, "real data", real(lid, folder, title, check, False), r"^## In practice")
    put(folder / "README.md", md, check)
    return list(problems)


def main():
    check, online = "--check" in sys.argv or "--online" in sys.argv, "--online" in sys.argv
    only = [a for a in sys.argv[1:] if not a.startswith("--")]
    dirs = lesson_dirs()
    have = {p.stem for p in SRC.glob("E*.txt") if not p.stem.endswith("-real")}
    if have != set(dirs):
        problems.append(f"lessons and playground sources differ: {sorted(have ^ set(dirs))}")
    jobs = [(lid, *dirs[lid], check, online) for lid in sorted(have & set(dirs)) if not only or lid in only]
    with concurrent.futures.ProcessPoolExecutor(max_workers=min(4, os.cpu_count() or 1)) as pool:
        for found in pool.map(lesson, jobs):
            problems.extend(found)
    for p in problems:
        print("FAIL", p)
    print("Playgrounds:", "all" if not only else ", ".join(only), "checked;" if check else "built;", len(problems), "problems")
    return 1 if problems else 0


if __name__ == "__main__":
    sys.exit(main())

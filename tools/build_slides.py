"""Build one HTML slide deck per module FROM the lessons: python tools/build_slides.py

Never edit slides/*.html by hand: change the lesson and run this again.
`--check` changes nothing and exits 1 if a deck is out of date (CI uses it). Standard library only.
"""
import html, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "slides"
MERMAID = "https://cdn.jsdelivr.net/npm/mermaid@13.0.0/dist/mermaid.esm.min.mjs"
PAGE = r"""<!DOCTYPE html>
<html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>%(title)s</title><style>
*{box-sizing:border-box}html,body{margin:0;height:100%%;background:#101828;font-family:"Segoe UI",system-ui,sans-serif;color:#1d2939}
.s{display:none;position:absolute;inset:0;padding:5vh 7vw 9vh;background:#fff;flex-direction:column;justify-content:center;overflow:hidden}
.s.on{display:flex}.s:has(.dia),.s:has(.chart){padding:3vh 2vw 7vh}.s h1{font-size:2.1em;margin:.1em 0;color:#0b4a6f}.s h2{font-size:1.35em;margin:0 0 .7em;color:#0b4a6f;border-bottom:3px solid #f79009;padding-bottom:.2em}
.b{font-size:1em;line-height:1.45}.b p{margin:.45em 0}.b li{margin:.38em 0}.tag{color:#b54708;font-weight:600;font-size:.72em;letter-spacing:.04em}
.title{background:#0b4a6f}.title h1,.title .b,.title .tag{color:#fff}code{background:#f2f4f7;padding:.05em .3em;border-radius:4px;font-size:.92em}
.title code{color:#0b4a6f}.dia{flex:1;min-height:0;display:flex;align-items:center;justify-content:center}.dia svg{width:100%%;height:100%%;max-width:100%%!important}.chart{flex:1;min-height:0;width:100%%;object-fit:contain}.dia pre{font-size:.6em;overflow:auto;max-height:100%%}
#bar{position:fixed;bottom:0;left:0;right:0;padding:.5em 1em;font-size:14px;color:#475467;display:flex;justify-content:space-between;z-index:5}
#notes{display:none;position:fixed;left:0;right:0;bottom:0;max-height:40vh;overflow:auto;background:#fffaeb;border-top:3px solid #f79009;padding:1em 7vw 2.5em;font-size:17px;line-height:1.45;z-index:4}
body.n #notes{display:block}body:has(.title.on) #bar{color:#d1e9ff}.note{display:none}
@media print{@page{size:13.33in 7.5in;margin:0}html,body{height:auto;background:#fff}.s{display:flex;position:relative;inset:auto;height:7.5in;page-break-after:always}#bar,#notes{display:none!important}}
</style></head><body>
%(slides)s
<div id="notes" aria-live="polite"></div>
<div id="bar"><span>%(title)s</span><span>arrows: move &nbsp; N: notes &nbsp; <span id="num"></span></span></div>
<script type="module">
const S=[...document.querySelectorAll('.s')];let i=Math.min(Math.max((parseInt(location.hash.slice(1))||1)-1,0),S.length-1);
function fit(s){const b=s.querySelector('.b');if(!b)return;let z=Math.min(34,Math.max(18,innerWidth/42));s.style.fontSize=z+'px';while(z>11&&s.scrollHeight>s.clientHeight+1){z-=1;s.style.fontSize=z+'px'}}
function show(k){i=Math.min(Math.max(k,0),S.length-1);S.forEach((s,j)=>s.classList.toggle('on',j===i));fit(S[i]);const n=S[i].querySelector('.note');document.getElementById('notes').innerHTML=n?n.innerHTML:'<em>No notes for this slide.</em>';document.getElementById('num').textContent=(i+1)+' / '+S.length;history.replaceState(null,'','#'+(i+1))}
addEventListener('keydown',e=>{if(['ArrowRight','PageDown',' ','Enter'].includes(e.key))show(i+1);else if(['ArrowLeft','PageUp'].includes(e.key))show(i-1);else if(e.key==='Home')show(0);else if(e.key==='End')show(S.length-1);else if(e.key==='n'||e.key==='N')document.body.classList.toggle('n');else return;e.preventDefault()});
addEventListener('click',e=>{if(e.target.closest('#notes,a'))return;show(i+(e.clientX<innerWidth/4?-1:1))});addEventListener('resize',()=>show(i));addEventListener('hashchange',()=>show((parseInt(location.hash.slice(1))||1)-1));
addEventListener('beforeprint',()=>S.forEach(s=>{s.style.fontSize='22px'}));show(i);
try{const m=(await import('%(mermaid)s')).default;m.initialize({startOnLoad:false,theme:'neutral',flowchart:{useMaxWidth:true}});let k=0;for(const d of document.querySelectorAll('.dia')){const src=d.querySelector('pre').textContent,turn=src.replace(/^(\s*flowchart )(\w+)/,(x,a,b)=>a+(b==='LR'?'TB':'LR'));let best=null;for(const v of new Set([src,turn])){const g=(await m.render('m'+(k++),v)).svg,b=g.match(/viewBox="\S+ \S+ (\S+) (\S+)"/),z=b?Math.min(1.75/b[1],.8/b[2]):0;if(!best||z>best.z*1.15)best={z,g}}d.innerHTML=best.g}document.body.dataset.diagrams=k}
catch(e){console.warn('Diagrams need an internet connection; showing their text instead.',e)}
</script></body></html>
"""


def inline(t):
    t = html.escape(t.strip(), quote=False)
    keep = []
    t = re.sub(r"`([^`]+)`", lambda m: keep.append(m.group(1)) or f"\x00{len(keep) - 1}\x00", t)
    t = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", t)
    t = re.sub(r"(?<![\w*])\*([^*\n]+)\*(?![\w*])", r"<em>\1</em>", t)
    return re.sub("\x00(\\d+)\x00", lambda m: f"<code>{keep[int(m.group(1))]}</code>", t)


def section(md, name):
    m = re.search(rf"^## {name}[^\n]*\n(.*?)(?=^## |^<details>|^---$|\Z)", md, re.M | re.S)
    return re.sub(r"```.*?```", "", m.group(1), flags=re.S).strip() if m else ""


def paragraphs(text):
    return [" ".join(p.split()) for p in re.split(r"\n\s*\n", text) if p.strip() and not re.match(r"\s*([|>#]|<|- |\d+\. )", p)]


def items(text):
    """Bullets and numbered steps, with wrapped lines joined."""
    return [" ".join(m.split()) for m in re.findall(r"^(?:[-*]|\d+\.) (.*(?:\n(?!\s*\n|[-*] |\d+\. )[ ]*\S.*)*)", text, re.M)]


def first_sentence(t):
    m = re.match(r"(.+?[.!?])(?=\s+[A-Z*`(\"]|$)", t)
    return m.group(1) if m else t


def ul(xs, tag="ul"):
    return f"<{tag}>" + "".join(f"<li>{inline(x)}</li>" for x in xs) + f"</{tag}>"


def ps(xs):
    return "".join(f"<p>{inline(x)}</p>" for x in xs)


def slide(tag, title, body, note="", kind=""):
    n = f'<div class="note">{note}</div>' if note else ""
    head = f"<h1>{inline(title)}</h1>" if kind else f"<h2>{inline(title)}</h2>"
    return f'<section class="s {kind}"><div class="tag">{inline(tag)}</div>{head}{body}{n}</section>'


def lesson(readme):
    md = readme.read_text(encoding="utf-8").replace("\r\n", "\n")
    lid, title = re.match(r"# (\S+?):? (.*)", md).groups()
    out = []
    add = lambda t, body, note="", kind="": out.append(slide(lid, t, body, note, kind))
    goals = re.findall(r"^> - (.*)$", md, re.M)
    if not goals:
        m = re.search(r"^\| \*\*Objectives\*\* \| (.*) \|$", md, re.M)
        goals = [g.strip() for g in m.group(1).split(";")] if m else []
    add(title, '<div class="b">' + ul(goals) + "</div>", "<p>Read the goals aloud, then say which one the lab proves.</p>", "title")
    why, idea = paragraphs(section(md, "Why it matters")), paragraphs(section(md, "Intuition"))
    if why:
        add("Why it matters", f'<div class="b">{ps(why[:2])}</div>', "<p>Before showing this, ask: when did you last see something like it?</p>")
    if idea:
        add("The idea", f'<div class="b">{ps(idea[:2])}</div>')
    chart = re.search(r"^## The picture\n\n!\[([^\]]*)\]\(([^)]+)\)\n\n(.*)$", md, re.M)
    if chart:
        src = (pathlib.PurePosixPath("..") / readme.parent.relative_to(ROOT).as_posix() / chart[2]).as_posix()
        add(chart[1], f'<img class="chart" src="{html.escape(src)}" alt="{html.escape(chart[3])}">', f"<p>Before you show this slide, ask the question and collect guesses.</p><p>{inline(chart[3])}</p><p>Then open playground.ipynb and move the sliders together.</p>")
    con = section(md, "Concepts")
    terms = [t for t in items(con) + paragraphs(con) if t.startswith("**")]
    for k in range(0, len(terms), 5):
        part = terms[k:k + 5]
        short = []
        for t in part:
            m = re.match(r"(\*\*.+?\*\*:?)\s*(.*)", t)
            short.append(t if not m else m.group(1) + " " + (first_sentence(m.group(2)) if m.group(2) else ""))
        add("Key ideas" + (f" ({k // 5 + 1})" if len(terms) > 5 else ""), f'<div class="b">{ul(short)}</div>', ul(part))
    for dia in re.findall(r"```mermaid\n(.*?)```", md, re.S):
        add("The picture", f'<div class="dia"><pre>{html.escape(dia, quote=False)}</pre></div>', "<p>Ask someone to walk through it with an example of their own.</p>")
    walk = section(md, "Walkthrough")
    if items(walk):
        add("Worked example", f'<div class="b">{ps(paragraphs(walk)[:1])}{ul(items(walk), "ol")}</div>', "<p>Let the group compute each number before you show it.</p>")
    story = re.search(r"^## In practice: (.*)$", md, re.M)
    if story:
        body = paragraphs(section(md, "In practice"))
        add("In practice: " + story.group(1), f'<div class="b">{ps(body[:1])}</div>', ps(body[1:-1]))
        ask = [q.strip() for q in re.findall(r"[^?]+\?", body[-1].split("ask:**")[-1])]
        add("Discuss: before you ship, ask", f'<div class="b">{ul(ask)}</div>', "<p>Pairs, five minutes, about a product they know. Then two answers aloud.</p>")
    wrong = items(section(md, "Common mistakes"))
    if wrong:
        add("Common mistakes", f'<div class="b">{ul(wrong)}</div>', "<p>Which of these have you made? Go first yourself.</p>")
    add("Take away, then practise", f'<div class="b">{ul(items(section(md, "Summary")))}<p><strong>Lab:</strong> open <code>{readme.parent.relative_to(ROOT).as_posix()}/lab</code> and run <code>python check.py</code>.</p></div>',
        "<p>Learners work; ask what the check says instead of answering.</p>")
    return out


def deck(folder):
    index = (folder / "README.md").read_text(encoding="utf-8").replace("\r\n", "\n")
    title = re.match(r"# (.*)", index).group(1)
    lessons = [p for p in sorted(folder.glob("[0-9][0-9]-*/README.md"))]
    if not lessons:
        return title, lesson(folder / "README.md")
    names = [re.match(r"# (.*)", p.read_text(encoding="utf-8")).group(1) for p in lessons]
    intro = paragraphs(index.split("\n", 1)[1].split("\n|")[0])
    slides = [slide(COURSE, title, f'<div class="b">{ps(intro[:1])}</div>', "<p>Press N to hide these notes.</p>", "title"), slide(title, "Lessons", f'<div class="b">{ul(names)}</div>')]
    for p in lessons:
        slides += lesson(p)
    return title, slides


COURSE = "AI Engineering: Building AI Products"
MODULES = ["e[01]*", "capstone"]


def main():
    check, stale, rows = "--check" in sys.argv, [], []
    OUT.mkdir(exist_ok=True)
    for folder in sorted(f for g in MODULES for f in ROOT.glob(g) if (f / "README.md").exists()):
        title, slides = deck(folder)
        page = PAGE % {"title": html.escape(title), "slides": "\n".join(slides), "mermaid": MERMAID}
        rows.append(f"| {title} | [{folder.name}.html]({folder.name}.html) | {len(slides)} |")
        put(OUT / f"{folder.name}.html", page, check, stale)
    text = ("# Slides\n\nOne deck per module, built from the lessons by `python tools/build_slides.py`. "
            "**Do not edit the HTML**: change the lesson and build again.\n\n"
            "Download or clone the repository and open a file in a browser. Arrow keys move, **N** shows speaker notes, "
            "and Print makes a PDF. The diagrams are drawn by a library loaded from the internet; offline you see their text instead. "
            "The decks have not been tried with a real group.\n\n| Module | Deck | Slides |\n|---|---|---|\n" + "\n".join(rows) + "\n")
    put(OUT / "README.md", text, check, stale)
    if stale:
        print("Out of date, run python tools/build_slides.py:", ", ".join(stale))
        return 1
    print(f"{len(rows)} decks {'are up to date' if check else 'built'}")
    return 0


def put(path, text, check, stale):
    old = path.read_text(encoding="utf-8").replace("\r\n", "\n") if path.exists() else None
    if old != text:
        if check:
            stale.append(path.name)
        else:
            path.write_text(text, encoding="utf-8", newline="\n")


if __name__ == "__main__":
    sys.exit(main())

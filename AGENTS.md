# Instructions for AI agents working in this repository

This is the content repository of **AI Engineering: Building AI Products**. Planning, decisions and generation prompts are in the sibling `Agentic_Engineering` workspace (`Docs/ai-engineering/plan.md`).

- Labs are offline: `lab/fakellm.py` is the only "model". Never add a lab that needs a key, a GPU or the network. "Try it live" steps are optional and unchecked.
- Every lesson must pass `python tools/validate_course.py`: starter fails with the documented score, the reference in `solution/` passes.
- Never commit secrets; use obviously fake values (`sk-FAKE-for-lab-only`). Do not put the maintainer's personal details in content.
- Do not copy or paraphrase text from Chip Huyen's book or any other source; write original explanations and cite.
- `playground.ipynb`, `real_data.ipynb`, `images/picture.png` and the marked sections of a lesson are generated: edit `tools/playgrounds/` and run `python tools/build_playgrounds.py`. A playground says whether its numbers are calculated, simulated or measured, and what the picture leaves out. Playgrounds may need numpy, matplotlib, ipywidgets and plotly; labs may not. Use a 3D view only when two settings together change a result, with Plotly's own slider: a Plotly figure inside an ipywidgets callback does not show in Colab.
- Links to unfinished AI Odyssey lessons carry a mark: run `python tools/odyssey_links.py`.
- Tool and vendor details are dated "Checked on <date>" or marked unchecked. Do not quote prices.

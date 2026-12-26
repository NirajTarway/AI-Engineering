# Setup: three ways to do the labs

Choose one. You can change at any time.

| | You need | Good for | Not for |
|---|---|---|---|
| **1. In the browser** | a Google account | starting in one minute, on any computer | keeping your files: they are gone when the session ends |
| **2. Codespace** | a GitHub account | a complete editor and terminal in the browser | long use without looking at the allowance |
| **3. Your own computer** | Python 3.11 or newer | everything, also offline | |

## 1. In the browser

Every lesson has a badge **Lab in the browser** under "Try it". It opens the lab in Google Colab: run the first cell, change the code cell, run the check. The last cell downloads your work.

The playgrounds have a badge of their own at the top of the lesson. The labs of module E10 install their packages in the notebook, which takes a minute or two. Only E10-08 and the capstone have no lab notebook: E10-08 has `finetune.ipynb`, and the capstone is a project with several files.

## 2. Codespace

On the [repository's page](https://github.com/NirajTarway/ai-engineering): **Code → Codespaces → Create codespace on main**. After a few minutes you have VS Code in the browser, with Python and git.

A personal GitHub account has a free monthly allowance; look up the current one in GitHub's settings under *Billing*. Stop the Codespace when you finish (**Code → Codespaces → ... → Stop**).

## 3. Your own computer

```bash
git clone https://github.com/NirajTarway/ai-engineering
cd ai-engineering/e01-foundations/01-from-ml-engineering-to-ai-engineering/lab
python check.py
```

**You should see** some red lines and `Score: 0/7`. That is right: the starter fails on purpose, and the rest is your work.

- **E01 to E09** need no packages.
- **E10** needs some: each lab README shows the four commands for its own virtual environment.
- **Playgrounds on your computer:** `pip install notebook -r tools/playgrounds/requirements.txt`, then `jupyter notebook`.
- **A real model (optional):** [live/README.md](live/README.md).

**Do not write into the solution folders, and work in a copy** if you want to compare later: copy `lab` to `my-lab` in the same lesson. Git ignores folders with this name.

## When something does not work

| You see | Try |
|---|---|
| `python` is not found (Windows) | `py check.py`; or install Python from python.org and tick "Add to PATH" |
| `python` is not found (macOS, Linux) | `python3 check.py` |
| `SyntaxError` in a file you did not touch | `python --version`: it must be 3.11 or newer |
| strange signs instead of ticks (Windows) | `$env:PYTHONUTF8 = "1"` in PowerShell, then again |
| activating `.venv` is forbidden (PowerShell) | `Set-ExecutionPolicy -Scope Process RemoteSigned`, for this window only |
| `ModuleNotFoundError` in E10 | is the environment active? Your prompt should begin with `(.venv)` |
| Colab: "file not found" after a pause | the session has ended: run the first cell again, and put your saved code back |
| the score does not change | did you save the file? In the notebook: did you run the cell that writes it? |

Still stuck? Write down what you did, what you expected and what you saw. Half of all problems end while you write this. For the other half, open an [issue](https://github.com/NirajTarway/ai-engineering/issues) with these three lines (and never with a key in it).

Next: [the learning map](study/README.md).

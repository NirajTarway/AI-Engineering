import math
import matplotlib.pyplot as plt
import numpy as np

try:
    from ipywidgets import Dropdown, FloatSlider, IntSlider, interact
except ImportError:  # the picture and the table also work without sliders
    interact = None

BLUE, ORANGE, AQUA, YELLOW, GREY = "#257de0", "#f47230", "#00b894", "#f2a600", "#8a8a8a"
plt.rcParams.update({"font.size": 11, "axes.spines.top": False, "axes.spines.right": False, "axes.edgecolor": "#b5b5b5",
                     "axes.grid": True, "grid.color": "#ececec", "axes.axisbelow": True, "lines.linewidth": 2,
                     "axes.titlesize": 12.5, "axes.titleweight": "bold", "figure.dpi": 110, "legend.frameon": False})


def chart(title, x, y):
    """One empty chart with a title and named axes."""
    fig, ax = plt.subplots(figsize=(7.4, 4.3), layout="constrained")
    ax.set_title(title, loc="left")
    ax.set_xlabel(x)
    ax.set_ylabel(y)
    return ax


def percent(ax, axis="y"):
    """Show 0.25 as 25%."""
    (ax.yaxis if axis == "y" else ax.xaxis).set_major_formatter(lambda v, _: f"{v:.0%}")


def table(header, rows):
    """Print rows as aligned columns."""
    rows = [[str(v) for v in r] for r in [header, *rows]]
    wide = [max(len(r[i]) for r in rows) for i in range(len(header))]
    for r in rows:
        print("   ".join(v.ljust(w) for v, w in zip(r, wide)).rstrip())

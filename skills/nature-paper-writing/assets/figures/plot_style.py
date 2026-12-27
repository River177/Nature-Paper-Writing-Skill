"""Matplotlib helper for Nature & Nature-portfolio figures (89 mm / 183 mm, Okabe-Ito palette)."""
from pathlib import Path
import matplotlib.pyplot as plt

STYLE = Path(__file__).resolve().parent / "nature.mplstyle"
MM_TO_IN = 1.0 / 25.4
SINGLE_COL_IN = 89.0 * MM_TO_IN    # 3.50 in
DOUBLE_COL_IN = 183.0 * MM_TO_IN   # 7.20 in

COLORS = {
    "ours": "#0072B2",       # Saturated blue
    "alert": "#D55E00",      # Vermilion
    "control": "#009E73",    # Teal
    "amber": "#E69F00",      # Amber
    "purple": "#CC79A7",     # Purple
    "baseline1": "#64748B",  # Muted slate
    "baseline2": "#94A3B8",  # Light slate
}


def use_nature_style():
    plt.style.use(str(STYLE))


def nature_figure(width="double", height_mm=65.0, nrows=1, ncols=1, **kwargs):
    use_nature_style()
    w = SINGLE_COL_IN if width == "single" else DOUBLE_COL_IN if width == "double" else width * MM_TO_IN
    h = height_mm * MM_TO_IN
    return plt.subplots(nrows, ncols, figsize=(w, h), **kwargs)


def add_panel_label(ax, letter, x=-0.14, y=1.08):
    """Add Nature lowercase bold panel label ('a', 'b', 'c') without parentheses."""
    ax.text(x, y, letter.lower(), transform=ax.transAxes, fontsize=8, fontweight="bold", va="top", ha="left")


def plot_with_ci(ax, x, mean, lo, hi, label, color, zorder=3):
    ax.plot(x, mean, color=color, label=label, zorder=zorder)
    ax.fill_between(x, lo, hi, color=color, alpha=0.18, linewidth=0, zorder=zorder - 1)

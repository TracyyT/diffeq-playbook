"""Shared figure style for the playbook.

One accent color (blue) and one comparison color (orange). The pair passes
a color-vision-deficiency check; figures also vary line style and use
direct labels so that color is never the only cue.
"""

import matplotlib.pyplot as plt

INK = "#1f2328"      # text and primary curves
MUTED = "#6e7781"    # axes, guides, secondary text
ACCENT = "#1f5fae"   # main curve
SECOND = "#c4561a"   # comparison curve (always paired with a dashed line)


def apply_style():
    plt.rcParams.update(
        {
            "svg.hashsalt": "diffeq-playbook",  # stable element ids
            "svg.fonttype": "path",             # render the same in every browser
            "font.family": "DejaVu Sans",
            "font.size": 10,
            "axes.edgecolor": MUTED,
            "axes.labelcolor": INK,
            "axes.spines.top": False,
            "axes.spines.right": False,
            "axes.linewidth": 0.8,
            "xtick.color": MUTED,
            "ytick.color": MUTED,
            "figure.facecolor": "white",
            "axes.facecolor": "white",
        }
    )


def mark_jump(ax, c, left, right):
    """Open dot at the left limit, filled dot at the value, dashed riser."""
    ax.plot([c, c], [left, right], color=MUTED, lw=0.8, ls="--")
    ax.plot(c, left, "o", ms=6, mfc="white", mec=INK, mew=1.2, zorder=5)
    ax.plot(c, right, "o", ms=6, color=INK, zorder=5)


def save(fig, path):
    fig.tight_layout()
    fig.savefig(path, format="svg", metadata={"Date": None, "Creator": None})
    plt.close(fig)

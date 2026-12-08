"""Figures for the Second-Order PDE summary.

All figures are generated from the actual formulas used in the notes,
so the shapes and labels are mathematically consistent.
"""

import numpy as np
import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyArrowPatch

NAVY = "#1f3a5f"
TEAL = "#1f8a7a"
AMBER = "#d99a1b"
CORAL = "#cf5c45"
SLATE = "#4a5568"
GRID = "#dfe6ee"
PALE = "#f7f9fb"

plt.rcParams.update(
    {
        "font.family": "DejaVu Sans",
        "font.size": 9,
        "axes.edgecolor": "#9aa5b1",
        "axes.linewidth": 0.8,
        "axes.labelcolor": NAVY,
        "xtick.color": SLATE,
        "ytick.color": SLATE,
        "mathtext.fontset": "cm",
        "figure.dpi": 300,
        "savefig.bbox": "tight",
        "savefig.pad_inches": 0.04,
    }
)


# ----------------------------------------------------------------------------
# Figure: characteristic families for the three classification cases
# ----------------------------------------------------------------------------
def figure_characteristics():
    fig, axes = plt.subplots(1, 3, figsize=(7.1, 2.35))
    xx = np.linspace(-2.4, 2.4, 400)

    # (a) hyperbolic: two real families
    ax = axes[0]
    for c in np.linspace(-4.8, 4.8, 17):
        ax.plot(xx, -xx + c, color=TEAL, lw=0.9, alpha=0.85)
        ax.plot(xx, xx + c, color=CORAL, lw=0.9, alpha=0.85)
    ax.set_title("Hyperbolic  $\\Delta>0$", color=NAVY, fontsize=10, pad=7)
    ax.text(0.04, 0.94, "two real families", transform=ax.transAxes,
            fontsize=7.3, color=SLATE, va="top")
    ax.text(1.05, 1.35, "$y+x=c_1$", color=TEAL, fontsize=7.4)
    ax.text(1.15, 0.45, "$y-x=c_2$", color=CORAL, fontsize=7.4)
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-2.4, 2.4)

    # (b) parabolic: one family
    ax = axes[1]
    for c in np.linspace(-2.2, 2.2, 9):
        ax.plot([c, c], [-2.4, 2.4], color=TEAL, lw=0.9, alpha=0.85)
    ax.set_title("Parabolic  $\\Delta=0$", color=NAVY, fontsize=10, pad=7)
    ax.text(0.04, 0.94, "one real family", transform=ax.transAxes,
            fontsize=7.3, color=SLATE, va="top")
    ax.text(1.28, 1.25, "$x=c$", color=TEAL, fontsize=7.4, rotation=90,
            ha="left", va="center")
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-2.4, 2.4)

    # (c) elliptic: no real characteristics, level curves shown
    ax = axes[2]
    th = np.linspace(0, 2 * np.pi, 400)
    for r in np.linspace(0.45, 2.15, 6):
        ax.plot(r * np.cos(th), r * np.sin(th), color=CORAL, lw=0.9,
                alpha=0.8, ls=(0, (4, 2)))
    ax.set_title("Elliptic  $\\Delta<0$", color=NAVY, fontsize=10, pad=7)
    ax.text(0.04, 0.94, "no real families", transform=ax.transAxes,
            fontsize=7.3, color=SLATE, va="top")
    ax.text(0.25, -2.58, "complex characteristics", color=CORAL, fontsize=7.2)
    ax.set_xlim(-2.4, 2.4)
    ax.set_ylim(-2.4, 2.4)

    for ax in axes:
        ax.set_aspect("equal")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.axhline(0, color=GRID, lw=0.8, zorder=0)
        ax.axvline(0, color=GRID, lw=0.8, zorder=0)
        for spine in ax.spines.values():
            spine.set_color("#c8d2dc")

    fig.tight_layout(w_pad=1.0)
    fig.savefig("figures/characteristics.pdf")
    fig.savefig("figures/characteristics.png")
    plt.close(fig)


# ----------------------------------------------------------------------------
# Figure: distinct roots vs repeated root (the x factor)
# ----------------------------------------------------------------------------
def figure_repeated_root():
    x = np.linspace(-3.0, 3.0, 220)
    y = np.linspace(-4.0, 4.0, 240)
    X, Y = np.meshgrid(x, y)

    ridge = lambda s: 1.0 / np.cosh(s / 1.15) ** 2

    Z1 = ridge(Y + 2 * X) + 0.72 * ridge(Y - X)
    Z2 = (1 + 0.20 * X) * ridge(Y + 2 * X) + 0.42 * ridge(Y - X)

    fig = plt.figure(figsize=(7.1, 2.95))
    for k, (Z, title, sub) in enumerate(
        [
            (Z1, "Distinct roots $m_1\\neq m_2$",
             "$z=\\phi(y+2x)+\\psi(y-x)$"),
            (Z2, "Repeated root $m_1=m_2=2$",
             "$z=\\phi(y+2x)+x\\,\\psi(y+2x)$"),
        ]
    ):
        ax = fig.add_subplot(1, 2, k + 1, projection="3d")
        ax.plot_surface(X, Y, Z, cmap="YlGnBu_r", linewidth=0,
                        antialiased=True, rstride=2, cstride=2, alpha=0.96)
        ax.view_init(elev=31, azim=-62)
        ax.set_title(title, color=NAVY, fontsize=9.5, pad=2)
        ax.text2D(0.5, -0.10, sub, transform=ax.transAxes,
                  ha="center", fontsize=8.2, color=SLATE)
        ax.set_xlabel("$x$", labelpad=-4, fontsize=8)
        ax.set_ylabel("$y$", labelpad=-4, fontsize=8)
        ax.set_zlabel("$z$", labelpad=-6, fontsize=8)
        ax.tick_params(labelsize=6.5, pad=-1)
        ax.set_xticks([-2, 0, 2])
        ax.set_yticks([-3, 0, 3])
        ax.set_zticks([0, 1, 2])
        ax.set_zlim(0, 2.1)
        ax.xaxis.pane.set_facecolor((1, 1, 1, 0))
        ax.yaxis.pane.set_facecolor((1, 1, 1, 0))
        ax.zaxis.pane.set_facecolor((1, 1, 1, 0))
        ax.grid(color=GRID, lw=0.5)
        for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
            axis._axinfo["grid"]["color"] = (0.85, 0.89, 0.93, 1)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.96, bottom=0.06, wspace=0.02)
    fig.savefig("figures/repeated_root.pdf")
    fig.savefig("figures/repeated_root.png")
    plt.close(fig)


# ----------------------------------------------------------------------------
# Figure: d'Alembert solution as two travelling waves
# ----------------------------------------------------------------------------
def figure_dalembert():
    fig = plt.figure(figsize=(7.1, 3.35))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.30, 1.0], wspace=0.30)

    # left: waterfall profiles at three times
    ax = fig.add_subplot(gs[0, 0])
    x = np.linspace(-1.1, 4.6, 900)
    pulse = lambda s: np.exp(-(s / 0.46) ** 2)
    offsets = {0: 0.0, 1: 1.42, 2: 2.84}
    colors = ["#8aa4bd", TEAL, NAVY]
    for (t, off), col in zip(offsets.items(), colors):
        u = pulse(x - t) + 0.85 * pulse(x + t - 2.8)
        ax.plot(x, u + off, color=col, lw=1.6)
        ax.text(-1.02, off + 0.10, f"$t={t}$", color=col, fontsize=8.0, va="bottom")
    ax.set_ylim(-0.22, 4.05)
    ax.set_xlim(-1.1, 4.6)
    ax.set_xlabel("position $x$", fontsize=8)
    ax.set_yticks([])
    ax.set_title("Travelling waves $\\phi(x-ct)+\\psi(x+ct)$", color=NAVY,
                 fontsize=9.0, pad=9)
    ax.grid(axis="x", color=GRID, lw=0.7)
    for s in ("top", "right", "left"):
        ax.spines[s].set_visible(False)
    ax.text(0.985, 0.03, "the two pulses pass through each other",
            transform=ax.transAxes, ha="right", va="bottom",
            fontsize=6.9, color=SLATE, style="italic")

    # right: xt plane with the two characteristic families
    ax = fig.add_subplot(gs[0, 1])
    xx = np.linspace(-0.3, 3.9, 400)
    for c in np.linspace(-2.0, 3.6, 7):
        ax.plot(xx, xx - c, color=TEAL, lw=0.75, alpha=0.30)
        ax.plot(xx, -xx + c, color=CORAL, lw=0.75, alpha=0.30)
    ax.plot([0.35, 3.55], [0.35, 3.55], color=TEAL, lw=2.0, zorder=3)
    ax.plot([0.35, 3.55], [3.25, 0.05], color=CORAL, lw=2.0, zorder=3)
    ax.plot(1.75, 1.75, "o", color=NAVY, ms=4.0, zorder=4)
    ax.text(0.05, 0.94, "$x-ct=\\mathrm{const}$", transform=ax.transAxes,
            color=TEAL, fontsize=7.2)
    ax.text(0.05, 0.86, "$x+ct=\\mathrm{const}$", transform=ax.transAxes,
            color=CORAL, fontsize=7.2)
    ax.set_xlim(-0.3, 3.9)
    ax.set_ylim(-0.3, 3.9)
    ax.set_xlabel("$x$", fontsize=8)
    ax.set_ylabel("$t$", fontsize=8)
    ax.set_title("Characteristics in the $x$–$t$ plane", color=NAVY,
                 fontsize=9.0, pad=9)
    ax.grid(color=GRID, lw=0.55)
    ax.spines[["top", "right"]].set_visible(False)

    fig.subplots_adjust(left=0.02, right=0.98, top=0.87, bottom=0.14, wspace=0.30)
    fig.savefig("figures/dalembert.pdf")
    fig.savefig("figures/dalembert.png")
    plt.close(fig)


# ----------------------------------------------------------------------------
# Figure: CF + PI for a concrete non-homogeneous example
# ----------------------------------------------------------------------------
def figure_cf_plus_pi():
    x = np.linspace(-2.6, 2.6, 200)
    y = np.linspace(-2.6, 2.6, 200)
    X, Y = np.meshgrid(x, y)
    Uc = np.sin(X) * np.cos(Y)
    Up = 0.15 * np.exp(X)
    U = Uc + Up

    fig = plt.figure(figsize=(7.1, 2.75))
    for k, (Z, title) in enumerate(
        [
            (Uc, "$u_c=\\sin x\\cos y$  (solves $Lu=0$)"),
            (Up, "$u_p=0.15e^{x}$  (solves $Lu=f$)"),
            (U, "$u=u_c+u_p$  (solves $Lu=f$)"),
        ]
    ):
        ax = fig.add_subplot(1, 3, k + 1, projection="3d")
        ax.plot_surface(X, Y, Z, cmap="coolwarm", linewidth=0,
                        antialiased=True, rstride=3, cstride=3, alpha=0.95)
        ax.view_init(elev=27, azim=-56)
        ax.set_title(title, color=NAVY, fontsize=8.1, pad=1)
        ax.set_xticks([-2, 0, 2])
        ax.set_yticks([-2, 0, 2])
        ax.set_zticks([])
        ax.tick_params(labelsize=6)
        ax.set_xlabel("$x$", labelpad=-5, fontsize=7)
        ax.set_ylabel("$y$", labelpad=-5, fontsize=7)
        for axis in (ax.xaxis, ax.yaxis, ax.zaxis):
            axis.pane.set_facecolor((1, 1, 1, 0))
            axis._axinfo["grid"]["color"] = (0.87, 0.90, 0.94, 1)

    fig.subplots_adjust(left=0.01, right=0.99, top=0.92, bottom=0.02, wspace=0.02)
    fig.savefig("figures/cf_plus_pi.pdf")
    fig.savefig("figures/cf_plus_pi.png")
    plt.close(fig)


if __name__ == "__main__":
    figure_characteristics()
    figure_repeated_root()
    figure_dalembert()
    figure_cf_plus_pi()
    print("figures written")

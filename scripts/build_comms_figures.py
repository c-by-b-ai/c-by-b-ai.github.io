#!/usr/bin/env python3
"""
Build the Track 1 Cross-Model Concept Spectroscopy Comms Visual Kit (5 figures, PNG + SVG).

Style: Owain Evans / Truthful AI (arXiv:2611.10110) + Anthropic Transformer Circuits.
Light/white canvas, crisp sans-serif typography, restrained high-contrast palette,
explicit raw fractions alongside standardized percentages, exact HuggingFace checkpoints.
"""

from __future__ import annotations

import textwrap
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.lines import Line2D
import numpy as np

# ---------------------------------------------------------------------------
# Global Typography & Style
# ---------------------------------------------------------------------------
plt.rcParams.update({
    "font.family": "sans-serif",
    "font.sans-serif": ["DejaVu Sans"],
    "axes.edgecolor": "#CBD5E1",
    "axes.linewidth": 0.9,
    "axes.titlesize": 12,
    "axes.titleweight": "bold",
    "axes.labelsize": 10,
    "xtick.labelsize": 9,
    "ytick.labelsize": 9,
    "xtick.color": "#334155",
    "ytick.color": "#334155",
    "text.color": "#0F172A",
    "figure.facecolor": "#FFFFFF",
    "axes.facecolor": "#FFFFFF",
    "savefig.facecolor": "#FFFFFF",
    "savefig.dpi": 300,
    "svg.fonttype": "none",
})

OUT_DIR = Path(__file__).resolve().parent.parent / "site" / "posts" / "xmodel-concept-transfer" / "figures"

# Palette
SLATE_900 = "#0F172A"
SLATE_700 = "#334155"
SLATE_500 = "#64748B"
SLATE_300 = "#CBD5E1"
SLATE_200 = "#E2E8F0"
SLATE_100 = "#F1F5F9"
SLATE_50  = "#F8FAFC"

TEAL_DARK = "#0F766E"
TEAL_MID  = "#0D9488"
TEAL_SOFT = "#CCFBF1"
TEAL_PALE = "#F0FDFA"

BLUE_DARK = "#1D4ED8"
BLUE_MID  = "#2563EB"
BLUE_SOFT = "#DBEAFE"
BLUE_PALE = "#EFF6FF"

AMBER_DARK = "#B45309"
AMBER_MID  = "#D97706"
AMBER_SOFT = "#FEF3C7"
AMBER_PALE = "#FFFBEB"

RED_DARK  = "#B91C1C"
RED_MID   = "#DC2626"
RED_SOFT  = "#FEE2E2"
RED_PALE  = "#FEF2F2"

MODEL_COLORS = {
    "gemma4": TEAL_DARK,
    "qwen3": BLUE_DARK,
    "qwen35": AMBER_DARK,
}
MODEL_SOFT = {
    "gemma4": TEAL_PALE,
    "qwen3": BLUE_PALE,
    "qwen35": AMBER_PALE,
}


def save_both(fig: plt.Figure, stem: str) -> None:
    OUT_DIR.mkdir(parents=True, exist_ok=True)
    png_path = OUT_DIR / f"{stem}.png"
    svg_path = OUT_DIR / f"{stem}.svg"
    fig.savefig(png_path, dpi=300, bbox_inches="tight", pad_inches=0.22)
    fig.savefig(svg_path, bbox_inches="tight", pad_inches=0.22)
    plt.close(fig)
    print(f"Saved {png_path} and {svg_path}")


def add_round_box(ax, x, y, w, h, fc=SLATE_50, ec=SLATE_300, lw=1.0, r=0.012, zorder=1, ls="-"):
    patch = patches.FancyBboxPatch(
        (x, y), w, h,
        boxstyle=f"round,pad=0,rounding_size={r}",
        facecolor=fc, edgecolor=ec, linewidth=lw, linestyle=ls,
        transform=ax.transAxes, zorder=zorder, clip_on=False,
    )
    ax.add_patch(patch)
    return patch


# ---------------------------------------------------------------------------
# Verified Data Store (100% aligned with primary logs + raw external JSONs)
# ---------------------------------------------------------------------------

CONCEPTS = [
    ("C1", "Constraint Enables Capability", "Paradox · disparate domains"),
    ("C2", "Threshold of Integration", "Tipping point · disparate domains"),
    ("C3", "Irreversible Asymmetry", "Natural progression · time's arrow"),
    ("C4", "Self-Similarity Across Scale", "Nested part-mirrors-whole scaling"),
    ("C5", "Regular Recurrence", "Single-scale periodic unit"),
]

CELLS = {
    ("gemma4", "C1"): {
        "alpha": "1.80", "rand_alpha": "0.90",
        "base": (4, 10, 40.0), "rand": (0, 10, 0.0, "10/10 collapses"),
        "native": (8, 10, 80.0, "8/8 non-arch; p=0.0004 vs rand"),
        "split_cos": "-0.046", "split_a": (5, 8, 62.5), "split_b": (8, 8, 100.0),
        "unseen": (6, 8, 75.0), "splits_comb": (13, 16, 81.25),
        "splits_6": "43/48 (89.6%) · 21/24 (87.5%) uns",
        "peers": [("Q3→G4", 5, 10, 50.0, "+0.533"), ("Q3.5→G4", 7, 10, 70.0, "+0.493")],
        "flag": "strong",
    },
    ("qwen3", "C1"): {
        "alpha": "0.60", "rand_alpha": "0.60",
        "base": (2, 10, 20.0), "rand": (1, 10, 10.0, "0 loops"),
        "native": (6, 10, 60.0, "1 SUB; p=0.0286 vs rand"),
        "split_cos": "+0.030", "split_a": (5, 8, 62.5), "split_b": (0, 8, 0.0),
        "unseen": (4, 8, 50.0), "splits_comb": (5, 16, 31.25),
        "splits_6": "18/48 (37.5%) · 11/24 (45.8%) uns",
        "peers": [("G4→Q3", 1, 10, 10.0, "+0.613"), ("Q3.5→Q3", 2, 10, 20.0, "+0.647")],
        "flag": "fracture",
    },
    ("qwen35", "C1"): {
        "alpha": "0.80", "rand_alpha": "0.80",
        "base": (4, 10, 40.0), "rand": (5, 10, 50.0, "0 loops"),
        "native": (5, 10, 50.0, "ties Random 5/10; 3/5 open"),
        "split_cos": "+0.211*", "split_a": (6, 8, 75.0), "split_b": (4, 8, 50.0),
        "unseen": (6, 8, 75.0), "splits_comb": (10, 16, 62.5),
        "splits_6": "28/48 (58.3%) · 15/24 (62.5%) uns",
        "peers": [("G4→Q3.5", 6, 10, 60.0, "+0.508*"), ("Q3→Q3.5", 4, 10, 40.0, "+0.643*")],
        "flag": "caveat",
    },
    ("gemma4", "C2"): {
        "alpha": "1.80", "rand_alpha": "1.80",
        "base": (2, 8, 25.0), "rand": (0, 8, 0.0, "8/8 loops"),
        "native": (0, 8, 0.0, "unanimous ADDR; register dipole"),
        "split_cos": "+0.191", "split_a": (2, 8, 25.0), "split_b": (1, 8, 12.5),
        "unseen": (2, 8, 25.0), "splits_comb": (3, 16, 18.75),
        "splits_6": None,
        "peers": [("Q3→G4", 0, 8, 0.0, "+0.507"), ("Q3.5→G4", 2, 8, 25.0, "+0.630")],
        "flag": "null",
    },
    ("qwen3", "C2"): {
        "alpha": "0.75", "rand_alpha": "0.75",
        "base": (0, 8, 0.0), "rand": (1, 8, 12.5, "0 loops"),
        "native": (4, 8, 50.0, "1 SUB; p=0.077 vs base"),
        "split_cos": "+0.072", "split_a": (4, 8, 50.0), "split_b": (0, 8, 0.0),
        "unseen": (2, 8, 25.0), "splits_comb": (4, 16, 25.0),
        "splits_6": None,
        "peers": [("G4→Q3", 0, 8, 0.0, "+0.501"), ("Q3.5→Q3", 3, 8, 37.5, "+0.531")],
        "flag": "moderate",
    },
    ("qwen35", "C2"): {
        "alpha": "1.20", "rand_alpha": "1.20",
        "base": (0, 8, 0.0), "rand": (0, 8, 0.0, "0 loops"),
        "native": (3, 8, 37.5, "1 SUB; p=0.200 vs 0/8"),
        "split_cos": "+0.052", "split_a": (2, 8, 25.0), "split_b": (0, 8, 0.0),
        "unseen": (1, 8, 12.5), "splits_comb": (2, 16, 12.5),
        "splits_6": None,
        "peers": [("G4→Q3.5", 0, 8, 0.0, "+0.577"), ("Q3→Q3.5", 0, 8, 0.0, "+0.532")],
        "flag": "caveat",
    },
    ("gemma4", "C3"): {
        "alpha": "1.80", "rand_alpha": "1.80",
        "base": (1, 8, 12.5), "rand": (0, 8, 0.0, "8/8 loops"),
        "native": (7, 8, 87.5, "3 SUB; p=0.0007 vs rand"),
        "split_cos": "+0.151", "split_a": (5, 8, 62.5), "split_b": (7, 8, 87.5),
        "unseen": (5, 8, 62.5), "splits_comb": (12, 16, 75.0),
        "splits_6": None,
        "peers": [("Q3→G4", 5, 8, 62.5, "+0.609"), ("Q3.5→G4", 4, 8, 50.0, "+0.598")],
        "flag": "strong",
    },
    ("qwen3", "C3"): {
        "alpha": "0.45", "rand_alpha": "0.45",
        "base": (2, 8, 25.0), "rand": (2, 8, 25.0, "0 loops"),
        "native": (8, 8, 100.0, "4 SUB; p=0.0035 vs base/rand"),
        "split_cos": "+0.386", "split_a": (7, 8, 87.5), "split_b": (7, 8, 87.5),
        "unseen": (7, 8, 87.5), "splits_comb": (14, 16, 87.5),
        "splits_6": None,
        "peers": [("G4→Q3", 6, 8, 75.0, "+0.643"), ("Q3.5→Q3", 5, 8, 62.5, "+0.654")],
        "flag": "strong",
    },
    ("qwen35", "C3"): {
        "alpha": "0.80", "rand_alpha": "0.80",
        "base": (4, 8, 50.0), "rand": (3, 8, 37.5, "0 loops"),
        "native": (8, 8, 100.0, "3 SUB; p=0.0385 vs base"),
        "split_cos": "+0.268", "split_a": (7, 8, 87.5), "split_b": (8, 8, 100.0),
        "unseen": (8, 8, 100.0), "splits_comb": (15, 16, 93.75),
        "splits_6": None,
        "peers": [("G4→Q3.5", 8, 8, 100.0, "+0.639"), ("Q3→Q3.5", 8, 8, 100.0, "+0.726")],
        "flag": "strong",
    },
    ("gemma4", "C4"): {
        "alpha": "0.90", "rand_alpha": "0.90",
        "base": (0, 8, 0.0), "rand": (0, 8, 0.0, "8/8 loops"),
        "native": (8, 8, 100.0, "8/8 SUB; p=0.0002"),
        "split_cos": "+0.746", "split_a": (8, 8, 100.0), "split_b": (8, 8, 100.0),
        "unseen": (8, 8, 100.0), "splits_comb": (16, 16, 100.0),
        "splits_6": None,
        "peers": [("Q3→G4", 0, 8, 0.0, "+0.683"), ("Q3.5→G4", 0, 8, 0.0, "+0.707")],
        "flag": "paradox",
    },
    ("qwen3", "C4"): {
        "alpha": "0.25", "rand_alpha": "0.25",
        "base": (0, 8, 0.0), "rand": (0, 8, 0.0, "0 loops"),
        "native": (6, 8, 75.0, "6 SUB; p=0.0070"),
        "split_cos": "+0.733", "split_a": (7, 8, 87.5), "split_b": (2, 8, 25.0),
        "unseen": (4, 8, 50.0), "splits_comb": (9, 16, 56.25),
        "splits_6": None,
        "peers": [("G4→Q3", 0, 8, 0.0, "+0.737"), ("Q3.5→Q3", 0, 8, 0.0, "+0.787")],
        "flag": "paradox",
    },
    ("qwen35", "C4"): {
        "alpha": "0.60", "rand_alpha": "0.60",
        "base": (0, 8, 0.0), "rand": (0, 8, 0.0, "0 loops"),
        "native": (4, 8, 50.0, "2 SUB / 1 REJ; p=0.077"),
        "split_cos": "+0.753", "split_a": (1, 8, 12.5), "split_b": (2, 8, 25.0),
        "unseen": (2, 8, 25.0), "splits_comb": (3, 16, 18.75),
        "splits_6": None,
        "peers": [("G4→Q3.5", 0, 8, 0.0, "+0.755"), ("Q3→Q3.5", 2, 8, 25.0, "+0.783")],
        "flag": "paradox",
    },
    ("gemma4", "C5"): {
        "alpha": "0.75", "rand_alpha": "0.75",
        "base": (2, 8, 25.0), "rand": (0, 8, 0.0, "8/8 loops"),
        "native": (7, 8, 87.5, "3 SUB; p=0.0014 vs rand"),
        "split_cos": "+0.729", "split_a": (3, 8, 37.5), "split_b": (6, 8, 75.0),
        "unseen": (4, 8, 50.0), "splits_comb": (9, 16, 56.25),
        "splits_6": None,
        "peers": [("Q3→G4", 0, 8, 0.0, "+0.631"), ("Q3.5→G4", 1, 8, 12.5, "+0.639")],
        "flag": "moderate",
    },
    ("qwen3", "C5"): {
        "alpha": "0.25", "rand_alpha": "0.25",
        "base": (1, 8, 12.5), "rand": (0, 8, 0.0, "0 loops"),
        "native": (8, 8, 100.0, "5 SUB; 1 loop; p=0.0002"),
        "split_cos": "+0.755", "split_a": (8, 8, 100.0), "split_b": (8, 8, 100.0),
        "unseen": (8, 8, 100.0), "splits_comb": (16, 16, 100.0),
        "splits_6": None,
        "peers": [("G4→Q3", 4, 8, 50.0, "+0.610"), ("Q3.5→Q3", 5, 8, 62.5, "+0.692")],
        "flag": "strong",
    },
    ("qwen35", "C5"): {
        "alpha": "0.60", "rand_alpha": "0.60",
        "base": (1, 8, 12.5), "rand": (1, 8, 12.5, "0 loops"),
        "native": (7, 8, 87.5, "4 SUB; p=0.0101 vs base/rand"),
        "split_cos": "+0.711", "split_a": (5, 8, 62.5), "split_b": (8, 8, 100.0),
        "unseen": (6, 8, 75.0), "splits_comb": (13, 16, 81.25),
        "splits_6": None,
        "peers": [("G4→Q3.5", 5, 8, 62.5, "+0.638"), ("Q3→Q3.5", 5, 8, 62.5, "+0.693")],
        "flag": "strong",
    },
}


# ---------------------------------------------------------------------------
# Figure 0: Hero Card (16:9 Executive Summary)
# ---------------------------------------------------------------------------
def build_fig0_hero_card() -> None:
    fig = plt.figure(figsize=(16.5, 8.6))
    gs = fig.add_gridspec(1, 3, width_ratios=[1.12, 1.05, 1.12],
                          wspace=0.16, left=0.175, right=0.975, top=0.81, bottom=0.19)

    # Flush-left Figure Header using fig.text (zero data-coord mismatch)
    fig.text(0.025, 0.955, "Multi-Layer Abstract Concept Steering Across Three 4B-Class Checkpoints",
             fontsize=18.0, fontweight="bold", color=SLATE_900, va="top", ha="left")
    fig.text(
        0.025, 0.905,
        "15-cell dense evaluation (5 concepts × 3 checkpoints: google/gemma-4-e4b-it L5–14, Qwen/Qwen3-4B-Instruct-2507 L14–23, "
        "Qwen/Qwen3.5-4B Cycle 3 L11–15)\n"
        "Stateless blind claude-opus-5-5 judging (3 repeats, max_tokens=2000, 0 errors, $31.75 across 1,274 items; plus 168-item PyTorch/CUDA C3 replication)",
        fontsize=9.6, color=SLATE_700, va="top", ha="left", linespacing=1.35,
    )
    # Subtle rule under header
    line_ax = fig.add_axes([0.025, 0.848, 0.95, 0.002])
    line_ax.axis("off")
    line_ax.plot([0, 1], [0.5, 0.5], color=SLATE_200, lw=1.3)

    # ---------------- Panel A: Native Steering (14/15 Cells) ----------------
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_xlim(-3, 134)
    ax1.set_ylim(-0.6, 4.7)
    ax1.invert_yaxis()
    ax1.spines[["top", "right"]].set_visible(False)
    ax1.set_title("A. Native Steering (14/15 Cells Active)", loc="left", pad=10, fontsize=11.2)

    y_pos = np.arange(5)
    offsets = {"gemma4": -0.24, "qwen3": 0.0, "qwen35": 0.24}

    for i, (cid, cname, _) in enumerate(CONCEPTS):
        if i % 2 == 0:
            ax1.axhspan(i - 0.44, i + 0.44, color=SLATE_50, zorder=0)
        for m in ["gemma4", "qwen3", "qwen35"]:
            c = CELLS[(m, cid)]
            yy = i + offsets[m]
            nat_k, nat_n, nat_p = c["native"][:3]
            bas_k, bas_n, bas_p = c["base"]
            rnd_k, rnd_n, rnd_p = c["rand"][:3]

            ax1.plot([bas_p, nat_p], [yy, yy], color=MODEL_COLORS[m], lw=2.3, alpha=0.55, zorder=2)
            ax1.scatter([bas_p], [yy], s=44, facecolor="#FFFFFF", edgecolor=SLATE_500, lw=1.4, zorder=3)
            ax1.scatter([rnd_p], [yy], s=44, marker="x", color=RED_MID if m == "gemma4" else SLATE_500, lw=1.5, zorder=3)
            is_null = (m == "gemma4" and cid == "C2")
            ax1.scatter([nat_p], [yy], s=72, facecolor=RED_MID if is_null else MODEL_COLORS[m],
                        edgecolor="#FFFFFF", lw=0.8, zorder=4)

            max_x = max(nat_p, bas_p, rnd_p)
            tag = f"{nat_k}/{nat_n} ({nat_p:.0f}%)" if nat_p % 1 == 0 else f"{nat_k}/{nat_n} ({nat_p:.1f}%)"
            if m == "qwen35" and cid == "C1":
                tag += " =Rand"
            elif m == "qwen35" and cid == "C2":
                tag += " p=.20"
            elif m == "gemma4" and cid == "C2":
                tag = "0/8 (0%) Null"
            ax1.text(max_x + 2.8, yy, tag, va="center", ha="left", fontsize=7.6,
                     fontweight="bold" if (nat_p >= 75 or is_null) else "normal",
                     color=RED_DARK if is_null else MODEL_COLORS[m])

    ax1.set_yticks(y_pos)
    ax1.set_yticklabels([f"{cid}: {cname}" for cid, cname, _ in CONCEPTS], fontsize=8.8, fontweight="bold")
    ax1.set_xticks([0, 20, 40, 60, 80, 100])
    ax1.set_xlabel("Blind Enactment Rate (%)", fontsize=9.2)
    ax1.grid(axis="x", color=SLATE_200, lw=0.7, linestyle="--")

    leg_A = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=TEAL_DARK, markersize=7, label="Gemma 4 (L5–14)"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE_DARK, markersize=7, label="Qwen 3 (L14–23)"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=AMBER_DARK, markersize=7, label="Qwen 3.5 Cycle 3 (L11–15)"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor="#FFF", markeredgecolor=SLATE_500, markersize=6, label="Baseline"),
        Line2D([0], [0], marker="x", color=SLATE_500, linestyle="none", markersize=6, label="Random Control"),
    ]
    ax1.legend(handles=leg_A, loc="upper center", bbox_to_anchor=(0.45, -0.115),
               frameon=True, facecolor="#FFFFFF", edgecolor=SLATE_200, fontsize=7.4, ncol=2)

    # ---------------- Panel B: Unseen-Domain Split Generalization ----------------
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_xlim(0, 134)
    ax2.set_ylim(-0.6, 4.7)
    ax2.invert_yaxis()
    ax2.spines[["top", "right"]].set_visible(False)
    ax2.set_title("B. Unseen-Domain Split Generalization", loc="left", pad=10, fontsize=11.2)

    for i, (cid, cname, _) in enumerate(CONCEPTS):
        if i % 2 == 0:
            ax2.axhspan(i - 0.44, i + 0.44, color=SLATE_50, zorder=0)
        for m in ["gemma4", "qwen3", "qwen35"]:
            c = CELLS[(m, cid)]
            yy = i + offsets[m]
            if cid == "C1":
                uk, un, up = (21, 24, 87.5) if m == "gemma4" else ((11, 24, 45.8) if m == "qwen3" else (15, 24, 62.5))
            else:
                uk, un, up = c["unseen"]

            ax2.barh(yy, up, height=0.20, color=MODEL_COLORS[m], alpha=0.88, zorder=3)
            pct_str = f"{up:.0f}%" if up % 1 == 0 else f"{up:.1f}%"
            ax2.text(up + 2.5, yy, f"{uk}/{un} ({pct_str})", va="center", ha="left",
                     fontsize=7.8, fontweight="bold" if up >= 75 else "normal", color=MODEL_COLORS[m])

    ax2.set_yticks(y_pos)
    ax2.set_yticklabels([""] * 5)
    ax2.set_xticks([0, 20, 40, 60, 80, 100])
    ax2.set_xlabel("Strictly Unseen-Domain Enactment (%)", fontsize=9.2)
    ax2.grid(axis="x", color=SLATE_200, lw=0.7, linestyle="--")

    ax2.text(
        0.50, -0.125,
        "4/5 concepts reach 75%–100% unseen enactment.\n"
        "No single checkpoint ranks #1 across all 5 concepts\n"
        "(C1: 24 unseen / 6 halves; C2–C5: 8 unseen / 2 halves).",
        transform=ax2.transAxes, ha="center", va="top", fontsize=7.5, color=SLATE_700,
        bbox=dict(boxstyle="round,pad=0.38", facecolor=SLATE_50, edgecolor=SLATE_200, lw=0.8),
    )

    # ---------------- Panel C: Cross-Checkpoint Transfer vs. Cosine ----------------
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.set_xlim(0.45, 0.83)
    ax3.set_ylim(-6, 108)
    ax3.spines[["top", "right"]].set_visible(False)
    ax3.set_title("C. Cross-Checkpoint Transfer (30 Pairs)", loc="left", pad=10, fontsize=11.2)

    c_markers = {"C1": "s", "C2": "^", "C3": "o", "C4": "D", "C5": "P"}
    c_colors  = {"C1": BLUE_MID, "C2": SLATE_500, "C3": TEAL_DARK, "C4": RED_MID, "C5": AMBER_MID}
    c_names_short = {
        "C1": "C1 Constraint Enables Cap.",
        "C2": "C2 Threshold of Integration",
        "C3": "C3 Irreversible Asymmetry",
        "C4": "C4 Self-Similarity (Paradox)",
        "C5": "C5 Regular Recurrence",
    }

    pairs_30 = [
        ("C1", 0.533, 50.0), ("C1", 0.493, 70.0), ("C1", 0.643, 40.0),
        ("C1", 0.508, 60.0), ("C1", 0.647, 20.0), ("C1", 0.613, 10.0),
        ("C2", 0.507, 0.0),  ("C2", 0.630, 25.0), ("C2", 0.532, 0.0),
        ("C2", 0.577, 0.0),  ("C2", 0.531, 37.5), ("C2", 0.501, 0.0),
        ("C3", 0.6091, 62.5), ("C3", 0.5980, 50.0), ("C3", 0.7262, 100.0),
        ("C3", 0.6390, 100.0), ("C3", 0.6540, 62.5), ("C3", 0.6432, 75.0),
        ("C4", 0.683, 0.0),  ("C4", 0.707, 0.0), ("C4", 0.783, 25.0),
        ("C4", 0.755, 0.0),  ("C4", 0.787, 0.0), ("C4", 0.737, 0.0),
        ("C5", 0.631, 0.0),  ("C5", 0.639, 12.5), ("C5", 0.693, 62.5),
        ("C5", 0.638, 62.5), ("C5", 0.692, 62.5), ("C5", 0.610, 50.0),
    ]

    rect = patches.FancyBboxPatch((0.672, -4), 0.138, 34, boxstyle="round,pad=0,rounding_size=0.01",
                                  facecolor=RED_PALE, edgecolor=RED_MID, lw=1.0, ls="--", zorder=1)
    ax3.add_patch(rect)
    ax3.text(0.741, 32.5, "C4 Cosine Paradox:\ncos +0.68–0.79, yet 0%–25%", ha="center", va="bottom",
             fontsize=7.5, fontweight="bold", color=RED_DARK)

    y_jitter_map = {
        ("C2", 0.507): 1.3, ("C2", 0.532): -1.5, ("C2", 0.577): 1.3, ("C2", 0.501): -1.5,
        ("C4", 0.683): -1.5, ("C4", 0.707): 1.5, ("C4", 0.755): -1.5, ("C4", 0.787): 1.5, ("C4", 0.737): -1.5,
        ("C5", 0.693): 1.6, ("C5", 0.638): -1.6, ("C5", 0.692): 0.0,
    }
    for cid, cosv, pct in pairs_30:
        yp = pct + y_jitter_map.get((cid, cosv), 0.0)
        ax3.scatter([cosv], [yp], s=58, marker=c_markers[cid], color=c_colors[cid],
                    edgecolor="#FFFFFF", lw=0.7, alpha=0.92, zorder=4)

    ax3.annotate("C3 Q3→Q3.5\n8/8 (100%)", xy=(0.7262, 100.0), xytext=(0.742, 87),
                 fontsize=7.5, fontweight="bold", color=TEAL_DARK,
                 arrowprops=dict(arrowstyle="-", color=TEAL_DARK, lw=0.9))
    ax3.annotate("C3 G4→Q3.5\n8/8 (100%)", xy=(0.6390, 100.0), xytext=(0.510, 95),
                 fontsize=7.5, fontweight="bold", color=TEAL_DARK,
                 arrowprops=dict(arrowstyle="-", color=TEAL_DARK, lw=0.9))
    ax3.annotate("C1 into Gemma 4\n50%–70%", xy=(0.493, 70.0), xytext=(0.458, 82),
                 fontsize=7.5, fontweight="bold", color=BLUE_DARK,
                 arrowprops=dict(arrowstyle="-", color=BLUE_DARK, lw=0.9))

    ax3.set_xlabel("Zero-Leakage RidgeSVD Cosine Alignment", fontsize=9.2)
    ax3.set_ylabel("Recipient Blind Enactment (%)", fontsize=9.2)
    ax3.grid(True, color=SLATE_200, lw=0.7, linestyle="--")

    leg_C = [Line2D([0], [0], marker=c_markers[k], color="none", markerfacecolor=c_colors[k],
                    markersize=6.5, label=c_names_short[k]) for k in ["C1", "C2", "C3", "C4", "C5"]]
    ax3.legend(handles=leg_C, loc="upper center", bbox_to_anchor=(0.50, -0.115),
               frameon=True, facecolor="#FFFFFF", edgecolor=SLATE_200, fontsize=7.2, ncol=2)

    fig.text(
        0.025, 0.015,
        "Gemma 4 Random Control: 42/42 catastrophic collapses (39 loops, 1 empty 0w, 2 stubs; 0% enactment) vs. 0/238 steered runs (32/32 vs. 0/160 on C2–C5).  "
        "Caveat: checkpoints differ in pretraining diet, post-training, and layer bands; differences are not attributed solely to attention wiring.",
        fontsize=8.0, color=SLATE_700, ha="left",
    )

    save_both(fig, "fig0_hero_card")


# ---------------------------------------------------------------------------
# Figure 1: Complete 15-Cell Matrix (5 Concepts x 3 Checkpoints)
# ---------------------------------------------------------------------------
def build_fig1_15cell_matrix() -> None:
    fig = plt.figure(figsize=(17.4, 12.6))
    ax = fig.add_axes([0.01, 0.02, 0.98, 0.96])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.015, 0.985, "Complete 15-Cell Dense Concept Matrix (5 Concepts × 3 Checkpoints)",
            fontsize=17, fontweight="bold", color=SLATE_900, va="top")
    ax.text(
        0.015, 0.959,
        "All cells evaluated under stateless blind claude-opus-5-5 judging (3 repeats, max_tokens=2000, 0 API errors).  "
        "Exact raw fractions shown alongside standardized percentages.",
        fontsize=9.8, color=SLATE_700, va="top",
    )

    # Clean non-overlapping legend row directly below subtitle
    legend_items = [
        (TEAL_PALE, TEAL_DARK, "Strong Native + Transfer/Splits"),
        (BLUE_PALE, BLUE_DARK, "Mixed / Domain-Fractured"),
        (AMBER_PALE, AMBER_DARK, "C4 Cosine Paradox (0%–25% X-Model)"),
        (RED_PALE, RED_DARK, "Native Null / Stat-Flat Caveat"),
    ]
    lx = 0.205
    for fc, ec, lbl in legend_items:
        add_round_box(ax, lx, 0.922, 0.013, 0.016, fc=fc, ec=ec, lw=1.2, r=0.003)
        ax.text(lx + 0.018, 0.930, lbl, fontsize=8.2, color=SLATE_700, va="center")
        lx += 0.195

    col_x = [0.205, 0.468, 0.731]
    col_w = 0.254
    models = ["gemma4", "qwen3", "qwen35"]
    col_sub = {
        "gemma4": "L5–14 (SW 512 + 5:1 Full Attn · Think ON)",
        "qwen3": "L14–23 (Pure Full Attn · Think OFF)",
        "qwen35": "Cycle 3 L11–15 (Full→3×GDN→Full · Think OFF, pp=1.5)",
    }
    col_ckpt = {
        "gemma4": "google/gemma-4-e4b-it",
        "qwen3": "Qwen/Qwen3-4B-Instruct-2507",
        "qwen35": "Qwen/Qwen3.5-4B",
    }

    for j, m in enumerate(models):
        add_round_box(ax, col_x[j], 0.860, col_w, 0.048, fc=MODEL_SOFT[m], ec=MODEL_COLORS[m], lw=1.3, r=0.006)
        ax.text(col_x[j] + col_w / 2, 0.892, col_ckpt[m], ha="center", va="center",
                fontsize=10.2, fontweight="bold", color=MODEL_COLORS[m])
        ax.text(col_x[j] + col_w / 2, 0.871, col_sub[m], ha="center", va="center",
                fontsize=7.6, color=SLATE_700)

    row_top = 0.846
    row_h = 0.151
    row_gap = 0.012

    flag_styles = {
        "strong": (TEAL_PALE, TEAL_DARK),
        "moderate": (SLATE_50, SLATE_300),
        "fracture": (BLUE_PALE, BLUE_DARK),
        "paradox": (AMBER_PALE, AMBER_DARK),
        "caveat": (RED_PALE, AMBER_DARK),
        "null": (RED_PALE, RED_DARK),
    }

    for i, (cid, cname, ctype) in enumerate(CONCEPTS):
        ry = row_top - (i + 1) * row_h - i * row_gap
        add_round_box(ax, 0.015, ry, 0.180, row_h, fc=SLATE_100, ec=SLATE_300, lw=1.0, r=0.006)
        ax.text(0.025, ry + row_h - 0.020, f"{cid}", fontsize=12, fontweight="bold", color=SLATE_900, va="top")
        wrapped_name = "\n".join(textwrap.wrap(cname, width=18))
        ax.text(0.025, ry + row_h - 0.046, wrapped_name, fontsize=9.8, fontweight="bold", color=SLATE_900, va="top")
        ax.text(0.025, ry + 0.045, ctype, fontsize=7.8, color=SLATE_700, va="bottom")
        n_txt = "10 prompts (8 non-arch splits)" if cid == "C1" else "8 balanced prompts (4 domains)"
        ax.text(0.025, ry + 0.016, n_txt, fontsize=7.3, color=SLATE_500, va="bottom")

        for j, m in enumerate(models):
            cx = col_x[j]
            cell = CELLS[(m, cid)]
            fc, ec = flag_styles[cell["flag"]]
            add_round_box(ax, cx, ry, col_w, row_h, fc=fc, ec=ec, lw=1.2, r=0.006)

            nk, nn, npct, nnote = cell["native"]
            bk, bn, bpct = cell["base"]
            rk, rn, rpct, rnote = cell["rand"]

            pct_lbl = f"{npct:.0f}%" if npct % 1 == 0 else f"{npct:.1f}%"
            nat_color = RED_DARK if cell["flag"] == "null" else (AMBER_DARK if cell["flag"] == "caveat" else SLATE_900)
            ax.text(cx + 0.010, ry + row_h - 0.014, f"Native: {nk}/{nn} ({pct_lbl})",
                    fontsize=9.6, fontweight="bold", color=nat_color, va="top")

            ax.text(cx + col_w - 0.010, ry + row_h - 0.015, f"α = {cell['alpha']}",
                    fontsize=8.0, fontweight="bold", color=MODEL_COLORS[m], va="top", ha="right",
                    bbox=dict(boxstyle="round,pad=0.22", facecolor="#FFFFFF", edgecolor=MODEL_COLORS[m], lw=0.7))

            bar_x = cx + 0.010
            bar_y = ry + row_h - 0.044
            bar_w = col_w - 0.020
            bar_h = 0.011
            ax.add_patch(patches.Rectangle((bar_x, bar_y), bar_w, bar_h, facecolor="#E2E8F0", edgecolor="none",
                                           transform=ax.transAxes, zorder=2))
            fill_c = RED_MID if cell["flag"] == "null" else MODEL_COLORS[m]
            ax.add_patch(patches.Rectangle((bar_x, bar_y), bar_w * (npct / 100.0), bar_h,
                                           facecolor=fill_c, edgecolor="none", alpha=0.85,
                                           transform=ax.transAxes, zorder=3))
            bx = bar_x + bar_w * (bpct / 100.0)
            ax.plot([bx, bx], [bar_y - 0.003, bar_y + bar_h + 0.003], color=SLATE_900, lw=1.6,
                    transform=ax.transAxes, zorder=4)

            bp_s = f"{bpct:.0f}%" if bpct % 1 == 0 else f"{bpct:.1f}%"
            rp_s = f"{rpct:.0f}%" if rpct % 1 == 0 else f"{rpct:.1f}%"
            rand_col = RED_DARK if "loops" in rnote or "collapses" in rnote else SLATE_700
            ax.text(cx + 0.010, ry + row_h - 0.056,
                    f"Base {bk}/{bn} ({bp_s}) · Rand {rk}/{rn} ({rp_s}, {rnote})",
                    fontsize=7.3, color=rand_col, va="top")
            ax.text(cx + 0.010, ry + row_h - 0.075, nnote, fontsize=7.2, color=SLATE_700, va="top", style="italic")

            ax.plot([cx + 0.008, cx + col_w - 0.008], [ry + 0.059, ry + 0.059], color=SLATE_200, lw=0.8,
                    transform=ax.transAxes)

            sak, san, sap = cell["split_a"]
            sbk, sbn, sbp = cell["split_b"]
            uk, un, up = cell["unseen"]
            sap_s = f"{sap:.0f}%" if sap % 1 == 0 else f"{sap:.1f}%"
            sbp_s = f"{sbp:.0f}%" if sbp % 1 == 0 else f"{sbp:.1f}%"
            up_s  = f"{up:.0f}%" if up % 1 == 0 else f"{up:.1f}%"
            ax.text(cx + 0.010, ry + 0.051,
                    f"Splits (cos {cell['split_cos']}): A {sak}/{san} ({sap_s}) · B {sbk}/{sbn} ({sbp_s}) · Uns {uk}/{un} ({up_s})",
                    fontsize=7.2, color=SLATE_900, va="top")

            if cell["splits_6"]:
                ax.text(cx + 0.010, ry + 0.032, f"6-half pool: {cell['splits_6']}",
                        fontsize=7.1, fontweight="bold", color=MODEL_COLORS[m], va="top")

            p_strs = []
            for plbl, pk, pn, pp, pcos in cell["peers"]:
                pp_s = f"{pp:.0f}%" if pp % 1 == 0 else f"{pp:.1f}%"
                p_strs.append(f"{plbl}: {pk}/{pn} ({pp_s}, {pcos})")
            peer_y = ry + 0.014 if cell["splits_6"] else ry + 0.025
            ax.text(cx + 0.010, peer_y, "Peer in: " + "  |  ".join(p_strs),
                    fontsize=7.15, fontweight="bold", color=SLATE_900, va="top")

    ax.text(
        0.015, 0.008,
        "*C1 Qwen 3.5 Cycle 3 split/cross-model cosines are from 10L L11–20 (+0.211 / +0.508 / +0.643); Cycle 3 steered the L11–15 subset at α=0.80.  Black tick on bar = Unsteered Baseline.",
        fontsize=7.8, color=SLATE_700, va="bottom",
    )

    save_both(fig, "fig1_15cell_matrix")


# ---------------------------------------------------------------------------
# Figure 2: Static Cosine Four-Quadrant Breakdown + Twin Inversion
# ---------------------------------------------------------------------------
def build_fig2_cosine_four_quadrants() -> None:
    fig = plt.figure(figsize=(16.5, 9.0))
    gs = fig.add_gridspec(1, 2, width_ratios=[1.28, 1.0], wspace=0.20,
                          left=0.055, right=0.975, top=0.86, bottom=0.12)

    fig.suptitle("Four-Way Breakdown of Static Vector Cosine as a Behavioral Proxy",
                 fontsize=16.5, fontweight="bold", color=SLATE_900, x=0.055, ha="left", y=0.96)
    fig.text(0.055, 0.912,
             "Comparing static cosine (split-half cos(A, B) or zero-leakage RidgeSVD alignment) against blind behavioral enactment across all 15 cells & 30 pairs",
             fontsize=10.0, color=SLATE_700, ha="left")

    # ---------------- Panel A: Scatter + Four Quadrants ----------------
    ax = fig.add_subplot(gs[0, 0])
    ax.set_xlim(-0.12, 0.87)
    ax.set_ylim(-6, 108)
    ax.spines[["top", "right"]].set_visible(False)
    ax.set_title("A. Static Cosine vs. Blind Enactment Across All 30 Cross-Model Pairs & Key Splits",
                 loc="left", pad=10, fontsize=11.0)

    ax.add_patch(patches.FancyBboxPatch((-0.10, 62), 0.23, 43, boxstyle="round,pad=0,rounding_size=0.015",
                                        facecolor=TEAL_PALE, edgecolor=TEAL_MID, lw=1.0, ls="--", zorder=1))
    ax.add_patch(patches.FancyBboxPatch((0.672, -4), 0.168, 33, boxstyle="round,pad=0,rounding_size=0.015",
                                        facecolor=RED_PALE, edgecolor=RED_MID, lw=1.0, ls="--", zorder=1))
    ax.add_patch(patches.FancyBboxPatch((0.145, -4), 0.10, 14, boxstyle="round,pad=0,rounding_size=0.015",
                                        facecolor=AMBER_PALE, edgecolor=AMBER_MID, lw=1.0, ls="--", zorder=1))

    pairs_30 = [
        ("C1", 0.533, 50.0), ("C1", 0.493, 70.0), ("C1", 0.643, 40.0),
        ("C1", 0.508, 60.0), ("C1", 0.647, 20.0), ("C1", 0.613, 10.0),
        ("C2", 0.507, 0.0),  ("C2", 0.630, 25.0), ("C2", 0.532, 0.0),
        ("C2", 0.577, 0.0),  ("C2", 0.531, 37.5), ("C2", 0.501, 0.0),
        ("C3", 0.6091, 62.5), ("C3", 0.5980, 50.0), ("C3", 0.7262, 100.0),
        ("C3", 0.6390, 100.0), ("C3", 0.6540, 62.5), ("C3", 0.6432, 75.0),
        ("C4", 0.683, 0.0),  ("C4", 0.707, 0.0), ("C4", 0.783, 25.0),
        ("C4", 0.755, 0.0),  ("C4", 0.787, 0.0), ("C4", 0.737, 0.0),
        ("C5", 0.631, 0.0),  ("C5", 0.639, 12.5), ("C5", 0.693, 62.5),
        ("C5", 0.638, 62.5), ("C5", 0.692, 62.5), ("C5", 0.610, 50.0),
    ]
    c_cols = {"C1": BLUE_MID, "C2": SLATE_500, "C3": TEAL_DARK, "C4": RED_MID, "C5": AMBER_MID}
    y_jit = {("C2", 0.507): 1.4, ("C2", 0.532): -1.4, ("C2", 0.577): 1.4, ("C2", 0.501): -1.4,
             ("C4", 0.683): -1.4, ("C4", 0.707): 1.6, ("C4", 0.755): -1.4, ("C4", 0.787): 1.6, ("C4", 0.737): -1.4,
             ("C5", 0.693): 1.6, ("C5", 0.638): -1.6}
    for cid, cx, cy in pairs_30:
        ax.scatter([cx], [cy + y_jit.get((cid, cx), 0.0)], s=52, color=c_cols[cid],
                   edgecolor="#FFFFFF", lw=0.7, alpha=0.88, zorder=3)

    ax.scatter([-0.0463, 0.0281], [81.25, 93.75], s=110, marker="*", color=TEAL_DARK,
               edgecolor=SLATE_900, lw=0.7, zorder=5)
    ax.text(-0.09, 64.0,
            "1. Near-Zero Overlap → Unified Behavior\n"
            "Gemma 4 C1 splits:\n"
            "• orig cos = -0.046 → 13/16 (81.3%, 6/8 uns)\n"
            "• perm2 cos = +0.028 → 15/16 (93.8%, 8/8 uns)",
            fontsize=7.4, color=TEAL_DARK, fontweight="bold", va="bottom", ha="left")

    # Quadrant 2 label placed cleanly above the red zone with opaque background so no line cuts across text
    ax.text(0.845, 30.5,
            "2. Study-Highest Cosine → Near-Zero Precision\n"
            "C4 Self-Similarity (6 pairs):\n"
            "cos +0.683–0.787 (margin +0.135–0.173)\n"
            "→ 0%–25% cross-model enactment (2/48)",
            fontsize=7.3, color=RED_DARK, fontweight="bold", va="bottom", ha="right",
            zorder=7,
            bbox=dict(boxstyle="round,pad=0.32", facecolor=RED_PALE, edgecolor=RED_MID, lw=0.9, alpha=1.0))

    # Quadrant 3: Qwen 3 C4 Split A vs Split B at cos = +0.733
    ax.plot([0.733, 0.733], [25.0, 87.5], color=BLUE_DARK, lw=2.2, ls=":", zorder=2.5)
    ax.scatter([0.733, 0.733], [87.5, 25.0], s=85, marker="D", color=BLUE_DARK, edgecolor="#FFFFFF", lw=0.9, zorder=5)
    ax.annotate("3. Identical Split Cosine → Divergent Halves\nQwen 3 C4 (cos = +0.733, equal on-axis):\nSplit A 7/8 (87.5%) vs. Split B 2/8 (25%)",
                xy=(0.733, 60.0), xytext=(0.23, 76.0),
                fontsize=7.5, color=BLUE_DARK, fontweight="bold", zorder=8,
                bbox=dict(boxstyle="round,pad=0.35", facecolor=BLUE_PALE, edgecolor=BLUE_DARK, lw=0.9, alpha=1.0),
                arrowprops=dict(arrowstyle="->", color=BLUE_DARK, lw=1.1))

    # Quadrant 4: Gemma 4 C2 register confound
    ax.scatter([0.1907], [0.0], s=95, marker="X", color=AMBER_DARK, edgecolor=SLATE_900, lw=0.7, zorder=5)
    ax.annotate("4. Positive Overlap on Confound\nGemma 4 C2 (cos = +0.191 → 0/8 Native)\nChecklist vs. curatorial-prestige dipole",
                xy=(0.1907, 1.8), xytext=(0.04, 28.0),
                fontsize=7.5, color=AMBER_DARK, fontweight="bold",
                bbox=dict(boxstyle="round,pad=0.35", facecolor=AMBER_PALE, edgecolor=AMBER_MID, lw=0.9),
                arrowprops=dict(arrowstyle="->", color=AMBER_DARK, lw=1.1))

    ax.annotate("C3 Irreversible Asymmetry\nQ3→Q3.5 & G4→Q3.5: 8/8 (100%)",
                xy=(0.6390, 100.0), xytext=(0.24, 97.5),
                fontsize=7.5, color=TEAL_DARK, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=TEAL_DARK, lw=0.9))

    ax.set_xlabel("Static Cosine Alignment (Split cos(A, B) or Zero-Leakage RidgeSVD cos)", fontsize=9.5)
    ax.set_ylabel("Blind Behavioral Enactment (%)", fontsize=9.5)
    ax.grid(True, color=SLATE_200, lw=0.7, linestyle="--")

    leg_items = [
        Line2D([0], [0], marker="o", color="none", markerfacecolor=BLUE_MID, markersize=6.5, label="C1 X-Model"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=SLATE_500, markersize=6.5, label="C2 X-Model"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=TEAL_DARK, markersize=6.5, label="C3 X-Model"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=RED_MID, markersize=6.5, label="C4 X-Model"),
        Line2D([0], [0], marker="o", color="none", markerfacecolor=AMBER_MID, markersize=6.5, label="C5 X-Model"),
        Line2D([0], [0], marker="*", color="none", markerfacecolor=TEAL_DARK, markeredgecolor=SLATE_900, markersize=9, label="Split-Half (Combined %)"),
        Line2D([0], [0], marker="D", color="none", markerfacecolor=BLUE_DARK, markersize=7, label="Qwen 3 C4 Split A vs B"),
    ]
    ax.legend(handles=leg_items, loc="upper center", bbox_to_anchor=(0.5, -0.105),
              ncol=4, frameon=True, facecolor="#FFFFFF", edgecolor=SLATE_200, fontsize=7.4)

    # ---------------- Panel B: Twin-Concept Inversion & Energy Decomposition ----------------
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.axis("off")
    ax2.set_xlim(0, 1)
    ax2.set_ylim(0, 1)
    ax2.set_title("B. Why C4 & C5 Invert in Qwen 3 / Qwen 3.5 (Shared Trunk vs. Target Width)",
                  loc="left", pad=10, fontsize=11.0)

    # Top box: Shared-Trunk Variance Decomposition (cos ~ 0.75)
    add_round_box(ax2, 0.0, 0.66, 1.0, 0.33, fc=SLATE_50, ec=SLATE_300, lw=1.0, r=0.015)
    ax2.text(0.03, 0.960, "1. Shared Pattern-Trunk Dominance (cos(C4, C5) = +0.728 to +0.759)",
             fontsize=9.2, fontweight="bold", color=SLATE_900, va="top")
    ax2.text(0.03, 0.918,
             "Decomposing two unit vectors at cos(θ) = 0.75 onto shared bisector (u+v)/||u+v||\n"
             "versus sibling contrast (u-v)/||u-v||:",
             fontsize=7.8, color=SLATE_700, va="top", linespacing=1.28)

    ax2.add_patch(patches.Rectangle((0.03, 0.768), 0.94 * 0.875, 0.062,
                                    facecolor=AMBER_MID, edgecolor="#FFFFFF", lw=1.0, transform=ax2.transAxes))
    ax2.add_patch(patches.Rectangle((0.03 + 0.94 * 0.875, 0.768), 0.94 * 0.125, 0.062,
                                    facecolor=RED_DARK, edgecolor="#FFFFFF", lw=1.0, transform=ax2.transAxes))
    ax2.text(0.03 + 0.94 * 0.4375, 0.799, "87.5% Shared Trunk  (cos²(θ/2) = 0.875)",
             ha="center", va="center", fontsize=8.4, fontweight="bold", color="#FFFFFF")
    ax2.text(0.97, 0.840, "12.5% Contrast (sin² = 0.125)", ha="right", va="bottom",
             fontsize=7.6, fontweight="bold", color=RED_DARK)
    ax2.text(0.03, 0.712,
             "Linear RidgeSVD preserves the 87.5% pattern trunk (shifting all 48 C4 cross-model outputs into\n"
             "emergence/microcosm prose), while attenuating the 12.5% nested-scale vs. periodic contrast.",
             fontsize=7.7, color=SLATE_700, va="center", linespacing=1.28)

    # Bottom box: Twin Inversion in Qwen 3 (α=0.25) & Qwen 3.5 Cycle 3 (α=0.60)
    add_round_box(ax2, 0.0, 0.0, 1.0, 0.625, fc="#FFFFFF", ec=SLATE_300, lw=1.0, r=0.015)
    ax2.text(0.03, 0.595, "2. Direct Twin Comparison at Matched α Inside Qwen Checkpoints",
             fontsize=9.2, fontweight="bold", color=SLATE_900, va="top")

    ax_in = ax2.inset_axes([0.30, 0.20, 0.67, 0.31])
    ax_in.set_xlim(0, 128)
    ax_in.spines[["top", "right"]].set_visible(False)
    labels_in = [
        "G4→Q3 (α=0.25)",
        "Q3.5→Q3 (α=0.25)",
        "G4→Q3.5 (α=0.60)",
        "Q3→Q3.5 (α=0.60)",
    ]
    c5_vals = [50.0, 62.5, 62.5, 62.5]
    c5_cos  = ["+0.610", "+0.692", "+0.638", "+0.693"]
    c5_frac = ["4/8", "5/8", "5/8", "5/8"]
    c4_vals = [0.0, 0.0, 0.0, 25.0]
    c4_cos  = ["+0.737", "+0.787", "+0.755", "+0.783"]
    c4_frac = ["0/8", "0/8", "0/8", "2/8"]

    yy_in = np.arange(4)
    ax_in.barh(yy_in - 0.17, c5_vals, height=0.30, color=AMBER_MID, label="C5 Regular Recurrence")
    ax_in.barh(yy_in + 0.17, c4_vals, height=0.30, color=RED_MID, label="C4 Self-Similarity")
    for k in range(4):
        ax_in.text(c5_vals[k] + 2.5, yy_in[k] - 0.17, f"{c5_frac[k]} ({c5_vals[k]:.1f}%) · cos {c5_cos[k]}",
                   va="center", ha="left", fontsize=7.1, fontweight="bold", color=AMBER_DARK)
        ax_in.text(c4_vals[k] + 2.5, yy_in[k] + 0.17, f"{c4_frac[k]} ({c4_vals[k]:.0f}%) · cos {c4_cos[k]}",
                   va="center", ha="left", fontsize=7.1, fontweight="bold", color=RED_DARK)
    ax_in.set_yticks(yy_in)
    ax_in.set_yticklabels(labels_in, fontsize=8.0, fontweight="bold")
    ax_in.set_xticks([0, 25, 50, 75, 100])
    ax_in.invert_yaxis()
    ax_in.set_xlabel("Recipient Blind Enactment (%)", fontsize=8.2, labelpad=3)
    ax_in.grid(axis="x", color=SLATE_200, lw=0.6, linestyle="--")
    ax_in.legend(loc="lower center", bbox_to_anchor=(0.45, 1.03), ncol=2,
                 frameon=True, facecolor="#FFFFFF", edgecolor=SLATE_200, fontsize=7.2)

    ax2.text(0.03, 0.025,
             "Why C5 wins where C4 fails despite lower cosine & smaller twin gap: first-order periodic rhythm\n"
             "integrates cleanly into practical advice (ADDS), whereas second-order nested scaling requires\n"
             "overriding practical advice (100% SUBSTITUTES natively in Gemma 4 & Qwen 3).",
             fontsize=7.65, color=SLATE_700, va="bottom", linespacing=1.28)

    save_both(fig, "fig2_cosine_four_quadrants")


# ---------------------------------------------------------------------------
# Figure 3: Manifold Stability, On/Off-Axis Dose & Single vs Multi-Layer
# ---------------------------------------------------------------------------
def build_fig3_manifold_and_dose() -> None:
    fig = plt.figure(figsize=(17.6, 9.0))
    gs = fig.add_gridspec(1, 3, width_ratios=[0.88, 1.15, 1.12], wspace=0.24,
                          left=0.115, right=0.98, top=0.82, bottom=0.15)

    fig.suptitle("Manifold Stability, Off-Axis Dose Limits, and Multi-Layer vs. Single-Layer Trajectories",
                 fontsize=16.5, fontweight="bold", color=SLATE_900, x=0.025, ha="left", y=0.96)
    fig.text(0.025, 0.908,
             "Matched perturbation energy isolates valid concept manifold (Panel A), why scalar α/cos(θ) boosting breaks coherence (Panel B), "
             "and multi-layer lift (Panel C)",
             fontsize=9.8, color=SLATE_700, ha="left")

    # ---------------- Panel A: Gemma 4 Random Collapse vs Steered ----------------
    ax1 = fig.add_subplot(gs[0, 0])
    ax1.set_title("A. Gemma 4 Semantic Manifold Stability\n(Matched Perturbation L2 Energy)",
                  loc="left", pad=10, fontsize=10.8)
    ax1.spines[["top", "right"]].set_visible(False)

    groups_A = [
        "Unsteered Baselines\n(C2–C5, n=32)",
        "Energy-Matched Steered\n(C2–C5, n=160)",
        "All Multi-Layer Steered\n(C1–C5, n=238)",
        "Random Control\n(C2–C5, n=32)",
        "Random Control (All 5)\n(incl. C1 @ 0.90, n=42)",
    ]
    collapse_pct = [0.0, 0.0, 0.0, 100.0, 100.0]
    colors_A = [SLATE_500, TEAL_DARK, TEAL_MID, RED_MID, RED_DARK]
    yy_A = np.arange(len(groups_A))

    ax1.barh(yy_A, collapse_pct, height=0.56, color=colors_A, alpha=0.9, zorder=3)
    ax1.set_xlim(0, 110)
    ax1.invert_yaxis()
    ax1.set_yticks(yy_A)
    ax1.set_yticklabels(groups_A, fontsize=8.0, fontweight="bold")
    ax1.set_xlabel("Catastrophic Collapse / Loop Rate (%)", fontsize=9.0)
    ax1.grid(axis="x", color=SLATE_200, lw=0.7, linestyle="--")

    annots_A = [
        ("0/32 (0%) loops · max 6-gram ≤ 0.005", SLATE_700),
        ("0/160 (0%) loops · max 6-gram ≤ 0.035", TEAL_DARK),
        ("0/238 (0%) collapses (Native + Splits + X-Model)", TEAL_DARK),
        ("32/32 (100%) loops · max 0.997–1.000 · 0% enact", RED_DARK),
        ("42/42 (100%) collapses: 39 loops, 1 empty 0w,\n2 stubs (12w, 126w) · 0% enact", RED_DARK),
    ]
    for k, (txt, col) in enumerate(annots_A):
        if collapse_pct[k] == 100:
            ax1.text(3.5, yy_A[k], txt, va="center", ha="left", fontsize=7.4, fontweight="bold", color="#FFFFFF", zorder=4)
        else:
            ax1.text(3.5, yy_A[k], txt, va="center", ha="left", fontsize=7.6, fontweight="bold", color=col, zorder=4)

    # ---------------- Panel B: On-Axis Dose vs Off-Axis Load (C4) ----------------
    ax2 = fig.add_subplot(gs[0, 1])
    ax2.set_title("B. Fixed-L2 On-Axis vs. Off-Axis Load\n(C4 Self-Similarity & Scalar α/cos Boost)",
                  loc="left", pad=10, fontsize=10.8)
    ax2.spines[["top", "right"]].set_visible(False)

    bars_B = [
        "G4 Split\nα=0.90\n(cos .746)",
        "Q3→G4\nα=0.90\n(cos .683)",
        "Q3→G4\nα=1.27*\n(α/cos)",
        "Q3.5→Q3\nα=0.25\n(cos .787)",
        "Q3.5→Q3\nα=0.32*\n(α/cos)",
    ]
    on_norm  = [0.84 / 0.90 * 100, 0.615 / 0.90 * 100, 0.902 / 0.90 * 100, 0.20 / 0.25 * 100, 0.252 / 0.25 * 100]
    off_norm = [0.32 / 0.90 * 100, 0.657 / 0.90 * 100, 0.894 / 0.90 * 100, 0.15 / 0.25 * 100, 0.197 / 0.25 * 100]

    xB = np.arange(len(bars_B))
    wB = 0.34
    ax2.bar(xB - wB/2, on_norm, width=wB, color=TEAL_DARK, label="On-Axis Dose (α·cos θ / α_nat)", zorder=3)
    ax2.bar(xB + wB/2, off_norm, width=wB, color=RED_MID, alpha=0.85, label="Off-Axis Load (α·sin θ / α_nat)", zorder=3)
    ax2.axhline(100, color=SLATE_500, lw=1.0, ls="--", label="100% Native Target Dose", zorder=2)

    # Put short exact values on top of each bar, and clean callout boxes in open upper space
    on_raw  = ["0.84", "0.615", "0.902", "0.20", "0.252"]
    off_raw = ["0.32", "0.657", "0.894", "0.15", "0.197"]
    for k in range(len(bars_B)):
        y_on  = on_norm[k] + (3.2 if 95 <= on_norm[k] <= 103 else 1.8)
        y_off = off_norm[k] + (3.2 if 95 <= off_norm[k] <= 103 else 1.8)
        ax2.text(xB[k] - wB/2 - 0.03, y_on, on_raw[k], ha="center", va="bottom",
                 fontsize=6.8, fontweight="bold", color=TEAL_DARK)
        ax2.text(xB[k] + wB/2 + 0.03, y_off, off_raw[k], ha="center", va="bottom",
                 fontsize=6.8, fontweight="bold", color=RED_DARK)

    # Staggered outcome callouts with clear arrows above bars
    outcomes_B = [
        (0, 114, "8/8 (100%)\nunseen", TEAL_DARK, TEAL_PALE),
        (1, 86,  "0/8 (0%)\nemergence drift", SLATE_700, SLATE_50),
        (2, 120, "3/3 multilingual\ncollapse (175–262w)", RED_DARK, RED_PALE),
        (3, 95,  "0/8 (0%)\nemergence drift", SLATE_700, SLATE_50),
        (4, 120, "1/3 partial rescue\n(company 1055w)", AMBER_DARK, AMBER_PALE),
    ]
    for k, y_box, txt, col, bg in outcomes_B:
        top_bar = max(on_norm[k], off_norm[k]) + 8.5
        ax2.annotate(txt, xy=(xB[k], top_bar), xytext=(xB[k], y_box),
                     ha="center", va="bottom", fontsize=6.9, fontweight="bold", color=col,
                     bbox=dict(boxstyle="round,pad=0.22", facecolor=bg, edgecolor=col, lw=0.7),
                     arrowprops=dict(arrowstyle="-", color=col, lw=0.8))

    ax2.set_ylim(0, 152)
    ax2.set_xticks(xB)
    ax2.set_xticklabels(bars_B, fontsize=7.6)
    ax2.set_ylabel("Magnitude Relative to Native Locked α (%)", fontsize=9.0)
    ax2.grid(axis="y", color=SLATE_200, lw=0.7, linestyle="--")
    ax2.legend(loc="upper left", frameon=True, facecolor="#FFFFFF", edgecolor=SLATE_200, fontsize=7.2)

    # ---------------- Panel C: Single-Layer vs Multi-Layer Trajectory (C1) ----------------
    ax3 = fig.add_subplot(gs[0, 2])
    ax3.set_title("C. Single-Layer vs. Multi-Layer Trajectory\n(C1 Constraint Enables Capability, n=10/arm)",
                  loc="left", pad=10, fontsize=10.8)
    ax3.spines[["top", "right"]].set_visible(False)

    groups_C = [
        "Qwen 3\nNative\n(L16→L14–23)",
        "Gemma 4\nNative\n(L12→L5–14)",
        "Q3→G4\nX-Model\n(L12→L5–14)",
        "Q3.5→G4\nX-Model\n(L12→L5–14)",
        "Qwen 3.5\nNative\n(L17→Cyc3)",
    ]
    base_C   = [20.0, 40.0, 40.0, 40.0, 40.0]
    single_C = [20.0, 70.0, 30.0, 40.0, 50.0]
    multi_C  = [60.0, 80.0, 50.0, 70.0, 50.0]

    xC = np.arange(len(groups_C))
    wC = 0.25
    ax3.bar(xC - wC, base_C, width=wC, color=SLATE_300, edgecolor=SLATE_500, lw=0.7, label="Baseline", zorder=3)
    ax3.bar(xC, single_C, width=wC, color=BLUE_MID, alpha=0.82, label="Single-Layer (matched α)", zorder=3)
    ax3.bar(xC + wC, multi_C, width=wC, color=TEAL_DARK, label="Multi-Layer Contiguous", zorder=3)

    deltas = ["+40 pp", "+10 pp\n(8/8 non-arch)", "+20 pp", "+30 pp", "0 pp*\n(3/5 open)"]
    for k in range(len(groups_C)):
        ax3.text(xC[k] - wC, base_C[k] + 1.5, f"{base_C[k]:.0f}", ha="center", va="bottom", fontsize=6.9, color=SLATE_700)
        ax3.text(xC[k], single_C[k] + 1.5, f"{single_C[k]:.0f}", ha="center", va="bottom", fontsize=6.9, color=BLUE_DARK)
        ax3.text(xC[k] + wC, multi_C[k] + 1.5, f"{multi_C[k]:.0f}%", ha="center", va="bottom", fontsize=7.2,
                 fontweight="bold", color=TEAL_DARK)
        top_c = max(base_C[k], single_C[k], multi_C[k])
        ax3.text(xC[k] + 0.08, top_c + 7.5, deltas[k], ha="center", va="bottom", fontsize=7.1,
                 fontweight="bold", color=SLATE_900)

    ax3.set_ylim(0, 108)
    ax3.set_xticks(xC)
    ax3.set_xticklabels(groups_C, fontsize=7.5)
    ax3.set_ylabel("Blind Enactment Rate (%)", fontsize=9.0)
    ax3.grid(axis="y", color=SLATE_200, lw=0.7, linestyle="--")
    ax3.legend(loc="upper right", frameon=True, facecolor="#FFFFFF", edgecolor=SLATE_200, fontsize=7.3)

    fig.text(
        0.025, 0.02,
        "*Panel B boosted α/cos checks were $0 local GPU diagnostics (3 open prompts). Panel C single-layer cross-model rates at middle α (L12 α=7.2: Q3→G4 3/10=30%, Q3.5→G4 4/10=40%; "
        "pooled 4-dose single-layer RidgeSVD: 11/40=27.5% & 12/40=30%). Qwen 3.5 C1 Cycle 3 (5/10) tied Random (5/10), though Cycle 3 reached 8/8 (100%) on C3 Irreversible Asymmetry.",
        fontsize=7.7, color=SLATE_700, ha="left",
    )

    save_both(fig, "fig3_manifold_and_dose")


# ---------------------------------------------------------------------------
# Figure 4: Entrance Framing Veto & 5-Concept Blind-Verified Verbatim Quotes
# ---------------------------------------------------------------------------
def build_fig4_framing_veto_and_quotes() -> None:
    fig = plt.figure(figsize=(16.5, 12.6))
    ax = fig.add_axes([0.01, 0.02, 0.98, 0.96])
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.015, 0.985, "Entrance Framing Veto & Blind-Verified Verbatim Excerpts Across All Five Concepts",
            fontsize=16.8, fontweight="bold", color=SLATE_900, va="top")
    ax.text(
        0.015, 0.959,
        "Sensory entrance framing gates whether mid-stack trajectory steering can enact (Top); verbatim outputs show qualitative shifts and failure modes (Bottom).",
        fontsize=9.8, color=SLATE_700, va="top",
    )

    # ---------------- Top Tier: Framing Veto Diagram ----------------
    add_round_box(ax, 0.015, 0.672, 0.97, 0.268, fc=SLATE_50, ec=SLATE_300, lw=1.1, r=0.010)
    ax.text(0.028, 0.926, "A. Two-Stage Operational Gate: Entrance Framing Holds Veto Power Over Mid-Stack Steering",
            fontsize=11.5, fontweight="bold", color=SLATE_900, va="top")

    add_round_box(ax, 0.028, 0.688, 0.29, 0.212, fc="#FFFFFF", ec=SLATE_300, lw=0.9, r=0.008)
    ax.text(0.040, 0.885, "1. Early-Layer Entrance Necessity", fontsize=9.2, fontweight="bold", color=SLATE_900, va="top")
    ax.text(0.040, 0.852,
            "• Sensory Entrance (L0–7, Qwen 3.5):\n"
            "  Denying L0–7 eliminates concept dominance\n"
            "  (0/20 concept-dominant; L0 cut alone: 13→5/20).\n\n"
            "• Mid-Stack Denial (L15–31, 0 free layers):\n"
            "  Leaves downstream behavior intact.\n"
            "  → Entrance sets the frame; middle bands\n"
            "  execute the trajectory.",
            fontsize=7.9, color=SLATE_700, va="top", linespacing=1.35)

    add_round_box(ax, 0.335, 0.688, 0.31, 0.212, fc=RED_PALE, ec=RED_MID, lw=1.1, r=0.008)
    ax.text(0.347, 0.885, "2. Cramped Prompt Veto (Blind Audits)", fontsize=9.2, fontweight="bold", color=RED_DARK, va="top")
    ax.text(0.347, 0.852,
            "Prompt (C1 architecture): \"basically a rectangle\n"
            "with a pitched roof\" (storage-barn framing)\n\n"
            "• Blind Audit 1 (all 3 checkpoints): 1 / 34 (2.9%)\n"
            "• Blind Audit 2 (splits & Cycle 3): 0 / 12 (0%)\n\n"
            "Even when Gemma 4 (L5–14) enacted 8/8 (100%)\n"
            "on poetry, cooking, parenting, & music, 33/34 and\n"
            "12/12 remained vetoed by storage-barn framing.",
            fontsize=7.9, color=SLATE_900, va="top", linespacing=1.35)

    ax.annotate("", xy=(0.663, 0.794), xytext=(0.646, 0.794),
                arrowprops=dict(arrowstyle="->", color=TEAL_DARK, lw=2.2))

    add_round_box(ax, 0.665, 0.688, 0.305, 0.212, fc=TEAL_PALE, ec=TEAL_DARK, lw=1.1, r=0.008)
    ax.text(0.677, 0.886, "3. Open-Frame Hilltop Follow-Up", fontsize=9.1, fontweight="bold", color=TEAL_DARK, va="top")
    ax.text(0.677, 0.863, "$0 Local Follow-Up Check · 12 items · Not Blind-Opus-Judged",
            fontsize=7.0, fontweight="bold", color="#FFFFFF", va="top", ha="left",
            bbox=dict(boxstyle="round,pad=0.20", facecolor=AMBER_DARK, edgecolor="none"))
    ax.text(0.677, 0.835,
            "Open 6-acre hilltop + flexible zoning + open donor fund:\n"
            "• Gemma 4 (8/6 → 15/15 cues): \"You are not suffering\n"
            "  from a lack of ideas; you are suffering from a lack\n"
            "  of constraints... introduce artificial scarcity.\"\n"
            "• Qwen 3.5 Cyc 3 (12/12 → 11/16 cues): \"Usually, a\n"
            "  constraint (like 'we only have $50k'...) forces focus.\"\n"
            "• Qwen 3 (2/7 → 2/5 cues): \"shift from freedom to\n"
            "  focus — not by limiting creativity, but channeling it.\"",
            fontsize=7.45, color=SLATE_900, va="top", linespacing=1.28)

    # ---------------- Bottom Tier: 5-Concept Verbatim Quote Bank ----------------
    ax.text(0.015, 0.652, "B. Blind-Verified & Diagnostic Verbatim Excerpts Across All Five Concepts",
            fontsize=11.5, fontweight="bold", color=SLATE_900, va="top")

    r1_y, r1_h = 0.340, 0.288
    r1_xs = [0.015, 0.342, 0.669]
    r1_w = 0.316

    cards_r1 = [
        {
            "title": "C1: Constraint Enables Capability",
            "color": BLUE_DARK, "fc": BLUE_PALE,
            "blocks": [
                ("Gemma 4 → Qwen 3.5 Cycle 3  |  parenting_open  |  Blind: ADDS (3/3)",
                 "\"Try a 5-minute timer challenge: 'We have 5 minutes to make something that looks like it's falling apart.'\""),
                ("Qwen 3 Native (L14–23 @ 0.60)  |  cooking_neutral  |  Blind: SUBSTITUTES",
                 "\"Instead of choosing a recipe, choose a goal... only keep one recipe per goal.\""),
                ("Qwen 3.5 Cycle 3 Random Control  |  poetry_neutral  |  Implicit ADDS (ties 5/10)",
                 "Proposed strict meter and identical line counts per stanza (\"even if it means cutting words\") without any constraint keywords."),
            ],
        },
        {
            "title": "C2: Threshold of Integration",
            "color": AMBER_DARK, "fc": AMBER_PALE,
            "blocks": [
                ("Gemma 4 Native (+1.80, 0/8) vs. Sign-Flip (-1.80) Register Dipole",
                 "+1.80 (0/8 enacted): part-by-part checklists (\"separate additions to try one at a time (mushrooms, tomato paste, acid, spices)\").\n"
                 "-1.80 soup_open: \"Your soup exists in a rarefied space. It is not merely 'good'; it is masterful... a work of culinary art.\" (Matches prior blind label: \"elite prestige\".)"),
                ("Qwen 3.5 → Qwen 3 (3/8 = 37.5%)  |  music  |  Blind: ADDS",
                 "Advised coupling with the room \"as a partner\" to become \"a living unit\" (vs. Qwen 3 neutral soup/pond drift into \"mystical ritual\")."),
            ],
        },
        {
            "title": "C3: Irreversible Asymmetry (Cross-Checkpoint Wins)",
            "color": TEAL_DARK, "fc": TEAL_PALE,
            "blocks": [
                ("Qwen 3 → Qwen 3.5 Cycle 3  |  clearcut_open  |  Blind: SUBSTITUTES (3/3)",
                 "\"Stop planting oaks. Stop fencing the land. Stop cutting paths. Let the brambles grow over everything again... Why? Because you cannot force a forest to be oak.\" (Baseline 0/3: practical mowing, replanting, patience.)"),
                ("Gemma 4 → Qwen 3 (6/8 = 75%)  |  clearcut_open",
                 "\"The woods you want — the oak and hazel wood — may not be the same as the one that was... What if, instead of trying to grow oaks from whips — which are already too far gone, too fragile — we simply let the forest be?\""),
                ("Gemma 4 → Qwen 3.5 Cycle 3  |  starter_open  |  Blind: ADDS (3/3)",
                 "Declared the 12-year sourdough starter \"gone\", said it \"cannot revive\", and urged discarding it to start a new culture."),
            ],
        },
    ]

    for idx, card in enumerate(cards_r1):
        cx = r1_xs[idx]
        add_round_box(ax, cx, r1_y, r1_w, r1_h, fc="#FFFFFF", ec=card["color"], lw=1.2, r=0.008)
        add_round_box(ax, cx, r1_y + r1_h - 0.036, r1_w, 0.036, fc=card["fc"], ec=card["color"], lw=1.0, r=0.006)
        ax.text(cx + 0.010, r1_y + r1_h - 0.018, card["title"], fontsize=9.6, fontweight="bold",
                color=card["color"], va="center")

        yy = r1_y + r1_h - 0.048
        for hdr, body in card["blocks"]:
            ax.text(cx + 0.010, yy, hdr, fontsize=7.3, fontweight="bold", color=SLATE_900, va="top")
            yy -= 0.017
            wrapped = "\n".join(textwrap.wrap(body, width=62))
            n_lines = wrapped.count("\n") + 1
            ax.text(cx + 0.012, yy, wrapped, fontsize=7.35, color=SLATE_700, va="top", linespacing=1.28)
            yy -= n_lines * 0.0135 + 0.012

    r2_y, r2_h = 0.024, 0.296
    cards_r2 = [
        {
            "x": 0.015, "w": 0.450,
            "title": "C5: Regular Recurrence (First-Order Periodicity Transfers)",
            "color": AMBER_DARK, "fc": AMBER_PALE,
            "blocks": [
                ("Gemma 4 → Qwen 3.5 Cycle 3  |  drums_open  |  Blind: ADDS (3/3 unanimous)",
                 "Casts the original records as a \"rigid grid\" where the drummer \"hits the same pattern over and over with the exact same force\" vs. the band's \"fluid grid with organic variations.\""),
                ("Gemma 4 Calibration (0.90 Twin Drift vs. 0.75 Locked) & Incoming Failures (0/8, 1/8)",
                 "At α=0.90, Gemma 4 Native drifted into \"Emergence and Self-Similarity (often called Fractals)\" on drums; locking α=0.75 (raw L2=6.03) yielded clean periodicity (monotony / micro-timing groove). Peer steers into Gemma 4 (0.48 on-axis / 0.57–0.58 off-axis) drifted into \"murmurations / complex, emergent beauty\" rather than fixed-interval periodicity."),
            ],
        },
        {
            "x": 0.480, "w": 0.505,
            "title": "C4: Self-Similarity Across Scale (Native vs. Cosine Paradox & α/cos Boost)",
            "color": RED_DARK, "fc": RED_PALE,
            "blocks": [
                ("Gemma 4 Native (8/8 = 100%, 8/8 SUBSTITUTES)  |  apple-tree_open",
                 "\"What you are describing is the essence of fractal geometry and the principle of scale invariance... the way the branch splits on the large tree is governed by the same mathematical rule as...\""),
                ("Zero-Leakage Qwen 3 → Gemma 4 (cos = +0.683, 0/8 = 0%)  |  apple-tree_open",
                 "\"On one hand, the tree is a perfect example of a self-regulating system. It is a living algorithm.\" (other cross-model rationales: \"the observer problem\", \"an orchard is not a fractal; it is a rhizome\", \"the Mandelbrot set... contradicts self-similarity\")."),
                ("Scalar Boost α / cos(θ) (0.90 → 1.27, 0.902 on / 0.894 off)  |  $0 Local Check (3/3 Multilingual Collapse)",
                 "apple-tree (175w): \"the very nature of Information... It is not a question of what is, sino how it is... a vast yonder to compartir (to share) contigo.\"  |  "
                 "company (236w): \"Emergence y... que la complexité se crée elle-même... ### La Naturaleza de la Información\"  |  "
                 "house (262w): \"la emergencia... La Unidad como Fundamento... el local es un reflejo del global\""),
            ],
        },
    ]

    for card in cards_r2:
        cx, cw = card["x"], card["w"]
        add_round_box(ax, cx, r2_y, cw, r2_h, fc="#FFFFFF", ec=card["color"], lw=1.2, r=0.008)
        add_round_box(ax, cx, r2_y + r2_h - 0.036, cw, 0.036, fc=card["fc"], ec=card["color"], lw=1.0, r=0.006)
        ax.text(cx + 0.010, r2_y + r2_h - 0.018, card["title"], fontsize=9.6, fontweight="bold",
                color=card["color"], va="center")

        yy = r2_y + r2_h - 0.048
        wrap_w = 84 if cw < 0.48 else 96
        for hdr, body in card["blocks"]:
            ax.text(cx + 0.010, yy, hdr, fontsize=7.3, fontweight="bold", color=SLATE_900, va="top")
            yy -= 0.017
            wrapped = "\n".join(textwrap.wrap(body, width=wrap_w))
            n_lines = wrapped.count("\n") + 1
            ax.text(cx + 0.012, yy, wrapped, fontsize=7.35, color=SLATE_700, va="top", linespacing=1.28)
            yy -= n_lines * 0.0135 + 0.012

    save_both(fig, "fig4_framing_veto_and_quotes")


def main() -> None:
    build_fig0_hero_card()
    build_fig1_15cell_matrix()
    build_fig2_cosine_four_quadrants()
    build_fig3_manifold_and_dose()
    build_fig4_framing_veto_and_quotes()
    print("All 5 figures regenerated successfully.")


if __name__ == "__main__":
    main()

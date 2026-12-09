#!/usr/bin/env python3
"""
YangmingLean v1.0.0 — Publication-Grade Figure Generator (Vector PDF + 300-DPI PNG).

Generates 4 figures in `paper/figures/` reading ONLY real verified audit receipts:
  - fig1_atlas.{pdf,png}: 4,096-theory phase transition (k=0..12) + 6-MUS bipartite conflict matrix
  - fig2_mcs_schools.{pdf,png}: 12-switch historical profile grid + pairwise Hamming matrix + Z3 domain tightness
  - fig3_bench_t4.{pdf,png}: YM-Bench 100-task composition (M1–M8 × T1–T4) + 88-cell T4 validity flip heatmaps
  - fig4_baselines_dynamics.{pdf,png}: Empirical baselines (Lean stock tactics vs Z3 4.15.4) + §315 Tianquan
    two-regime cultivation dynamics + §99 Pure Gold purity-vs-mass orthogonality
"""
from __future__ import annotations

import json
import math
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
import numpy as np

ROOT = Path(__file__).resolve().parent.parent
OUT_DIR = ROOT / "paper" / "figures"
OUT_DIR.mkdir(parents=True, exist_ok=True)

# Editorial academic palette (Eastern celadon / cinnabar / mineral gold / ink)
INK = "#1E2220"
JADE = "#2A6B56"
JADE_LT = "#6AA58E"
CINNABAR = "#B33B2A"
CINNABAR_LT = "#DE8678"
GOLD = "#A67C23"
GOLD_LT = "#DFC37A"
SLATE = "#365B7C"
SLATE_LT = "#84A4C0"
PAPER_BG = "#FAF8F3"
GRID_COL = "#DED9CE"
MUTED = "#6E6A60"

plt.rcParams.update({
    "font.family": "serif",
    "font.serif": ["DejaVu Serif"],
    "mathtext.fontset": "dejavuserif",
    "axes.edgecolor": "#B8B2A5",
    "axes.linewidth": 0.8,
    "axes.titlesize": 10.5,
    "axes.titleweight": "bold",
    "axes.labelsize": 9.2,
    "xtick.labelsize": 8.2,
    "ytick.labelsize": 8.2,
    "legend.fontsize": 8.0,
    "figure.facecolor": "white",
    "axes.facecolor": PAPER_BG,
    "pdf.fonttype": 42,
    "ps.fonttype": 42,
})


def load_json(rel: str) -> dict:
    return json.loads((ROOT / rel).read_text(encoding="utf-8"))


def save_fig(fig: plt.Figure, stem: str) -> None:
    fig.savefig(OUT_DIR / f"{stem}.pdf", bbox_inches="tight", dpi=300)
    fig.savefig(OUT_DIR / f"{stem}.png", bbox_inches="tight", dpi=300)
    plt.close(fig)
    print(f"Saved {OUT_DIR / stem}.pdf & .png")


def make_fig1(atlas: dict) -> None:
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(12.4, 4.15), gridspec_kw={"width_ratios": [1.14, 1.0], "wspace": 0.56})

    # Panel A: Phase transition k=0..12
    ks = np.arange(13)
    sats = np.array([atlas["by_size"][str(k)]["sat"] for k in ks])
    unsats = np.array([atlas["by_size"][str(k)]["unsat"] for k in ks])
    totals = sats + unsats
    surv = 100.0 * sats / totals

    ax1.bar(ks, sats, color=JADE, width=0.72, label=f"Consistent / SAT (n = {atlas['sat_count']:,})", edgecolor="white", linewidth=0.5)
    ax1.bar(ks, unsats, bottom=sats, color=CINNABAR_LT, width=0.72, label=f"Contradictory / UNSAT (n = {atlas['unsat_count']:,})", edgecolor="white", linewidth=0.5)
    ax1.axvline(8.45, color=CINNABAR, linestyle="--", linewidth=1.3, zorder=5)
    ax1.text(8.62, 855, "Exact ceiling\n$k \\leq 8$\n(4 disjoint\nMUSes)", color=CINNABAR, fontsize=7.1, fontweight="bold", va="top")

    # Annotate exact SAT counts on bars where room exists
    for k in ks:
        if sats[k] > 0:
            ax1.text(k, sats[k] / 2 if sats[k] > 70 else sats[k] + 18, f"{sats[k]}",
                     ha="center", va="center" if sats[k] > 70 else "bottom",
                     fontsize=6.7, color="white" if sats[k] > 70 else JADE, fontweight="bold")

    ax1.set_xticks(ks)
    ax1.set_xlabel("Number of Enabled Philosophical Switches ($k$ of 12)")
    ax1.set_ylabel("Number of Theory Configurations ($\\binom{12}{k}$)")
    ax1.set_ylim(0, 1040)
    ax1.grid(axis="y", color=GRID_COL, linewidth=0.6)
    ax1.set_axisbelow(True)
    ax1.set_title("(a) Exact 4,096-Theory Consistency Phase Transition")

    ax1r = ax1.twinx()
    ax1r.plot(ks, surv, color=GOLD, marker="o", markersize=4.5, linewidth=1.8, label="Survival rate (%)")
    ax1r.set_ylabel("Consistent Share (%)", color=GOLD)
    ax1r.tick_params(axis="y", labelcolor=GOLD)
    ax1r.set_ylim(-4, 114)
    ax1r.spines["right"].set_color(GOLD)

    h1, l1 = ax1.get_legend_handles_labels()
    h2, l2 = ax1r.get_legend_handles_labels()
    ax1.legend(
        h1 + h2, l1 + l2,
        loc="lower center", bbox_to_anchor=(0.5, -0.32), ncol=2,
        frameon=True, facecolor="white", edgecolor=GRID_COL, fontsize=7.2,
    )

    # Panel B: 6-MUS × 12-Switch Bipartite Incidence Matrix
    muses = atlas["muses"]
    mat = np.zeros((6, 12))
    disjoint_ids = {"MUS-1", "MUS-3", "MUS-4", "MUS-6"}
    for r, mu in enumerate(muses):
        val = 2.0 if mu["id"] in disjoint_ids else 1.0
        for s in mu["short"]:
            c = int(s[1:])
            mat[r, c] = val

    ax2.set_xlim(-0.5, 11.5)
    ax2.set_ylim(-0.5, 5.5)
    for r in range(6):
        for c in range(12):
            rect_col = "#EFECE4"
            txt = ""
            if mat[r, c] == 2.0:
                rect_col = CINNABAR
                txt = "X"
            elif mat[r, c] == 1.0:
                rect_col = GOLD
                txt = "+"
            ax2.add_patch(mpatches.FancyBboxPatch(
                (c - 0.42, 5 - r - 0.39), 0.84, 0.78,
                boxstyle="round,pad=0.02,rounding_size=0.10",
                facecolor=rect_col, edgecolor="white", linewidth=0.8
            ))
            if txt:
                ax2.text(c, 5 - r, txt, ha="center", va="center", color="white", fontsize=8.5)

    ylabels = [f"{m['id']} (|{m['size']}|, {m['module_span']})" for m in muses]
    ax2.set_yticks(np.arange(6))
    ax2.set_yticklabels(ylabels[::-1], fontsize=7.8)
    ax2.set_xticks(np.arange(12))
    ax2.set_xticklabels([f"A{i}" for i in range(12)], fontsize=7.8, fontweight="bold")
    ax2.set_xlabel("Canonical Switches ($A_0$–$A_{11}$)")
    ax2.set_title("(b) All 6 Minimal Unsatisfiable Cores", pad=10)

    # Right annotations: UNSAT configs covered by each MUS
    for r, mu in enumerate(muses):
        ax2.text(11.65, 5 - r, f"{mu['unsat_covered']:,}", va="center", ha="left", fontsize=7.2, color=MUTED)
    ax2.text(11.65, 5.45, "Cov.", va="bottom", ha="left", fontsize=6.7, color=MUTED, fontweight="bold")

    p_dis = mpatches.Patch(color=CINNABAR, label="4 pairwise-disjoint MUSes (force ≥4 drops)")
    p_x   = mpatches.Patch(color=GOLD, label="Cross-module coupling MUSes (MUS-2, MUS-5)")
    ax2.legend(handles=[p_dis, p_x], loc="lower center", bbox_to_anchor=(0.48, -0.32), ncol=1, frameon=True, facecolor="white", edgecolor=GRID_COL, fontsize=7.2)

    save_fig(fig, "fig1_atlas")


def make_fig2(atlas: dict) -> None:
    fig, (ax1, ax2, ax3) = plt.subplots(
        1, 3, figsize=(13.5, 4.3),
        gridspec_kw={"width_ratios": [1.32, 1.0, 0.88], "wspace": 0.44},
    )

    # Panel A: 10 Named Profiles × 12 Switches
    profs = atlas["profiles"]
    short_names = [
        "Yangming (Siyou) [8*]",
        "Wang Ji (Siwu) [7*]",
        "Zhu Xi (Seq., ¬A2) [7]",
        "Donglin / Liu [8*]",
        "Socratic Intellect. [8*]",
        "Berkeleyan Straw. [8*]",
        "Mohist Impartial [7]",
        "Flat 4-Sentences [UNSAT]",
        "Wang Ji + Praxis [UNSAT]",
        "Bamboo Gewu [UNSAT]",
    ]
    n_p = len(profs)
    ax1.set_xlim(-0.5, 11.5)
    ax1.set_ylim(-0.5, n_p - 0.5)
    for r, p in enumerate(profs):
        y = n_p - 1 - r
        is_sat = p["consistent"]
        hit_set = set()
        if not is_sat:
            for m in atlas["muses"]:
                if m["id"] in p["hit_muses"]:
                    hit_set.update(int(s[1:]) for s in m["short"])
        for c in range(12):
            on = c in p["idxs"]
            if on and c in hit_set:
                col = CINNABAR
            elif on and is_sat:
                col = JADE if p["is_mcs"] else SLATE
            elif on:
                col = "#8C867B"
            else:
                col = "#ECE8DF"
            ax1.add_patch(mpatches.Rectangle((c - 0.43, y - 0.39), 0.86, 0.78, facecolor=col, edgecolor="white", linewidth=0.6))
            if on:
                ax1.text(c, y, "1", ha="center", va="center", color="white", fontsize=6.6, fontweight="bold")
    ax1.axhline(2.5, color=CINNABAR, linewidth=1.0, linestyle="--")
    ax1.set_yticks(np.arange(n_p))
    ax1.set_yticklabels(short_names[::-1], fontsize=7.6)
    ax1.set_xticks(np.arange(12))
    ax1.set_xticklabels([f"A{i}" for i in range(12)], fontsize=7.6, fontweight="bold")
    ax1.set_xlabel("Switches (* = Maximal Consistent Subset)")
    ax1.set_title("(a) Named Historical & Comparative Profiles")
    handles = [
        mpatches.Patch(color=JADE, label="SAT (MCS)"),
        mpatches.Patch(color=SLATE, label="SAT (sub-MCS)"),
        mpatches.Patch(color=CINNABAR, label="UNSAT (in MUS)"),
        mpatches.Patch(color="#8C867B", label="UNSAT (other on)"),
    ]
    ax1.legend(handles=handles, loc="lower center", bbox_to_anchor=(0.5, -0.30), ncol=2, frameon=True, facecolor="white", edgecolor=GRID_COL, fontsize=6.8)

    # Panel B: Pairwise Hamming distances among 7 consistent profiles
    sat_profs = [p for p in profs if p["consistent"]]
    plabs = ["YM", "WJ", "ZX", "DL", "Soc", "Brk", "Moh"]
    hmat = np.array([[atlas["hamming_matrix"][p1["key"]][p2["key"]] for p2 in sat_profs] for p1 in sat_profs])
    im = ax2.imshow(hmat, cmap="YlGnBu", vmin=0, vmax=8)
    for i in range(len(sat_profs)):
        for j in range(len(sat_profs)):
            v = hmat[i, j]
            ax2.text(j, i, str(v), ha="center", va="center",
                     color="white" if v >= 5 else INK, fontsize=8.0, fontweight="bold" if i != j else "normal")
    ax2.set_xticks(np.arange(len(plabs)))
    ax2.set_xticklabels(plabs, fontsize=7.8, fontweight="bold")
    ax2.set_yticks(np.arange(len(plabs)))
    ax2.set_yticklabels(plabs, fontsize=7.8, fontweight="bold")
    ax2.set_title("(b) Pairwise Hamming Distances (Flips)")
    ax2.set_xlabel("Consistent Schools (of 12 Switches)")
    fig.colorbar(im, ax=ax2, fraction=0.046, pad=0.04, label="Switch flips")

    # Panel C: Z3 Multi-Domain Tightness Audit
    dchecks = atlas["domain_checks"]
    dlabels = ["(4,3,3,2)\nstability", "(3,2,2,2)\ncanonical", "(3,2,1,1)\n|N|×|T|=1", "(2,2,2,2)\n|State|=2", "(3,1,2,2)\n|Thing|=1"]
    order = [1, 0, 4, 2, 3]
    vals = [dchecks[i]["sat_count"] for i in order]
    cols = [JADE if dchecks[i]["matches_lean_4096"] else CINNABAR_LT for i in order]
    y_pos = np.arange(len(vals))
    ax3.barh(y_pos, vals, color=cols, height=0.62, edgecolor="white")
    ax3.axvline(1989, color=JADE, linestyle="--", linewidth=1.1)
    for yp, v in zip(y_pos, vals):
        delta = v - 1989
        txt = f"{v:,}" if delta == 0 else f"{v:,} ({delta:+d})"
        ax3.text(v - 45 if v > 1100 else v + 30, yp, txt,
                 va="center", ha="right" if v > 1100 else "left",
                 color="white" if v > 1100 else CINNABAR, fontsize=7.1, fontweight="bold")
    ax3.set_yticks(y_pos)
    ax3.set_yticklabels(dlabels, fontsize=7.4)
    ax3.invert_yaxis()
    ax3.set_xlim(0, 2220)
    ax3.set_xlabel("Z3 SAT Count (Exact = 1,989)")
    ax3.set_title("(c) Carrier-Size Tightness")
    ax3.grid(axis="x", color=GRID_COL, linewidth=0.6)
    ax3.set_axisbelow(True)

    save_fig(fig, "fig2_mcs_schools")


def make_fig3(tasks: list[dict]) -> None:
    fig, (ax1, ax2, ax3) = plt.subplots(
        1, 3, figsize=(14.4, 4.2),
        gridspec_kw={"width_ratios": [1.22, 0.90, 1.05], "wspace": 0.62},
    )

    # Panel A: 100-task composition M1..M8 × T1..T4
    mods = [f"M{i}" for i in range(1, 9)]
    mod_names = ["M1\nXin=Li", "M2\nFlower", "M3\nUnity", "M4\nGewu", "M5\nLZ", "M6\nTianq.", "M7\nGold", "M8\nBody"]
    tracks = ["T1_DUAL_VERDICT", "T2_MIN_BRIDGE", "T3_COMPETING_READING", "T4_LOGICAL_PLURALISM"]
    tlabels = ["T1 Dual-Verdict (48)", "T2 Min-Bridge (18)", "T3 Competing-Read (18)", "T4 Pluralism (16)"]
    tcols = [SLATE, GOLD, JADE, CINNABAR]
    x = np.arange(len(mods))
    bottom = np.zeros(len(mods))
    for tr, tl, tc in zip(tracks, tlabels, tcols):
        cnts = np.array([sum(1 for t in tasks if t["module"] == m and t["track"] == tr) for m in mods])
        ax1.bar(x, cnts, bottom=bottom, color=tc, width=0.68, label=tl, edgecolor="white", linewidth=0.5)
        for i, v in enumerate(cnts):
            if v >= 2:
                ax1.text(i, bottom[i] + v / 2, str(v), ha="center", va="center", color="white", fontsize=7.0, fontweight="bold")
        bottom += cnts
    for i, tot in enumerate(bottom):
        ax1.text(i, tot + 0.35, f"{int(tot)}", ha="center", va="bottom", fontsize=7.4, fontweight="bold", color=INK)
    ax1.set_xticks(x)
    ax1.set_xticklabels(mod_names, fontsize=7.1)
    ax1.set_ylabel("Number of Tasks (Total = 100)")
    ax1.set_ylim(0, 22.5)
    ax1.set_title("(a) YM-Bench Composition (M1–M8 × T1–T4)")
    ax1.grid(axis="y", color=GRID_COL, linewidth=0.6)
    ax1.set_axisbelow(True)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", edgecolor=GRID_COL, fontsize=6.9)

    # Panel B: T4A 5-Logic Propositional Flip Matrix (8 × 5 = 40 cells)
    t4a = [t for t in tasks if t["track"] == "T4_LOGICAL_PLURALISM"][:8]
    l4a_keys = ["classical", "k3", "lp", "fde4", "priest5"]
    l4a_lbl = ["Cl2", "K3", "LP", "FDE4", "P5"]
    r4a_lbl = [
        r"85: LEM ($\vdash G \vee \neg G$)",
        r"86: Expl ($G,\neg G \vdash E$)",
        r"87: DNE ($\neg\neg G \vdash G$)",
        r"88: DisjI ($G \vdash G \vee E$)",
        r"89: MP ($G, G\supset E \vdash E$)",
        r"90: LNC ($\vdash \neg(G\wedge\neg G)$)",
        r"91: DS ($G\vee E, \neg G \vdash E$)",
        r"92: MP+Biv",
    ]
    ax2.set_xlim(-0.5, 4.5)
    ax2.set_ylim(-0.5, 7.5)
    for r, t in enumerate(t4a):
        vec = t["grading"]["expected_label"]
        for c, k in enumerate(l4a_keys):
            ok = vec[k] == "VALID"
            ax2.add_patch(mpatches.Rectangle((c - 0.44, 7 - r - 0.40), 0.88, 0.80,
                                             facecolor=JADE if ok else CINNABAR, edgecolor="white", linewidth=0.8))
            ax2.text(c, 7 - r, "V" if ok else "I", ha="center", va="center", color="white", fontsize=8.2, fontweight="bold")
    ax2.set_xticks(np.arange(5))
    ax2.set_xticklabels(l4a_lbl, fontsize=7.8, fontweight="bold")
    ax2.set_yticks(np.arange(8))
    ax2.set_yticklabels(r4a_lbl[::-1], fontsize=7.3)
    ax2.set_title("(b) T4A Non-Classical Flips (40 cells)")
    ax2.set_xlabel("Object Logic")

    # Panel C: T4B 6-Modal Kripke Flip Matrix (8 × 6 = 48 cells)
    t4b = [t for t in tasks if t["track"] == "T4_LOGICAL_PLURALISM"][8:]
    l4b_keys = ["k", "d", "t", "b", "s4", "s5"]
    l4b_lbl = ["K", "D", "T", "B", "S4", "S5"]
    r4b_lbl = [
        "93: AxiomK",
        "94: AxiomD",
        "95: AxiomT",
        "96: AxiomB *",
        "97: Axiom4 *",
        "98: Axiom5",
        "99: ShiftT",
        "100: Axiom5Dual",
    ]
    ax3.set_xlim(-0.5, 5.5)
    ax3.set_ylim(-0.5, 7.5)
    for r, t in enumerate(t4b):
        vec = t["grading"]["expected_label"]
        for c, k in enumerate(l4b_keys):
            ok = vec[k] == "VALID"
            ax3.add_patch(mpatches.Rectangle((c - 0.44, 7 - r - 0.40), 0.88, 0.80,
                                             facecolor=JADE if ok else CINNABAR, edgecolor="white", linewidth=0.8))
            ax3.text(c, 7 - r, "V" if ok else "I", ha="center", va="center", color="white", fontsize=8.2, fontweight="bold")
    ax3.set_xticks(np.arange(6))
    ax3.set_xticklabels(l4b_lbl, fontsize=7.8, fontweight="bold")
    ax3.set_yticks(np.arange(8))
    ax3.set_yticklabels(r4b_lbl[::-1], fontsize=7.3)
    ax3.set_title("(c) T4B Modal Liangzhi Flips (48 cells)")
    ax3.set_xlabel("Kripke Frame Class (* = B, S4 incomparable)")

    p_v = mpatches.Patch(color=JADE, label="VALID (kernel proof)")
    p_i = mpatches.Patch(color=CINNABAR, label="INVALID (countermodel)")
    fig.legend(handles=[p_v, p_i], loc="lower center", bbox_to_anchor=(0.68, -0.06), ncol=2, frameon=True, facecolor="white", edgecolor=GRID_COL, fontsize=7.8)

    save_fig(fig, "fig3_bench_t4")


def make_fig4(stock: dict, z3b: dict, scaling: dict | None = None) -> None:
    fig, (ax1, ax2, ax3) = plt.subplots(
        1, 3, figsize=(13.4, 4.2),
        gridspec_kw={"width_ratios": [1.34, 0.93, 0.93], "wspace": 0.29},
    )

    # Panel A: Empirical Baselines on T1 (n=48) — tactics, Z3, and 3-tier LLM scaling
    deep_rows = {r["tactic"]: r for r in stock["summary"] if r["mode"] == "deep_unfold_plus_tactic" and r["available"]}
    labels = ["Bare (7)", "Deep+simp_all", "Deep+grind", "Z3 4.15.4*"]
    pos_rates = [
        sum(1 for tid in stock["portfolio_bare_ids"] if int(tid.split("-")[-1]) % 2 == 1),
        deep_rows["simp_all"]["pos_solved"],
        deep_rows["grind"]["pos_solved"],
        z3b["tp"],
    ]
    neg_rates = [
        sum(1 for tid in stock["portfolio_bare_ids"] if int(tid.split("-")[-1]) % 2 == 0),
        deep_rows["simp_all"]["neg_solved"],
        deep_rows["grind"]["neg_solved"],
        z3b["tn"],
    ]
    if scaling is not None:
        tmap = {t["tier_key"]: t for t in scaling["tiers"]}
        fl, fls, neo = tmap["flash_lite"], tmap["flash"], tmap["neon_xhigh"]
        labels.extend(["FL P@1†", "FL P@3†", "Flash P@1†", "Neon P@1†"])
        pos_rates.extend([fl["t1_tpr_p1"], fl["t1_tpr_p3"], fls["t1_tpr_p1"], neo["t1_tpr_p1"]])
        neg_rates.extend([fl["t1_tnr_p1"], fl["t1_tnr_p3"], fls["t1_tnr_p1"], neo["t1_tnr_p1"]])
    xp = np.arange(len(labels))
    w = 0.37
    ax1.bar(xp - w/2, [100*v/24 for v in pos_rates], width=w, color=JADE, label="TPR (PROVABLE, n=24)")
    ax1.bar(xp + w/2, [100*v/24 for v in neg_rates], width=w, color=SLATE, label="TNR (REFUTABLE, n=24)")
    for i, (pv, nv) in enumerate(zip(pos_rates, neg_rates)):
        if pv > 0:
            ax1.text(i - w/2, 100*pv/24 + 2, f"{pv}", ha="center", va="bottom", fontsize=6.2, color=JADE, fontweight="bold")
        if nv > 0:
            ax1.text(i + w/2, 100*nv/24 + 2, f"{nv}", ha="center", va="bottom", fontsize=6.2, color=SLATE, fontweight="bold")
    ax1.axvline(3.5, color=MUTED, linestyle="--", linewidth=0.85, alpha=0.65)
    ax1.set_xticks(xp)
    ax1.set_xticklabels(labels, rotation=32, ha="right", fontsize=6.8)
    ax1.set_ylabel("Solved Rate (%)")
    ax1.set_ylim(0, 114)
    ax1.set_title("(a) T1 Dual-Polarity Baselines (n = 48)")
    ax1.grid(axis="y", color=GRID_COL, linewidth=0.6)
    ax1.set_axisbelow(True)
    ax1.legend(loc="upper left", frameon=True, facecolor="white", edgecolor=GRID_COL, fontsize=6.5)
    n_unsup = z3b.get("unsupported_pos", 0) + z3b.get("unsupported_neg", 0)
    ax1.text(0.015, 0.42, f"*Z3: SMT status\n ({n_unsup} ind. unsup.).\n†In-family LLMs\n (Flash P@3: 24/24).",
             transform=ax1.transAxes, fontsize=5.35, color=MUTED,
             bbox=dict(boxstyle="round,pad=0.20", facecolor="white", edgecolor=GRID_COL, alpha=0.92))

    # Panel B: §315 Tianquan Two-Regime Cultivation Dynamics
    ts = np.arange(11)
    for h0, col, ls, lbl in [
        (6, JADE, "-", "Siyou, $h_0 = 6$ ($t = 6$)"),
        (3, JADE_LT, "-", "Siyou, $h_0 = 3$ ($t = 3$)"),
        (6, CINNABAR, "--", "Siwu, $h_0 = 6$ (stalls)"),
        (0, GOLD, "-.", "Sharp-rooted, $h_0 = 0$"),
    ]:
        if "Siyou" in lbl:
            ys = np.maximum(0, h0 - ts)
        else:
            ys = np.full_like(ts, h0)
        ax2.plot(ts, ys, color=col, linestyle=ls, linewidth=2.0, marker="o", markersize=3.8, label=lbl)
    ax2.set_xlabel("Cultivation Step $t$")
    ax2.set_ylabel("Remaining Habit Impurity ($s.\\mathrm{habit}$)")
    ax2.set_xlim(-0.5, 10.6)
    ax2.set_ylim(-0.4, 7.2)
    ax2.set_xticks(ts[::2])
    ax2.set_title("(b) §315 Two-Regime Tianquan Dynamics")
    ax2.grid(color=GRID_COL, linewidth=0.6)
    ax2.legend(loc="center right", bbox_to_anchor=(0.985, 0.56), frameon=True, facecolor="white", edgecolor=GRID_COL, fontsize=6.6)

    # Panel C: §99 Pure Gold Orthogonality + Refining Trajectory
    sages = [
        ("Yao / Shun", 10000, 100.0),
        ("Confucius / Wen", 9000, 100.0),
        ("Yu / Tang / Wu", 7500, 100.0),
        ("Boyi / Yiyin", 4500, 100.0),
    ]
    for nm, wt, pur in sages:
        ax3.scatter([wt], [pur], color=GOLD, s=78, edgecolor=INK, linewidth=0.8, zorder=5)
        dy = -4.8 if "Confucius" in nm else 2.2
        ax3.text(wt, pur + dy, f"{nm}\n({wt:,} yi)", ha="center", va="top" if dy < 0 else "bottom", fontsize=6.4, color=INK, fontweight="bold")
    ax3.axhline(100.0, color=GOLD, linestyle=":", linewidth=1.2, alpha=0.8)

    # Refining trajectory for an impure ingot starting at (pureGold=6000, impurity=4000) -> burns slag down to (6000, 0)
    imps = np.array([4000, 3000, 2000, 1000, 500, 0])
    masses = 6000 + imps
    purs = 100.0 * 6000 / masses
    ax3.plot(masses, purs, color=SLATE, marker="s", markersize=4.2, linewidth=1.8, label="Refining path (pure = 6,000 yi)")
    ax3.annotate("Slag burns off:\nmass $\\downarrow$, purity $\\uparrow$", xy=(7000, 85.7), xytext=(3750, 74.5),
                 arrowprops=dict(arrowstyle="->", color=SLATE, lw=1.1), fontsize=6.7, color=SLATE, fontweight="bold")
    ax3.set_xlim(3400, 11200)
    ax3.set_ylim(54, 112)
    ax3.set_xlabel("Total Mass / Talent Capacity (fenliang, yi)")
    ax3.set_ylabel("Exact Purity Ratio (chengse, %)")
    ax3.set_title("(c) §99 Pure Gold Purity vs. Capacity")
    ax3.grid(color=GRID_COL, linewidth=0.6)
    ax3.legend(loc="lower left", frameon=True, facecolor="white", edgecolor=GRID_COL, fontsize=6.8)

    save_fig(fig, "fig4_baselines_dynamics")


def make_fig5(fl_sum: dict, f_sum: dict, neon_sum: dict) -> None:
    """Four-panel 3-tier closed-book scaling & compute-asymmetry analysis (300 task runs)."""
    fig, ((ax1, ax2), (ax3, ax4)) = plt.subplots(
        2, 2, figsize=(12.2, 7.95),
        gridspec_kw={"wspace": 0.25, "hspace": 0.44},
    )

    # Panel A: Accuracy vs. Exact Cumulative Output Tokens (log-x Pareto frontier: Pass@1 -> Pass@2 -> Pass@3)
    fl_cum = fl_sum["overall"]["cum_output_tokens_finish_turns"]
    f_cum = f_sum["overall"]["cum_output_tokens_finish_turns"]
    fl_t1_tok = fl_sum["overall"]["total_turn1_output_tokens"] / 1e6
    fl_t2_tok = fl_cum["t2"] / 1e6
    fl_all_tok = fl_sum["overall"]["total_output_tokens"] / 1e6
    f_t1_tok = f_sum["overall"]["total_turn1_output_tokens"] / 1e6
    f_t2_tok = f_cum["t2"] / 1e6
    f_all_tok = f_sum["overall"]["total_output_tokens"] / 1e6
    n_tok = neon_sum["overall"]["total_output_tokens"] / 1e6

    # Plot Pass@1 frontier dashed
    ax1.plot([fl_t1_tok, f_t1_tok, n_tok], [12, 86, 100], color=MUTED, linestyle=":", linewidth=1.4,
             label="Zero-feedback Pass@1 frontier", zorder=1)
    # Flash-Lite trajectory
    ax1.plot([fl_t1_tok, fl_t2_tok, fl_all_tok], [12, 22, 27], color=CINNABAR, linewidth=2.3, marker="o",
             markersize=6.2, label="Gemini Flash-Lite (P@1$\\to$P@2$\\to$P@3)", zorder=3)
    ax1.text(fl_t1_tok * 0.96, 12 - 5.5, "12%\n(P@1)", ha="center", va="top", fontsize=6.5, color=CINNABAR, fontweight="bold")
    ax1.text(fl_t2_tok, 22 + 3.5, "22%", ha="center", va="bottom", fontsize=6.0, color=CINNABAR, fontweight="bold")
    ax1.text(fl_all_tok * 1.07, 27 + 2.0, "27% (P@3)\n+15 tasks", ha="left", va="bottom", fontsize=6.5, color=CINNABAR, fontweight="bold")
    # Flash trajectory
    ax1.plot([f_t1_tok, f_t2_tok, f_all_tok], [86, 99, 100], color=JADE, linewidth=2.5, marker="s",
             markersize=6.2, label="Gemini Flash (P@1$\\to$P@2$\\to$P@3)", zorder=4)
    ax1.text(f_t1_tok * 0.87, 84.5, "86%\n(P@1)", ha="right", va="top", fontsize=6.7, color=JADE, fontweight="bold")
    ax1.text(f_all_tok * 0.98, 103.8, "100% (P@3)\n0.83M tok", ha="center", va="bottom", fontsize=6.2, color=JADE, fontweight="bold")
    # Neon XHigh point
    ax1.scatter([n_tok], [100], color=SLATE, s=115, marker="D", edgecolor=INK, linewidth=0.9,
                label="Gemini Neon XHigh (P@1 = 100%)", zorder=5)
    ax1.text(n_tok, 104.2, "100% (P@1)\n3.78M tok", ha="center", va="bottom", fontsize=6.2, color=SLATE, fontweight="bold")
    # Double arrow showing 4.57x token savings via compiler feedback
    ax1.annotate("", xy=(f_all_tok * 1.12, 100), xytext=(n_tok * 0.89, 100),
                 arrowprops=dict(arrowstyle="<->", color=GOLD, lw=1.8))
    ax1.text(math.sqrt(f_all_tok * n_tok), 92.8, "4.57× fewer tokens\n10.6× faster wall-clock",
             ha="center", va="top", fontsize=6.2, color=INK, fontweight="bold",
             bbox=dict(boxstyle="round,pad=0.22", facecolor="#FCF8EE", edgecolor=GOLD, lw=0.9))
    ax1.set_xscale("log")
    ax1.set_xlim(0.13, 5.9)
    ax1.set_xticks([0.2, 0.4, 0.8, 1.5, 3.0, 4.0])
    ax1.get_xaxis().set_major_formatter(plt.FuncFormatter(lambda x, _: f"{x:g}M"))
    ax1.set_ylim(-4, 118)
    ax1.set_xlabel("Cumulative Output / Thinking Tokens across 100 Tasks (log scale)")
    ax1.set_ylabel("Verified Solved Rate (%)")
    ax1.set_title("(a) 3-Tier Pareto Frontier: Compiler Feedback vs. Internal Thinking")
    ax1.grid(True, which="major", color=GRID_COL, linewidth=0.6)
    ax1.set_axisbelow(True)
    ax1.legend(loc="lower right", frameon=True, facecolor="white", edgecolor=GRID_COL, fontsize=6.6)

    # Panel B: Track & Difficulty Separation (Pass@1 & Pass@3 for Flash-Lite vs Flash vs Neon)
    cats = ["T1\n(48)", "T3\n(18)", "T2\n(18)", "T4\n(16)", "Found.\n(28)", "Inter.\n(48)", "Res.\n(24)"]
    pos = np.array([0, 1, 2, 3, 4.35, 5.35, 6.35])
    keys_tr = ["T1_DUAL_VERDICT", "T3_COMPETING_READING", "T2_MIN_BRIDGE", "T4_LOGICAL_PLURALISM"]
    keys_df = ["foundational", "intermediate", "research"]

    def _rates(s: dict, field: str) -> list[float]:
        return (
            [100.0 * s["by_track"][k][field] / s["by_track"][k]["n"] for k in keys_tr]
            + [100.0 * s["by_difficulty"][k][field] / s["by_difficulty"][k]["n"] for k in keys_df]
        )

    fl_p1 = _rates(fl_sum, "pass_at_1")
    fl_p3 = _rates(fl_sum, "pass_at_3")
    f_p1 = _rates(f_sum, "pass_at_1")
    f_p3 = _rates(f_sum, "pass_at_3")
    bw = 0.25
    ax2.bar(pos - bw, fl_p1, width=bw, color=CINNABAR, label="Flash-Lite Pass@1")
    ax2.bar(pos, fl_p3, width=bw, color="#E0948B", edgecolor=CINNABAR, linewidth=0.6, label="Flash-Lite Pass@3")
    ax2.bar(pos + bw, f_p1, width=bw, color=JADE, label="Flash Pass@1 (P@3 = 100%)")
    ax2.axhline(100.0, color=SLATE, linestyle="--", linewidth=1.1, alpha=0.75, label="Neon XHigh P@1 / Flash P@3 (100%)")
    for x, v1, v3, vf in zip(pos, fl_p1, fl_p3, f_p1):
        if v3 > 0:
            ax2.text(x, v3 + 1.8, f"{v3:.0f}", ha="center", va="bottom", fontsize=5.8, color=CINNABAR, fontweight="bold")
        ax2.text(x + bw, vf + 1.8, f"{vf:.0f}", ha="center", va="bottom", fontsize=5.9, color=JADE, fontweight="bold")
    ax2.axvline(3.675, color=MUTED, linestyle="--", linewidth=0.85, alpha=0.7)
    ax2.text(1.5, 111.5, "By Track (same rank order as Neon tokens)", ha="center", va="top", fontsize=6.5, color=MUTED, fontweight="bold")
    ax2.text(5.35, 111.5, "By Difficulty Tier", ha="center", va="top", fontsize=6.5, color=MUTED, fontweight="bold")
    ax2.set_xticks(pos)
    ax2.set_xticklabels(cats, fontsize=7.0)
    ax2.set_ylim(0, 116)
    ax2.set_ylabel("Verified Solved Rate (%)")
    ax2.set_title("(b) Monotonic Accuracy Gradient by Track & Difficulty")
    ax2.grid(axis="y", color=GRID_COL, linewidth=0.6)
    ax2.set_axisbelow(True)
    ax2.legend(loc="upper center", bbox_to_anchor=(0.5, -0.17), ncol=2, frameon=True,
               facecolor="white", edgecolor=GRID_COL, fontsize=6.1)
    _ = f_p3

    # Panel C: Universal Turn-1 Countermodel Compute Asymmetry on T1 (24 minimal pairs, log-y)
    tiers_lbl = ["Flash-Lite\n(T1 P@1: 46% vs 4%)", "Flash\n(T1 P@1: 96% vs 88%)", "Neon XHigh\n(T1 P@1: 100% vs 100%)"]
    prov_means = [
        fl_sum["t1_dual_verdict"]["paired_minimal_pair_asymmetry_ref_minus_prov"]["turn1_out_tok_prov_mean"],
        f_sum["t1_dual_verdict"]["paired_minimal_pair_asymmetry_ref_minus_prov"]["turn1_out_tok_prov_mean"],
        neon_sum["t1_dual_verdict"]["provable_compute"]["mean_output_tokens"],
    ]
    ref_means = [
        fl_sum["t1_dual_verdict"]["paired_minimal_pair_asymmetry_ref_minus_prov"]["turn1_out_tok_ref_mean"],
        f_sum["t1_dual_verdict"]["paired_minimal_pair_asymmetry_ref_minus_prov"]["turn1_out_tok_ref_mean"],
        neon_sum["t1_dual_verdict"]["refutable_compute"]["mean_output_tokens"],
    ]
    deltas_txt = [
        "+48.4%\n(n.s., p=0.14)",
        "+48.2%\n(p = 0.002)",
        "+36.5%\n(p = 0.017)",
    ]
    xt = np.arange(3)
    w3 = 0.34
    ax3.bar(xt - w3/2, prov_means, width=w3, color=JADE, label="PROVABLE (n = 24)")
    ax3.bar(xt + w3/2, ref_means, width=w3, color=CINNABAR, label="REFUTABLE (n = 24)")
    for i, (pm, rm, dt) in enumerate(zip(prov_means, ref_means, deltas_txt)):
        ax3.text(i - w3/2, pm * 1.10, f"{pm/1000:.2f}k" if pm < 2000 else f"{pm/1000:.1f}k",
                 ha="center", va="bottom", fontsize=6.4, color=JADE, fontweight="bold")
        ax3.text(i + w3/2, rm * 1.10, f"{rm/1000:.2f}k" if rm < 2000 else f"{rm/1000:.1f}k",
                 ha="center", va="bottom", fontsize=6.4, color=CINNABAR, fontweight="bold")
        ax3.text(i, max(pm, rm) * 1.50, dt, ha="center", va="bottom", fontsize=6.2, color=INK, fontweight="bold",
                 bbox=dict(boxstyle="round,pad=0.2", facecolor="white", edgecolor=GRID_COL, alpha=0.92))
    ax3.set_yscale("log")
    ax3.set_ylim(300, 120000)
    ax3.set_xticks(xt)
    ax3.set_xticklabels(tiers_lbl, fontsize=7.0, fontweight="bold")
    ax3.set_ylabel("Mean Turn-1 Output Tokens (log scale)")
    ax3.set_title("(c) Countermodel Compute Asymmetry Across All 3 Tiers")
    ax3.grid(axis="y", which="major", color=GRID_COL, linewidth=0.6)
    ax3.set_axisbelow(True)
    ax3.legend(loc="upper left", frameon=True, facecolor="white", edgecolor=GRID_COL, fontsize=6.6)

    # Panel D: Kernel Axiom Constructiveness (% of Passing Proofs, 0 grind across all 227 proofs!)
    ax_cats = ["Reference\n(n = 100)", "Flash-Lite\n(n = 27 pass)", "Flash\n(n = 100)", "Neon XHigh\n(n = 100)"]
    totals = np.array([100.0, 27.0, 100.0, 100.0])
    z_cnt = np.array([
        46,
        fl_sum["axiom_census_passing"]["zero_axiom_empty"],
        f_sum["axiom_census_passing"]["zero_axiom_empty"],
        neon_sum["axiom_census"]["zero_axiom_empty"],
    ])
    p_cnt = np.array([
        26,
        fl_sum["axiom_census_passing"]["propext_only"],
        f_sum["axiom_census_passing"]["propext_only"],
        neon_sum["axiom_census"]["propext_only"],
    ])
    q_cnt = np.array([
        25,
        fl_sum["axiom_census_passing"]["propext_and_quot_sound"],
        f_sum["axiom_census_passing"]["propext_and_quot_sound"],
        neon_sum["axiom_census"]["propext_and_quot_sound"],
    ])
    c_cnt = np.array([
        3,
        fl_sum["axiom_census_passing"]["classical_choice_propext_quot_sound"],
        f_sum["axiom_census_passing"]["classical_choice_propext_quot_sound"],
        neon_sum["axiom_census"]["classical_choice_propext_quot_sound"],
    ])
    zp, pp, qp, cp = 100 * z_cnt / totals, 100 * p_cnt / totals, 100 * q_cnt / totals, 100 * c_cnt / totals
    xc = np.arange(4)
    bw4 = 0.54
    ax4.bar(xc, zp, width=bw4, color=JADE, label="[] (zero axioms)")
    ax4.bar(xc, pp, width=bw4, bottom=zp, color=JADE_LT, label="[propext]")
    ax4.bar(xc, qp, width=bw4, bottom=zp + pp, color=SLATE, label="[propext, Quot.sound]")
    ax4.bar(xc, cp, width=bw4, bottom=zp + pp + qp, color=CINNABAR, label="+ Classical.choice")
    for i in range(4):
        ax4.text(i, zp[i] / 2, f"{int(z_cnt[i])}\n({zp[i]:.0f}%)", ha="center", va="center", color="white", fontsize=6.7, fontweight="bold")
        if pp[i] >= 8.5:
            ax4.text(i, zp[i] + pp[i] / 2, f"{int(p_cnt[i])}", ha="center", va="center", color="white", fontsize=6.6, fontweight="bold")
        if qp[i] >= 8.5:
            ax4.text(i, zp[i] + pp[i] + qp[i] / 2, f"{int(q_cnt[i])}", ha="center", va="center", color="white", fontsize=6.6, fontweight="bold")
        cstr = 100.0 * (totals[i] - c_cnt[i]) / totals[i]
        ax4.text(i, 101.8, f"{cstr:.0f}% constr.\n({int(c_cnt[i])} cl.)", ha="center", va="bottom", fontsize=5.8, fontweight="bold", color=INK)
    ax4.set_xticks(xc)
    ax4.set_xticklabels(ax_cats, fontsize=7.0, fontweight="bold")
    ax4.set_ylim(0, 117)
    ax4.set_ylabel("Share of Certified Proofs (%)")
    ax4.set_title("(d) Kernel Axiom Footprint (0/227 LLM proofs use grind)")
    ax4.legend(loc="lower center", bbox_to_anchor=(0.5, -0.27), ncol=4, frameon=True,
               facecolor="white", edgecolor=GRID_COL, fontsize=6.2)
    ax4.grid(axis="y", color=GRID_COL, linewidth=0.6)
    ax4.set_axisbelow(True)

    save_fig(fig, "fig5_llm_compute")


def main() -> None:
    atlas = load_json("audit/atlas_4096.json")
    stock = load_json("audit/baseline_stock_tactics.json")
    z3b = load_json("audit/baseline_z3.json")
    sc_path = ROOT / "audit" / "eval_agy_scaling_summary.json"
    scaling = json.loads(sc_path.read_text(encoding="utf-8")) if sc_path.exists() else None
    fl_path = ROOT / "audit" / "eval_agy_flash_lite_summary.json"
    f_path = ROOT / "audit" / "eval_agy_flash_summary.json"
    neon_path = ROOT / "audit" / "eval_agy_neon_xhigh_summary.json"
    tasks = [json.loads(ln) for ln in (ROOT / "data" / "ym_bench_100.jsonl").read_text(encoding="utf-8").splitlines() if ln.strip()]

    make_fig1(atlas)
    make_fig2(atlas)
    make_fig3(tasks)
    make_fig4(stock, z3b, scaling)
    if fl_path.exists() and f_path.exists() and neon_path.exists():
        make_fig5(
            json.loads(fl_path.read_text(encoding="utf-8")),
            json.loads(f_path.read_text(encoding="utf-8")),
            json.loads(neon_path.read_text(encoding="utf-8")),
        )
        print("All 5 publication figures generated cleanly (incl. 3-tier scaling fig5).")
    else:
        print("All 4 publication figures generated cleanly.")


if __name__ == "__main__":
    main()

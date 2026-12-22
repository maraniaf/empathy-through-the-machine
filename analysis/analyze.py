"""Reproduce the main-study analysis for Empathy Through the Machine.

Run from the repository root:
    pip install -r analysis/requirements.txt
    python analysis/analyze.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from scipy import stats

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "main_study.csv"
FIG = ROOT / "figures" / "ratings_by_handoff.png"
MEASURES = {"trust_mean": "Trust", "empathy_mean": "Empathy", "control_mean": "Sense of control"}
REVERSED_ATI = ["ati_3", "ati_6", "ati_8"]  # 6-point scale, reverse-scored as 7 - x


def cronbach_alpha(items: pd.DataFrame) -> float:
    k = items.shape[1]
    return k / (k - 1) * (1 - items.var().sum() / items.sum(axis=1).var())


def main() -> None:
    d = pd.read_csv(DATA)
    people = d.groupby("participant_id").first()
    print(f"Participants: {len(people)}  |  Sessions: {len(d)}")
    print("Sequence counts:", people["sequence"].value_counts().sort_index().to_dict())
    print("Disclosure groups:", people["disclosure"].value_counts().to_dict())

    # RQ2 / H2a, H2b: handoff type, within subjects
    print("\nRQ2: button vs. automatic handoff (within subjects, Wilcoxon signed-rank)")
    for col, label in MEASURES.items():
        wide = d.pivot(index="participant_id", columns="handoff_type", values=col)
        diff = wide["button"] - wide["auto"]
        w = stats.wilcoxon(wide["button"], wide["auto"])
        print(f"  {label:17s} button {wide['button'].mean():.2f}  auto {wide['auto'].mean():.2f}  "
              f"favored button/auto/tie {(diff > 0).sum()}/{(diff < 0).sum()}/{(diff == 0).sum()}  "
              f"p = {w.pvalue:.3f}")

    # RQ1 / H1a, H1b: disclosure, between subjects (participant means across both sessions)
    print("\nRQ1: explicit vs. minimal disclosure (between subjects, Mann-Whitney U)")
    pm = d.groupby(["participant_id", "disclosure"])[list(MEASURES)].mean().reset_index()
    for col in ["trust_mean", "empathy_mean"]:
        ex = pm.loc[pm.disclosure == "explicit", col]
        mi = pm.loc[pm.disclosure == "minimal", col]
        u = stats.mannwhitneyu(ex, mi)
        print(f"  {MEASURES[col]:17s} explicit {ex.mean():.2f}  minimal {mi.mean():.2f}  p = {u.pvalue:.3f}")
    print("  Disclosure manipulation check, by group:")
    print(people.groupby("disclosure")["mc_disclosure"].value_counts().to_string())

    # Handoff behavior
    auto = d[d.handoff_type == "auto"]
    print("\nHandoff behavior")
    print(f"  Automatic handoffs: {auto['auto_handoffs'].sum()}  "
          f"false triggers: {auto['false_auto_triggers'].sum()}")
    pressed = d[(d.handoff_type == "button") & (d.handoff_count > 0)]["participant_id"].nunique()
    print(f"  Participants who pressed the button: {pressed} of {len(people)}")
    print("  Coordinator rating, staff view enough to act:",
          d["staff_view_enough"].dropna().str.split("|").explode().value_counts().to_dict())
    print("  Median session minutes:",
          d.groupby("handoff_type")["session_minutes"].median().round(2).to_dict())

    # ATI
    ati = people[[f"ati_{i}" for i in range(1, 10)]].copy()
    ati[REVERSED_ATI] = 7 - ati[REVERSED_ATI]
    assert np.allclose(ati.mean(axis=1), people["ati_score"], atol=0.01), "ATI scores do not match items"
    trust = d.groupby("participant_id")["trust_mean"].mean()
    rho = stats.spearmanr(people["ati_score"], trust)
    print(f"\nATI: alpha = {cronbach_alpha(ati):.2f}; "
          f"Spearman rho with trust = {rho.statistic:.2f}, p = {rho.pvalue:.2f}")

    # Figure 1
    means = d.groupby("handoff_type")[list(MEASURES)].mean()
    x, w = np.arange(len(MEASURES)), 0.36
    fig, ax = plt.subplots(figsize=(4.2, 2.7), dpi=300)
    for off, cond, color, hatch, name in [(-w / 2, "button", "#2F5D8A", None, "Button"),
                                          (w / 2, "auto", "#D9783F", "//", "Auto")]:
        bars = ax.bar(x + off, means.loc[cond], w, color=color, hatch=hatch, label=name,
                      edgecolor="#1c2b3a", linewidth=0.6)
        for b in bars:
            ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 0.08,
                    f"{b.get_height():.2f}", ha="center", fontsize=8)
    ax.set_ylim(1, 7)
    ax.set_xticks(x, list(MEASURES.values()), fontsize=9)
    ax.set_ylabel("Mean rating (1-7)", fontsize=9)
    ax.spines[["top", "right"]].set_visible(False)
    ax.yaxis.grid(alpha=0.3)
    ax.set_axisbelow(True)
    ax.legend(frameon=False, fontsize=8, ncol=2)
    fig.tight_layout()
    fig.savefig(FIG)
    print(f"\nSaved {FIG.relative_to(ROOT)}")


if __name__ == "__main__":
    main()

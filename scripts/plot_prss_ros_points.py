#!/usr/bin/env python3
"""Figure 1 of the paper: PRSS-SF and ROS totals per soundscape, violins with individual participants.

Reads results/tables/Table_S1_questionnaire_results.csv (N = 7 participants x 3 soundscapes,
the same table as Table S1 of the paper) and writes results/figures/prss_ros_points.png (600 dpi).
Usage: python scripts/plot_prss_ros_points.py
"""
from pathlib import Path
import pandas as pd, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
d = pd.read_csv(ROOT / "results" / "tables" / "Table_S1_questionnaire_results.csv")
order = ["S1 natural", "S2 mixed", "S3 urban"]
col = {"S1 natural": "#2ecc71", "S2 mixed": "#3498db", "S3 urban": "#e74c3c"}
fig, axes = plt.subplots(1, 2, figsize=(9, 4.2), sharey=True)
for ax, (key, title) in zip(axes, [("prss_total", "PRSS-SF total"), ("ros_total", "ROS total")]):
    data = [d.loc[d.soundscape == s, key].values for s in order]
    vp = ax.violinplot(data, positions=[1, 2, 3], showextrema=False, widths=0.8)
    for body, s in zip(vp["bodies"], order):
        body.set_facecolor(col[s]); body.set_edgecolor("none"); body.set_alpha(0.25)
    piv = d.pivot(index="participant", columns="soundscape", values=key)[order]
    rng = np.random.default_rng(1)
    jit = rng.uniform(-0.06, 0.06, piv.shape)       # same jitter for lines and points
    xs = np.array([1, 2, 3]) + jit
    for k in range(len(piv)):                        # thin line per participant
        ax.plot(xs[k], piv.values[k], color="gray", lw=0.6, alpha=0.5, zorder=2)
    for i, s in enumerate(order):
        ax.scatter(xs[:, i], piv[s].values, s=28, color=col[s], edgecolor="k", linewidth=0.5, zorder=3)
        ax.hlines(piv[s].mean(), i + 1 - 0.25, i + 1 + 0.25, color="k", lw=2, zorder=4)
    ax.axhline(0, color="gray", lw=0.8, ls="--")
    ax.set_xticks([1, 2, 3]); ax.set_xticklabels(["S1\nnatural", "S2\nmixed", "S3\nurban"])
    ax.set_title(title); ax.set_ylim(-3.2, 3.2)
axes[0].set_ylabel("Score ($-3$ to $+3$)")
fig.tight_layout()
fig.savefig(ROOT / "results" / "figures" / "prss_ros_points.png", dpi=600)
print(d.groupby("soundscape")[["prss_total", "ros_total"]].agg(["mean", "std"]).round(2))

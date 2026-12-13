"""Report charts for ISP623 panic-buying ABM.
Usage: python make_charts.py <folder with expA-D.csv> <output folder>
"""
import sys, numpy as np, pandas as pd, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap

D = sys.argv[1]; OUT = sys.argv[2]
BLUE, ORANGE, AQUA, YELLOW = "#257de0", "#f47230", "#00b894", "#f2a600"
TXT, TXT2, GRID = "#191919", "#666666", "#e6e6e6"
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "axes.edgecolor": "#bbbbbb",
    "axes.labelcolor": TXT, "xtick.color": TXT2, "ytick.color": TXT2, "axes.titlecolor": TXT,
    "axes.spines.top": False, "axes.spines.right": False, "axes.grid": True, "grid.color": GRID,
    "grid.linewidth": 0.8, "axes.axisbelow": True, "figure.dpi": 100, "savefig.dpi": 300,
    "legend.frameon": False})

import os
def load(n):
    path = f"{D}/{n}"
    with open(path, encoding="utf-8-sig") as f:
        h = next(i for i, line in enumerate(f) if '"[run number]"' in line)
    return pd.read_csv(path, skiprows=h)
def summarise(df, keys, metric, name):
    out = df.groupby(keys)[metric].agg(n="count", mean="mean", sd="std").reset_index()
    assert (out.n == 50).all(), f"{name}: expected 50 runs per setting"
    out["ci95"] = 1.96 * out.sd / np.sqrt(out.n)
    out.to_csv(f"{OUT}/{name}", index=False); return out
os.makedirs(OUT, exist_ok=True)
def ci(x): return 1.96 * x.std(ddof=1) / np.sqrt(len(x))
def finish(fig, ax, title, sub, name):
    ax.set_title(title, loc="left", fontsize=13, fontweight="bold", pad=34 if "\n" in sub else 24)
    ax.text(0, 1.02, sub, transform=ax.transAxes, fontsize=9.5, color=TXT2, va="bottom")
    fig.tight_layout(); fig.savefig(f"{OUT}/{name}", facecolor="white"); plt.close(fig)

# ---- A: tipping point ----
a = load("expA.csv"); summarise(a, ["contagion-rate", "purchase-limit?"], "avg-empty-pct", "summary_A.csv")
fig, ax = plt.subplots(figsize=(8, 5))
for lim, col, lab, mk in [(False, ORANGE, "No purchase limit", "o"), (True, BLUE, "Purchase limit = 2", "s")]:
    g = a[a["purchase-limit?"] == lim].groupby("contagion-rate")["avg-empty-pct"]
    m, e = g.mean(), g.apply(ci)
    ax.errorbar(m.index, m.values, yerr=e.values, color=col, lw=2, marker=mk, ms=7,
                capsize=4, elinewidth=1.2, label=lab, mec="white", mew=1)
    ax.annotate(lab, (m.index[-1], m.values[-1]), xytext=(8, 0), textcoords="offset points",
                va="center", fontsize=10, color=TXT)
ax.axvspan(0.4, 0.6, color="#f2f2f2", zorder=0)
ax.text(0.5, ax.get_ylim()[1] * 0.97, "tipping zone", ha="center", va="top", fontsize=9, color=TXT2)
ax.set_xlim(-0.03, 1.32); ax.set_xticks(np.arange(0, 1.01, 0.1))
ax.set_xlabel("Contagion rate"); ax.set_ylabel("Average % of shelves empty over run")
ax.legend(loc="upper left")
finish(fig, ax, "Figure A. Shortage vs contagion rate: the tipping point",
       "Experiment A · mean of 50 runs per point · error bars = 95% CI (mean ± 1.96·SD/√50) · announce off, 4 staff",
       "figA_tipping_point.png")

# ---- B: heatmap ----
b = load("expB.csv"); summarise(b, ["contagion-rate", "limit-per-customer"], "avg-empty-pct", "summary_B.csv")
pv = b.pivot_table(index="limit-per-customer", columns="contagion-rate", values="avg-empty-pct", aggfunc="mean")
cs = b.assign(c=b["mean-fear"] > 0.5).pivot_table(index="limit-per-customer", columns="contagion-rate", values="c", aggfunc="sum")
cmap = LinearSegmentedColormap.from_list("seq", ["#cce3fd", "#84b9f3", "#338ced", "#2370cd", "#0e3d7e"])
fig, ax = plt.subplots(figsize=(7, 5.2)); ax.grid(False)
im = ax.imshow(pv.values, cmap=cmap, aspect="auto", origin="lower", vmin=0)
for i, lim in enumerate(pv.index):
    for j, c in enumerate(pv.columns):
        v = pv.loc[lim, c]; dark = v > pv.values.max() * 0.45
        ax.text(j, i, f"{v:.1f}%\n{int(cs.loc[lim, c])}/50 panic", ha="center", va="center",
                fontsize=10, color="white" if dark else TXT)
ax.set_xticks(range(len(pv.columns)), [f"{c:g}" for c in pv.columns])
ax.set_yticks(range(len(pv.index)), [str(int(i)) for i in pv.index])
ax.set_xlabel("Contagion rate"); ax.set_ylabel("Purchase limit (items per customer)")
for s in ax.spines.values(): s.set_visible(False)
ax.set_xticks(np.arange(-.5, len(pv.columns)), minor=True); ax.set_yticks(np.arange(-.5, len(pv.index)), minor=True)
ax.grid(which="minor", color="white", linewidth=2); ax.tick_params(which="minor", length=0)
cb = fig.colorbar(im, ax=ax, fraction=0.04, pad=0.03); cb.set_label("Average % shelves empty", color=TXT2); cb.outline.set_visible(False)
finish(fig, ax, "Figure B. Shortage by purchase-limit size and contagion",
       "Experiment B · mean avg-empty-pct of 50 runs per cell\nX/50 panic = runs ending with mean fear > 0.5",
       "figB_limit_heatmap.png")

# ---- C: time series ----
c = load("expC.csv"); summarise(c, ["[step]", "purchase-limit?", "announce?"], "mean-fear", "summary_C.csv")
fig, ax = plt.subplots(figsize=(8, 5))
sc = [((False, False), ORANGE, "No policy", "-"), ((False, True), YELLOW, "Announcement only", "--"),
      ((True, False), BLUE, "Purchase limit only", "-."), ((True, True), AQUA, "Limit + announcement", ":")]
ends = []
for (lim, ann), col, lab, ls in sc:
    g = c[(c["purchase-limit?"] == lim) & (c["announce?"] == ann)].groupby("[step]")["mean-fear"]
    m, e = g.mean(), g.apply(ci)
    ax.fill_between(m.index, m - e, m + e, color=col, alpha=0.18, lw=0)
    ax.plot(m.index, m.values, color=col, lw=2, ls=ls, label=lab)
    ends.append((m.values[-1], lab))
ax.axvline(20, color="#999999", lw=1, ls=":"); ax.text(22, ax.get_ylim()[1]*0.95, "rumour (tick 20)", fontsize=9, color=TXT2, va="top")
ax.set_xlim(0, 300); ax.set_ylim(bottom=0)
ax.set_xlabel("Tick"); ax.set_ylabel("Mean fear of shoppers (0 = calm, 1 = panic)")
ax.legend(loc="upper right")
finish(fig, ax, "Figure C. Mean fear over time under each policy scenario",
       "Experiment C · contagion 0.5 · line = mean of 50 runs · shaded band = 95% CI",
       "figC_fear_timeseries.png")

# ---- D: staff ----
d = load("expD.csv"); summarise(d, ["contagion-rate", "num-staff"], "avg-empty-pct", "summary_D.csv")
fig, ax = plt.subplots(figsize=(8, 5))
for cr, col, mk in [(0.5, BLUE, "s"), (0.7, ORANGE, "o")]:
    g = d[d["contagion-rate"] == cr].groupby("num-staff")["avg-empty-pct"]
    m, e = g.mean(), g.apply(ci)
    lab = f"Contagion {cr:g}"
    ax.errorbar(m.index, m.values, yerr=e.values, color=col, lw=2, marker=mk, ms=7, capsize=4,
                elinewidth=1.2, label=lab, mec="white", mew=1)
    ax.annotate(lab, (m.index[-1], m.values[-1]), xytext=(8, 0), textcoords="offset points", va="center", fontsize=10, color=TXT)
ax.set_xticks([0, 2, 4, 8, 12]); ax.set_xlim(-0.5, 14.5); ax.set_ylim(bottom=0)
ax.set_xlabel("Number of staff"); ax.set_ylabel("Average % of shelves empty over run")
ax.legend(loc="upper right")
finish(fig, ax, "Figure D. Average percentage of empty shelves by staff count",
       "Experiment D · no purchase limit, no announcement · mean of 50 runs · error bars = 95% CI",
       "figD_staff.png")
print("ok")

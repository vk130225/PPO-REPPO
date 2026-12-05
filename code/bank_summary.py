"""Summarise the episode data bank (data/episode_bank.npz).

Everything here is computed directly from the file.
Run:  python bank_summary.py
Writes results/tables/bank_summary.csv and results/figures/bank_gain_distribution.png
"""
import csv
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
(ROOT / "results" / "tables").mkdir(parents=True, exist_ok=True)
(ROOT / "results" / "figures").mkdir(parents=True, exist_ok=True)
b = np.load(ROOT / "data" / "episode_bank.npz", allow_pickle=True)

K = b["s_K"]                      # controller gains per step: Kp, Ki, Kd
rows = [
    ("episodes", b["ep"].shape[0]),
    ("steps", len(b["step_ep"])),
    ("fraction of steps flagged verified (s_verified)", float(b["s_verified"].mean())),
    ("fraction of steps flagged rejected (s_rejected)", float(b["s_rejected"].mean())),
]
for i, n in enumerate(("Kp", "Ki", "Kd")):
    rows += [(f"{n} mean", float(K[:, i].mean())), (f"{n} min", float(K[:, i].min())),
             (f"{n} max", float(K[:, i].max()))]
for i in range(b["s_margins"].shape[1]):
    rows.append((f"s_margins[{i}] mean", float(b["s_margins"][:, i].mean())))
with open(ROOT / "results" / "tables" / "bank_summary.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["quantity", "value"]); w.writerows(rows)
for r in rows: print(r)

fig, ax = plt.subplots(1, 3, figsize=(7.2, 2.2))
for i, n in enumerate(("Kp", "Ki", "Kd")):
    ax[i].hist(np.log10(K[:, i]), bins=40, color="#1f4e9c")
    ax[i].set_xlabel(f"log10 {n}"); ax[i].set_ylabel("steps" if i == 0 else "")
fig.suptitle("Controller gains stored in the episode bank", fontsize=9)
fig.tight_layout(); fig.savefig(ROOT / "results" / "figures" / "bank_gain_distribution.png", dpi=200)

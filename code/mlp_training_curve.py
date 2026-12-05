"""Plot the gain-prediction MLP training history and write its metrics table.

Reads results/checkpoints/mlp_metrics.json (saved during MLP training).
Columns of 'history' are (epoch, training loss, validation loss); the loss is the
weighted MSE on normalised log-gains.
Run:  python mlp_training_curve.py
"""
import csv, json
from pathlib import Path
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parent.parent
(ROOT / "results" / "tables").mkdir(parents=True, exist_ok=True)
(ROOT / "results" / "figures").mkdir(parents=True, exist_ok=True)
m = json.load(open(ROOT / "results" / "checkpoints" / "mlp_metrics.json"))
h = np.array(m["history"]); met = m["metrics"]
best = int(h[:, 2].argmin())

fig, ax = plt.subplots(figsize=(3.5, 2.4))
ax.semilogy(h[:, 0], h[:, 1], label="training loss")
ax.semilogy(h[:, 0], h[:, 2], label="validation loss")
ax.axvline(best, ls="--", lw=0.8, color="k"); ax.text(best + 5, h[:, 2].max() * 0.8, f"best epoch {best}", fontsize=7)
ax.set_xlabel("Epoch"); ax.set_ylabel("Weighted MSE (normalised log-gains)"); ax.legend(frameon=False, fontsize=7)
fig.tight_layout(); fig.savefig(ROOT / "results" / "figures" / "mlp_training_curve.png", dpi=250)

rows = [
    ("training samples", met["n_train"]), ("validation samples", met["n_val"]),
    ("validation episodes", met["n_val_episodes"]), ("input features", met["feature_dim"]),
    ("hidden layers", "x".join(map(str, met["hidden"]))), ("epochs", met["epochs"]),
    ("best validation weighted MSE", met["best_val_wmse"]), ("best epoch (from history)", best),
    ("final validation weighted MSE", float(h[-1, 2])),
    ("validation RMSE (unweighted)", met["val_rmse_unweighted"]),
    ("validation RMSE, constant-mean baseline", met["baseline_rmse_constant_mean"]),
    ("RMSE ratio baseline / MLP", met["baseline_rmse_constant_mean"] / met["val_rmse_unweighted"]),
    ("per-gain RMSE Kp", met["per_gain_rmse"][0]), ("per-gain RMSE Ki", met["per_gain_rmse"][1]),
    ("per-gain RMSE Kd", met["per_gain_rmse"][2]),
]
with open(ROOT / "results" / "tables" / "mlp_metrics.csv", "w", newline="") as f:
    w = csv.writer(f); w.writerow(["quantity", "value"]); w.writerows(rows)
for r in rows: print(r)

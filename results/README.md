# Results

| Item | Where it comes from |
|---|---|
| `tables/bank_summary.csv`, `figures/bank_gain_distribution.png` | computed from `data/episode_bank.npz` by `code/bank_summary.py` |
| `tables/mlp_metrics.csv`, `figures/mlp_training_curve.png` | computed from `checkpoints/mlp_metrics.json` by `code/mlp_training_curve.py` |
| `tables/real_arm_*.csv`, `gate_325_real_states.csv`, `simulation_72_scenarios.csv`, `training_curves_25ep_means.csv`, `figures/fig_*.pdf` | numbers transcribed from the comparison study slides, plotted by `code/paper_figures_from_study_tables.py` |
| `checkpoints/` | trained PPO, REPPO and MLP weights |

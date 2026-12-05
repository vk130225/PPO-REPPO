# Data

| File | What it is |
|---|---|
| `episode_bank.npz` | Episode data bank (1650 episodes, 42,724 steps). Arrays are per-step (`s_*`) or per-episode (`ep`); e.g. `s_K` = PID gains, `s_verified` / `s_rejected` = gate flags, `s_gradq` = action gradient of Q. `python code/bank_summary.py` summarises it. |
| `assets/robot_dynamics.urdf`, `assets/robot_meshes.npz` | MyCobot 280 Pi dynamics model (assumed link inertias) and collision/visual meshes. |
| `telemetry_dev_logs/*.csv` | Raw encoder logs (joint angles, targets, TCP position, moving flag) from early development sessions on 2 December 2026. They are NOT the 26-move study reported in the paper. `rate_calibration.json` holds the measured speed-2 rate (14.29 deg/s). |

Total size is under 25 MB, so no external link is needed.

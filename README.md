# Stability-Aware Learning-Based Control for Robotic Manipulators

**A Stability-Aware Reinforcement Learning and Adaptive Control Framework for Robotic Manipulators**

<p align="center">
  <strong>Team 1</strong><br>
  <strong>Simulation Platform:</strong> PyBullet<br>
  <strong>Robot:</strong> myCobot 280 Pi
</p>

---

## Project Overview

Reinforcement Learning (RL) can discover effective control policies for robotic manipulators. However, achieving a high cumulative reward does not necessarily guarantee stable, robust, or reliable physical control, particularly when the operating environment changes due to variations in payload, friction, measurement noise, and external disturbances.

This project presents a **Stability-Aware Learning-Based Control Framework** that integrates reinforcement learning experience with control-theoretic stability verification and adaptive computed-torque PID control.

The proposed framework employs a 14-stage architecture in which learned controller parameters are evaluated through a stability verification mechanism before being applied to the robotic manipulator.

The complete architecture is implemented and evaluated in simulation using the **myCobot 280 Pi robotic manipulator in PyBullet**.

### Project Team

| Role | Name | Registration Number |
|---|---|---|
| Team Member | Jannapureddy Anwita Reddy | BL.EN.U4RAE24023 |
| Team Member | K S Viswa | BL.EN.U4RAE24024 |
| Supervisor | Prakash Marimuthu | — |

---

## System Architecture

The proposed framework combines learning-based adaptation, historical experience retrieval, stability verification, and feedback-based control.

### Control Pipeline

```text
PPO / REPPO Experience
        |
        v
    Episode Bank
        |
        v
    kNN Retrieval
        |
        v
  MLP Gain Prediction
        |
        v
   Stability Gate
        |
        +-----------------------------+
        |                             |
        v                             v
 Stability Verified              Verification Failed
        |                             |
        v                             v
 Adaptive Computed-             Modify / Delay /
 Torque PID Controller          Retrieve Stable Episode /
        |                       Safe Fallback
        v                             |
    Robot Plant <---------------------+
        |
        v
 Performance Monitoring
        |
        v
   Episode Bank Update
```

### Key Components

1. **Reinforcement Learning:** PPO and REPPO generate control experience and candidate adaptation strategies.

2. **Episode Bank:** Stores previously evaluated control experiences for future retrieval and reuse.

3. **k-Nearest Neighbours (kNN):** Retrieves relevant historical experiences based on the current operating conditions.

4. **MLP Gain Prediction:** Predicts adaptive controller gains using learned representations.

5. **Stability Verification Gate:** Evaluates candidate controller gains using:
   - Closed-loop pole margin analysis.
   - Parameter sensitivity analysis.
   - Cauchy argument-principle verification.
   - Gain margin analysis.
   - Phase margin analysis.

6. **Adaptive Computed-Torque PID:** Executes the verified controller parameters to achieve Cartesian tracking.

7. **Performance Monitoring:** Monitors control performance and feeds updated experience back into the episode bank.

### Stability-Aware Decision Mechanism

The stability gate prevents unverified controller parameters from being directly applied to the robot.

When a candidate gain configuration fails verification, the framework can:

- Modify the predicted controller gains.
- Delay controller adaptation.
- Retrieve a previously verified stable episode.
- Switch to a safe fallback controller.

A live dashboard visualizes the controller state and system performance while the simulated robotic manipulator operates.

---

## Repository Structure

```text
Stability-Aware-Learning-Based-Control/
│
├── README.md
├── PROJECT_INFO.docx
├── requirements.txt
│
├── code/
│   ├── checkpoints/
│   ├── tools/
│   │   └── seed_stats.py
│   ├── meshes/
│   ├── tests/
│   ├── cartesian_terminal_control.py
│   ├── adaptive_cartesian.py
│   └── ...
│
├── data/
│   └── episode_bank.npz
│
├── results/
│   ├── paper_figures/
│   ├── final_design_figures/
│   ├── seeds/
│   ├── ablations_v4/
│   ├── initial_design/
│   └── summary.json
│
├── paper/
│   ├── paper.docx
│   └── paper.pdf
│
└── slides/
    ├── mlnew.pptx
    └── mlnew.pdf
```

*The directory structure above summarizes the primary project components.*

---

## Installation and Setup

### Prerequisites

- Python 3.9 or later.
- Windows, Linux, or another Python-compatible environment.
- Required Python dependencies.
- Sufficient computational resources for PyBullet simulation.

### 1. Clone the Repository

```bash
git clone <YOUR_REPOSITORY_URL>
cd <YOUR_REPOSITORY_NAME>
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Navigate to the Code Directory

All execution commands should be run from inside the `code/` directory.

```bash
cd code
```

The application reads and writes supporting data and results relative to the project directory.

---

## Running the Project

### Option 1: Cartesian Terminal Control

Launch the standalone Cartesian terminal controller.

```bash
python cartesian_terminal_control.py
```

**Functionality:**
- Accepts target Cartesian coordinates (X, Y, Z) through the terminal.
- Moves the simulated manipulator toward the specified target.
- Provides a straightforward interface for testing robot movement.

### Option 2: Full Stability-Aware Control Architecture

Launch the complete adaptive control framework.

```bash
python adaptive_cartesian.py
```

**Functionality:**
- Starts the PyBullet simulation.
- Initializes the stability-aware adaptive control architecture.
- Accepts Cartesian target coordinates through the terminal.
- Executes learning-based gain prediction and stability verification.
- Applies adaptive computed-torque PID control.
- Displays live performance graphs and controller information through the dashboard.

---

## Experimental Results

The proposed architecture was evaluated across **24 simulation scenarios** using mean RMS Cartesian tracking error.

The proposed method's learned components were retrained using three independent random seeds for the reported three-seed statistics.

### 1. Tracking Performance

| Test Condition | Fixed Nominal PID | Proposed Method | Improvement |
|---|---:|---:|---:|
| Clean Sensors | 5.03 mm | 1.61 ± 0.01 mm | 68% |
| Measurement Noise | 6.99 mm | 2.39 ± 0.06 mm | 66% |
| Payload Step (0.05 → 0.25 kg) | 2.23 mm | 1.09 mm | 51% |

*Improvement percentages are calculated relative to fixed nominal PID.*

### 2. Training Consistency

The proposed method demonstrates substantially lower variation across independent training seeds compared with PPO alone.

| Test Condition | Proposed Method (SD) | PPO Alone (SD) |
|---|---:|---:|
| Clean Sensors | 0.01 mm | 0.16 mm |
| Measurement Noise | 0.06 mm | 0.66 mm |

### 3. Stability Performance

During the payload-step experiment:

- Payload increased from 0.05 kg to 0.25 kg.
- The proposed method achieved 1.09 mm RMS Cartesian tracking error.
- The minimum observed phase margin was 40°.

### 4. Important Experimental Observations

The experiments also reveal important trade-offs:

- PPO alone achieved comparable tracking accuracy under clean sensor conditions (1.59 mm).
- An offline-synthesized fixed-gain controller performed better under measurement noise (2.08 mm).
- Jerk was not reduced; the proposed method recorded values approximately 6–20% higher than fixed nominal gains.

These findings highlight that improved tracking accuracy, training consistency, and stability verification do not automatically imply improvements in every control-performance metric.

---

## Limitations and Scope

The current implementation has the following limitations:

1. **Simulation-Based Validation:** The framework has been implemented and evaluated using PyBullet simulation on the myCobot 280 Pi model.

2. **Model-Based Stability Verification:** Stability verification relies on the mathematical model and analytical checks rather than an independent physical stability certification.

3. **Experimental Seed Coverage:** Payload-step and ablation experiments use a single trained model (seed 1).

4. **Performance Trade-offs:** The proposed controller does not consistently outperform all baselines under every experimental condition.

5. **Physical Hardware Validation:** The reported results should be interpreted as simulation results and not as validated real-world hardware performance.

---

## Results and Reproducibility

The repository includes experimental results, figures, training checkpoints, and statistical summaries.

| Directory / File | Description |
|---|---|
| `results/paper_figures/` | Figures 1–9 from the initial design and Figure 10 from the final design |
| `results/final_design_figures/` | Figures 2–9 regenerated for the final architecture |
| `results/seeds/` | Per-seed experimental results and three-seed statistics |
| `results/summary.json` | Aggregated statistical results |
| `results/ablations_v4/` | Final-design ablation and payload-shift experiments |
| `results/initial_design/` | Initial-design experimental tables and training logs |
| `code/checkpoints/` | Trained model checkpoints |
| `code/tools/seed_stats.py` | Script used to calculate three-seed statistics |

### Reproducibility Notes

- The checkpoints available in `code/checkpoints/` correspond to seed 1.
- Three-seed statistics reported in the research paper are calculated using the experimental data stored in `results/seeds/`.
- The statistical calculations can be reproduced using:

```bash
python tools/seed_stats.py
```

- Initial-design results correspond to an earlier implementation described in the research paper. The repository contains the final implementation.

---

## Technologies and Methods

| Category | Technologies / Methods |
|---|---|
| Programming Language | Python |
| Simulation Environment | PyBullet |
| Robotic Manipulator | myCobot 280 Pi |
| Reinforcement Learning | PPO, REPPO |
| Experience Retrieval | k-Nearest Neighbours |
| Machine Learning | Multi-Layer Perceptron |
| Control Strategy | Computed-Torque PID |
| Stability Analysis | Pole Margin, Sensitivity, Cauchy Argument Principle |
| Frequency-Domain Analysis | Gain Margin, Phase Margin |
| Visualization | Live Performance Dashboard |

---

## Robot Model Attribution

The myCobot 280 Pi robot description and associated mesh assets are derived from the official Elephant Robotics robot description.

The relevant attribution and licensing information is provided in:

```text
code/meshes/LICENSE_elephant_robotics.txt
```

Please refer to the accompanying license before redistributing or modifying the original robot model assets.

---

## Research Documentation

The repository includes the following supporting research materials:

- `paper/` — Research paper in DOCX and PDF formats.
- `slides/` — Project presentation in PPTX and PDF formats.
- `PROJECT_INFO.docx` — Completed project information document.
- `results/` — Experimental figures, result tables, and reproducibility data.

---

## Acknowledgements

We sincerely thank our supervisor, **Prakash Marimuthu**, for his guidance and support throughout the development of this project.

We also acknowledge Elephant Robotics for providing the underlying myCobot robot description and model resources used in the simulation.

---

**Project:** Stability-Aware Learning-Based Control for Robotic Manipulators  
**Team:** Team 1  
**Institution:** Amrita Vishwa Vidyapeetham  
**Supervisor:** Prakash Marimuthu


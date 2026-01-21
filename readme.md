# Softmax Fisher Rank Dynamics

This repository provides a **minimal, fully reproducible realization** of the
Fisher–rank–spectral mechanism underlying adaptive dynamics, as introduced in the
Supplementary Information (SI-3′′) of the AD²⁺ framework.

The implementation demonstrates that **rank collapse and rank stabilization**
in discrete probability systems governed by Softmax dynamics are governed by the
same information–geometric principles as continuous Gaussian quantum states.

---

## Scientific Context

In the AD²⁺ framework, physical, biological, and artificial systems are described
as trajectories in state space constrained by **Fisher information geometry**.

Two complementary realizations are provided in the Supplementary Information:

- **Gaussian states** (continuous, operator-valued density matrices)
- **Softmax states** (discrete probability simplices)

This repository corresponds to the **Softmax realization**, and serves as an
explicit, verifiable counterpart to the Gaussian analysis in SI-3′′.10.

---

## Core Results Demonstrated

The code reproduces three universal phenomena:

1. **Rank Collapse**
   - Dissipative Softmax dynamics generically drive probability mass toward the
     simplex boundary.
   - Effective rank decreases and converges to one-hot states.

2. **Fisher Information Divergence**
   - As any probability component approaches zero,
     the Fisher metric norm diverges as \( \sim 1/p_i \).
   - This mirrors the divergence of Fisher curvature near vanishing Gaussian
     eigenvalues.

3. **Rank Stabilization**
   - Introducing Fisher-consistent regularization prevents boundary collapse.
   - Rank-stable adaptive states emerge as fixed points.

---

## Repository Structure

softmax-fisher-rank/
│
├── theory/ # Fisher geometry and rank diagnostics
├── dynamics/ # Dissipative and stabilized flows
├── experiments/ # Deterministic numerical experiments
└── run_all.py # Executes all experiments


---

## Reproducibility

- **Deterministic**: no random seeds, no stochasticity
- **scripts**: run with Python >=3.9.
- **Minimal dependencies**: NumPy only 
- **Hardware independent**: CPU execution
- **Runtime**: < 1 second per experiment

To run all experiments:

```bash
python run_all.py

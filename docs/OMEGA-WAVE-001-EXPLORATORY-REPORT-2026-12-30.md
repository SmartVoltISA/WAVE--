# Ω-WAVE-001 — coupled phase-oscillator topology and coherence (exploratory)

**Date:** 2026-12-30  
**Status:** EXPLORATORY COMPUTATIONAL RUN — NOT PREREGISTERED  
**Implementation:** `experiments/omega_wave_001.py`  
**Raw rows:** `experiments/omega_wave_001_raw.csv`  
**Aggregate:** `experiments/omega_wave_001_summary.csv`

## Question

In a network of coupled phase oscillators, how do coupling strength and interaction topology affect global phase coherence, and what happens after a phase perturbation?

## Model

This is a Kuramoto-type phase-oscillator model:

`dθ_i/dt = ω_i + K / k_i × Σ_j A_ij sin(θ_j − θ_i)`

- N = 100 oscillators.
- Mean degree = 6 for each topology.
- Topologies: ring lattice (Watts–Strogatz p=0), small-world (p=0.1), random 6-regular graph.
- Natural frequencies: independent Normal(0,1).
- Initial phases: uniform on [0, 2π).
- Coupling K ∈ {0.5, 1, 2, 3}.
- Euler integration: dt=0.05, total time=60.
- At t=30, phases of 20% of oscillators are independently randomized.
- 20 seeds per topology and K; same seed-specific frequencies and initial phases are used across topology conditions.
- Order parameter: R(t) = |N⁻¹ Σ exp(iθ_j)|.

Pre-perturbation mean is sampled over t≈25–30. Post-perturbation mean is sampled from t≈35 to 60. Late mean is the final 10 time units.

## Results

The 240 runs are preserved in the raw CSV. Aggregate means ± standard deviations are in the summary CSV.

At K=3:
- Random regular: late R = 0.8406 ± 0.0700.
- Small-world: late R = 0.4466 ± 0.1587.
- Ring: late R = 0.3503 ± 0.1059.

At K=2:
- Random regular: late R = 0.4321 ± 0.1512.
- Small-world: late R = 0.2545 ± 0.0783.
- Ring: late R = 0.2232 ± 0.0782.

Mean graph properties across the 20 seeds:
- Ring: clustering 0.6000; mean shortest-path length 8.7576; degree 6.
- Small-world: clustering 0.4453; mean shortest-path length 3.6311; degree 6.
- Random regular: clustering 0.0442; mean shortest-path length 2.7446; degree 6.

## Interpretation

Within this specific oscillator model, coupling strength and topology both strongly affect global phase coherence. At the tested higher coupling values, the random regular graphs showed higher mean coherence than the ring and small-world graphs.

This does **not** show that random topology is universally superior. The tested graphs differ in clustering and path length even though node count and degree are matched. The result is conditional on the oscillator equation, frequency distribution, numerical integration, graph families, and finite sample.

The perturbation did not produce one uniform recovery pattern: the late-minus-pre mean varies by topology and K. At K=3 it is approximately +0.0005 for random regular, +0.0395 for ring, and −0.0070 for small-world. A no-perturb control was not included, so these differences cannot be attributed solely to perturbation recovery.

## Evidence boundary

This is a phase-coherence simulation, not a Maxwell-equation simulation. It does not model electromagnetic waves, photons, radiation pressure, thermodynamics, quantum fields, matter formation, or biological life. It is a controlled mathematical analogy for testing how coupled oscillatory phases and network architecture affect collective coherence.

The run was exploratory and was not preregistered. No confirmatory p-values or universal claims are made.

## Next test

Preregister a confirmatory follow-up with:
1. a no-perturb control;
2. identical paired graph instances and initial conditions;
3. a larger seed set;
4. a finer K sweep around the coherence transition;
5. robustness checks for frequency distributions and graph size;
6. a declared primary endpoint and paired statistical plan.

Only after that should any Ω interpretation be promoted beyond a model-conditional observation.

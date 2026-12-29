# Ω-WAVE-002 — confirmatory phase-coherence and perturbation-recovery test

**Date:** 2026-12-30  
**Status:** PREREGISTERED — NOT EXECUTED  
**Predecessor:** exploratory Ω-WAVE-001

## A. Question

Do interaction topology and coupling strength affect the loss and recovery of collective phase coherence after a controlled perturbation, relative to an otherwise identical no-perturbation control?

This is a coupled-oscillator study. It is not a direct electromagnetic-wave or photon experiment.

## B. Primary hypothesis and null

**H1:** At K=3.0, the loss of final coherence caused by perturbing 20% of oscillator phases will differ between the random-regular and ring topologies under paired conditions.

**H0:** The paired perturbation-induced coherence loss is equal between the two topologies at K=3.0.

The direction of the difference is exploratory because Ω-WAVE-001 did not include a no-perturbation control.

## C. Model and operational definitions

Use the Kuramoto-type system:

`dθ_i/dt = ω_i + (K/k_i) Σ_j A_ij sin(θ_j − θ_i)`

- Order parameter: `R(t)=|N⁻¹ Σ_i exp(iθ_i)|`.
- Coherence loss: mean final-window R in the no-perturbation arm minus mean final-window R in the perturbation arm. Positive values mean the perturbation reduced coherence.
- Recovery: change in R after perturbation relative to the paired no-perturbation trajectory. Do not call a higher R alone “recovery” without this control.

## D. Frozen design

- N=100 oscillators.
- Degree=6 for every graph.
- Topologies: ring lattice (Watts–Strogatz p=0), small-world (p=0.1), random 6-regular.
- Natural frequencies: Normal(0,1), generated once per seed and reused across topology and perturbation arms.
- Initial phases: Uniform(0,2π), reused across paired arms.
- K values: 1.5, 2.0, 2.5, 3.0.
- Time step: dt=0.02.
- Total simulated time: 80.
- Perturbation time: t=40.
- Perturbation: reset the phases of exactly 20% of nodes to independent Uniform(0,2π) values.
- Confirmatory seeds: 100 deterministic seeds, 0–99.
- Paired arms: perturbation and no perturbation for every seed/topology/K.
- Use a deterministic seed derivation for perturbation randomness that is independent of graph, frequency, and initial-phase generation.
- Save per-seed and per-condition observations, including all failed or unstable runs.

## E. Numerical integrity

- Run the full primary design with dt=0.02.
- Re-run a preregistered 10-seed subset with dt=0.01.
- Flag a condition if mean final R differs by more than 0.02 between the two time steps.
- Check that R remains within [0,1], phases remain finite, and all graphs are 6-regular.
- If numerical integrity checks fail, classify the affected condition as invalid rather than silently adjusting parameters.

## F. Primary endpoint and analysis

Primary endpoint: paired difference-in-differences at K=3.0:

`D = (R_noPert − R_pert)_randomRegular − (R_noPert − R_pert)_ring`

Use the final 10 time units for each R estimate.

Report mean D, median D, standard deviation, 95% paired bootstrap confidence interval, and paired permutation-test p-value. Use a fixed bootstrap/permutation seed and 100,000 resamples/permutations. The primary comparison is one test; no multiplicity correction is needed for it.

## G. Secondary analyses

- Repeat the same contrast for K=1.5, 2.0, 2.5.
- Compare small-world with ring and random-regular.
- Report pre-perturbation R, post-perturbation trajectory, final R, and recovery relative to no-perturbation control.
- Report graph clustering and mean shortest-path length.
- Plot full R(t) traces for a fixed, declared subset of seeds.

## H. Controls

- No-perturbation arm is the principal control.
- Same graph, frequencies, initial phases, coupling and integration step across paired arms.
- No-coupling control K=0 on a fixed subset verifies that coherence is not being attributed to interaction when K=0.
- Do not tune K, graph parameters, or perturbation fraction after examining confirmatory outcomes.

## I. Decision rules

- **SUPPORTED WITHIN MODEL:** the 95% paired confidence interval for D excludes zero and the absolute mean effect is at least 0.03.
- **NOT SUPPORTED:** the interval includes zero or the mean effect is below 0.03.
- **PARTIAL SUPPORT:** the primary contrast is supported but effects vary materially across K or the small-world topology.
- **INCONCLUSIVE:** numerical integrity, pairing, or data provenance checks fail.

## J. Scope limits

A positive result supports only a topology-dependent effect in this finite Kuramoto-type model. It does not establish a universal wave principle, a theory of electromagnetic radiation, the origin of matter, or a light–matter balance law.

## K. Reproducibility package

Commit the executable runner, exact environment/dependency versions, seed schedule, raw per-seed CSV, aggregate summary, plots, test results, and execution command. Record the source commit and artifact hash. Do not publish confirmatory results until the preregistration and implementation are both committed.

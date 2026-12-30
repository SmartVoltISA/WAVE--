# Ω-LIGHT-010 — coupled Maxwell–Lorentz plus conductivity absorber audit

**Date:** 2026-12-30  
**Status:** ENERGY IDENTITY PASS FOR THE TESTED IMPLICIT-MIDPOINT 1-D MODEL; OVERALL EXPERIMENT PARTIAL

## 1. Question

Can Lorentz material damping and a spatial conductivity absorber coexist in one discrete Maxwell–Lorentz system while preserving an independently auditable energy balance?

## 2. Implemented mechanism

The state is x=(E,H,P,V). Electric boundary values are fixed to zero at both ends (PEC). The incidence/gradient matrix D maps interior electric nodes to magnetic edges. Material exists only in the central region; the conductivity absorber occupies layers near both ends.

The semidiscrete system is

- ε∞ E_dot = Dᵀ H − V_material − σE E
- H_dot = −D E − σH H
- P_dot = V
- V_dot = Δε ω₀² E_material − ω₀² P − γV

All variables are advanced with implicit midpoint:
(I−Δt A/2)xⁿ⁺¹=(I+Δt A/2)xⁿ.

The discrete stored energy is

U = Δx/2 [Σ ε∞E² + Σ H² + Σ P²/Δε + Σ V²/(Δεω₀²)].

The exact midpoint balance is

ΔU + ΔtΔx Σ[σE E_mid² + σH H_mid²
+ γ V_mid²/(Δεω₀²)] = ΔtΔx Σ J_mid E_mid.

The source-free tests have zero right-hand side. The source-work control measures the right-hand side directly.

The operator-level check verifies Q A + Aᵀ Q + 2R = 0, where Q is the positive energy matrix and R contains the three dissipative coefficients. The largest measured matrix-identity entry was 5.56×10⁻¹⁷. The minimum diagonal energy weight was 0.4, so the tested energy quadratic form is positive definite.

## 3. Execution

- Grid sizes N=128, 256, 512.
- For each grid, Δt=0.25Δx and Δt=0.125Δx.
- Fixed physical domain L=128 and total time 150.
- ε∞=1.5 and Δε=2.5 in the central material region; vacuum outside.
- Resonance f₀=0.12.
- Damped material γ=2π·0.025; separate γ=0 lossless control.
- Conductivity σmax=0.12 with cubic spatial ramp.
- Two absorber physical thicknesses: 20 and 40.
- 42 source-free cases across vacuum, material, absorber, combined, lossless, zero-field, and thicker-absorber controls.
- One additional combined source-work control at N=256, Δt=0.125.

The preregistered grid counts were retained. The preregistered layer thicknesses of 80 and 160 cells were interpreted as physical thicknesses 20 and 40 at the finest grid N=512; at coarser grids the same physical thicknesses correspond to fewer cells. This preserves the physical geometry during refinement. The interpretation is recorded as a deviation rather than silently changing the experiment.

## 4. Results

Across all 42 source-free runs:

- Maximum absolute relative global energy residual: 5.01×10⁻¹³.
- Maximum absolute one-step energy residual: 3.26×10⁻¹⁹.
- Maximum operator identity defect: 5.56×10⁻¹⁷.
- Minimum energy-matrix diagonal weight: 0.4.
- Lorentz and conductivity losses were nonnegative in every run.
- The zero-field control remained exactly zero.

The combined damped Lorentz-plus-absorber configuration closed the energy balance at every tested grid and time step. For example, at N=512 and Δt=0.03125, its relative residual was 1.14×10⁻¹⁴.

The source-work control produced:
- source work: 1.806716551869166×10⁻⁸
- Lorentz loss: 5.695496349865967×10⁻⁹
- conductivity loss: 1.2137065049467982×10⁻⁸
- final stored energy: 2.3460411935829225×10⁻¹⁰
- residual: 5.823351512373315×10⁻²²
- relative residual against source work: 3.22×10⁻¹⁴.

## 5. Decision

**PASS — discrete energy identity for the tested implicit-midpoint 1-D Maxwell–Lorentz/conductivity system.**

This is not a PASS for the original explicit leapfrog Yee/ADE solver. The material mechanism here is implicit midpoint, consistent with Ω-LIGHT-006. It is also not a validation of a full CPML, broadband reflection performance, 2-D/3-D propagation, or arbitrary dispersive media.

Ω-LIGHT-010B subsequently measured vacuum pulse reflection from the conductivity termination. The measured reflected-flux ratio was about 9.1% for physical layer thickness 20 and 0.82% for thickness 40, versus approximately 100% for the hard-PEC control. This supports the absorber mechanism in vacuum. The combined Lorentz-material plus absorber reflection/interface response has not yet been isolated, so the broader Ω-LIGHT-010 scope remains **PARTIAL**.

## 6. Next work

1. Measure the absorber's reflected pulse energy against a no-absorber/hard-boundary control, with probe placement and time windows preregistered.
2. Compare the implicit-midpoint reference's dispersion and interface scattering against the continuum Lorentz/Fresnel solution.
3. Only then derive a staggered explicit coupling that shares the field/material temporal work pairing, and compare it to this reference.

## Reproducibility

- Runner: `experiments/omega_light_010_coupled_energy_audit.py`
- Raw results: `experiments/omega_light_010_coupled_energy_audit.csv`
- Preregistration: `docs/OMEGA-LIGHT-010-PREREGISTRATION-2026-12-30.md`

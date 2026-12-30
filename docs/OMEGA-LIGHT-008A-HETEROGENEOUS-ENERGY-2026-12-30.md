# Ω-LIGHT-008A — heterogeneous periodic energy audit

**Date:** 2026-12-30  
**Status:** PASS FOR THE TESTED HETEROGENEOUS PERIODIC ENERGY IDENTITY  
**Scope:** two material regions, periodic domain, source-free evolution after initialization.

## Question
Does the Ω-LIGHT-007D symmetric split retain its energy identity when the material coefficients vary spatially and a dielectric interface is present?

## Model
A periodic 1-D staggered grid contains two equal-length regions:
- Region L: \(\epsilon_\infty=1.5\), \(\Delta\epsilon=2.5\).
- Region R: \(\epsilon_\infty=2.0\), \(\Delta\epsilon=1.2\).
- Both regions use \(f_0=0.12\); damping is either \(\gamma=0\) or \(\gamma=2\pi\cdot0.025\).

There are two material interfaces because the domain is periodic. The initial state is a smooth multi-harmonic field with nonzero material polarization and velocity. No external source is applied during evolution.

## Numerical method
The Maxwell subflow uses the exact matrix exponential of the staggered spatial operator with spatially varying \(\epsilon_\infty\). The operator is skew-adjoint in the weighted field-energy inner product. The local material subflow uses exact 3×3 matrix exponentials for each material region. The symmetric composition is A(Δt/2) → B(Δt) → A(Δt/2).

Damping loss is integrated over the exact local material subflow with 12-point Gauss–Legendre quadrature.

## Results
12 cases were evaluated: N=32,64,128; Δx=1,0.5,0.25; Δt=0.5,0.25; and both damping settings. The relative global balance residual ranges from approximately \(1.4\times10^{-16}\) to \(2.8\times10^{-15}\). All damped runs have positive cumulative damping loss. All lossless runs conserve the stated energy to floating-point precision.

See `experiments/omega_light_008a_heterogeneous_energy.csv` for the numerical rows.

## Interpretation
This demonstrates that the split energy construction extends beyond a spatially homogeneous material: the weighted Maxwell operator and local Lorentz material subflows can be composed while retaining the global energy identity in this periodic heterogeneous configuration.

## Limitations
- The domain is periodic and therefore contains two interfaces.
- No incident pulse, reflected/transmitted flux separation, open boundary, or PML is included.
- The Maxwell subflow is advanced by a dense exact matrix exponential. This is a reference construction, not yet a scalable local Yee update.
- The experiment validates energy accounting, not Fresnel scattering accuracy.

## Decision
**PASS within the stated heterogeneous periodic energy test.** Next, test pulse scattering and compare frequency-resolved reflected/transmitted energy against the Lorentz transfer-matrix reference. Do not interpret this result as an open-domain scattering validation.

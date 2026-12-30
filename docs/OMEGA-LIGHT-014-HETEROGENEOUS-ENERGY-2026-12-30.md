# Ω-LIGHT-014 — heterogeneous periodic modified-energy audit

**Date:** 2026-12-30  
**Status:** PASS limited to the modified-energy identity and positivity for the tested two-region periodic 1-D model.

## Objective

Test whether the local Maxwell shear split from Ω-LIGHT-013 extends to spatially heterogeneous ε∞ and Lorentz strength Δε.

## Correct variable-coefficient identity

Let (G=D_+) be the forward-difference matrix and (D_-=-G^T). The electric shear is
(E leftarrow E +(h/2),mathrm{diag}(ε_∞^{-1})G^T H);
the magnetic shear is (H leftarrow H-hGE).
For the symmetric Maxwell composition (M(h)=A(h/2)B(h)A(h/2)), the exact invariant is

[
U_M^{(h)}=rac{Δx}{2}left(E^Tmathrm{diag}(ε_∞)E+
H^Tleft[I-rac{h^2}{4}Gmathrm{diag}(ε_∞^{-1})G^Tight]Hight).
]

The material part adds
[
rac{Δx}{2}sum_jleft(P_j^2/Δε_j+
V_j^2/(Δε_jω_0^2)ight).
]
The Lorentz subflow decreases this energy by the independently integrated quantity
(Δxintsum_j γ V_j(t)^2/(Δε_jω_0^2),dt).

**Important correction:** in a heterogeneous medium the correction is not generally
(sum_j (D_+H)_j^2/ε_j). Its correct placement is
((G^T H)^Tmathrm{diag}(ε_∞^{-1})(G^T H)), i.e. the backward-difference field is weighted at the electric nodes. The homogeneous case hides this indexing distinction.

## Test setup

- Periodic 1-D grid, N=64, Δx=1, T=20.
- Two equal regions: (ε∞,Δε)=(1.5,2.5) and (2.0,1.2).
- Lorentz resonance frequency f0=0.12.
- Damping γ=0 and γ=2π·0.025.
- Δt=0.1, 0.05, 0.025; six runs.
- Exact local 3x3 matrix exponentials, cached per material; 24-point Gauss-Legendre quadrature for damping loss.

## Results

- Maximum absolute global relative balance residual: (6.24\times10^{-15}).
- Maximum one-step absolute balance residual: (1.46\times10^{-18}).
- Minimum eigenvalue of the modified magnetic quadratic form: 0.99833689 or higher.
- The lossless runs conserve modified energy to roundoff.
- Damped runs account for approximately 41.435% of initial modified energy as Lorentz dissipation over T=20.

The variable-coefficient correction was tested after an indexing error was found in the first diagnostic implementation: the forward-difference matrix had been assembled with the opposite shift while the electric-node weighting was retained. Correcting the matrix orientation restored the expected identity. The committed runner uses the corrected orientation.

## Limits

This is an energy-identity test, not an interface-scattering validation. The periodic domain contains two material boundaries. No open boundary, absorber, broadband reflection/transmission, multidimensional grid, or material-interface convergence study is claimed. The damping integral is evaluated numerically by 24-point Gauss-Legendre quadrature along exact local subflows.

## Reproduction

Run:
`python experiments/omega_light_014_heterogeneous_energy.py`

The runner writes the six-row CSV summary.

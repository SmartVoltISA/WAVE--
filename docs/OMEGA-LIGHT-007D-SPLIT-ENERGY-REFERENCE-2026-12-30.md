# Ω-LIGHT-007D — explicit energy-compatible split Maxwell–Lorentz scheme

**Date:** 2026-12-30  
**Status:** ENERGY IDENTITY VERIFIED FOR THE SPLIT REFERENCE; NOT A VALIDATION OF THE OLD LEAPFROG ADE SCHEME

## Purpose
Construct a time-domain scheme whose Maxwell and Lorentz material updates exchange energy consistently, instead of applying the midpoint energy formula to the incompatible explicit recurrence from Ω-LIGHT-004.

## Scheme
Split the periodic Maxwell–Lorentz system into two subflows.

**A — Maxwell subflow**
\[
\epsilon_\infty \dot E=G^T H,\qquad \dot H=-GE,\qquad \dot P=\dot V=0.
\]
The spatially staggered periodic Maxwell subflow is advanced exactly in Fourier space.

**B — local material subflow**
\[
\epsilon_\infty \dot E=-V,\quad \dot P=V,\quad
\dot V=\Delta\epsilon\,\omega_0^2 E-\omega_0^2P-\gamma V.
\]
At each electric node this 3×3 linear system is advanced by its exact matrix exponential.

The full step is the symmetric Strang composition A(Δt/2) → B(Δt) → A(Δt/2). This is explicit in the sense that no global implicit solve is required. It is **not** conventional leapfrog Yee/ADE: the Maxwell subflow is Fourier-exact on a periodic grid and the material subflow is locally exponential.

## Energy identity
Both subflows conserve
\[
U=\frac{\Delta x}{2}\sum_i\left[
\epsilon_\infty E_i^2+H_i^2+\frac{P_i^2}{\Delta\epsilon}
+\frac{V_i^2}{\Delta\epsilon\omega_0^2}\right]
\]
when γ=0. For γ>0, the material subflow obeys
\[
\frac{dU}{dt}=-\Delta x\sum_i
\frac{\gamma V_i^2}{\Delta\epsilon\omega_0^2}.
\]
Because the two exact subflows are composed symmetrically, lossless energy is conserved to floating-point error. Damping loss is integrated over the exact local material subflow using 16-point Gauss–Legendre quadrature.

## Numerical tests
N=64, Δx=1, T=100, Δt∈{0.5,0.25,0.125}, γ∈{0,2π·0.025}.

| Δt | γ | Relative global balance residual |
|---:|---:|---:|
| 0.5 | 0 | 6.49×10⁻¹⁴ |
| 0.5 | 0.1570796 | 3.95×10⁻¹⁴ |
| 0.25 | 0 | 1.14×10⁻¹³ |
| 0.25 | 0.1570796 | 6.58×10⁻¹⁴ |
| 0.125 | 0 | 1.75×10⁻¹³ |
| 0.125 | 0.1570796 | 8.59×10⁻¹⁴ |

All six balance residuals are at floating-point scale. The damped runs show positive cumulative damping loss.

## Interpretation and limitations
- The exact split construction provides an energy-compatible alternative time integrator for the periodic homogeneous Maxwell–Lorentz system.
- It does not repair or validate the Ω-LIGHT-004 leapfrog ADE recurrence; that recurrence remains a separate baseline with a demonstrated conventional-energy defect.
- The current test is periodic and homogeneous, with no source or boundary flux. It does not yet establish heterogeneous-interface accuracy, open-domain Poynting balance, or slab R/T.
- Fourier-exact Maxwell propagation is efficient for periodic uniform grids but is not directly a local finite-difference update. Boundary and heterogeneous-grid extensions require additional design.

## Decision
**PASS for the stated split-scheme periodic energy-balance test only.** No broader Maxwell solver or physical-theory claim is made.

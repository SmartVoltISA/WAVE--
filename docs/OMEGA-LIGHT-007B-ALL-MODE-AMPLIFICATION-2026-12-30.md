# Ω-LIGHT-007B — all-mode amplification audit

**Date:** 2026-12-30  
**Status:** LIMITED STABILITY SUPPORT; ENERGY IDENTITY NOT ESTABLISHED

## Question
Does the explicit Yee/Lorentz-ADE recurrence from Ω-LIGHT-004 have a growing Fourier eigenmode in the periodic homogeneous configurations tested?

## Method
The recurrence is represented for each discrete Fourier mode by a 4×4 amplification matrix acting on
\([E^n,H^{n-1/2},P^n,P^{n-1}]\), with \(D^n=\epsilon_\infty E^n+P^n\).
All unique modes \(m=0,\ldots,N/2\) were evaluated for each grid and damping value. The spectral radius is the maximum modulus of the four eigenvalues.

Fixed parameters: \(\epsilon_\infty=1.5\), \(\Delta\epsilon=2.5\), \(f_0=0.12\), Courant \(S=0.25\), grids \((N,\Delta x)=(32,2),(64,1),(128,0.5)\), and \(\gamma\in\{0,2\pi\cdot0.025\}\).

## Results

| N | Δx | γ | Modes checked | Maximum spectral radius | Minimum spectral radius |
|---:|---:|---:|---:|---:|---:|
| 32 | 2.0 | 0 | 17 | 1.000000000000002 | 1.000000000000000 |
| 32 | 2.0 | 0.1570796 | 17 | 1.000000000000000 | 0.989649823996820 |
| 64 | 1.0 | 0 | 33 | 1.000000000000002 | 1.000000000000000 |
| 64 | 1.0 | 0.1570796 | 33 | 1.000000000000000 | 0.990420052922749 |
| 128 | 0.5 | 0 | 65 | 1.000000000000002 | 1.000000000000000 |
| 128 | 0.5 | 0.1570796 | 65 | 1.000000000000000 | 0.995208288582862 |

No eigenvalue modulus exceeded 1 by more than numerical roundoff in these 230 mode/configuration evaluations.

## Interpretation and limitations
- This extends the previous single-mode check to every unique Fourier mode on the three tested periodic grids.
- The result supports bounded linear modal amplification for these exact parameters and recurrence.
- It does **not** derive a local, scheme-consistent discrete energy functional. Unit-modulus eigenvalues alone do not prove a physically meaningful energy identity; possible non-normal transient behavior and defective eigenvalues require separate checks.
- It does not validate heterogeneous material interfaces, open boundaries, source work, Poynting flux, or slab R/T.
- The damped zero mode has a unit eigenvalue because the spatially uniform electromagnetic displacement mode is not damped by the Lorentz oscillator; this is expected for this coupled update and is not evidence of material damping failure.

## Decision
**Ω-LIGHT-007 remains INCOMPLETE.** The all-mode amplification diagnostic passes its narrow criterion, but the preregistered energy criterion has not been evaluated. No global energy-conservation or dissipation claim is made.

## Next step
Derive a positive-definite quadratic invariant for the lossless amplification matrix, determine whether it can be expressed as a local real-space energy with finite-difference cross terms, and derive the corresponding dissipative inequality for \(\gamma>0\). If no such common local functional exists, document that as a limitation of the explicit recurrence rather than forcing the midpoint energy formula onto it.

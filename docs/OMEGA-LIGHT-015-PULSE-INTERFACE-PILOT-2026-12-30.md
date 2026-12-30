# Ω-LIGHT-015 — exploratory pulse/interface scattering pilot

**Date:** 2026-12-30  
**Status:** PARTIAL SUPPORT. The discrete modified-energy balance closes in the tested periodic pulse runs, but the carrier-window Fresnel estimator is not yet accurate/robust enough for an interface-scattering PASS.

## Question

Does the local heterogeneous Maxwell–Lorentz split from Ω-LIGHT-014 reproduce the reflection and transmission of a pulse incident on a vacuum-to-Lorentz interface?

## Setup

- 1-D periodic grid, length 512; interface at x=256.
- Left: vacuum (ε∞=1, Δε=0). Right: Lorentz medium (ε∞=1.5, Δε=2.5).
- Lorentz resonance f0=0.12; carrier f=0.06; Gaussian envelope width 18.
- Probe positions x=220 (incident/reflected) and x=260 (transmitted).
- dx = 1, 0.5, 0.25; dt=0.1 dx.
- γ=0 and γ=2π·0.005.
- Initial H is constructed from the right-going eigenvector of the actual local Maxwell shear composition in vacuum.
- Lorentz damping is independently integrated along the exact local material flow using 12-point Gauss–Legendre quadrature.
- Fresnel reference uses ε(ω)=ε∞+Δε ω0²/(ω0²−ω²−iγω), n=sqrt(ε), R=|r|², T=Re(n)|t|² for unit incident index. The transmitted probe is de-embedded over the four-unit probe-interface distance using the continuum attenuation factor.

## Results

The global modified-energy residual is between 1.23×10⁻¹⁴ and 1.69×10⁻¹³ in magnitude across six cases. The maximum one-step residual is approximately 5.33×10⁻¹⁵. The damping integral is positive in the lossy cases.

At the finest tested grid (dx=0.25):
- Lossless: R=0.15003 vs Fresnel 0.14040; T=0.85099 vs 0.85960.
- Damped: R=0.15015 vs Fresnel 0.14037; de-embedded T=0.84673 vs 0.85963.
- R+T estimates are 1.00102 (lossless) and 0.99688 (damped).

The reflection absolute error decreases from about 0.0327 to 0.0096 under the three-grid refinement. Transmission errors are not uniformly monotone: the damped finest-grid error is about 0.0129. The coarsest-grid R+T estimate exceeds unity, showing that the finite-window carrier estimator has material bias at coarse resolution.

## Interpretation

1. Ω-LIGHT-014's heterogeneous modified-energy identity remains numerically closed during pulse propagation and damping in this tested configuration.
2. The pilot shows the expected qualitative reflection/transmission and refinement trend for R, but does not establish accurate Fresnel coefficients.
3. The finite-window carrier projection, pulse bandwidth, probe de-embedding, and discrete interface impedance are not yet independently controlled. In particular, the R+T estimate is not an independent physical energy closure; it is a sum of two carrier-window estimators.
4. The periodic domain contains a second interface at the wrap boundary. The recorded time window is selected to precede a return from that interface, but a larger-domain control is still required.
5. This is a pulse pilot, not a broadband validation, a full open-boundary test, or a CPML result.

## Decision

**PARTIAL SUPPORT — no scattering PASS.** The energy accounting passes for these runs. The Fresnel comparison remains provisional and requires a better estimator before any accuracy claim.

## Next confirmatory work (Ω-LIGHT-015B)

- preregister a larger-domain and vacuum propagation control;
- compare directional Poynting-flux windows with complex-frequency demodulation;
- vary carrier frequency and pulse width independently;
- compute a discrete interface reference for the exact split scheme, alongside continuum Fresnel;
- require grid convergence of both R and T and report the full uncertainty/bias budget.

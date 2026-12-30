# Ω-LIGHT-013 — local spatial Maxwell split with exact Lorentz flow

**Date:** 2026-12-30  
**Status:** PASS limited to the modified-energy identity and all-mode linear amplification checks in the tested periodic, homogeneous 1-D model.

## Objective

Replace Ω-LIGHT-012's Fourier-exact Maxwell subflow with local spatial operations while avoiding a global implicit solve.

## Local construction

On a periodic staggered grid let (D_+H_j=(H_{j+1}-H_j)/\Delta x) and (D_-H_j=(H_j-H_{j-1})/\Delta x). They satisfy (D_-=-D_+^T). The Maxwell equations are
\[
\dot E=-D_-H/\varepsilon_\infty,\qquad \dot H=-D_+E.
\]
Split into two shear flows: A updates E with H fixed; B updates H with E fixed. The symmetric local Maxwell substep is
\[
M(h)=e^{hA/2}e^{hB}e^{hA/2}.
\]
The full step is
\[
S(\Delta t)=M(\Delta t/2)e^{\Delta t L}M(\Delta t/2),
\]
where the local Lorentz material flow (e^{\Delta t L}) advances (E,P,V) through a 3×3 matrix exponential. The Maxwell shears use nearest-neighbor differences only. No FFT or global linear solve is used.

## Modified energy

For the Maxwell shear composition M(h), the exact quadratic invariant is
\[
U_M^{(h)}=\frac{\Delta x}{2}\left[\varepsilon_\infty\sum E_j^2+\sum H_j^2-
\frac{h^2}{4\varepsilon_\infty}\sum(D_+H_j)^2\right].
\]
The Lorentz material energy is
\[
U_L=\frac{\Delta x}{2}\sum\left[\varepsilon_\infty E_j^2+
\frac{P_j^2}{\Delta\varepsilon}+\frac{V_j^2}{\Delta\varepsilon\omega_0^2}\right],
\]
with loss rate (-\Delta x\sum\gamma V_j^2/(\Delta\varepsilon\omega_0^2)). Since the material subflow leaves H unchanged and the Maxwell subflow leaves P,V unchanged, the combined modified energy is
\[
U_{mod}^{(h)}=\frac{\Delta x}{2}\sum\left[\varepsilon_\infty E_j^2+
\frac{P_j^2}{\Delta\varepsilon}+\frac{V_j^2}{\Delta\varepsilon\omega_0^2}
+H_j^2-\frac{h^2}{4\varepsilon_\infty}(D_+H_j)^2\right],\quad h=\Delta t/2,
\]
and satisfies (U_{mod,n+1}^{(h)}-U_{mod,n}^{(h)}=-\int_{t_n}^{t_{n+1}}\Delta x\sum\gamma V_j(t)^2/(\Delta\varepsilon\omega_0^2)dt).
The damping integral is independently evaluated along the exact local material flow using 8-point Gauss–Legendre quadrature.

For the periodic grid, σmax(D+) = 2/Δx. Positivity requires
\[
1-\frac{h^2}{4\varepsilon_\infty}\frac{4}{\Delta x^2}>0
\quad\Longleftrightarrow\quad h<\Delta x\sqrt{\varepsilon_\infty}.
\]
Here h=dt/2. All tested cases satisfy this condition.

## Numerical test

N=64, dx=1, ε∞=1.5, Δε=2.5, f0=0.12, T=100; dt={0.1,0.05,0.025}; γ={0,2π·0.025}.

- Maximum absolute global relative modified-energy residual: 2.85×10⁻¹⁴.
- Maximum absolute one-step residual: 9.47×10⁻¹⁹.
- All six modified-energy positivity checks passed; minimum magnetic weight 0.99833–0.99990.
- All 33 unique Fourier modes were checked for each of six configurations (198 mode/configuration checks); no eigenvalue modulus exceeded 1+10⁻¹⁰.
- Damped runs dissipated approximately 59.725% of initial modified energy.

## Decision and limits

The local spatial construction passes the derived modified-energy identity and all-mode amplification checks in this tested periodic homogeneous 1-D setting. It is not yet validated for heterogeneous coefficients, open boundaries, PML/CPML, broadband scattering, multidimensional grids, or nonlinear media.

Next: introduce heterogeneous ε∞ and Δε with a compatible staggered interface; derive the variable-coefficient modified energy before coding; then add and independently validate an open-boundary absorber and compare scattering against Ω-LIGHT-011/012.

## Reproducibility

The runner generated the six-row CSV and computes 33-mode amplification diagnostics per configuration.

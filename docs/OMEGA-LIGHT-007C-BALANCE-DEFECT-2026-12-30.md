# Ω-LIGHT-007C — exact discrete balance-defect derivation

**Date:** 2026-12-30  
**Status:** DERIVATION VERIFIED; EXPLICIT SCHEME DOES NOT SATISFY THE CANDIDATE ENERGY BALANCE

## Purpose
Derive the exact one-step energy balance of the explicit Lorentz Yee/ADE recurrence from Ω-LIGHT-004, rather than importing the midpoint identity from Ω-LIGHT-006.

## Scheme and candidate energy
Periodic grid, no external source. Let (D^n=\epsilon_\infty E^n+P^n). The field update is
\[
D^{n+1}-D^n=\Delta t\,G^T H^{n+1/2},\qquad
H^{n+3/2}-H^{n+1/2}=-\Delta t\,G E^{n+1}.
\]
The centered ADE recurrence is
\[
\frac{P^{n+1}-2P^n+P^{n-1}}{\Delta t^2}
+\gamma\frac{P^{n+1}-P^{n-1}}{2\Delta t}
+\omega_0^2P^n
=\Delta\epsilon\,\omega_0^2E^n.
\]

The natural leapfrog field energy is
\[
U_F^n=\frac{\Delta x}{2}\left(\epsilon_\infty\|E^n\|^2+
\langle H^{n+1/2},H^{n-1/2}\rangle\right).
\]
The centered oscillator identity gives
\[
U_P^{n+1/2}=\frac{\Delta x}{2}\sum_i\left[
\frac{(P_i^{n+1}-P_i^n)^2}{\Delta t^2\Delta\epsilon\omega_0^2}
+\frac{P_i^{n+1}P_i^n}{\Delta\epsilon}\right],
\]
with damping loss
\[
L^n=\Delta t\Delta x\sum_i
\frac{\gamma}{\Delta\epsilon\omega_0^2}
\left(\frac{P_i^{n+1}-P_i^{n-1}}{2\Delta t}\right)^2.
\]

## Derived exact balance defect
Combining the field and oscillator identities yields
\[
\boxed{\Delta(U_F+U_P)+L^n
=\Delta x\sum_i\left[
-\frac{E_i^{n+1}+E_i^n}{2}(P_i^{n+1}-P_i^n)
+\frac{E_i^n}{2}(P_i^{n+1}-P_i^{n-1})
\right].}
\]
This is the exact residual for the candidate staggered energy above. It is not identically zero for the explicit Ω-LIGHT-004 coupling because the field update exchanges polarization work at the electric midpoint, while the ADE recurrence is driven by (E^n) and its oscillator identity uses the centered polarization increment.

Equivalently, the defect is
\[
\Delta x\sum_i\left[
-\frac{E_i^{n+1}}2(P_i^{n+1}-P_i^n)
+\frac{E_i^n}2(P_i^n-P_i^{n-1})
\right].
\]

## Numerical identity check
Two periodic runs, (N=64,\Delta x=1,\Delta t=0.25), 400 steps:

| γ | Relative global residual | Max per-step difference between measured residual and derived defect |
|---:|---:|---:|
| 0 | +1.68954×10⁻³ | 1.11×10⁻¹⁸ |
| 0.1570796 | −8.20854×10⁻⁴ | 2.43×10⁻¹⁸ |

The algebraic defect formula matches the directly measured step residual to floating-point precision. The lossless candidate energy drifts by about 0.169% over this finite run. In the damped case, the candidate energy plus integrated damping differs from its initial value by about −0.0821%.

## Interpretation
- This is not a proof that no modified positive-definite invariant exists. It establishes that the natural staggered field energy plus the centered Lorentz oscillator energy does not close for the current explicit coupling.
- The residual is a coupling-time-level mismatch, not random numerical noise.
- Ω-LIGHT-007 cannot pass its energy criterion with this candidate energy.
- The all-mode spectral-radius result from Ω-LIGHT-007B remains a separate limited stability finding.

## Next step
Construct a genuinely energy-compatible explicit/staggered ADE coupling whose polarization work uses the same temporal pairing as the field update, then derive its discrete energy identity before testing. Compare its dispersion and stability against Ω-LIGHT-006 midpoint reference. Do not patch the residual by relabeling it as damping or by importing the midpoint energy formula.

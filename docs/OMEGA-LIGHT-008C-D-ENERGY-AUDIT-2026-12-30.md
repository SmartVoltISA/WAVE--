# Ω-LIGHT-008C-D — open-domain discrete energy audit

**Date:** 2026-12-30  
**Status:** PARTIAL SUPPORT — GLOBAL ENERGY ACCOUNTING WITHIN 0.33% OF SOURCE WORK; NONZERO COUPLING DEFECT AND SMALL UNEXPLAINED REMAINDER REMAIN

## Objective
Audit source work, stored field/oscillator energy, Lorentz damping, and sponge absorption in the open-domain Lorentz ADE interface solver. This is a separate energy-accounting test; it does not infer energy balance from R+T.

## Discrete model and accounting
The audit uses a 1-D staggered Yee field update and centered Lorentz ADE:
`P^{n+1}=aP^n+bP^{n-1}+cE^n`.
Materials: left ε∞=1.5, Δε=2.5; right ε∞=2.0, Δε=1.2; resonance f0=0.12; source carrier f=0.04; damping γ=0 and γ=0.01.

The tested candidate stored energy is the natural staggered field-plus-oscillator energy:
`U = dx/2 Σ[ε∞ E² + H(n+1/2)H(n−1/2) + (P(n)−P(n−1))²/(dt² Δε ω0²) + P(n)P(n−1)/Δε]`.

Lorentz loss is accumulated from the centered oscillator identity:
`L_Lorentz = dt dx Σ γ/(Δε ω0²) [(P(n+1)−P(n−1))/(2dt)]²`.

Source work is accumulated as `dx dt J(E(n)+E(n+1))/2`. Sponge loss is the measured decrease of this candidate discrete energy under the explicitly applied symmetric damping map. End electric nodes are fixed to zero; outgoing pulse energy is absorbed inside the sponge rather than counted as boundary flux.

Global residual:
`R = U_final + L_Lorentz + L_sponge − U_initial − W_source`.

The known centered-ADE coupling defect derived in Ω-LIGHT-007C is accumulated separately; it is not silently relabeled as physical dissipation.

## Results

| γ | Δx | Δt | Source work | Lorentz loss | Sponge loss | Residual / source work |
|---:|---:|---:|---:|---:|---:|---:|
| 0 | 1.0 | 0.25 | 0.00525359 | 0 | 0.00523352 | −0.3213% |
| 0.01 | 1.0 | 0.25 | 0.00525363 | 0.00282025 | 0.00242519 | −0.1557% |
| 0 | 0.5 | 0.125 | 0.00127906 | 0 | 0.00127661 | −0.1513% |
| 0.01 | 0.5 | 0.125 | 0.00127907 | 0.00067698 | 0.00060114 | −0.0742% |

The source-work magnitude changes with Δx because the current source is a point-grid injection with fixed current-density amplitude; closure comparisons are normalized by each run's own source work.

Grid refinement from (Δx,Δt)=(1,0.25) to (0.5,0.125) reduces the absolute relative global residual:
- lossless: 0.3213% → 0.1513%;
- damped: 0.1557% → 0.0742%.

## Defect and unresolved remainder
Accumulated known coupling defect:
- γ=0, coarse: −7.9474×10⁻⁶;
- γ=0.01, coarse: −4.0936×10⁻⁶;
- γ=0, refined: −8.2694×10⁻⁷;
- γ=0.01, refined: −4.3399×10⁻⁷.

The global residual is not identical to this defect. Residual-minus-defect ranges from −8.93×10⁻⁶ to −5.15×10⁻⁷. Maximum per-step difference between measured step balance and derived defect is below 8.0×10⁻⁹. The cumulative remainder is retained as unresolved and is not assigned to material or sponge loss without further derivation.

## Decision
**PARTIAL SUPPORT.** Source + stored energy + Lorentz damping + sponge accounting closes to within 0.33% of source work in all four tested configurations, and the relative residual decreases under simultaneous grid/time refinement. This is a useful numerical energy-accounting result, but not an exact conservation proof.

The candidate ADE coupling defect is nonzero, consistent with Ω-LIGHT-007C. The remaining residual-minus-defect term also requires isolation. Therefore the explicit centered ADE scheme does not receive an exact energy-balance PASS.

## Next work
1. Derive source and sponge contributions at the operator level, including boundary-node terms.
2. Isolate the residual-minus-defect remainder with source-only, sponge-only, and material-only controls.
3. Construct an energy-compatible ADE coupling using a consistent temporal pairing, then repeat the open-domain audit.
4. Only after this should broadband R(f), T(f), and A(f) be treated as fully validated.

# Ω-LIGHT-005 — preregistration: conditioned lossless Lorentz control and discrete energy audit

**Date:** 2026-12-30  
**Status:** PREREGISTERED — NOT EXECUTED

## Objective
Resolve the two outstanding Ω-LIGHT-004 issues: poorly conditioned lossless spectral estimates and missing independent global energy accounting.

## Part A — spectral conditioning
- Use separate narrowband source runs centred at each target frequency, or a broadband source with a documented spectral floor.
- Target frequencies must exclude the exact ideal undamped resonance f₀=0.12 unless a limiting procedure is explicitly defined before execution.
- Require incident directional Fourier amplitude |E_inc(f)| ≥ 1% of its maximum across the accepted band.
- Use identical source, geometry, probes and time windows in vacuum and material runs.
- Increase the post-pulse observation window until spectral estimates change by <1% under further extension.
- Compare R and T to transfer-matrix references only at accepted frequencies.
- Preserve rejected points and reason for rejection.

## Part B — independent energy accounting
Use the continuous Lorentz energy identity as a derivation target:
u_EM = 1/2 ε∞ E² + 1/2 H²
u_osc = (Pdot² + ω₀²P²)/(2 Δε ω₀²)
q_loss = γ Pdot²/(Δε ω₀²)
and
∂t(u_EM + u_osc) + ∂x(EH) = -q_loss + source_work.
Derive the discrete counterpart for the actual Yee/ADE time staggering; do not assume the continuous identity is exactly conserved by the discrete scheme.

Track:
- source work,
- net outgoing Poynting flux,
- electromagnetic stored energy,
- oscillator stored energy,
- cumulative Lorentz damping loss,
- global residual.

## Controls
1. Vacuum propagation.
2. Lossless Lorentz oscillator (γ=0), at frequencies with valid incident amplitude and away from the singular exact resonance.
3. Damped Lorentz oscillator (γ>0).
4. Grid refinement Δx = 0.5, 0.25, 0.125.
5. Extended observation window and domain-size control.

## Acceptance criteria
- Accepted spectral points: |E_inc(f)| ≥ 1% of max incident amplitude.
- Spectral R/T absolute error ≤0.03 on finest grid.
- Further time-window extension changes R/T by <1%.
- Lossless material damping loss is zero within numerical precision.
- Damped cumulative material loss is nonnegative.
- Independent global energy residual ≤0.03 of injected energy after source, boundary flux and stored energy are included.
- Refinement must reduce principal error or the non-monotone behavior must be explained.

## Decision
PASS only if spectral and independent energy criteria both pass. PARTIAL SUPPORT if one class passes and the other remains unresolved. NOT SUPPORTED if passive-loss or convergence checks fail. INCONCLUSIVE if the run is invalid.

## Scope
This validates only the tested 1-D Lorentz ADE-FDTD configuration. It does not establish a universal Ω law or validate arbitrary real materials.

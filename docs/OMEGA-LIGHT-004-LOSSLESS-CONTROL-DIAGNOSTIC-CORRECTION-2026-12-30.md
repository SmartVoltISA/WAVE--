# Ω-LIGHT-004 — lossless-control diagnostic correction

**Date:** 2026-12-30  
**Status:** DIAGNOSTIC CORRECTION — NO PASS CLAIM

## Why the previous lossless run was marked invalid
The earlier note described the lossless run as unstable near resonance. Re-running the exact committed recurrence shows that the electric field remains bounded for the tested duration:
- Δx=0.5: max |E| ≈ 3.819
- Δx=0.25: max |E| ≈ 3.670
- Δx=0.125: max |E| ≈ 3.617

Therefore, the available evidence does **not** support calling the time-domain solver unstable in these runs.

## Actual problems identified
1. The analytic Lorentz permittivity is singular at exactly f=f₀ when γ=0. The expression has a zero denominator. The transfer-matrix reference at f=0.12 cannot be evaluated as an ordinary finite number in the ideal undamped model. This is a reference singularity, not proof of solver instability.
2. At f=0.08 and f=0.16, the vacuum-reference directional Fourier amplitudes are only about 1.6×10⁻⁴, while at f=0.10 and 0.14 they are about 2.13. Dividing by the near-zero spectral amplitudes makes R/T estimates ill-conditioned and produces enormous, meaningless ratios.
3. At f=0.10 and 0.14, the lossless spectral estimates are finite but do not meet the preregistered error threshold. The current source pulse is too narrowband to support a broad spectral sweep, and the undamped oscillator retains energy for a long time.

## Corrected interpretation
- The committed ADE recurrence is bounded for the tested lossless runs.
- The lossless control is **not passed**.
- The exact-resonance analytic reference is singular for γ=0.
- Off-resonance points with inadequate incident spectral amplitude must be rejected by a preregistered signal-to-noise / minimum-amplitude criterion, not interpreted as physical coefficients.
- No independent global energy balance has yet been demonstrated.

## Required next changes
Before another confirmatory run:
1. Replace the narrowband source with a preregistered broadband pulse or use separate narrowband runs per frequency.
2. Exclude the exact undamped resonance from finite-permittivity Fresnel comparisons, or define a physically justified nonzero damping limit.
3. Define a minimum incident spectral amplitude and a spectral window before running.
4. Derive and test a discrete energy identity for the exact Yee/ADE staggering, including source work, boundary flux, field energy, oscillator storage and damping.
5. Keep the original preregistration and this deviation visible. Do not retroactively relabel the failed lossless control as passed.

**Decision:** Ω-LIGHT-004 remains PARTIAL SUPPORT. This correction replaces the inaccurate word “unstable” with the more precise diagnosis above.

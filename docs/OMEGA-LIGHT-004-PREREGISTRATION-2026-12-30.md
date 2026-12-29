# Ω-LIGHT-004 — preregistration: time-domain Lorentz ADE-FDTD validation

**Date:** 2026-12-30  
**Status:** PREREGISTERED BEFORE IMPLEMENTATION

## Question
Can a 1-D Yee FDTD solver coupled to a Lorentz auxiliary differential equation reproduce the frequency-domain transfer-matrix response of a dispersive dielectric slab, while independently accounting for field and material energy?

## Hypothesis
With grid and time-step refinement, the time-domain spectral estimates of R and T converge toward the transfer-matrix baseline. In the lossless control, net absorption tends to zero. In the damped case, dissipated energy is nonnegative and the total energy balance closes within a declared numerical tolerance.

## Fixed material model
ε(ω)=ε∞+Δεω₀²/(ω₀²−ω²−iγω), with ε∞=1.5, Δε=2.5, f₀=0.12, γ/(2π)=0.025. A second control sets γ=0. Vacuum outside the slab. Normal incidence, μr=1.

## Design
- Implement Lorentz polarization P using a centered ADE recurrence coupled to the Yee E/H update.
- Use Δx = 1, 0.5, 0.25 and Courant S = 0.5, 0.25.
- Use the same source waveform and geometry for vacuum and material runs.
- Estimate directional spectral flux from time-centred E/H traces and compare with the transfer-matrix response at matched frequencies.
- Include lossless and damped cases, and at least two slab thicknesses.
- Test domain-size sensitivity and absorbing-boundary sensitivity.
- Preserve full raw traces and the exact executable source.

## Independent energy accounting
Track electromagnetic field energy, Lorentz oscillator stored energy, cumulative damping loss and boundary/source flux. Do not define absorption solely as 1−R−T and then present closure as an independent test.

## Acceptance criteria
- Finest-grid spectral R and T absolute errors ≤0.03 against transfer matrix at selected frequencies with adequate source spectral amplitude.
- Lossless control: integrated dissipative loss is zero within numerical precision; measured A ≤0.01.
- Damped case: cumulative material loss is nonnegative.
- Independent global energy residual ≤0.03 of injected energy after accounting for source work, outgoing flux and stored material/field energy.
- Refinement should reduce the principal spectral error; non-monotone cases must be retained and explained.

## Controls
Vacuum; γ=0 lossless Lorentz material; damped Lorentz material; two slab thicknesses; domain-size and grid-refinement controls.

## Decision
SUPPORTED WITHIN MODEL only if the spectral comparison and independent energy accounting pass. PARTIAL SUPPORT if spectral response passes but energy accounting is unresolved. NOT SUPPORTED if the solver fails transfer-matrix comparison or violates passive-loss behavior. INCONCLUSIVE if unstable or invalid runs prevent comparison.

## Scope
Passing validates only the specified 1-D Lorentz ADE-FDTD implementation. It does not establish a universal Ω mechanism or validate arbitrary real materials.

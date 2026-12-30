# Ω-LIGHT-015B — vacuum propagation and domain-size controls

**Date:** 2026-12-30  
**Status:** PARTIAL SUPPORT for the vacuum control only. This does not complete the confirmatory interface-scattering test.

## Question

How large is the backward-going characteristic measured by the Ω-LIGHT-015 pulse estimator in a homogeneous vacuum, and does doubling the periodic domain alter it during the fixed observation window?

## Preregistered context

This is one control specified by Ω-LIGHT-015B. The interface cases, carrier-frequency sweep, pulse-width sweep, directional Poynting-flux comparison, and discrete-interface reference remain outstanding.

## Method

- Vacuum everywhere: ε=1, no Lorentz oscillator, no damping.
- Gaussian carrier: f=0.06, envelope width 18, initial center x=80.
- Probe x=220; observation ends at t=300.
- Domain lengths 512 and 1024.
- dx=1, 0.5, 0.25; dt=0.1 dx.
- The initial magnetic field is constructed from the right-going eigenbranch of the actual discrete Maxwell shear split.
- Propagation uses only local nearest-neighbour Maxwell shear updates.
- At the probe, characteristic estimates are formed as F+=(E+H)/2 and F−=(E−H)/2. The incident forward amplitude is measured over t∈[100,180], and late backward residual over t∈[180,280], using the same Gaussian carrier projection.

## Results

The late backward-characteristic power ratios are:

| Domain | dx=1 | dx=0.5 | dx=0.25 |
|---|---:|---:|---:|
| L=512 | 1.2221×10⁻⁴ | 2.7751×10⁻⁵ | 1.5591×10⁻⁵ |
| L=1024 | 1.2221×10⁻⁴ | 2.7751×10⁻⁵ | 1.5591×10⁻⁵ |

All six controls are below the preregistered 0.001 spurious-reflection threshold. Doubling the domain changes the estimates by less than numerical roundoff at the displayed precision.

## Interpretation

1. The homogeneous vacuum control does not show a significant false reflected component under the chosen estimator and observation window.
2. The estimator's baseline decreases with grid refinement.
3. Domain doubling has no measurable effect because the observation window ends before a periodic wrap-around return can reach the probe.
4. This control does not establish the accuracy of the interface R/T estimates. It only bounds spurious backward content in homogeneous vacuum for the tested pulse, probe, grids, and time window.
5. The carrier-projection metric is not a directional Poynting-flux integral. The independent flux comparison required by Ω-LIGHT-015B is still outstanding.

## Decision

**VACUUM CONTROL PASS — limited to the six tested cases and the specified estimator.**

**Overall Ω-LIGHT-015B: INCOMPLETE.** Continue with the interface-specific directional-flux and complex-demodulation comparison, then vary carrier frequency and pulse width and construct the exact discrete-interface reference.

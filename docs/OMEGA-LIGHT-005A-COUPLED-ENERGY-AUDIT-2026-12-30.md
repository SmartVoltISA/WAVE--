# Ω-LIGHT-005A — coupled Maxwell–Lorentz midpoint energy audit

**Date:** 2026-12-30  
**Status:** PASS FOR THE IMPLICIT-MIDPOINT PERIODIC REFERENCE SYSTEM; NOT YET A YEE/ADE VALIDATION.

## Purpose
Test the complete energy exchange between electromagnetic fields and a Lorentz polarization oscillator, including damping, in a coupled system. This is an independent reference implementation to establish the continuous/discrete energy structure before modifying the Yee leapfrog solver.

## Model
Periodic 1-D domain; collocated central spatial derivative with a skew-symmetric matrix. State y=[E,H,P,V], V=Pdot:
- ε∞ E_t = −D_x H − V
- H_t = −D_x E
- P_t = V
- V_t = Δε ω₀² E − ω₀²P − γV

Parameters: ε∞=1.5, Δε=2.5, f₀=0.12. Damping cases γ=0 and γ=2π·0.025. Initial field is a deterministic sum of two periodic sine modes; P=V=H=0. No source and no boundary flux. Implicit midpoint time integration is used.

## Energy identity
For the periodic skew-symmetric spatial derivative, the continuous energy is
U = ∫[½ε∞E² + ½H² + (V²+ω₀²P²)/(2Δεω₀²)]dx.
The balance is
dU/dt = −∫γV²/(Δεω₀²)dx.
Implicit midpoint gives the discrete identity
Uⁿ⁺¹−Uⁿ = −Δt∫γ(Vⁿ⁺½)²/(Δεω₀²)dx
up to floating-point linear-solve roundoff.

## Results
Six cases were run: three paired spatial/time resolutions and two damping values. Across all cases, the relative global residual |U_final + loss − U_initial|/U_initial was between approximately 1.3×10⁻¹⁴ and 6.9×10⁻¹⁴. Maximum per-step residuals were around 10⁻¹⁸. For γ=0, cumulative damping loss was exactly zero to reported precision and total energy remained constant. For γ>0, the decrease in stored energy matched cumulative damping loss.

## Interpretation
The coupled Maxwell–Lorentz equations admit a consistent energy balance, and this implicit-midpoint periodic reference implementation satisfies it to floating-point precision. This confirms the energy accounting structure for the coupled reference system.

## Important limitation
This is **not** the existing Yee leapfrog/ADE implementation. The temporal and spatial discretizations differ: implicit midpoint with collocated central differences is used here, and the domain is periodic. Therefore these results do not close the Ω-LIGHT-004 Yee/ADE energy-balance requirement. The next task is to derive the exact discrete invariant for the actual staggered Yee/ADE update, including its time staggering and source/boundary terms.

## Decision
PASS for the stated periodic implicit-midpoint reference system only. No claim is made that the Yee/ADE solver has passed independent global energy accounting.

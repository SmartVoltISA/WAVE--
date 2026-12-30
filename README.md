# WAVE--

## RU
Исследование волн как процессов распространения изменений состояния, энергии и информации. Рассматриваются скорость, частота, длина волны, среда, границы распространения и измеряемые эффекты.

## EN
Research of waves as processes that propagate changes in state, energy and information. Focus: speed, frequency, wavelength, medium, propagation limits and measurable effects.

## 中文
研究波作为状态、能量和信息变化的传播过程。重点研究速度、频率、波长、介质、传播边界和可测效应。

## Foundation
SYSTEM-FOUNDATION → WAVE-- → disturbance → propagation → observation → verification

## Experiments
- [Ω-WAVE-001 exploratory report](docs/OMEGA-WAVE-001-EXPLORATORY-REPORT-2026-12-30.md)
- [Ω-WAVE-001 implementation](experiments/omega_wave_001.py)
- [Ω-WAVE-001 raw observations](experiments/omega_wave_001_raw.csv)
- [Ω-WAVE-001 aggregate summary](experiments/omega_wave_001_summary.csv)
- [Ω-WAVE-002 preregistration](docs/OMEGA-WAVE-002-PREREGISTRATION-2026-12-30.md)

Ω-WAVE-001 is a Kuramoto-type phase-oscillator network experiment, not a Maxwell-equation simulation. It is exploratory and must not be interpreted as direct evidence about electromagnetic radiation or matter formation.

## Ω-LIGHT
- [Ω-LIGHT-001 exploratory 1-D Maxwell/Yee dielectric-slab report](docs/OMEGA-LIGHT-001-EXPLORATORY-REPORT-2026-12-30.md)
- [Ω-LIGHT-001 runner](experiments/omega_light_001.py)
- [Ω-LIGHT-001 probe diagnostics](experiments/omega_light_001_summary.csv)

Ω-LIGHT-001 is an exploratory numerical test. Its E² probe ratios are not a complete Poynting-flux energy balance and must not be presented as validated physical energy fractions.

- [Ω-LIGHT-002 preregistration](docs/OMEGA-LIGHT-002-PREREGISTRATION-2026-12-30.md)
- [Ω-LIGHT-002 execution report](docs/OMEGA-LIGHT-002-EXECUTION-REPORT-2026-12-30.md)
- [Ω-LIGHT-002 validation runner](experiments/omega_light_002.py)
- [Ω-LIGHT-002 measured summary](experiments/omega_light_002_summary.csv)
- [Ω-LIGHT-002 domain-size control](experiments/omega_light_002_domain_control.json)

Ω-LIGHT-002 validates the 1-D lossless interface and finite-slab cases against Fresnel and transfer-matrix references using directional Poynting-flux integrals. The reported pass is limited to the tested normal-incidence configurations; it is not a general physical-law claim.

## Ω-LIGHT-003 / Ω-LIGHT-004
- [Ω-LIGHT-003 exploratory Lorentz spectral report](docs/OMEGA-LIGHT-003-EXPLORATORY-REPORT-2026-12-30.md)
- [Ω-LIGHT-003 frequency-domain runner](experiments/omega_light_003.py)
- [Ω-LIGHT-003 raw spectral sweep](experiments/omega_light_003_spectral_raw.csv)
- [Ω-LIGHT-003 aggregate summary](experiments/omega_light_003_summary.csv)
- [Ω-LIGHT-004 preregistration: time-domain Lorentz ADE-FDTD](docs/OMEGA-LIGHT-004-PREREGISTRATION-2026-12-30.md)

Ω-LIGHT-003 is an analytic frequency-domain Lorentz slab baseline, not an FDTD simulation. Its absorptance is defined as A=1−R−T, so closure is not an independent energy-balance validation. Ω-LIGHT-004 is preregistered to test a time-domain ADE-FDTD implementation and independent energy accounting.

## Ω-LIGHT-004 — Lorentz ADE-FDTD
- [Execution report](docs/OMEGA-LIGHT-004-EXECUTION-REPORT-2026-12-30.md)
- [Execution deviation and unresolved controls](docs/OMEGA-LIGHT-004-EXECUTION-DEVIATION-2026-12-30.md)
- [ADE-FDTD runner](experiments/omega_light_004.py)
- [Raw spectral measurements](experiments/omega_light_004_spectral_raw.csv)
- [Grid-refinement summary](experiments/omega_light_004_summary.csv)
- [Damping diagnostics](experiments/omega_light_004_dissipation.csv)

Ω-LIGHT-004 has PARTIAL SUPPORT only: damped spectral results converge toward transfer-matrix references, but the lossless control and independent global energy balance remain unresolved.
- [Ω-LIGHT-004 lossless-control diagnostic correction](docs/OMEGA-LIGHT-004-LOSSLESS-CONTROL-DIAGNOSTIC-CORRECTION-2026-12-30.md)
- [Ω-LIGHT-005 preregistration: conditioned lossless control and energy audit](docs/OMEGA-LIGHT-005-PREREGISTRATION-2026-12-30.md)
## Ω-LIGHT-005A
- [Discrete Lorentz oscillator energy identity report](docs/OMEGA-LIGHT-005A-OSCILLATOR-ENERGY-IDENTITY-2026-12-30.md)
- [Oscillator identity test runner](experiments/omega_light_005a_oscillator_energy.py)
- [Oscillator identity numerical results](experiments/omega_light_005a_oscillator_energy.csv)

Ω-LIGHT-005A validates the isolated centered Lorentz ADE oscillator energy identity only. It is not a global Maxwell/Yee energy-balance validation.
- [Ω-LIGHT-005A coupled Maxwell–Lorentz energy audit](docs/OMEGA-LIGHT-005A-COUPLED-ENERGY-AUDIT-2026-12-30.md)
- [Ω-LIGHT-005A reference solver](experiments/omega_light_005a_coupled_energy.py)
- [Ω-LIGHT-005A results](experiments/omega_light_005a_coupled_energy.csv)
- [Ω-LIGHT-006 coupled energy audit](docs/OMEGA-LIGHT-006-COUPLED-ENERGY-AUDIT-2026-12-30.md)
- [Ω-LIGHT-006 energy-compatible staggered reference runner](experiments/omega_light_006.py)
- [Ω-LIGHT-006 six-run energy summary](experiments/omega_light_006_summary.csv)
- [Ω-LIGHT-007 preregistration: explicit leapfrog ADE energy comparison](docs/OMEGA-LIGHT-007-PREREGISTRATION-2026-12-30.md)

Ω-LIGHT-006 passes the discrete global energy identity for the implicit-midpoint staggered reference scheme only. It is not a validation of the explicit leapfrog Yee/ADE solver from Ω-LIGHT-004.

## Ω-LIGHT-007 — explicit ADE diagnostic
- [Ω-LIGHT-007 preregistration and execution note](docs/OMEGA-LIGHT-007-PREREGISTRATION-2026-12-30.md)
- [Ω-LIGHT-007 diagnostic report](docs/OMEGA-LIGHT-007-EXECUTION-NOTE-2026-12-30.md)
- [Ω-LIGHT-007 amplification-matrix runner](experiments/omega_light_007.py)
- [Ω-LIGHT-007 Fourier-mode eigenvalue results](experiments/omega_light_007_amplification.csv)

Ω-LIGHT-007 is INCOMPLETE. A single-Fourier-mode amplification check found no growing eigenmode for six tested grid/damping cases, but the exact discrete energy identity for the explicit ADE recurrence has not yet been derived. No energy PASS or all-mode stability claim is made.

- [Ω-LIGHT-007B all-Fourier-mode amplification runner](experiments/omega_light_007b_all_modes.py)
- [Ω-LIGHT-007B all-mode amplification results](experiments/omega_light_007b_all_modes.csv)
- [Ω-LIGHT-007B all-mode audit report](docs/OMEGA-LIGHT-007B-ALL-MODE-AMPLIFICATION-2026-12-30.md)

Ω-LIGHT-007B checks every unique Fourier mode on three periodic grids for two damping settings. No growing eigenmode was observed within these tested configurations. The exact discrete energy identity remains unproven; Ω-LIGHT-007 is still INCOMPLETE.

- [Ω-LIGHT-007C exact balance-defect derivation and audit](docs/OMEGA-LIGHT-007C-BALANCE-DEFECT-2026-12-30.md)
- [Ω-LIGHT-007C executable balance-defect runner](experiments/omega_light_007c_balance_defect.py)
- [Ω-LIGHT-007C numerical balance-defect results](experiments/omega_light_007c_balance_defect.csv)

Ω-LIGHT-007C derives the exact residual for the natural staggered field-plus-centered-oscillator energy of the explicit Ω-LIGHT-004 recurrence. The residual matches the measured one-step defect to floating-point precision, but is not identically zero. This candidate energy therefore does not close; no claim is made that all possible modified invariants are impossible.

## Ω-LIGHT-007D — split energy-compatible reference
- [Split Maxwell–Lorentz runner](experiments/omega_light_007d_split_energy.py)
- [Six-run energy-balance results](experiments/omega_light_007d_split_energy.csv)
- [Derivation and execution report](docs/OMEGA-LIGHT-007D-SPLIT-ENERGY-REFERENCE-2026-12-30.md)

Ω-LIGHT-007D uses a symmetric exact split: Fourier-exact periodic staggered Maxwell subflow and locally exact Lorentz material subflow. Its energy balance closes to floating-point error in the six tested periodic homogeneous cases. It is not conventional leapfrog Yee/ADE and does not validate Ω-LIGHT-004.

## Ω-LIGHT-008A — heterogeneous energy audit
- [Ω-LIGHT-008A heterogeneous periodic energy runner](experiments/omega_light_008a_heterogeneous_energy.py)
- [Ω-LIGHT-008A numerical results](experiments/omega_light_008a_heterogeneous_energy.csv)
- [Ω-LIGHT-008A execution report](docs/OMEGA-LIGHT-008A-HETEROGENEOUS-ENERGY-2026-12-30.md)
- [Ω-LIGHT-008B scattering preregistration](docs/OMEGA-LIGHT-008B-PREREGISTRATION-2026-12-30.md)

Ω-LIGHT-008A passes the heterogeneous periodic energy-balance test for two materials with different ε∞ and Lorentz strengths. The domain has two interfaces due to periodic boundaries. This is not yet an open-boundary pulse-scattering or Fresnel validation.

## Ω-LIGHT-008B — pulse/interface diagnostic
- [Ω-LIGHT-008B runner](experiments/omega_light_008b_periodic_pulse_interface.py)
- [Ω-LIGHT-008B summary](experiments/omega_light_008b_summary.csv)
- [Ω-LIGHT-008B execution report](docs/OMEGA-LIGHT-008B-PERIODIC-PULSE-INTERFACE-2026-12-30.md)
- [Ω-LIGHT-008C open-domain preregistration](docs/OMEGA-LIGHT-008C-PREREGISTRATION-2026-12-30.md)

Ω-LIGHT-008B closes global energy accounting in lossless and damped periodic heterogeneous pulse runs. The lossless finite-window probe flux is consistent with the monochromatic interface reference within the provisional tolerance. The strongly damped probe ratios are not valid interface coefficients because attenuation before the probes is substantial. This is PARTIAL, not an open-domain scattering PASS.

## Ω-LIGHT-008C-A — open-boundary absorber smoke test
- [Vacuum absorber validation runner](experiments/omega_light_008c_absorber_validation.py)
- [Measured absorber reflection diagnostics](experiments/omega_light_008c_absorber_validation.csv)
- [Execution report](docs/OMEGA-LIGHT-008C-A-ABSORBER-VALIDATION-2026-12-30.md)

Ω-LIGHT-008C-A tests a 1-D matched-conductivity absorbing layer in vacuum before adding Lorentz dispersion. The 80-cell, σmax=0.12 candidate reduced the finite-window backward-flux diagnostic to about 6.31×10⁻⁵, compared with about 0.689 for the hard-boundary control. This is an absorber-only partial pass, not a full CPML, dispersive-interface, or energy-balance validation.


## Ω-LIGHT-008C-B — open-domain Lorentz interface

- [Lorentz ADE interface runner](experiments/omega_light_008c_b_interface_scattering.py)
- [Measured scattering and refinement results](experiments/omega_light_008c_b_interface_scattering.csv)
- [Ω-LIGHT-008C-B execution report](docs/OMEGA-LIGHT-008C-B-LORENTZ-INTERFACE-2026-12-30.md)

Ω-LIGHT-008C-B reports partial support for a single-frequency open-domain Lorentz interface test. Lossless and damped directional-flux diagnostics are close to the discrete Yee/ADE interface reference; lossy transmission requires model-based attenuation de-embedding. Grid refinement improves the lossless comparison. This is not yet a broadband validation, a formally derived CPML, or a complete source-work/global-energy audit.


## Ω-LIGHT-008C-C — Lorentz interface frequency sweep

- [Eight-frequency sweep runner](experiments/omega_light_008c_c_spectral_sweep.py)
- [16 measured narrowband runs and continuum Fresnel comparison](experiments/omega_light_008c_c_spectral_sweep.csv)
- [Ω-LIGHT-008C-C report](docs/OMEGA-LIGHT-008C-C-SPECTRAL-SWEEP-2026-12-30.md)

Ω-LIGHT-008C-C ran eight separate narrowband frequencies from 0.025 to 0.060 for γ=0 and γ=0.01. The measured coefficients agree with the continuum Lorentz/Fresnel reference within the provisional 0.03 tolerance for all sampled cases. Errors increase toward the high-frequency edge. Lossy transmission uses model-based attenuation de-embedding; the run does not establish a broadband response or independent global energy closure. Status: PARTIAL SUPPORT.


## Ω-LIGHT-008C-D — open-domain energy audit

- [Discrete energy audit runner](experiments/omega_light_008c_d_energy_audit.py)
- [Four-run energy accounting results](experiments/omega_light_008c_d_energy_audit.csv)
- [Ω-LIGHT-008C-D execution report](docs/OMEGA-LIGHT-008C-D-ENERGY-AUDIT-2026-12-30.md)

Ω-LIGHT-008C-D accounts for source work, candidate stored field/oscillator energy, Lorentz damping and sponge absorption. The global residual is within 0.33% of source work across four tested cases and decreases under grid/time refinement. A nonzero centered-ADE coupling defect and a small residual-minus-defect remainder remain; this is PARTIAL SUPPORT, not an exact energy-conservation PASS.


## Ω-LIGHT-008C-E — isolated energy-mechanism diagnostics

- [Isolated diagnostic runner](experiments/omega_light_008c_e_isolated_diagnostics.py)
- [Five isolated/control runs](experiments/omega_light_008c_e_isolated_diagnostics.csv)
- [Ω-LIGHT-008C-E report](docs/OMEGA-LIGHT-008C-E-ISOLATED-DIAGNOSTICS-2026-12-30.md)

The vacuum source-only control closes to floating-point precision. The explicit Lorentz ADE material-only residual matches the derived temporal coupling defect. The current split sponge also leaves a residual because damping both adjacent magnetic time levels disrupts the leapfrog history assumed by the candidate energy. Status: PARTIAL / ROOT CAUSES PARTIALLY ISOLATED.

## Ω-LIGHT-009 — candidate mechanisms for material coupling and absorption

- [Candidate mechanism runner](experiments/omega_light_009_mechanism_candidates.py)
- [CN conductivity absorber refinement results](experiments/omega_light_009_cn_sponge_candidates.csv)
- [Ω-LIGHT-009 mechanism report](docs/OMEGA-LIGHT-009-MECHANISM-CANDIDATES-2026-12-30.md)

Ω-LIGHT-006 implicit midpoint remains the energy-compatible Maxwell–Lorentz reference. Ω-LIGHT-009 derives the exact magnetic conductivity-loss term for the three-level staggered energy and initializes the first magnetic half-step consistently. The CN conductivity absorber then closes the tested open-vacuum energy balance to floating-point precision (relative residual 6.9×10⁻¹⁶ at dt=0.25). This is an exploratory identity verification for the tested 1-D vacuum configuration, not yet a preregistered Ω-Stand confirmation or a combined dispersive open-domain PASS.

## Ω-LIGHT-010 — preregistered coupled absorber audit

- [Ω-LIGHT-010 preregistration](docs/OMEGA-LIGHT-010-PREREGISTRATION-2026-12-30.md)

Ω-LIGHT-010 is preregistered but not yet executed. It will test the coupled implicit-midpoint Maxwell–Lorentz system with conductivity absorber layers, including isolated vacuum, material, absorber, combined, and zero-field controls. No result is claimed yet.

## Ω-LIGHT-010 — coupled Maxwell–Lorentz and conductivity absorber

- [Ω-LIGHT-010 runner](experiments/omega_light_010_coupled_energy_audit.py)
- [Ω-LIGHT-010 numerical audit CSV](experiments/omega_light_010_coupled_energy_audit.csv)
- [Ω-LIGHT-010 execution report](docs/OMEGA-LIGHT-010-EXECUTION-REPORT-2026-12-30.md)
- [Ω-LIGHT-010 execution deviation](docs/OMEGA-LIGHT-010-EXECUTION-DEVIATION-2026-12-30.md)
- [Ω-LIGHT-010 preregistration](docs/OMEGA-LIGHT-010-PREREGISTRATION-2026-12-30.md)

The combined implicit-midpoint Maxwell–Lorentz plus CN-conductivity model closes the tested discrete energy identity in 42 source-free controls and one source-work control. Maximum relative residual is 5.01×10⁻¹³; the source-work control residual is 3.22×10⁻¹⁴ relative. The exact operator identity and positive energy form were also checked. Overall status remains PARTIAL because a quantitative absorber-reflection metric was not completed. This does not validate the original explicit leapfrog Yee/ADE solver or a full CPML.

## Ω-LIGHT-010B — vacuum absorber reflection diagnostic

- [Ω-LIGHT-010B reflection runner](experiments/omega_light_010b_absorber_reflection.py)
- [Ω-LIGHT-010B measured reflection ratios](experiments/omega_light_010b_absorber_reflection.csv)
- [Ω-LIGHT-010B report](docs/OMEGA-LIGHT-010B-ABSORBER-REFLECTION-2026-12-30.md)

The vacuum-only probe test measured reflected-flux ratios of about 9.1% for a 20-unit conductivity layer and 0.82% for a 40-unit layer, versus approximately 100% for a hard-PEC control. This is a finite-band 1-D vacuum result, not a dispersive-interface or CPML validation. Ω-LIGHT-010 overall remains PARTIAL for the combined Lorentz-interface reflection question.

## Ω-LIGHT-011 — dispersive interface reflection

- [Ω-LIGHT-011 frequency-domain runner](experiments/omega_light_011_dispersive_interface_reflection.py)
- [Ω-LIGHT-011 grid summary and finest-grid measurements](experiments/omega_light_011_dispersive_interface_reflection_summary.csv)
- [Ω-LIGHT-011 execution report](docs/OMEGA-LIGHT-011-DISPERSIVE-INTERFACE-REFLECTION-2026-12-30.md)

The frequency-domain vacuum-to-Lorentz interface reflection converges toward the continuum Fresnel reference over eight frequencies and two damping settings. Across N=256,512,1024,2048 the mean absolute error decreases 0.08485 → 0.01329 → 0.00364 → 0.00159. At N=2048 the maximum absolute error is 0.00422; the vacuum termination control reflects at most 0.000467. This is PARTIAL SUPPORT for the tested 1-D frequency-domain interface, not a broadband pulse or explicit Yee/ADE validation.

## Ω-LIGHT-012 — explicit coupling candidates

- [Ω-LIGHT-012 candidate runner](experiments/omega_light_012_explicit_candidates.py)
- [Ω-LIGHT-012 six-case comparison results](experiments/omega_light_012_explicit_candidates.csv)
- [Ω-LIGHT-012 report](docs/OMEGA-LIGHT-012-EXPLICIT-COUPLING-CANDIDATES-2026-12-30.md)

Three candidates were compared: centered ADE leapfrog, explicit midpoint RK2, and symmetric Strang splitting. The Strang split (exact Fourier Maxwell subflow + exact local Lorentz subflow) closes the tested periodic homogeneous energy balance to a maximum relative residual of 8.74×10⁻¹³ and has second-order modal convergence. It avoids a global implicit solve, but it is not a local explicit Yee/ADE update; open boundaries and heterogeneous ε∞ remain untested.

## Ω-LIGHT-013 — local spatial Maxwell split

- [Ω-LIGHT-013 local split runner](experiments/omega_light_013_local_split.py)
- [Ω-LIGHT-013 six-case energy and all-mode results](experiments/omega_light_013_local_split.csv)
- [Ω-LIGHT-013 modified-energy derivation and execution report](docs/OMEGA-LIGHT-013-LOCAL-MAXWELL-SPLIT-2026-12-30.md)

Ω-LIGHT-013 replaces the Fourier Maxwell subflow with local nearest-neighbor shear updates and exact local Lorentz evolution. The derived positive modified energy closes to a maximum relative residual of 2.85×10⁻¹⁴ across six periodic homogeneous 1-D cases. All 33 unique Fourier modes per case show no growing eigenmode. This is a limited PASS for the tested modified-energy identity and linear modal checks, not yet heterogeneous or open-boundary validation.


## Ω-LIGHT-014 — heterogeneous periodic modified-energy audit

- [Ω-LIGHT-014 local heterogeneous runner](experiments/omega_light_014_heterogeneous_energy.py)
- [Ω-LIGHT-014 six-run energy results](experiments/omega_light_014_heterogeneous_energy.csv)
- [Ω-LIGHT-014 derivation and execution report](docs/OMEGA-LIGHT-014-HETEROGENEOUS-ENERGY-2026-12-30.md)

The local Maxwell shear split extends to two periodic material regions with different ε∞ and Lorentz strengths when the modified magnetic term is weighted at the electric nodes: Hᵀ[I−h²/4 G diag(1/ε∞)Gᵀ]H. Across six tested cases, the maximum relative balance residual is 6.24×10⁻¹⁵ and the minimum modified magnetic eigenvalue is 0.99834. This is a limited energy-identity PASS, not an interface-scattering or open-boundary validation.

## Ω-LIGHT-015 — exploratory pulse/interface scattering pilot

- [Ω-LIGHT-015 local split pulse runner](experiments/omega_light_015_interface_pulse.py)
- [Ω-LIGHT-015 six-case pulse/interface results](experiments/omega_light_015_interface_pulse.csv)
- [Ω-LIGHT-015 pilot report](docs/OMEGA-LIGHT-015-PULSE-INTERFACE-PILOT-2026-12-30.md)
- [Ω-LIGHT-015B confirmatory preregistration](docs/OMEGA-LIGHT-015B-PREREGISTRATION-2026-12-30.md)

Ω-LIGHT-015 tests a pulse incident on a vacuum-to-Lorentz interface using the heterogeneous local split. The modified-energy balance closes to approximately 1.7×10⁻¹³ or better across six cases. The carrier-window Fresnel estimates show qualitative refinement, with finest-grid absolute errors about 0.0096 in R and 0.0129 in damped T, but estimator bias and periodic-boundary controls remain unresolved. Status: PARTIAL SUPPORT, not a scattering PASS. Ω-LIGHT-015B preregisters the confirmatory estimator and controls.


## Ω-LIGHT-015B — vacuum propagation and domain-size controls

- [Vacuum control runner](experiments/omega_light_015b_vacuum_controls.py)
- [Six vacuum-control results](experiments/omega_light_015b_vacuum_controls.csv)
- [Vacuum-control execution report](docs/OMEGA-LIGHT-015B-VACUUM-CONTROLS-2026-12-30.md)

The homogeneous-vacuum backward-characteristic power ratio is below 0.001 in all six tested grid/domain cases (1.56×10⁻⁵ to 1.22×10⁻⁴). Doubling the periodic domain from 512 to 1024 does not change the result within the tested pre-wrap observation window. This is a limited vacuum-control PASS only; interface directional-flux validation, pulse/frequency sweeps, and the discrete-interface reference remain outstanding. Overall Ω-LIGHT-015B is INCOMPLETE.


## Ω-LIGHT-015B — interface directional-flux diagnostic

- [Directional Poynting-flux diagnostic CSV](experiments/omega_light_015b_interface_flux_diagnostic.csv)
- [Interface flux diagnostic report](docs/OMEGA-LIGHT-015B-INTERFACE-FLUX-DIAGNOSTIC-2026-12-30.md)

An equivalent Python implementation recorded stagger-aligned E/H and integrated S=E·H. Lossless R and T errors decrease to 0.00318 and 0.00263 on the finest grid; damped R error decreases to 0.00317, but de-embedded damped T error remains 0.01387 and misses the preregistered 0.01 criterion. The energy residual remains at floating-point scale. The transmitted-side vacuum characteristic decomposition was rejected as impedance-inappropriate for a dispersive medium. Status: PARTIAL SUPPORT; Ω-LIGHT-015B remains INCOMPLETE. The exact committed Ω-LIGHT-015 runner was not executed as a new repository runner in this diagnostic.


## Ω-LIGHT-016 — controlled integrator comparison

- [Ω-LIGHT-016 runner](experiments/omega_light_016_integrator_comparison.py)
- [Ω-LIGHT-016 measured results](experiments/omega_light_016_integrator_comparison.csv)
- [Ω-LIGHT-016 report](docs/OMEGA-LIGHT-016-INTEGRATOR-COMPARISON-2026-12-30.md)

The Ω symmetric Maxwell-shear/Lorentz-exact split was compared with RK4 on the same periodic homogeneous semi-discrete Maxwell–Lorentz system. In three tested grids, the Ω modified-energy drift stayed at floating-point level and runtime was about 1.5–2.0 times lower, while RK4 was more accurate against the fine-step reference. This is a narrow integrator trade-off, not yet a comparison with production Yee-ADE or an open-boundary heterogeneous scattering validation.


## Ω-LIGHT-017 — heterogeneous two-material pilot

- [Ω-LIGHT-017 runner](experiments/omega_light_017_heterogeneous_integrator.py)
- [Ω-LIGHT-017 measured results](experiments/omega_light_017_heterogeneous_integrator.csv)
- [Ω-LIGHT-017 report](docs/OMEGA-LIGHT-017-HETEROGENEOUS-PILOT-2026-12-30.md)

A periodic 1-D vacuum/Lorentz-dielectric material step was tested with the Ω local Maxwell-shear/Lorentz-exact split and RK4 on the same semi-discrete equations. The Ω modified-energy drift stayed at floating-point scale in the three tested lossless cases. RK4 was much more accurate against a fine-step reference; Ω timing was mixed. This is a heterogeneous energy-structure pilot, not open-boundary scattering validation or a production Yee-ADE comparison.


## Ω-LIGHT-018 — heterogeneous Lorentz dissipation audit

- [Ω-LIGHT-018 runner](experiments/omega_light_018_dissipation_audit.py)
- [Ω-LIGHT-018 measured results](experiments/omega_light_018_dissipation_audit.csv)
- [Ω-LIGHT-018 report](docs/OMEGA-LIGHT-018-DISSIPATION-AUDIT-2026-12-30.md)

For the tested periodic 1-D two-material Maxwell–Lorentz split, the lossless modified-energy residual is within about 6.1e-15; with Lorentz damping, independently integrated material dissipation closes the balance within about 6.7e-15. A zero-field control and quadrature-order convergence check were included. This is a limited discrete energy/dissipation identity validation, not an open-boundary scattering or production-solver benchmark.


## Ω-LIGHT-019 — approximate open-boundary sponge audit

- [Ω-LIGHT-019 runner](experiments/omega_light_019_open_boundary_audit.py)
- [Ω-LIGHT-019 14-case measurements](experiments/omega_light_019_open_boundary_audit.csv)
- [Ω-LIGHT-019 report](docs/OMEGA-LIGHT-019-OPEN-BOUNDARY-AUDIT-2026-12-30.md)

The tested implicit-midpoint 1-D Maxwell–Lorentz model separately accounts for Lorentz damping and conductivity-sponge absorption. In vacuum, the reflected/incident directional-flux ratio was about 100.05% for hard PEC, 2.6555% for a 30-unit sponge, and 0.2359% for a 50-unit sponge. Global energy residuals remained below about 1.2e-12. This is a sponge-terminated PEC approximation, not a true radiation boundary or CPML; overall open-boundary validation remains PARTIAL.


## Ω-LIGHT-020 — bounded local split and sponge audit

- [Ω-LIGHT-020 bounded local split runner](experiments/omega_light_020_bounded_split.py)
- [Ω-LIGHT-020 12-case measurements](experiments/omega_light_020_bounded_split.csv)
- [Ω-LIGHT-020 execution report](docs/OMEGA-LIGHT-020-BOUNDED-SPLIT-SPONGE-AUDIT-2026-12-30.md)

The local nearest-neighbour Maxwell shear split plus exact local Lorentz flow was extended to a bounded 1-D grid with a symmetrically split electric conductivity sponge. The modified-energy/dissipation balance closes to a maximum relative residual of 4.52×10⁻¹⁴ across 12 tested cases. In the vacuum control, returned/incident probe-flux ratios are about 99.82% for hard PEC, 15.18% for a 30-cell sponge, and 4.45% for a 50-cell sponge. The sponge reduces boundary return but is not yet sufficiently matched for a strong absorber claim. This is a sponge-terminated PEC approximation, not a true radiation boundary or CPML; status: PARTIAL SUPPORT.

# Ω-LIGHT-010 — execution deviation note

**Date:** 2026-12-30

The preregistration specified N=128,256,512 and absorber thicknesses 80 and 160 cells. To preserve the same physical geometry under spatial refinement, the implementation used physical absorber thicknesses 20 and 40 on a fixed domain L=128. At N=512 these correspond exactly to 80 and 160 cells; at coarser grids the cell count scales with Δx.

No energy tolerance, material coefficient, damping coefficient, or acceptance threshold was changed. The deviation is limited to interpreting absorber thickness in physical units rather than keeping a fixed cell count across grids.

The execution also uses PEC electric boundaries and conductive layers inside the domain. Therefore the outer boundary flux is zero by construction. A separate reflection-quality measurement was not completed; the full experiment remains PARTIAL despite the energy identity passing.

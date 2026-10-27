# Signed-curvature discovery

The two local floating probes compare a signed quadratic source expansion with either a global cubic Lagrange remainder or the exact exponential-series tail after quadratic order. These were bounded exploratory calculations at the center phase, not certified bounds over all measures or all physical phases. They use NumPy/SciPy only for discovery. The exact verifier independently computes every coefficient and continuum bound.

The resummed-tail probe suggested steps near 0.016--0.020. At 0.016 its finite-grid diagnostic was about 2.04121; the corresponding Lagrange-tail diagnostic was about 2.06910. Neither value is a proof. The final exact choice is 17/1000, and the enlarged four-angle box is certified separately at the safer upper cap 2.045.

Implementation failures and their repairs are documented in ../work/signed-curvature-source.md. There is no claim that the selected contour, step, candidate dual, or bound is globally optimal.

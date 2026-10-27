# Force-projection diagnostic

Date: 2026-10-28 (Asia/Shanghai). These bounded exploratory runs use NumPy and SciPy on positive Fejer-mixture parameterizations of degree 96. Saved numbers and optimizer constraint tolerances are floating diagnostics, not rigorous feasible-value or optimum certificates. None enters a proved inequality.

Run `debit_probe.py`, then `force_probe.py` and `zero_residual_probe.py`; the latter two read the first saved JSON. Each script writes its JSON alongside itself. The scripts use only NumPy, SciPy and the Python standard library.

The first-mode force projection misses much of the full force at a discovered trial near energy 0.306827; four real sine probes capture considerably more. The search with both first residuals set to zero did not locate a positive-energy trial, which is not a proof of nonexistence. The [real-pressure note](../../work/phase-box-real-pressure.md) records the interpretation. The rigorous result uses fixed rational Schur weights and complete-source tail bounds in [the independent interval certificate](../../script/phase_box_debit_certificate.py), not an optimizer minimum.

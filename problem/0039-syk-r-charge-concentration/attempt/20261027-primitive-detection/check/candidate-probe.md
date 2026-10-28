# Candidate-line exploration

Date: 2026-10-28. Scope: heuristic route selection only.

The exact power-sum operator was formed for $n=1,\ldots,9$ and applied inversely to $e_{n+1}$. This is a finite calculation in symmetric functions, not a physical $(q,N)$ exterior-algebra rank certificate. The algorithm is retained in [candidate_probe.py](candidate_probe.py).

The first four scalar outputs $\gamma_n=(T_{n,n+1}^{-1}e_{n+1})[1]$ were

$$
-\frac13,\quad\frac2{29},\quad-\frac{171}{21977},\quad
\frac{21131}{35011506}.
$$

The nine calculated outputs were all nonzero with sign $(-1)^n$. This observation is not used as an all-parameter nonvanishing or sign claim. No additional enumeration is needed before seeking a structural argument. The next-degree candidate remains unresolved in the general parameter.

The rigorous new batch is instead the all-parameter oscillator-support estimate and the resulting near-$2n$ stable accretivity range. Its proof does not use these probe values. The published record intentionally distinguishes this exploration from the five independent-symbol scalar checks in parity_accretivity.py.

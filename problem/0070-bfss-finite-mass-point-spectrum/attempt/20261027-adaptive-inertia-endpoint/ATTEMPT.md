# Adaptive all-rank inertia, the Hardy endpoint, and the BFSS Jordan defect

**Goal.** Continue problem 0070: determine whether exact positive point eigenvalues of the canonical relative BFSS operators can have a finite positive limit of $2N\epsilon_N$ along increasing ranks.

**Route.** Remove the small-child exception from the actual curvature-current restriction; reach the first reciprocal inertia moment through distance-to-reducibility Hardy control; relate the retained full inertia to an intrinsic defect in the BFSS quartic potential.

**Status.** New estimates derived, independently reviewed, and accompanied by passing exact arithmetic certificates. The original existence/exclusion question remains unresolved.

**One-sentence conclusion.** Every nontrivial child can be restricted to an explicit adaptive good-inertia set with negligible actual current loss; a separate intrinsic normalization reaches the critical inverse-inertia endpoint, and the surviving current obeys a quantitative Jordan-defect condition tied to the original quartic potential.

## Main results

All operators, physical sectors, compact child projections, pattern measures and complete source errors retain the normalization of the pinned source. The assertions about a leading current are conditional on its existing exact-witness stopped-source reduction; they do not assert that such an eigenvector exists.

### 1. Every nontrivial child rank is included

The [all-rank tail](work/all-rank-tail.md) now holds for every $n\ge2$, with

$$
\Gamma_n^{\rm w}=2^{-14}n^{-9/4}\max\{1,|y|\}^{-3},\qquad
\beta_n=\frac{8(n-1)}{9n-8},\qquad
\widetilde\delta_n=2^{46-41n}+\frac{2\pi^2}{(\log2)^2(n^2-1)^2}.
$$

Retaining the exact exponential remainder is sufficient to include rank two. Rank-one curvature is zero. There is no assumption about the existence or absence of positive rank-two eigenvalues.

For the parent rank $N$ and a transition scale $m$, the [adaptive current theorem](work/adaptive-current.md) chooses

$$
\lambda_{n,m}^{\rm C}=\min\{1,(n/m)^{10/3}\},\qquad
\Theta_{N,n}^{\rm C}=(\lambda_{n,m}^{\rm C})^{1/\beta_n}\Gamma_n^{\rm w}.
$$

After summing every child rank, the actual undamped current on $g_n<\Theta_{N,n}^{\rm C}$ has relative bound

$$
\frac{|\mathcal J_{\rm bad}|}{q}
\le C_{A,B}\left[N^{-1/2}m^{-2/3}+N^{3/2}m^{-10/3}\right].
$$

Taking $m=\sqrt N$ gives $O(N^{-1/6})$, now including the small children. Their inertia threshold decreases with the parent rank; the preceding threshold is retained in full for $n\ge m$.

A fifth-power profile $\lambda_{n,m}^{\rm G}=\min\{1,(n/m)^5\}$ also pays the weighted singular direct-sum Gram. One simple simultaneous choice,

$$
m=\max\{2,\lceil N^{2/3}\rceil\},
$$

gives relative current loss $O(N^{-13/18})$ and Gram $O(N^{-7/3})=o(h_N)$, where $h_N=(N^2-1)^{-1}$. The note also gives a larger, nearly critical retained region with $m=(N^3\log(N+2))^{1/5}$ and an exact pointwise optimization of the rank budgets.

Every nonzero child current term can therefore be restricted to its own good set while preserving the inherited pairing $q/3+o(q)$. The compact projections remain noncommuting, and the original source floor is unchanged. This is a termwise current observation; it does not replace the coefficient by the product of all sharp good-set masks.

### 2. The first reciprocal inertia moment is established

The [Hardy endpoint](work/endpoint-hardy.md) identifies the complete reducible cone $\mathcal S_n=\{g_n=0\}$ and proves

$$
\dim\mathcal S_n\le9(n^2-1)-16(n-1),\qquad
\operatorname{dist}(y,\mathcal S_n)^2
\le\frac{\lfloor n^2/4\rfloor}{2n}g_n(y).
$$

Two precisely identified external dimension/Hardy theorems then give a finite positive scalar constant $\kappa_n$ such that, with $\sigma(y)=\sqrt{1+|y|^2}$,

$$
\int\frac{|u|^2}{\sigma g_n}
\le\kappa_n h_n^{-2}
\left[q_{L_n}[u]+\left(8\sqrt2+\frac{h_n^2}{2}\right)\|u\|^2\right].
$$

This is the full squared mechanical-connection magnitude on the original form domain, with the stated radius weight. It requires no upper position moment and imposes no boundary condition on the reducible set. A dilation argument proves that powers $g_n^{-p}$ with $p>1$ cannot have such a first-energy-form bound when their additional weight stays positive near the origin.

The constant $\kappa_n$ is not computed and has no proved uniform rank bound. The explicit source calibration

$$
\Gamma_n^{\rm H}=
\min\left\{h_n^4/\kappa_n,\ 2^{-14}n^{-9/4}\right\}\sigma^{-3}
$$

nevertheless gives the full first-reciprocal estimate

$$
\sigma^2\frac{\Gamma_n^{\rm H}}{g_n}
\preceq h_n^2L_n+
\left(8\sqrt2h_n^2+\frac{h_n^4}{2}\right)I.
$$

It supplies $o(h_n)$ source Gram and transfers to the actual physical curvature with the same $n^{-7/3}$ norm debit. The adaptive rank profiles apply to this endpoint as well. Its intrinsic threshold must be kept distinct from the polynomial threshold of the fractional-moment theorem.

### 3. Good inertia forces a quartic Jordan deficit

The [Jordan-defect theorem](work/jordan-defect.md) applies to arbitrary nine-tuples, without a matrix cap, radius cutoff or nondegenerate Gram assumption. Put $Y_i=\sqrt n\,y_i$, $G_{ij}=\operatorname{tr}_n(Y_iY_j)$, $r=|y|$, and

$$
F^2=\left\|\sum_iY_i^2-r^2I\right\|_{2,n}^2,\qquad
J_n=\sum_{i,j}\left\|\frac{\{Y_i,Y_j\}}2-G_{ij}I\right\|_{2,n}^2.
$$

The exact identity and new matrix inequality are

$$
J_n=r^4+F^2-\operatorname{Tr}(G^2)-\frac{n^2}{n^2-1}U_n,
\qquad
g_n\le2^{19}\sqrt{J_n}\quad(n\ge32).
$$

The proof uses clipping and sign functional calculus, followed by an ordered average of at most $2^9$ unitary conjugations. Its order retains the correct square-root defect scale without assuming bounded original matrices or importing a stability theorem for approximate representations.

Thus each retained term with inertia threshold $\Theta_{N,n}$ and $n\ge32$ obeys the necessary condition

$$
\frac{n^2}{n^2-1}U_n
\le r^4+F^2-\operatorname{Tr}(G^2)
-\left(\frac{\Theta_{N,n}}{2^{19}}\right)^2.
$$

The smaller ranks retain their inertia condition. This is a deficit from an upper quartic ceiling, not a positive coercive lower bound. The finite-rank exception is real: an irreducible rank-sixteen Clifford tuple has zero Jordan defect and strictly positive full inertia.

## Files and verification

| File | Role |
| --- | --- |
| [all-rank-tail.md](work/all-rank-tail.md) | Rank-two extension, exact remainder, scaled singular curvature form |
| [adaptive-current.md](work/adaptive-current.md) | Actual all-child current, optimal rank envelopes, direct-sum Gram and endpoint transfer |
| [endpoint-hardy.md](work/endpoint-hardy.md) | Reducible-cone geometry, external theorem hypotheses, physical endpoint and sharpness |
| [jordan-defect.md](work/jordan-defect.md) | Exact BFSS identity, ordered conjugation proof and actual-source consequences |
| [source.md](source.md) | Pinned dependencies, source checks and the boundary of the claims |
| [adaptive_current_certificate.py](check/adaptive_current_certificate.py) | Exact tail constants, source powers and rank-envelope checks |
| [jordan_certificate.py](check/jordan_certificate.py) | Ordered-average constants and exact rank-sixteen Pauli-word exception |
| [adaptive-current-certificate.json](output/adaptive-current-certificate.json) | Reproducible adaptive-current check output |
| [jordan-certificate.json](output/jordan-certificate.json) | Reproducible Jordan-defect check output |

Both certificates were rerun from this attempt with `uv run --offline --no-project`. All **58 named checks** passed, together with **30,720 rational rank-profile inequalities**. The second certificate also enumerates all 256 four-qubit Pauli words, verifying the unique scalar commutant, the exact inertia gap and the quartic normalization of the rank-sixteen exception.

To reproduce the committed outputs from this attempt directory:

```bash
uv run --offline --no-project check/adaptive_current_certificate.py --output output/adaptive-current-certificate.json
uv run --offline --no-project check/jordan_certificate.py --output output/jordan-certificate.json
```

These checks concern finite algebraic identities, constants and displayed rank powers. They are not formal verification of the analytic theorems and are not numerical BFSS spectral evidence. The dimension/Hardy theorem hypotheses and the two new matrix arguments were reviewed separately in the written proofs.

## Remaining frontier

The small-child exception has been removed from the stated current restriction, and the first reciprocal inertia moment is now available with a finite fixed-rank Hardy constant. What remains is the actual current on the retained good-inertia, nonzero-Jordan-defect region. No energy-preserving sharp cutoff, rank-uniform bound on $\kappa_n$, or point-spectrum exclusion follows from these observations. The original finite-mass accumulation problem remains open.

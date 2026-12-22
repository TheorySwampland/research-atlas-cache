# Cap-free source geometry

- **Goal:** Decide the existence of exact positive BFSS point eigenvalues with a strictly positive finite limit of `2 N epsilon` along increasing ranks, as fixed in the read-only [problem](../../problem.md).
- **Route:** Continue the source unit's actual-operator geometry using a complete operator-norm flag cover, a local elliptic observation bound, and full-nine-component nonlinear unitary families.
- **Status:** Completed research batch, 2026-10-27; the original existence question remains unresolved.
- **Conclusion:** A cap-free flag cover and a full-spectral-space volume observation theorem exclude larger actual BFSS configuration regions with explicit rank-exponential bounds; a nonlinear nine-component family and improved majority-block window give concrete new applications.

## Baseline

The read-only source is `TheorySwampland/bfss-matrix-model`, pinned to commit `104716666422a5bb310d009b335baf713fea58a5`, unit `research/bfss-finite-mass-point-spectrum`. Its latest own-unit report is batch 100. All new files are confined to this attempt. The original Hamiltonian, its self-adjoint realization, all Spin(9) types and both parities are retained.

The source's four-unitary family has at most eight spatial directions. Its previously proved inverse-Gram Hardy bound already gives strong low-mass depletion near spatially rank-deficient tuples. Merely replacing its cap distance by Euclidean distance is therefore not counted here as new geometric coverage.

## Result

Write

$$
d=N^2-1,\qquad D=9d,\qquad h=d^{-1},\qquad
\mathfrak s_N=\sqrt d\,N^{-1/6}.
$$

Under the unitary dilation \(\widetilde\Psi(y)=\mathfrak s_N^{D/2}\Psi(\mathfrak s_Ny)\), the canonical operator becomes

$$
L_N=\frac{2}{dN^{1/3}}\,\mathcal D_N h_N\mathcal D_N^{-1}
=-h^2\Delta+2U+2\Phi\ge0,
\qquad \|\Phi(y)\|\le4\sqrt2|y|.
$$

The native variable is used only to express estimates; the original spectral problem is unchanged. An exact original mass-window witness \(2N\varepsilon_N\le B\) has native energy at most \(B/(dN^{4/3})\), so it eventually belongs to every fixed positive native low-energy window used below.

### Whole spectral-space volume observation

The [volume-observation proof](work/volume-observation.md) gives, for every measurable \(S\subset B_D(2)\),

$$
\frac{|S|}{|B_D(2)|}\le e^{-\kappa d}
\quad\Longrightarrow\quad
\boxed{\|\mathbf1_S\mathbf1_{[0,1]}(L_N)\|^2
\le4e^{-(\kappa-103/8)d}.}
$$

This bound applies to the entire actual spectral subspace, including continuous spectrum. It uses neither a buffer inside a local-gap domain nor a position-moment assumption, and pays no fermion-dimension factor. The proof retains the vector norm through a spectral cosh lift, the Kato inequality, a subharmonic mean-value integral and an exact beta-moment bound.

### Complete block geometry without a matrix cap

For a block profile with broken real color dimension \(q=N^2-\sum_jn_j^2\), let \(e_{\boldsymbol n}\) be the Euclidean distance to its full gauge-saturated block locus, including all relative scalar centers. The [block-geometry proof](work/block-geometry.md) establishes

$$
\frac{|\{|y|<R:e_{\boldsymbol n}(y)\le\eta\sqrt q/N\}|}{|B_D(R)|}
\le
\left[C_{\rm op}\frac N{\sqrt q}(\eta/R)^8\right]^q,
\quad
C_{\rm op}=(1+32\pi)(9/8)^9e^{9/2}.
$$

Summing every profile with \(q\ge\theta N^2\) costs at most \(2^{N-1}\), with per-direction factor \(C_{\rm op}\theta^{-1/2}(\eta/R)^8\). The previous radius-only substitution paid a factor proportional to \(\sqrt N\). The new proof uses a complete operator-norm cover of the flag quotient with exactly its real dimension, without imposing any extra matrix cap on the actual state.

For the original invariant block-distance function \(f_\theta=\min_{q\ge\theta N^2}Ne_{\boldsymbol n}/\sqrt q\), define

$$
S_N=\{|y|<2,\ f_{3/4}(y)\le1/16\}.
$$

The complete uncapped tube has volume rate \(\kappa_N>13\) at every \(N\ge4\). Therefore

$$
\boxed{L_{N,\{|y|<2,f_{3/4}<1/16\}}^D>25I,
\qquad
\|\mathbf1_{S_N}\mathbf1_{[0,1]}(L_N)\|^2
\le4e^{-(N^2-1)/8}.}
$$

The same improved cover strengthens the source's polynomial-radius theorem:

| Quantitative interface | Pinned source | This attempt |
| --- | --- | --- |
| Limiting split parameter at radius \(2N^a\), width \(N^{a-p}\) | \(27a/(16p-1)\) | \(27a/(16p)\) |
| Admissible radius exponent for a nonzero retained fraction | \(a<31/3\) | \(a<32/3\) |
| Admissible radius exponent for a strict majority | \(a<31/30\) | \(a<16/15\) |
| Explicit retained fraction through native radius \(N\) | \((1+1/\sqrt{109})/2\) | \((1+1/\sqrt{55})/2\) |
| Exponent in the corresponding global observation | \(N^{1/32}\) | \(N^{1/16}\) |

The actual source, low spectrum, true heat and original residual are retained under the source hypotheses stated in the proof. The occupation alternative still allows mass outside radius \(N\); no spatial tightness is claimed.

### A full nine-component nonlinear family

The [polynomial-family proof](work/polynomial-family.md) constructs a gauge- and rotation-invariant family from four unitaries and

$$
c=\frac{r}{\sqrt{4+\vartheta^2/2}},\qquad
X_{2j-1}=c\operatorname{Re}U_j,\quad
X_{2j}=c\operatorname{Im}U_j,\quad
X_9=c\vartheta\operatorname{Re}(U_1U_2),
$$

with \(0\le r\le9/5\), \(0\le\vartheta\le1\), followed by trace removal and division by \(\sqrt N\). It contains the entire previous four-unitary family at \(\vartheta=0\), and full-nine irreducible centers at \(\vartheta=1\).

Every parameter and rotation is paid in the Euclidean cover. For all \(N\ge400\):

| Full Euclidean tube | Actual local gap | Actual spectral observation |
| --- | --- | --- |
| Width \(1/1000\) | \(>500\) | Inner half-tube: \(\|\mathbf1_K\Pi_{100}\|\le e\exp[-d/(100e)]\). |
| Width \(1/200\) | \(>60\) | Entire tube: \(\|\mathbf1_{\widehat{\mathcal O}_N}\Pi_1\|^2\le4\exp[-21d/8]\). |

The family includes centers outside both the old inverse-Gram observation region and every prior thin block tube. Their existence uses precisely the source's accepted Haar-expander input; the family cover, local gap and occupation bounds are independent of that input and hold for every parameter tuple.

The same proof extends to bounded-coefficient polynomial images in \(k<9\) unitary generators, including all words of length \(\ell_N\le c\log N\) with \(c<2/\log(2k)\). At tube width \(N^{-a}\), \(0<a<18/k\), the paid gap and relative IMS estimate preserve the original \(o(h)\) source. This explicit complexity restriction is essential; finite-dimensional algebra generation alone does not supply it.

## Auxiliary spectral route

The [faithful atom observer](work/atom-observation.md) gives an exact scalar Abel-return criterion for the original mass-window point spectrum and explicit weak-atom/narrow-continuum counterexamples to interchanging the resolution and rank limits. Its BFSS concentration condition is not established. This is a recorded reduction and limitation, rather than a further BFSS exclusion result.

## Validation

Run from this attempt directory:

```sh
uv run --no-project check/geometry_certificate.py
uv run --no-project check/gap_certificate.py
```

Both exact rational checks passed. Their recorded outputs are [geometry-certificate.json](output/geometry-certificate.json) and [gap-certificate.json](output/gap-certificate.json). The first proves the all-rank block constants, the volume-observation cost and the updated rank powers. The second proves the two finite-onset family gaps. These are analytic constant certificates, not numerical point-spectrum evidence or full machine-checked proofs.

A [targeted review](work/flag-review.md) independently checked the new shortest-coset argument, its cut-locus treatment and the cap-free tuple transfer. The complete [source and route record](source.md) distinguishes new proofs from inherited operator interfaces and records rejected redundant routes.

## Remaining target

The original finite-mass point-spectrum existence question is **unresolved**. The new bounds remove substantially larger geometric regions from every possible exact mass-window state, but leave the interacting majority-block complement, arbitrary matrix tuples outside the controlled polynomial family, smaller children and the unbounded exterior. A global dynamical estimate on that surviving region, or exact finite-rank spectral-atom information, is still required. The new mathematical conclusions are ready for further independent review.

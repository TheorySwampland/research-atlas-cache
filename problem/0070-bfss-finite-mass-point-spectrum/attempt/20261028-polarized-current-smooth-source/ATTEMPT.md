# Polarized mass bands, actual internal-energy tails, and smooth source control

**Goal.** Continue problem 0070 for the original relative SU(N) BFSS operator: determine whether exact positive square-integrable eigenstates can have a finite strictly positive accumulation value of $2N\varepsilon_N$ along increasing ranks.

**Route.** Remove wrong joint-charge sectors with a paid source error; convert the actual bounded charge Ward form into a genuine Hamiltonian-time estimate; replace the old all-rank count error by an internal-energy observation; use transverse Rellich control for a smooth quartic source gate; and complete the Gram operator before taking a radial weighted inverse.

**Status.** The new statements have been derived on their stated original domains and independently reviewed. The source repository remains pinned to the same commit. The original finite-mass positive point-spectrum question remains open.

**One-sentence conclusion.** A hypothetical massive point sequence must carry a nonvanishing calibrated tail of actual child energy, while its canonical source can now be treated by true Hamiltonian dynamics on an exactly polarized annulus or by a smooth all-rank quartic gate; the relevant smooth-filter Gram inverse also has a proved radial weighted mapping theorem.

## 1. The all-rank obstruction now concerns energy alone

The [energy-only rank-current theorem](work/energy-only-rank-current.md) starts from the existing exact bounded hard-current normal form. Its remainder at rank $n$ has finite constants $c_n(\delta)$ with

$$
|R_{n,\alpha}[u,v]|
\le(\delta\|u\|+c_n(\delta)\|H_n^{1/2}u\|)
\|H_n^{1/2}v\|,
\qquad \delta>0.
$$

The complete zero-energy legs vanish. For the actual forest define

$$
\mathcal W_\delta[u]
=\sum_{\pi,a}c_{n_a}(\delta)^2q_{H_{n_a}}[u_\pi].
$$

After individual child compression, the graded square and the total-energy projection give

$$
\|\Pi_e\mathcal R_\alpha\Pi_eu\|
\le\delta\|H_{\rm int}^{1/2}\Pi_eu\|
+\sqrt e\,\|W_\delta^{1/2}\Pi_eu\|.
$$

There is **no identity or child-count term** in this estimate. In particular, a child in its exact zero-energy space contributes nothing to $\mathcal W_\delta$, however large its rank calibration is.

The bounded Ward terms and the calibration-weighted high-energy tail are paid by enlarging the external floor and regenerating the original forest. The enlargement retains all prior intrinsic constants and includes

$$
\max_{n\le N}c_n(\delta),\qquad
\max_{n\le N,\alpha,\tau\le1/2}
\bigl(\|D_{n,\alpha}\|+\|D_{n,\alpha}^{\rm soft}\|\bigr),
$$

together with the actual signed hard-current envelope. With the resulting $G_N$,

$$
r_N\le C_{A,B}
\left(G_N^{-7/4}N^{-5}+G_N^{-1}N^{-46/7}\right).
$$

For a hypothetical massive-window point witness, $q_N^2\in[A/(2N),B/(2N)]$, and every fixed $c>1$, let
$u_{N,c}=\mathbf1_{[0,c^2q_N^2]}(H)\eta_N$. Then

$$
\boxed{
\liminf_N\mathcal W_\delta[u_{N,c}]
\ge c^{-2}(1/3-\delta)_+^2,
\qquad
\liminf_N\mathcal W_\delta[\eta_N]
\ge(1/3-\delta)_+^2.
}
$$

The weighted difference between $\eta_N$ and its true low-energy part is $O_c(N^{-10})$. The second lower bound uses the same regenerated forest for every fixed $c$, taking the large-rank limit before $c\downarrow1$.

The energy can also be localized in calibration. If $\mathfrak e_{N,c}(n)$ denotes the actual rank-$n$ internal energy, then for $0<t<c^{-1}(1/3-\delta)$,

$$
\boxed{
\liminf_N
\sum_{q_Nc_n(\delta)>t}
c_n(\delta)^2\mathfrak e_{N,c}(n)
\ge c^{-2}(1/3-\delta)^2-t^2>0.
}
$$

Each fixed rank eventually leaves this tail. The conclusion strengthens the source's earlier calibrated energy-plus-count observation; it does not supply an unproved growth rate for $c_n(\delta)$ or a uniform unweighted energy fraction.

## 2. Exact joint polarization with quantitative norm capture

The [polarized-band theorem](work/polarized-band-range.md) retains the complete input band

$$
\mathcal E_N=\operatorname{Ran}
\mathbf1_{[A/(2N),B/(2N)]}(H_N)
$$

and uses the output annulus

$$
J_N=[A/(8N),2B/N].
$$

The simultaneous left/right Clifford projection is already present in the pinned source. What is new here is its quantitative use on the actual approximate source, followed by a whole-band polar construction.

If $\eta$ has sixteen-row residual $r_\eta$ at positive charge $q$, projection onto the correct joint sector and $J_N$ gives $\xi$ satisfying

$$
\|\eta-\xi\|^2\le\frac{64r_\eta^2}{15q^2},
\qquad
\|H^{1/2}(\eta-\xi)\|^2\le\frac{64}{15}r_\eta^2,
$$
$$
T_\alpha\xi=\sqrt H\,\xi\Gamma_\alpha
\quad\text{exactly for every }\alpha.
$$

The constants follow from the complete joint-sector identity and the two exact square completions of
$s^2+q^2-\tfrac74sq$. The projection's failure to commute with an individual right Clifford action is explicitly retained.

On the whole physical band, the varying input charge is treated by a Sylvester equation, rather than replaced by one scalar $q$. The resulting isometry $U_{\rm pol}$ has exact annular support and

$$
U_{\rm pol}^*U_{\rm pol}=I,\qquad
(T_\alpha H^{-1/2})U_{\rm pol}
=U_{\rm pol}(Q_{N,\alpha}H_N^{-1/2}),
$$
$$
\|\sqrt H U_{\rm pol}-U_{\rm pol}\sqrt{H_N}\|
=O_{A,B}(G_N^{-1}N^{-5}),
$$
$$
\|HU_{\rm pol}-U_{\rm pol}H_N\|
=O_{A,B}(G_N^{-1}N^{-11/2}).
$$

The compulsory finite Clifford multiplicity is restored by its exact evaluation unitary, so this is an isometry of the entire physical band. There is no restriction to a chosen Spin(9) sector.

For an actual point witness, the signed hard-current transfer has additional relative error $O(N^{-4})$ and preserves its leading value $q/3+o(q)$. This construction has no asserted spatial gate support or radial weighted mapping property.

## 3. The current can be averaged in genuine Hamiltonian time

The [Hamiltonian-current theorem](work/hamiltonian-current-average.md) compresses the actual bounded hard Ward form to the positive joint-polarization annulus. On that space all sixteen commuting left/right charges equal $\sqrt H$, so

$$
\mathcal O_{I,J}
=i[\sqrt H,\overline D]+\overline R-\tfrac13\overline L.
$$

For $H\in[a,b]$, $a>0$, the bounded operator

$$
\mathcal K_{I,J}
=\int_0^\infty
e^{-s\sqrt H}\overline D e^{-s\sqrt H}\,ds,
\qquad
\|\mathcal K_{I,J}\|\le\frac{D_*}{2\sqrt a},
$$

solves the Sylvester equation and gives the exact identity

$$
\boxed{
\mathcal O_{I,J}=i[H,\mathcal K_{I,J}]
+\overline R-\tfrac13\overline L.
}
$$

Thus the average under $e^{it(2NH)}$ obeys

$$
\|\mathfrak M_{\mathcal T}^{(2N)}(\mathcal O_{I,J})u\|
\le
\vartheta_{\le m}(b)\|H_I^{1/2}u\|
+\frac{D_*}{2N\sqrt a\,\mathcal T}\|u\|
+\frac C3\|\mathsf b_\tau^{1/2}u\|
$$

for a fixed selected child-rank cutoff $m$. On the natural annulus, with $\tau=N^{-3}$, any $\mathcal T_N/N\to\infty$ gives an operator norm $o_m(N^{-1/2})$. This is a true Hamiltonian-time result on the entire polarized annular column space.

The all-rank version replaces the first term by

$$
\delta\|H_I^{1/2}u\|+\sqrt b\,\|W_{\delta,I}^{1/2}u\|.
$$

This connects the dynamical statement to the energy observation in Section 1. Fixed bounded-rank current removal itself was already known; the new result identifies and bounds a genuine Hamiltonian primitive and its time boundary.

## 4. The quartic observation becomes an actual smooth source cut

The [smooth quartic-gate theorem](work/smooth-quartic-source-gate.md) adds a second reciprocal moment to the preceding transverse Hardy result. In native variables, let

$$
d=n^2-1,\quad h=d^{-1},\quad r=|y|,\quad
\sigma=\sqrt{1+r^2},\quad p_n=U_n/r^2.
$$

For every $n\ge2$, transverse Rellich gives the universal Euclidean bound

$$
\boxed{
\int p_n^{-2}|v|^2\le\frac{25}{18d^2}\|\Delta v\|^2.
}
$$

The proof freezes one anchor and uses the off-block entries of eight partners. It does not differentiate a spectral projection or scan ranks. Together with

$$
|\nabla\log p_n|^2\le\frac{8d}{np_n},
\qquad
|\Delta\log p_n|\le\frac{10nd}{p_n},
$$

and the published original graph regularity, this pays both derivatives of a genuine smooth cutoff.

For $0<\epsilon\le1$ and $1\le a\le2$, set

$$
\delta=2^{-12}\epsilon^2/d,\qquad K=2^{10}n/\epsilon.
$$

There is a globally smooth, color- and spatial-rotation-invariant $\chi$ with

$$
\chi=1\text{ if }p_n\ge\delta\sigma^{-a},
\qquad
\chi=0\text{ if }p_n\le\delta\sigma^{-a}e^{-K\sigma},
$$
$$
\|[L_n,\chi]u\|
\le\tfrac38\epsilon\,\mathcal R_n[u]^{1/2},
\qquad
\|\sigma^{a-1}(1-\chi)u\|
\le2^{-12}\sqrt2\,\epsilon^2\mathcal R_n[u]^{1/2}.
$$

Here $\mathcal R_n$ is the explicit original Hamiltonian-graph budget. The cutoff is locally zero near the full commuting locus and the origin; no smoothness of $p_n$ itself at the origin is assumed.

For the actual child product choose
$\epsilon_a=\zeta\alpha_{n_a}n_a/N$ and $\Phi_\zeta=\prod_a\chi_a$. The resulting first-order source and Hamiltonian errors are paid on their original domains. Applying this product to the **previous good-inertia band isometry**, then polar-normalizing on the input band, yields a new exact isometry with both inertia and quartic support. Its original charge and Hamiltonian error orders remain unchanged.

At $\zeta=G_N^{-1}N^{-6}$, the new and previous whole-band hard-curvature compressions differ by $O_B(N^{-7})$. On an actual massive witness, the additional relative current change is $O_{A,B}(N^{-13/2})$.

This is now an actual source multiplier with derivative costs. It does not give a full total-radius linear Ward flux. Its spatial support must not be combined with the exact spectral/polarization support in Section 2 without another argument.

## 5. A radial weighted inverse for a completed Gram operator

The [weighted canonical-Gram theorem](work/weighted-canonical-gram.md) proves smooth canonical spectral mapping directly from the ordinary charge's bounded first-order symbol. It does not borrow a physical-filter theorem and change its operator.

For smooth physical and canonical filters $a=a(H_0)$ and $k=k(H_1)$, form

$$
X=kFa,\qquad
A=I-a^2+X^*X,\qquad N=A^{-1/2}.
$$

The inverse acts on the full physical input space, before any sharp input-band projection. With
$\ell=(1-k^2)^{1/2}$ and $D=I-F^*F$,

$$
I-A=aDa+(\ell Fa)^*(\ell Fa).
$$

An ordinary unweighted lower bound $A\ge a_0I>0$, together with the actual radius commutators, is enough to prove that $N$ and $N^{-1}$ preserve every required fixed radial weighted domain. No weighted smallness of $I-A$ is assumed.

For the pinned full-root weighted module, including its specified auxiliary refinement, the canonical leg $J=kFaN$ satisfies

$$
N-I\in\mathcal R_{3/2},\qquad
T_\alpha J-JQ_\alpha\in\mathcal R_1,
$$
$$
\boxed{
J^*(T_\alpha J-JQ_\alpha)\in\mathcal R_2,
\qquad
J^*B_\alpha J\in\mathcal R_2.
}
$$

Here $\mathcal R_s$ denotes an operator gaining $s$ radial powers, with the stated fixed weighted variants. The canonical graph leg is almost isometric on the interior band; the explicit auxiliary physical leg $(1-a^2)^{1/2}N$ completes it to an exact isometry. The auxiliary leg remains an original physical space and supplies no free-model spectral comparison.

These stronger weighted-module inputs concern the pinned full-root construction. They are not silently reassigned to the different preceding forest or to either spatially gated source.

For the complete radial linear Clifford primitive
$Y_{i,\alpha}=i[Q_{i,\alpha},\rho_i^2/2]$, the actual sliced fermion geometry and the signed Ward identity also prove

$$
Y_{1,\alpha}J-JY_{0,\alpha}\in\mathcal R_0.
$$

The smooth-filter step uses a new form-domain argument:
$i[H,Y_\alpha]=Q_\alpha-3M_\alpha$ gives form invariance under $e^{itY_\alpha}$, followed by weighted resolvents and smooth functional calculus. It is not an assumed bounded commutator.

Writing $e_{J,\alpha}=T_\alpha J-JQ_\alpha$, the precise consequence is a weighted-duality estimate

$$
\left|\left\langle
\Omega_1^{-1}Y_{1,\alpha}Ju,\,
\Omega_1e_{J,\alpha}v
\right\rangle\right|
\le \frac{C_{N,\mathrm{filter}}}{R}\|u\|\|v\|.
$$

This closes the particular complete radial source pairing for this new smooth coefficient, without a position-moment assumption. The full residual still has only one inverse radius. No child-only or spatially masked primitive, differentiated source, or new Hamiltonian Ward identity follows from this pairing.

The same argument also applies before canonical smoothing: for the actual full-root coefficient $\eta=F_*\Psi$, a physical plateau filter gives a returned residual and a returned connection of order $5/2$. The total radial source and connection pairings are then bounded by a tangential $O(R^{-3/2})$ term and a normal $O(R^{-1})$ term. This is a special pairing cancellation on that actual refined module, not an improvement of the full connection norm.
## Remaining task

The calibrated-energy lower bound is a necessary condition, not a contradiction: the intrinsic constants $c_n(\delta)$ still lack a useful rank-growth estimate, and the complementary current is not controlled by the geometric restriction alone.

The new constructions have separate exact properties. The polarized range has annular spectral support; the quartic range has joint spatial support; the completed smooth Gram has radial weighted mapping. No single vector is claimed to have every one of these properties after arbitrarily reordering their operators.

The whole canonical normal residual still has only one inverse radius. A stronger returned residual does not by itself supply a coercive estimate for the full source or justify pairing it with an arbitrary unbounded primitive. The original question still requires an exact physical positive eigenstate sequence or its exclusion in every positive shrinking mass window.

## Reading guide

| File | New result |
|---|---|
| [Energy-only rank current](work/energy-only-rank-current.md) | All-rank remainder, paid calibration tail, and necessary actual-energy observation |
| [Polarized band range](work/polarized-band-range.md) | Quantitative joint-sector removal and full physical-band isometry |
| [Hamiltonian current average](work/hamiltonian-current-average.md) | Bounded Hamiltonian primitive and genuine time average |
| [Smooth quartic source gate](work/smooth-quartic-source-gate.md) | All-rank Rellich bound, actual smooth cut, and graph/current preservation |
| [Weighted canonical Gram](work/weighted-canonical-gram.md) | Smooth canonical radial calculus, weighted inverse, returned source, and the complete radial primitive pairing |
| [Source ledger](source.md) | Pinned inputs, prior results, review, and scope |

## Reproduction and verification

All three final certificates were executed from this attempt directory:

| Certificate | Executed checks | Result |
|---|---:|---|
| [Polarization and Hamiltonian algebra](output/polarized-hamiltonian-certificate.json) | 23 | All pass |
| [Quartic gate coefficients](output/quartic-gate-certificate.json) | 59 | All pass |
| [Weighted Gram and primitive algebra](output/weighted-canonical-gram-certificate.json) | 35 | All pass |
| Total | 117 | All pass |

Reproduce the exact records with:

```sh
uv run --offline --no-project python check/polarized_hamiltonian_certificate.py --output output/polarized-hamiltonian-certificate.json
uv run --offline --no-project python check/quartic_gate_certificate.py --output output/quartic-gate-certificate.json
uv run --offline --no-project python check/weighted_canonical_gram_certificate.py --output output/weighted-canonical-gram-certificate.json
```

These records verify universal coefficient, polynomial, free-operator-algebra, and exponent identities; analytic input theorems and domain arguments remain separate. The five proofs also received independent review of their stated analytic interfaces, as recorded in [source.md](source.md). No matrix example, rank scan, or numerical spectrum is used.


# The exact cubic curvature column from a second charge primitive

## Result

The logarithm in the preceding fixed-rank regularizer can be removed. For every fixed physical rank $n\ge2$, on the whole original interval
$P_n(e)=\mathbf1_{[0,e]}(H_n)$, including the entire zero kernel, there is a modulus $\eta_n^{(3)}(e)\to0$ such that

$$
\boxed{\displaystyle
\|P_n(e)M_{n,\alpha}P_n(e)
(H_n+e^3)^{-1/2}P_n(e)\|
\le\eta_n^{(3)}(e),
}
\tag{1}
$$
$$
\boxed{\displaystyle
\bigl(P_n(e)M_{n,\alpha}P_n(e)\bigr)^2
\le\eta_n^{(3)}(e)^2(H_n+e^3)
\quad\text{on }\operatorname{Ran}P_n(e).
}
\tag{2}
$$

The modulus is uniform over the sixteen physical charges. More explicitly, for each $\delta>0$ there is a finite fixed-rank constant $k_n^{(3)}(\delta)$ such that the left side of (1) is at most

$$
\delta+k_n^{(3)}(\delta)e^{1/4},\qquad 0<e\le1.
\tag{3}
$$

The new step is a second charge-commutator representation of the recursively transported odd primitive. It uses the actual whole-zero-subtracted finite columns, the original extraction maps, and an operator-norm closure of the source's connection lemma. It proves the weaker two-sided low-energy primitive estimate needed for (1). It does **not** prove the stronger high-energy proper-child charge row considered in the preceding attempt.

There is also a quantitative rank-two improvement: for every $0<\gamma<1/4$,

$$
\boxed{\displaystyle
\|P_2(e)M_{2,\alpha}P_2(e)
(H_2+e^4)^{-1/2}P_2(e)\|
\le C_{2,\gamma}e^\gamma
}
\tag{4}
$$

for sufficiently small $e$. Its proof is a separate consequence of the existing rank-two positive-input column and a stronger whole-kernel spectral estimate derived below.

Neither conclusion supplies a useful growth bound for its constants as $n\to\infty$. The all-rank calibrated-energy obstruction in the preceding attempt remains. No positive eigenstate, or exclusion of the increasing-rank mass window, is inferred.

## 1. Pinned source interfaces and what is new

All source-repository inputs are confined to the same research unit at
[`104716666422a5bb310d009b335baf713fea58a5`](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum).
The preceding own attempt is
[`65343d3ff74e0164d19970fbb393606feec16058`](https://github.com/TheorySwampland/research-atlas-cache/tree/65343d3ff74e0164d19970fbb393606feec16058/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-polarized-current-smooth-source).

Write $Q_{n,\alpha}^2=H_n$, $P_{0,n}=\mathbf1_{\{0\}}(H_n)$, $P_{+,n}=I-P_{0,n}$, $f_n=r_n^2/2$, and

$$
a_u=\|H_n^{1/2}u\|,\qquad m_u=\|u\|.
$$

The source's
[fixed-rank normal form](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/rank-four-regularized-square.md), equations (19)--(25), gives

$$
M_{n,\alpha}=i[Q_{n,\alpha},D_{n,\alpha}]+R_{n,\alpha},
\qquad
D_{n,\alpha}=A_{n,\alpha}+\{Q_{n,\alpha},J_{n,\alpha}\}+S_{n,\alpha}.
\tag{5}
$$

Its exact odd-primitive recursion is

$$
\begin{split}
J_{n,\alpha}
&=J_{n,\alpha}^0
+P_{+,n}F_n^*J_{s,\alpha}F_nP_{+,n},\\
J_{n,\alpha}^0
&=\frac{Q_{n,\alpha}f_nP_{0,n}
-P_{0,n}f_nQ_{n,\alpha}}{3i}.
\end{split}
\tag{6}
$$

Here $F_n$ is the actual grouped first-cut contraction, with both proper children and the complete free-center factor. On the canonical product, $J_s$ is the original graded odd sum. Every occurrence of a physical rank uses the same map and the same future correction; no history-dependent replacement of a child is made.

For reduced physical form vectors, the same source proves the actual allocation and corrected source interfaces

$$
\begin{gathered}
q_s[F_nu]^{1/2}+\|B^{-1}F_nu\|\le C_{n,R}a_u,\qquad
\|K_{n,\alpha}F_nu\|\le C_{n,R}a_u,\\
(T_{s,\alpha}-K_{n,\alpha})F_n-F_nQ_{n,\alpha}=e_{n,\alpha},
\end{gathered}
\tag{7}
$$

where $K_{n,\alpha}$ is the complete self-adjoint connection. The second bound follows from its original inverse-radius bound and reduced Hardy; it is not a commutation with a future correction. The weighted source estimate at output weight one is

$$
\|B e_{n,\alpha}u\|
\le C_{n,R}\left(a_u+(a_um_u)^{1/2}\right).
\tag{8}
$$

Indeed source equation (9) at $t=1$ bounds the left side by
$C(\|\rho^{-1/2}Q_{n,\alpha}u\|+\|\rho^{-1/2}u\|)$.
The first term is at most $a_u$, and interpolation with the reduced Hardy estimate gives the second term in (8). No second charge or derivative is applied to $e_{n,\alpha}u$.

The source's connection lemma, equation (14), applies to a fixed even future made from the original finite analysis/synthesis words and even finite child operators whose columns have a $3/2$ position moment and an unweighted ordinary derivative. On reduced inputs its diagonal consequence is

$$
|\langle F_nu,i[K_{n,\alpha},G_s]F_nu\rangle|
\le\epsilon a_um_u+C_{n,R,G_s,\epsilon}a_u^2.
\tag{9}
$$

History independence and the actual kernel realization are hypotheses of this inherited result. Arbitrary bounded even operators do not acquire (9).

The new primitive below contains $f_nP_{0,n}$. Such a column need not have the endpoint $3/2$ position moment. The proof therefore does not insert it directly into (9). Section 3 gives the precise operator-norm extension that is sufficient.

## 2. A whole-kernel reduced inverse makes the ground primitive energy-small

The pinned
[improved physical threshold inverse](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/binary-improved-threshold-inverse.md), equations (2) and (5), gives

$$
\|H_n^{-\nu}P_{+,n}g\|
\le C_{n,\nu}\|\rho_n^{2\nu}g\|,
\quad 0\le\nu<7/4,
\qquad
\rho_n^sP_{0,n}\in\mathcal B\quad(s<7/2).
\tag{10}
$$

These are the actual reduced spectral inverses and the entire finite-dimensional zero kernel. Apply (10) to $g=f_nP_{0,n}v$. Since $2+2\nu<7/2$ whenever $\nu<3/4$, it gives

$$
\boxed{\displaystyle
V_{n,\nu}:=H_n^{-\nu}P_{+,n}f_nP_{0,n}\in\mathcal B,
\qquad 0\le\nu<3/4.
}
\tag{11}
$$

The range is finite dimensional. In particular $V_{n,1/2}$ is bounded; only the third whole-kernel position moment is needed for that statement.

Define the bounded self-adjoint even operator

$$
\boxed{\displaystyle
G_n^0=-\frac13\left(
P_{+,n}f_nP_{0,n}+P_{0,n}f_nP_{+,n}\right).
}
\tag{12}
$$

Subtracting the zero-to-zero part is essential. It does not change its charge commutator, because $Q_{n,\alpha}P_{0,n}=P_{0,n}Q_{n,\alpha}=0$. The exact identity is

$$
J_{n,\alpha}^0=i[Q_{n,\alpha},G_n^0].
\tag{13}
$$

All products are the original closed-domain whole-kernel products from the quadratic Ward theorem. Alternatively (13) is first an identity of charge-graph forms, which is enough below.

Using (11) at $\nu=1/2$ gives the additional form bound

$$
\boxed{\displaystyle
|\langle u,G_n^0u\rangle|
\le\frac23\|V_{n,1/2}\|\,a_um_u.
}
\tag{14}
$$

To see this, move $H_n^{1/2}$ onto the positive input in
$\langle P_{+,n}u,f_nP_{0,n}u\rangle$ before applying Cauchy--Schwarz.
No spatial weight is commuted through a spectral projection. A zero-to-zero part in (12) would invalidate (14), which is why it was removed.

The operators $G_n^0$ preserve radius weights through order one. Their child columns consist of zero vectors and $f_n$ times zero vectors; the required moments have order at most three, strictly below $7/2$. There is no claim that they preserve the endpoint order $3/2$.

## 3. The required closure of the actual connection lemma

Fix the physical rank $n$, the intrinsic original floors, and the actual map in (7). Suppose a bounded even child future $G_s$ is an operator-norm limit of futures $G_s^{(j)}$ that satisfy the inherited connection lemma. Suppose also that each approximant is used identically on every compatible occurrence of that physical child. Then $G_s$ satisfies (9), with its own finite constants.

For reduced $u$, self-adjointness of the actual connection gives

$$
\begin{split}
&|\langle F_nu,i[K_{n,\alpha},G_s-G_s^{(j)}]F_nu\rangle|\\
&\qquad\le
2\|G_s-G_s^{(j)}\|\,
\|K_{n,\alpha}F_nu\|\,\|F_nu\|\\
&\qquad\le
2C_{n,R}\|G_s-G_s^{(j)}\|\,a_um_u.
\end{split}
\tag{15}
$$

Given $\epsilon>0$, first fix an approximant making the coefficient in (15) at most $\epsilon/2$. Apply the original connection lemma to this fixed approximant with coefficient $\epsilon/2$. Its second constant is finite, though no uniform bound as $j\to\infty$ is claimed. This proves (9) for $G_s$.

This extension is only a diagonal form statement on the actual reduced physical inputs. It does not assert the stronger asymmetric inverse-input version for every element of the closure. The diagonal statement is precisely what the new primitive induction uses.

### Why the new zero columns belong to this closure

Choose a smooth gauge-invariant radial child cutoff $\chi_L$ tending to one, and replace (12) by

$$
G_{n,L}^0=-\frac13\left(
P_{+,n}\chi_L f_nP_{0,n}
+P_{0,n}f_n\chi_LP_{+,n}\right).
\tag{16}
$$

The finite-dimensionality of the child zero kernel gives
$\|G_{n,L}^0-G_n^0\|\to0$.
The truncated output columns are compactly supported smooth physical columns, up to a finite whole-zero subtraction. The latter columns have the $3/2$ moment and ordinary derivative already used in the source. Thus every fixed $G_{n,L}^0$ has the required finite-column properties.

This approximation is made **in the child factor only**. Tensoring with arbitrary spectator centers or interacting children preserves its operator norm. The resulting operator on the full product need not be compact. On a fixed-rank finite forest, finite sums and compositions with the original bounded analysis/synthesis maps preserve operator-norm convergence; expand $P_+=I-P_0$ when identifying the finite-column class. The same approximation is used on every occurrence of each rank.

Consequently the finite recursions built from (12) lie in the closure used in (15). No compactness of spectator variables, new child spectral projection, or radius moment of the input is assumed.

## 4. Recursive second primitive and an infinitesimal remainder

Set the rank-one quantities to zero. Define, recursively on the same physical maps as (6),

$$
\boxed{\displaystyle
G_n=G_n^0+P_{+,n}F_n^*G_sF_nP_{+,n}.
}
\tag{17}
$$

On each canonical product $G_s$ is the ordinary even sum of the child $G_r$. Each $G_n$ is bounded, self-adjoint and even. The first-cut map is the common map for all sixteen charges, so $G_n$ can be chosen independent of $\alpha$.

The induction proves two properties:

$$
\boxed{\displaystyle
|\langle u,G_nu\rangle|\le C_n a_um_u,
}
\tag{18}
$$
$$
\boxed{\displaystyle
J_{n,\alpha}=i[Q_{n,\alpha},G_n]+Z_{n,\alpha},
\qquad Z_{n,\alpha}=P_{+,n}Z_{n,\alpha}P_{+,n},
}
\tag{19}
$$
$$
\boxed{\displaystyle
\forall\epsilon>0\quad\exists C_{n,\epsilon}<\infty:
\quad
|Z_{n,\alpha}[u,u]|
\le\epsilon a_um_u+C_{n,\epsilon}a_u^2.
}
\tag{20}
$$

Here $Z_{n,\alpha}$ is a self-adjoint odd charge-graph form. Its boundedness on the full Hilbert space is not asserted. All constants are finite at fixed rank and fixed original floors and can be chosen uniformly over the finite charge labels.

For (18), use (14), the complete allocation (7), and contraction of $F_n$. A child bound of the form $C a_um_u$ amplifies to an arbitrary Hilbert-valued spectator by Cauchy--Schwarz in the spectator components. Summing the finitely many child bounds and applying the canonical energy allocation gives the same type of bound on the reduced parent. The whole-parent zero term is already covered by (14).

The exact recursion for the remainder is

$$
\begin{split}
Z_{n,\alpha}={}&
P_{+,n}F_n^*Z_{s,\alpha}F_nP_{+,n}\\
&+iP_{+,n}F_n^*[K_{n,\alpha},G_s]F_nP_{+,n}\\
&+iP_{+,n}\left(
e_{n,\alpha}^*G_sF_n
-F_n^*G_se_{n,\alpha}\right)P_{+,n}.
\end{split}
\tag{21}
$$

It follows by substituting (19) on the proper children into (6) and using
$T_sF_n=F_nQ_n+K_nF_n+e_n$ on both legs. It is a weak charge-form identity. The even $G_s$ commutes with the free-center charge and with other-child charges, so its commutator with the total charge is exactly the graded sum of its child commutators. No charge is applied to the residual.

The three lines of (21) satisfy (20):

1. **Child remainder.** The diagonal infinitesimal estimate amplifies to entangled products by Cauchy--Schwarz, and then to reduced parent inputs by (7). The fixed finite number of children changes only the constants. Choose the child infinitesimal coefficients after accounting for that fixed allocation constant.
2. **Actual connection.** The future (17) belongs to the operator-norm closure in Section 3. Equation (15), followed by the source lemma for a fixed approximant, therefore gives exactly the needed diagonal infinitesimal estimate.
3. **Complete source.** The finite recursion (17) preserves radius weights through order one, because the original maps do and the new zero columns do. Thus

$$
\|B^{-1}G_sF_nu\|\le C_n\|B^{-1}F_nu\|\le C_na_u.
$$

Combining this with (8) bounds each diagonal source pairing by

$$
C_n\left(a_u+(a_um_u)^{1/2}\right)a_u
\le\epsilon a_um_u+C_{n,\epsilon}a_u^2.
\tag{22}
$$

The last inequality is Young's inequality. It needs neither a $3/2$ moment of $f_nP_{0,n}$ nor a derivative of $e_nu$.

This proves (20) and closes the induction. At rank two the proper children are rank one, so $G_2=G_2^0$ and $Z_{2,\alpha}=0$.

## 5. The strict two-sided primitive estimate

Put $P=P_n^+(e)=\mathbf1_{(0,e]}(H_n)$. Self-adjointness and (18) give

$$
\|PG_nP\|\le C_n\sqrt e.
$$

Since the charge preserves its own spectral interval, the bounded compression of the weak commutator satisfies

$$
\|P\,i[Q_{n,\alpha},G_n]P\|
\le2\sqrt e\,\|PG_nP\|
\le2C_ne.
\tag{23}
$$

Equation (20) likewise gives
$\|PZ_{n,\alpha}P\|\le\epsilon\sqrt e+C_{n,\epsilon}e$.
Therefore

$$
\boxed{\displaystyle
j_n(e):=e^{-1/2}\max_\alpha
\|P_n^+(e)J_{n,\alpha}P_n^+(e)\|
\longrightarrow0.
}
\tag{24}
$$

The order of choices is part of the argument. Fix the rank, original floors and tolerance; then fix the child-column approximants and the auxiliary comparison parameters in the original connection lemma. Send $e\downarrow0$ with those choices fixed, and only afterward send the tolerance to zero. There is no energy-dependent change of the actual physical maps or hidden uniform bound on the approximation constants.

This is the exact estimate missing from the preceding cubic-column calculation. It is a two-sided compressed form estimate. The stronger assertion
$\|\mathbf1_{(h,\infty)}(H_r)Q_r ZP_n^+(e)\|=o(\sqrt e)$
for every actual prefix is not used or proved. The bounded commutator and its diagonal infinitesimal remainder supply the needed cancellation without controlling that full high-energy row.

## 6. The whole curvature column at the cubic endpoint

The preceding
[cubic logarithmic calculation](https://github.com/TheorySwampland/research-atlas-cache/blob/a8280b26460ecfacf949439fa66c53cbcd6ff647/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-compatible-range-transverse-current/work/cubic-logarithmic-curvature-column.md)
kept a general positive regularizer $0<\rho\le e$. Its ordered positive-input estimates from (5) were

$$
\begin{split}
\|P_n(e)M_{n,\alpha}P_n(e)
(H_n+\rho)^{-1/2}P_n(e)\|
\le{}&\vartheta_n(e)
+C_n(\sqrt e+e\rho^{-1/4})\\
&+j_n(e)(e^{3/2}\rho^{-1/2}+e)\\
&+\frac{\kappa_n(e)}3
(e^{3/2}\rho^{-1/2}+e),
\end{split}
\tag{25}
$$

where $\vartheta_n(e)\to0$ is the original remainder modulus and
$\kappa_n(e)=\|P_n^+(e)f_nP_{0,n}\|\to0$.
This formula contains both whole-zero cross orientations. It is not a positive-input-only estimate or a pure inverse column touching zero.

Set $\rho=e^3$. The two potentially limiting terms become
$e\rho^{-1/4}=e^{1/4}$ and $e^{3/2}\rho^{-1/2}=1$.
Equation (24) now makes every term on the right of (25) tend to zero, proving (1). Conjugating the square of the bounded inverse-input column by $(H_n+e^3)^{1/2}$ on the bounded spectral interval proves (2).

For (3), retain an arbitrary infinitesimal coefficient in (20) and in the original remainder form. They give
$j_n(e)\le\epsilon+C_{n,\epsilon}\sqrt e$ and
$\vartheta_n(e)\le\epsilon+C'_{n,\epsilon}\sqrt e$.
Equation (11) at $\nu=1/2$ gives $\kappa_n(e)=O_n(\sqrt e)$. Choose the infinitesimal coefficients first and absorb the remaining powers into $e^{1/4}$. This gives (3) without asserting any rate for the dependence on $n$ or on $\delta$.

The pure column $P_n(e)M_{n,\alpha}P_n^+(h)H_n^{-1/2}$ is still a different assertion. In particular the proper-child zero-channel obstruction in the pinned source is not removed by the positive regularizer $e^3$.

## 7. A stronger whole-zero rate and the rank-two quartic floor

The same reduced inverse input gives more than compactness of $f_nP_{0,n}$. From (11), for every $0\le\nu<3/4$,

$$
P_n^+(e)f_nP_{0,n}
=P_n^+(e)H_n^\nu V_{n,\nu},
$$

so

$$
\kappa_n(e)\le e^\nu\|V_{n,\nu}\|,
\qquad
\kappa_n(e)=o_n(e^\nu).
\tag{26}
$$

For the strict statement, $V_{n,\nu}$ has finite rank and positive spectral range; hence $\|P_n^+(e)V_{n,\nu}\|\to0$. This compactness is again only in the child Hilbert space. Its uniform operator-norm consequence amplifies to arbitrary spectators without asserting compactness of their product.

The original whole-kernel Ward identity then gives

$$
\boxed{\displaystyle
\|P_n(e)M_{n,\alpha}P_{0,n}\|
\le\frac13\|V_{n,\nu}\|e^{3/2+\nu},
\qquad 0\le\nu<3/4.
}
\tag{27}
$$

Its adjoint inverse-energy orientation is bounded by
$\|V_{n,\nu}\|e^{1+\nu}/3$.
The endpoint $\nu=3/4$ is not supplied, because it would require the excluded whole-kernel moment at order $7/2$.

The pinned
[rank-two positive-input column](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/rank-two-curvature-energy-column.md), equation (2), states

$$
\|P_2(e)M_{2,\alpha}P_2^+(h)H_2^{-1/2}\|
\le C_2\sqrt e,\qquad 0<h\le e.
\tag{28}
$$

For any positive regularizer, its positive-input part is no larger. With $\rho=e^\beta$, (27)--(28) give the evaluated full-column estimate

$$
\boxed{\displaystyle
\|P_2(e)M_{2,\alpha}P_2(e)
(H_2+e^\beta)^{-1/2}P_2(e)\|
\le C_2\sqrt e+
\frac13\|V_{2,\nu}\|e^{3/2+\nu-\beta/2}.
}
\tag{29}
$$

Every $3\le\beta<9/2$ permits a choice
$(\beta-3)/2<\nu<3/4$, so its full column tends to zero.
For $\beta=4$, choose $\nu=1/2+\gamma$ with $0<\gamma<1/4$; equation (29) proves the concrete rate (4).

Equivalently, retaining the exact zero-input location before applying Cauchy--Schwarz gives the rank-two square

$$
\boxed{\displaystyle
\bigl(P_2(e)M_{2,\alpha}P_2(e)\bigr)^2
\le2C_2^2eH_2
+\frac29\|V_{2,\nu}\|^2e^{3+2\nu}P_{0,2},
\qquad \nu<3/4.
}
\tag{30}
$$

This improves the previously displayed $e^3P_{0,2}$ ground debit by an actual spectral power. It is not a new qualitative dimer-current deletion: that deletion was already established in the source. No assertion at the endpoint $\beta=9/2$ is made.

## 8. An explicit calibration of the positive point gap

The accepted [physical weak virial theorem, equations (4)--(5)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/physical-virial-domain.md) applies to every physical point eigenvector of the original operator, without a position-moment or primitive-domain assumption. For $H_n\psi=e\psi$, $\|\psi\|=1$, it gives
$\operatorname{Re}M_{n,\alpha}[Q_{n,\alpha}\psi,\psi]=e/3$.
Both vectors remain in the same energy eigenspace, and the signed form is the original charge-graph extension. Thus (3), applied at that exact $e\le1$, implies

$$
\boxed{\displaystyle
\frac13\le
\bigl(\delta+k_n^{(3)}(\delta)e^{1/4}\bigr)\sqrt{1+e^2}.
}
\tag{31}
$$

One can equivalently use the exact multiplet current $q/3$. Neither argument assumes $M\psi\in L^2$ or an absolutely integrable curvature density.

Enlarge $k_n^{(3)}(\delta)$ to at least one if necessary. For any fixed
$0<\delta<1/(3\sqrt2)$, define

$$
\boxed{\displaystyle
e_{n,\delta}^{\rm gap}
=\min\left\{1,
\left(\frac{1/(3\sqrt2)-\delta}{k_n^{(3)}(\delta)}\right)^4\right\}.
}
\tag{32}
$$

Since $\sqrt{1+e^2}\le\sqrt2$ for $e\le1$, equation (31) excludes every positive point eigenvalue in $(0,e_{n,\delta}^{\rm gap})$. This covers all physical point multiplets and individual physical eigenvectors, not merely primitive-domain or finite-moment states. The qualitative existence of a fixed-rank point gap was already proved in the source; (32) is its explicit expression in the new cubic-column calibration.

For a hypothetical increasing-rank witness with
$2N_j e_j\to\mu^2\in(0,\infty)$, equation (31) also gives, for every fixed $0<\delta<1/3$,

$$
\boxed{\displaystyle
\liminf_{j\to\infty}
\frac{k_{N_j}^{(3)}(\delta)}{N_j^{1/4}}
\ge
\left(\frac2{\mu^2}\right)^{1/4}
\left(\frac13-\delta\right)>0.
}
\tag{33}
$$

Thus a bound $k_N^{(3)}(\delta)=o(N^{1/4})$ for one such fixed $\delta$ would exclude that mass limit. No such upper growth bound is supplied here. These coefficients belong to the new cubic column; they are not identified with the different coefficients in the source's older $e^2$ calibration.

## 9. Growing-rank relevance and remaining boundary

For a product of children, (2) can be squared with the original odd grading before total-energy compression. Its regularizing count term is now
$\sum_a e^3$, rather than $\sum_a e^3\log(2/e)$.
At the mass scale $e\asymp N^{-1}$ with at most $N/2$ interacting leaves this is $O(N^{-2})$. The theorem supplies the exact endpoint column needed for such future ordered source or channel calculations.

It does not prove uniformity of $\eta_n^{(3)}$, $k_n^{(3)}$, the new even primitive, or the remainder constants at growing rank. The reduced Hardy constants, whole-kernel moments and original coherent connection constants remain intrinsic inputs. Enlarging an external forest floor does not control them. The preceding pure calibration-energy lower bound therefore remains a real, unresolved condition on any hypothetical massive point sequence.

The substantive advance here is the extra bounded even primitive and the resulting exact cubic column, together with the quantitative whole-zero and rank-two quartic consequences. No new numerical calculation, example, rank scan, numerical spectrum, or routine certificate is used. The original physical realization, all zero-kernel multiplicities, all sixteen charges, and the noncommuting actual extraction maps remain in scope. The original increasing-rank positive point-spectrum problem remains open.

# Occupied-scale localization from a Cartan Hardy inequality

Date: 2026-10-31 (Asia/Shanghai). Status: new analytic consequences of the retained positive-current budget, conditional only on the explicitly imported current representation and budget below. A dyadic family of finite Heisenberg subalgebras gives a uniform logarithmic inverse-grade estimate at the full scale \((gL)^2\). For the SU(2) sign-reduced tangent family, this also makes the **unweighted** opposite-sign pair measure tight at that scale. The exact covariant-frequency relation then puts every rescaled subsequential measure on the positive diagonal, reducing its annular response to one positive measure. A positive mass response is equivalent to a positive weighted pairing on some fixed occupied-scale annulus. The annular lower bound remains unproved. No positive string-tension coefficient or sine law is asserted.

## Input and increment

The reference is pinned to commit [`dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81`](https://github.com/TheorySwampland/adjoint-qcd2/tree/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81). Its revised problem uses the shifted sector convention \(p(r_0)=s_N+k\). This note concerns that revised problem, not the superseded bare-reference candidate still copied in the working repository's read-only `problem.md`.

The imported inputs are:

1. The positive-energy current representation and scalar-current amplitude of [mass-saturation.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/mass-saturation.md).
2. The actual retained low-current budget, including the inherited gauge domain, from [current-occupation.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/current-occupation.md) and equations (2)–(3) of [occupation-coherence.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/occupation-coherence.md).
3. For the pair-measure application only: the actual neutral sign reduction in [sign-coherence.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/sign-coherence.md), and the exact opposite-sign identities and pair moment in [cross-sign-affinity.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/cross-sign-affinity.md).

These source derivations are research inputs, not newly certified baseline theorems. The argument below proves a new implication from them and does not repeat their continuum construction.

The previous grade estimate excluded probabilities at grades \(K^\theta\) for \(\theta<1\), where \(K\asymp gL\), while the mean grade is of order \(K^2\). The new estimate covers every \(\theta<2\) and gives two-sided tightness on the scale \(K^2\). It supplies information about most of the state, rather than only a large mean that could be carried by a rare tail. It does not imply concentration on one grade.

## Retained current budget

Let \(X(h)\) be a scalar-current Hilbert–Schmidt section in the inherited holonomy domain, normalized by

\[
\int d\mu(h)\,\operatorname{Tr}X(h)^\dagger X(h)=1.
\tag{1}
\]

The positive neutral tangent class may be taken grade diagonal, \(X\geq0\) and \([X,L_0]=0\). The shell estimate itself will not require positivity or grade diagonality. The trace in every formula retains all unselected current modes and all other multiplicities.

Write \(\kappa_N=N/2\) for the affine central coefficient in the reference normalization. For one normalized Cartan color \(H\),

\[
[J_n^H,J_{-m}^H]=\kappa_N n\,\delta_{nm}I,
\qquad [L_0,J_n^H]=-nJ_n^H.
\tag{2}
\]

The nonzero Cartan frequencies are unshifted by the Cartan holonomy. The retained electric estimate is

\[
\mathcal Q_K(X):=
\int d\mu(h)\sum_{n=2}^{K}\frac{1}{n^2}
\sum_a\|[J_n^a,X(h)]\|_2^2
\leq C_{\mathrm{soft}},
\qquad K=K_L\asymp_N gL.
\tag{3}
\]

This is a dimensionless budget. In the physical Hamiltonian it occurs multiplied by a fixed rank-dependent multiple of \(g^2L\); it is not a statement that the infinite raw electric form is finite. Only modes through the fixed physical scale represented by \(K_L\) are used. The same source stability estimate gives, on the bounded-density class,

\[
\int d\mu(h)\operatorname{Tr}(X^2L_0)\leq C_N(1+K^2).
\tag{4}
\]

On the Hilbert–Schmidt space define the positive superoperator

\[
\mathscr L=I+L_0^{\mathrm L}+L_0^{\mathrm R},
\qquad L_0^{\mathrm L}X=L_0X,
\quad L_0^{\mathrm R}X=XL_0.
\tag{5}
\]

For grade-diagonal \(X\), its spectral measure under \(\mathscr L\) is precisely the ordinary one-point grade measure under \(1+2L_0\). Keeping the superoperator notation until the final step makes the proof valid for arbitrary Hilbert–Schmidt vectors.

## One shell and its full spectator

Fix an integer \(R\geq2\), and select the shell

\[
I_R=\{R+1,\ldots,2R\},\qquad d=|I_R|=R.
\tag{6}
\]

For \(n\in I_R\) set \(a_n=J_n^H/\sqrt{\kappa_N n}\). These are \(d\) independent oscillator annihilators. A positive-energy current representation restricted to this finite Heisenberg algebra has the decomposition

\[
\mathcal H_{\mathrm{cur}}\simeq\mathcal F(\mathbb C^d)\otimes\mathcal E_R.
\tag{7}
\]

Here \(\mathcal E_R\) retains the entire complement. One can construct (7) directly on the dense finite-energy core: repeated lowering terminates, the joint annihilator kernel is the multiplicity space, and the CCR give the normalized orthogonal creation basis. No truncation of the complement is made.

Since lowering by \(a_n\) decreases \(L_0\) by \(n\), positivity of the residual energy on that joint kernel gives

\[
L_0\geq\sum_{n\in I_R}n a_n^\dagger a_n.
\tag{8}
\]

Consequently, on the Hilbert–Schmidt space, with \(N_{I}^{\mathrm L/R}=\sum_{n\in I_R}(a_n^\dagger a_n)^{\mathrm L/R}\),

\[
\mathscr H_R:=N_I^{\mathrm L}+N_I^{\mathrm R}+dI
\leq R^{-1}\mathscr L+RI.
\tag{9}
\]

The harmless \(I\) in \(\mathscr L\) ensures strict positivity. The use of \(n\geq R\) in (9) deliberately weakens the actual \(n\geq R+1\).

Apply the unitary Wigner transform only to the selected oscillator factor. A Hilbert–Schmidt vector becomes a function

\[
\psi_X:\mathbb R^{2d}\longrightarrow\mathcal S_2(\mathcal E_R).
\tag{10}
\]

The normalization of the transform is chosen to preserve the Hilbert–Schmidt norm. With \(x\in\mathbb R^{2d}\), the exact oscillator identities are

\[
\sum_{n\in I_R}\|[a_n,X]\|_2^2
=\frac12\int\|\nabla\psi_X(x)\|^2\,dx,
\tag{11}
\]

\[
\mathscr H_R\ \longleftrightarrow\ |x|^2-\frac14\Delta_x.
\tag{12}
\]

For example, (11) follows from \(a=(q+ip)/\sqrt2\), \([q,X]\leftrightarrow i\partial_p\psi_X\), and \([p,X]\leftrightarrow-i\partial_q\psi_X\). The two commutator derivations commute, so their mixed imaginary term vanishes. Formula (12) is the Weyl transform of the left-plus-right number operator plus \(d\).

The transform does not take an expectation over the environment, replace it by a product state, or make a finite-dimensional compression. The function in (10) is Hilbert-space valued throughout.

## Vector-valued Hardy estimate

For any Hilbert-space-valued smooth function in dimension \(D>2\), integration by parts and Cauchy–Schwarz give

\[
(D-2)\int\frac{\|\psi\|^2}{|x|^2}
=-2\operatorname{Re}\int
\left\langle\psi,\frac{x}{|x|^2}\cdot\nabla\psi\right\rangle
\leq2\left(\int\frac{\|\psi\|^2}{|x|^2}\right)^{1/2}
\left(\int\|\nabla\psi\|^2\right)^{1/2}.
\]

Thus

\[
\int\|\nabla\psi\|^2
\geq\frac{(D-2)^2}{4}
\int\frac{\|\psi\|^2}{|x|^2}.
\tag{13}
\]

The proof begins with support away from the origin; form closure gives the general inequality. With \(D=2d=2R\), (11) yields the factor \((R-1)^2/2\). Moreover \(|x|^2\leq\mathscr H_R\) as positive forms by (12), so inverse monotonicity, first with a positive regularization and then by monotone convergence, gives

\[
\sum_{n\in I_R}\|[a_n,X]\|_2^2
\geq\frac{(R-1)^2}{2}
\langle X,\mathscr H_R^{-1}X\rangle.
\tag{14}
\]

This is the point at which the number of simultaneously retained Cartan modes matters. A one-oscillator uncertainty estimate would not have the factor of order \(R^2\).

Define the one-Cartan shell budget

\[
\mathcal Q_{I_R}^H(X)=
\int d\mu(h)\sum_{n=R+1}^{2R}
\frac{\|[J_n^H,X(h)]\|_2^2}{n^2}.
\tag{15}
\]

Since \(n\leq2R\), equations (9) and (14) imply

\[
\begin{aligned}
\mathcal Q_{I_R}^H(X)
&\geq\frac{\kappa_N}{2R}\frac{(R-1)^2}{2}
\langle X,\mathscr H_R^{-1}X\rangle\\
&\geq\frac{\kappa_N(R-1)^2}{4}
\langle X,(\mathscr L+R^2)^{-1}X\rangle.
\end{aligned}
\tag{16}
\]

All inner products on the last line include the holonomy integral. In particular,

\[
\boxed{
\mathcal Q_{I_R}^H(X)
\geq\frac{\kappa_N}{16}
\left\langle X,\frac{R^2}{\mathscr L+R^2}X\right\rangle,
\qquad R\geq2.
}
\tag{17}
\]

This is an inequality for a finite set of genuine current modes. It holds fiberwise with a constant independent of the holonomy, and therefore integrates against the actual Haar density. Selecting one Cartan component on a fundamental alcove causes no change of the gauge domain: the complete color-summed budget (3) dominates that component there, and no new boundary condition or global Cartan observable is introduced. The inherited radial form is untouched.

## Logarithmic localization at the occupied scale

Take disjoint shells \(R=2^j\), \(j=1,\ldots,J\), with

\[
2^{J+1}\leq K<2^{J+2}.
\]

For \(t\geq1\), the increasing function \(4^s/(t+4^s)\) obeys

\[
\sum_{j=1}^J\frac{4^j}{t+4^j}
\geq\int_0^J\frac{4^s}{t+4^s}\,ds
=\frac{\log(t+4^J)-\log(t+1)}{\log4}.
\tag{18}
\]

Using \(K^2<16\cdot4^J\) and \((t+1)/t\leq2\),

\[
\log(1+K^2/t)
\leq\log32+(\log4)
\sum_{j=1}^J\frac{4^j}{t+4^j}.
\tag{19}
\]

Sum (17), use that the shells are disjoint and are contained in (3), and apply spectral calculus to (19). The result is

\[
\boxed{
\left\langle X,\log\left(1+\frac{K^2}{\mathscr L}\right)X\right\rangle
\leq\log32+\frac{16\log4}{\kappa_N}\mathcal Q_K(X).
}
\tag{20}
\]

The constants are not optimized. Equation (20) is uniform in circumference and retains the full side environment. The shell derivation uses only finite-mode forms; monotone closure and the bounded right side extend it to the stated current form domain.

For normalized grade-diagonal positive amplitudes let \(\mu_X\) be the probability law of \(\mathscr L=1+2L_0\). With

\[
C_*=\log32+\frac{16\log4}{\kappa_N}C_{\mathrm{soft}},
\]

equation (20) immediately gives

\[
\boxed{
\mu_X\{\mathscr L\leq\eta K^2\}
\leq\frac{C_*}{\log(1+\eta^{-1})},
\qquad\eta>0.
}
\tag{21}
\]

In particular, for every fixed \(\varepsilon>0\),

\[
\mu_X\{\mathscr L\leq K^{2-\varepsilon}\}
\leq\frac{C_*}{\log(1+K^\varepsilon)}
\longrightarrow0.
\tag{22}
\]

This extends the previous growing-cutoff escape from exponents below one to every exponent below two. The previous \(O(\log^{-2}K)\) estimate for a **fixed** grade cutoff on actual ground states remains stronger in that narrower regime and is not superseded.

Combining (4) and (21) gives

\[
\mu_X\{\mathscr L\geq AK^2\}\leq\frac{C}{A},
\qquad
\mu_X\{\mathscr L\leq\eta K^2\}
\leq\frac{C_*}{\log(1+\eta^{-1})}.
\tag{23}
\]

Thus the laws of \(\mathscr L/K^2\) are tight on the open interval \((0,\infty)\): for any prescribed error, a fixed compact interval \([\eta,A]\) contains all but that error for every sufficiently large circumference. Broad distributions on that interval are allowed.

There is also a geometric-mean statement. Since
\(\log(1+K^2/t)\geq2\log K-\log t\), Jensen's inequality and (4) yield

\[
2\log K-C_*
\leq\int\log\mathscr L\,d\mu_X
\leq2\log K+C.
\tag{24}
\]

The geometric mean, as well as the already controlled arithmetic mean, therefore has order \(K^2\).

## Consequence for the SU(2) opposite-sign pair measure

Now specialize to the neutral sign-reduced tangent amplitude supplied by the reference. After its controlled treatment of the isolated low-grade crossing, write

\[
Z=A+B,\qquad A=P_+AP_+\geq0,\quad B=P_-BP_-\geq0,
\quad AB=0,
\quad\|A\|_2^2+\|B\|_2^2=1.
\tag{25}
\]

The branches are exchanged by the physical center, commute with the covariant supercharge \(G_h\) on their sign blocks, and their positive sum is neutral and tangent. Its density is \(Z^2=A^2+B^2\). Equations (20)–(23) therefore apply to this actual one-point density. If the crossing removal leaves a normalization tending to one, renormalize (25); all limiting statements below are unchanged.

At a fixed physical fermion band \(Q\), with \(Q/g\) fixed, use the positive pair measure of the reference:

\[
d\nu_{Q,L}(u,v)=
\sum_{F\text{ in band}}w_F
\operatorname{Tr}\bigl(AE_uF E_{-v}B F^\dagger\bigr),
\qquad u,v>0.
\tag{26}
\]

The notation retains holonomy integration and both mode orientations. The band has \(D_Q\leq C_QK\) bounded CAR operators, with \(0\leq w_F\leq C\) and \(\|F\|\leq C\). Define

\[
\Gamma_{Q,L}=\int d\nu_{Q,L},\qquad
\mathcal W_{Q,L}=\int\frac{d\nu_{Q,L}}{(u+v)^2}.
\tag{27}
\]

The first is the unweighted cross mass affinity. The exact reference identity relates the second to the radial-plus-current cross energy. That identity is not needed for the following tail estimate.

Let \(E_r=\mathbf1_{G_h^2\leq r}\). On each fiber, for one band operator,

\[
\begin{aligned}
\operatorname{Tr}(AE_rF E_rBF^\dagger)
&\leq\|F\|^2\|AE_r\|_2\|BE_r\|_2\\
&\leq\frac{\|F\|^2}{2}
\operatorname{Tr}\bigl[(A^2+B^2)E_r\bigr].
\end{aligned}
\tag{28}
\]

This is Hilbert–Schmidt Cauchy–Schwarz; commutation of the branches with \(G_h\) legitimizes the positive spectral restrictions. Restricting (26) to \(u^2+v^2\leq r\) restricts both endpoints to \(E_r\), so the nonnegative measure is bounded by the sum of (28).

The reference covariant-square estimate gives \(1+L_0\leq C(1+G_h^2)\), uniformly on the alcove. Hence (21), followed by (28), proves, for fixed \(\eta>0\),

\[
\boxed{
\limsup_{L\to\infty}\frac1K
\nu_{Q,L}\{u^2+v^2\leq\eta K^2\}
\leq\frac{C_Q}{\log(1+c/\eta)}.
}
\tag{29}
\]

The isolated crossing contributes only to this already controlled low-grade region. No inverse of \(G_h\) is used in (28)–(29).

At the upper end, the reference pair-moment estimate, its equation (16), gives

\[
\int(u+v)^2\,d\nu_{Q,L}\leq C_QK^3.
\tag{30}
\]

Since \((u+v)^2\geq u^2+v^2\),

\[
\boxed{
\frac1K\nu_{Q,L}\{u^2+v^2\geq AK^2\}
\leq\frac{C_Q}{A}.
}
\tag{31}
\]

Thus the **finite measures** \(K^{-1}\nu_{Q,L}\), expressed in the scaled pair variable \((u^2+v^2)/K^2\), have uniformly controlled mass and are tight away from both zero and infinity. They need not have a positive limiting total mass; that is precisely the unresolved mass-response question.

## An annular conductance criterion

For fixed \(0<\eta<A<\infty\), define the dimensionless annular weighted affinity

\[
\mathcal C_{Q,L}(\eta,A)
=K\int_{\eta K^2\leq u^2+v^2\leq AK^2}
\frac{d\nu_{Q,L}(u,v)}{(u+v)^2}.
\tag{32}
\]

On that annulus,
\(\eta K^2\leq(u+v)^2\leq2AK^2\). Therefore

\[
\eta\,\mathcal C_{Q,L}(\eta,A)
\leq\frac{\Gamma_{Q,L}}K,
\tag{33}
\]

and, using (29)–(31),

\[
\limsup_{L\to\infty}
\left[\frac{\Gamma_{Q,L}}K-2A\,\mathcal C_{Q,L}(\eta,A)\right]
\leq\frac{C_Q}{\log(1+c/\eta)}+\frac{C_Q}{A}.
\tag{34}
\]

As a result,

\[
\boxed{
\liminf_{L\to\infty}\frac{\Gamma_{Q,L}}K>0
\quad\Longleftrightarrow\quad
\text{for some fixed }0<\eta<A<\infty,
\ \liminf_{L\to\infty}\mathcal C_{Q,L}(\eta,A)>0.
}
\tag{35}
\]

For the forward direction choose \(\eta\) small and \(A\) large enough that the right side of (34) is below half the positive lower bound. The reverse direction is (33). Since \(K\asymp gL\), the left side is equivalent to a positive cross mass density at fixed \(g\), up to the fixed source normalization.

Equation (35) removes a separate **unweighted** pair-localization requirement: that localization now follows from the actual current budget. It leaves one concrete dynamical target, a positive conductance in a fixed occupied-scale annulus. The exact overall cross-energy identity alone controls the uncut \(\mathcal W\), not the quantity in (32).

## The limiting pair measure is diagonal

There is a further exact restriction on the two spectral variables. In the source convention,

\[
G_h^2=L_0-hJ_0^3+\frac{h^2}{2}-\frac1{16},
\qquad [G_h^2,F_\lambda]=-\lambda F_\lambda.
\tag{36}
\]

Here \(\lambda\) is the actual covariant frequency of the Cartan or root fermion mode, including its holonomy shift. On a nonzero block \(E_uF_\lambda E_{-v}\), equation (36) gives

\[
u^2-v^2=-\lambda.
\tag{37}
\]

The sign on the right depends on the chosen mode orientation; its magnitude does not. For the fixed physical band used in (26), \(|\lambda|\leq C_QK\). Thus every point in the support of its positive pair measure satisfies

\[
|u^2-v^2|\leq C_QK.
\tag{38}
\]

This remains true for a smooth compactly supported physical cutoff: the band is a nonnegative scalar spectral multiplier of covariant frequency, so its smoothing changes the weights without mixing eigenmodes. The Cartan zero mode has \(\lambda=0\); the finitely shifted root zero modes also satisfy (38). A filter with noncompact frequency tails would require a separate bound for those tails and is not included in this statement.

Let the rescaled finite measure on the closed quadrant be

\[
\vartheta_{Q,L}
=\left[(u,v)\mapsto(u/K,v/K)\right]_*\left(K^{-1}\nu_{Q,L}\right).
\tag{39}
\]

Its total mass is \(\Gamma_{Q,L}/K\leq C_Q\), by the bounded CAR modes and (28) without the spectral cutoff. Equation (31) gives tightness at infinity, so every sequence \(L_j\to\infty\) has a subsequence on which \(\vartheta_{Q,L_j}\) converges weakly as a finite measure on \([0,\infty)^2\). Equation (38) puts its support in \(|x^2-y^2|\leq C_Q/K\). Every limit is therefore supported on \(x=y\). Equation (29), followed by \(\eta\downarrow0\), excludes an atom at the origin. Hence each subsequential limit has the unique representation

\[
\boxed{
\vartheta_Q=\iota_*\mu_Q,
\qquad \iota(s)=(s,s),
\qquad \mu_Q\text{ a finite positive measure on }(0,\infty).
}
\tag{40}
\]

The zero measure is allowed. Neither the subsequential measure nor its total mass is asserted independent of the chosen tangent family or subsequence. Weak finite-measure convergence and tightness give

\[
\lim_{j\to\infty}\frac{\Gamma_{Q,L_j}}{K_{L_j}}
=\mu_Q((0,\infty)).
\tag{41}
\]

On a fixed occupied annulus \(\eta\leq x^2+y^2\leq A\), the support is quantitatively close to the diagonal:
\(|x-y|\leq C_Q/(K\sqrt\eta)\). Thus the two supercharge magnitudes coincide at leading occupied scale, even though their signs are opposite and their exact finite-volume squares differ by the nonzero physical mode frequency.

For any \(\phi\in C_c((0,\infty))\), the function
\(\phi(x^2+y^2)/(x+y)^2\), extended by zero near the origin, is continuous and compactly supported on the quadrant. Equations (39)–(40) therefore imply

\[
\boxed{
\lim_{j\to\infty}K_{L_j}
\int\frac{\phi((u^2+v^2)/K_{L_j}^2)}{(u+v)^2}\,d\nu_{Q,L_j}
=\int_{(0,\infty)}\frac{\phi(2s^2)}{4s^2}\,d\mu_Q(s).
}
\tag{42}
\]

In particular, if \(\mu_Q\) has no atom at either \(\sqrt{\eta/2}\) or \(\sqrt{A/2}\), the sharp annular quantity in (32) satisfies

\[
\lim_{j\to\infty}\mathcal C_{Q,L_j}(\eta,A)
=\int_{\sqrt{\eta/2}\leq s\leq\sqrt{A/2}}
\frac{d\mu_Q(s)}{4s^2}.
\tag{43}
\]

There are at most countably many excluded endpoint values. Smooth annular cutoffs in (42) avoid this qualification. The diagonal conclusion reduces the residual occupied-scale two-variable profile to a one-variable positive measure, but it does not supply positive mass for that measure. Equations (42)–(43) also do not extend automatically to the uncut inverse-square integral.

## Remaining boundary

The logarithmic estimate does not make the inverse-square weight uniformly integrable. A vanishing amount of unweighted pair mass at a scaled radius tending to zero can still carry a nonvanishing inverse-weighted moment. Consequently a lower bound on \(K\mathcal W_{Q,L}\) by itself does **not** imply (35), even after (29). One must bound the annular quantity or otherwise control that inverse-weighted low tail. This distinction also prevents the known small total cross energy from being interpreted as a vanishing mass density.

No fermion Gram was extracted by taking a square root of a current Gram. The proof uses the Cartan CCR to constrain the grade distribution, then only positivity and boundedness of the actual fermion modes to transfer that constraint to the unweighted pair measure. The source's all-rank sine profile, positive bulk coefficient, and sector separation remain open.

The immediate continuation is to test the annular form (32) against the actual tangent/ground equation or a controlled current channel at fixed physical time. The global current occupation and finite-circle faithfulness need not be rederived for that purpose.

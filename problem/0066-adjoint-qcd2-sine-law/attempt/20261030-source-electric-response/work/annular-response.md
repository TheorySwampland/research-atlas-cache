# Fractional inverse-grade control on the actual SU(2) current ground

Date: 2026-10-31 (Asia/Shanghai). Status: a new weighted ground-equation estimate, conditional on the reference's current construction and stability form. For every \(0<\beta<1\), the actual positive current ground has an occupied-scale negative moment of order \(\beta\), uniformly in circumference. Its canonical supercharge-sign reduction inherits that estimate. The resulting pair measure has a polynomial lower-tail bound, improving the preceding logarithmic bound. A separate annihilator-energy estimate gives a polylogarithmic total energy splitting for those specific neutral and odd-center sign combinations. None of these upper estimates supplies the required positive annular affinity.

## Input and scope

The reference remains [`dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81`](https://github.com/TheorySwampland/adjoint-qcd2/tree/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81). The argument imports its actual massless SU(2) current representation, common physical-local scalar convention, and inherited gauge domain. In particular it uses:

* [current-cone.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/current-cone.md) for the positive current ground;
* [current-occupation.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/current-occupation.md), [occupation-coherence.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/occupation-coherence.md), and [current-saturation.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/current-saturation.md) for the actual retained-current coercivity and hard-tail form domain;
* [supercharge-support.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/supercharge-support.md), [sign-coherence.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/sign-coherence.md), and [cross-sign-affinity.md](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/cross-sign-affinity.md) for the covariant square, actual sign instrument, and cross-form identity.

These are imported research results, not independently recertified theorems. The new argument combines their ground equation with the Cartan Hardy inequality proved in [mass-coherence.md](mass-coherence.md). It does not replace the stipulated gauge Hamiltonian by a finite-mode model.

The exact-ground qualification is substantive. Arbitrary states with excess energy density tending to zero are not shown to obey the negative-moment estimate below. The sign family considered later is the specific actual tangent family obtained from the exact current ground by the reference's instrument.

## Covariant weight

Fix \(g>0\), write

\[
s_L=g^2L,\qquad K=K_L\asymp gL,
\qquad h_L=H_{0,L}^{\mathrm{loc}}-E_*(L)\geq0,
\tag{1}
\]

and let \(X_L(h)\geq0\) be the normalized exact current ground. The trace and inner product below include the actual Haar-weighted holonomy integral. The ground is Cartan neutral and grade diagonal, so

\[
h_LX_L=0,\quad \|X_L\|_2=1,
\quad [X_L,L_0]=[X_L,J_0^3]=0.
\tag{2}
\]

The reference massless Ramond chart has zero radial connection and fixed canonical current modes, as specified at the start of current-saturation.md. The ordinary holonomy derivative below uses that actual chart; it does not discard a massive-frame Berry connection.

Use the actual covariant square

\[
D_h=1+G_h^2
=1+L_0-hJ_0^3+\frac{h^2}{2}-\frac1{16},
\qquad 0\leq h\leq1.
\tag{3}
\]

Its addition of one avoids the isolated zero crossing. The source center intertwiner obeys \(SD_{1-h}S^\dagger=D_h\). Thus scalar functions of \(D_h\) define center-covariant multipliers on the inherited domain; an affine-grade cutoff alone would not have this property.

The zero-current Sugawara bound gives \(|J_0^3|\leq C\sqrt{1+L_0}\). Consequently

\[
c(1+L_0)\leq D_h\leq C(1+L_0),
\qquad
|\partial_hD_h|=|h-J_0^3|\leq C D_h^{1/2},
\tag{4}
\]

uniformly in the alcove. All operators in (3)–(4) commute. For \(0\leq\beta<1\) set

\[
f_\beta(D)=D^{-\beta/2},\qquad
Y_\beta=f_\beta(D_h)X_L,
\qquad
Z_L(\beta)=\|Y_\beta\|_2^2
=\operatorname{Tr}(X_L^2D_h^{-\beta}).
\tag{5}
\]

The multiplier preserves positivity, grade and Cartan diagonality, and the neutral center condition. In particular,

\[
|\partial_h f_\beta(D_h)|
\leq C\beta D_h^{-1/2}f_\beta(D_h).
\tag{6}
\]

## A weighted current-block estimate

At fixed holonomy, label the joint finite-dimensional \((L_0,J_0^3)\) blocks by \(v\), and let \(d_v\geq1\) be the eigenvalue of \(D_h\) on the block. A Cartan or root current mode has an exact covariant frequency \(\lambda\), with

\[
[D_h,J_\lambda]=-\lambda J_\lambda.
\tag{7}
\]

Hence its block from \(w\) to \(v\) is zero unless \(d_w-d_v=\lambda\). The mode frequencies belong to finitely many integer grids shifted by \(h\), including the finitely many soft modes. For each input block and each current direction there is only one output block. The number of directions at any integer frequency is bounded independently of the grade and circumference.

Sugawara and the affine commutator give the standard annihilation/creation bounds on a finite-energy block. Together with (4), they imply

\[
\|J_{\lambda,vw}\|^2
\leq C\max(d_v,d_w).
\tag{8}
\]

For a nonzero Fourier mode, this follows by bounding an annihilator by \(CL_0\), and its adjoint by \(C(L_0+|n|+1)\); here \(|n|\leq|\lambda|+1\) and \(|\lambda|=|d_w-d_v|\). The zero-Fourier root generators are covered by the same zero-current Sugawara estimate. Thus (8) is uniform even when the covariant frequency tends to zero at a wall.

Let \(X_v\geq0\) be the ground-amplitude block, \(p_v=\|X_v\|_2^2\), and \(y_v=f_\beta(d_v)\sqrt{p_v}\). Positivity of the current jump pairing gives

\[
0\leq \operatorname{Tr}(X_vJ_{vw}X_wJ_{vw}^\dagger)
\leq C\max(d_v,d_w)\sqrt{p_vp_w}.
\tag{9}
\]

The physical current coefficient is a fixed multiple of \(s_L/\lambda^2\). The multiplier difference therefore leads, after removal of \(f_\beta(d_v)f_\beta(d_w)\), to the symmetric scalar kernel

\[
\mathcal K_\beta(a,b)
=\frac{\max(a,b)}{(a-b)^2}
\frac{(f_\beta(a)-f_\beta(b))^2}{f_\beta(a)f_\beta(b)},
\qquad a,b\geq1.
\tag{10}
\]

Its diagonal value is defined by continuity. The square difference cancels the small covariant denominator; it is essential to keep that difference before estimating a soft current.

The Schur weight \(w(a)=a^{-1/2}\) gives a bound uniform over the shifted frequency grids:

\[
\boxed{
\sup_v\sum_{w\text{ joined to }v}
\mathcal K_\beta(d_v,d_w)\frac{w(d_w)}{w(d_v)}
\leq\frac{C}{1-\beta},
\qquad 0\leq\beta<1.
}
\tag{11}
\]

Here a repeated current direction is counted with its fixed finite multiplicity. To check (11), put \(r=b/a\). The ratio in (10) is exactly

\[
r^{\beta/2}+r^{-\beta/2}-2.
\tag{12}
\]

For \(a/2\leq b\leq2a\), Taylor's theorem bounds (10) by \(C\beta^2/a\). There are \(O(a+1)\) entries in these finitely many shifted grids. The bound also controls a single arbitrarily soft entry. For \(b\geq2a\), the weighted summand is bounded by

\[
C a^{(1-\beta)/2} b^{-(3-\beta)/2},
\tag{13}
\]

whose grid sum is at most \(C/(1-\beta)\). For \(1\leq b\leq a/2\), it is bounded by

\[
C a^{(\beta-1)/2} b^{-(\beta+1)/2},
\tag{14}
\]

with the same bound after summation. These estimates prove (11). They use the actual count of current frequencies, not the dimension of a grade eigenspace; all internal block multiplicities are retained inside (9).

By the weighted Schur test,

\[
\sum_{v,w}\mathcal K_\beta(d_v,d_w)y_vy_w
\leq\frac{C}{1-\beta}\sum_v y_v^2.
\tag{15}
\]

No constant in (11)–(15) depends on the holonomy, the unselected modes, or the circumference.

## The ground equation gives a relative localization cost

The exact ground-state IMS identity for multiplication by \(f_\beta(D_h)\) contains only its radial derivative and the differences along the negative completely positive current jumps. The cancellation of the one-chiral anticommutator terms is blockwise exact: in the Cartan/root basis each coefficient is a linear combination of paired products \(J_{\lambda}^\dagger J_{\lambda}\) and \(J_{\lambda}J_{\lambda}^\dagger\). Their two factors have opposite affine grades and opposite Cartan charges, so both products commute with \(L_0\) and \(J_0^3\). The normal-ordering commutator adds only a Cartan zero-current term and a scalar, which have the same property. Each such coefficient therefore commutes with \(f_\beta(D_h)\), including its holonomy-dependent scalar prefactor. The free covariant coefficient is itself a function of \(L_0,J_0^3,h\). Thus the free term, normal-ordering drift, and common scalar cancel as well. With the current directions counted once together with their adjoints, the identity has the form

\[
\begin{aligned}
h_L[Y_\beta]
={}&\kappa_L\int J(h)\,
\|\partial_hf_\beta(D_h)X_L(h)\|_2^2\,dh\\
&+\sum_{\text{current edge }(v,w)}
c_{vw}(h)\,(f_\beta(d_v)-f_\beta(d_w))^2
\operatorname{Tr}(X_vJ_{vw}X_wJ_{vw}^\dagger),
\end{aligned}
\tag{16}
\]

where \(\kappa_L=g^2L/(8\pi^2)\), and \(c_{vw}\) is the actual nonnegative pair coefficient, bounded by a fixed multiple of \(s_L/(d_v-d_w)^2\). The expression uses the matching nonduplicated convention; counting both oriented edges inserts a factor of one half in the sum instead. The normalization does not affect the bound below.

More generally, the left side of (16) is
\(h_L[f_\beta X]-\operatorname{Re}\langle f_\beta^2X,h_LX\rangle\). Thus the use of the exact ground equation in (16) is explicit.

Equation (6) bounds the radial term by \(C\beta^2s_L Z_L(\beta)\). Equations (9)–(15) bound the entire current term, including its infinite high-frequency part, by \(Cs_L Z_L(\beta)/(1-\beta)\). Consequently

\[
\boxed{
h_L[D_h^{-\beta/2}X_L]
\leq\frac{Cs_L}{1-\beta}\,Z_L(\beta),
\qquad0\leq\beta<1.
}
\tag{17}
\]

This estimate is relative to the **weighted** norm. Bounding the localization cost merely by \(Cs_L\) would not yield the negative moments below.

There is no subtraction of two divergent raw current sums in this argument. The identity is first taken with finite paired current sums in the common scalar convention. The right side is nonnegative and its full sum is bounded by (15), so the normal-ordered form closure retains it. The multiplier preserves the comparison-form domain: its free part is bounded by the original free part; (6) controls the rotor; the difference quotient in (10) controls each divided soft charge; and the inherited hard normal-ordered tail has the fixed-reference free-form bound recorded in current-saturation.md. One can first flatten the multiplier above a finite spectral threshold and pass to its power-law limit. Weyl and center covariance follow from (3). No sharp wall projection or new trace condition is imposed.

## Fractional negative moment

The source coercivity and the preceding attempt's Hardy estimate imply, for a positive grade-diagonal neutral form vector \(Y\),

\[
h_L[Y]
\geq a s_L\left\langle Y,
\log\left(\frac{K^2}{D_h}\right)Y\right\rangle
-b s_L\|Y\|_2^2,
\tag{18}
\]

with \(a>0\), \(b<\infty\) independent of \(L\). Indeed, retained-current coercivity bounds \(h_L\) below by \(c s_L\mathcal Q_K-Cs_L\), the shell Hardy sum bounds the logarithm by \(C\mathcal Q_K+C\), and (4) compares \(D_h\) with \(1+2L_0\). The logarithm in (18) may be negative at high grade, which causes no problem.

Apply (18) to \(Y_\beta\), and combine it with (17). Since

\[
\frac{d}{d\beta}\log Z_L(\beta)
=-\frac{\operatorname{Tr}(X_L^2D_h^{-\beta}\log D_h)}{Z_L(\beta)},
\tag{19}
\]

one obtains

\[
\frac{d}{d\beta}\log Z_L(\beta)+2\log K
\leq C_0+\frac{C_1}{1-\beta}.
\tag{20}
\]

The finite first grade moment of the ground justifies differentiation and integration from \(\beta=0\). With \(Z_L(0)=1\),

\[
\boxed{
\operatorname{Tr}(X_L^2D_h^{-\beta})
\leq e^{C_0\beta}(1-\beta)^{-C_1}K^{-2\beta},
\qquad0\leq\beta<1.
}
\tag{21}
\]

For each fixed \(0<\beta<1\), this gives the polynomial occupied-scale lower tail

\[
\operatorname{Tr}\bigl(X_L^2\mathbf1_{D_h\leq\eta K^2}\bigr)
\leq e^{C_0\beta}(1-\beta)^{-C_1}\eta^\beta.
\tag{22}
\]

It is substantially stronger than the earlier \(C/\log(1+\eta^{-1})\) bound on the whole bounded-density class. The stronger conclusion is obtained by using the actual ground equation. It is not asserted on that entire larger class.

## Transfer to the actual sign family

Fix once and for all the source instrument's spectral smoothing width \(\varepsilon_{\mathrm{sgn}}>0\), strictly within its allowed interval. Also fix a center-symmetric holonomy cutoff that removes the crossing line on a neighborhood of \(h=1/2\) containing the whole smoothing transition. The cutoff profile, its nonzero width \(\varepsilon_{\mathrm{cut}}\), and all its derivatives are independent of \(L\) and of the inverse-moment parameter \(\beta\). No limit of shrinking collars is taken here.

Start that fixed smooth sign instrument from \(X_L\). Its density is

\[
Z_{\mathrm{sgn}}^2
=\sum_{\sigma=\pm}f_\sigma(G_h)X_L^2f_\sigma(G_h),
\qquad \sum_\sigma f_\sigma(G_h)^2=I.
\tag{23}
\]

Every \(f_\sigma(G_h)\) commutes with \(D_h\), so for every bounded Borel function \(b\),

\[
\operatorname{Tr}\bigl(Z_{\mathrm{sgn}}^2 b(D_h)\bigr)
=\operatorname{Tr}\bigl(X_L^2b(D_h)\bigr).
\tag{24}
\]

In particular the new negative moments are preserved exactly for every \(\beta\). The crossing-removal multiplier is a positive contraction supported on the distinguished rank-one line; the smooth branch is scalar on that line. It therefore commutes with the branch and with \(D_h\), and its square can only decrease each unnormalized moment. To control the normalization, use only the fixed exponent \(\beta_*=1/2\) in (21). Since \(D_h\) is uniformly bounded on the grade-zero space, its probability is \(p_0(X_L)\leq C/K\). The retained total squared norm is consequently at least \(1-C/K\), and hence at least \(1/2\) for all sufficiently large \(L\). This lower bound is independent of the exponent \(\beta\) used in a different moment. Thus the resulting sharp branches \(A_L,B_L\), with \(A_LB_L=0\), obey

\[
\operatorname{Tr}\bigl[(A_L^2+B_L^2)D_h^{-\beta}\bigr]
\leq C e^{C_0\beta}(1-\beta)^{-C_1}K^{-2\beta}.
\tag{25}
\]

The extra constant in (25) may therefore be chosen at most twice the unnormalized constant, uniformly for \(0\leq\beta<1\) and large \(L\). In particular it remains uniform when \(\beta\) subsequently tends to one; the explicit factor \((1-\beta)^{-C_1}\) is the only displayed inverse-moment deterioration. These are still the actual tangent branches of the source; their energy comparison is not replaced by a thermal trial comparison.

There is also a direct quantitative improvement of that comparison, obtained with the fixed exponent \(\beta_*=1/2\), not by sending an energy estimate to \(\beta=1\). Equations (21) and (4) give \(e_L=\operatorname{Tr}[X_L^2(1+L_0)^{-1/2}]\leq C/K\). Equation (25) of sign-coherence.md then bounds the sum of the two smooth-branch excesses by \(C_{\varepsilon_{\mathrm{sgn}}}s_LK^{-1/2}\). In equation (11) of cross-sign-affinity.md the exact input ground has residual parameter \(\eta_L=0\); its removed low-line component has comparison form at most \(C s_L(\sqrt{p_0}+p_0)\leq Cs_LK^{-1/2}\). Multiplication by the two fixed smooth profiles adds only fixed derivative constants and \(Cs_Lp_0\). The upper comparison-form bound transfers this to its \(h_L\) form. The triangle inequality for \(h_L^{1/2}\) now gives the same order for the remaining sharp branches, and their norm bound \(1-C/K\) controls normalization. Thus the normalized sharp combinations below have individual excess energies at most \(C_{\varepsilon_{\mathrm{sgn}},\varepsilon_{\mathrm{cut}}}s_LK^{-1/2}\). These constants are independent of the separate parameter \(\beta\), including during the later optimization \(\beta\uparrow1\). This is a bound on that canonical family, not a matching lower bound or the optimum odd-center energy.

For their fixed-physical-band pair measure \(\nu_{Q,L}\), the elementary inequality

\[
(1+u^2+v^2)^{-\beta}
\leq(1+u^2)^{-\beta/2}(1+v^2)^{-\beta/2}
\]

and Hilbert–Schmidt Cauchy–Schwarz give, one mode at a time,

\[
\int(1+u^2+v^2)^{-\beta}\,d\nu_{Q,L}
\leq C_QK\operatorname{Tr}\bigl[(A_L^2+B_L^2)D_h^{-\beta}\bigr].
\tag{26}
\]

The factor \(K\) is the number of bounded CAR modes in the fixed physical band; the complete environment is retained. Therefore

\[
\boxed{
\frac1K\int\left(\frac{K^2}{1+u^2+v^2}\right)^\beta d\nu_{Q,L}
\leq C_Qe^{C_0\beta}(1-\beta)^{-C_1},
\qquad0<\beta<1.
}
\tag{27}
\]

In particular,

\[
\limsup_{L\to\infty}\frac1K
\nu_{Q,L}\{u^2+v^2\leq\eta K^2\}
\leq C_{Q,\beta}\eta^\beta.
\tag{28}
\]

Every diagonal subsequential measure \(\mu_Q\) constructed in mass-coherence.md consequently satisfies

\[
\int_{(0,\infty)}(2s^2)^{-\beta}\,d\mu_Q(s)
\leq C_{Q,\beta},\qquad0<\beta<1.
\tag{29}
\]

The measure can still be zero. The negative moment at the critical exponent one, which enters the uncut weighted affinity, is not included in (27)–(29).

## A full weighted-affinity upper bound without a creation logarithm

The new moments also control the entire inverse-supercharge-weighted cross affinity \(\mathcal W_L(A_L,B_L)\), including modes outside a fixed physical band. This requires an annihilator-energy estimate; counting all creation modes separately would introduce an ultraviolet logarithm.

First retain modes of positive covariant frequency \(\lambda\geq1\). For an annihilating orientation the nonzero pair block has

\[
v^2-u^2=\lambda,
\qquad D_v=1+v^2=D_u+\lambda.
\tag{30}
\]

For the corresponding matrix element, apply Hilbert–Schmidt Cauchy–Schwarz with weights

\[
t_{u,v,\lambda}
=\frac{D_v}{\lambda(u+v)^4},
\qquad
r_{u,v,\lambda}=\frac{\lambda}{D_v}.
\tag{31}
\]

Their square-root product is exactly \((u+v)^{-2}\). Summing that Cauchy–Schwarz inequality over the modes, spectral blocks, and holonomy gives

\[
\begin{aligned}
\mathcal W_{\mathrm{ann}}^2
\leq{}&
\left[\sum_{\lambda,u,v}
t_{u,v,\lambda}\operatorname{Tr}(A_u^2F_{uv}F_{uv}^\dagger)\right]\\
&\times
\left[\sum_{\lambda,u,v}
r_{u,v,\lambda}\operatorname{Tr}(B_v^2F_{uv}^\dagger F_{uv})\right].
\end{aligned}
\tag{32}
\]

The second bracket is bounded by \(C\|B_L\|_2^2\). Indeed, the annihilator occupation sum obeys

\[
\sum_{\lambda\geq1}\lambda F_\lambda^\dagger F_\lambda
\leq C(1+L_0)\leq C D_h.
\tag{33}
\]

This is the ordinary positive chiral free-energy sum. For these modes \(\lambda\leq |n|+1\), so the usual free-fermion grade identity bounds it; finitely many endpoint modes are harmless. It is not an infinite raw creation norm or a renormalized difference.

For the first bracket in (32), equation (30) and \(\lambda\geq1\) give

\[
t_{u,v,\lambda}\leq\frac{C}{\lambda(D_u+\lambda)}.
\tag{34}
\]

The CAR norm bound and the finite number of shifted frequency grids therefore give

\[
\sum_{\lambda\geq1}\frac1{\lambda(D+\lambda)}
\leq C\frac{\log(e+D)}{D}.
\tag{35}
\]

The opposite mode orientation is treated by exchanging \(A_L\) and \(B_L\). Thus the whole \(|\lambda|\geq1\) contribution satisfies

\[
\mathcal W_{\mathrm{hard}}
\leq C\left[
\operatorname{Tr}\left((A_L^2+B_L^2)\frac{\log(e+D_h)}{D_h}\right)
\right]^{1/2}.
\tag{36}
\]

For the finitely many \(|\lambda|<1\) modes, including the rotor's neutral zero-mode term, use the fixed crossing removal specified above. On the retained branch supports \(G_h^2\geq c_\epsilon>0\), where \(\epsilon=\varepsilon_{\mathrm{cut}}\) is fixed independently of both \(L\) and \(\beta\). Consequently

\[
\frac1{(u+v)^2}\leq
\frac{C_\epsilon}{\sqrt{D_uD_v}},
\qquad
\mathcal W_{\mathrm{soft}}
\leq C_\epsilon\operatorname{Tr}\bigl[(A_L^2+B_L^2)D_h^{-1}\bigr].
\tag{37}
\]

Equations (32)–(37) can first be applied to finitely many modes. Their positive sums and convergent upper bounds pass to the full affinity by monotone convergence. They retain the exact zero-mode contribution rather than silently dropping the rotor.

For \(0<\beta<1\),

\[
\frac{\log(e+D)}D\leq\frac{C}{1-\beta}D^{-\beta},
\qquad D^{-1}\leq D^{-\beta}.
\tag{38}
\]

Using (25) in (36)–(38), and then choosing
\(\beta=1-[\log(e+K)]^{-1}\), proves that there is a fixed finite exponent \(B\) with

\[
\boxed{
\mathcal W_L(A_L,B_L)
\leq\frac{C_\epsilon}{K}[\log(e+K)]^B.
}
\tag{39}
\]

The exponent is not optimized. Its finiteness follows from the explicit polynomial blow-up in \((1-\beta)^{-1}\) in (21), rather than an unspecified constant at each fixed \(\beta\).

For the normalized center-even and center-odd combinations

\[
V_\pm=\frac{A_L\pm B_L}{(\|A_L\|^2+\|B_L\|^2)^{1/2}},
\]

the reference's exact radial-plus-current cross identity now yields

\[
\boxed{
0\leq q_{L,0}[V_-]-q_{L,0}[V_+]
\leq C_\epsilon g[\log(e+gL)]^B.
}
\tag{40}
\]

This improves the previously available subextensive control for this **specific canonical sign family**. It does not improve the separately known \(O(g)\) upper bound for the minimum odd-current excitation obtained from a different local cubic trial, and it is not a lower gap estimate. The two sign vectors themselves remain actual tangent vectors by the source construction.

## The critical obstruction remains

The new estimate supplies polynomial inverse moments up to every exponent below one. The threshold is visible in the actual long current jumps: at \(\beta=1\), the Schur sums (13)–(14) become critical harmonic sums. The present argument therefore does not provide a uniform bound at exponent one, much less the stronger inverse moment that would directly imply uniform integrability of the conductance kernel.

The same distinction appears in the limiting pair measure. Equation (29) controls \(s^{-2\beta}\) for every \(\beta<1\); the annular response uses \(s^{-2}\). Neither (29) nor the polylogarithmic upper bound (39) excludes a vanishing unweighted amount of pairing that drifts toward the low scaled endpoint while retaining inverse-weighted response. More importantly, an upper bound on \(\mathcal W_L\) does not create positive mass for \(\mu_Q\).

Thus the remaining nonvanishing target is still a positive occupied-annulus affinity for at least one physical band on an actual tangent family. The present batch narrows its quantitative setting: the canonical ground-derived family has all fractional inverse moments below the critical exponent, polynomial low-pair tails, and an explicit nearly volume-independent total sign-splitting cost. A future completion needs additional conditional fermion coherence or a lower current-transfer estimate; it cannot be obtained by reinterpreting these upper estimates as lower bounds.

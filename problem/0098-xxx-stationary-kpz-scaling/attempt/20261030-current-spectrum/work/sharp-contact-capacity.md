# Sharp logarithmic capacity of the difference current

Date: 2026-10-31 (Asia/Shanghai); attempt started 2026-10-30. Status: analytic derivation from the pinned reference identities, pending independent review. No numerical calculation was performed.

## Result

Let
\[
K_a=\frac{Q_{a,0}}{2a^3\gamma_a},\qquad
\gamma_a=\frac{4a^2-1}{3a^2},\qquad D_a=H-K_a,
\]
with the normalization of the reference study. For a finite real linear combination \(Q\) of scalar transfer charges, let \(A_{j_{D_a}}(Q)\) be the complete spin–scalar contact defined there, and put
\[
\mathcal C_D(a)=\sup_Q\frac{|A_{j_{D_a}}(Q)|^2}{\|Q\|_0^2}.
\]
The reference proved finiteness at fixed \(a\), the two-sided order \(\Theta(\log a)\), and a bounded innovation tail beyond the target auxiliary label. Those results can be sharpened to
\[
\boxed{
\mathcal C_D(a)=\frac{25}{288}\log a+o(\log a),\qquad a\longrightarrow\infty.
}
\tag{1}
\]
The logarithm is natural. The allowed auxiliary sizes have half-integer spacing.

There are two disjoint logarithmic contributions. Test auxiliary labels far below \(a\) retain the physical-current contribution \(1/18\). A second contribution \(1/32\) comes from labels \(b=a-d\) with \(1\ll d\ll a\). The second contribution is invisible if one replaces the corrected current by the physical current uniformly below the cutoff. Their sum is \(1/18+1/32=25/288\).

This is a static susceptibility statement. It is not an upper bound on the Poisson response, the Fejér constant, or the fundamental-to-giant resolvent defect. In particular, it does not settle either remaining hypothesis of the conditional KPZ theorem.

## Source and inherited identity

All source identities in this note refer to `TheorySwampland/xxx-spin-chain` at commit `7b7fd2ff9a22eb2d646826bff4c6f459dd502062`:

- [Difference-current contact capacity](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/difference-current-contact-capacity.md), especially equations (12)–(13), (20), (27)–(34).
- [Static charge capacity](https://github.com/TheorySwampland/xxx-spin-chain/blob/7b7fd2ff9a22eb2d646826bff4c6f459dd502062/research/xxx-stationary-kpz-scaling/work/static-charge-capacity.md), especially the exact innovation factorization and its telescoped physical-current capacity.

The present proof uses the reference's exact kernel, its identification of the finite-charge supremum with Fourier optimization, and its uniform derivative envelopes. It does not assume Bethe completeness or a hydrodynamic closure. The new steps are the near-diagonal innovation limit and the decomposition that isolates both logarithmic coefficients.

Write \(b=(n+1)/2\), \(c_a=a^2-1/4\), \(x=e^{-q}\), and \(q>0\). This \(q\) is Fourier dual to the transfer-charge rapidity; it is not physical momentum. Define
\[
D_n=n(n+1)-(n-1)(n-2)x,\qquad E_n=D_n+2(n+1),
\]
\[
p_n=\frac{2n^2\sqrt{x}[(n+2)-(n-2)x]}{(n+1)D_n},\qquad
r_n=\frac{(n-1)xD_{n+1}}{(n+1)D_n},
\]
\[
\widetilde K_n=\frac{n^2}{(n+1)^2}x\frac{D_{n+1}}{D_n},\qquad
\mathcal I_n f(b)=f(b)-p_nf(b-1/2)+r_nf(b-1).
\tag{2}
\]
The absent index zero is omitted, and the first innovation is unchanged. The physical-current innovation is
\[
w_{H,n}(q)=\frac{nE_n}{2(n+1)D_n}e^{-(n+1)q/2}.
\tag{3}
\]
Let \(\widehat\kappa_{ab}(q)=\pi K_{ab}(q)\). The normalized charge-current contact and its innovation are
\[
u_a(b,q)=\frac{3}{8c_a}(b^2-\partial_q^2)[qK_{ab}(q)],\qquad
w_{K,a,n}(q)=\mathcal I_nu_a(b,q).
\tag{4}
\]
The complete difference-current capacity is exactly
\[
\boxed{
\mathcal C_D(a)=\frac19\int_0^\infty
\sum_{n\geq1}\frac{|w_{H,n}(q)-w_{K,a,n}(q)|^2}{\widetilde K_n(q)}\,dq.
}
\tag{5}
\]
For a set of indices \(I\), denote the contributions with numerator \(|w_H|^2\), \(|w_K|^2\), and \(|w_H-w_K|^2\) by \(H(I)\), \(K_a(I)\), and \(D_a(I)\), respectively. Cauchy–Schwarz gives
\[
|D_a(I)-H(I)-K_a(I)|\leq2\sqrt{H(I)K_a(I)}.
\tag{6}
\]

The reference estimates needed below are
\[
\widetilde K_n(q)\geq e^{-q}/4,
\qquad
\frac{|w_{H,n}(q)|^2}{\widetilde K_n(q)}\leq Ce^{-nq},
\tag{7}
\]
\[
\frac19\int_0^\infty\frac{|w_{K,a,n}(q)|^2}{\widetilde K_n(q)}\,dq
\leq
\begin{cases}
C/a,&b\leq a/2,\\
C/(1+a-b),&a/2<b\leq a,\\
C,&b=a+1/2,
\end{cases}
\tag{8}
\]
and
\[
D_a(\{n\geq2a+1\})\leq C.
\tag{9}
\]
All constants in (7)–(9) are independent of \(a,n\). Thus no uncontrolled tail is omitted when computing the logarithmic coefficient.

## Physical-current contribution

The reference's exact telescoping formula already gives
\[
H(\{1,\ldots,N\})=\frac{\log N}{18}+O(1).
\tag{10}
\]
The coefficient can also be read directly from (2)–(3). At \(q=v/n\),
\[
\widetilde K_n(v/n)\longrightarrow1,\qquad
w_{H,n}(v/n)\longrightarrow\frac12\frac{v+6}{v+4}e^{-v/2}.
\]
The second estimate in (7) permits dominated convergence, and hence
\[
\lim_{n\to\infty}\frac n9\int_0^\infty
\frac{|w_{H,n}(q)|^2}{\widetilde K_n(q)}\,dq
=\frac1{36}\int_0^\infty e^{-v}\left(\frac{v+6}{v+4}\right)^2dv
=\frac1{18}.
\tag{11}
\]
For the last equality, expand the square as \(1+4/(v+4)+4/(v+4)^2\), and integrate the derivative of \(e^{-v}/(v+4)\). This reproduces (10) without a numerical integral.

## Near-diagonal innovation limit

Take \(b=a-d\), where \(d\) is a nonnegative multiple of \(1/2\). The decisive limit is
\[
\boxed{
w_{K,a,\,2b-1}(v/d)\longrightarrow\frac34ve^{-v},\qquad
\widetilde K_{2b-1}(v/d)\longrightarrow1
}
\tag{12}
\]
whenever \(d\to\infty\), \(d/a\to0\), for every fixed \(v>0\).

Here is a derivation that retains the innovation cancellation. For \(b\leq a\), the exact gap representation in the reference is
\[
K_{ab}(q)=\frac{c^2-1}{2}
\left\{
e^{-dq}\left[d+\frac c2-\frac{P_d(c)}{8ab}\right]
+e^{-(a+b)q}\left[a+b+\frac c2+\frac{P_{a+b}(c)}{8ab}\right]
\right\},
\tag{13}
\]
where
\[
c=\coth(q/2),\qquad
P_t(c)=3c^3+6tc^2+4t^2c-2c-2t.
\]
At \(q=v/d\), uniformly for \(v\) in a fixed compact subset of \((0,\infty)\), its leading part is
\[
K^{(0)}(d,q)=2e^{-dq}\left(\frac d{q^2}+\frac1{q^3}\right).
\tag{14}
\]
The relative errors, with the finitely many derivatives used below, come from \(c=2/q+O(q)\), the \(1/(ab)\) term, and the exponentially suppressed second exponential in (13). Their respective sizes are controlled by powers of \(d^{-1}\), \(d/a\), and a polynomial in \(a/d\) times \(e^{-c_v a/d}\). In particular these errors tend to zero in the rescaled \(C^2\) norm in \(b\) needed to apply an innovation.

More explicitly, substituting (14) into (4), using \(b^2/c_a\to1\), gives the leading contact
\[
u^{(0)}(d,q)=\frac34e^{-dq}\left(\frac d q+\frac1{q^2}\right).
\tag{15}
\]
The \(\partial_q^2\) term in (4) has relative size \(O((d/a)^2)\). For \(r=0,1,2\), differentiation of (13) at fixed \(q\) gives, on each compact \(V\subset(0,\infty)\), constants \(C_V,c_V>0\) and a fixed integer \(M\) such that
\[
\sup_{v\in V}
\left|\partial_b^r[u_a(b,q)-u^{(0)}(a-b,q)]_{b=a-d,\,q=v/d}\right|
\leq C_Vd^{2-r}
\left[\frac d a+\frac1{d^2}
+\left(\frac a d\right)^M e^{-c_Va/d}\right].
\tag{15a}
\]
For this bound, the expansion of \(c\) and its finitely many \(q\) derivatives costs \(d^{-2}\) relative to (14); the \(P_d/(ab)\) term and the \(q\)-derivative part of (4) cost \((d/a)^2\); \(b^2/c_a-1\) costs \(d/a\). Every derivative of the second exponential in (13) is bounded by a polynomial in \(a/d\) times \(e^{-c_Va/d}\). These are all terms of the exact formula. A half-unit shift of \(b\) remains in the same uniform region. In particular (15a) is \(o(d^{2-r})\). This derivative control is essential: a pointwise approximation of the uninnovated contact alone would not justify (12).

Put \(z=e^{-q/2}\) and \(\Delta_zf(b)=f(b)-zf(b-1/2)\). The exact identity from the reference is
\[
\mathcal I_nf
=\Delta_z^2f+\epsilon_nz\Delta_zf(b-1/2)-\delta_nz^2f(b-1),
\tag{16}
\]
where
\[
|\epsilon_n|\leq\frac C{n(1+n(1-e^{-q}))},\qquad
|\delta_n|\leq\frac C{n^2(1+n(1-e^{-q}))}.
\tag{17}
\]
On the scale in (12), \(n\asymp a\), \(q\asymp d^{-1}\), so the two correction terms in (16) are respectively \(O(d^2/a^2)\) and \(O(d^3/a^3)\). They vanish. The differentiated error after the leading double difference also vanishes, because \(\Delta_z^2\) is a weighted double integral of \((\partial_b+q)^2\) over a fixed half-unit square.

The leading double difference is elementary and exact:
\[
\Delta_z^2u^{(0)}
=\frac34e^{-dq}
\left[
(1-e^{-q})^2\left(\frac d q+\frac1{q^2}\right)
-\frac{e^{-q}(1-e^{-q})}{q}
\right].
\tag{18}
\]
Taking \(q=v/d\) and \(d\to\infty\) sends the expression in brackets to \(v\). This proves the first assertion in (12). The second follows from (2): \(nq\to\infty\), \(q\to0\), and therefore \(D_{n+1}/D_n\to1\).

## Capacity carried by one gap

The innovation envelope used to prove (8) permits a joint dominated limit in (12). For \(a/2\leq b\leq a\) and \(q\geq c_0/a\), it states, with a fixed exponent \(M\),
\[
|w_{K,a,n}(q)|
\leq C(1+q)^M(1+dq)^M e^{-(d+1)q}.
\tag{19}
\]
On \(q\leq c_0/a\), the bound is simply \(|w_{K,a,n}|\leq C\). After \(q=v/d\), (7) and (19) give an integrable majorant of the form \(C(1+v)^{2M}e^{-2v}\). The small-\(q\) exception lies in \(v\leq c_0d/a\), where a uniform constant is also dominated after increasing the majorant. Consequently
\[
\boxed{
\lim_{\substack{d\to\infty\\d/a\to0}}
\frac d9\int_0^\infty
\frac{|w_{K,a,\,2(a-d)-1}(q)|^2}
{\widetilde K_{2(a-d)-1}(q)}\,dq
=\frac1{64}.
}
\tag{20}
\]
Indeed the integral is \((1/9)(9/16)\int_0^\infty v^2e^{-2v}dv=1/64\).

The two-variable limit in (20) is uniform in the usual sequential sense: for every \(\varepsilon>0\), sufficiently large \(d\) and sufficiently small \(d/a\) put the left side within \(\varepsilon\) of \(1/64\). Otherwise a violating sequence would contradict the joint dominated convergence just proved. This uniformity allows summation over a growing gap interval; no interchange of an uncontrolled asymptotic and a harmonic sum is used.

For every fixed \(0<\eta<1\), the half-integer gap spacing gives
\[
\sum_{\substack{d\in\frac12\mathbb Z_{\geq0}\\d\leq a^\eta}}
\frac19\int_0^\infty
\frac{|w_{K,a,\,2(a-d)-1}(q)|^2}
{\widetilde K_{2(a-d)-1}(q)}\,dq
=\frac\eta{32}\log a+o(\log a).
\tag{21}
\]
To justify (21), first discard \(d\leq M\), whose total is \(O_M(1)\) by (8). On \(M<d\leq a^\eta\), use (20) uniformly, sum \(1/d\), and then send \(M\to\infty\). Since \(d\) changes by \(1/2\), that harmonic sum is \(2\eta\log a+O_M(1)\). This is the source of the factor two in \(1/32\).

## Two-region proof of the asymptotic

Fix \(0<\eta<1\). For all sufficiently large \(a\), the following two index regions are disjoint:
\[
L_a=\{b\leq a^\eta\},\qquad
E_a=\{a-a^\eta\leq b\leq a\}.
\]
They are defined through \(b=(n+1)/2\).

On \(L_a\), equations (8) and (10) give
\[
K_a(L_a)=O(a^{\eta-1}),\qquad
H(L_a)=\frac\eta{18}\log a+O(1).
\]
Equation (6) therefore yields
\[
D_a(L_a)=\frac\eta{18}\log a+o(\log a).
\tag{22}
\]

On \(E_a\), the second inequality in (7) gives \(H(E_a)=O(a^{\eta-1})\), while (21) gives the charge-current contribution. Hence (6) gives
\[
D_a(E_a)=\frac\eta{32}\log a+o(\log a).
\tag{23}
\]

Let \(M_a\) be the remaining head region \(a^\eta<b<a-a^\eta\). By (7), the physical-current contribution there is at most \(C(1-\eta)\log a+O(1)\). By (8), the part with \(b\leq a/2\) has bounded charge-current contribution, while the part with \(b>a/2\) is at most a constant times
\[
\sum_{a^\eta<d<a/2}\frac1{1+d}
\leq C(1-\eta)\log a+O(1).
\]
Thus
\[
0\leq D_a(M_a)\leq C(1-\eta)\log a+O(1).
\tag{24}
\]
The single crossing index \(b=a+1/2\) is bounded by (7)–(8); all larger labels contribute \(O(1)\) by (9).

All innovation contributions in (5) are nonnegative. Equations (22)–(24) give
\[
\eta\left(\frac1{18}+\frac1{32}\right)
\leq\liminf_{a\to\infty}\frac{\mathcal C_D(a)}{\log a}
\leq\limsup_{a\to\infty}\frac{\mathcal C_D(a)}{\log a}
\leq\eta\left(\frac1{18}+\frac1{32}\right)+C(1-\eta).
\]
Sending \(\eta\uparrow1\) proves (1).

## Consequence and remaining gap

The corrected charge removes the unbounded large-label capacity at every fixed target \(a\), as established in the reference. The new result quantifies how much capacity remains when that target grows. Its coefficient is not the coefficient obtained by simply cutting off the physical-current charge tower: the near-diagonal innovation layer contributes another \(1/32\).

This makes the static obstruction precise but supplies no dynamical upper estimate. The selected-scale Poisson criterion still asks for a bound on the actual positive spectral response after momentum integration on the same diagonal used for quantum-to-classical matching. Static contact capacity only provides variational lower information. A proof of \(\mathscr P_a=O(\log a)\), or any sufficient weaker selected-scale bound, cannot be inferred from (1).

The next useful dynamic question is whether the gap regime \(1\ll a-b\ll a\), which produces the second logarithm, has a distinct relaxation time under the fixed comoving carrier transformation. That question requires the full current or generator action, not only the Gram and contact computed here.

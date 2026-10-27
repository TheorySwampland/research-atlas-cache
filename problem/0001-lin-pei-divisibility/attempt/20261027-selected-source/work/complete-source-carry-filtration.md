# Complete-source congruences, carry filtration, and a retained unit row

Research date: 2026-10-28 (Asia/Shanghai), continuation batch 6. This note continues [the complete compiler normal form](complete-compiler-normal-form.md), with the original source pinned at `adaae4f7dae63e75d0921576afbdae399a83a47b`. The literal coefficients are those of [actual weight-two moments](actual-weight-two-moments.md), equations (8), (10), (12), (13), (16), and (17); no weight-two projection is taken here. In particular, every original endpoint, raised-state, Taylor, and common singular row is retained.

There are three general results. First, the entire odd-\(h\) source has a closed dyadic support rule: in the usual third-sector case, a complete normal-form coefficient can be odd only when both outer offsets and the difference index are even. This gives an additional factor of two in the **retained** diagonal vacuum correction. There is also a complete ternary support and coefficient-template theorem when \(h\equiv1\pmod3\). Second, carries in the actual inner-star coefficients give a prime-power filtration with smaller carriers and explicit valuation credits. A further dyadic compiler argument improves its first layer. Third, the normal-form transform preserves the coefficient ideal, and literal complete singular rows remain units at both relevant primes, including under the additional auxiliary-prime condition \(m\equiv1\pmod{144}\). These are coefficient and carrier statements; they do not prove the target divisibility or assign independent VOA values to the surviving observations.

## 1. Fixed complete source and coefficient ring

Use

\[
h=nm,\qquad \beta=n/m,\qquad m>\max(2n,3)\text{ prime},
\qquad \kappa\in\{1,2\},
\]

and the original two-dual normalization \(c^2\), where
\(\delta=v_\pi(c)\ge0\). Put \(A_m=\mathbb Z[1/m]\). All coefficients below lie in this ring; in particular they are integral at \(p=2,3\). Generalized binomial coefficients with negative lower index are zero.

To distinguish the inner-star polynomial from the normal-form coefficients, write

\[
\mathscr B_h(z)=\sum_{j=0}^h b_jz^j,
\qquad b_j=(-1)^j\binom{h+j}{j},
\qquad
p_{a,k}=[z^k](1+z)^{a+h}\mathscr B_h(z).
\tag{1}
\]

The complete singular coefficients remain

\[
g_u=\sum_{s=0}^h b_s\binom{\kappa+\beta}{h+s+1+u},
\qquad
d_u=\sum_{v=0}^u\binom{-\kappa-1}{u-v}g_v,
\tag{2}
\]

\[
\tau_e(t)=\sum_{u=t}^{h+e-1}(-1)^{u-t}\binom ut d_u
\quad(0\le t\le h+e-1),
\tag{3}
\]

with \(\tau_e(t)=0\) otherwise. In particular, (2) includes the original negative-Laurent-part subtraction. For \(\Delta=q'-q\), retain

\[
I_{a,e}(\Delta)=
\sum_{\substack{0\le k\le e\\ b+k\ge0}}
\binom{-a-h}{k}(-1)^{b+k}
\binom{a+h-e-1+k}{b+k},
\qquad b=a+2h-e-\Delta.
\tag{4}
\]

The complete row is

\[
H_a(q,q')=
\mathbf1_{0\le q<h-\kappa,\ q'=q}W_h(q+1-\beta)
+\sum_{e=h}^{a+3h}p_{a,e-h}\tau_e(q-h-1)I_{a,e}(q'-q),
\tag{5}
\]

where \(W_h(x)=\binom{h+x}{h}\binom{h-x}{h}\).

As before, let

\[
\gamma_a=\binom{h-1}{a-h},\quad s_a=2h-a-1,
\quad h\le a\le2h-1,
\]

\[
\varepsilon_3=
\begin{cases}2,&m=2n+1\text{ and }\kappa=2,\\1,&\text{otherwise},\end{cases}
\qquad
J_0=q+q'+3-\varepsilon_3,
\qquad p_0=h+q'+1-\varepsilon_3+\beta.
\]

The complete normal form is

\[
B_r(q,q')=\sum_a\gamma_a H_a(q,q')\binom{-p_0}{r-s_a},
\qquad 0\le r<2h.
\tag{6}
\]

Let \(\mathcal D_r(q,q')=\Delta^r\mathcal P_{J_0}(q,q')\) be the actual paired-block differences. The full source is

\[
\begin{aligned}
\mathcal S:=c^2\ell_0(F_h-X_h)
={}&\mathcal S_0^2
-\sum_{q,q'}\sum_{r=0}^{2h-2}B_r(q,q')\mathcal D_r(q,q')\\
&-(-1)^hc\sum_qB_{2h-1}(q,q)T^{00}_{h-1+q}.
\end{aligned}
\tag{7}
\]

The primitive \(\mathcal S_0\) is unchanged, including its entire literal singular term. Each paired block already contains one original \(c\). The last line of (7) has the other original \(c\) explicitly; it is part of the source.

## 2. A closed parity theorem for every complete row

Assume \(h\) is odd. Since \(m\) is odd, \(\beta\equiv h\equiv1\pmod2\). Then

\[
\boxed{\gamma_aH_a(q,q')\equiv0\pmod{2A_m}
\quad\text{unless }a,q,q'\text{ have parities odd, even, even}.}
\tag{8}
\]

This statement concerns the complete rows (5), including endpoints.

**Proof.** Lucas reduction gives \(\gamma_a=0\pmod2\) when \(a\) is even, because the lowest binary digit of \(h-1\) is zero. It also gives \(b_s=0\pmod2\) when \(s\) is odd. For an odd surviving \(a\), both \((1+z)^{a+h}\) and \(\mathscr B_h(z)\) have only even powers modulo two. Therefore a surviving raised weight \(e\) is odd.

The complete outer kernel has a useful exact parity, without any truncation of (2). Set \(x_0\equiv\kappa+\beta\equiv\kappa+1\pmod2\), with \(x_0\in\{0,1\}\). For every contributing even \(s\), the lower index \(h+s+1\) is even. The first binary digit in Lucas' identity gives

\[
g_{2u+1}\equiv x_0g_{2u}\pmod2.
\]

Thus \(G_+(z)\equiv(1+z)^{x_0}E(z^2)\) for a series \(E\), and

\[
\sum_{u\ge0}d_uz^u
=(1+z)^{-\kappa-1}G_+(z)
\equiv(1+z)^{-2}E(z^2)\in\mathbb F_2[[z^2]].
\tag{9}
\]

Here \(-\kappa-1+x_0=-2\) for both \(\kappa=1,2\). Consequently (3) is zero modulo two when \(t\) is odd: its nonzero \(d_u\) have even \(u\), and \(\binom ut\) is then even. Since \(q=h+1+t\), every surviving singular row has even \(q\).

In (4), put \(A=a+h\), which is even. A contributing \(\binom{-A}{k}\) requires even \(k\). For odd \(e\), its other upper index \(A-e-1+k\) is even, while its lower index \(b+k\) has parity \(\Delta\). Therefore the term is even when \(\Delta\) is odd. This remains valid for negative upper indices, by the same binomial identity over \(\mathbb Z_2\). Hence \(q'\) is even.

Finally, an endpoint with odd \(q\) has \(x=q+1-\beta\) odd. The lowest digit of \(\binom{h+x}{h}\), whose lower index is odd and upper index even, makes \(W_h(x)\) even. Endpoints have \(q'=q\), proving (8). \(\square\)

For a nonzero row in (8), \(s_a\) is even and
\(p_0\equiv q'+1-\varepsilon_3\equiv1-\varepsilon_3\pmod2\).
Thus the actual last compiler has the following two branches:

\[
\boxed{\varepsilon_3=1:
\quad B_r(q,q')\equiv0\pmod2
\quad\text{unless }q,q',r\text{ are all even}.}
\tag{10}
\]

\[
\boxed{\varepsilon_3=2:
\quad B_r(q,q')\equiv0\pmod2\text{ if }q\text{ or }q'\text{ is odd},
\quad B_{2u}(q,q')\equiv B_{2u+1}(q,q')\pmod2.}
\tag{11}
\]

Indeed a binomial coefficient with even upper index has even odd-index coefficients, while for odd upper index its consecutive even/odd coefficients agree modulo two. In (11), \(0\le u<h\). No extra factor for the top diagonal coefficient is asserted in that exceptional branch. Choosing \(m>2n+1\) ensures \(\varepsilon_3=1\).

In particular, in (10),

\[
\boxed{B_{2h-1}(q,q)\in2A_m\quad\text{for every }q.}
\tag{12}
\]

This is an additional coefficient factor in the last line of (7), not permission to omit that line. The preceding complete-source computation showed that this diagonal functional cannot generally be identified with a multiple of \(\mathcal S_0\); no such identification is used here.

### 2a. A complete ternary theorem when \(h\equiv1\pmod3\)

Assume now \(h\equiv1\pmod3\), without any parity restriction. Since \(m^2\equiv1\pmod3\), \(\beta\equiv nm=h\equiv1\pmod3\). Then

\[
\boxed{\gamma_aH_a(q,q')\equiv0\pmod{3A_m}
\quad\text{unless }a\equiv1,\ q\equiv q'\equiv0\pmod3.}
\tag{12a}
\]

The weighting by \(\gamma_a\) is essential. The assertion is not made for an arbitrary unweighted \(H_a\).

**Proof.** A nonzero \(\gamma_a\) modulo three forces \(a\equiv1\pmod3\), by the lowest digit of \(h-1\). Write \(h=3H+1\). The same lowest-digit identity, including the signs already in \(b_s\), gives the exact polynomial congruence

\[
\mathscr B_h(z)\equiv(1+z)\mathscr B_H(z^3)\pmod3.
\tag{12b}
\]

The original truncation ends at \(h\equiv1\), so every pair of indices \(3u,3u+1\) is complete; the coefficients at \(3u+2\) vanish. Since \(a+h+1\equiv0\), (1) and (12b) show that a surviving raised weight satisfies \(e\equiv1\pmod3\).

The original \(s\)-sum in \(g_u\) also consists of these complete pairs. With \(s=3j,3j+1\), Pascal's identity combines their two binomials into

\[
\binom{\kappa+\beta}{3(H+j)+2+u}
+\binom{\kappa+\beta}{3(H+j)+3+u}
=\binom{\kappa+\beta+1}{3(H+j+1)+u}.
\]

The new upper index has lowest ternary digit \(\kappa-1\), which is 0 or 1. Thus the **entire** outer series satisfies

\[
G_+(z)\equiv(1+z)^{\kappa-1}E(z^3),
\qquad
\sum d_uz^u\equiv(1+z)^{-2}E(z^3)=(1+z)D(z^3)
\pmod3
\tag{12c}
\]

for suitable series \(E,D\). The last equality uses \((1+z)^3=1+z^3\). Hence \(d_{3u}=d_{3u+1}\) and \(d_{3u+2}=0\) modulo three.

For a surviving raised \(e\), the Taylor cutoff in (3) is
\(h+e-1\equiv1\pmod3\), so it again ends after a complete pair. Consequently

\[
\sum_t\tau_e(t)z^t
=\sum_{u=0}^{h+e-1}d_u(z-1)^u
\equiv z\sum_{j=0}^{(h+e-2)/3}d_{3j}(z^3-1)^j\pmod3.
\tag{12d}
\]

Only \(t\equiv1\pmod3\) survive, and \(q=h+1+t\equiv0\pmod3\).

The complete inner compiler has an equally explicit paired form. Put \(A=a+h\equiv2\pmod3\). Its literal formula (4) is the coefficient of \(Y^\Delta\), in the Laurent expansion at infinity, of

\[
Y^{h+1}(Y-1)^{A-e-1}
\sum_{k=0}^{e}\binom{-A}{k}(Y-1)^k.
\tag{12e}
\]

This follows by taking the infinity-expansion index \(b+k\) in each summand. Since \(-A\equiv1\) and \(e\equiv1\pmod3\), the full \(k\)-sum ends after a complete pair and has the form
\((1+w)F(w^3)\) with \(w=Y-1\). Therefore (12e) becomes

\[
Y^{h+2}(Y^3-1)^{(A-e-1)/3}F(Y^3-1)\pmod3.
\]

All its Laurent powers are multiples of three, including when the displayed exponent is negative. Thus \(\Delta=q'-q\equiv0\), and \(q'\equiv0\). Finally, on an endpoint, \(x=q+1-\beta\equiv q\). If \(q\not\equiv0\), one of \(h+x,h-x\) has lowest ternary digit zero, so the corresponding binomial with lower digit one vanishes. This proves (12a) with every endpoint and singular term retained. \(\square\)

For a surviving row, \(s_a\equiv0\) and \(-p_0\equiv\varepsilon_3\pmod3\). Its actual normal-form coefficients consequently satisfy

\[
\boxed{\varepsilon_3=1:\quad
(B_{3u},B_{3u+1},B_{3u+2})
\equiv B_{3u}(1,1,0)\pmod3,}
\tag{12f}
\]

\[
\boxed{\varepsilon_3=2:\quad
(B_{3u},B_{3u+1},B_{3u+2})
\equiv B_{3u}(1,2,1)\pmod3.}
\tag{12g}
\]

All \(B_r(q,q')\) vanish modulo three when either outer offset is not divisible by three. Equations (12f)–(12g) only compare indices in the original range \(0\le r<2h\). Since \(2h-1\equiv1\pmod3\), the final group has **only its first two entries**. Its nonexistent third coefficient is not set to zero or used to infer additional divisibility. In particular these templates do not imply a factor of three in the retained top diagonal correction.

When \(3\nmid n\), choosing the auxiliary prime with
\(m\equiv n^{-1}\pmod3\) makes \(h\equiv1\). This condition is compatible with the previously considered choices \(m\equiv\pm1\pmod{144}\): take the sign that equals \(n^{-1}\) modulo three. Thus the theorem applies to that arithmetic subroute as well. It remains a coefficient-support statement, and every forbidden row remains present with its actual factor of three when observation valuations are estimated.

## 3. Exact support and the prime-power carry filtration

The literal lower-index restriction in (4) immediately gives

\[
I_{a,e}(\Delta)=0\quad\text{if }\Delta>a+2h.
\tag{13}
\]

Indeed then \(b+k<0\) for every \(0\le k\le e\). This sharpens the old independent outer bounds: every singular row has \(q'\le q+a+2h\), so in particular \(q'\le11h-2\), not merely \(11h-1\). The endpoint rows also satisfy this inequality.

For \(p\in\{2,3\}\), define

\[
\nu_{p,j}=v_p\binom{h+j}{j}
=\sum_{v\ge1}\left(\left\lfloor\frac{h+j}{p^v}\right\rfloor
-\left\lfloor\frac h{p^v}\right\rfloor
-\left\lfloor\frac j{p^v}\right\rfloor\right),
\]

\[
L_{p,t}(h)=\max\{0\le j\le h:\nu_{p,j}<t\},\qquad t\ge1.
\tag{14}
\]

The integer \(\nu_{p,j}\) counts the carries when adding \(h\) and \(j\) in base \(p\). Formula (14), obtained directly from the factorial valuation formula, is a general digit criterion at every precision, not a scan of VOA parameters.

The exact degree of \(\mathscr B_h\) modulo \(p^t\) is \(L=L_{p,t}(h)\). Since \((1+z)^{a+h}\) is monic,

\[
\deg\bigl((1+z)^{a+h}\mathscr B_h(z)\bmod p^t\bigr)=a+h+L.
\tag{15}
\]

Consequently a raised coefficient outside \(e\le a+2h+L\) is divisible by \(p^t\). Equations (3), (13) then give complete-row support modulo \(p^t\):

\[
q\le a+4h+L\le6h+L-1,
\qquad q'\le q+a+2h\le10h+L-2.
\tag{16}
\]

All omitted-by-congruence rows remain in the full source with their actual factor \(p^t\). No singular series or raised-weight tail is discarded.

After retaining the top diagonal correction as in (7), the middle offset of a nonvacuum term is at most

\[
J_0+2h-2\le18h+2L-2-\varepsilon_3.
\]

Thus the coefficient layer supported by (16) fits the integer module and neutral cutoffs

\[
\boxed{B_L=19h+2L-2-\varepsilon_3,
\qquad D_L=21h+2L-3-\varepsilon_3-\kappa.}
\tag{17}
\]

The physical middle weight is \(h-\beta+j\), and the pair reconstruction needs neutral weight \(3h+j-\kappa-1\). The sector-two grades are smaller than \(B_L\); the primitive factor and explicit diagonal term use smaller carriers as well. At \(L=h\), this gives the exact rational full-source bounds

\[
\boxed{B_{\rm rat}=21h-2-\varepsilon_3,
\qquad D_{\rm rat}=23h-3-\varepsilon_3-\kappa,}
\tag{18}
\]

one grade below the preceding note's sufficient bounds, using (13).

There are closed first-layer formulas for both primes. If \(Q\) is the least power of two strictly greater than \(h\),

\[
\mathscr B_h(z)\equiv(1+z)^{Q-h-1}\pmod2,
\qquad L_{2,1}=Q-h-1.
\tag{19}
\]

This follows by truncating \((1+z)^{-h-1}\) below degree \(Q\), using \((1+z)^Q=1+z^Q\) modulo two. Here \(Q-h-1<h\), so the entire polynomial on the right survives the original truncation.

For three, write \(h=\sum h_i3^i\). If every digit \(h_i\) is 0 or 1, then \(L_{3,1}=h\). Otherwise let \(k\) be the highest position with \(h_k=2\). Then

\[
\boxed{L_{3,1}(h)=\sum_{i>k}h_i3^i+\sum_{i<k}(2-h_i)3^i.}
\tag{20}
\]

Indeed a unit \(b_j\) requires \(j_i\le2-h_i\) digit by digit. The largest allowed \(j\le h\) agrees with \(h\) above \(k\), is forced to zero at \(k\), and can take all remaining allowed lower digits. This proves (20), including the case where a naive untruncated power of \(1+z\) would have degree greater than \(h\).

## 4. A stronger dyadic support bound from the actual inner compiler

There is a further uniform gain at precision one. It does not require \(h\) odd. In a literal term of (4), the lower index gives the stronger bound

\[
\Delta\le a+2h-e+k.
\tag{21}
\]

Modulo two, (19) gives

\[
p_{a,e-h}\equiv\binom{a+Q-1}{e-h},
\qquad e\le a+h+Q-1.
\]

Put \(A=a+h\). A unit \(\binom{-A}{k}\) means that \(A-1\) and \(k\) have disjoint binary digits, since
\(\binom{-A}{k}=(-1)^k\binom{A+k-1}{k}\). Both are less than \(4Q\): \(A-1<3Q\) and \(k\le e\le A+Q-1<4Q\). Their carry-free sum is therefore at most \(4Q-1\), and

\[
\boxed{e+k\le A+Q-1+k\le5Q-1.}
\tag{22}
\]

Together with \(q\le2h+e\), (21) gives

\[
q+q'\le a+6h+e+k\le8h+5Q-2.
\tag{23}
\]

Every original summand outside (23) has an even integer coefficient before multiplication by the unchanged \(\tau_e\). Consequently every complete \(H\) and every normal-form coefficient outside (23) is even. The endpoint rows satisfy (23) trivially.

Keeping the highest diagonal row separately, the entire coefficient-unit layer therefore fits

\[
\boxed{B_2=11h+5Q-1-\varepsilon_3,
\qquad D_2=13h+5Q-2-\varepsilon_3-\kappa.}
\tag{24}
\]

For the allowed \(h=nm\), \(h\) has an odd prime divisor and hence is not a power of two. Thus \(Q\le2h-2\), and (24) improves (18) by at least nine neutral grades. It also improves the dyadic instance of (17). This is a theorem about the full source; it does not rely on the numerical cancellation pattern of a fixture.

## 5. Exact decompositions and signed valuation bounds

A coefficient congruence is not, by itself, a congruence for observations with unknown negative valuation. The discarded-by-congruence terms must stay visible. The following exact decomposition does that at all prime-power precisions.

Split only the **inner** polynomial in (1), and define the singular components

\[
H_a^{[j]}(q,q')=
\sum_{e=h}^{a+2h+j}
\binom{a+h}{e-h-j}\tau_e(q-h-1)I_{a,e}(q'-q),
\quad0\le j\le h.
\tag{25}
\]

The outer \(d_u\) and \(\tau_e\) in (25) are still the complete originals (2)–(3). The endpoint term remains separate. Then, exactly over \(A_m\),

\[
H_a=H_a^{\rm ep}+\sum_{j=0}^h b_jH_a^{[j]}.
\tag{26}
\]

Apply (6)–(7) to each component, retaining its own highest diagonal correction, and denote its complete singular observation by \(\mathfrak X^{[j]}\). Then

\[
\mathcal S=\mathcal E-\sum_{j=0}^h b_j\mathfrak X^{[j]},
\qquad \mathcal E=\mathcal S_0^2-\mathfrak X^{\rm ep}.
\tag{27}
\]

The component \(j\) fits (17) with \(L=j\), before any valuation estimate. The unchanged \(\mathcal E\) fits its smaller endpoint carrier and hence also \(D_0\). The endpoint simplification from the original source is used only for \(H^{\rm ep}\); it is not incorrectly imposed on the separate polynomial summands in (25).

Write \(\Gamma(D)=\gamma_D\) for the signed finite neutral Gram/trace exponent of [contracted neutral return](contracted-neutral-return.md), and let \(\rho_p=v_\pi(p)\). The exact two-pair versus diagonal estimate is

\[
f_\delta(x)=\min(-2x,\delta-x).
\]

Equations (26)–(27) give the coefficient-sensitive sufficient bound

\[
\boxed{v_\pi(\mathcal S)\ge
\min_{0\le j\le h}
\left\{\rho_p\nu_{p,j}+f_\delta\bigl(\Gamma(D_j)\bigr)\right\}.}
\tag{28}
\]

The \(j=0\) term also bounds \(\mathcal E\); monotonicity of \(\Gamma(D)\) and monotone decrease of \(f_\delta\) justify this inclusion. Every high component remains present with its exact integer coefficient. In particular, one cannot replace (28) by the small-carrier estimate alone merely because the other coefficients vanish modulo \(p\).

For odd \(h\) and \(\varepsilon_3=1\), the complete diagonal gain (12) improves the old signed bound at the full rational cutoff. With \(\Gamma=\Gamma(D_{\rm rat})\),

\[
\boxed{v_\pi(\mathcal S)\ge
\min(-2\Gamma,\delta+\rho_2-\Gamma).}
\tag{29}
\]

This credits one actual factor of two and the unchanged explicit \(c\) to the diagonal row. The paired block still supplies its original \(c\). The top row has not been charged for a second arbitrary paired-block gain.

The diagonal pair itself only needs \(D_{\rm diag}=3h-\kappa-1\). Still assuming odd \(h\) and \(\varepsilon_3=1\), combining its factor two with the exact low/high decomposition certified by (23) gives the stronger two-window bound

\[
\boxed{v_\pi(\mathcal S)\ge
\min\left\{
-2\Gamma(D_2),\quad
\rho_2-2\Gamma(D_{\rm rat}),\quad
\delta+\rho_2-\Gamma(D_{\rm diag})
\right\}.}
\tag{30}
\]

Here the first term bounds the unchanged primitive square and all nonvacuum rows inside the dyadic support window. Every nonvacuum row outside it retains its factor two and uses the full rational carrier, giving the second term. The third term is the retained complete diagonal correction. For \(\varepsilon_3=2\), (11) alone does not justify adding \(\rho_2\) to the diagonal estimate, so (29)–(30) are not asserted in that case.

None of (28)–(30) proves that the corresponding actual signed Gram exponents are small enough. These formulas isolate the known coefficient divisibility from the still unknown observation costs, at the original \(c^2\) normalization.

## 6. What the normal form can and cannot make divisible

For fixed \((q,q')\), form the length-\(2h\) coefficient vector \(v\) with
\(v_{s_a}=\gamma_aH_a(q,q')\), and zero entries elsewhere. Formula (6) is the lower triangular binomial transform

\[
B_r=\sum_{s\le r}\binom{-p_0}{r-s}v_s,
\qquad
v_s=\sum_{r\le s}\binom{p_0}{s-r}B_r.
\]

Both matrices are triangular with diagonal one over \(A_m\). Hence

\[
\boxed{(B_0,\ldots,B_{2h-1})
=(\gamma_hH_h,\ldots,\gamma_{2h-1}H_{2h-1})}
\tag{31}
\]

as coefficient ideals over \(A_m\), or after passage to \(R\). Thus the complete normal-form change itself cannot manufacture a common prime factor. Additional arithmetic must come from the actual source coefficients, as in (8)–(30), or from further actual relations among the observations.

There is a concrete full singular row remaining after the new support reductions. For the legal basic fixture \(h=m=5\), \(\beta=1/5\), \(\kappa=1\),

\[
\boxed{B_0(6,6)=H_9(6,6)
=\frac{86007269689576681572081264002452759}{5^{47}}
\equiv1\pmod2,\quad\equiv2\pmod3.}
\tag{32}
\]

This includes all raised inputs and the complete outer singular kernel. It is consistent with (10): \(q=q'=6\), \(r=0\) are even. It is a surviving coefficient in the specified full carrier, not a freely assigned VOA observation or a counterexample to the target divisibility.

The fixture (32) does **not** satisfy the previously considered additional auxiliary-prime condition \(m\equiv\pm1\pmod{144}\). It is not used to make a claim under that extra hypothesis. Instead, there are separate verified complete rows with the stronger auxiliary condition:

\[
n=1,\quad m=h=433\equiv1\pmod{144},\quad
\beta=1/433,\quad\kappa=1,\quad\varepsilon_3=1,
\]

\[
\boxed{B_0(848,848)\equiv1\pmod2,\qquad
B_0(1026,1026)\equiv1\pmod3.}
\tag{32a}
\]

Here \(a=2h-1=865\), \(\gamma_a=1\), and \(s_a=0\). Every other \(a\) in (6) has \(s_a>0\), so \(B_0(q,q)=H_{865}(q,q)\) exactly. Both offsets lie in the singular range, and the endpoint contribution is absent by its actual support.

For reproducibility, the original inner polynomial has 1,732 possible raised weights \(433\le e\le2164\). After its complete coefficient calculation, 16 coefficients remain nonzero modulo two and 18 modulo three. The checker evaluates (4) by its **entire original legal \(k\)-sum** and (3) by its **entire original \(u\)-sum** for each of these surviving weights, using the complete original \(g_u,d_u\). In the first row of (32a), the sole nonzero raised contribution is

\[
e=1457,\qquad t=q-h-1=414,\qquad h+e-1=1889;
\]

in the second it is

\[
e=1891,\qquad t=592,\qquad h+e-1=2323.
\tag{32b}
\]

Each contribution has residue one. All other original raised terms are first included in the exact coefficient reduction, then found to have zero residue; no tail is dropped on the basis of an unknown observation valuation. The record gives every nonzero raised coefficient and its separate \(\tau\), \(I\), and source-contribution residues.

Thus the stronger auxiliary congruence does not make all complete normal-form coefficients divisible by 2 or by 3 in this specified carrier. This is not a no-go theorem for that auxiliary-prime route: the actual observations can still satisfy further VOA relations or have their own divisibility, and the full coupled source can have cancellations. Equations (32a)–(32b) identify actual remaining coefficient rows on which such additional arithmetic is needed.

## 7. Exact retained verification

The [checker](../script/check-complete-source-congruences.py) and [record](../output/complete-source-congruences-check.json) do the following independently of any VOA dimension assignment:

- Compare exact factorial valuations with a digit-carry algorithm, verify all prime-power degree layers through precision four for \(1\le h\le128\), and directly expand the dyadic inner-star polynomial identities.
- Reconstruct the **complete** outer singular quotient by a short recurrence for actual parameter choices, including \((n,m,\kappa)=(3,7,2)\), where \(\varepsilon_3=2\), and \(m=431,433\). Verify its odd coefficients vanish, and check the appropriate last-compiler parity branch.
- Check the complete ternary outer quotient and actual last-compiler templates, including the exceptional \((n,m,\kappa)=(2,5,2)\) and both auxiliary signs \((n,m)=(1,433),(2,431)\). Directly calculate every complete weighted \(H\) and every \(B_r\) modulo three for the \(h=7\) and \(h=10\) cases, retaining the original full ranges, to verify (12a) and both template branches. Calibrate this independent modular calculation against every exact rational \(h=5\) row at both primes.
- For the entire \(h=m=5\) coefficient fixture, independently construct every kernel component (25), sum them with their exact \(b_j\), restore the endpoint rows, and compare with all original \(H_a(q,q')\) from the previous checker.
- Check every full normal-form coefficient, its two prime-adic coefficient-ideal contents, the complete parity and support rules, every retained top diagonal row, and the exact unit row (32).
- Independently evaluate the literal full \(k\)- and \(u\)-sums of the selected \(m=433\) rows (32a), recording every raised contribution. These rows satisfy the stronger auxiliary-prime condition and retain the same original two-dual source normalization.

The bounds for that full fixture are \(D_{\rm rat}=110\), \(D_2=101\), and \(D_{L_{3,1}}=106\), where \(L_{3,1}=3\). Further fixture-specific cancellations give smaller unit supports, but they are recorded only as checks and are not substituted for the general theorems. The next arithmetic task is to bound or evaluate the actual remaining observations in these coupled source rows; the target \(12\mid n\dim V_n\) remains open.

# Conductor type and a repaired type-III Chern bound

Date: 2026-10-28 (Asia/Shanghai). Status: new derived result with a complete argument, pending independent mathematical review. This note continues the published normalization calculation. It proves a uniform Chern lower bound for all degree-one Stein contractions whose image curve has local Cohen–Macaulay type at most two. The general deformation-finiteness proposition, unrestricted center-type bound, and positive-cube shortcut remain open.

Seventh-batch continuation: [the degree-two smooth-image theorem](type-iii-smooth-image.md) eliminates image singularities in that precise contraction sector. The higher-type conductor deficit studied here remains a degree-one boundary; its bounds are not needed to recover \(c_2E\ge-2\) in degree two.

Eighth-batch continuation: [the canonical conic theorem](type-iii-conic-normalization.md) proves that **every** coefficient counted below is one. Thus \(B=h^*Z\), \(\ell=b=\deg Z\), \(N_2=0\), and the normalized exceptional surface is a Du Val conic bundle with \(n=\deg\Delta\). The formulas and low-type bounds in this note are unchanged, but their correction terms are now intrinsic geometric divisors. Higher-type conductor gluing remains open; in particular a smooth normalized fiber mapping two to one pays no discriminant cost.

## Result

Keep the setup of [the normalization note](type-iii-conductor.md): \(f:X\to Y\) is an actual primitive projective crepant type-III contraction from a smooth projective \(K\)-trivial threefold, with exceptional prime \(E\) and reduced integral image curve \(C\). Assume the generic fiber of \(E\to C\) is geometrically integral, equivalently its normalization has degree-one Stein type. Let

\[
\tau:T=C^{\mathrm n}\longrightarrow C,\qquad
g=g(T),\qquad
\delta=\ell(\tau_*\mathcal O_T/\mathcal O_C).
\]

Write \(\mathfrak c_C\) for the curve conductor and

\[
c=\ell(\tau_*\mathcal O_T/\mathfrak c_C).
\]

There is an intrinsic ideal

\[
J\subseteq\mathfrak c_C\subseteq\mathcal O_C
\subseteq\tau_*\mathcal O_T
\]

which is also an invertible ideal on \(T\). Put

\[
\ell=\ell(\mathcal O_T/J).
\]

Here and below these lengths are complex vector-space dimensions, summed over the finite support. There is an integer \(n\geq0\) such that

\[
\boxed{E^3=8(1-g)-4\ell-n,}
\qquad
\boxed{c_2(X)E=4(g-1)-12\delta+8\ell+2n.}
\tag{C1}
\]

The integer \(n\) counts exactly the unit coefficients in any vertical blowdown sequence described below. The [eighth-batch strengthening](type-iii-conic-normalization.md) shows that these are all the blowdowns and that \(n=\deg\Delta\) for the normalized conic bundle. The identities also make its independence of the chosen ruled model explicit.

For each singular point \(p\in C\), let

\[
\delta_p=\ell(\overline{\mathcal O_{C,p}}/\mathcal O_{C,p}),
\quad
c_p=\ell(\overline{\mathcal O_{C,p}}/\mathfrak c_{C,p}),
\quad
t_p=\operatorname{type}(\mathcal O_{C,p}).
\]

Then

\[
\delta_p\leq t_p(c_p-\delta_p)
\tag{C2}
\]

and therefore

\[
\boxed{
c_2(X)E
\geq4(g-1)
+\sum_{p\in\operatorname{Sing}C}
\left(-4+\frac8{t_p}\right)\delta_p
+2n.}
\tag{C3}
\]

In particular,

\[
\boxed{
t_p\leq2\ \text{at every singular point}
\quad\Longrightarrow\quad
c_2(X)E\geq4(g-1)\geq-4.}
\tag{C4}
\]

This hypothesis holds in particular when every singular point of \(C\) has multiplicity at most three. It also holds for the Brown–Wemyss \((3,4,5)\) curve germ. Smoothness of the image, normality of \(E\), and log canonicity of \((X,E)\) are not assumed.

## A sharper defect for the flop argument

Without restricting \(t_p\), define the nonnegative integer

\[
\mathcal D(C)=
\sum_{p\in\operatorname{Sing}C}
(3\delta_p-2c_p)_+.
\tag{C5}
\]

Then

\[
\boxed{
c_2(X)E\geq4(g-1)-4\mathcal D(C)+2n
\geq-4-4\mathcal D(C).}
\tag{C6}
\]

Every point of local type one or two has zero contribution to \(\mathcal D(C)\). Thus the previously used \(-4-12\delta\) endpoint bound can be replaced by \(-4-4\mathcal D(C)\) in the degree-one Stein conductor/flop synthesis. Accumulation escape measured by this argument must occur through higher-type conductor deficit, rather than through arbitrary arithmetic genus.

## The vertical coefficient restriction

Let \(\nu:E^{\mathrm n}\to E\) be the normalization, \(\mu:S\to E^{\mathrm n}\) its minimal resolution, and

\[
M=(\nu\mu)^*K_E,\qquad B=M-K_S\geq0.
\]

The previous note proves that \(E^{\mathrm n}\) has rational singularities and \(B\) is effective and vertical over \(T\). Since \(-E\) is \(f\)-ample, \(-M\) is nef over \(T\); it is the pullback of a relatively ample class on \(E^{\mathrm n}\). On a general fiber \(F\),

\[
-MF=2.
\tag{C7}
\]

Contract a vertical \((-1)\)-curve \(Z_j\) by
\(\sigma_j:S_j\to S_{j-1}\), and let \(M_{j-1}\) be the pushforward of \(M_j\). Write

\[
M_j=\sigma_j^*M_{j-1}+a_jZ_j.
\]

Then

\[
a_j=-M_jZ_j\geq0.
\tag{C8}
\]

Anti-nefness over the base persists after this contraction. Indeed, for a vertical curve \(A'\) downstairs, with strict transform \(A\),

\[
M_{j-1}A'
=M_jA-a_j(Z_jA)\leq0.
\tag{C9}
\]

The coefficient of \(Z_j\) in the total fiber containing it is a positive integer \(m_j\). All component degrees against \(-M_j\) are nonnegative integers and their fiber-weighted sum is two. Hence

\[
0\leq m_ja_j\leq2,\qquad
\boxed{a_j\in\{0,1,2\}.}
\tag{C10}
\]

This is stronger than the earlier sum-of-squares bookkeeping. The argument does not require a special choice of vertical contraction order.

Let \(N_i\) count the coefficients equal to \(i\), for \(i=1,2\). For the previous quantities \(q=\sum a_j^2\) and \(s=\sum a_j\),

\[
q=N_1+4N_2,\qquad
s=N_1+2N_2,\qquad
\frac{q-s}{2}=N_2.
\tag{C11}
\]

At the ruled endpoint, write \(B_0=\sum b_pF_p\) and \(b=\sum b_p\). The same intersection calculation as before gives

\[
-\frac{MB}{2}=b+N_2.
\tag{C12}
\]

For degree-two Stein type the general normalized fiber has \(-MF=1\); exactly the same argument gives \(a_j\in\{0,1\}\). This does not control the separate horizontal section self-intersection in that sector.

## The pushed conductor ideal

Let \(I\) be the conductor of \(E^{\mathrm n}\to E\), regarded as a common ideal on \(E\) and \(E^{\mathrm n}\). Normalization duality and rationality of the normalized surface singularity identify

\[
R\mu_*\mathcal O_S(-B)=I.
\tag{C13}
\]

The divisor \(-M\) is nef and big relative to \(h:S\to T\): nefness was just proved, and its degree on the general fiber is two. Relative Kawamata–Viehweg vanishing, for example [Murayama, Theorem A(i)](https://api.algebraicgeometry.nl/Article/20827/2025-1-003.pdf#page=2), applied to

\[
\mathcal O_S(-B)=\mathcal O_S(K_S-M)
\]

therefore gives

\[
R^1h_*\mathcal O_S(-B)=0.
\tag{C14}
\]

This is the additional vanishing used in the present note. It does not require \(-M\) to be globally big.

Because \(B\) is effective and vertical, \(h_*\mathcal O_S(-B)\) is a nonzero invertible ideal \(J=\mathcal O_T(-Z)\subseteq\mathcal O_T\), with \(Z\) effective. Equation (C13) identifies its finite pushforward to \(C\) with \(f_*I\). Since \(I\) is a common conductor ideal, \(J\) is an \(\mathcal O_T\)-ideal contained in \(\mathcal O_C\). The curve conductor is the largest such common ideal, so

\[
J\subseteq\mathfrak c_C.
\tag{C15}
\]

No assertion that the base conductor pulls back to the surface conductor is made. The inclusion above follows by pushforward and the common-ideal property.

Equation (C14), Riemann–Roch on \(T\), and surface Riemann–Roch give

\[
\chi(\mathcal O_S(-B))
=\chi(J)
=1-g-\ell,
\]

\[
\chi(\mathcal O_S(-B))
=1-g+\frac{B(B+K_S)}2
=1-g+\frac{MB}{2}.
\]

Consequently

\[
\boxed{\ell=-\frac{MB}{2}=b+N_2,\qquad\ell\geq c.}
\tag{C16}
\]

Substitute (C11) and (C16) into the previous exact cube and Chern formula. With \(n=N_1\), this proves (C1).

The earlier conductor-scheme term is now intrinsic as well. If \(D\subset E\) is the conductor subscheme, then

\[
h^0(D,\mathcal O_D)=\ell-\delta.
\tag{C17}
\]

This follows either from the earlier Euler identity or by pushing
\(0\to I\to\mathcal O_E\to\mathcal O_D\to0\), using (C14). In particular, every new inequality below retains the full conductor scheme.

## The local type inequality

Here is a proof of (C2) which also covers a reduced curve singularity with several analytic branches. Completion preserves every length and the Cohen–Macaulay type, so let \((R,\mathfrak m)\) be a complete reduced one-dimensional local complex algebra. Let \(\overline R\) be its finite normalization, \(\mathfrak c\) its conductor, and \(\omega_R\) a canonical module. Set

\[
\delta=\ell(\overline R/R),\qquad
c=\ell(\overline R/\mathfrak c),\qquad
t=\mu_R(\omega_R).
\]

The ring \(R\) is Cohen–Macaulay, and \(t\) is its Cohen–Macaulay type. In particular,

\[
\ell(R/\mathfrak c)=c-\delta.
\tag{C18}
\]

Apply \(\operatorname{Hom}_R(-,\omega_R)\) to
\(0\to R\to\overline R\to\overline R/R\to0\). Both \(R\) and \(\overline R\) are maximal Cohen–Macaulay modules. Local duality therefore gives

\[
0\to\operatorname{Hom}_R(\overline R,\omega_R)
\to\omega_R
\to\operatorname{Ext}^1_R(\overline R/R,\omega_R)
\to0,
\tag{C19}
\]

and the last term has length \(\delta\).

Regard \(\operatorname{Hom}_R(\overline R,\omega_R)\) as a submodule of \(\omega_R\) by evaluation at one. Since \(\mathfrak c\overline R\subseteq R\),

\[
\mathfrak c\,\omega_R
\subseteq\operatorname{Hom}_R(\overline R,\omega_R).
\tag{C20}
\]

Explicitly, \(aw\), with \(a\in\mathfrak c\) and \(w\in\omega_R\), defines the map \(z\mapsto azw\) on \(\overline R\). Hence the finite-length quotient in (C19) is a quotient of \(\omega_R/\mathfrak c\omega_R\), itself generated by at most \(t\) elements over \(R/\mathfrak c\). Therefore

\[
\delta
\leq\ell(\omega_R/\mathfrak c\omega_R)
\leq t\,\ell(R/\mathfrak c)
=t(c-\delta).
\]

This proves (C2). The unibranch inequality is classical; for example, Oneto–Zatini study the nonnegative invariant \(t(c-\delta)-\delta\). The argument above supplies the precise reduced multibranch scope needed here.

## Chern consequence and multiplicity criterion

Since \(\ell\geq c=\sum c_p\), (C1) gives

\[
c_2(X)E
\geq4(g-1)+\sum_p(8c_p-12\delta_p)+2n.
\tag{C21}
\]

Inequality (C2) is equivalent to
\(c_p\geq(1+1/t_p)\delta_p\); substitution proves (C3). When every \(t_p\leq2\), all summands in (C3) are nonnegative, proving (C4). Dropping only the positive terms in
\(8c_p-12\delta_p=4(2c_p-3\delta_p)\) proves (C6).

For the multiplicity criterion, choose a minimal parameter reduction \(x\) at a singular curve point, possible over the infinite residue field. The Artin ring \(A=R/(x)\) has length equal to the multiplicity \(m(R)\), and

\[
t(R)=\dim_{\mathbb C}\operatorname{Soc}(A).
\]

If \(R\) is singular, then \(A\) is not a field and its socle lies in its maximal ideal. Thus

\[
t(R)\leq m(R)-1.
\tag{C22}
\]

Every singular point of multiplicity at most three therefore has type at most two. At a smooth point the conductor defect is zero.

The higher-type estimate can also be recorded directly:

\[
\mathcal D(C)
\leq
\sum_{p:t_p\geq3}
\left(1-\frac2{t_p}\right)\delta_p.
\tag{C23}
\]

This is a relative bound, not a uniform bound on the total right-hand side.

## The precise negative-Chern branch

The repaired Chern bound does not repair the earlier positive-cube implication. Assume every singular point has type at most two and put

\[
\kappa=2\ell-3\delta\in\mathbb Z_{\geq0}.
\]

Then (C1) becomes

\[
c_2(X)E=4(g-1)+4\kappa+2n.
\tag{C24}
\]

If \(c_2(X)E<0\), necessarily

\[
g=0,\qquad \kappa=0,\qquad n\in\{0,1\}.
\tag{C25}
\]

In particular \(c_2E\in\{-4,-2\}\). Moreover, \(J=\mathfrak c_C\), and every singular point satisfies

\[
2c_p=3\delta_p.
\tag{C26}
\]

Indeed,

\[
0=\kappa
=2(\ell-c)+\sum_p(2c_p-3\delta_p)
\]

is a sum of nonnegative integers. Equality of the finite colengths and the inclusion \(J\subseteq\mathfrak c_C\) give equality of the ideals. At every singular point the local type is exactly two, and \(\delta_p\) is even. Consequently

\[
\boxed{E^3=8-6\delta-n.}
\tag{C27}
\]

If \(C\) is smooth, this is the classical positive-cube value \(8\) or \(7\). If \(C\) is singular, then \(\delta\geq2\), and (C27) is negative. Existence of such a compact exceptional divisor has not been established; these are necessary conditions in a remaining numerical branch.

This distinction matters for the research program. The endpoint Chern budget can now be repaired in this sector, so the signed-flop synthesis can use it. The old argument producing an attained null contraction from positive cube remains unavailable in the singular branch.

## The new local example is covered numerically

The Brown–Wemyss center has completed local ring

\[
R=\mathbb C[[s^3,s^4,s^5]].
\]

Its normalization quotient has basis \(s,s^2\), so \(\delta=2\). Its conductor is \(s^3\mathbb C[[s]]\), hence \(c=3\). Thus \(2c=3\delta\). The multiplicity is three and the ring is not Gorenstein; equivalently its type is two. This also follows from the two socle generators in its Artin parameter quotient.

Any compact type-III realization in the degree-one Stein sector whose only image singularities have this type satisfies the restored \(c_2E\geq-4\), regardless of how many such points occur. The local contraction alone does not provide a compact realization, and it still does not fix the global \(\ell,n\).

If such a realization had rational normalization and exactly one \((3,4,5)\) point, its negative-Chern branch would force \(\ell=3\), \(n=0\) or \(1\), and

\[
(c_2E,E^3)=(-4,-4)
\quad\text{or}\quad(-2,-5).
\]

These are allowed pairs under the proved necessary identities, not claimed geometric examples.

## A boundary to the purely ring-theoretic argument

No reduced-curve theorem alone can replace the type restriction. For

\[
R_m=\mathbb C[[s^m,s^{m+1},\ldots,s^{2m-1}]],\qquad m\geq4,
\]

one has

\[
\delta=m-1,\qquad c=m,\qquad t=m-1,
\qquad 3\delta-2c=m-3.
\tag{C28}
\]

The conductor deficit grows without bound. These rings are explicit curve singularities; they have not been realized as centers of the required smooth crepant threefold contractions. Excluding their higher-type behavior, or charging it to the integer \(n\) or other ambient geometry, is the remaining task.

For degree-two Stein type, the vertical coefficient improvement gives \(q=s=n\), but the horizontal conductor section self-intersection still has no lower bound from this argument. It is not legitimate to transfer the degree-one result to that sector.

## Remaining task

The uniform estimate is now proved for the full low-type image sector, including the currently known singular-image obstruction. What remains is to prove that actual degree-one Stein centers have type at most two, or more weakly that their total deficit \(\mathcal D(C)\) is controlled relative to the marked seed data. The local single-curve contraction-algebra results do not currently supply such a global assertion for every primitive type-III contraction.

The degree-two Stein sector remains separate. No statement here reinstates an unrestricted prime-divisor Chern bound, the universal positive-cube shortcut, or deformation finiteness.

## Reference

* [Previous normalization note](type-iii-conductor.md), from published research-atlas-cache batch c2250b3; supplies the rational normalization, effective resolution conductor, and initial exact identities.
* [Pinned source Euler correction](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-deformation-finiteness/work/general-type-iii-euler-correction.md); supplies the arithmetic-genus identity and the original proof-scope correction.
* [A. Oneto and E. Zatini, A classification of one-dimensional local domains based on the invariant \((c-\delta)r-\delta\), arXiv:0905.4819](https://arxiv.org/abs/0905.4819); provenance for the classical unibranch type/conductor inequality. Its use here is accompanied by a complete canonical-module proof which includes several analytic branches.
* [J. Kollár, Duality and normalization, arXiv:1811.00042](https://arxiv.org/abs/1811.00042); conductor duality used in the previous note and in (C13).
* [G. Brown and M. Wemyss, The Classification of Smooth 3-fold Flops, arXiv:2610.31073v1](https://arxiv.org/html/2610.31073v1), Example 9.13, Proposition 9.14 and Remark 9.17; the actual local \((3,4,5)\) center and the limitation of the old smooth-image assertion.

The only new geometric vanishing input beyond the previous note is relative Kawamata–Viehweg vanishing for \(K_S-M\), with the relative nefness and bigness of \(-M\) verified above. No accepted OpenAI input theorem is needed.

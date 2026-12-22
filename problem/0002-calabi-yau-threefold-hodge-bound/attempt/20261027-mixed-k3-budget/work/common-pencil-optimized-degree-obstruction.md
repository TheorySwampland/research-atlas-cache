# Optimizing the common pencil does not bound exceptional degree from individual caps

Date: 2026-10-28 (Asia/Shanghai). Status: a new obstruction to a proposed geometric reduction, with an exact lattice certificate. The construction consists of actual marked smooth caps and their actual conic endpoints. It does not construct jointly polarized, normally matched, smoothable two-cap data, and it is not a counterexample to the Calabi–Yau Hodge problem.

## Result

There are a fixed smooth projective K3 surface \(S\), a fixed nonsymplectic involution \(\sigma\), a fixed rational surface \(B\), and two sequences of actual marked cap-boundary maps
\[
h_{\pm n}:S\longrightarrow B,\qquad n\ge1,
\tag{OP1}
\]
each generically of degree two with deck involution \(\sigma\), whose exceptional configurations each consist of one smooth rational root \(C_{\pm n}\). The set
\[
\mathscr P_\sigma=
\{F\in\operatorname{NS}(S):
F\ne0\text{ primitive integral nef},\ F^2=0,\ \sigma^*F=F\}
\tag{OP2}
\]
is nonempty and independent of \(n\).

Put
\[
\lambda=17+12\sqrt2,\qquad q_n=\lambda^n+\lambda^{-n},
\]
or equivalently
\[
q_0=2,\quad q_1=34,\quad q_{n+1}=34q_n-q_{n-1}.
\tag{OP3}
\]
Then
\[
\boxed{
\min_{F\in\mathscr P_\sigma}
F(C_{-n}+C_n)\ \ge\ \frac{q_n-2}{4}
\longrightarrow\infty.
}
\tag{OP4}
\]
The right side is an integer. The estimate actually holds for every nonzero integral nef isotropic class on \(S\), whether or not it is invariant under \(\sigma\).

Thus the exceptional-degree parameter in the
[horizontal-exceptional theorem](common-pencil-horizontal-exceptional-budget.md)
cannot be bounded using individual actual-cap realizability and the freedom to select a common pencil alone. The preceding
[marked \((2,3)\) example](common-pencil-horizontal-contraction-geometry.md)
left a different common pencil of small degree; the present construction removes that possibility for these marked pairs.

The full source hypotheses include additional joint polarization, complementary allocation, normal-matching and smoothing conditions. None of them is inferred for (OP1). The result identifies a missing input to a uniform-\(H\) strategy; it does not exclude a more refined allocation bound with \(H\) itself unbounded.

## 1. Geometric input and a genuine single cap

Use the unnodal Coble surface and cap constructed in
[the nontrivial-base example](common-pencil-nontrivial-base-exceptional-bound.md).
The geometric basis of \(\operatorname{Pic}(Y)\) is
\[
h,e_1,\ldots,e_{10},\qquad
h^2=1,\quad e_j^2=-1,\qquad
k=K_Y=-3h+\sum_{j=1}^{10}e_j,\quad k^2=-1.
\tag{OP5}
\]
The distinct exceptional curves are denoted \(E_j\). Let
\(\pi:S\to Y\) be the canonical double cover, with ramification root \(R\).
Then
\[
R=-\pi^*k,\qquad C_0=\pi^*E_{10}
\tag{OP6}
\]
are smooth rational \((-2)\)-curves meeting transversely in two points.

The external existence and automorphism inputs are
[Cantat–Dolgachev, *Rational surfaces with a large group of automorphisms*, arXiv:1106.0930v2](https://arxiv.org/html/1106.0930v2):
Proposition 3.1 and Theorem 3.2 give the Halphen pencils used here; the opening of §3.3 identifies norm-minus-two reflections with Weyl reflections; Theorem 3.5 realizes \(W_{10}(2)\) by automorphisms; Remark 3.12 gives the canonical K3 cover. The companion note supplies the cap construction and its scaling verification. The arithmetic and uniform all-pencil estimate below are proved directly.

For clarity, the cap is not merely an abstract lattice example. Blow down \(E_{10}\) by \(b:Y\to B\), and write \(L=-K_B\). On
\[
W=\mathbb P_B(\mathcal O_B\oplus L)
\]
the anti-canonical double-cover surface has one ordinary double point. Blowing up that point gives a smooth rationally connected cap \(V\) with smooth anticanonical boundary \(S\). Its actual scaling MMP contracts the point exceptional divisor and then takes the \(\mathbb P^1\)-bundle \(W\to B\). The resulting boundary map is
\[
h_0=b\pi,\qquad \operatorname{Exc}(h_0)=C_0.
\tag{OP7}
\]
In the companion notation its initial normal is \(2R\), its transported terminal normal is \(2(R+C_0)\), and its signed trace correction is \(4C_0\). These facts are established before any change of marking.

## 2. Two integral parabolic isometries and their product

Set, on \(Y\),
\[
f=e_9-k,\qquad g=e_{10}-k,\qquad v=e_1-e_2.
\tag{OP8}
\]
The numerical identities are
\[
f^2=g^2=0,\quad fg=1,\quad v^2=-2,\quad
fv=gv=kf=kg=kv=0.
\tag{OP9}
\]
Both \(f\) and \(g\) are nef: twice each is the pullback of an actual Halphen pencil. Define
\[
T_f(x)=x+2(xf)v-\bigl(2xv-4xf\bigr)f,
\tag{OP10}
\]
and define \(T_g\) by replacing \(f\) with \(g\). For a root \(a\), let
\(r_a(x)=x+(xa)a\). Direct substitution gives
\[
T_f=(r_{v+f}r_v)^2,\qquad
T_g=(r_{v+g}r_v)^2.
\tag{OP11}
\]
The three roots involved have square minus two and lie in \(k^\perp\).
Moreover, for every integral \(x\in\operatorname{Pic}(Y)\),
\[
T_f(x)-x,\ T_g(x)-x\in2k^\perp.
\tag{OP12}
\]
This checks the congruence on the entire Picard lattice, as required by the cited automorphism theorem, rather than only on a convenient subspace.

Consequently
\[
w=T_fT_g\in W_{10}(2)
\]
is realized by an actual automorphism \(a\) of \(Y\). We choose the action convention \(a^*=w\). On the ordered basis \((f,g,v)\), its column matrix is
\[
[w]=
\begin{pmatrix}
25&4&20\\
4&1&4\\
10&2&9
\end{pmatrix},
\qquad
\operatorname{Gram}(f,g,v)=
\begin{pmatrix}
0&1&0\\
1&0&0\\
0&0&-2
\end{pmatrix}.
\tag{OP13}
\]
It is an isometry, and
\[
\det(tI-[w])=(t-1)(t^2-34t+1).
\tag{OP14}
\]
It fixes \(k\), and acts identically on the orthogonal complement of
\(\langle f,g,v\rangle\) within \(k^\perp\).

The unique branch divisor is preserved by \(a\). Since the cover is defined from \(-K_Y\), the automorphism lifts to an automorphism \(\gamma\) of \(S\); a scalar discrepancy in the defining branch section is absorbed by a square root over \(\mathbb C\). Every such lift commutes with the deck involution. No appeal to a classification of positive-entropy K3 automorphisms is needed.

## 3. An exact positive-plus-negative decomposition

Introduce the rational divisor classes on \(Y\)
\[
t=-f+g+v,\qquad
u=g-\frac14t=\frac14(f+3g-v).
\tag{OP15}
\]
Here \(t\) is a divisor class, not a deformation parameter. The matrix gives
\[
wt=t,\qquad t^2=-4,\qquad
u^2=\frac14,\qquad ut=uk=0.
\tag{OP16}
\]
On \(t^\perp\cap\langle f,g,v\rangle\), the characteristic polynomial is
\(x^2-34x+1\). Since \(g=u+t/4\), for every \(n\ge0\),
\[
\boxed{w^ng+w^{-n}g=q_nu+\frac12t.}
\tag{OP17}
\]
For example, at \(n=0\) this is \(2g=2u+t/2\).

The nefness of \(u\) follows without an eigenvector sign assumption. The two classes \(w^ng\) and \(w^{-n}g\) are nef because \(w\) is an actual automorphism action. Divide (OP17) by \(q_n\) and let \(n\) increase. The closedness of the nef cone gives \(u\) nef. Its positive square makes it big.

Write
\[
u_S=\pi^*u,\qquad
z_S=\pi^*\left(\frac12t+2k\right),\qquad
A=4u_S=\pi^*(f+3g-v).
\tag{OP18}
\]
Finite pullback doubles intersection numbers, so
\[
u_S^2=\frac12,\qquad
u_Sz_S=0,\qquad z_S^2=-10,\qquad
A\text{ integral nef and big},\quad A^2=8.
\tag{OP19}
\]

Define the actual marked maps and their unique exceptional curves by
\[
h_n=h_0\circ\gamma^n,\qquad
C_n=(\gamma^n)^{-1}(C_0).
\tag{OP20}
\]
Each map is realized by the same cap \(V\) with its boundary identification changed by \(\gamma^n\). Since \(\gamma\) commutes with \(\sigma\), all deck involutions remain exactly \(\sigma\). On numerical classes,
\[
[C_n]=\pi^*(w^ne_{10})=\pi^*(w^ng+k).
\]
Consequently the reduced two-curve sum for \(n\ge1\) is
\[
\boxed{D_n:=C_{-n}+C_n=q_nu_S+z_S.}
\tag{OP21}
\]
The curves are distinct: already
\[
D_n^2=\frac{q_n^2}{2}-10>0,\qquad
C_{-n}C_n=\frac{q_n^2}{4}-3>2
\quad(n\ge1).
\tag{OP22}
\]
In particular their union cannot be contracted as a negative-definite root configuration, even though each endpoint contracts only one root and the deck group has order two.

## 4. A lower bound simultaneous for every pencil

Let \(F\ne0\) be any integral nef class with \(F^2=0\). Since \(u_S\) is nef and big, Hodge index gives
\[
x:=Fu_S>0.
\]
The integral class \(A=4u_S\) has positive integral intersection with \(F\), hence
\[
x=\frac{FA}{4}\ge\frac14.
\tag{OP23}
\]
Decompose
\[
F=2x\,u_S+F^\perp,\qquad
F^\perp u_S=0,\qquad (F^\perp)^2=-2x^2.
\]
The perpendicular space is negative definite and \(z_S\) lies in it. Thus
\[
|Fz_S|
=|F^\perp z_S|
\le\sqrt{2x^2\cdot10}=2\sqrt5\,x.
\tag{OP24}
\]
Using (OP21), for \(n\ge1\),
\[
FD_n\ge(q_n-2\sqrt5)x
\ge\frac{q_n-2\sqrt5}{4}.
\tag{OP25}
\]
The coefficient is positive for these \(n\); this is why the lower bound for \(x\) is used only after \(n\ge1\) has been imposed.

The recurrence implies \(q_n\equiv2\pmod4\). Write
\(q_n=4b_n+2\), where \(b_n=(q_n-2)/4\). Since \(2<\sqrt5<3\), the last member of (OP25) lies strictly between \(b_n-1\) and \(b_n\). Finally \(FD_n\) is integral, so
\[
\boxed{FD_n\ge b_n=\frac{q_n-2}{4}.}
\tag{OP26}
\]
This proves the bound simultaneously for the whole set of integral nef isotropic classes. No compactness assertion uniform in a varying K3, and no denominator bound for an arbitrary test class, has been inserted: \(S\) and the integral class \(A\) are fixed.

The invariant-pencil set in (OP2) is nonempty because
\(\pi^*g=R+C_0\) is the primitive nef fiber class constructed in the companion note. Both marked involutions equal \(\sigma\), so this is always a common invariant pencil, though it need not minimize the degree. Restricting (OP26) to \(\mathscr P_\sigma\) proves (OP4).

For the first four pairs:
\[
\begin{array}{c|r|r}
n&q_n&\text{uniform lower bound for }F(C_{-n}+C_n)\\ \hline
1&34&8\\
2&1154&288\\
3&39202&9800\\
4&1331714&332928
\end{array}
\]
These are lower bounds, not claimed exact minima.

## 5. What this rules out, and what it leaves open

The sixth-batch example showed failure of a degree bound for one specified pencil, while a different common pencil kept small degree. The present pairs satisfy the stronger all-pencil estimate (OP26). Therefore neither finite deck group, a fixed K3, a fixed conic target, nor actual individual smooth-cap realization suffices to bound the optimized exceptional degree.

This does not invalidate the \(H\)-dependent budget theorem: that theorem retained \(H\) explicitly and assumed the full actual paired setup for its allocation and whole-path conclusions. The present calculation also does not imply that occurrence mass, normalization genus, terminal topology, or Hodge numbers become unbounded.

No matching central ample polarization, d-semistable normal data, compatible internal links, or semistable smoothing has been constructed for the displayed pair of markings. A complete argument for the original problem would have to exploit those additional conditions or control the allocation in a way that does not require a bounded optimized \(H\).

The source unit remains pinned to
[8fd695b4692cba500887221f9a827c61d0c0cb93](https://github.com/TheorySwampland/calabi-yau-threefold/tree/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds).
This note neither upgrades the imported source proofs' review status nor claims an unrestricted Hodge bound or a counterexample to one.

## Exact arithmetic record

Run
\[
\texttt{uv run --no-project python script/check\_coble\_lattice.py}.
\]
The [script](../script/check_coble_lattice.py) verifies the root/reflection factorizations, the congruence on all eleven geometric-basis vectors, the isometry and inverse, the \(3\times3\) characteristic polynomial, (OP16)–(OP22), and the displayed recurrence values using integer and rational arithmetic. It also checks the companion parabolic degree \(8n^2\).

The [record](../output/coble-lattice-check.json) is a reproducible arithmetic certificate. It does not certify the external automorphism theorem, algebraic surface existence, nef-cone arguments, cap MMP, or any smoothing.


# Nontrivial pencil-base action does not bound exceptional fiber degree

Date: 2026-10-28, Asia/Shanghai. Status: a geometric obstruction realized by smooth rationally connected conic caps, with an explicit quadratic growth formula. The construction concerns individual caps and their actual boundary markings. It does not construct a jointly polarized semistable path or a Calabi–Yau Hodge counterexample. The external geometric input is the unnodal Coble-surface automorphism theorem, with its precise hypotheses recorded below.

## 1. The result and its role in the common-pencil reduction

The conditional bounds in [common-pencil-horizontal-exceptional-budget.md](common-pencil-horizontal-exceptional-budget.md) depend on
\[
H=F(E_1+E_2),
\tag{NB1}
\]
where \(F\) is a preserved primitive genus-one fiber class and \(E_i\) is the reduced exceptional configuration of the actual boundary map to the conic base. One proposed way to bound this integer was to use a nontrivial action of a deck involution on the base of \(|F|\). Its fixed divisor is then vertical.

The following theorem shows that this condition by itself does not bound the corresponding one-sided term.

**Theorem.** There are a fixed smooth projective complex K3 surface \(S\), a fixed nonsymplectic involution \(\sigma\), a fixed primitive nef genus-one fiber class \(F\), and actual marked boundary maps
\[
h_n:S\longrightarrow B,\qquad n=0,1,2,\ldots,
\tag{NB2}
\]
with all of the following properties.

1. The involution \(\sigma\) preserves \(F\), acts nontrivially on the base of \(|F|\), and has fixed locus equal to one smooth rational curve \(R\).
2. Each \(h_n\) is the boundary map of a smooth rationally connected cap whose Mori endpoint is a smooth \(\mathbb P^1\)-bundle over the same smooth rational surface \(B\). The cap and its MMP can be fixed as abstract varieties and morphisms; only the boundary marking changes.
3. The reduced \(h_n\)-exceptional divisor is a single smooth rational root \(C_n\). The maps have the same deck involution \(\sigma\), and
   \[
   \boxed{RC_n=2,\qquad FC_n=8n^2.}
   \tag{NB3}
   \]
4. Writing \(n_n\) for the transported endpoint normal and \(D_n\) for the full exceptional trace correction, the actual divisors satisfy
   \[
   \begin{gathered}
   n_n=2(R+C_n),\qquad n_nC_n=0,\qquad \Delta=0,\\
   n_n+\sigma^*n_n=4R+D_n,\qquad D_n=4C_n,\\
   \boxed{Fn_n=16n^2,\qquad FD_n=32n^2.}
   \end{gathered}
   \tag{NB4}
   \]

Thus neither \(FE\) nor the \(F\)-trace correction is uniformly bounded by the individual conic-cap hypotheses and nontrivial base action. In particular the local estimate \(RC\le2\), although sharp here, cannot be converted into an absolute estimate on \(FC\) when all fixed curves are rational.

The proof also supplies two actual automorphisms of the quotient surface whose product has the explicit hyperbolic action in (NB19). This is used in the separate [obstruction to optimizing the pencil](common-pencil-optimized-degree-obstruction.md).

## 2. The elliptic fixed-curve subcase is different

For orientation, suppose the fixed divisor of an involution with nontrivial base action contains a smooth elliptic curve \(Q\). Since \(Q\) is vertical and has self-intersection zero, it is an entire fiber of the primitive K3 pencil; there are no multiple fibers. Therefore
\[
Q\sim F.
\tag{NB5}
\]

For a horizontal exceptional root \(C\), pointwise fixedness is impossible: every fixed curve is vertical. If \(C\) is setwise invariant, the nonidentity involution of \(C\simeq\mathbb P^1\) has exactly two fixed points. At either such point the tangent direction of \(C\) has eigenvalue \(-1\), whereas the tangent direction of the fixed divisor has eigenvalue \(+1\). The intersections are transverse, so \(RC=2\).

If \(C\) and \(\sigma C\) are different roots, all intersections of \(C\) with the fixed divisor also belong to \(C\cap\sigma C\). In local coordinates where \(\sigma(x,y)=(x,-y)\), the intersection multiplicity with the fixed curve is at most that with the reflected curve. Negative definiteness of the exceptional configuration gives \(C(\sigma C)\le1\). Consequently
\[
FC=QC\le RC\le2.
\tag{NB6}
\]
Using only the K3 root-rank bound yields \(FE\le38\). The sharper quotient-rank bounds \(FE\le9\) for two elliptic fixed curves and \(FE\le18\) for exactly one elliptic fixed curve and no rational fixed curve are proved in [common-pencil-elliptic-fixed-locus-reduction.md, (EL9)–(EL14)](common-pencil-elliptic-fixed-locus-reduction.md). They are not needed below. The obstruction proved here has no elliptic fixed component.

## 3. Exact Coble input and the canonical K3 cover

We work over \(\mathbb C\). Choose a general unnodal Coble surface \(Y\) in the irreducible-boundary sense:
\[
K_Y^2=-1,\qquad |-K_Y|=\varnothing,\qquad
|-2K_Y|=\{\mathcal B\},
\tag{NB7}
\]
where \(\mathcal B\) is smooth rational, \(\mathcal B^2=-4\), and “unnodal” means that \(Y\) has no smooth rational \((-2)\)-curve.

We use the following precise input from Cantat–Dolgachev, [*Rational surfaces with a large group of automorphisms*, §3](https://arxiv.org/html/1106.0930v2).

- Theorem 3.2 and Remark 3.3 give the unnodal open locus.
- Proposition 3.1 identifies the blowdown of any \((-1)\)-curve as a Halphen surface of index two.
- Section 3.3 identifies every norm \(-2\) root of \(K_Y^\perp\cong E_{10}\) as a real root.
- Theorem 3.5 realizes the full congruence subgroup \(W_{10}(2)\) as actual automorphism actions.

The paper explicitly imposes both \(K_Y^2=-1\) and irreducibility of the anti-bicanonical curve in its definition for this section. No corresponding assertion for arbitrary generalized Coble surfaces is used.

Choose a geometric model of \(Y\) as the blowup of the ten ordinary nodes of a general rational plane sextic. This form of the general Coble example is also recorded by Serge Cantat and Romain Dujardin, [*Random dynamics on real and complex projective surfaces*, §3.4, arXiv:2006.04394v3 (2022)](https://arxiv.org/html/2006.04394v3). Let \(h,e_1,\ldots,e_{10}\) be its geometric basis and \(E_j\) the ten exceptional curves. Put
\[
k=K_Y=-3h+\sum_{j=1}^{10}e_j,\qquad
h^2=1,\quad e_j^2=-1,\quad he_j=e_je_l=0\ (j\ne l).
\tag{NB8}
\]
Then \(\mathcal B\) meets each \(E_j\) transversely in two distinct points.

Form the smooth double cover
\[
\pi:S\longrightarrow Y
\]
defined by the square root \(\mathcal O_Y(-K_Y)\) of \(\mathcal O_Y(\mathcal B)\). Its canonical bundle is trivial by the double-cover formula. Moreover
\[
\pi_*\mathcal O_S=\mathcal O_Y\oplus\mathcal O_Y(K_Y)
\]
and rationality of \(Y\), together with Serre duality, gives \(H^1(S,\mathcal O_S)=0\). Hence \(S\) is a K3 surface. Its deck involution \(\sigma\) is nonsymplectic and has fixed locus
\[
\pi^*\mathcal B=2R,\qquad R=-\pi^*k,\qquad R^2=-2.
\tag{NB9}
\]
There are no additional isolated fixed points, since this is a smooth branched double cover. The canonical-cover description agrees with Cantat–Dolgachev, Remark 3.12.

For every original exceptional curve, set
\[
C_j=\pi^*E_j.
\]
This is an irreducible smooth rational curve: its map to \(E_j\cong\mathbb P^1\) has degree two and is branched at exactly the two transverse intersections with \(\mathcal B\). Consequently
\[
C_j^2=-2,\qquad RC_j=2.
\tag{NB10}
\]

## 4. Primitive pencils with nontrivial deck action

Set
\[
f_j=e_j-k,\qquad F_j=\pi^*f_j=R+C_j.
\tag{NB11}
\]
The last equality holds as a divisor class. It gives \(F_j^2=0\), and the displayed representative is reduced and connected. It is nef: its intersection with \(R\) or \(C_j\) is zero, and its intersection with any other prime curve is nonnegative.

We verify both primitivity and the base action without an assumption about the generic-fiber involution. Blow down \(E_j\) by \(b_j:Y\to B_j\). The canonical formula gives
\[
f_j=b_j^*(-K_{B_j}).
\]
By the Halphen index-two property, \(|-K_{B_j}|\) has exactly one divisor, its half-fiber; that divisor avoids the point \(b_j(E_j)\). Also \(|E_j|=\{E_j\}\). Projection formula therefore gives
\[
\begin{aligned}
H^0(S,\mathcal O_S(F_j))
&=H^0(Y,\mathcal O_Y(f_j))
  \oplus H^0(Y,\mathcal O_Y(f_j+k)),\\
h^0(S,F_j)&=1+1=2.
\end{aligned}
\tag{NB12}
\]
These are the two opposite eigenspaces of the deck action.

The eigensection coming from \(H^0(Y,E_j)\), multiplied by the covering coordinate, has divisor \(R+C_j\). The other eigensection is the pullback of the half-fiber; its divisor is disjoint from \(R+C_j\). Thus the complete pencil \(|F_j|\) has no base points.

Its fibers are connected. Indeed, its Stein base is a smooth curve of genus zero, because \(H^1(S,\mathcal O_S)=0\). If its map to the original pencil base had degree \(d>1\), the pullback of \(\mathcal O_{\mathbb P^1}(d)\) would give at least \(d+1>2\) sections, contradicting (NB12). Hence \(d=1\). The general fiber is a smooth connected genus-one curve by generic smoothness and adjunction. In particular \(F_j\) is a primitive fiber class.

Finally the two one-dimensional eigenspaces in (NB12) have opposite signs. Their projectivization gives a nonidentity involution of the pencil base:
\[
\boxed{\sigma\text{ acts nontrivially on the base of every }|F_j|.}
\tag{NB13}
\]
The fiber \(R+C_j\) is of type \(I_2\). Only its component \(R\) is pointwise fixed. The other fixed point of the base involution corresponds to a fiber disjoint from \(R\), on which the involution has no fixed points. Thus a fiber over a fixed base point cannot automatically be included in the ramification divisor.

## 5. Explicit transformations and their actual realization

Use the three vectors
\[
f=f_9=e_9-k,\qquad g=f_{10}=e_{10}-k,\qquad v=e_1-e_2.
\]
Their intersection form is
\[
f^2=g^2=0,\qquad fg=1,\qquad v^2=-2,\qquad
fv=gv=0,\qquad fk=gk=vk=0.
\tag{NB14}
\]

For a norm \(-2\) vector \(a\), write \(r_a(x)=x+(xa)a\). All of \(v,v+f,v+g\) lie in \(K_Y^\perp\) and have norm \(-2\). The real-root fact in §3 makes their reflections elements of \(W_{10}\). Direct multiplication gives
\[
T_f=(r_{v+f}r_v)^2,\qquad
T_f(x)=x+2(xf)v-\bigl(2xv-4xf\bigr)f,
\tag{NB15}
\]
and the analogous formula defines \(T_g\).

For every \(x\in\operatorname{Pic}(Y)\),
\[
T_f(x)-x
=2\bigl((xf)v-(xv-2xf)f\bigr)\in2K_Y^\perp,
\tag{NB16}
\]
and likewise for \(T_g\). Thus they lie in the precise subgroup used by Theorem 3.5:
\[
W_{10}(2)=
\{w\in W_{10}:w(x)-x\in2K_Y^\perp
\text{ for every }x\in\operatorname{Pic}(Y)\}.
\tag{NB17}
\]
Checking only the restriction to \(K_Y^\perp\) would not be the stated hypothesis; (NB16) checks the full Picard lattice.

It follows that \(T_f,T_g\) are induced by genuine automorphisms of this fixed \(Y\). We use the action on divisor cycles; if the theorem is expressed using pullback, take the inverse automorphism to obtain this convention. Every automorphism of \(Y\) preserves the unique curve \(\mathcal B\) and the line bundle \(-K_Y\). It therefore lifts to an automorphism of \(S\); the two possible lifts differ by \(\sigma\) and both commute with \(\sigma\).

The transformations have the explicit iteration formula
\[
T_f^n(e_{10})=e_{10}+2nv+4n^2f,
\qquad n\in\mathbb Z.
\tag{NB18}
\]
This follows either by induction from (NB15), using \(e_{10}f=1\) and \(e_{10}v=0\), or by composing the transvections.

For use in the companion obstruction, put \(w=T_fT_g\). In the ordered column basis \((f,g,v)\),
\[
[w]=
\begin{pmatrix}
25&4&20\\
4&1&4\\
10&2&9
\end{pmatrix},
\qquad
\det(tI-[w])=(t-1)(t^2-34t+1).
\tag{NB19}
\]
Hence an actual automorphism inducing \(w\), and any lift to \(S\), has a hyperbolic action on the pulled-back Néron–Severi space with eigenvalue
\[
\lambda=17+12\sqrt2>1.
\tag{NB20}
\]
The class \(e_{10}=g+k\) is not periodic under \(w\). If \(w^m e_{10}=e_{10}\) for some \(m>0\), then \(w^m g=g\); on this three-dimensional space the only root-of-unity eigenvalue is \(1\), so this would imply \(wg=g\), contrary to the second column of (NB19). Thus the corresponding actual \((-1)\)-curve, and its pulled-back root, are nonperiodic.

## 6. A smooth actual conic cap realizing the boundary contraction

We now realize the map contracting \(C_{10}\) inside a genuine cap MMP. This step is needed because a formal surface double cover alone is not a conic endpoint construction.

Let
\[
b:Y\longrightarrow B
\]
blow down \(E_{10}\), and let \(D_B=b(\mathcal B)\). The surface \(B\) is smooth rational and Halphen of index two. The curve \(D_B\in|-2K_B|\) is irreducible with exactly one ordinary node at \(q=b(E_{10})\): the two transverse intersection points of \(E_{10}\) with \(\mathcal B\) produce its two distinct tangent directions. It has no other singularities because \(b\) is an isomorphism away from \(E_{10}\).

Put \(L=-K_B\). With the convention that projective bundles parametrize one-dimensional quotients, set
\[
f_W:W=\mathbb P_B(\mathcal O_B\oplus L)\longrightarrow B,
\qquad \xi=\mathcal O_W(1).
\]
Then
\[
K_W=-2\xi+f_W^*(K_B+L)=-2\xi.
\tag{NB21}
\]
The map \(f_W\) is a smooth Mori conic fibration: its fibers are \(\mathbb P^1\), the relative Picard number is one, and \(-K_W\) is relatively ample.

Let \(u\) be the tautological section of \(\xi\) from the summand \(\mathcal O_B\), and \(v\) the tautological section of \(\xi-f_W^*L\) from \(L\). If \(s\in H^0(B,2L)\) defines \(D_B\), the equation
\[
T=\{u^2=s\,v^2\}\subset W
\tag{NB22}
\]
defines an anticanonical divisor, because both terms are sections of \(2\xi\). It avoids the section \(v=0\). On \(v\ne0\), the ratio \(u/v\) is the fiber coordinate of \(L\), so \(T\to B\) is exactly the finite double cover branched along \(D_B\).

The only singular point \(p\in T\) lies over the ordinary node of \(D_B\). Analytically its equation is \(z^2=xy\), hence it is an \(A_1\) surface point of multiplicity two. Blow up the smooth ambient threefold at this point:
\[
\beta:V=\operatorname{Bl}_pW\longrightarrow W,
\]
and write \(Q_{\rm amb}\cong\mathbb P^2\) for its exceptional divisor. The strict transform \(S'\) of \(T\) is smooth. The exceptional curve of \(S'\to T\) is the smooth conic \(z^2=xy\) in \(Q_{\rm amb}\), and
\[
K_V=\beta^*K_W+2Q_{\rm amb},\qquad
S'=\beta^*T-2Q_{\rm amb}=-K_V.
\tag{NB23}
\]

The smooth surface \(S'\) is the previously constructed canonical cover \(S\). One can identify them directly: the pullback of the branch curve to \(Y\) is
\[
b^*D_B=\mathcal B+2E_{10}.
\]
Dividing the square coordinate by a local equation of \(E_{10}\) normalizes the pulled-back cover and leaves branch divisor \(\mathcal B\). This gives a smooth resolution of the same \(A_1\) double cover, hence the minimal resolution \(S'\). Under this identification,
\[
h_0=f_W\beta|_S=b\pi,
\qquad
Q_{\rm amb}|_S=C_{10}.
\tag{NB24}
\]
Since \(\pi\) is finite and \(b\) contracts exactly \(E_{10}\), this is the sole \(h_0\)-exceptional root.

The cap \(V\) is smooth, projective and rational: \(B\) is rational, \(W\) is a projective-line bundle over \(B\), and a point blowup preserves rationality. In particular it is rationally connected.

### 6.1. An actual ample scaling divisor selects this MMP

Choose an ample divisor \(A_B\) on \(B\), sufficiently positive that
\[
P_W=-K_W+f_W^*A_B
\]
is ample. Relative ampleness of \(-K_W\) ensures that such \(A_B\) exists. Choose a sufficiently small rational \(0<\epsilon<2\) such that
\[
P_V=\beta^*P_W-\epsilon Q_{\rm amb}
\tag{NB25}
\]
is ample.

For a line \(\ell\subset Q_{\rm amb}\),
\[
K_V\ell=-2,\qquad P_V\ell=\epsilon.
\]
At \(\lambda_0=2/\epsilon>1\),
\[
K_V+\lambda_0P_V
=\beta^*(K_W+\lambda_0P_W)
=\beta^*\bigl((\lambda_0-1)P_W+f_W^*A_B\bigr).
\tag{NB26}
\]
The divisor inside the pullback is ample. Thus (NB26) is nef and its zero curves are exactly those contracted by \(\beta\). For \(\lambda>\lambda_0\), adding \((\lambda-\lambda_0)P_V\) makes the divisor ample. For \(\lambda<\lambda_0\), its intersection with \(\ell\) is negative. Hence the first nef wall is exactly \(\lambda_0\) and its contraction is \(\beta\).

On \(W\), the next wall is exactly \(1\):
\[
K_W+P_W=f_W^*A_B.
\tag{NB27}
\]
For \(\lambda>1\) the divisor is ample; for \(\lambda<1\) it has negative intersection with every conic fiber. Its zero curves at \(1\) are precisely the fibers of \(f_W\). Thus the asserted cap MMP is actually selected by an ample rational scaling divisor, not merely a sequence of available contractions.

### 6.2. The actual normal and trace

Since \(v\) is nowhere zero on \(T\), \(\xi|_T\) is the pullback of \(L\). Let \(\mu:S\to T\) be the resolution. The transported endpoint normal is
\[
n_0=\mu^*(T|_T)=2h_0^*L
=2\pi^*(e_{10}-k)=2(R+C_{10}).
\tag{NB28}
\]
Therefore
\[
n_0C_{10}=0.
\]
The original smooth-cap normal is
\[
N_{S/V}=n_0-2C_{10}=2R.
\tag{NB29}
\]
The conic discriminant is empty because \(W\to B\) is smooth. Both \(R\) and \(C_{10}\) are invariant, so the full trace identity is
\[
n_0+\sigma^*n_0=4R+4C_{10}.
\tag{NB30}
\]
In particular the actual correction is \(D_0=4C_{10}\). It satisfies [the preceding signed-trace estimate](orbit-root-discriminant-budget.md), \(D_0\le1360E_0\), with \(E_0=C_{10}\), as well as the actual inequality \(n_0C_{10}\ge0\). The constant \(1360\) was derived in this attempt; [the pinned conic-base source](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/k3-conic-base-bound.md) supplies the underlying conic and normal inputs.

At the final wall (NB27), the actual nef base term is \(b_0=h_0^*A_B\), with final scaling parameter one. It vanishes on \(C_{10}\). Thus the example includes an actual base pullback and does not replace it by an unrelated nef class.

## 7. Fixed-pencil quadratic growth under actual boundary markings

Fix once and for all
\[
F=F_{10}=\pi^*g=R+C_{10}.
\tag{NB31}
\]
By §4 it is primitive and \(\sigma\) acts nontrivially on its base.

Choose an actual automorphism \(a\) of \(Y\) whose action on divisor cycles is \(T_f\), and a lift \(\widetilde a\) to \(S\). Set
\[
E^{(n)}=a^n(E_{10}),\qquad
C_n=\pi^*E^{(n)}=\widetilde a^n(C_{10}),
\qquad
h_n=h_0\widetilde a^{-n}.
\tag{NB32}
\]
The curves \(E^{(n)}\) are actual smooth \((-1)\)-curves. They continue to meet \(\mathcal B\) transversely in two points because \(a\) preserves \(\mathcal B\); hence \(C_n\) are actual smooth rational roots.

The same fixed cap, marked by \(\widetilde a^{-n}\), realizes \(h_n\). Because \(\widetilde a\) commutes with \(\sigma\), every \(h_n\) has exactly the same deck involution. Its sole exceptional curve is \(C_n\). Transport the actual ample scaling divisor and all its boundary data with this marking; in particular the actual final base term is
\[
b_n=h_n^*A_B,\qquad b_nC_n=0.
\tag{NB33}
\]
No freedom to alter a prescribed \(b_n\) is used.

Using the degree-two intersection formula for \(\pi\) and (NB18),
\[
\begin{aligned}
FC_n
&=2g\bigl(e_{10}+2nv+4n^2f\bigr)\\
&=8n^2,
\end{aligned}
\tag{NB34}
\]
because \(ge_{10}=0\), \(gv=0\), and \(gf=1\). Since \(a\) preserves \(k\),
\[
RC_n=2
\]
for every \(n\), and \(\widetilde a^n R=R\). Transporting (NB28)–(NB30) gives exactly (NB4):
\[
\boxed{
n_n=2(R+C_n),\quad D_n=4C_n,\quad
Fn_n=16n^2,\quad FD_n=32n^2,\quad n_nC_n=0.
}
\tag{NB35}
\]

There is also a direct explanation of why the reducible fixed fiber does not help. For \(n\ge1\),
\[
C_{10}C_n=FC_n-RC_n=8n^2-2.
\tag{NB36}
\]
The fixed component \(R\) of the fiber \(R+C_{10}\) meets \(C_n\) only twice. The remaining intersections, which become arbitrarily numerous, lie on its non-pointwise-fixed component \(C_{10}\). Scheme-fiber multiplicities do not turn \(R\) into an intersection-theoretic upper bound for that fiber.

## 8. What is and is not ruled out

This construction establishes a genuine failure of an automatic one-sided degree bound in the rational fixed-locus, nontrivial-base-action branch. It already has:

- one exceptional root on each marked boundary map;
- an empty conic discriminant;
- the exact source normal inequality \(n_nC_n=0\);
- the uniformly bounded trace coefficient \(D_n=4C_n\);
- actual ample scaling polarizations and actual base pullbacks;
- the same deck involution for all markings.

It therefore prevents an argument that derives a uniform \(FE\) bound from those one-sided properties alone.

The ample divisors in §6 select actual individual cap MMPs. Two independently chosen markings are not asserted to be restrictions of one common ample divisor on a semistable central fiber. Normal matching, the complementary allocation identities, and smoothability are additional requirements. The cap in the construction is fixed, so its topology does not grow. Neither a complete polarized K3 path nor an unbounded family of Calabi–Yau Hodge numbers has been produced.

The remaining research question must use an additional two-sided restriction, or a topology argument that can tolerate unbounded \(H\). Merely choosing a different preserved pencil is addressed by the explicit paired-marking construction in [common-pencil-optimized-degree-obstruction.md](common-pencil-optimized-degree-obstruction.md), which uses the hyperbolic automorphism (NB19) while retaining this same limitation concerning a joint semistable polarization.


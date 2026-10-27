# Two-layer Cartan defect

Date: 2026-10-27. Author: Lacia research team.

**Status.** The theorem below is proved under the source unit's explicit top-injection hypothesis. The source provides a nonempty generic coefficient open for that hypothesis. This continuation localizes the entire Cartan defect and every exterior Betti number; it does not prove levelness or RC. No finite exterior instance, parameter enumeration, or numerical rank certificate is used.

## Setup

Let
\[
q=2s+3\ge7,\qquad M=6s+4=3q-5,\qquad
E=\Lambda U,\quad \dim U=M,
\]
with a symplectic form \(L\), and put
\[
D=L^s,\qquad F=E/(D),\qquad t=4s+1=2q-5.
\]
Take
\[
a\in F_{q-2},\quad b,c\in F_{q-1},\quad d\in F_q,
\qquad I=(a,b,c,d)\subset F,\qquad R=F/I.
\]
Write
\[
(d_1,d_2,d_3,d_4)=(q-2,q-1,q-1,q),
\qquad
(r_1,r_2,r_3,r_4)=(q-3,q-4,q-4,q-5).
\]

The inherited hypothesis is that the actual coefficient map
\[
\mu_t:F_{r_1}\oplus F_{r_2}\oplus F_{r_3}\oplus F_{r_4}
\longrightarrow F_t,\qquad
(x_1,x_2,x_3,x_4)\longmapsto x_1a+x_2b+x_3c+x_4d
\tag{H}
\]
is injective. Right multiplication is used throughout to make the left \(E\)-module convention unambiguous. Changing column signs does not change (H). See the [source record](../source.md) for the pinned proof and its stated status.

Let \(S=\operatorname{Sym}(U^*)\), choose dual bases \(e_i,x_i\), and set \(v=\sum_i x_i e_i\). For an exterior module \(A\), define
\[
\mathsf H^j(A)_\ell=
\frac{\ker(v:S_\ell\otimes A_j\to S_{\ell+1}\otimes A_{j+1})}
 {v(S_{\ell-1}\otimes A_{j-1})},
\qquad S_{-1}=0.
\tag{1}
\]
Thus \(\ell\) is polynomial degree and \(j\) is exterior degree. This convention will keep the connecting-map shift explicit.

## Theorem

Under (H):

1. The coefficient ideal is an actual direct sum of truncated cyclic modules,
\[
I\cong\bigoplus_{i=1}^4
 \left(F/F_{>r_i}\right)(-d_i).
\tag{2}
\]
In particular, multiplication by the four coefficients is injective in every degree at most \(t\), not only in top degree.

2. For every polynomial degree \(\ell\ge0\),
\[
\boxed{\mathsf H^j(R)_\ell=0\quad(j<t-1).}
\tag{3}
\]
Only exterior degrees \(t-1\) and \(t\) can carry universal-vector homology. The same support statement holds for the complex \((R,u\wedge-)\) for every fixed nonzero \(u\in U\).

3. The socle and the minimal exterior resolution have only two possible degrees:
\[
\boxed{\operatorname{Soc}(R)\subset R_{t-1}\oplus R_t,}
\tag{4}
\]
and, for \(J=\operatorname{Ann}_E(D,a,b,c,d)\),
\[
\boxed{\beta^E_{i,j}(J)=0
 \quad\text{unless}\quad j=i+q\ \text{or}\ j=i+q+1.}
\tag{5}
\]
Consequently \(J\) has no minimal generator above degree \(q+1\).
Its \(q+1\) strand is not identically zero.

4. Levelness is equivalent to injectivity of one explicit map in polynomial degree one. Define
\[
\mathcal C_r(F)=
\operatorname{coker}\!\left(
v:S(-1)\otimes F_{r-1}\to S\otimes F_r
\right),
\quad
\mathcal C_I=\bigoplus_i\mathcal C_{r_i}(F),
\quad
\mathcal C_F=\mathcal C_t(F).
\tag{6}
\]
Multiplication by the actual coefficients induces
\[
\Phi:\mathcal C_I\longrightarrow\mathcal C_F.
\]
Then
\[
\boxed{\operatorname{Soc}(R)_{t-1}
 \cong\ker\!\left(\Phi_1:(\mathcal C_I)_1
                    \to(\mathcal C_F)_1\right).}
\tag{7}
\]
No injectivity of \(\Phi_1\) is asserted here.

## Symplectic top exactness

Lefschetz decomposition gives \(F_{>t}=0\). It also gives injectivity of
\[
D:E_k\longrightarrow E_{k+2s}
\quad\text{for }k\le2s+2.
\tag{8}
\]

Here is a direct proof that
\[
\mathsf H^j(F)_\ell=0\qquad(j<t,\ \ell\ge0).
\tag{9}
\]
Lift a cycle to \(T\in S_\ell\otimes E_j\), and write \(vT=DB\). Applying \(v\) gives \(D(vB)=0\). The exterior degree of \(vB\) is \(j+2-2s\le2s+2\), so (8) implies \(vB=0\). The ambient polynomial Koszul complex is exact below exterior degree \(M\); therefore \(B=vC\). Now \(v(T-DC)=0\), so \(T-DC=vA\). This is precisely a boundary in \(F\). Terms in negative exterior degree are zero, and the same argument handles polynomial degree zero, with negative polynomial degree interpreted as zero.

For a fixed nonzero vector \(u\), the ambient complex \((E,u\wedge-)\) is acyclic by contraction with any linear functional taking value one on \(u\). The same lifting proof gives fixed-vector exactness of \(F\) below \(t\).

Taking polynomial degree zero in (9) shows \(\operatorname{Soc}(F)=F_t\).

## Top injection controls the whole ideal

For \(r<t\), let \(F^{\le r}=F/F_{>r}\). Its socle is exactly its degree-\(r\) part: in lower degrees the multiplication maps coincide with those of \(F\), whose lower socle vanishes.

The direct sum
\[
B=\bigoplus_i F^{\le r_i}(-d_i)
\]
therefore has all its socle in degree \(t\). Multiplication by the four coefficients defines a graded \(E\)-module surjection \(B\to I\). It is well defined because every discarded source degree maps above the top of \(F\).

If its kernel were nonzero, that kernel, as a finite module over the local Artinian algebra \(E\), would contain a nonzero socle element. This element would belong to \(\operatorname{Soc}(B)\), hence to degree \(t\), contradicting (H). This proves (2). It also gives a shorter all-degree descent from the inherited top injection; no new coefficient estimate is required.

## The remaining homology

Truncating the universal-vector complex of \(F\) at exterior degree \(r\) does not change any homology below \(r\). Consequently each summand of (2) has universal-vector homology only in degree \(t\). Hence
\[
\mathsf H^j(I)=0=\mathsf H^j(F)\qquad(j<t).
\]
The long exact sequence for \(0\to I\to F\to R\to0\) proves (3).

Let
\[
K=\mathsf H^{t-1}(R),\qquad C_R=\mathsf H^t(R).
\]
Its nontrivial part is the exact sequence of graded \(S\)-modules
\[
\boxed{0\longrightarrow K(-1)
 \longrightarrow\mathcal C_I
 \xrightarrow{\Phi}\mathcal C_F
 \longrightarrow C_R\longrightarrow0.}
\tag{10}
\]
The shift is essential. A representative \(w\) of polynomial degree \(\ell\) in exterior degree \(t-1\) lifts to \(F\); its differential \(vw\) lies in \(I_t\) and has polynomial degree \(\ell+1\). Thus \(K_\ell\) maps into \((\mathcal C_I)_{\ell+1}\). In degree zero, \(\Phi_0\) is (H), so its kernel is zero as required.

Equation (4) follows by taking polynomial degree zero in (3). Equation (7) follows by taking degree one in (10).

More explicitly,
\[
(\mathcal C_I)_1=
\bigoplus_i
\frac{U^*\otimes F_{r_i}}{vF_{r_i-1}},
\qquad
(\mathcal C_F)_1=
\frac{U^*\otimes F_t}{vF_{t-1}},
\tag{11}
\]
and \(\Phi_1\) is induced by the same four coefficient multiplications. These are quotient spaces with fixed symplectic relations; replacing either quotient by its ambient tensor product changes the problem.

## Exterior Betti degree

The top exterior pairing identifies \(J_j\) with \(R_{M-j}^*\). Compute \(\operatorname{Tor}^E(J,\mathbb C)\) using the Cartan resolution. Over characteristic zero its divided powers identify with symmetric powers after the usual factorial normalization. Dualizing the component in homological degree \(i\) and internal degree \(j\) gives exactly (1), so
\[
\boxed{
\operatorname{Tor}_i^E(J,\mathbb C)_j^*
 \cong \mathsf H^{M-j+i}(R)_i.
}
\tag{12}
\]
This can also be read as the elementary linear-complex part of BGG, but no eventual-linearity theorem is needed.

Since \(M-t=q\), (3) and the top bound give (5). In particular,
\[
\beta^E_{i,i+q}(J)=\dim(C_R)_i,\qquad
\beta^E_{i,i+q+1}(J)=\dim K_i.
\tag{13}
\]
This statement controls *all* homological degrees.

## Positive rank remains in the penultimate layer

The inherited Hilbert function, which also follows immediately from (2), is
\[
\dim R_j=
\binom Mj-\binom M{j-q+3}-\binom M{j-q+2}
-2\binom M{j-q+1}-\binom M{j-q}
+\mathbf1_{j=t}\qquad(0\le j\le t).
\tag{14}
\]
Its Euler characteristic is
\[
\chi(R)=
\frac{\binom{3q-6}{q-3}}{q-2}
+\binom{3q-6}{q-5}-1>0.
\tag{15}
\]
Thus, for every nonzero fixed \(u\),
\[
\boxed{
\dim H_u^{t-1}(R)-\dim H_u^t(R)=\chi(R).
}
\tag{16}
\]
In contrast to an undifferentiated Euler obstruction, all the forced even-degree homology is now located in the single degree \(t-1\).

Localizing (10) at the fraction field of \(S\) gives
\[
\operatorname{rank}_S K-\operatorname{rank}_S C_R=\chi(R)>0.
\tag{17}
\]
Therefore \(K\ne0\), proving that the \(q+1\) Betti strand cannot disappear altogether.

This does not force \(K_0\ne0\). A positive-rank polynomial module can have no degree-zero element. Levelness means precisely \(K_0=0\); full \(q\)-linearity would require \(K=0\), which (17) excludes. The two conditions must remain separate.

## Relation to the actual residual

The source's actual fixed-vector test places
\[
g\in\operatorname{Ann}(D)_q
\]
and asks whether
\[
E_{q-5}\,g\subset(D,a,b,c,d)_t
\tag{18}
\]
can hold for a nonzero \(g\). If \(K_0=0\), (4) makes \(R\) level of top degree \(t\), so (18) forces \([g]=0\in R_q\). On the source primitive-separation open,
\[
(D,a,b,c,d)_q\cap\operatorname{Ann}(D)_q=0,
\]
and then \(g=0\).

The present theorem does not establish \(K_0=0\). It identifies exactly which part of the new nonzero polynomial defect matters for this sufficient route. A direct exclusion restricted to the placed primitive subspace remains potentially weaker than full levelness.

No complete RC range is added.


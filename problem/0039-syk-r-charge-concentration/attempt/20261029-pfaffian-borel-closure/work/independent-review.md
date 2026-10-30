# Independent review of the five-shadow closure

Date: 2026-10-29. Scope: independent algebraic checks of the scalar
body geometry, the reducible actual spin witness, and the higher-label
body interface. No finite physical-parameter rank experiment is used.

## 1. Scalar body geometry

The full target in [scalar-shadow.md](scalar-shadow.md) is
\(S_{s+1}/\mathcal H_{s+1}\). Its harmonic decomposition implies
\(\mathcal H_{s+1}\cap\Delta S_{s-1}=0\), so every highest
source \(\Delta^jx^{s-1-2j}\) with \(j>0\) has six independent
quadratic outputs. The remaining highest line is \(x^{s-1}\),
whose exact annihilator comes from the first three coefficients of
\((x+2ty+t^2z)^{s+1}\):

\[
\langle x^2,xy,xz+2sy^2\rangle.
\tag{1.1}
\]

This check retains the scalar coefficient \(2s\), which is
essential in the actual compound equations.

The complete singular-square kernel follows by polynomial
divisibility of the individual harmonic weight vectors. Its weights
are \(2s-2,2s-4,\ldots,0\). The Weyl exchange therefore makes
\(z^2\) injective on positive-weight sources. The canonical plane
\(\langle x^{s-1},x^{s-2}y\rangle\) has the stated five
independent outputs: in the two repeated-weight positions, the full
harmonic relation contains an additional \(x^{s-3}y^4\) term.
The lowest output is also nonzero because its relation contains
\(x^{s-3}y^3z\). Both assertions remain valid at \(s=3\).

At \(s=3\), the exact third source is
\(\gamma=xz+6y^2\), with \(E_B\gamma=14xy\).
In particular, writing \(T_3=x^2z^2\), \(T_4=xy^2z\)
in the quotient, the weight-zero relation is

\[
6T_3+48T_4+16y^4=0,
\qquad
y^2\gamma=-\tfrac94T_3-17T_4.
\tag{1.2}
\]

The coefficient \(-17\), the two coefficients \(-7/2\)
at the neighboring weights, and both square vanishings were checked
directly. A fourth raising-chain position would be \(yz\), but
\(E_B(yz)=xz+2y^2\) is not proportional to \(\gamma\).
The exact inverse-image statement and the Borel-fixed-space list
therefore pass the independent check.

## 2. The complete reducible auxiliary representation

In [scalar-spin.md](scalar-spin.md), the auxiliary representation
\(U=R_j\oplus(T\otimes K)\), with integer spin \(j=2\) or
\(3\), spin-half \(T\), and symplectic multiplicity space
\(K\), has the required dimension in every odd \(q\ge5\).
The alternating invariant form on \(T\) tensored with the
alternating form on \(K\) is symmetric and nondegenerate.
Thus the same infinitesimal operators are skew-adjoint for one
fixed symmetric form on all of \(U\); the resulting net really
is alternating.

The complete exterior decomposition is

\[
\Lambda^2R_j\ \oplus\ (R_j\otimes T\otimes K)
\ \oplus\ (\Lambda^2T\otimes\operatorname{Sym}^2K)
\ \oplus\ (\operatorname{Sym}^2T\otimes\Lambda^2K).
\tag{2.1}
\]

Every actual compound coefficient preserves these summands. The
proof on the full \(T\otimes T\) covers both of its symmetric
and alternating restrictions, so no half-spin cross block or
multiplicity is omitted. The finite list of representation types
is independent of the physical dimension; its multiplicities are
arbitrary.

## 3. Independent recalculation of the actual scalar obstructions

The full scalar multiplication tables give exactly the five plane
and five exceptional-three-space equations in the main proof. The
following obstructions were recalculated from the polynomial
operators, with the highest-vector repairs retained.

| Auxiliary block and source case | Independently obtained obstruction |
| --- | --- |
| \(\Lambda^2R_j\), plane with second coefficient nonzero | \(-6j(j-1)\tau d\) |
| \(\Lambda^2R_j\), highest-line case | \(4j(j-s-1)\) |
| \(\Lambda^2R_j\), exceptional third coefficient of spin \(J\) | \(4[3j(j+1)-5J(J+1)]\) |
| \(R_j\otimes T\), plane with second coefficient \(1\) | \(-2j(2s+1)\) after both repair coefficients are retained |
| \(R_j\otimes T\), exceptional third coefficient \(d\) | \(-\tfrac72(2j+3)\) |
| \(R_j\otimes T\), exceptional third coefficient \(1\) | \(-\tfrac12(18j^2+59j+28)\) |
| \(T\otimes T\), plane with second coefficient \(1\) | \(-(2s+1)\) from the sum of the two equations |
| \(T\otimes T\), exceptional third coefficient \(1\) | \(-31\) |

Here \(j=2,3\) and \(s\ge3\). Every displayed obstruction
is nonzero. In the integer exceptional case, \(3j(j+1)\) is
\(18\) or \(36\), so it cannot equal \(5J(J+1)\).

For one detailed cross-block check, let the mixed exceptional third
coefficient be \(C=1\), write
\(B=a t_1+b t_2\), \(a+b=-14\), and
\(A=p t_1^2+r t_1t_2\). The highest equation gives \(r=-b\).
The third raw row gives \(b=-9j/2\), and the fourth becomes

\[
a+2jb-34j
=-\frac{18j^2+59j+28}{2}.
\tag{3.1}
\]

Thus the possible lower-spin highest correction in \(B\), and
the entire allowed repair in \(A\), have not been silently
discarded. Similarly, the invariant line in \(T\otimes T\)
has no raising preimage; this correctly disposes of its purported
nonzero second or third coefficient.

The same calculation also confirms the exact irreducible-spin
failure: at integer spin \(h\), scalar depth \(s=h-1\), the
highest-line scalar \(4h(h-s-1)\) vanishes, and the other rows
vanish on the stated top auxiliary highest vector. The reducible
witness avoids that specific resonance. The failed special witness
does not imply a generic obstruction.

## 4. Higher-label body interface

The transfer-\(\mathfrak{sl}_2\) proof of \(\Delta\)-injection
and the middle-degree floor are independently given in
[higher-label-actual.md](higher-label-actual.md), §2. They use the
complete Cartan map and exact null-annihilator window.

The resulting fixed-space argument can be checked directly. A
highest coefficient of shadow at most five has an annihilator
containing \(x^2\), since \(\Delta\) cannot annihilate it.
If the quadratic annihilator has dimension at least two, Borel
stability forces \(xy\) into it; the free null window then gives
\(x\gamma=0\). The middle-degree floor propagates this null
annihilator to the entire coefficient space.

In the remaining case, \(\operatorname{Ann}_2(\gamma)=\mathbb Cx^2\)
and its five-dimensional target has basis

\[
xy\gamma,\quad xz\gamma,\quad y^2\gamma,
\quad yz\gamma,\quad z^2\gamma.
\tag{4.1}
\]

Its highest lines are \(xy\gamma\) and \(\Delta\gamma\),
of weights \(w+2\) and \(w\). Taking \(\gamma\) of
maximal source weight, equivariant \(\Delta\)-injection makes
it the unique highest line of the source space. If a second chain
vector \(\beta\) existed with \(E_B\beta=\gamma\), weight
considerations would give \(\Delta\beta=\kappa yz\gamma\).
Raising would require

\[
\kappa(xz\gamma+2y^2\gamma)
=xz\gamma-y^2\gamma,
\tag{4.2}
\]

which is impossible because the two displayed products are
independent. This verifies the fixed-space dichotomy without a
special low-weight exception or a classification of all nonfixed
coefficient spaces.

## 5. Incidence and ranges

For both actual witnesses, the projective condition
\(K_\Omega a=0\), \(\operatorname{rank}\Phi_a\le5\)
is closed and retains every coefficient-rank drop. A Borel-fixed
tensor line has a body-Borel-stable full coefficient space because
the auxiliary action is invertible. Thus the fixed-space results
apply to complete tensors, not to independently selected factors.

Proper projection gives the asserted nonempty actual-net opens.
There are finitely many physical depths at fixed \(q\). The
scalar witness works simultaneously at every \(s\ge3\); its
depth-one and depth-two opens may use different witnesses and are
intersected in the same irreducible parameter space. Their inherited
ranges give the complete scalar conclusion for \(q\ge9\).
The higher-label theorem holds for \(q\ge5\), first nonvacuously
at \(q=7\), and the preceding complete \(b=2\) theorem holds
for \(q\ge5\). These distinctions are necessary when the
three projections are combined.

All projection arguments retain the complete symplectic factors.
The final consequence is a raw quadratic-shadow floor, with the
eta evaluation rank, incoming image, primitive corrections,
spectator and higher corrected differential still separate.

## 6. Assembly, source-adapted responses and the regular pencil identity

The assembled [five-shadow closure](five-shadow-closure.md) was
independently checked against the inherited response-floor,
four-response and Grassmann-pencil theorems. The even labels exhaust
the complete non-spectator source. Intersecting the three projection
opens therefore gives the all-rank raw floor \(\sigma\ge6\)
for every odd \(q\ge9\), without requiring a common special
witness for the three projection results.

For a coefficient-rank-two tensor, the projection of \(D_a\)
to its \(A\)-coordinate is exactly \(\operatorname{im}m_\alpha^*\).
Its kernel lies in \(B\otimes\ker C_B\), so

\[
\sigma-\rho(\alpha)\le6-w(B),\qquad
\rho(\alpha)\ge\sigma+w(B)-6\ge4.
\tag{6.1}
\]

This applies after every source-adapted change of basis. It needs no
upper bound on the joint shadow and therefore excludes the entire
old scalar null-power branch at coefficient rank two, beyond the
small-shadow subcase of the scalar theorem alone. Degenerate versions
of the displayed branch are rank one and already excluded.

For \(q\ge11\), a hypothetical \(c(K)=4\) makes every
auxiliary pencil member four-response, hence decomposable; the full
Grassmann-pencil theorem excludes it. Together with
\(c(K)+\sigma\le12\) and \(\sigma\ge6\), this gives
exactly the three stated necessary pairs. The equality rows follow
from \(D_a=\ker C_K\), and the strict row follows by projecting
a codimension-one subspace. If a \(c=5\) pencil had generic
response four, determinantal closedness would make all members
four-response, so the same Grassmann-pencil contradiction applies.

On the regular \((c,\sigma)=(6,6)\) branch, the maps have the
precise types

\[
C_A,C_B:S_2^*\to R,\qquad
m_\alpha^{\mathsf T},m_\beta^{\mathsf T}:T^*\to S_2^*.
\tag{6.2}
\]

With \(C_B\) invertible, saturation gives invertible
\(m_\alpha^{\mathsf T}\), and the raw equation yields

\[
\begin{aligned}
uC_A+vC_B
&=-C_B\bigl(u m_\beta^{\mathsf T}
-v m_\alpha^{\mathsf T}\bigr)
(m_\alpha^{\mathsf T})^{-1}\\
&=-C_Bm_{u\beta-v\alpha}^{\mathsf T}
(m_\alpha^{\mathsf T})^{-1}.
\end{aligned}
\tag{6.3}
\]

Both outer factors are constant and invertible. The parameter
\(u\beta-v\alpha\) is exactly the complementary body member
under the tensor's source-adapted pairing. Thus strict equivalence,
the complete homogeneous sextic determinant divisor, its repeated
roots and its local elementary divisors all follow. If every pencil
member is singular, both determinants vanish identically and the
inverse argument is unavailable, exactly as the assembly note states.
No arbitrary independent response or body pencil replaces the actual
ones in this calculation. No substantive defect was found.

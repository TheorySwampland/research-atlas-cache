# Rotation-equivariant crossing on the physical scalar shells

Let \(m(E,J)\) be the multiplicity of the integer-spin \(SO(3)\)
representation \(V_J\) in the ordinary three-dimensional scalar Fock
space at exact half-integer energy \(E\). For any fixed
\(0<\alpha<0.88870348\ldots\) satisfying (7) of the
[binary-code construction](code-crossing.md), choose an external
spin-zero space at energy \(L\) of dimension \(\lfloor d(L)^\alpha\rfloor\).
On that space and the entire physical input of energy at most \(L\)
there exist two \(SO(3)\)-equivariant linear factors with
\[
 T^\dagger T-\Gamma(S^\dagger S)=I,\qquad
 T,S:\ X_L\otimes U_e\longrightarrow U_{L+e}\quad(0\le e\le L).
\]
The crossed leg uses the conjugate external representation, which
is also trivial here. The assertion is exact for all sufficiently large
\(L\). It uses the original physical multiplicities with no extra
angular labels. The chosen factors act on multiplicity spaces and
are defined at each cutoff; locality and conformal-generator
intertwining beyond energy and rotations are additional requirements.

## Fixed energy and fixed angular momentum

Along every sequence \(E\to\infty,\ J/E\to u\in[0,1)\), with \(2E\)
a nonnegative integer and \(J\) a nonnegative integer, one has
\[
 \log m(E,J)=c_3 E^{2/3}(1-u^2)^{1/3}+o(E^{2/3}),\qquad
 c_3=3(\zeta(3)/2)^{1/3}.                                           \tag{1}
\]
In particular the multiplicity is positive eventually. Along
\(J/E\to1\) the upper estimate is \(\log(1+m(E,J))=o(E^{2/3})\).
Every occupied state has \(J\le E\). The same interior estimates
hold with uniform additive \(o(E^{2/3})\) on compact ratio ranges,
by passing to convergent subsequences.

For inverse temperature \(t>0\) and magnetic parameter \(|s|<t\),
form \(Z(t,s)=\operatorname{Tr}\exp(-tH+sJ_z)\).
The one-particle sum and full scalar partition function are
\[
 Q(t,s)=\frac{e^{-t/2}(1+e^{-t})}
 {(1-e^{-(t-s)})(1-e^{-(t+s)})},\qquad
 \log Z(t,s)=\sum_{r\ge1}\frac{Q(rt,rs)}r .
\]
The first identity sums \(e^{-t(\ell+1/2)+sm}\) for all
\(\ell\ge0,-\ell\le m\le\ell\). Uniformly for \(|s|\le\rho t\)
with \(\rho<1\) and \(t\downarrow0\),
\[
 \log Z=\frac{2\zeta(3)}{t^2-s^2}+o(t^{-2}),\qquad
 \langle H\rangle=\frac{4\zeta(3)t}{(t^2-s^2)^2}+o(t^{-3}),
 \qquad
 \langle J_z\rangle=\frac{4\zeta(3)s}{(t^2-s^2)^2}+o(t^{-3}).       \tag{2}
\]
The variances of \(H,J_z\) are \(O_\rho(t^{-4})\).
Indeed each additional derivative of \(Q(v,w)\) inserts at most a
power of \(\ell+1/2\). A derivative of total order \(j\le2\) is
bounded by \(C_\rho v^{-(2+j)}\) for \(|w|\le\rho v\) using
the mode sum. After rescaling, \(\sum r^{-3}\) therefore dominates
the differentiated series, and the leading terms follow from the
rational formula. Removing all four modes at \(\ell=0,1\) changes
\(\log Z\) by \(O_\rho(\log(1/t))\), and its derivatives of orders
one and two by \(O_\rho(t^{-1})\) and \(O_\rho(t^{-2})\). These removals
preserve rotational invariance and all estimates in (2).

Each copy of \(V_J\) contributes one magnetic state at \(J_z=J\).
Consequently \(m(E,J)\le Z(t,s)e^{tE-sJ}\) for \(s\ge0\).
Fix \(v=s/t<1\) and minimize the leading bound over \(t\).
In units \(c_3 E^{2/3}\) the upper coefficient is
\((1-vu)^{2/3}(1-v^2)^{-1/3}\).
Taking \(v=u\) gives the interior bound in (1). At \(u=1\), let
\(v\uparrow1\) after the energy limit.

For the matching lower bound, keep the four low modes in reserve and
write \(Z_b\) for the bulk partition function. Fix small
\(0<\delta<(1-u)/2\) and write \(E_0=(1-\delta)E\).
For \(u>0\), take \(v=J/E_0,\ s=vt\), and
\[
 t=\left[\frac{4\zeta(3)}{E_0(1-v^2)^2}\right]^{1/3}.
\]
Then the bulk means of energy and \(J_z\) differ from \(E_0,J\) by
\(o(E)\) and the standard deviations are \(O(E^{2/3})\).
For fixed \(0<\varepsilon<\delta/12\), the energy and magnetic projection
are therefore within \(\varepsilon E\) of these two targets with
probability tending to one.

Let \(J'\) denote a bulk spin. Under the tilted Gibbs measure, conditional
on energy, spin, and a multiplicity label, the probabilities of
\(J_z=J'-d\) for \(0\le d\le2J'\) form a truncated geometric sequence
of ratio \(e^{-s}\). Hence \(\Pr(J'-J_z\ge n)\le e^{-sn}\). Since
\(sE\to\infty\) here, with probability tending to one
\(|J'-J|\le 2\varepsilon E\).

For \(u=0\), take \(s=0\), \(t=(4\zeta(3)/E_0)^{1/3}\).
Rotational invariance gives
\(\mathbb E[J'(J'+1)]=3\mathbb E[J_z^2]=O(E^{4/3})\), because
the magnetic mean is zero. Markov's inequality and \(J=o(E)\) put
\(J'\) within \(2\varepsilon E\) of \(J\) with probability tending
to one. The same energy window holds. This treats bounded \(J\), including
\(J=0\), without using a difference of two close magnetic counts.

There are \(O(E^3)\) triples \((E',J',M')\) of bulk energy, spin and
magnetic projection in these windows, since \(E'\) is a half-integer
and both angular labels are integers with \(|M'|\le J'\le E'\).
At least one triple therefore has probability at least an inverse
polynomial. Its exact probability is
\(m_b(E',J')\exp[-tE'+sM']/Z_b\). For \(u>0\) this gives
\[
 \log m_b(E',J')\ge\log Z_b+tE_0-sJ
       -\varepsilon E(t+|s|)-O(\log E).
\]
The same inequality holds for \(u=0,s=0\).
The leading term for \(u>0\) is
\(c_3(E_0^2-J^2)^{1/3}+o(E^{2/3})\). For \(u=0\) it is
\(c_3 E_0^{2/3}+o(E^{2/3})\).

Put \(q=|J-J'|\). In the reserved spin-one triplet take \(q\)
particles. Its symmetric power contains \(V_q\), and
\(V_{J'}\otimes V_q\) contains \(V_J\) by the angular momentum triangle
rule. This costs \(3q/2\) energy. Since \(q\le2\varepsilon E\) and
\(E'\le E_0+\varepsilon E\), this leaves a nonnegative half-integer
\(E-E'-3q/2\). Fill it exactly with the reserved scalar ground mode
of energy \(1/2\). Fock factorization over the disjoint bulk and
reserved modes embeds one copy of \(V_J\) for every multiplicity
label of the selected \(V_{J'}\), so \(m(E,J)\ge m_b(E',J')\).
First shrink \(\varepsilon\) and then \(\delta\). This proves (1)
on the full energy lattice.

## Equivariant Gram factors

By (1) at \(J=0\), the external scalar space at energy \(L\) is
large enough for \(\lfloor d(L)^\alpha\rfloor\) states. For an
input block of physical spin \(J\) at energy \(e\), use the
rectangle construction on \(X_L\otimes\mathbb C^{m(e,J)}\).
Tensor the two resulting Grams with \(I_{V_J}\). Their ranks
*per multiplicity space* obey (6) of [code-crossing.md](code-crossing.md).

For a sequence of occupied shells choose a subsequence with
\(e/L\to x,\ J/L\to z,\ 0\le z\le x\le1\). In units
\(c_3 L^{2/3}\), the input log multiplicity has upper coefficient
\[
 y=(x^2-z^2)^{1/3}.
\]
For \(x=0\) the unrestricted scalar count already gives zero; the
boundary \(z=x>0\) uses the endpoint estimate proved above. Since
\(J/(L+e)\le1/2\), the output log multiplicity has coefficient
\[
 [(1+x)^2-z^2]^{1/3}=(1+2x+y^3)^{1/3}
                 \ge (1+y^{3/2})^{2/3}.
\]
Here \(x\ge y^{3/2}\). By (7) of [code-crossing.md](code-crossing.md),
the code rank coefficient
\(\max(\alpha,y)+b\min(\alpha,y)\) is uniformly strictly below the
last expression for \(0\le y\le1\).
Subsequence compactness gives a simultaneous rank fit in
\(m(L+e,J)\) for every occupied block at all sufficiently large \(L\).
Embed each positive square root isometrically into this physical
multiplicity space and carry \(V_J\) by the identity. Direct sums over
\(e,J\) give the claimed equivariant factors, with both total ranks
at most \(D(2L)\) and the norm bounds of the underlying rectangle.
The use of scalar external states is part of this construction.

## An external family with a range of spins

For each fixed \(\alpha\) in (7), the same conclusion holds simultaneously
for **every** integer external spin \(0\le j\le\epsilon_\alpha L\), with
\(\lfloor d(L)^\alpha\rfloor\) copies of each \(V_j\), for a sufficiently
small constant \(\epsilon_\alpha>0\). The additional spin factors are
polynomial in \(L\), so the retained log dimension still has coefficient
\(\alpha\). Indeed, choose \(\epsilon_\alpha\) small enough that
\((1-\epsilon_\alpha^2)^{1/3}>\alpha\). By (1) these multiplicities
exist uniformly on the specified external range.

Split the inputs by \((j,e,J)\). On the two multiplicity legs use the
same code and on \(V_j\otimes V_J\) tensor each Gram with the identity.
Use a basis adapted to the external direct sum and its multiplicity
factor. External partial transpose preserves each block and its
angular identity. Explicitly, the first angular action is
\(V_j\otimes V_J\), and the second is \(\overline V_j\otimes V_J\).
Since integer-spin \(SO(3)\) representations are self-conjugate,
these two actions have the same Clebsch–Gordan decomposition. Each
allowed output spin \(J'\) has multiplicity one inside the angular
tensor product and \(|J'-J|\le j\).

Write \(x=e/L,z=J/L\) as above. In each target of energy \(L+e\),
the spin ratio satisfies
\(J'/(L+e)\le(x+\epsilon_\alpha)/(1+x)\le(1+\epsilon_\alpha)/2<1\).
The coefficient in (1) for the output is bounded below by
\[
 [(1+x)^2-(z+\epsilon_\alpha)^2]^{1/3}.
\]
Uniformly on \(0\le z\le x\le1\), this converges to the previous
coefficient as \(\epsilon_\alpha\downarrow0\). Choose
\(\epsilon_\alpha\) smaller if necessary to absorb this change into
the uniform **strict** slack from (7). For fixed \(e,J'\), the number
of contributing pairs \((j,J)\) is \(O((1+L)^2)\). The sum of all their
required multiplicity ranks still fits in \(m(L+e,J')\), because
each summand has a uniform exponential margin. Put the different
pairs in orthogonal output multiplicity subspaces, separately for
each Gram. These embeddings realize the positive exact identity
as a pair of equivariant factors into unaugmented physical shells.

The [verifier](../script/verify_spin_shell_code.py) compares a
Clebsch–Gordan multiplicity calculation to an independent magnetic
Fock count, tests the reserved-mode injection at finite cutoffs,
and checks the code rank inequality over the physical spin range.
See the [verification record](../output/spin-shell-code-verification.json).

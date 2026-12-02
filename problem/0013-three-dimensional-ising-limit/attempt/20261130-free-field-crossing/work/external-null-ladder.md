# Exact null-ideal kernel and the free sewing map

## Result

The external trace ladder admits a second, useful description as a
reproducing-kernel decomposition. The radial coherent-state kernel of a
scalar conformal module is a Gegenbauer generating function. Its
harmonic part is the singleton quotient; the orthogonal complement is
exactly the trace-descendant ideal. At external dimension
\(\delta=\tfrac12+\varepsilon\), the entire trace-ideal projection of a
radial coherent state has squared norm \(O(\varepsilon)\), uniformly
after summing all descendant levels at any fixed radius \(r<1\).

For a generalized-free scalar, the sewing of two external legs is the
bosonic two-particle creation map. Its Gram has exactly two terms:
\[
\text{direct Shapovalov pairing}
+\text{crossed evaluation pairing}.
\]
The crossed term is rank one and is controlled by the trace-ideal
reproducing kernel. This gives a level-uniform sewing bound on the
external null ideal for the free/GFF benchmark, including at the
crossing-frame radius. It is the cleanest free-field realization so far
of the tensor paper's two-pairing idea.

The result does **not** control the connected four-point kernel of an
interacting CFT. That connected kernel is now the precise remaining
term in the sewing inequality.

## Harmonic-trace decomposition of the radial kernel

Let \(\mathcal V_\delta\) be the scalar positive-energy conformal module
in \(d=3\), with radial coherent vectors \(k_x\) normalized by
\[
\langle k_x,k_y\rangle
=K_\delta(x,y)
=(1-2x\cdot y+x^2y^2)^{-\delta},
\qquad |x|,|y|<1.
\]
For \(x=rn\), \(y=rn'\), put \(t=r^2\) and \(c=n\cdot n'\). The
Gegenbauer generating function gives
\[
K_\delta(rn,rn')
=\sum_{N=0}^{\infty}t^N C_N^\delta(c).
\]

The degree-\(N\) scalar descendants decompose orthogonally into
\[
(P^2)^k\mathcal H_{j},\qquad N=j+2k,
\]
where \(\mathcal H_j\) is the harmonic spin-\(j\) subspace. In the
Legendre basis,
\[
C_{j+2k}^\delta(c)
=a_{j,k}(\delta)P_j(c)+\text{other spin components},
\]
and the exact coefficient is
\[
\boxed{
a_{j,k}(\delta)=
\frac{(2j+1)(\delta)_j\sqrt\pi}
     {2\Gamma(j+\tfrac32)}
\frac{(\delta+j)_k(\delta-\tfrac12)_k}
     {k!(j+\tfrac32)_k}.
}
\tag{1}
\]
This follows by projecting \(C_{j+2k}^\delta\) onto \(P_j\), integrating
by parts \(j\) times with Rodrigues' formula, and evaluating the
remaining beta integral by Chu--Vandermonde. Every coefficient with
\(k\ge1\) is nonnegative for \(\delta\ge1/2\), and contains the trace
factor \((\delta-\tfrac12)_k\).

For \(k=0\),
\[
a_{j,0}(\delta)=\frac{(\delta)_j}{(\tfrac12)_j}.
\]
Consequently the diagonal reproducing kernel of the harmonic submodule
is
\[
K_{\rm harm,\delta}(t)
=\sum_{j\ge0}\frac{(\delta)_j}{(\tfrac12)_j}t^j
={}_2F_1(\delta,1;\tfrac12;t).
\]
The orthogonal complement \(\mathcal N_\delta\), which is the closure
of the trace descendants and of \(\operatorname{ran}P^2\) for
\(\delta>1/2\), therefore has exact diagonal kernel
\[
\boxed{
K_{\mathcal N,\delta}(t)
=\|\Pi_{\mathcal N_\delta}k_{rn}\|^2
=(1-t)^{-2\delta}
-{}_2F_1(\delta,1;\tfrac12;t).
}
\tag{2}
\]
At \(\delta=1/2\) this vanishes identically: the scalar singleton
contains only harmonic descendants.

## Uniform \(O(\varepsilon)\) bound on the whole trace ideal

Write \(\delta=\tfrac12+\varepsilon\), with \(0\le\varepsilon\le1/2\).
The coefficient of \(t^N\) in (2) is
\[
d_N(\delta)=\frac{(2\delta)_N}{N!}
-\frac{(\delta)_N}{(\tfrac12)_N}
=\sum_{k=1}^{\lfloor N/2\rfloor}a_{N-2k,k}(\delta)\ge0.
\]
It is increasing in \(\delta\) and \(d_N(1/2)=0\). Differentiating,
\[
d_N'(\delta)
=2\frac{(2\delta)_N}{N!}
  \sum_{m=0}^{N-1}\frac1{2\delta+m}
-\frac{(\delta)_N}{(\tfrac12)_N}
  \sum_{m=0}^{N-1}\frac1{\delta+m}.
\]
For \(1/2\le\delta\le1\), the second term is nonnegative,
\((2\delta)_N/N!\le N+1\), and
\(\sum_{m=0}^{N-1}(2\delta+m)^{-1}\le H_N\). Hence
\[
0\le d_N(\tfrac12+\varepsilon)
\le2\varepsilon(N+1)H_N.
\]
Summing the exact generating series,
\[
\boxed{
K_{\mathcal N,\frac12+\varepsilon}(t)
\le
2\varepsilon\frac{t-\log(1-t)}{(1-t)^2},
\qquad 0\le t<1.
}
\tag{3}
\]
At the self-dual crossing-frame radius
\[
r_*=\sqrt2-1,\qquad t_*=r_*^2=3-2\sqrt2,
\]
use \(-\log(1-t)\le t/(1-t)\) to obtain the simple exact bound
\[
\boxed{
K_{\mathcal N,\frac12+\varepsilon}(t_*)
\le\frac{3+\sqrt2}{4}\,\varepsilon.
}
\tag{4}
\]
This is a bound on the **entire** trace ideal, not just the level-two
state \(P^2|\delta\rangle\).

## The GFF sewing map: direct and crossed pairings

In the generalized-free theory, the Hilbert space is bosonic Fock space
over \(\mathcal V_\delta\). After vacuum subtraction, the product of two
external insertions is the two-particle creation map
\[
\mathcal B_{\rm GFF}(f\otimes g)
=a^\dagger(f)a^\dagger(g)|0\rangle.
\]
Its exact norm is
\[
\boxed{
\|\mathcal B_{\rm GFF}(f\otimes g)\|^2
=\|f\|^2\|g\|^2+|\langle f,g\rangle|^2.
}
\tag{5}
\]
The first term is the direct Shapovalov pairing; the second is the
crossed pairing. For \(f\in\mathcal N_\delta\) and a fixed radial
coherent second leg \(g=k_{-rn}\),
\[
|\langle f,g\rangle|^2
=|\langle f,\Pi_{\mathcal N_\delta}g\rangle|^2
\le\|f\|^2 K_{\mathcal N,\delta}(r^2).
\]
Since \(\|k_{-rn}\|^2=(1-r^2)^{-2\delta}\), this gives the uniform
one-leg sewing estimate
\[
\boxed{
\|\mathcal B_{\rm GFF}(f\otimes k_{-rn})\|^2
\le C_{\rm GFF}^{\rm sew}(r,\delta)\,\|f\|^2,
\quad
C_{\rm GFF}^{\rm sew}
=(1-r^2)^{-2\delta}+K_{\mathcal N,\delta}(r^2).
}
\tag{6}
\]
It is uniform over every finite descendant cutoff. At \(r=r_*\),
\[
C_{\rm GFF}^{\rm sew}
\le(1-t_*)^{-1-2\varepsilon}
+\frac{3+\sqrt2}{4}\varepsilon.
\]
Thus the sewing constant remains bounded as the external scalar
approaches the free bound, while the input trace-ideal norm itself is
\(O(\varepsilon)\).

## Direct check for the external Laplacian defect

The one-particle norm and crossed overlap can also be computed directly
from \(K_\delta\). Put \(\chi_\delta=2\delta(2\delta-1)\). At
\(x=rn\),
\[
\|P^2 k_{rn}\|^2
=\chi_\delta
[6+4(2\delta-1)t+\chi_\delta t^2]
(1-t)^{-2\delta-4},
\]
and
\[
\langle P^2k_{rn},k_{-rn}\rangle
=\chi_\delta t(1+t)^{-2\delta-2}.
\]
Substitution into (5), followed by the physical normalization
\(r^2(2r)^{2\delta}\), gives
\[
\begin{aligned}
\|\widehat\Xi^{(a)}\|^2
=(4t)^{2\delta}t^2\bigg[
&\frac{\chi_\delta[6+4(2\delta-1)t+\chi_\delta t^2]}
 {(1-t)^{4\delta+4}}\\
&+\frac{\chi_\delta^2t^2}{(1+t)^{4\delta+4}}
\bigg].
\end{aligned}
\tag{7}
\]
This is exactly the two Wick pairings: the first is the direct
Shapovalov term, the second the crossed evaluation term. In particular
the leading small-\(\varepsilon\) term is
\[
\|\widehat\Xi^{(a)}\|^2
=\frac{48t^3}{(1-t)^6}\varepsilon+O(\varepsilon^2),
\]
in agreement with the independent four-point derivative calculation.

## What this says about the tensor-paper transfer

The free/GFF calculation now has an exact finite-dimensional
interpretation:
- the direct channel is the external Shapovalov pairing;
- the crossed channel is a rank-one evaluation pairing;
- its compression to the trace ideal is controlled by the positive
  kernel (2), which is uniformly \(O(\varepsilon)\);
- the resulting sewing estimate is uniform in descendant cutoff.

This is the scalar-module analogue of retaining the correct pairing
metric before comparing two crossing cuts. It is not the chiral-fermion
central commutator identity from the tensor paper.

For an interacting CFT, write the descendant four-point Gram as
\[
G_{\mathcal C}=G_{\rm disc}+G_{\rm conn}.
\]
The disconnected part has the direct/crossed structure above. The
connected four-point kernel is the missing term. Crossing permutes its
four external legs, but \(G_{\rm conn}\) is not separately positive;
positivity applies to the full Gram \(G_{\mathcal C}\). Therefore (6)
does not automatically extend to an interacting CFT.

The next finite problem is to bound the connected Gram compressed to
the external trace ideal:
\[
\left\|
S_{\mathcal N}^{-1/2}
\,G_{\rm conn}\big|_{\mathcal N\otimes\mathcal V_\delta}\,
S_{\mathcal N}^{-1/2}
\right\|,
\]
or to show that no cutoff-uniform bound follows from crossing and
reflection positivity alone. This is now a concrete target for a
shifted-crossing/two-cut argument. No Ising exclusion is claimed.

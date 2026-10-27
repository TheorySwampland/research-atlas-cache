# Deleting a full fermion-species sector at subplanar pressure cost

## Result and scope

The large kernel witness in [the interior obstruction note](interior-kernel-obstruction.md) can be removed from the thermal variational problem at vanishing normalized pressure cost. This is an exact statement about the full interacting physical Hamiltonian at every fixed positive mass and inverse temperature. It uses a bound on the coupling between the removed sector and its complement, rather than the dimension of the sector.

Choose any one of the eight complex adjoint fermion species, and let \(P\) project that species onto its fully occupied top exterior power. All bosonic configurations and all states of the other seven species are retained, with the original full gauge singlet constraint. Let
\[
Q=1-P,\qquad
A=H_{N,m}\big|_{P\mathcal H}^{\rm form},\qquad
C=H_{N,m}\big|_{Q\mathcal H}^{\rm form}.
\tag{1}
\]
These are form compressions, not restrictions to invariant spectral subspaces. Write \(Z_H,Z_A,Z_C\) for their heat traces.

For every compact inverse-temperature interval \(I=[b,B]\subset(0,\infty)\), define
\[
L_{N,m,I}
=27+\frac4b\left[
C_{b/4}+\frac{9(N-1)}{N^2}\log\frac1m
\right],\qquad 0<m\le1,
\tag{2}
\]
where \(C_{b/4}\ge0\) is a constant from the source extensive heat theorem. Whenever \(Nm\sqrt{L_{N,m,I}}\ge4\),
\[
\boxed{
0\le\frac{\log Z_H(\beta)-\log Z_C(\beta)}{N^2}
\le
\frac{\log2}{N^2}
+\frac{2B\sqrt{L_{N,m,I}}}{Nm},
\qquad \beta\in I.
}
\tag{3}
\]

Consequently, deleting this entire sector costs \(O_{m,I}(N^{-1})\) in normalized pressure at fixed mass. The same conclusion holds along any mass schedule \(m_N\le1\) satisfying \(Nm_N\to\infty\). No limiting pressure is assumed in either assertion.

The theorem does not assert that the actual Gibbs probability of \(P\) vanishes. A compressed heat trace and a heat trace with the measurement insertion \(P\) are different quantities. The theorem also does not remove the complete kernel of the adjacent-rank restriction map.

## Exact Hamiltonian inputs

Use the original physical Hamiltonian
\[
H=H_0+m^2W,\qquad
W=\frac N2|X|^2,\qquad H_0\succeq0.
\tag{4}
\]
The companion [fermion compression calculation](balanced-spin-compression.md) proves the following three facts with all Yukawa terms retained.

1. The fully empty and fully occupied compressions of one complex adjoint species are exactly isospectral. Denote their common operator, under the natural identification, by \(A\). Both extreme exterior powers are trivial gauge representations. The empty sector is contained in \(Q\mathcal H\).
2. Since \(P\) and \(Q\) preserve the physical Hilbert space, positivity gives \(A\succeq m^2W\) and \(C\succeq m^2W\).
3. If \(\mathcal B=QHP\) is the off-diagonal block, then its only contribution is the Yukawa multiplication operator. Its exact CAR bound is
\[
\|\mathcal B\phi\|^2
\le2N\langle\phi,|X|^2\phi\rangle
=4\langle\phi,W\phi\rangle
\le\frac4{m^2}q_A[\phi].
\tag{5}
\]

The last inequality is stronger than the full Yukawa operator-norm estimate: it uses that an extreme species state can leave its sector only through one-hole or two-hole channels. Their orthogonality reduces the estimate to Hilbert–Schmidt coefficients. The partial color trace of the square of the BFSS one-particle Yukawa matrix supplies the factor \(2N\).

These inputs hold for any fixed orthogonal pair of real spin directions. The additional balanced-spin bosonic lower bound in the companion note is not needed for the pressure theorem.

## Domains and the block comparison

At \(m>0\), the matrix-valued Yukawa term is infinitesimally form-bounded relative to
\[
T+V+m^2W.
\]
Indeed its pointwise norm is at most a finite, rank-dependent constant times \(|X|\), and a scalar square completion absorbs this into any positive multiple of \(m^2W\). Thus the closed form domain is
\[
\mathcal Q
=D(T^{1/2})\cap D(V^{1/2})\cap D(W^{1/2})
\]
on physical singlets. The constant fermion projections \(P,Q\) preserve this domain. The restrictions define closed forms \(q_A,q_C\), and their domains split \(\mathcal Q\).

Equation (5), first on the smooth invariant core and then by closure, makes \(\mathcal B\) a bounded map from \(D(A^{1/2})\) with its energy norm into the complement Hilbert space. For \(u\in P\mathcal Q\), \(v\in Q\mathcal Q\), and \(0<\epsilon<1\),
\[
\begin{aligned}
2|\langle v,\mathcal B u\rangle|
&\le\frac4m\sqrt{q_A[u]}\,\|v\|\\
&\le\epsilon q_A[u]
+\frac4{\epsilon m^2}\|v\|^2.
\end{aligned}
\tag{6}
\]
No inverse of \(A\), spectral gap, or bounded spatial cutoff is needed. It follows as a comparison of closed forms that
\[
\boxed{
H\succeq
(1-\epsilon)A\ \oplus\
\left(C-\frac4{\epsilon m^2}\right).
}
\tag{7}
\]

All positive-mass compressed operators have compact resolvent and finite heat traces: their ordered Ritz eigenvalues are bounded below by those of \(H\). Min–max applied to (7) therefore gives
\[
\boxed{
Z_H(\beta)
\le Z_A((1-\epsilon)\beta)
+e^{4\beta/(\epsilon m^2)}Z_C(\beta).
}
\tag{8}
\]
This is eigenvalue and trace comparison; it is not an assertion that the operator exponential is monotone.

On the other hand, compression itself gives \(Z_C\le Z_H\). The empty-sector identification is an isometry \(J:P\mathcal H\to Q\mathcal H\) satisfying
\[
q_C[Ju]=q_A[u].
\]
Min–max applied once more yields the useful lower estimate
\[
\boxed{Z_A(\beta)\le Z_C(\beta)\le Z_H(\beta).}
\tag{9}
\]
The empty copy retains the entire interacting bosonic and remaining-fermion operator. It is not a comparison with a free oscillator partition function.

## Temperature response of the compressed sector

This step adopts the source research-record input
\[
Z_H(\tau)
\le
\exp(C_{\tau_0}N^2)m^{-9(N-1)},
\qquad \tau\ge\tau_0,\quad0<m\le1.
\tag{10}
\]
The dependency and its evidence boundary are the same as in [the source record](source.md). The block and CAR estimates above are independent of (10).

For a lower bound on \(Z_A\), use the invariant bosonic Gaussian
\[
\phi_N(X)=\left(\frac N\pi\right)^{9(N^2-1)/4}
e^{-N|X|^2/2}
\]
and an invariant fermionic vector in the extreme sector with all other species empty. The bosonic Gaussian is centered, so its Yukawa expectation vanishes. Its trial energy is
\[
\langle H\rangle_{\rm trial}
=\frac{45+9m^2}{4}(N^2-1)
\le\frac{27}{2}(N^2-1).
\tag{11}
\]
Jensen's scalar spectral inequality and compression give
\[
-\frac{27\tau}{2}(N^2-1)
\le\log Z_A(\tau)
\le\log Z_H(\tau).
\tag{12}
\]
There is no multiplicity assumption in this lower bound.

Because \(A\ge0\), its thermal energy is nonnegative. A convex inverse-temperature secant gives, for \(\tau>0\),
\[
\begin{aligned}
\frac{\langle A\rangle_{\tau}}{N^2}
&\le
\frac2{\tau N^2}
\bigl[\log Z_A(\tau/2)-\log Z_A(\tau)\bigr]\\
&\le
27+\frac2\tau\left[
C_{b/4}+\frac{9(N-1)}{N^2}\log\frac1m
\right]
\le L_{N,m,I},
\qquad \frac b2\le\tau\le B.
\end{aligned}
\tag{13}
\]
The heat estimate is used at \(\tau/2\ge b/4\). Integrating this finite-rank energy bound over the shorter inverse-temperature interval gives
\[
0\le
\log\frac{Z_A((1-\epsilon)\beta)}{Z_A(\beta)}
\le B\epsilon L_{N,m,I}N^2,
\qquad
\beta\in I,\quad0<\epsilon\le\frac12.
\tag{14}
\]
This is an integral of the exact finite-rank derivative; no differentiation of an upper bound or limiting pressure is involved.

## Pressure estimate and optimized mass range

Combine (8), (9), and (14):
\[
\frac{Z_H(\beta)}{Z_C(\beta)}
\le
\exp(B\epsilon L_{N,m,I}N^2)
+\exp\left(\frac{4B}{\epsilon m^2}\right).
\]
Thus the all-rank estimate, valid for every \(0<\epsilon\le1/2\), is
\[
\boxed{
0\le p_H-p_C
\le
\frac{\log2}{N^2}
+B\max\left\{
\epsilon L_{N,m,I},
\frac4{\epsilon m^2N^2}
\right\}.
}
\tag{15}
\]
Balance the two entries by choosing
\[
\epsilon_*=\frac2{Nm\sqrt{L_{N,m,I}}}.
\tag{16}
\]
When \(\epsilon_*\le1/2\), (15) becomes (3). For smaller \(Nm\), (15) still applies, for example with \(\epsilon=1/2\); no uniform deletion claim is made at that scale.

At each fixed \(m>0\), \(L_{N,m,I}\) stays bounded and converges to \(27+4C_{b/4}/b\). More generally, \(Nm_N\to\infty\), \(m_N\le1\), implies
\[
\frac{\log(1/m_N)}N=O\left(\frac{\log N}N\right)\to0.
\]
The right side of (3) then tends to zero uniformly on \(I\).

The diagonal assertion is a comparison between two pressures evaluated at the same \((N,m_N)\). It proves neither existence of either diagonal limit nor equality between such a limit and the problem's prescribed ordered limits.

## Removing all eight full-species sectors

For a fixed choice of the eight complex species, their full-occupation projections \(P_1,\ldots,P_8\) commute. Let
\[
Q_{\rm all}=\prod_{j=1}^8(1-P_j),
\qquad
H_{\rm all}=H\big|_{Q_{\rm all}\mathcal H}^{\rm form}.
\tag{17}
\]
Apply the preceding argument successively. At step \(j\), the earlier projections act only on other species. Replacing the \(j\)-th full species by its empty copy preserves every earlier constraint. The off-diagonal multiplication bound (5) survives compression, and positivity is inherited. The Gaussian trial with the current species fully occupied and every other species empty is still available for the current \(A_j\). The upper heat trace is always bounded by \(Z_H\), so the same \(L_{N,m,I}\) works.

Adding the eight bounds proves
\[
\boxed{
0\le p_H-p_{\rm all}
\le
\frac{8\log2}{N^2}
+\frac{16B\sqrt{L_{N,m,I}}}{Nm}
}
\tag{18}
\]
in the regime of (3). All eight fully occupied species sectors can therefore be excluded at vanishing planar pressure cost. The empty copies are retained; this argument does not simultaneously delete both extreme occupations of every species.

## What this resolves, and what it does not

The earlier obstruction constructs \(\exp[(3/2-o(1))N^2]\) singlet trial states in the top exterior power of one complex adjoint species, with bosonic support already inside a ball of radius \(O(\sqrt N)\) and trial energy \(O(N^2)\). Equations (3) and (18) show why that large dimension by itself does not force a macroscopic pressure loss when that particular part of the restriction kernel is removed. The interacting empty copy and the controlled off-diagonal coupling provide a replacement.

The conclusion concerns the variational pressure of an exact form compression. It does not identify the Gibbs state with its normalized projection onto the complement. In particular,
\[
\operatorname{Tr}_{P\mathcal H}e^{-\beta A}
\le\operatorname{Tr}_{\mathcal H}(Pe^{-\beta H})
\]
has the opposite direction from an upper probability bound. The argument does not use that inequality to estimate the measured weight of \(P\).

Many other kernel vectors remain, including partially occupied fermion relations and bosonic trace identities. Removing the sectors in (17) does not make the adjacent-rank map injective or control its full Hamiltonian transport. No full-sequence planar pressure, pointwise energy convergence, mass removal, or \(t^{14/5}\) asymptotic follows yet.

The concrete progress is a global, mass-explicit replacement theorem for an entire exponentially large part of the kernel. It identifies a class of kernel directions that can be discarded in pressure without the assumption that those directions have small Gibbs measurement weight.

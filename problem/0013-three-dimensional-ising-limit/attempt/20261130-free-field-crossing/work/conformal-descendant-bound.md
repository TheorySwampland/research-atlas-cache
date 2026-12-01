# Conformal-algebra control of the external Laplacian defect

## Result

The symmetrized external-Laplacian state is not an arbitrary bilocal
product. On the antipodal slice it is a finite conformal-generator
polynomial applied to the original pair state:
\[
\widehat\Xi_+
=\frac14\left[r^2P^2+(D-2\delta)(D-2\delta+1)-J^2\right]\Psi_\delta,
\qquad P^2=\sum_{\mu=1}^3P_\mu P_\mu.
\]
This permits a direct representation-theoretic norm estimate. In
particular, a bound on the **ordinary pair-state** exponential moment
controls the defect norm and its cutoff tail. No separate bounded
bilocal multiplication map is needed for this finite bound.

The estimate is conditional on the same support gap used to bound the
outer pair-state norm. It does not establish that gap for the Ising
\(\sigma\times\sigma\) channel, and its right-hand side does not vanish
as \(\delta\downarrow1/2\). Thus it replaces one missing input for a
finite certificate, but does not yet provide the \(O(\delta-\tfrac12)\)
near-shortening estimate needed for exact Ising decoupling.

## Energy bound for \(P^2\)

Work in the unitary three-dimensional conformal representation generated
by the pair state. Let \(\mathcal H_E\) be a dilation-energy eigenspace,
\(D\psi=E\psi\). The existing representation inequalities are
\[
J^2\le E(E+1),\qquad
Q:=\sum_\mu P_\mu K_\mu
\le 2E^2-2E+\frac94.
\]
The conformal commutator convention is
\[
[K_\mu,P_\nu]=2\delta_{\mu\nu}D-2M_{\mu\nu}.
\]
Taking the trace gives
\[
\sum_\mu K_\mu P_\mu=Q+6D.
\]
Since \(P_\mu^\dagger=K_\mu\),
\[
\sum_\mu\|P_\mu\psi\|^2
=\langle\psi|(Q+6D)|\psi\rangle
\le S(E)\|\psi\|^2,
\qquad
S(E)=2E^2+4E+\frac94.
\]
Thus each \(P_\mu:\mathcal H_E\to\mathcal H_{E+1}\) has norm at most
\(\sqrt{S(E)}\). Applying the same bound at energy \(E+1\),
\[
\begin{aligned}
\|P^2\psi\|
&\le\sum_{\mu=1}^3\|P_\mu(P_\mu\psi)\|\\
&\le\sqrt{S(E+1)}\sum_{\mu=1}^3\|P_\mu\psi\|\\
&\le\sqrt{3S(E)S(E+1)}\,\|\psi\|.
\end{aligned}
\]
Therefore
\[
\boxed{\|P^2|_{\mathcal H_E}\|^2\le3S(E)S(E+1).}
\tag{1}
\]
This is the bounded two-unit energy shift that replaces the unknown
product-map norm in the present finite-jet estimate.

## Polynomial majorant for the defect

Set
\[
A_\delta=(D-2\delta)(D-2\delta+1)-J^2.
\]
For \(1/2\le\delta\le1\), \(E\ge0\), and \(J^2\le E(E+1)\),
\[
|A_\delta|_{\mathcal H_E}
\le (E+2)(E+1)+E(E+1)
=2(E+1)^2.
\tag{2}
\]
The \(P^2\) term raises energy by exactly two, so images of distinct
energy eigenspaces remain orthogonal. Using
\(\|u+v\|^2\le2(\|u\|^2+\|v\|^2)\), (1) and (2) give
\[
\begin{aligned}
\|\widehat\Xi_+\|^2
&\le\int p_{\rm def}(E)\,d\mu_\Psi(E),\\
p_{\rm def}(E)
&:=\frac{3S(E)S(E+1)+4(E+1)^4}{8}\\
&=\frac{256E^4+1408E^3+2928E^2+2704E+955}{128}.
\end{aligned}
\tag{3}
\]
Here \(d\mu_\Psi(E)=\|P_D(dE)\Psi\|^2\) is the positive,
vacuum-subtracted radial spectral measure.

A convenient rational majorant is
\[
\boxed{p_{\rm def}(E)\le2\left(E+\frac{139}{100}\right)^4,\qquad E\ge0.}
\tag{4}
\]
Indeed, the difference is
\[
2\left(E+\frac{139}{100}\right)^4-p_{\rm def}(E)
=\frac{3(1000000E^3+2585000E^2+2999600E+42361)}
{25000000}>0.
\]

## Candidate-uniform defect norm under the crossing gap

At the self-dual crossing radius \(r_*=\sqrt2-1\), put
\[
R=\frac1{\sqrt2},\qquad
\beta=2\log\frac R{r_*}
=\log\frac{3+2\sqrt2}{2}>1.
\]
The radial dilation identity gives
\[
\int e^{\beta E}\,d\mu_\Psi(E)=K(R).
\]
Under the declared nonvacuum support condition
\[
\operatorname{supp}\mu_\Psi\subset[g,\infty),
\qquad g>\sqrt2\delta,
\]
the first crossing moment and the crossing involution give the
candidate-uniform bound
\[
K(R)\le C_{\delta,g}
=2^{6\delta}\left[
1+r_*^{2g}\frac{\sqrt2\delta}{g-\sqrt2\delta}
\right]-1.
\tag{5}
\]
Combining (3)–(5),
\[
\begin{aligned}
\|\widehat\Xi_+\|^2
&\le C_{\delta,g}\sup_{E\ge0}p_{\rm def}(E)e^{-\beta E}\\
&\le C_{\delta,g}\,
2\left(\frac4\beta\right)^4
\exp\left(-4+\frac{139}{100}\beta\right).
\end{aligned}
\]
Thus
\[
\boxed{
\|\widehat\Xi_+\|^2
\le C_{\delta,g}\,
\frac{512}{\beta^4}
\exp\left(-4+\frac{139}{100}\beta\right).
}
\tag{6}
\]
The constant multiplying \(C_{\delta,g}\) is approximately \(31.69\).
No free-field four-point data or Gaussian multiplication estimate is
used in (6). The only non-universal input is the stated channel gap.

For \(0\le\varepsilon=\delta-\tfrac12\le\gamma/4\), the primary
coefficient obeys
\[
c_{2\delta}(\Delta,2)\ge\frac{5\gamma}{8},
\qquad \Delta\ge3+\gamma.
\]
Consequently the high spin-two primary mass satisfies
\[
\boxed{
\mu_{\mathrm{prim},2}([3+\gamma,\infty))
\le
\frac{64}{25\gamma^2}\,
C_{\delta,g}\,
\frac{512}{\beta^4}
\exp\left(-4+\frac{139}{100}\beta\right).
}
\tag{7}
\]
This is a finite, candidate-uniform bound for the class satisfying
\(g>\sqrt2\delta\). It is not a zero bound.

## A positive matrix completion without an outer defect Gram

The same estimate gives a finite spectral-tail certificate. Let
\(H_{\mathrm{aug}}\) be the Gram matrix of
\((\Psi,\widehat\Xi_+)\), and let \(H_{\mathrm{aug},L}\) be the Gram
after projection to \(D\le L\). From (3),
\[
\|\mathbf1_{D>L}\widehat\Xi_+\|^2
\le
\int_{E>L-2}p_{\rm def}(E)\,d\mu_\Psi(E).
\]
The shift by two is essential: \(P^2\) raises \(D\) by two, while
\(A_\delta\) preserves it. Since \(p_{\rm def}\) has positive
coefficients, \(Ep_{\rm def}'(E)\le4p_{\rm def}(E)\). For \(L\ge6\),
\(\beta>1\) implies \(p_{\rm def}(E)e^{-\beta E}\) is decreasing on
\(E\ge L-2\). Hence
\[
\begin{aligned}
t_\Psi(L)&:=\|\mathbf1_{D>L}\Psi\|^2
\le C_{\delta,g}e^{-\beta L},\\
t_\Xi(L)&:=\|\mathbf1_{D>L}\widehat\Xi_+\|^2
\le C_{\delta,g}p_{\rm def}(L-2)e^{-\beta(L-2)}.
\end{aligned}
\tag{8}
\]
For any two tail vectors with squared norms bounded by \(t_1,t_2\),
their Gram is bounded above by \(2\operatorname{diag}(t_1,t_2)\).
Therefore
\[
\boxed{
0\preceq H_{\mathrm{aug}}-H_{\mathrm{aug},L}
\preceq
2C_{\delta,g}
\begin{pmatrix}
e^{-\beta L}&0\\
0&p_{\rm def}(L-2)e^{-\beta(L-2)}
\end{pmatrix},
\qquad L\ge6.
}
\tag{9}
\]
This is a positive upper completion for the finite four-point-jet Gram.
It uses only the ordinary outer-radius pair norm \(K(R)\), not the
unknown outer-radius Gram of the defect itself.

## Exact controls and scope

For the ordinary free scalar, \(\delta=1/2\) and the external equation
of motion gives \(\widehat\Xi_+=0\), as before. For the generalized-free
control \(\delta=3/4\), the same exact radial formula gives, at \(r_*\),
\[
\|\widehat\Xi_+\|^2
=\frac{3(491\sqrt2-162)(\sqrt2-1)}{4096}>0.
\]
Its pair-state outer norm is \(448\sqrt2/27\), while the crossing-gap
bound with \(g=3/2\) is \(64\sqrt2-65\), so the positive control remains
inside the candidate class and is not falsely annihilated.

The gap \(g>\sqrt2\delta\) is not implied by scalar unitarity alone.
For the Ising application it is a separate spectral input about the
lowest nonvacuum state in \(\sigma\times\sigma\). The present result
removes the need to postulate a bounded bilocal multiplication map for
a finite norm/tail certificate, but it does not make the defect norm
\(O(\delta-\tfrac12)\). Obtaining that near-shortening rate still
requires a sharper estimate that uses the small one-particle
descendant norm, or a spin-resolved crossing functional that avoids
the full scalar-channel gap.

# Composite bosonic crossing: exact spectrum and unavoidable auxiliary rank

## Result

Normalized bosonic monomials of fixed particle degree do admit a
central identity with the same two crossed cuts as the single-mode CCR.
All proper Wick contractions can be grouped into one positive native
Gram. Its exact rank and spectrum show that this grouping is expensive:
the crossed remainder has rank
\(D_{p-1}D_{k-1}\), not merely \(D_{k-p}\), and squared sewing norm
\(\binom{m+p+k-1}{\min(p,k)}-1\).

These are exact free oscillator statements. The rank obstruction is
for this specified Wick remainder, including every alternative
factorization of that same matrix. It is not a no-go for every possible
composite-operator tensor construction.

## Convention and the two basic maps

Let \(m,p,k\ge1\), \(V=\mathbb C^m\),
\(H_p=\operatorname{Sym}^pV\), and
\[
D_p=\binom{m+p-1}{p},\qquad D_{-1}=0.
\]
Use normalized occupation labels \(\alpha\), \(|\alpha|=p\), and
\(M_\alpha=a^\alpha/\sqrt{\alpha!}\). Define
\[
C_p(e_\alpha\otimes\psi)=M_\alpha^\dagger\psi,
\quad C_p:H_p\otimes H_k\longrightarrow H_{p+k},
\]
\[
A_p(e_\alpha\otimes\psi)=M_\alpha\psi,
\quad A_p:\overline H_p\otimes H_k\longrightarrow H_{k-p}.
\]
The bar records the natural unitary action on annihilation labels.
In real occupation coordinates the underlying vector spaces are
identified, and the crossed cut is the partial transpose \(\Gamma_p\)
in this label.

Direct sums of falling factorials give
\[
C_pC_p^*=\binom{p+k}{p}I_{H_{p+k}},
\qquad C_p^*C_p=\binom{p+k}{p}P_{\rm sym},              \tag{1}
\]
and, for \(k\ge p\),
\[
A_pA_p^*=\binom{m+k-1}{p}I_{H_{k-p}}.                 \tag{2}
\]
Indeed \(\sum_{|\alpha|=p}M_\alpha^\dagger M_\alpha
=\binom{N}{p}\), while
\(\sum_{|\alpha|=p}M_\alpha M_\alpha^\dagger
=\binom{N+m+p-1}{p}\). Equation (2) does not by itself isolate the
central term: higher-degree commutators contain proper contractions.

## All proper contractions use one crossed cut

The normalized Wick formula is
\[
M_\alpha M_\gamma^\dagger
=\sum_{\nu\le\alpha,\gamma}
\sqrt{\binom\alpha\nu\binom\gamma\nu}\,
M_{\gamma-\nu}^\dagger M_{\alpha-\nu}.                \tag{3}
\]
Because both labels have degree \(p\), the term \(|\nu|=p\) is
exactly \(\delta_{\alpha\gamma}I\). For \(r=0,\ldots,p-1\), define
\[
F_r(e_\alpha\otimes\psi)
=\sum_{\substack{\nu\le\alpha\\|\nu|=r}}
\sqrt{\binom\alpha\nu}\,e_\nu\otimes M_{\alpha-\nu}\psi,
\quad F_r:\overline H_p\otimes H_k
\longrightarrow\overline H_r\otimes H_{k-p+r}.          \tag{4}
\]
Terms with negative physical degree are zero. Then
\[
\boxed{I=C_p^*C_p-\Gamma_p(Q_{p,k}),\qquad
Q_{p,k}:=\sum_{r=0}^{p-1}F_r^*F_r\succeq0.}            \tag{5}
\]
Both central wires are separated in both factorization cuts. No third
cut is introduced by the lower contractions. The auxiliary index
\(\nu\), however, cannot be removed from the cost without analysis.

## Bargmann contraction and exact rank compression

Use two Bargmann variables \(x,y\) for the external dual label and
physical state. Put
\[
\Delta=\sum_{i=1}^m\partial_{x_i}\partial_{y_i},
\qquad R=\sum_{i=1}^m x_iy_i=\Delta^*.
\]
On bidegree \((p,k)\), (4) is simply
\(F_{p-q}=\Delta^q/q!\), so
\[
\boxed{Q_{p,k}=\sum_{q=1}^{\min(p,k)}
\frac{R^q\Delta^q}{(q!)^2}.}                          \tag{6}
\]
The first term is \(\Delta^*\Delta\), and the other terms are
positive. Thus \(\ker Q_{p,k}=\ker\Delta\). Multiplication by the
nonzero polynomial \(R\) is injective, so its adjoint \(\Delta\) is
surjective between these finite spaces. Therefore
\[
\boxed{\operatorname{rank}Q_{p,k}=D_{p-1}D_{k-1}.}       \tag{7}
\]
The raw direct-sum target \(\bigoplus_r H_r\otimes H_{k-p+r}\) can
be compressed, but only to this exact rank. One explicit factorization
is
\[
Q_{p,k}=\Delta^*W\Delta,
\qquad
W=\sum_{q=0}^{\min(p,k)-1}
\frac{R^q\Delta^q}{((q+1)!)^2}\succeq I
\]
on \(\overline H_{p-1}\otimes H_{k-1}\).

## Complete native spectrum

The Fischer decomposition is
\[
\overline H_p\otimes H_k
=\bigoplus_{j=0}^{\min(p,k)}R^j\mathcal H_{p-j,k-j},
\qquad \mathcal H_{a,b}:=\ker\Delta|_{\overline H_a\otimes H_b}.
\]
The layer dimension is
\[
d_j=D_{p-j}D_{k-j}-D_{p-j-1}D_{k-j-1}.                 \tag{8}
\]
Since \([\Delta,R]=m+N_x+N_y\), for a harmonic vector \(h\) in
the indicated layer,
\[
\Delta^q R^j h
=(j)_{\downarrow q}(m+p+k-j-1)_{\downarrow q}
R^{j-q}h.
\]
Let \(M=m+p+k-1\). Including the identity term in (6), its eigenvalue is
\[
\sum_{q=0}^j\binom jq\binom{M-j}{q}=\binom Mj
\]
by Vandermonde. Hence
\[
\boxed{\operatorname{spec}Q_{p,k}:
\quad \lambda_j=\binom{m+p+k-1}{j}-1
\quad\text{with multiplicity }d_j.}                   \tag{9}
\]
In particular,
\[
\boxed{\|Q_{p,k}\|_{\rm op}
=\binom{m+p+k-1}{\min(p,k)}-1.}                        \tag{10}
\]
These are native Gram eigenvalues, so the right side is the squared
operator norm of an optimal sewing factor. After partial transpose,
the spectrum is much simpler:
\[
\Gamma_p(Q_{p,k})
=\binom{p+k}{p}P_{\rm sym}-I.
\]
Its negative spectrum is exactly \(-1\), with multiplicity
\(D_pD_k-D_{p+k}\). The existing negative-spectrum crossing witness
is therefore sharp for every \(p,k\), not just the single-mode case.
The Frobenius identity is
\[
\sum_j d_j\left[\binom{m+p+k-1}{j}-1\right]^2
=D_{p+k}\left[\binom{p+k}{p}-1\right]^2+D_pD_k-D_{p+k}. \tag{11}
\]

For \(m=4,p=k=2\), the central dimension is \(100\), the creation
rank is \(35\), and the crossed rank is \(16\). The crossed native
spectrum is \(0^{[84]},6^{[15]},20^{[1]}\), while its partial transpose
has spectrum \(5^{[35]},(-1)^{[65]}\). Both squared Frobenius norms
are \(940\).

## Bare annihilation partial transpose

Assume \(m\ge2\) in this section. For use in alternative cancellation
schemes, the bare last term has
its own useful closed spectrum. The multiplicity-free Pieri
decomposition is
\[
H_p\otimes H_k=\bigoplus_{j=0}^{\min(p,k)}
S_{(p+k-j,j)}V.
\]
For \(p\le k\),
\[
\boxed{\Gamma_p(A_p^*A_p)|_{S_{(p+k-j,j)}V}
=(-1)^j\binom{k-j}{p-j}.}                             \tag{12}
\]
This can be proved without a matrix diagonalization. In Bargmann
coordinates the operator equals
\[
\frac{1}{(k-p)!}\left(\sum_i y_i\partial_{x_i}\right)^{k-p}S,
\quad (Sf)(x,y)=f(y,x).
\]
Act on the highest weight
\((x_1y_2-x_2y_1)^jx_1^{p-j}y_1^{k-j}\). Swapping gives the sign
\((-1)^j\); the transfer derivative annihilates the determinant and
gives the binomial coefficient. Multiplicity freeness completes the
proof. For \(k=p\), these are the two swap eigenvalues \(\pm1\).
For \(k>p\), their magnitudes strictly decrease, so all \(p+1\)
eigenvalues are distinct. If \(k<p\), the bare annihilation map is zero.

For \(m\ge2\), the two-row multiplicity with \(a=p+k-j,b=j\) is
\[
\dim S_{(a,b)}\mathbb C^m
=\frac{(a-b+1)(a+m-1)!(b+m-2)!}
{(a+1)!b!(m-1)!(m-2)!}.
\]
This spectrum constrains signed linear combinations that retain only
the identity and the bare annihilation term: when \(k>p\), one scalar
coefficient can remove at most one Pieri component.

## Energy and entropy cost

If the \(m\) modes have a common energy \(h\), the external composite
has energy \(ph\). Creation reaches physical energy \(E+ph\).
The correct compressed crossed factor retains an auxiliary
\(H_{p-1}\) and a physical space at \(E-h\), rather than only the
physical space at \(E-ph\). This is the exact cost of retaining all
proper contractions. With arbitrary spectator modes, the crossed
rank on \(H_p\otimes W_E\) is
\(D_{p-1}\dim W_{E-h}\): the first shell contraction is surjective
onto this target, and the remaining positive contraction rows have
the same kernel.

At fixed internal degree,
\[
\frac{\operatorname{rank}Q_{p,k}}{D_pD_k}
=\frac{pk}{(m+p-1)(m+k-1)}.                            \tag{13}
\]
When \(m,p,k\) all grow proportionally, this ratio tends to a positive
constant. Therefore the crossed rank has the same leading entropy as
the complete central tensor. Repacking the auxiliary indices cannot
improve that leading rank: (7) is an exact matrix rank.

A concrete scaling is \(m=p=n,k=2n\). Then
\[
\operatorname{rank}Q/(D_pD_k)\longrightarrow1/3,
\]
\[
\log(D_pD_k)=n\log27+O(\log n),\qquad
\log D_{p+k}=n\log(256/27)+O(\log n),
\]
while
\[
\|Q\|=\binom{4n-1}{n}-1=3D_{3n}-1.
\]
The crossed auxiliary space therefore exceeds the physical creation
space by the exponential factor
\(\exp[n\log(729/256)+O(\log n)]\), and the native norm itself is
exponential. The desired exponentially large external composite family
exists, but this direct construction pays its entropy again in the
second cut.

The exact rank alone does not obstruct approximation. For the present
fixed-degree remainder, its explicit positive spectrum supplies the
additional estimate. Let \(d=D_pD_k\), \(R_0=D_{p-1}D_{k-1}\), and
\(b=m+p+k-2\), with \(m,p,k\ge1\). Every nonzero eigenvalue is at least
\(b\). For \(m\ge2\), \(b\) is the actual smallest positive eigenvalue;
when \(m=1\), the first Fischer layer can have zero multiplicity, but
the lower bound still holds. The Eckart–Young theorem therefore gives,
for every rank-at-most-\(r\) matrix \(Z\), with no positivity assumption,
\[
\|Q_{p,k}-Z\|_F^2
\ge\max(R_0-r,0)b^2.                                  \tag{13a}
\]
All Frobenius norms use the orthonormal physical product metric. If
\(\|Q_{p,k}-Z\|_F\le\eta\sqrt d\), then
\[
\boxed{r\ge R_0-\frac{\eta^2d}{(m+p+k-2)^2}.}           \tag{13b}
\]
Thus when \(m,p,k\) grow linearly and \(\eta\) is fixed, the required
rank still has the central tensor's full leading entropy. In the
\(m=4,p=k=2\) fixture, a relative tolerance \(\eta=1\) permits rank
\(14\) but not rank \(13\): the best squared errors are respectively
\(72\) and \(108\), against the budget \(d=100\). At \(\eta=1/2\),
even rank \(15\) fails, since its best squared error is \(36>25\).

This also applies to a certified odd-cut operator-norm error with the
creation term fixed: if
\(\|\Gamma_p(Q_{p,k}-Z)\|_{\rm op}\le\eta\), then Frobenius
isometry and \(\|M\|_F\le\sqrt d\|M\|_{\rm op}\) imply the hypothesis
of (13b). No operator-norm invariance of partial transpose is assumed.
An arbitrary simultaneous re-decomposition of both cuts is not covered.
Variable-degree energy-shell remainders need not have the same lower
bound on their nonzero native eigenvalues. An invariant block with a
positive eigenvalue asymptotic to \(27/n\), and a controlled spectral
deletion, are given in [composite-crossing.md](composite-crossing.md).
The later [product-compression theorem](energy-shell-rank.md) resolves
their remaining-rank question without assuming a global positive
spectral gap. The [spectator construction](spectator-compression.md)
also shows why the actual central operator error can be much smaller
than an absolute Frobenius spectral-tail estimate.

## Exact joint-harmonic character for energy shells

For an external exact energy shell (possibly containing several
particle degrees), the proper-contraction map is
\(F=e^\Delta-I\). The cross terms between different powers of
\(\Delta\) are necessary. Since \(\Delta\) is nilpotent on a finite
external-energy space,
\[
\ker(e^\Delta-I)=\ker\Delta.
\]
Decompose by distinct one-particle energy \(\omega\), with degeneracy
\(m_\omega\). On an exact external shell, the output energies of
\(\Delta_\omega\) are distinct, so
\(\ker\Delta=\bigcap_\omega\ker\Delta_\omega\).
At fixed occupations \((p_\omega,k_\omega)\), the joint kernel has
dimension
\[
\prod_\omega\left[
D_{p_\omega}^{(m_\omega)}D_{k_\omega}^{(m_\omega)}
-D_{p_\omega-1}^{(m_\omega)}D_{k_\omega-1}^{(m_\omega)}\right].
\]
Consequently its exact bivariate character, with integer energy units,
is
\[
\boxed{Z_{\rm joint}(x,y)
=Z_{\rm Fock}(x)Z_{\rm Fock}(y)
\prod_\omega(1-(xy)^\omega).}                          \tag{14}
\]
Here the character counts the common kernel of all energy-shell
contractions, equivalently the direct sum of kernels restricted to
fixed external and physical energies. It is not the unrestricted
kernel of the total contraction on an energy-mixed Fock space, where
different external energies can cancel. There is one factor per
distinct energy shell, not per individual mode.
The crossed rank is the central coefficient minus this kernel
coefficient. For the ordinary three-dimensional free scalar the integer
energies are \(2\ell+1\), with degeneracy \(2\ell+1\).

An exact finite check uses energies \((1,3,3,3)\), external exact energy
three and physical energy at most four. The central dimension is
\(44\); both \(F\) and \(\Delta\) have rank \(9\); the joint harmonic
kernel dimension is \(35\), in agreement with (14).

## Verification

The [verifier](../script/verify_composite_spectrum.py) constructs
independent multiplication, annihilation and contraction matrices in
exact factorial-metric coordinates. It checks the central identity,
native and partial-transposed spectra, rank compression, exact norms,
Frobenius equality, the highest-weight calculation, and the mixed-degree
energy-shell character. Its output is generated by an actual run in
[composite-spectrum-verification.json](../output/composite-spectrum-verification.json). The actual run passed 94 exact
checks with SymPy 1.14.0.

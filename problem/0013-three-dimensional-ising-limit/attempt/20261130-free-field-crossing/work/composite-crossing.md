# Composite central pairing on an energy shell

## Result

The single-mode CCR identity extends to an exponentially large family
of normalized composite creation operators with exactly two crossed
cuts. The useful external family is an occupation antichain, in
particular an exact positive-energy shell. Its proper contractions
form a positive crossed Gram.

Three quantitative conclusions delimit what this construction gives.

1. The correct crossed target retains a residual external occupation
   label. Its exact rank already has the full leading central entropy
   for the three-dimensional free scalar. This is an exact-rank
   obstruction for this construction, not an impossibility theorem
   for approximate tensor decompositions.
2. Its Hilbert norm has a real combinatorial cost. The creation norm
   on external energy \(h\), internal cutoff \(E\), is exactly
   \(\binom{2h+\lfloor2E\rfloor}{2h}\), as a squared norm. The crossed
   Gram has the same leading logarithmic norm growth when both energies
   are large and comparable.
3. Variable particle number on an energy shell permits small positive
   eigenvalues of the crossed Gram. An exact three-dimensional block
   has eigenvalue \(27/n+O(n^{-2})\); deleting it changes the central
   tensor by operator norm at most that value. Thus a quantitative
   approximate-rank problem remains meaningful. The continuation in
   [spectator-compression.md](spectator-compression.md) removes
   exponentially many such directions at vanishing error, while
   [energy-shell-rank.md](energy-shell-rank.md) proves that the
   remaining rank still has the full leading entropy with creation
   fixed.

These statements concern the free oscillator model and its fixed Fock
pairing. No local interacting operator algebra is assumed.

## Normalized occupation and the two-cut identity

Let \([a_i,a_j^\dagger]=\delta_{ij}\), with positive mode energies
\(\omega_i\). Assume every bounded-energy Fock sector is finite
dimensional, as for the ordinary three-dimensional scalar. For a
finite occupation vector \(\alpha\), write
\[
M_\alpha=\frac{a^\alpha}{\sqrt{\alpha!}},\qquad
e(\alpha)=\sum_i\omega_i\alpha_i.
\]
Let \(U_A\) have orthonormal basis \(e_\alpha\), \(\alpha\in A\),
and let \(W_E\) be the physical Fock subspace of energy at most \(E\).
The creation map is
\[
C_A(e_\alpha\otimes\psi)=M_\alpha^\dagger\psi.
\]
The matrix transpose \(\Gamma\) acts on the external occupation index:
\[
(\Gamma K)_{\alpha u,\beta v}=K_{\beta u,\alpha v}.
\]
Wick ordering gives the exact coefficient identity
\[
M_\beta M_\alpha^\dagger
=\sum_{\nu\le\alpha,\beta}
\sqrt{\binom\alpha\nu\binom\beta\nu}\,
M_{\alpha-\nu}^\dagger M_{\beta-\nu}.                 \tag{1}
\]
The full contraction \(\nu=\alpha=\beta\) is the central identity.

Introduce a bookkeeping Fock copy with oscillators \(b_i\) for the
external occupation label, and define
\[
Q=\sum_i b_i a_i.
\]
On any bounded external/internal energy space, \(Q\) is nilpotent.
Its exponential has coefficients
\[
e^Q(e_\alpha\otimes\psi)
=\sum_{\nu\le\alpha}\sqrt{\binom\alpha\nu}\,
e_\nu\otimes M_{\alpha-\nu}\psi.                       \tag{2}
\]
Consequently, with the input restriction understood,
\[
\boxed{\Gamma(C_A^\dagger C_A)
=(e^Q)^\dagger e^Q.}                                  \tag{3}
\]
No intermediate truncation is inserted inside a product of oscillators.

## Why an antichain is the correct external condition

Call \(A\) an occupation antichain when distinct \(\alpha,\beta\in A\)
are incomparable in componentwise order. Put
\[
R_A=(e^Q-I)|_{U_A\otimes W_E}.
\]
Every output external label of \(R_A\) is strictly below an input
label. Antichain membership therefore makes its range orthogonal to
the embedded input space. The cross terms between \(I\) and \(R_A\)
vanish in (3), giving
\[
\boxed{I_{U_A\otimes W_E}
=C_A^\dagger C_A-\Gamma(R_A^\dagger R_A).}              \tag{4}
\]
Both native Grams are positive. Their cuts are
\((\alpha,u)|(\beta,v)\) and \((\beta,u)|(\alpha,v)\),
so both separate the endpoints of each central wire. The residual
occupation \(\nu\) is an intermediate label, not an omitted tensor leg.

The antichain condition is also necessary for positivity of this
particular crossed remainder for every internal cutoff. Suppose
\(\alpha<\beta\) belongs to \(A\), and set \(\gamma=\beta-\alpha\).
Once \(E\ge e(\gamma)\), the principal block of
\(\Gamma(C_A^\dagger C_A)-I\) on
\((\alpha,|0\rangle),(\beta,|\gamma\rangle)\) is
\[
\begin{pmatrix}
0&\sqrt{\binom\beta\alpha}\\
\sqrt{\binom\beta\alpha}&\binom{2\beta-\alpha}{\beta}-1
\end{pmatrix}.                                        \tag{5}
\]
Its determinant is \(-\binom\beta\alpha<0\). For one mode and
external \(M_1=a,M_2=a^2/\sqrt2\), this is
\(\begin{psmallmatrix}0&\sqrt2\\\sqrt2&2\end{psmallmatrix}\),
with eigenvalues \(1\pm\sqrt3\). Simply taking every composite below
an energy cutoff does not preserve the positive crossed remainder.

Since all \(\omega_i>0\), the exact shell
\[
A_h=\{\alpha:e(\alpha)=h\}
\]
is an antichain, even though it contains different particle numbers.
It therefore gives (4) on \(U_h\otimes W_E\).

## Exact energy range and rank compression

Creation obeys the exact energy cutoff
\[
C_h:U_h\otimes W_E\longrightarrow W_{E+h}.
\]
For a proper-contraction output label \(\nu<\alpha\),
\(M_{\alpha-\nu}\) lowers physical energy by \(h-e(\nu)\).
Thus
\[
R_h:U_h\otimes W_E\longrightarrow
\bigoplus_{e(\nu)<h}
\mathbb C e_\nu\otimes W_{E-h+e(\nu)}.                 \tag{6}
\]
The target \(W_{E-h}\) alone would be wrong: near-complete residual
occupations have \(e(\nu)\) close to \(h\).

The apparent sum over every contraction level is not the true rank.
Write
\[
e^Q-I=K(Q)Q,\qquad K(Q)=\sum_{j\ge0}\frac{Q^j}{(j+1)!}.
\]
This finite polynomial has constant term one and is invertible on the
finite joint energy space. Therefore
\[
\boxed{\ker R_h=\ker Q|_{U_h\otimes W_E},\qquad
\operatorname{rank}R_h=\operatorname{rank}Q|_{U_h\otimes W_E}.}
                                                               \tag{7}
\]
This does not imply that the nonzero singular values of \(R_h\) and
\(Q\) agree: \(K(Q)\) need not be well conditioned.

Split \(Q=\sum_\omega Q_\omega\) by mode energy. From a fixed external
shell, the output external energies \(h-\omega\) are orthogonal. Hence
\[
\ker R_h=\bigcap_\omega\ker Q_\omega,
\qquad
\operatorname{rank}R_h
\le\sum_\omega d(h-\omega)D(E-\omega),                 \tag{8}
\]
where \(d(h)=\dim U_h\), \(D(E)=\dim W_E\), and negative energy spaces
are zero. This bound has no separate mode-degeneracy factor: the
remaining external occupation is itself part of the output space.

For the ordinary three-dimensional scalar, the unique ground mode has
energy \(\omega_0=1/2\). Projection of \(Q\)'s output onto external
energy \(h-1/2\) isolates \(b_0a_0\). This map is onto
\(U_{h-1/2}\otimes W_{E-1/2}\): add one ground quantum to each output
occupation to obtain a preimage. Thus
\[
\boxed{\operatorname{rank}R_h
\ge d(h-\tfrac12)D(E-\tfrac12).}                       \tag{9}
\]
The upper and lower bounds retain the actual oscillator contraction;
the lower bound is not a count of an unnecessarily large auxiliary
space.

## External entropy and the exact-rank obstruction

For the ordinary scalar, one-particle energies are
\(\ell+1/2\) with degeneracy \(2\ell+1\), and the established Fock
count in [shifted-crossing-audit.md](shifted-crossing-audit.md) is
\[
\log D(H)\sim c_3 H^{2/3},\qquad
c_3=3(\zeta(3)/2)^{1/3}.
\]
Ground-mode filling injects each shell into every later half-integer
shell. Therefore
\[
d(H)\le D(H)\le(2H+1)d(H)
\]
for half-integer \(H\), and
\[
\log d(H)\sim c_3H^{2/3}.                              \tag{10}
\]
The external composite wire now has the full exponential entropy
that the single-mode shell lacked.

If \(h,E\to\infty\) with a positive finite ratio, (9) and the trivial
domain bound give
\[
\boxed{\log\operatorname{rank}R_h
=c_3(h^{2/3}+E^{2/3})+o(h^{2/3}+E^{2/3}).}              \tag{11}
\]
Thus the crossed **exact rank** already has the full central leading
entropy. This exact composite construction does not supply the
source-paper exponential rank saving. Equation (11) says nothing by
itself about a small-error approximation: the next section exhibits
small positive singular values.

## Sharp Fock norm cost

Let \(n=2h\in\mathbb N\), \(m=\lfloor2E\rfloor\). The mode energies
in these units are positive odd integers. In the physical occupation
basis, \(C_hC_h^\dagger\) is diagonal, with entry
\[
\lambda_\gamma
=\sum_{\alpha\le\gamma,\,2e(\alpha)=n}
\binom\gamma\alpha.                                  \tag{12}
\]
It counts subsets of labeled particles in \(\gamma\), of total
integer weight \(n\). Replace each particle of weight \(w\) by a block
of \(w\) labeled slots. A weighted particle subset maps injectively
to an ordinary \(n\)-subset of at most \(n+m\) slots. Hence
\(\lambda_\gamma\le\binom{n+m}{n}\). The occupation consisting of
\(n+m\) ground-mode particles attains equality, so
\[
\boxed{\|C_h\|^2=\binom{n+m}{n}.}                     \tag{13}
\]
In the same ground-mode input, the diagonal entry of
\(R_h^\dagger R_h=\Gamma(C_h^\dagger C_h)-I\) is the binomial minus
one. Positivity and trace invariance of \(\Gamma\) then give
\[
\binom{n+m}{n}-1
\le\|R_h\|^2
\le d(h)D(E)\left[\binom{n+m}{n}-1\right].              \tag{14}
\]
For comparable large \(n,m\),
\[
\log\|R_h\|^2
=(n+m)\,\mathsf H\!\left(\frac n{n+m}\right)+o(n+m),
\quad \mathsf H(x)=-x\log x-(1-x)\log(1-x).
\]
This is a norm price exponential in energy, whereas the central
dimension has logarithm of order energy to the power \(2/3\).
It is present in the orthonormal Fock metric. Rescaling a whole shell
also rescales its central identity and does not remove the cost after
whitening.

## An invariant block with small positive eigenvalue

Use integer energy units. At external energy three, the full
three-dimensional scalar has one ground-mode cubic and three
single-particle modes of energy three. Write their multiplicity as
\(g=3\). For each \(n\ge0\), fix the modewise occupation difference
between physical and external copies to be \(n\) ground quanta and
zero in every other mode. This is an invariant block of
\(R_h^\dagger R_h\), because every \(Q\) preserves each modewise
occupation difference.

Its external/internal columns are the \(g\) pairs
\((\text{high}_i,\text{high}_i\cdot\text{ground}^n)\) and the pair
\((\text{ground}^3,\text{ground}^{n+3})\). The high columns have the
same proper-contraction output, with coefficient one. For the ground
column the coefficient into that shared output is \(b\), and the
remaining orthogonal squared output norm is \(c\), where
\[
b^2=\binom{n+3}{3},\qquad
c=3(n+3)+3\binom{n+3}{2}
=\frac32(n+3)(n+4).
\]
After removing the \(g-1\) exact null high differences, the entire
nonzero block is
\[
\boxed{\begin{pmatrix}
g&\sqrt g\,b\\
\sqrt g\,b&b^2+c
\end{pmatrix}.}                                       \tag{15}
\]
It has determinant \(gc\), trace \(T=g+b^2+c\), and positive smaller
eigenvalue
\[
\lambda_-(n)=\frac{2gc}{T+\sqrt{T^2-4gc}}
=\frac{9g}{n}+O(n^{-2}).                              \tag{16}
\]
Thus in the actual three-dimensional shell \(\lambda_-(n)\sim27/n\).
The two-mode subfamily with only one high mode has \(g=1\) and
\(\lambda_-(n)\sim9/n\). This is a true invariant spectral block,
not a small Rayleigh quotient caused by an angle with an unrelated
kernel.

Deleting \(\lambda_-|v_-\rangle\langle v_-|\) from the positive
crossed Gram reduces its rank by one. Its contribution to the central
identity error after partial transpose is at most \(\lambda_-\) in
operator norm, because partial transpose preserves Frobenius norm.
For a general spectral deletion \(\Delta\),
\[
\boxed{\|\Gamma\Delta\|_{\rm op}
\le\|\Delta\|_F=
\left(\sum_{j\in\mathrm{discarded}}\lambda_j^2\right)^{1/2}.}
                                                               \tag{17}
\]
This is the concrete approximation budget that exact rank does not
capture.

For completeness, a trial vector cancelling the shared output gives
\[
\lambda_-(n)\le\frac{gc}{g+b^2}
\le\frac{9g(n+4)}{(n+1)(n+2)}
\le\frac{18g}{n+1}.
\]
The blocks for different \(n\) are orthogonal. If \(N\ge1\) and the
physical cutoff includes all \(n=N,\ldots,M\), one may delete their
small eigenvalues simultaneously with central operator-norm error at
most \(18g/\sqrt N=54/\sqrt N\). This removes \(M-N+1\) directions.
It is a controlled finite compression, not an exponential compression
of the whole energy shell.

The subsequent spectator analysis sharpens this simultaneous error to
\(18/(N+1)\) for \(N\ge2\): after partial transpose, different \(n\)
still lie in different physical-energy spaces. It also amplifies the
deletion to exponentially many genuine invariant blocks. The
Frobenius square-sum remains valid but is not a necessary central-error
budget. See [spectator-compression.md](spectator-compression.md).

## Cumulative family with an explicit energy record

The raw product on \(U_{\le H}\) has the indefinite remainder (5).
There is nevertheless a valid direct-sum central tensor: tag each
creation and proper-contraction output by the external shell energy,
\[
C_{\rm tag}(e_\alpha\otimes\psi)
=|e(\alpha)\rangle\otimes M_\alpha^\dagger\psi,
\qquad R_{\rm tag}=\bigoplus_{h\le H}R_h.
\]
Then
\[
I_{U_{\le H}\otimes W_E}
=C_{\rm tag}^\dagger C_{\rm tag}
-\Gamma(R_{\rm tag}^\dagger R_{\rm tag}).                \tag{18}
\]
The energy tag has dimension at most \(\lfloor2H\rfloor+1\), so
\(\operatorname{rank}C_{\rm tag}\le(\lfloor2H\rfloor+1)D(E+H)\).
This is an intentionally pinched/direct-sum tensor, not the original
untagged mixed-energy product Gram. Its crossed rank and norm costs
still contain those of every retained shell.

## Verification and next input

The companion [verifier](../script/verify_composite_crossing.py) constructs the normalized creation and
proper-contraction maps directly from occupations. It checks (4),
actual energy ranges, the rank equality (7), the ground-mode rank
lower bound, the exact creation norm, the indefinite nested-family
counterexample, the tagged direct sum, and the invariant small-eigenvalue
block. Its 54 exact checks are recorded in
[composite-crossing-verification.json](../output/composite-crossing-verification.json).
The entropy proof and convergence estimates are analytic.

The fixed-degree case, its complete spectrum and a robust approximate-rank
obstruction are in [composite-spectrum.md](composite-spectrum.md).
The separate signed attenuation proposal is resolved in
[contraction-filter.md](contraction-filter.md).

The subsequent product-compression theorem resolves the remaining-rank
question that exact rank and the largest norm alone did not settle.
Any crossed approximant at bounded central operator error retains the
full leading entropy when creation is fixed; reducing rank to the
shifted physical target forces error exponential in energy. The proof
uses a binomial lower gap on a product subspace and is in
[energy-shell-rank.md](energy-shell-rank.md).

The next candidate is to change the physical creation output weights
as well. A positive, energy-preserving finite example and the
necessary deformation costs are in
[crossing-deformation.md](crossing-deformation.md).

# Product compression gives a full-entropy approximate-rank obstruction

## Result

For the ordinary three-dimensional free scalar, the positive crossed
Gram on an exact external energy shell can have nonzero eigenvalues
approaching zero. Nevertheless, its approximation with the creation
term held fixed cannot have a smaller leading rank exponent under any
fixed central operator-norm error.

The mechanism is a product compression. Fix the external particle
number and require a fixed positive number of ground quanta on each
leg. The compressed crossed Gram then has a uniform spectral gap. The
compression is a product of occupation projections, so partial
transpose preserves its Frobenius norm and the central operator error
induces a **local** Frobenius budget proportional to the square root of
the compressed dimension. Using the full central dimension at this
step would lose the conclusion. Retaining every ground contraction
strengthens the gap to a binomial coefficient. On balanced shells,
reducing the crossed rank to a polynomial times the physical creation
dimension then forces central error exponential in energy; see
(13c).

This is a theorem about the specified free-field Wick construction
and arbitrary low-rank approximations to its crossed term. It does not
rule out changing both factorization cuts simultaneously.

## Setup

The one-particle energies are
\(\omega_\ell=\ell+\tfrac12\), with multiplicity \(2\ell+1\).
The ground mode is unique and has energy \(\omega_0=\tfrac12\).
Let
\[
U_h=\{\text{external Fock states of exact energy }h\},\qquad
W_E=\{\text{physical Fock states of energy at most }E\}.
\]
Write
\[
d(h,p)=\dim\{u\in U_h:N_bu=pu\},\quad
d(h)=\sum_p d(h,p),\quad D(E)=\dim W_E.
\]
Negative energies or particle numbers give zero-dimensional spaces.
The shell energy satisfies \(2h\in\mathbb Z_{\ge0}\); the physical
cutoff can be arbitrary and is effectively rounded down to its nearest
half-integer. Every space used below is finite dimensional.

Use orthonormal occupation bases on both legs. The external Fock copy
has annihilators \(b_i\), and the physical copy has annihilators
\(a_i\). Put
\[
Q=\sum_i b_i a_i,\qquad
R_h=(e^Q-I)|_{U_h\otimes W_E},\qquad G_h=R_h^\dagger R_h.
\]
The exponential is a finite sum on this input. If
\(C_h(e_\alpha\otimes\psi)=(a^\dagger)^\alpha\psi/\sqrt{\alpha!}\),
the exact shell is an occupation antichain and Wick ordering gives
\[
I=C_h^\dagger C_h-\Gamma(G_h),                         \tag{1}
\]
where \(\Gamma\) transposes the external occupation indices.
This is the identity established in the attempt's
[composite-crossing.md](composite-crossing.md).

## Product spectral gap

Fix positive integers \(s,t\) with \(h\ge s/2\) and \(E\ge t/2\),
and a particle number \(p\ge s\). Define occupation subspaces
\[
U_{h,p}^{\ge s}
=\{u\in U_h:N_bu=pu,\ N_{b0}\ge s\},\qquad
W_E^{\ge t}=\{v\in W_E:N_{a0}\ge t\}.
\]
Inequalities in these definitions mean the spans of the corresponding
occupation vectors. Let
\[
\mathcal S_{p,s,t}=U_{h,p}^{\ge s}\otimes W_E^{\ge t},\qquad
P=P_U\otimes P_W.
\]
Subtracting ground particles gives the exact dimension
\[
\boxed{M_{p,s,t}:=\dim\mathcal S_{p,s,t}
=d(h-s/2,p-s)D(E-t/2).}                              \tag{2}
\]
No particle-number restriction is needed on the physical leg.

**Proposition.** Set
\[
g_{s,t}=\binom{s+t}{s}-1\ge st.
\]
On the product subspace,
\[
\boxed{PG_hP|_{\mathcal S_{p,s,t}}\succeq g_{s,t}I.}   \tag{3}
\]

**Proof.** For \(v\in\mathcal S_{p,s,t}\), the vectors \(Q^qv\)
have external particle number \(p-q\). They are orthogonal for
different \(q\), even when physical particle number varies:
\[
\langle v,G_hv\rangle
=\sum_{q\ge1}\frac{\|Q^qv\|^2}{(q!)^2}.               \tag{4}
\]
Within a given contraction order \(q\), the largest possible output
external energy is \(h-q/2\). The unique ground mode has energy
\(1/2\), so the component at this energy is exactly
\((b_0a_0)^qv/q!\). Every term involving a higher mode removes
strictly more energy. If \(\Pi^{(b)}_\xi\) denotes the external energy
projection, then
\[
\Pi^{(b)}_{h-q/2}\frac{Q^qv}{q!}
=\frac{(b_0a_0)^qv}{q!}.
\]
Orthogonality and the normalized falling-factorial action give
\[
\begin{aligned}
\langle v,G_hv\rangle
&\ge\sum_{q\ge1}\left\|\frac{(b_0a_0)^qv}{q!}\right\|^2\\
&=\left\langle v,
 \left[\sum_{q\ge1}\binom{N_{b0}}q\binom{N_{a0}}q\right]v\right\rangle\\
&=\left\langle v,
 \left[\binom{N_{b0}+N_{a0}}{N_{b0}}-I\right]v\right\rangle\\
&\ge g_{s,t}\|v\|^2.                                 \tag{5}
\end{aligned}
\]
The third line is Vandermonde's identity in the joint occupation
basis. The operator there is diagonal and increases with either
ground occupation. Keeping only \(q=1\) would give the weaker gap
\(st\); retaining every ground contraction yields (3).

The proof uses fixed external particle number to separate contraction
orders and fixed external energy to isolate the all-ground component
within each order. These are separate orthogonality statements.
Neither can be omitted. \(\square\)

In particular, by the min-max principle, the full \(G_h\) has at least
\(M_{p,s,t}\) eigenvalues at least \(g_{s,t}\). The product subspace need
not be invariant under \(G_h\), so this conclusion is stronger than
a claim about selected diagonal entries.

The same proof applies to any positive discrete bosonic energy
spectrum with finite bounded-energy spaces and a unique lowest-energy
mode. The displayed dimension and entropy formulas below use the
ground energy \(1/2\) and the scalar state count.

## Rank bound from central operator error

Let \(Z\) be any matrix on \(U_h\otimes W_E\), not necessarily
positive or Hermitian, with rank \(r\). Keep the creation Gram in
(1) exactly fixed and suppose
\[
\|C_h^\dagger C_h-\Gamma(Z)-I\|_{\rm op}
=\|\Gamma(G_h-Z)\|_{\rm op}\le\eta.                 \tag{6}
\]
Here the exact central identity has operator norm one, so \(\eta\)
is the error in the central normalization, not an error relative to
the much larger norm of the native crossed Gram.

The projections defining \(P\) are diagonal and real in the
occupation bases. Partial transpose therefore obeys
\[
\Gamma\bigl(P(G_h-Z)P\bigr)
=P\Gamma(G_h-Z)P.                                   \tag{7}
\]
On the \(M=M_{p,s,t}\) dimensional product block, it is a Frobenius
isometry. Compression cannot increase the operator norm, so
\[
\|P(G_h-Z)P\|_F^2
=\|P\Gamma(G_h-Z)P\|_F^2
\le\eta^2 M.                                        \tag{8}
\]
All \(M\) singular values of \(PG_hP|_{\mathcal S}\) are at least
\(g_{s,t}\), whereas \(\operatorname{rank}(PZP)\le r\). The
Eckart--Young inequality gives
\[
(M-r)_+g_{s,t}^2\le\|P(G_h-Z)P\|_F^2.
\]
Hence the quantitative conclusion is
\[
\boxed{r\ge
\max\left\{0,1-\frac{\eta^2}{g_{s,t}^2}\right\}
d(h-s/2,p-s)D(E-t/2).}                               \tag{9}
\]
Integer ranks can be rounded up. This proof does not assert that
partial transpose preserves operator norm. Its essential input is
the product projection, which converts the central operator budget
into the local bound (8).

Equivalently, if \(r<M\), the central operator error is bounded below
by
\[
\|\Gamma(G_h-Z)\|_{\rm op}
\ge g_{s,t}\sqrt{1-r/M}.                                 \tag{10}
\]
These conclusions apply, in particular, to every positive Gram
factorization of rank \(r\), but positivity of the proposed
approximation was never required.

## Full leading entropy

There are at most
\[
J_{h,s}=2h-s+1
\]
possible values of \(p\) between \(s\) and \(2h\). The particle
sectors in (2) sum to
\[
\sum_{p=s}^{2h}d(h-s/2,p-s)=d(h-s/2).
\]
Some \(p\) therefore satisfies
\[
M_{p,s,t}\ge\frac{d(h-s/2)D(E-t/2)}{2h-s+1}.          \tag{11}
\]
For any prescribed finite constant \(\eta\), choose fixed positive
integers \(s,t\) with \(g_{s,t}>\eta\). Equations (9)--(11) imply
\[
\boxed{r\ge
\left(1-\frac{\eta^2}{g_{s,t}^2}\right)
\frac{d(h-s/2)D(E-t/2)}{2h-s+1}.}                    \tag{12}
\]
The chosen particle sector can depend on \(h\), which is harmless:
(6) controls every product compression simultaneously.

The established free-scalar count is
\[
\log d(H)=c_3H^{2/3}+o(H^{2/3}),\qquad
\log D(H)=c_3H^{2/3}+o(H^{2/3}),\qquad
c_3=3(\zeta(3)/2)^{1/3}.
\]
It is recorded in [composite-crossing.md](composite-crossing.md) and derives from the
state count in [shifted-crossing-audit.md](shifted-crossing-audit.md). For fixed \(s,t\),
fixed shifts and the polynomial denominator in (12) do not affect
the leading entropy. Consequently, as \(h,E\to\infty\) with a
positive finite ratio,
\[
\boxed{
\log r
=c_3(h^{2/3}+E^{2/3})
+o(h^{2/3}+E^{2/3})
}                                                    \tag{13}
\]
for any family satisfying (6); the upper bound follows from the
ambient dimension \(d(h)D(E)\). In particular, a central operator
error bounded by a fixed constant does not allow an exponential
reduction of the remaining crossed rank in this construction.

## An entropy saving forces error exponential in energy

The finite inequality (10) also allows thresholds \(s,t\) growing with
the cutoff. This strengthens the bounded-error obstruction substantially.
Take \(h=E=L\) on the half-integer lattice and write
\[
\varepsilon_L=\|\Gamma(G_{L,L}-Z_L)\|_{\rm op},
\qquad r_L=\operatorname{rank}Z_L.
\]
Suppose
\[
0\le\kappa<2c_3,\qquad
\limsup_{L\to\infty}\frac{\log(1+r_L)}{L^{2/3}}\le\kappa.
                                                               \tag{13a}
\]
Choose any
\[
0<a<1-\left(\frac{\kappa}{2c_3}\right)^{3/2},
\qquad s_L=t_L=\lfloor2aL\rfloor.
\]
The largest particle-number product block then has dimension
\[
\log M_L
=2c_3(1-a)^{2/3}L^{2/3}+o(L^{2/3}),
\]
so \(r_L/M_L\to0\). Stirling's formula yields
\[
\log g_{s_L,t_L}
=\log\!\left[\binom{2s_L}{s_L}-1\right]
=4a(\log2)L+O(\log L).
\]
Equation (10) gives
\(\varepsilon_L\ge g_{s_L,t_L}\sqrt{1-r_L/M_L}\).
First take the large-\(L\) limit at a fixed strict value of \(a\);
then let \(a\) approach its upper endpoint. Consequently,
\[
\boxed{\liminf_{L\to\infty}\frac{\log\varepsilon_L}{L}
\ge4\log2\left[1-\left(\frac{\kappa}{2c_3}\right)^{3/2}\right].}
                                                               \tag{13b}
\]
The error is positive for all sufficiently large \(L\), so its
logarithm is well defined. No regularity of state counts at the
critical endpoint of the choice of \(a\) is assumed.

The concrete source-inspired target is a crossed factor with at most
a polynomial multiplicity of the physical creation target. If
\[
r_L\le\operatorname{poly}(L)D(2L),
\]
then \(\kappa=c_3\,2^{2/3}\), giving
\[
\boxed{\liminf_{L\to\infty}
\frac{\log\|\Gamma(G_{L,L}-Z_L)\|_{\rm op}}{L}
\ge4\left(1-\frac1{\sqrt2}\right)\log2.}               \tag{13c}
\]
Thus a leading entropy reduction for the fixed creation construction
requires error exponential in energy in the central identity metric.
The statement bounds the actual central operator error, not the
looser Frobenius sufficient budget for a spectral deletion.

## Global relative Frobenius error is a different hypothesis

If one assumes only
\[
\|G_h-Z\|_F=\|\Gamma(G_h-Z)\|_F
\le\eta\sqrt{d(h)D(E)},                              \tag{14}
\]
the local budget (8) does not follow. For one product block the valid
bound is only
\[
r\ge M_{p,s,t}-\frac{\eta^2d(h)D(E)}{g_{s,t}^2}.         \tag{15}
\]
There is a useful improvement by summing over all external particle
blocks. Let \(P_p\) be the mutually orthogonal product projections
with ground thresholds \(s,t\), and set
\[
T_{s,t}=d(h-s/2)D(E-t/2),\qquad J=2h-s+1.
\]
Their diagonal matrix blocks are Frobenius orthogonal. Applying
Eckart--Young to each compression gives the exact inequality
\[
\begin{aligned}
\|G_h-Z\|_F^2
&\ge\sum_{p=s}^{2h}\|P_p(G_h-Z)P_p\|_F^2\\
&\ge g_{s,t}^2\sum_p(M_{p,s,t}-r)_+\\
&\ge g_{s,t}^2(T_{s,t}-Jr).
\end{aligned}                                        \tag{16}
\]
Thus (14) implies
\[
\boxed{r\ge\frac{1}{J}
\left[T_{s,t}-\frac{\eta^2d(h)D(E)}{g_{s,t}^2}\right]_+.} \tag{17}
\]
The sum of compressed ranks is at most \(Jr\), not necessarily
\(r\); that factor cannot simply be omitted.

Using only the established leading count, (17) proves full leading
entropy along an infinite comparable-scale subsequence for every
fixed \(\eta\). To see this, choose fixed \(s,t\) with \(g_{s,t}>\eta\),
take \(h=E=n/2\), and put
\[
f(n)=\log d(n/2)+\log D(n/2),\qquad \ell=\max(s,t).
\]
Ground filling makes \(f\) nondecreasing, and \(f(n)=o(n)\).
There is an infinite subsequence with
\(f(n)-f(n-\ell)\to0\): otherwise these nonnegative increments
would eventually be bounded below by a positive constant and,
by telescoping in steps of \(\ell\), force linear growth. Along
this subsequence,
\[
0\le\log\frac{d(n/2)D(n/2)}
{d((n-s)/2)D((n-t)/2)}
\le f(n)-f(n-\ell)\longrightarrow0.
\]
The bracket in (17) is then a positive constant fraction of the
central dimension, and its polynomial denominator is negligible in
the leading logarithm. An all-large-scale conclusion under (14)
would require further control of the shifted count ratio; it is not
being inferred merely from the leading entropy asymptotic. The
operator-error theorem (12)--(13) holds at all sufficiently large
scales without that additional regularity.

## Exact fixture and verification

The [verifier](../script/verify_energy_shell_rank.py) uses unnormalized Bargmann monomials with
their exact factorial metric. Its Gram operators are similar to the
orthonormal Fock Gram, so their characteristic polynomials and
eigenvalues are identical. All checks use rational or algebraic exact
arithmetic. Its 25 exact checks are recorded in
[energy-shell-rank-verification.json](../output/energy-shell-rank-verification.json).

First use integer energy units, so the ground has energy one and the
first excited triplet has energy three. At external energy six,
external particle number four, and external ground threshold three,
the external subspace has the three states
\(b_0^{\dagger3}b_i^\dagger|0\rangle\). At physical cutoff four
and physical ground threshold one, the internal subspace has seven
states: ground occupancy one through four, and one ground quantum
with one of the three excited modes. This is exactly a product block
of dimension \(3\cdot7=21\), also in the full scalar theory; higher
modes cannot occur under these restrictions.

For physical ground occupancy \(n=1,2,3,4\), the corresponding
three-dimensional block is scalar with eigenvalue
\(\binom{n+3}{3}-1\). The remaining nine-dimensional block is
\(3I+4|\Omega\rangle\langle\Omega|\), where
\(\Omega=\sum_{i=1}^3|i,i\rangle\) has norm squared three. Thus
the complete exact compressed spectrum is
\[
3^{[11]},\quad9^{[3]},\quad15^{[1]},\quad
19^{[3]},\quad34^{[3]}.                              \tag{18}
\]
The minimum is \(3=st\), attaining the product-gap lower bound.
For example, central operator error at most one forces the rank of
any crossed approximant on the ambient space to be at least
\(\lceil21(1-1/9)\rceil=19\).


A separate three-dimensional fixture checks the improvement from
\(st\) to \(g_{s,t}\). At integer external energy five, external
particle number three, and physical cutoff two, take external ground
threshold two and physical ground threshold two. The external
states are ground squared times one of the three energy-three modes;
the physical state is ground squared. The first-contraction Gram is
\(4I_3\), whereas the full proper-contraction Gram is
\[
5I_3=\left[\binom42-1\right]I_3.
\]
It attains the stronger binomial gap.

Second, at external energy three and physical cutoff twenty-two in
the same integer units, choose the conserved modewise difference to
be nineteen ground quanta and zero in all other modes. The complete
charge block has four columns: the three excited-mode pairs and the
ground-cubic pair. It has two exact null directions and nonzero
spectrum equal to that of
\[
\begin{pmatrix}
3&\sqrt{4620}\\
\sqrt{4620}&2299
\end{pmatrix}.                                      \tag{19}
\]
Its nonzero characteristic polynomial is
\(z^2-2302z+2277\). The matrix is positive definite, while
the determinant after subtracting the identity is \(-24\).
It therefore has a genuine positive eigenvalue below one.

At the same energies, the product block with external particle
number three, external ground threshold three, and physical ground
threshold one has spectral minimum exactly three. Its external
space is the single ground-cubic state, and its native Gram is
diagonal in physical occupations with eigenvalue
\(\binom{n_0+3}{3}-1\), minimized at \(n_0=1\).
This explicitly exhibits the coexistence of a uniform product-block
gap and a small positive global eigenvalue. The global gap was
never the premise of the rank theorem.

## Scope

Exponentially many small directions may be removable while the
remaining rank still has the full central leading exponent. The
present theorem bounds that remaining rank. The construction in
[spectator-compression.md](spectator-compression.md) of an exponentially
large removable family therefore does not contradict it; a family with a smaller entropy exponent removes a
vanishing fraction of the rank and leaves its leading logarithm
unchanged.

The creation Gram, the orthonormal Fock pairing, and the central
normalization in (1) are fixed. The result does not address arbitrary
simultaneous replacements of both cut terms, arbitrary changes of
metric, or an interacting operator algebra. Within the stated
construction it allows arbitrary matrices \(Z\), so replacing a
factorization of the same approximate crossed matrix cannot evade
the bound.

A quantitative bound on simultaneous cut deformation and a finite,
energy-preserving output-filter construction are given in
[crossing-deformation.md](crossing-deformation.md).

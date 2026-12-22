# Dirichlet pressure transfer

## Statement

The actual positive-mass BFSS Gibbs state can be replaced by the Gibbs state of the original Hamiltonian with a distant Dirichlet wall, with exponentially small error in the **unnormalized** logarithm of the partition function. The wall has radius \(R\sqrt N/m\), where \(R\) is independent of \(N\) and of the subsequently removed mass. The rank required for this accuracy may depend on that fixed mass. The same comparison gives exponentially small relative entropy and trace distance between the two actual Gibbs densities, and holds along the subexponential mass diagonals specified below.

The older unit already proves the fixed-mass full-trace-to-wall reduction, relative-entropy comparison, and canonical-energy transfer in [radial core reduction](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/radial-core-reduction.md). Its sufficient radius grows as \(\sqrt N/m^2\) under its displayed small-mass bounds. The entropy localization mechanism is also present in [adjacent-rank charged trace, equations (9)–(11)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/adjacent-rank-charge.md). Those fixed-mass reductions and their proof method are reused here, not asserted as new. This attempt's [Agmon confinement estimate](gibbs-radius-tail.md) improves the radius to \(R\sqrt N/m\), with mass-independent exponential constants after rank and a quantitative diagonal regime. The proof below records the complete transfer with these improved constants; it does not infer a hard-wall trace comparison from a spatial probability bound alone.

Write

\[
H=H_{N,m},\qquad
Z_N(\beta,m)=\operatorname{Tr}_{\rm phys}e^{-\beta H},\qquad
\rho_{N,\beta,m}=Z_N(\beta,m)^{-1}e^{-\beta H}.
\tag{1}
\]

Every trace is the ordinary full \(SU(N)\)-singlet trace, with the original scalar regulator and energy zero. Let \(H^D_{N,m}(a)\) be the Friedrichs Dirichlet restriction of the same quadratic form to the invariant open ball

\[
\mathbb B(a)=\{X:|X|<a\},\qquad
|X|^2=\sum_{I=1}^9\operatorname{Tr}X_I^2.
\]

Its heat trace and Gibbs density are denoted by \(Z_N^D(\beta,m;a)\) and \(\rho^D_{N,\beta,m;a}\). The latter is extended by zero to the full physical Hilbert space.

Fix \(I=[b,B]\Subset(0,\infty)\), put

\[
a_I=\min\{1,3b/16\},\qquad q_N=9(N-1),
\tag{2}
\]

and let \(A_I<\infty\) be the constant in the thermal tail estimate below. For \(0<m\le1\), \(R>0\), define

\[
\begin{aligned}
a&=R\sqrt N/m,\qquad L=a/2,\\
K_{N,I,m}(R)
&=N^2\left(\frac{a_IR^2}{8}-A_I\right)
-q_N\log(1/m)-\log2,\\
\eta_{N,I,m}(R)&=e^{-K_{N,I,m}(R)}.
\end{aligned}
\tag{3}
\]

Whenever \(K_{N,I,m}(R)\ge1\), the following bounds hold simultaneously for every \(\beta\in I\):

\[
\boxed{
\begin{aligned}
0&\le
\log Z_N(\beta,m)-\log Z_N^D(\beta,m;a)
\le\varepsilon_{N,I,m}(R),\\
\varepsilon_{N,I,m}(R)
&=\frac{\eta_{N,I,m}(R)}{1-\eta_{N,I,m}(R)}
\left[
K_{N,I,m}(R)+1+
\frac{B\pi^2m^2}{2R^2N^2}
\right],\\
D\!\left(\rho^D_{N,\beta,m;a}\,\middle\|\,
\rho_{N,\beta,m}\right)
&=\log Z_N(\beta,m)-\log Z_N^D(\beta,m;a),\\
\left\|\rho^D_{N,\beta,m;a}-\rho_{N,\beta,m}\right\|_1
&\le\sqrt{2\varepsilon_{N,I,m}(R)}.
\end{aligned}
}
\tag{4}
\]

Here \(D\) is quantum relative entropy with natural logarithms. No existence or uniqueness of a planar limit is assumed.

## Thermal tail input

The [Agmon estimate, Theorem 1](gibbs-radius-tail.md#weighted-eigenfunction-theorem) states that every normalized eigenvector \(H\psi_E=E\psi_E\) obeys, for \(0<\theta<1\),

\[
\int e^{\theta Nm|X|^2}|\psi_E(X)|^2\,dX
\le2\exp\!\left[\frac{4\theta E}{(1-\theta^2)m}\right].
\tag{5}
\]

The norm includes the complete fermion fiber. Summing (5) against the actual Gibbs eigenvalue weights gives, with \(\alpha=4\theta/[(1-\theta^2)m]<\beta\),

\[
\operatorname{Tr}\left(\rho_{N,\beta,m}
\mathbf1_{\{|X|\ge L\}}\right)
\le
2e^{-\theta NmL^2}
\frac{Z_N(\beta-\alpha,m)}{Z_N(\beta,m)}.
\tag{6}
\]

This is a spatial projection in the original Gibbs state; it is not a Dirichlet heat trace.

Choose \(\theta=a_Im/2\). Then \(0<\theta\le1/2\), \(\alpha\le b/2\), and \(\beta-\alpha\ge b/2\) for \(0<m\le1\). The source [extensive global heat theorem, equations (2) and (15)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md) gives

\[
\log\frac{Z_N(\beta-\alpha,m)}{Z_N(\beta,m)}
\le A_I N^2+q_N\log(1/m),
\qquad
A_I=C_{b/2}+27B/2.
\tag{7}
\]

The harmless enlargement from \(N^2-1\) to \(N^2\) is included in \(A_I\). This is the constant called \(K_I\) in the radius-tail note. Substituting \(L=R\sqrt N/(2m)\) into (6) proves

\[
v:=\operatorname{Tr}\left(\rho_{N,\beta,m}
\mathbf1_{\{|X|\ge L\}}\right)
\le\eta_{N,I,m}(R).
\tag{8}
\]

Equations (5)–(8) keep the full interacting Gibbs law and the physical singlet constraint. They use no pointwise scalar heat-kernel majorant for the fermionic Hamiltonian.

## Entropy localization lemma

The following finite-rank statement is the reused mechanism converting a spatial tail into a hard-wall partition-function comparison. Suppose \(H\ge0\) is the BFSS operator at fixed positive mass, \(\rho=e^{-\beta H}/Z\), and \(L>0\). Choose the invariant Lipschitz angle

\[
\vartheta(r)=
\begin{cases}
0,&r\le L,\\
\dfrac{\pi(r-L)}{2L},&L<r<2L,\\
\pi/2,&r\ge2L,
\end{cases}
\qquad
\chi_c=\cos\vartheta(|X|),\quad
\chi_o=\sin\vartheta(|X|).
\tag{9}
\]

Thus \(\chi_c^2+\chi_o^2=1\), \(\chi_c\) has zero boundary trace on \(|X|=2L\), and multiplication by either cutoff preserves gauge invariance. Set

\[
u=\operatorname{Tr}(\rho\chi_o^2),\qquad
\rho_c=\frac{\chi_c\rho\chi_c}{1-u},\qquad
\rho_o=\frac{\chi_o\rho\chi_o}{u}.
\tag{10}
\]

The \(u=0\) case is obtained by omitting \(\rho_o\). The physical kinetic coefficient is \(1/(2N)\), so the form IMS identity reads

\[
\chi_c H\chi_c+\chi_oH\chi_o
=H+W_{\rm IMS},\qquad
W_{\rm IMS}
=\frac{|\nabla\chi_c|^2+|\nabla\chi_o|^2}{2N}.
\tag{11}
\]

All matrix multiplication potentials commute with the scalar cutoffs, including the Yukawa term. Since

\[
|\nabla\chi_c|^2+|\nabla\chi_o|^2
=|\nabla\vartheta|^2
\le\frac{\pi^2}{4L^2}\mathbf1_{\{|X|\ge L\}},
\]

one has

\[
u\le v,\qquad
w:=\operatorname{Tr}(\rho W_{\rm IMS})
\le\frac{\pi^2}{8NL^2}v.
\tag{12}
\]

The last bound uses the spatial event \(v\), not \(u\): near the start of the transition, \(\chi_o^2\) is small while the angle derivative is nonzero.

For the entropy step, the map \(V\psi=(\chi_c\psi,\chi_o\psi)\) is an isometry. Therefore \(S(V\rho V^*)=S(\rho)\). Pinching its two summands gives the block-diagonal state \((1-u)\rho_c\oplus u\rho_o\), whose entropy is

\[
h(u)+(1-u)S(\rho_c)+uS(\rho_o),
\qquad
h(u)=-u\log u-(1-u)\log(1-u).
\]

Pinching increases entropy, hence

\[
S(\rho)\le h(u)+(1-u)S(\rho_c)+uS(\rho_o).
\tag{13}
\]

At finite rank and positive mass the original Gibbs state has finite entropy and finite mean energy. The bounded two-channel IMS error and \(H\ge0\) give finite form energy to each nonzero conditional state. Binary pinching raises entropy by at most \(\log2\), so the conditional entropies in (13) are finite as well. Equivalently, one can first prove (13) on finite spectral compressions and then pass to the trace-class limit.

Multiplication by the Lipschitz function \(\chi_c\), which vanishes at the sphere, maps the global form domain into the Dirichlet form domain of \(\mathbb B(2L)\). This follows by the Sobolev zero-trace characterization on the ball, or by cutoff approximation in the Friedrichs form norm. The finite matrix potential on that bounded ball does not alter this boundary statement. Thus \(\rho_c\) is an admissible Dirichlet variational state.

Write \(\mathcal F_\beta(\sigma)=S(\sigma)-\beta\operatorname{Tr}(\sigma H)\), using the form expectation for \(H\). Equations (11) and (13) give

\[
\log Z=\mathcal F_\beta(\rho)
\le h(u)+(1-u)\mathcal F_\beta(\rho_c)
+u\mathcal F_\beta(\rho_o)+\beta w.
\tag{14}
\]

The original Gibbs variational principle gives \(\mathcal F_\beta(\rho_o)\le\log Z\); the Dirichlet principle gives \(\mathcal F_\beta(\rho_c)\le\log Z^D(2L)\). Rearranging proves

\[
\boxed{
0\le\log Z-\log Z^D(2L)
\le\frac{h(u)+\beta w}{1-u}.
}
\tag{15}
\]

The lower inequality follows independently from Dirichlet min–max, or by using the zero-extended Dirichlet Gibbs state in the original variational principle. In particular, the proof does not replace an inserted spatial-cutoff trace by a hard-wall trace.

For \(0\le u\le\eta\le e^{-1}\),

\[
h(u)\le u\log(e/u)\le\eta\log(e/\eta).
\tag{16}
\]

Use (8), (12), \(L=R\sqrt N/(2m)\), and \(\beta\le B\) in (15)–(16). The first two lines of (4) follow.

## Relative entropy and bounded observable

The zero extension of a Dirichlet eigenfunction lies in the full Hamiltonian form domain, and its full form energy equals its Dirichlet energy. Therefore the Dirichlet Gibbs density has finite full form energy and

\[
\begin{aligned}
D(\rho^D\|\rho)
&=-S(\rho^D)+\beta\operatorname{Tr}(\rho^DH)+\log Z\\
&=\log Z-\log Z^D.
\end{aligned}
\tag{17}
\]

This relative entropy is in the displayed direction: \(\rho\) need not be supported in the ball, so reversing the arguments generally gives infinity. Quantum Pinsker proves the last line of (4). Consequently, for every bounded operator \(A\) on the physical Hilbert space,

\[
\left|\operatorname{Tr}(\rho^DA)-\operatorname{Tr}(\rho A)\right|
\le\|A\|\sqrt{2\varepsilon_{N,I,m}(R)}.
\tag{18}
\]

Trace distance alone does not transfer an unbounded energy observable. A separate convex-temperature argument is needed for canonical energy; it is not assumed in this note.

## Rank-first consequence

Choose \(R\) so that \(\gamma=a_IR^2/8-A_I>0\), independent of \(m\in(0,1]\). For each fixed \(m>0\), equation (3) gives

\[
K_{N,I,m}(R)=\gamma N^2-O_m(N).
\tag{19}
\]

Hence, at all sufficiently large ranks for that fixed mass,

\[
\sup_{\beta\in I}
\left|\log Z_N(\beta,m)
-\log Z_N^D(\beta,m;R\sqrt N/m)\right|
\le C_{I,R}N^2e^{-\gamma N^2/2}.
\tag{20}
\]

The exact finite-rank estimate is (4); (20) only simplifies its exponent. Its prefactor can be chosen independent of \(m\le1\), while the rank at which it applies may depend on \(m\). In particular, the normalized full pressure and wall pressure have precisely the same rank subsequential limits, uniformly on \(I\), and a full-sequence limit exists for one if and only if it exists for the other. The fixed-mass equivalence was already known from the older core theorem; the present assertion improves the mass dependence of its wall and error.

This supplies an actual hard-wall reduction on a rank-independent interval of the rescaled coordinate \(m|X|/\sqrt N\), with the original fermions, interaction, and singlet constraint retained. It does not compare different ranks, identify the limiting pressure, or establish the required low-temperature coefficient. The rank limit is still taken at each fixed positive mass; the statement does not put a supremum over all positive masses inside the rank limit.

## Diagonal consequence

The finite-rank expression (3) gives a further quantitative regime without interchanging limits. If \(0<m_N\le1\) and

\[
\log(1/m_N)=o(N),
\tag{21}
\]

then the same radius coefficient \(R\) and rate choice as above satisfy \(K_{N,I,m_N}(R)=(\gamma-o(1))N^2\). Thus (20) and the relative-entropy and trace-distance consequences hold along this actual diagonal, with wall radius \(R\sqrt N/m_N\).

More generally, suppose

\[
\ell=\limsup_{N\to\infty}\frac{\log(1/m_N)}{N}<\infty.
\tag{22}
\]

Choose \(R\) so that

\[
\gamma_\ell=\frac{a_IR^2}{8}-A_I-9\ell>0.
\tag{23}
\]

Because \(q_N\le9N\), equation (3) gives \(K_{N,I,m_N}(R)\ge(\gamma_\ell-o(1))N^2\); the same proof yields exponentially accurate pressure and Gibbs-state comparison. This includes exponentially small masses with a bounded exponent per rank, at the correspondingly larger fixed rescaled radius. It asserts approximation to the actual trace at those masses, not equality of that diagonal's thermodynamics with the sequential limit in the original problem.

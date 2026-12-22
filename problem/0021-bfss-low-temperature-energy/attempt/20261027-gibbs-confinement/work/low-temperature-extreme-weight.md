# Low-temperature extreme weight

## Statement

For a balanced complex spin pair, let \(P_N\) project onto the physical sector in which every color mode of that complex adjoint species is occupied. The same result holds for its completely empty sector. Under the inherited heat and dilute-block bounds stated below, there is a finite \(\beta_*\) such that, for every fixed \(\beta\ge\beta_*\), there exists \(m_0(\beta)>0\) with

\[
\boxed{
\lim_{N\to\infty}\operatorname{Tr}
\left(P_N\frac{e^{-\beta H_{N,m}}}{Z_{N,m}(\beta)}\right)=0
\quad\text{for every fixed }0<m<m_0(\beta).
}
\tag{1}
\]

More precisely, for every such fixed pair \((\beta,m)\), all sufficiently large ranks satisfy

\[
\operatorname{Tr}(P_N\rho_{N,m,\beta})
\le\frac{16}{g m^2N^2}+e^{-N^2/2},
\qquad
g=\frac{27}{16}e^{-6}.
\tag{2}
\]

This concerns the actual full-singlet Gibbs state, with the off-diagonal coupling retained. It is stronger than an estimate on compressed heat. The threshold in rank depends on \(m\) and \(\beta\); no diagonal mass sequence or uniform finite-rank mass removal is asserted.

## Input and provenance

Write \(p_{N,m}(\beta)=N^{-2}\log Z_{N,m}(\beta)\). Two inherited source estimates are used, both at commit `104716666422a5bb310d009b335baf713fea58a5` of `TheorySwampland/bfss-matrix-model`:

1. The [extensive global heat theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/work/extensive-global-heat.md), also summarized in the pinned [status](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2/output/status.md), gives a constant \(C_1\ge0\) such that

   \[
   \log Z_{N,m}(\gamma)
   \le C_1N^2+9(N-1)\log(1/m),
   \qquad \gamma\ge1,\quad0<m\le1.
   \tag{3}
   \]

2. [Dilute block](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/dilute-block.md), equations (1)–(4), gives

   \[
   \liminf_{m\downarrow0}\liminf_{N\to\infty}p_{N,m}(\beta)
   \ge b_\beta:=\frac{16}{531441}\beta^{-6}>0,
   \qquad\beta\ge2/9.
   \tag{4}
   \]

The dilute-block note records independent review of its exact singlet construction and quantitative consequences. The later [multi-block entropy](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/multi-block-entropy.md) strengthens the lower bound, but that improvement is unnecessary here. This attempt adopts (3)–(4) with their recorded source status rather than reproving those constructions. The present theorem is a deduction conditional on those inherited bounds.

The new operator inputs are local to this attempt. [Extreme fermion compression](balanced-spin-compression.md) identifies the compressed operator \(A=P_NH_{N,m}P_N\), proves \(\|B\varphi\|^2\le4m^{-2}q_A[\varphi]\) for \(B=(1-P_N)H_{N,m}P_N\), and treats the form domains. [Bosonic compression gap](bosonic-compression-gap.md), equation (17), proves

\[
A\succeq gN^2P_N+V_mP_N.
\tag{5}
\]

The balance requirement is achieved by taking one real \(+1\) eigenspinor and one real \(-1\) eigenspinor of \(\Gamma^9\). Neither (3), (4), nor (5) assumes the existence of a planar pressure or energy limit.

## Low-energy eigenstate

Fix \(N,m>0\). The original massive Hamiltonian has compact resolvent. Let \(\psi\) be a normalized physical eigenvector with energy \(E\le gN^2/2\), and set

\[
u=P_N\psi,\qquad v=(1-P_N)\psi.
\]

The block eigenvalue equation is \((A-E)u=-B^*v\), interpreted weakly on the compressed form domain. By the relative estimate and (5), \(BA^{-1/2}\) has a bounded extension with norm at most \(2/m\). Consequently

\[
u=-(A-E)^{-1}A^{1/2}(BA^{-1/2})^*v.
\tag{6}
\]

This formula is valid even if \(B^*v\) is initially only a form functional: the right side uses its bounded realization after multiplication by \(A^{-1/2}\). Spectral calculus gives

\[
\|(A-E)^{-1}A^{1/2}\|
\le\sup_{a\ge gN^2}\frac{\sqrt a}{a-E}
\le\frac2{\sqrt g N}.
\]

Thus

\[
\boxed{\|P_N\psi\|^2\le\frac{16}{g m^2N^2}.}
\tag{7}
\]

The coupling is used explicitly in (6); the compressed gap alone would not prove (7). The estimate is uniform over every eigenvector in the indicated energy interval, including arbitrary choices within degenerate eigenspaces.

## Actual Gibbs tail

Put \(a_N=gN^2/2\). Expanding the actual Gibbs state in an eigenbasis and using (7) below \(a_N\), followed by \(0\le P_N\le1\) above it, gives

\[
\operatorname{Tr}(P_N\rho_{N,m,\beta})
\le\frac{16}{g m^2N^2}
+\Pr_{\rho_{N,m,\beta}}(H_{N,m}>a_N).
\tag{8}
\]

The second term is a spectral probability for the original Hamiltonian. Positivity and the scalar spectral inequality imply

\[
\Pr(H_{N,m}>a_N)
\le e^{-\beta gN^2/4}
\frac{Z_{N,m}(\beta/2)}{Z_{N,m}(\beta)}.
\tag{9}
\]

Choose

\[
\beta_*:=\max\left\{2,\frac{4(C_1+1)}g\right\}.
\tag{10}
\]

Fix any \(\beta\ge\beta_*\). By the definition of the two lower limits in (4), there exists \(m_0(\beta)\le1\) such that every \(0<m<m_0(\beta)\) satisfies

\[
\liminf_{N\to\infty}p_{N,m}(\beta)\ge b_\beta/2.
\tag{11}
\]

Now fix such an \(m\). For all sufficiently large \(N\),

\[
p_{N,m}(\beta)\ge b_\beta/4,
\qquad
\frac{9(N-1)}{N^2}\log(1/m)\le\frac12.
\tag{12}
\]

Apply (3) at \(\gamma=\beta/2\ge1\) in (9). Equations (10)–(12) give

\[
\frac1{N^2}\log\Pr(H_{N,m}>a_N)
\le-\frac{\beta g}4+C_1+\frac12-\frac{b_\beta}4
\le-\frac12.
\tag{13}
\]

Combining (8) and (13) proves (2) and hence (1). In particular the subsequent \(m\downarrow0\) limit of the already existing rank limit of this projection weight is zero. The proof has not exchanged these limits.

## Energy-weighted contribution

The same argument also gives, for the same fixed \((\beta,m)\) and sufficiently large ranks,

\[
0\le\frac1{N^2}\operatorname{Tr}(P_NH_{N,m}\rho_{N,m,\beta})
\le\frac8{m^2N^2}+\frac g2e^{-N^2/2}.
\tag{14}
\]

Indeed the low-energy contribution is at most \((g/2)\) times (7). On \(E\ge a_N\), once \(a_N\ge2/\beta\), the function \(E e^{-\beta E/2}\) decreases. Hence the normalized high-energy numerator is at most \((g/2)e^{-\beta gN^2/4}Z(\beta/2)\), and (13) applies. The trace in (14) is real and nonnegative because \(H\rho\) is positive; no commutation between \(P_N\) and \(H\) is assumed. It is the spectral-energy-weighted measurement probability, not the energy of the normalized projected state or the Gibbs energy of the complementary compression.

## Several extreme species

Choose orthonormal bases \(u_1,\ldots,u_8\) and \(v_1,\ldots,v_8\) of the two eigenspaces of \(\Gamma^9\), pairing \(u_j\) with \(v_j\). All eight deleted spin planes are balanced simultaneously. Their full-occupation projections \(P_{N,j}\) commute. The union projection

\[
P_N^{\mathrm{union}}=1-\prod_{j=1}^8(1-P_{N,j})
\preceq\sum_{j=1}^8P_{N,j}
\]

therefore satisfies (2) and (14) with their right sides multiplied by eight. The union has vanishing actual Gibbs probability and energy contribution in the same ordered regime.

This removes the concrete top-exterior witness thermally, despite its extensive dimension and its presence inside the spatial core. The whole adjacent-rank restriction kernel contains other fermionic and bosonic structures; none is silently included in this union. Full-sequence rank convergence, the regulator limit of the original energy, and the exact low-temperature coefficient remain open.

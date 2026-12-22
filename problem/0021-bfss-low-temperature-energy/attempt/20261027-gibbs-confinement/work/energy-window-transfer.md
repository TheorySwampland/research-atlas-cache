# Uniform energy transfer through the inverse-mass wall

## Status

The previous two notes give an actual spatial exponential moment and an exponentially accurate Dirichlet pressure approximation. This note carries the **unbounded canonical energy**, the scalar-regulator energy, and every fixed polynomial regulator moment through that approximation. The constants are uniform on an explicit finite-rank mass window

\[
e^{-\eta N}\le m\le1.
\]

No existence or differentiability of a limiting planar pressure is assumed.

The energy comparison by convex secants is already present at fixed mass in the source [radial core reduction, equations (21)–(24)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/radial-core-reduction.md). Its use here is an upgrade of the mass dependence and of the uniformity range, not a new claim of fixed-mass energy localization. The source extensive heat theorem is adopted as a research input with the qualifications in [the radius note](gibbs-radius-tail.md).

## Uniform window theorem

Fix
\[
I=[\beta_-,\beta_+]\Subset(0,\infty),\qquad
J=[b,B]=[\beta_-/2,2\beta_+],
\qquad \eta\ge0,\quad c>0.
\]
Set
\[
a=\min\{1,3b/16\},\qquad
K=C_{b/2}+27B/2\ge0.
\tag{1}
\]
The constant \(C_{b/2}\) is the source extensive heat constant. Increase it to ensure the displayed nonnegativity if necessary. Choose one \(R\), independent of \(N,m,\beta\), such that
\[
\frac{aR^2}{8}\ge K+9\eta+2c.
\tag{2}
\]
Let \(H^D_{N,m,R}\) be the original full-singlet Hamiltonian restricted in its Friedrichs form to
\[
\mathcal B_{N,m,R}
=\left\{X:|X|<\frac{R\sqrt N}{m}\right\},
\tag{3}
\]
with Dirichlet boundary. Write \(Z^D,\rho^D\) for its canonical partition function and Gibbs state, and embed the latter by zero extension. Let \(Z,\rho\) denote the original full-space quantities.

**Theorem.** For all sufficiently large \(N\), uniformly for \(e^{-\eta N}\le m\le1\) and \(\beta\in I\), there are constants independent of \(N,m,\beta\) such that
\[
\begin{aligned}
0\le \frac{\log Z-\log Z^D}{N^2}
&\le C e^{-cN^2},\\
\|\rho-\rho^D\|_1
&\le C N e^{-cN^2/2},\\
\left|
\frac{\langle H_{N,m}\rangle_\rho}{N^2}
-\frac{\langle H^D_{N,m,R}\rangle_{\rho^D}}{N^2}
\right|
&\le C N e^{-cN^2/2}.
\end{aligned}
\tag{4}
\]
For every fixed \(p>0\), with \(U=m^2W/N^2=m^2|X|^2/(2N)\),
\[
\left|\langle U^p\rangle_\rho-\langle U^p\rangle_{\rho^D}\right|
\le C_p N e^{-cN^2/2}.
\tag{5}
\]
Consequently the same error holds for the normalized massless BFSS form energy:
\[
\left|
\frac{\langle H_{N,0}\rangle_\rho}{N^2}
-\frac{\langle H^D_{N,0}\rangle_{\rho^D}}{N^2}
\right|
\le C N e^{-cN^2/2}.
\tag{6}
\]
In (6), \(H^D_{N,0}\) denotes the massless form on the same fixed ball (3), evaluated in the *massive* Dirichlet Gibbs state. It is not a massless full-space canonical ensemble.

The constants may depend on \(I,\eta,c,R,p\) and the adopted heat bound. The lower threshold on \(N\) is uniform over the displayed mass window.

## Pressure estimate on a temperature neighborhood

The spatial tail from the radius note, at the start of the wall transition
\[
|X|\ge\frac{R\sqrt N}{2m},
\qquad U\ge R^2/8,
\]
is bounded, uniformly on \(J\), by
\[
v_N
\le 2\exp\!\left[
N^2(K-aR^2/8)+9(N-1)\log(1/m)
\right]
\le 2e^{-2cN^2}.
\tag{7}
\]
The second inequality uses \(\log(1/m)\le\eta N\). At large rank, \(v_N\le q_N:=e^{-cN^2}\le1/2\).

The entropy–IMS inequality proved in [the wall note](dirichlet-pressure-transfer.md) gives
\[
0\le \log Z-\log Z^D
\le \frac{q_N}{1-q_N}
\left[1+\log(1/q_N)+\frac{B\pi^2m^2}{2R^2N^2}\right].
\tag{8}
\]
Here the binary entropy is bounded by \(u\log(e/u)\), the exterior branch weight is at most \(q_N\), and the IMS error is bounded by the **spatial transition event**, also of probability at most \(q_N\).

For a constant \(A\) depending only on the stated parameters, (8) implies
\[
0\le F_N(\beta)-G_N(\beta)
\le \varepsilon_N:=A N^2e^{-cN^2},
\qquad \beta\in J,
\tag{9}
\]
where \(F_N=\log Z\) and \(G_N=\log Z^D\). This proves the first line of (4). The exact identity
\[
D(\rho^D\|\rho)=F_N-G_N
\]
and Pinsker give its second line. The wall radius is held fixed as \(\beta\) varies across \(J\).

## A uniform energy second moment

For the original Hamiltonian, positivity and the heat ratio give
\[
\begin{aligned}
\Pr_{\rho_\beta}\{H_{N,m}/N^2\ge x\}
&\le e^{-\beta N^2x/2}\frac{Z(\beta/2)}{Z(\beta)}\\
&\le\min\left\{1,
\exp\!\left[N^2(K+9\eta-bx/2)\right]\right\},
\qquad \beta\in J.
\end{aligned}
\tag{10}
\]
This is a spectral-energy probability, distinct from the position probability in (7).

Put \(x_0=2(K+9\eta)/b\). Integration of (10) gives the explicit bound
\[
\begin{aligned}
\left\langle(H_{N,m}/N^2)^2\right\rangle_\rho
&=\int_0^\infty 2x\Pr(H_{N,m}/N^2>x)\,dx\\
&\le x_0^2+\frac{4x_0}{bN^2}+\frac{8}{b^2N^4}
\le V,
\end{aligned}
\tag{11}
\]
where \(V=x_0^2+4x_0/b+8/b^2\) works for every \(N\ge1\).
Consequently
\[
0\le F_N''(\beta)
=\operatorname{Var}_{\rho_\beta}(H_{N,m})
\le V N^4,\qquad \beta\in J.
\tag{12}
\]
The derivatives exist at every finite rank and positive mass because the neighboring heat traces are finite. Uniform control in the mass window follows from (10); it is not obtained by squaring a form inequality.

## Convex derivative transfer

For completeness, if differentiable convex functions \(F,G\) satisfy
\[
0\le F-G\le\varepsilon,\qquad
0\le F''\le M
\]
on an interval, their forward and backward secants imply, whenever \(\beta\pm h\) lie in that interval,
\[
|F'(\beta)-G'(\beta)|
\le\frac{\varepsilon}{h}+\frac{Mh}{2}.
\tag{13}
\]
For example,
\[
G'(\beta)\le
\frac{G(\beta+h)-G(\beta)}h
\le\frac{F(\beta+h)-F(\beta)}h+\frac{\varepsilon}h
\le F'(\beta)+\frac{Mh}{2}+\frac{\varepsilon}h.
\]
The backward secant gives the reverse inequality. Only \(F\)'s second derivative is bounded.

Apply (13) to (9) and (12), taking
\[
h_N=\sqrt{\frac{2\varepsilon_N}{VN^4}}.
\]
For all sufficiently large \(N\), this lies below the fixed distance from \(I\) to the boundary of \(J\). Hence
\[
\frac{|F_N'(\beta)-G_N'(\beta)|}{N^2}
\le \sqrt{2V\varepsilon_N}
\le \sqrt{2VA}\,N e^{-cN^2/2}.
\tag{14}
\]
Since
\[
-F_N'=\langle H_{N,m}\rangle_\rho,\qquad
-G_N'=\langle H^D_{N,m,R}\rangle_{\rho^D},
\]
this proves the third line of (4). The argument compares energies **before** a rank limit. It does not assume differentiability of an unknown limiting pressure and does not differentiate an uncontrolled asymptotic error.

## Regulator moment transfer

The Dirichlet state is supported where \(U<R^2/2=:L_R\). The bounded multiplication observable
\[
A_p=\min\{U^p,L_R^p\}
\]
therefore satisfies
\[
\left|\langle U^p\rangle_\rho-\langle U^p\rangle_{\rho^D}\right|
\le L_R^p\|\rho-\rho^D\|_1
+\left\langle U^p\mathbf1_{\{U>L_R\}}\right\rangle_\rho.
\tag{15}
\]
There is no issue with noncommuting energy here: \(U\) is a multiplication observable and \(A_p\) is bounded.

Use the radius note's polynomial-tail bound with its parameter \(\varepsilon=1/2\). The last term in (15) is at most
\[
2\left(\frac{2p}{eaN^2}\right)^p
\exp\left[N^2(K+9\eta-aR^2/4)\right].
\tag{16}
\]
By (2), its exponent is at most \(-4cN^2\); the nonnegative additional term \(-(K+9\eta)N^2\) can be discarded. Together with (4), this proves (5). Taking \(p=1\) and subtracting the regulator energy from the canonical energy gives (6) as an identity of quadratic-form expectations.

## Exact consequence for the remaining problem

Choose any fixed \(\eta>0\), for example \(\eta=1\), and then one radius coefficient \(R\) as in (2). Every fixed \(m\in(0,1]\) eventually belongs to the window \(e^{-\eta N}\le m\le1\). Thus the same inverse-mass radius rule and the same exponential error constants work for every fixed mass, once rank is sufficiently large.

At each such mass and temperature, the full-space pressure and canonical-energy sequences have the same upper and lower rank limits as the original Hamiltonian with wall (3). Full-sequence convergence for either sequence is equivalent to convergence of its corresponding wall sequence. The source already established this equivalence with worse mass dependence; the present result provides its explicit mass-uniform strengthening.

For any sequence \(m_N\) with \(\log(1/m_N)=o(N)\), the comparison applies eventually with any chosen \(\eta>0\). For bounded \(\limsup N^{-1}\log(1/m_N)\), choose a larger \(\eta\). These are uniform approximation statements, **not an interchange theorem for thermodynamic limits**: the wall itself still grows like \(m_N^{-1}\), and nothing identifies the interior Gibbs law across different ranks.

The remaining full-sequence question is therefore a quantitative comparison of the interacting singlet thermodynamics *inside* these balls. The [interior kernel note](interior-kernel-obstruction.md) records why the known extensive fermion restriction kernel is still present there. This work does not prove the pressure's rank uniqueness, the energy limit at every temperature, ordered regulator removal of that energy, or the exact low-temperature coefficient.

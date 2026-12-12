# Small-mass k-string sine law in SU(N) adjoint QCD2

**Proposed proof for Atlas 66.** This manuscript treats the [revised spectral proposition][official] of 29 October 2026. The derivation includes the regulator, the two ordered limits, the common flux profile and the strict sign. It is a research submission for review. The new analytic and representation-theoretic arguments have not been independently certified as a whole. Equations are numbered locally within each section. The linked sections contain the proofs of the intermediate results used below.

## The model and the result

Fix $N\ge2$, $g>0$, $m>0$, $L>0$ and even $M$. Use $a_{\rm lat}=L/M$, periodic sites, $G=SU(N)$, $d=N^2-1$ and Hermitian generators with fundamental trace $\operatorname{tr} T^A T^B=\delta^{AB}/2$. On $L^2(G^M)$ with product probability Haar measure tensored with the irreducible complex Clifford module of dimension $2^{Md/2}$, let $\{\chi_j^A,\chi_l^B\}=\delta^{AB}\delta_{jl}$. Keep both parities. Let $L_j^A,R_j^A$ be $-i$ times differentiation of the argument $U_j$ by left and right multiplication by $e^{itT^A}$ respectively. In the joint kernel of
$$
 L_j^A-R_{j-1}^A-Q_j^A,\qquad Q_j^A=-\frac i2 f^{ABC}\chi_j^B\chi_j^C ,
$$
use the closed form of
$$
 H_{N,M,L}(m,g)=\sum_j\left[
    \frac{g^2 a_{\rm lat}}2 L_j^A L_j^A
   -\frac i2\big(a_{\rm lat}^{-1}+(-1)^j m\big)
          \chi_j^A(\operatorname{Ad}U_j)^{AB}\chi_{j+1}^B\right].
$$
There is no link representation cutoff. Write $s_N=N(N-1)/2\bmod N$. Thus $s_N=0$ for odd $N$, and $s_N=N/2$ for even $N$. The revised sector $k$ consists of representations on link zero of bare $N$-ality $s_N+k\bmod N$. In particular at $N=2$ the reference has bare label one. Write $\mathcal E_k(M,L;m,g)$ for its spectral bottom.

**Theorem.** For every fixed $N$ there are $\delta_N>0$ and $0<c_N<\infty$ such that for every $g>0$ and $0<m<\delta_Ng$ the limits
$$
 \begin{split}
 D_{N,k}(L;m,g)&=\lim_{\substack{M\to\infty\\ M\ {\rm even}}}
       (\mathcal E_k(M,L;m,g)-\mathcal E_0(M,L;m,g)),\\
 T_{N,k}(m,g)&=\lim_{L\to\infty}D_{N,k}(L;m,g)/L
 \end{split}
 \tag{1}
$$
are finite, the first at every fixed positive $L$. For each $1\le k<N$ the tension is strictly positive, and at fixed $g$
$$
 \lim_{m/g\downarrow0}\frac{T_{N,k}(m,g)}{gm}
       =c_N\sin(\pi k/N).
 \tag{2}
$$

The proof gives a variational constant. In the scale $g=1$ write $\beta_k$ for the lowest centered mass expectation on the sector-$k$ zero-excess-density class, with the test and the order of removing the test bandwidth specified below. Put $A_N=-\beta_0$. We obtain
$$
 0<A_N<\infty,\qquad
 c_N=
 \begin{cases}
  \beta_1-\beta_0\in[A_N,2A_N],& N=2,\\
  2A_N\tan(\pi/(2N)),&N\ge3 .
 \end{cases}
 \tag{3}
$$
The two different expressions matter. For $N=2$ there is one nonzero character and a sign argument suffices. For $N\ge3$ the proof identifies the entire first-order profile.

## Proof of the theorem

**Step 1. Fix the scale and take the spatial continuum limit.** On the original common smooth core, replacing $(L,m,g)$ by $(gL,m/g,1)$ and multiplying the Hamiltonian by $g$ leaves every coefficient unchanged. Haar measure, Gauss law and center do not change. It thus suffices to work at $g=1$ until the conclusion.

[The regulator calculation](regulator.md) derives the exact Haar radial and covariant electric forms, the simultaneous high-frequency subtraction, and the calibrated sector projectors. The positive-mass vacuum of the free dimer carries bare character $s_N$. Its positive-mass continuation fixes the phase in the entire free excitation bundle. The proof retains the staggered band edge for both parities of $M/2$ and proves compact convergence at fixed length. The only divergent quantities removed in comparing spectral bottoms are common scalars. In particular its equation (8) gives the first limit in (1). Write $E_k(L;m,g)$ for the resulting continuum ground energies in the local line subtraction convention. The periodic zero-mode Clifford multiplicity in equation (10) there implies $E_k(L;0,g)=E_*(L;g)$ for all $k$.

**Step 2. Control long intervals.** The first part of [the circle stress calculation](stress.md) gives the finite flow $W(k)$ of an anchored electric smearing. A path changing only on an arc translates the endpoint holonomy and rotates the transported fields. The two affine phases cancel in this vector action. [The arc construction](arc.md) uses the resulting path product law to make an ordinary physical section with the desired unchanged core. An independent cap contains initially empty modes of finite preparation energy. They absorb the residual color representation with cost bounded by its mean quadratic Casimir. The path identity (13) there preserves the actual center in the core. This supplies both the fixed-mass concatenation inequality and the aligned-block representation of local states, with cost bounded per junction. Stability (17) and concatenation (18) there prove existence of the real-length limits
$$
 e_k(m)=\lim_{L\to\infty} E_k(L;m,1)/L,\qquad e_k(0)=e_* .
$$
Consequently $T_{N,k}(m,1)=e_k(m)-e_0(m)$. The length variable in this assertion is continuous.

**Step 3. Take the bulk derivative.** Call a sequence tangent if $L\to\infty$ and its mean energy above $E_*(L;1)$ at zero mass is $o(L)$. At fixed physical bandwidth $Q$ use the covariant multiplier $Q^2/(p^2+Q^2)$ on the mass bilinear, including its ordinary scalar, to define $M_Q$. The real packet on each leg uses the square root of this multiplier. By [the mass comparison](response.md), a covariant rational rotation relates the two mass form domains. Its derivative along the electric field is a product of two resolvent-smoothed fermions. The high electric shells are summable in its pairing. Equations (7)–(10) there prove that
$$
 f=\lim_{Q\to\infty}\lim_{L\to\infty}\langle M_Q\rangle/L
$$
exists on each cluster subsequence with the fixed-band limits and has uniform band error. The corresponding infimum $\beta_k$ in each character is finite and attained by a tangent limit. The two-sided variational comparison in equation (11) there gives
$$
 e_k(m)=e_*+m\beta_k+o(m)\quad(m\downarrow0).
 \tag{4}
$$
Here the lower comparison uses long circles chosen after each positive mass is fixed, while the upper comparison tests actual tangent families. Differentiation of a finite-length minimum is unnecessary. The polar inequalities there show that the two positive operator moduli of a tangent amplitude are neutral tangent amplitudes. They give $\beta_0\le0$ and an admissible neutral comparison even for a tangent trial without prescribed character.

**Step 4. Determine the charged response.** We detail this step because a character computation alone would give only an upper trial. In each fixed character, first average the finite-circle tangent states under **both fermion parity and spatial translation**, and only then take a common subsequence for the local limits and the fixed-band values. Neither averaging changes the energy or any integrated mass test. Both parity sectors remain in the Hilbert space. Translation averaging alone does not imply evenness. The aligned-block estimate (19) of [the arc construction](arc.md) and compactness give a locally normal joining $\chi$ of the two chiral CAR algebras in the parallel frame. Its common color average is invariant at the anchor. The joining is stationary under spatial translations and even, with finite first free energy moments on every fixed local workspace, also for each chiral marginal $\varphi_i$. Write $q_\varphi$ for the canonical symmetric pairing of a state, defined by its natural vector. The mass density has the sign **minus** the real one-leg diagonal of $\chi$, summed over colors and with the prescribed filter. [The chiral variational principle](comparison.md) compares the actual vector-current energy to that of the two canonical joinings of its marginals. That comparison is in the useful direction because the Wigner–Yanase form of a current is twice its second moment minus twice its canonical pairing.

For any joining with these invariance, local normality and moment properties, impose the current measure condition (5) of [the chiral variational principle](comparison.md). It excludes a zero-frequency atom in the charge measure and requires that division by $p^2$ off zero give a locally finite tempered measure. Returning each endpoint rotation gradually to one at spatial infinity then constructs the needed electric action. The arc construction now realizes the joining on ordinary physical circles. This gives a lower bound $e_*$ on its line energy. For an actual tangent limit the lower bound forces the two canonical energies to equal $e_*$ and leaves no electric atom at zero. All inequalities in (11) of [comparison](comparison.md) are equalities. In particular a broad center rotation has limiting character $\zeta^k$ in the reflected pairing, with $\zeta=e^{2\pi i/N}$.

A further domain step is essential. [The mixing lemma](mixing.md) perturbs a minimizing chiral state by randomly rotated compact current unitaries in separated intervals. A color register cancels the response of the constant profile on a rotated interval. The energy comparison therefore bounds the one-sided Wigner–Yanase mixing slope at every finite angle. [The support theorem](support.md) first proves strong reduction of each marginal support by the current groups, using two finite trace windows in the continuous core. Its fixed-point argument then promotes equality of the symmetric current vectors to fixation of the **bounded** current algebra by the joining map. A merely formal unbounded multiplicative-domain argument would not justify that promotion.

Write
$$
 r_j=1-2\tan\!\frac{\pi}{2N}\sin\!\frac{\pi j}{N}.
$$
[The local multiplier theorem](local-operation.md) identifies the largest fermion multiplier of a current-fixing unital completely positive operation with winding coefficient $\zeta^j$ as $r_j$. The operation attaining it on the right of a neutral minimizing canonical joining preserves both energy and current measure. The broad winding and the arc construction give a physical character-$j$ trial, hence $\beta_j\le r_j\beta_0$.

For the converse, [localization](localization.md) proves that the two compressed one-leg fields in the joining have a central mixed CAR matrix of rank at most one. The proof turns asymptotic graded commutation into exact separated commutation using current transporters, then proves that every normalized nonzero combination generates the same currents. On a central piece let the two fields be $a\lambda(\psi),b\lambda(\psi)$ with $a>0$. The two winding phases relative to this representation differ by the physical character. Projection onto an interval factor and the local multiplier theorem give
$$
 0<a\le r_i,\qquad b\le r_{i\pm k}
$$
for some common offset $i$. For $N\ge3$, $r_j\ge0$ and the elementary sine inequality in [the charged bound](charged-bound.md) gives $ab\le r_k$. The canonical pairing of the represented state can be realized at energy $e_*$ by the central restriction argument (16) of [comparison](comparison.md). It thus has response at least $\beta_0$ by the finite polar inequality. Summing the central comparison with the correct mass sign gives $\beta_k\ge r_k\beta_0$. For $N=2$ the current algebra is the even CAR algebra and an odd generating winding changes sign in the other character. The one-leg diagonal is then nonpositive in that character. This proves
$$
 \beta_k=r_k\beta_0\quad(N\ge3),\qquad
 0\le\beta_1\le-\beta_0\quad(N=2).
 \tag{5}
$$
In particular this argument neither presumes an enumeration of physical vacua by the conformal inclusion nor requires absence of additional thermodynamic phases.


**Step 5. Exclude a vanishing response.** The remaining issue is to prove $A_N>0$. This step uses a single ordinary ensemble, with both parities and all electric characters. Neither a neutral minimizing trial nor a particular charged tangent state needs to coincide with that ensemble. It can be read independently of the local multiplier theorem and the selection argument in Step 4.

Use the normalized full ground projector of the continuum circle at each length. The sequence used for local expectations is the differentiability sequence for $v=0$ selected in (1)–(3) of [the vacuum calculation](vacuum.md), followed by a common nested block subsequence. The tilted minimizing sequences for $v\ne0$ compare energy densities only. [The circle stress calculation](stress.md) proves the weak equal-time commutation relations, including the electric logarithmic contact, on a common graph domain. The electric approximation by disjoint cell squares and free transport gives speed at most one. [The vacuum calculation](vacuum.md) uses the energy-weighted commutator matrix of the tilted Hamiltonian $H-vP$ to show that its bulk bottom density is $e_*$ for $|v|<1$. Local variation in the aligned-block limit then gives the forward spectral cone. A sequence of spatially cut off boosts with vanishing vacuum variance gives the Lorentz transformation of translations. For the centered energy and momentum vectors the resulting two-point measure away from $p=0$ has column $(p^2,pE)$ and scalar measure $dp\,d\rho(s)/(2E)$, $E=\sqrt{p^2+s}$. The needed vectors have no invariant component. Neither full Euclidean rotation invariance of spatially dressed packets nor a gap for all excitations is assumed.

[The current comparison](null-current.md) proves a gap for this stress measure. Put $Q_\lambda=\lambda(H+P)/2$ and $K_\lambda=(H-P)/\lambda$ in the bulk representation. At small spatial scale the equal-time right singlet packets generate an isometric free chiral space in the tight spectral limit. The electric commutator identifies the compressed $K$ there with $g^2/\pi$ times the Friedrichs operator of
$$
 t(F,F)=\frac12\int_0^\infty\frac{\|j(p)F\|^2}{p^2}\,dp
       =\sum_{m,n>0}\frac{\langle J_m F,J_n F\rangle}{\max(m,n)} .
$$
This identification uses corrected test vectors cancelling the affine dipole. It does not assume that a formal matrix on finite grades is an operator core. Equations (17)–(21) there show that the weak graph identity already implies a reducing subspace. Current momentum transfer and Sugawara give $t\ge(N/2)P_+^{-1}$ off the chiral vacuum. The scaled stress saturates its free norm in that subspace, while $2Q_\lambda K_\lambda=H^2-P^2$ is exactly invariant. Thus
$$
 \rho([0,Ng^2/\pi))=0 .
 \tag{6}
$$

Now suppose $\beta_0=0$. For every compact real mass packet with one leg of each chirality the finite polar inequality and band monotonicity force the spatial mean in every tangent sequence to vanish. A bounded perturbation of the aligned block density by $1\pm\epsilon$ times a time-smoothed spatial average shows that the square of this mean also vanishes in the limit. In particular each such packet applied to the vacuum has zero spatially invariant projection. [The packet argument](mass-packet.md) extends this to one fixed norm-convergent positive-weight sum $A$ of packets. By (6) a spatial translation plateau, smoothed in time on the scale of the separation, has vacuum norm decreasing faster than any inverse power. It differentiates just the displaced packet. The absence of an invariant projection fixes the integration constant. Fourier extension to a compact interval of strictly positive Euclidean times gives for every $j>0$
$$
 |\langle A(x)\Omega,e^{-\tau H} A(0)\Omega\rangle|
       \le C_j (1+|x|)^{-j}
 \tag{7}
$$
uniformly on that time interval.

For this **same** two-point function, ordinary heat traces give an incompatible lower bound. At fixed spatial current cutoff the paired fermion history is positive. Two independent fermion copies on that same radial bridge and the same current noises bound the relative entropy of its weighting per Euclidean area. In [the gauge calculation](gauge.md) the diagonal contraction of the nonconstant current frame cancels the radial Haar drift. The enhanced local connections in disjoint reset boxes tend under the unconditioned law to independent axial lifts of white curvature. The rotor loop comparison and the entropy bound therefore give a fixed small side length $b$ for which at least $99\%$ of the boxes are good with probability at least $1/2$ in the weighted law. The local regular gauge in a good box is supplied by [Chevyrev, Klose and Mohamed, Theorem 6.1][ckm].

On an invertible history the two-insertion ratio is a positive sum of squared chiral inverse kernels tested on the packet legs. The determinant of the chiral inverse, as a function of its first argument on the torus, has a single pole of order $d$ and hence exactly $d$ zeros. Its normalized scalar Green formula controls the determinant away from small neighborhoods of those zeros, uniformly for long thermal tori. A positive fraction of the displacements $(jb,2b)$ for $r\le j\le2r$ survive both endpoint regularity and the zero test. Holomorphic reproduction in the good boxes transfers the pointwise bound to the fixed bounded operator $A$. The averaged canonical lower bound in (2) of [the packet argument](mass-packet.md) is a positive constant times $r^{-2}$. Its two time offsets keep the Euclidean difference in $[3b/2,5b/2]$.

The current cutoff is removed at fixed lengths. Inverse temperature then goes to infinity on each spatial circle, giving precisely its full ground projector. Finally take the same increasing lengths as in the stress construction. The local real-time limits give the positive-time Euclidean limits by the spectral theorem. This contradicts (7) and proves $A_N>0$. Auxiliary thermal limits occur only in this zero-mass sign argument.

**Step 6. Restore the quantifiers.** Combining (4) with (5) and strictness gives (2) at $g=1$ with (3). There are only $N-1$ positive slopes. For each take an interval on which the corresponding quotient exceeds half its limiting value. Their minimum width can be taken as $\delta_N>0$. The original scaling in Step 1 gives
$$
 D_{N,k}(L;m,g)=gD_{N,k}(gL;m/g,1),\qquad
 T_{N,k}(m,g)=g^2T_{N,k}(m/g,1).
$$
The same $\delta_N,c_N$ work for all $g>0$. In the reference character both differences vanish identically. This completes the proposed derivation of the revised proposition.

## How to check the argument

The central dependency is the equality of chiral and physical energy densities in (11) of [comparison](comparison.md). It needs the physical return construction and the positive operator comparison, but no vacuum gap. The nonzero sign in Step 5 instead uses (19) of [arc](arc.md), the finite polar inequalities and the actual unprojected heat trace. In particular (6) does not follow from the current theory of the conformal inclusion alone. Its proof requires the integrated electric commutator, the exact propagation speed and a common ground representation. The [alternative angular estimate](angular.md) records an unused proposal involving a point mass. That proposal has additional hypotheses and is outside the proof above.

The [upstream revision][review] changed the reference at even rank. The controlling problem text is pinned at the [upstream tree][official], whose problem file was last changed in commit `4d6e859a`. The mathematical target agrees with the local comparator statement after restoring relative links. Earlier notes on this problem supplied the gauge conventions, several variational estimates and distinct conditional reductions. Their conclusions are not treated as independent verification of this manuscript. The [source list](reference.md) identifies the mathematical inputs and the precise roles of the cited results. The accompanying version record distinguishes previous results, bibliographic checks and new claims. No Lean certification or experimental input is assumed.

[official]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/66-adjoint-qcd2-sine-law.md
[review]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/66-adjoint-qcd2-sine-law-review-2026-10-29.md
[ckm]: https://arxiv.org/html/2607.22236v1#S6.SS1

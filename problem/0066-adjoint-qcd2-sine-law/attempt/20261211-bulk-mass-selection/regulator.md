# The specified regulator and its continuum form

This section supplies the fixed-circumference part of the argument, including the reference sector. It uses the coordinates of [the earlier gluing calculation][glue], [finite current estimate][car] and [continuum analysis][cont]. We give the estimates here since all subsequent uses depend on how the two high-frequency subtractions and the center lift are taken. Write $d=N^2-1$, $\kappa=N/2$, $z=\zeta 1$ with $\zeta=e^{2\pi i/N}$. We use the positive quadratic forms of the [revised statement][atlas] on both fermion parities.

**Fixed-circle proposition.** For every $N\ge2$, $m,g,L>0$ the difference in (8) below converges on the full even-$M$ sequence to the spectral difference of the indicated compact-resolvent forms. For their zero-mass counterpart the spectral bottoms in all revised characters agree as in (10). This statement involves neither a thermodynamic limit nor a choice of an interacting vacuum.

## Reduction before any limit

Set $M=2K$, $a_{\rm lat}=L/M$. Fix all links but link zero to one by tree gauge, retaining its holonomy $U$ and simultaneous conjugation. Equivariant vector functions of $U$ with normalized Haar measure give the physical space by Haar invariance. Their bare character is $F(zU)=\zeta^p F(U)$. Put $U=e^{ih}$ in the closed alcove. Restriction to its interior retains the Cartan-neutral fiber and measure $J(h)dh$, up to a normalizing constant, with $J=\prod_{\alpha>0}4\sin^2(\alpha(h)/2)$. No omission of angular electric energy is made by this restriction.

Spread the holonomy by the exact site rotations $\exp(-i b_jh)$ where $b_j=(j-1\bmod M)/M$. This makes each link $e^{ih/M}$. On a physical section the Cartan average of the electric field is the ordinary $h$ derivative. Indeed the tree average adds $\sum_{j=1}^{M-1}(M-j)Q_j^{\mathfrak t}/M$ to the derivative and differentiating the change of frame adds $\sum b_j Q_j^{\mathfrak t}$. The sum is $(M-1)Q_{\rm tot}^{\mathfrak t}/M=0$. On every other color-frequency component the covariant difference has eigenvalue $1-e^{-i(2\pi n+\alpha(h))/M}$. Gauss and Parseval therefore give
$$
 \frac{g^2L}2\int J \|\partial_h F\|^2 dh+
 \int J\sum_{n,\alpha}' c_M(n,\alpha;h)
        \|\mathcal Q_n^\alpha F\|^2 dh,\qquad
 c_M=\frac{g^2L}{8 M^2\sin^2((2\pi n+\alpha(h))/(2M))}.
 \tag{1}
$$
Here the Fourier charges are unnormalized, the colors are an orthonormal weight basis including the Cartan colors with $\alpha=0$, and the prime removes only the Cartan constant. Count $n$ once in $-K<n\le K$. The radial expression and Fourier energies are norms of derivatives applied to a section. One need not commute a differentiated frame through itself as an operator. At a stabilizer no inverse is assigned. These identities on smooth equivariant sections determine the forms by closure.

A coweight shift $h\mapsto h+2\pi a$, $\exp(2\pi ia)=z$, has the exact transition
$$
 F_c(h+2\pi a)=\zeta^p\exp(-2\pi i\sum b_j\,a\cdot Q_j)F_c(h)
 \tag{2}
$$
in the spread frame, with the Weyl rotation if required. This formula uses the honest site lifts. To calibrate the excitation frame, at $m=a_{\rm lat}^{-1}$ the free positive-mass vacuum is the product of filled even-link dimer vacua. At the trivial link the complex mode $(\chi_{2j}+i\chi_{2j+1})/\sqrt2$ has negative coefficient of the number operator. The filled vector is a simultaneous singlet and the endpoint lift gives the vacuum at any link. A generator of the center rotates $N-1$ independent real root planes by $2\pi$ during its path. Its spin lift at one site is $(-1)^{N-1}=\zeta^{s_N}$. The determinant of simultaneous rotations is one. Consequently the link-zero vacuum section has character $s_N$. At every fixed positive mass the fermion gap is at least $\min(m,a_{\rm lat}^{-1})$. Parallel transport of the free vacuum projector in the mass variable commutes with all transitions, including the center pullback. Thus after dividing out the vacuum character the label is
$$
 k=p-s_N\bmod N .
 \tag{3}
$$
This calibrates the actual symmetry on the whole Fock bundle. There is no use of a heavy interacting vacuum argument at small mass.

## Fermions and phases

For a weight $\lambda$ and $n$ in a centered set of $K$ consecutive integers let
$$
 q=(2\pi n+\lambda(h))/L,\qquad
 c_{n,\lambda}=(\chi_{n,\lambda},i\chi_{n+K,\lambda})^t
$$
using the normalized negative-exponent site Fourier transform. The reality relation is componentwise conjugation by $\sigma_3$ at the reflected momentum and weight. Changing representatives gives $c_{n+K}=\sigma_2c_n$. The hopping form obtained by Fourier transformation is
$$
 \frac12\sum c^\dagger
  \left(a_{\rm lat}^{-1}\sin(a_{\rm lat} q)\sigma_3
          +m\cos(a_{\rm lat}q)\sigma_1\right)c .
 \tag{4}
$$
The simultaneous sign reversal of the two coefficients at the artificial edge is precisely conjugation by $\sigma_2$. The two components describe one positive oscillator for each $n,\lambda$, hence exactly the prescribed dimension $2^{Kd}$. In particular the continuum real mass convention is $+i\psi_R\psi_L$. A reversal of both Fourier and weight coordinates has no effect.

Use the fixed massless reference polarization of $\operatorname{sgn}(n)\sigma_3$ and the positive mass convention $\sigma_1$ at $n=0$. In site language this is the two Fermi points, with annihilators $\chi_r$, $1\le r<K$, and a finite Clifford zero factor. At positive mass the changes to (4) are rotations about the $\sigma_2$ axis. For high labels their angles satisfy $|\theta_n|\le C_{L,m}/|n|$ and $|\partial_h\theta_n|\le C_{L,m}/n^2$ uniformly up to the edge, by differentiating the planar angle. On the fixed low labels use continuous choices at positive mass. The one-sided edge representatives are glued by the displayed $\sigma_2$ rule, including the self-reflected label for even $K$. At $n=K/2$ the conjugate is $\sigma_3\sigma_2 c_{n,-\lambda}=-i\sigma_1c_{n,-\lambda}$ and the angle changes sign with $\lambda$, preserving that constraint. At zero mass keep the reference without diagonalizing the low crossings. The change in the high energies is diagonal there. At positive mass the two-spinor eigenspaces lie in a fixed plane, hence the Berry curvature on mass and Cartan parameters is zero. The dimer vacuum has zero Cartan connection by the singlet expectation, so the mass-parallel section used in (3) has zero Cartan connection. Equivalently the spin rotations have generator in the $\sigma_2$ direction, of zero expectation in any of the planar polarizations. The residual connection in (1) in the massive frame is the quadratic lift of the angle derivative.

A possible band-edge charge scalar must be checked because one-site translations are broken by the mass. In the even/odd site basis the free one-particle matrix is completely off diagonal between sublattices, so is its sign when invertible. Every same-site contraction is exactly $\delta^{AB}/2$. Therefore the free expectation of each $Q_j^A$ vanishes, including its Fourier component at $n=K$. The reference zero-mode choice has the same property. This also proves Cartan neutrality of the excitation vacuum.

The finite free energies are $\epsilon(q)=\sqrt{a_{\rm lat}^{-2}\sin^2(a_{\rm lat}q)+m^2\cos^2(a_{\rm lat}q)}$. After subtracting the vacuum scalar at one fixed regular holonomy, the holonomy-dependent difference tends uniformly to the continuum vacuum difference. Here is the band correction. Set $\omega=2\pi/L$, $f(s)=\epsilon(\omega s)$. For $m>0$,
$$
 f''(s)=\omega^2m^2/f(s)^3-(\pi/K)^2 f(s).
$$
In the shifted sum over the $K$ representatives the first term converges by the uniform cubic summable tail. The second has limit $-2\omega$ by the Riemann integral of $|\sin|$. Integrating twice uses evenness at zero and gives the periodic continuum expression. Equivalently the Majorana vacuum term relative to the infinite line is
$$
 \frac m\pi\sum_{l\ge1}\frac{K_1(mLl)}l
           \chi_{\rm adj}(e^{ilh}),
 \tag{5}
$$
by Fourier transforming the second derivative and setting the constant to have zero holonomy-shift average per weight. Here $K_1$ is the modified Bessel function. The line convention fixes only a common scalar. Since $xK_1(x)\le1$, (5) is bounded by $C_N/L$. At zero mass in the **reference** polarization the contribution per weight before subtraction is exactly
$$
 -\frac1{2a_{\rm lat}}\cot(\pi/M)\cos(\lambda(h)/M)
$$
by the sum of the occupied sines, with the zero pair centered. Removing $-M^2/(2\pi L)$ leaves $\pi/(6L)+\lambda(h)^2/(4\pi L)$. The full kinetic form is the two Ramond grades times $2\pi/L$ plus $h\cdot(J_0-\bar J_0)/L$, $d\pi/(6L)$ and $N|h|^2/(4\pi L)$, since the adjoint quadratic trace is $N$. Filling any crossed levels yields the $m=0$ limit of (5). The local kinetic density is the parallel point split with the line singularity removed, as in [stress](stress.md).

## The uniform electric tail at fixed length

Work in the positive-oscillator coordinates, indexed by their centered labels, or in the massless reference at zero mass. Let $\mathcal E$ count occupations with weights $1+|n|$. Pauli filling gives $(1+\mathcal N)^2\le C_N(1+\mathcal E)$ and the excitation energy controls $\mathcal E$ up to fixed constants. The zero-mass holonomy term costs at most $C_L(1+\mathcal N)$. At fixed $m,L$ the angle derivatives converge in Hilbert–Schmidt norm by the preceding bounds. Their quadratic lifts are bounded by $C(1+\mathcal N)$, with tail norm tending to zero relative to $(1+\mathcal E)^{1/2}$. These estimates follow by restricting a pair kernel to exterior powers, where its norm from particle number $j$ to $j\pm2$ is bounded by $C(1+j)$ times the Hilbert–Schmidt norm. The finite low modes and their derivatives converge in the same chart. Thus radial derivative control and occupation control together bound the ordinary weighted first derivatives.

For the electricity one common choice of scalar at cutoff is
$$
 C^{\rm el}_M=\frac{g^2L\kappa d}{8M^2}
          \sum_{-K<n\le K,\ n\ne0}|n|\csc^2(\pi n/M).
 \tag{6}
$$
To see the tail bound write a reference charge for $1\le n\le K$ as a partial number shift, a pair annihilator $r+s=n$, a pair creator $r+s=2K-n$, and terms with a zero leg. This is the expansion of $-if^{ABC}\sum_r\chi_r^B\chi_{n-r}^C/2$. The number part is bounded by $C\mathcal N$, the zero legs by $C$. Each pair support has bounded degree. With $w_r=\min(r,K-r)$ for $0<r<K$, Cauchy–Schwarz against $w_r+w_s$ gives for either pair annihilator
$$
 \|P_n u\|^2\le C(1+\log(2+n))\langle u,(1+\mathcal E)u\rangle .
$$
Indeed $\sum_{r+s=n}1/(w_r+w_s)$ is bounded when $n\le K/2$ and otherwise is bounded by the harmonic sum of the two end regions plus a constant. Reflect to treat the other support. The occupation-weighted sum of pair squares costs at most $C\langle\mathcal E\rangle$ by bounded degree. The creator norm squared is its annihilator norm squared plus the vacuum contraction and a number term bounded by $C\mathcal N$, from the CAR commutator. The contraction is $\kappa n+O(1)$ per color including at the edge, by counting $n-1$ pairs with the two orderings and using $\sum_{BC} f^{ABC}f^{A'BC}=N\delta^{AA'}$. Conjugating by the massive polarization change adds a quadratic with uniformly bounded Hilbert–Schmidt kernel, since the one-particle charge has bounded norm and the rotation differs from the identity with bounded Hilbert–Schmidt norm at fixed $L$. There is no charge scalar by the same-site computation. Thus after subtraction of the contraction the absolute quadratic error per mode is at most
$$
 C\big(1+\log(2+n)+\sqrt{n(1+\log(2+n))}\big)
              \langle u,(1+\mathcal E)u\rangle
$$
including the cross terms with the creator. The same estimate holds for negative modes. For large $|n|$ the coefficient in (1) is $O(n^{-2})$ and its difference from that at $\alpha(h)=0$ is $O(|n|^{-3})$, uniformly in $M,h$. This proves an $o_R(1)(1+\mathcal E)$ centered tail above $R$, uniformly in $M$. No polarizations at different $L$ have been compared here.

In the limit use $c_\infty=g^2L/[2(2\pi n+\alpha(h))^2]$ and the corresponding reference contraction. A fixed finite set containing every soft denominator is kept as positive squares, moving its finite reference subtraction to the scalar. To change angular harmonic subtraction to the local logarithm at scale $g$, include $a L\log(gL/(2\pi))$ up to a fixed multiple of $L$, where $a=g^2\kappa d/(4\pi^2)$. Indeed $\sum_{n>0}\cos(2\pi nx/L)/n=-\log|2\sin(\pi x/L)|$. Only a character-independent scalar is changed. The same argument with a fixed number of fermion copies uses the sum current and the sum of the reference scalars.


## Closed form and convergence of each sector

Identify the finite excitation fibers as subspaces of the continuum Fock fiber by the centered labels, with every omitted positive mode empty. The Cartan constraints intertwine. On each fixed finite particle core the low charges and their adjoints converge. For a fixed shift the reference pair supports are finite at the two Fermi points in the relabeled coordinates, the number shifts converge strongly there, and the remaining polarization corrections converge in Hilbert–Schmidt norm by the summable angle-square bound and the exact edge rule. Weak testing with these adjoints works uniformly on compact interior holonomy patches. All positive soft squares are kept until after the lower-semicontinuity step.

The limiting form has ordinary weighted radial $H^1$, finite $\mathcal E$ moment, and finite positive soft squares as its domain in these coordinates. It is closed by the tail estimate, the derivative bounds, and closure of the multiplication by the positive soft columns (use interior patches and exhaustion). Its core consists of smooth compact-interior finite excitations with the torus constraint. In fact truncate the vector norm first by radial truncation in the fiber, which is a scalar multiplier at each $h$ and has the usual Lipschitz Sobolev chain rule. Cut within distance $\epsilon$ of the walls. The additional derivative cost on a bounded section is $O(\epsilon)$ because $J$ vanishes quadratically at each face. The original positive terms converge by domination. On the remaining compact interior the fixed charges are bounded relative to $\sqrt{1+\mathcal E}$ by the same estimates with fixed shifts. Finite-mode and smooth approximation finish the proof. This also proves that the initial smooth equivariant form at finite cutoff has the asserted closure. No graph-core assertion at a wall is required.

Uniformly at fixed $L,m$ the forms shifted by a sufficiently large constant control a fixed positive multiple of $\|\partial_h u\|^2_{L^2(J)}+\langle\mathcal E\rangle$. Put $\delta=\sqrt J$. The Weyl denominator gives
$$
 \|\nabla(\delta u)\|_2^2
     =\|\nabla u\|_{L^2(J)}^2+|\rho|^2\|u\|_{L^2(J)}^2 ,
 \tag{7}
$$
where $\rho$ is the finite Weyl vector. The identity holds first on the interior core and then by the preceding cutoff. Thus bounded form sequences are precompact by scalar Dirichlet compactness and the finite multiplicity of the occupation spectrum below each bound. The same comparison with the sum of a scalar Dirichlet Laplacian and a positive fraction of the free grade gives finite heat trace for each positive time. Bounded form sequences obey the energy lower bound in the limit by first retaining fixed modes and testing weak derivatives and charge columns in the interior, exhausting the alcove, and finally taking the centered-tail cutoff to infinity. On the core the actual forms converge by the same tail bound. These two arguments also apply to the auxiliary continuum forms with finitely many current squares and the scalar (6) replaced by its continuum analog, for the one- and two-copy heat calculations. Compact form convergence and the heat trace comparison imply trace-norm convergence at positive times, by low spectral truncation and the common summable eigenvalue tail.

For clarity the sectors converge in these very coordinates. At positive mass, after (3), the transition is the ordinary exterior-power lift of the positive-energy map, composed with the affine Weyl pullback on the alcove. A fixed label experiences just a bounded root shift and a Weyl rotation. The phase coming from the lattice origin in (2) tends to one. On the fixed modes the eigenspinors converge, so these unitaries and their inverses converge strongly. To make the same assertion at zero mass conjugate from the excitation frame of any fixed auxiliary positive mass. The planar rotation lifts converge strongly on the finite-particle core by the uniform angle-square tail $O(1/R)$, with the vacuum overlaps taken by continuous rotation. The dimer transport and these rotations have the same connection since the planar generators have zero vacuum scalar. The change of vacuum phase is constant on the alcove. Thus the mass-independent physical center, including its inverse, has the asserted limit on both parities for the full even-$M$ sequence. Fourier projection on each character converges strongly as well.

For recovery on a sector approximate first on the unprojected core, then project. A positive common shift of the form cannot increase under the commuting sector projection. Norm convergence to the chosen sector vector and the lower bound then give recovery. The limiting sector is nonempty by projecting an interior packet whose affine center translates have disjoint supports. Compactness and the variational principle prove convergence of its ground energy after the common subtractions. In particular the required difference at every fixed $L>0$ is
$$
 D_{N,k}(L;m,g)=E_k(L;m,g)-E_0(L;m,g)
 \tag{8}
$$
for the continuum form just described. The constants in (6)–(7) are not assumed uniform in $L$. The uniform extensive estimate is given separately in [the interval construction](arc.md).

## Standard pairing and spectral flow

We describe an ordinary realization of the continuum fiber to record phases needed after the fixed-length limit. Use the one-hand algebra $\mathcal M=\mathcal B(\mathcal F_{>0})\ \overline\otimes\ {\rm Cl}_d$ in the Ramond spin, with both central summands and equal Clifford trace when $d$ is odd. The oscillators use the usual Fock polarization. A zero Majorana is oscillator parity times a zero Clifford generator with square $1/2$. Write $\alpha$ for the full grading. On $L^2(\mathcal M)$ of its semifinite trace, use for a real one-hand field $A$ the two physical fields
$$
 A Z,\qquad i\alpha(Z)A .
 \tag{9}
$$
The graded commutations give the independent CAR, with the opposite hand in the conjugate polarization. This is the full irreducible doubled Clifford representation. In particular the zero Clifford space has dimension $2^d$, and for odd $d$ the grading exchanges the two chiral Clifford summands. The mass contribution on a common real packet is $-A\alpha(Z)A$, the vector current is the commutator, and the free kinetic form is the sum of the two one-hand expectations, with the respective conjugate orientations. Conjugation by a grading-preserving automorphism of the chiral CAR preserving the trace has a canonical standard implementation on this space. It acts correctly on both fields, even when the implementer on one chiral algebra uses a Klein sign. For smooth vector loops this is precisely the exponential of the vector current. The same construction for local projective windings is even on the doubled fields.

There is no undetermined phase of the **revised** center relative to standard implementation. In the fixed Ramond frame the affine change of holonomy is accompanied by the same spectral-flow rotation independent of the interior coordinate, as is clear from (2) and the fixed Weyl representative. Its action on all CAR is fixed by the convergent mode maps. It can differ from the standard implementation only by a scalar. Evaluate it at the regular center-fixed class $h_*$ with equally spaced eigenangles. Take the positive-mass free vacuum there down to zero mass. This vector is fixed by the revised center by (3). All non-Cartan frequencies at $h_*$ are nonzero and the only free zero modes are the Cartan ones. The limiting vacuum in (9) is a positive multiple of the chiral free-ground projection, with the identity on the free Cartan zero part. For example at zero Cartan energy the equations $(\psi_R+i\psi_L)Z=0$ for the empty positive-mass modes read $AZ=\alpha(Z)A$, solved by that projection. The nonzero modes are in their ordinary free ground and the equations select one vector. The standard implementation fixes the same projection, proving the scalar is one. This evaluation is of the continuous fiber rotation, not a point evaluation of a general $L^2$ section.

Ordinary spatial translations in the constant gauge are generated by integer Fourier momenta. Their difference from covariant momenta is $h\cdot Q_{\rm tot}/L$, zero by the residual constraint. Large gauge and center changes of the integer generator also add only a Cartan charge, since the two affine scalar changes cancel. Consequently the physical translations preserve each revised character. This justifies the translation averages used below.

In parallel coordinates on a protected arc one equivalent description of the revised center is $W(k)$ times the inverse of the **local vector winding** with the same adjoint action on the parallel fields, for a path from one to $z$ changing only there. Indeed its change of holonomy is the center translation, and the matter compensators in a smooth reference path chart combine to the standard spectral-flow implementation just identified. One can verify it in the chart with $p_U=1$ over the arc. There the multiplier for $W(k)$ is $\Gamma(p_U^{-1}k^{-1}p_{zU})$, and the local inverse removes the $k^{-1}$ action there. Composition in standard form supplies the phase. Deformation through any other such path adds only an endpoint-one loop to both factors. This is the center convention of [the arc proof](arc.md). The simultaneous inverse convention reverses every $k$ and leaves the sine law unchanged.

## Equality at zero mass

For completeness the periodic one-hand current representation is isotypic of affine highest weight $\widehat\rho$ at level $N$ (all affine Dynkin labels one). In the Weyl–Kac formula the numerator at $\widehat\rho$ is the denominator identity with doubled exponents. Dividing gives
$$
 {\rm ch}\,V_{\widehat\rho}
 =e^{\widehat\rho}\prod_{\widehat\alpha>0}
         (1+e^{-\widehat\alpha})^{\operatorname{mult}\widehat\alpha}
$$
with grade origin chosen at the top. The grade-zero part is the finite Weyl-vector character. The positive-grade real and imaginary roots give exactly the exterior oscillators of the adjoint. At grade zero the spin representation on the adjoint has the same finite-root factors with the remaining Cartan Clifford multiplicity. Taking the two hands and comparing characters in the integrable positive-energy decomposition therefore gives
$$
 (V_{\widehat\rho}\otimes\overline{V_{\widehat\rho}})
                 \otimes\mathbb C^{\,2^{N-1}},
$$
since the full zero dimension is $2^d$ and the two finite Weyl-vector factors have product dimension $2^{N(N-1)}$. The stress is the level-$N$ Sugawara stress, by the conformal embedding (the coset has central charge zero in a unitary vacuum). Thus the entire massless form and the Gauss action are identity on the last factor. The center normalizes the two current factors with an action independent of $h$, and hence is the tensor product of its action on the current and gauge space with a fixed multiplicity unitary, up to opposite scalar choices. The regular class $h_*$ identifies the latter factor exactly. The free ground has dimension $2^{N-1}$ there, so its current part is one-dimensional. The cyclic Weyl permutation on the $N-1$ Cartan creators has eigenvalues $\zeta^j$, $1\le j<N$. The empty Cartan vector has revised character zero and single creators realize every other character. The multiplicity unitary consequently contains every character, up to a common scalar. Each current and gauge eigenvalue occurs in every total sector. In particular
$$
 E_k(L;0,g)=E_*(L)\qquad(0\le k<N).
 \tag{10}
$$
Neither equal degeneracies nor equality of sector heat traces follows from this statement.

[atlas]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/66-adjoint-qcd2-sine-law.md
[glue]: https://github.com/TheorySwampland/adjoint-qcd2/blob/c8a053f53a12750a1249e44a520a13295f7ec73f/research/adjoint-qcd2-sine-law/work/holonomy-gluing.md
[car]: https://github.com/TheorySwampland/adjoint-qcd2/blob/c8a053f53a12750a1249e44a520a13295f7ec73f/research/adjoint-qcd2-sine-law/work/lattice-current.md
[cont]: https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/continuum-limit.md

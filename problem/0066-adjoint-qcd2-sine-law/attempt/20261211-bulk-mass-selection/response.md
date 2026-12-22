# A direct mass comparison at variable physical bandwidth

Here is a version of the tangent argument using the [rational mass rotation][rational] and its [resolvent identity][electric]. It uses a dyadic bound on the **massless** electric field throughout. It needs neither an estimate of a second mass derivative nor a uniform spectral gap. Rescale to $g=1$, $L\ge1$. Put $H_0=H_L(0)$, $E_*=E_*(L)$ in the common conventions of [regulator](regulator.md), and $h=H_0-E_*\ge0$. Use $\mathcal R=h+L$ for a comparison form. By [the stability and trial bounds](arc.md) it controls the massless kinetic occupation $F_0$ up to a constant. The reference grade in a constant Cartan chart satisfies
$$
 \langle1+L_{0,R}+L_{0,L}\rangle\le C L\langle\mathcal R\rangle .
 \tag{1}
$$
The bounded shift of one-particle momenta and Pauli filling justify (1) through the low crossings as well.

## Electric band bound

In angular modes write the physical electric field in the constant gauge with covariant momentum $q=(2\pi n+\alpha(h_{\rm c}))/L$, including the horizontal rotor at zero Cartan momentum. Here $h_{\rm c}$ denotes the Cartan coordinate. For a spectral band $I$ let $\|E_I u\|^2$ mean the sum of its physical $L^2$ column norms with color and the holonomy integral. For $P\ge P_0$ with $P_0$ a large rank-dependent constant,
$$
 \|E_{P\le |q|<2P}u\|^2
 \le C\big(L\|u\|^2+P^{-2}\langle F_0+L\rangle_u\big),
 \qquad
 \|E_{|q|<P_0}u\|^2\le C\langle\mathcal R\rangle_u .
 \tag{2}
$$
Indeed the first band uses $L^{-1}\sum\|Q_nu\|^2/q^2$. Each vector mode is a sum of an annihilating chiral current and a creating opposite current. In an orthogonal real color basis their creation commutator is $\kappa |n|$. For root components one can group the full color column or include the zero-mode commutator bounded by $C\sqrt{1+L_0}$ in expectation. The annihilation sum is bounded by Sugawara and (1), and the central sum by $C L$ after dividing. Equivalently enlarge the positive shell to the corresponding unshifted integer band in all colors. To see the low estimate, above $P_0$ reorder the creation column and subtract the central term. The occupation part costs $C\langle F_0+L\rangle/P_0^2$, and the pair terms on each dyadic shell are bounded by Cauchy–Schwarz between one such occupation column and the full creating one. Their sum is bounded by $C\langle F_0+L\rangle$ since the mixed terms have an extra inverse dyadic frequency. Replacing the denominators by the unshifted ones in the central subtraction costs a convergent $O(\sum_{n\gtrsim L} L/n^2)$, and the possible root commutators are bounded by (1) with the same summable kernel. The subtracted scalar from moving the angular split to fixed physical $P_0$ is $O(L)$ by the logarithm in [regulator](regulator.md). The positive low part is therefore bounded by the total form plus $C\langle F_0+L\rangle$. No inverse at a soft root was used in the estimates.

## Rotation and its electric connection

Let $Q\ge P_0$ and $|t|\le1/4$. In the two-component convention of (4) in [regulator](regulator.md), define
$$
 \begin{aligned}
 f_Q(p)&=\frac p{p^2+Q^2},\qquad
 \eta_Q(p)=1-p f_Q(p)=\frac{Q^2}{p^2+Q^2},\\
 U_{t,Q}(p)&=\exp\left(-\tfrac i2\sigma_2\arctan(t f_Q(p))\right).
 \end{aligned}
 \tag{3}
$$
The same letter $U$ will denote the Fock lift continuous from the identity. The rotation differs from one by a Hilbert–Schmidt operator at fixed $L$, respects the Majorana real structure, and is covariant in the actual momentum. Its normal-ordered generator has zero scalar upon a Weyl or coweight transition. Indeed the difference of the reference polarizations in this comparison is spin-planar in $\sigma_1,\sigma_3$, and its trace against $\sigma_2$ vanishes label by label. This also proves there is no scalar Berry term from the Cartan derivative. Thus one retains the same center and Gauss constraint, including across spectral flow.

Write $E^{(t,Q)}=U_{t,Q}^* E U_{t,Q}$ as a column of derivatives. The difference $B=E^{(t,Q)}-E$ is multiplication by a bounded quadratic CAR field at each point, with the bounds in the parallel frame
$$
 \|B(x)\|\le C|t|/Q,\qquad
 \|B(x+r)-B(x)\|\le C|t|Q^{-1}\min(1,\sqrt{Q|r|}) .
 \tag{4}
$$
Here and below the translated value includes parallel transport. We include the proof because a per-mode bounded error with no spatial modulus would be insufficient. The angular velocity of the rotation in the mass parameter is the constant spin generator times
$$
 \frac12\,\frac{p(p^2+Q^2)}{(p^2+Q^2)^2+t^2 p^2}.
$$
It is a uniformly bounded linear combination of simple resolvents at distances comparable to $Q$ from the real line. This follows by taking the half sum of $p/(p^2+Q^2\pm itp)$ before the factor $1/2$ and factoring the quadratics. For a charge shifting by $q$ the commutator divided by $q$ uses
$$
 \frac{(p+q-z)^{-1}-(p-z)^{-1}}q
       =-\frac1{(p+q-z)(p-z)} .
 \tag{5}
$$
This includes the radial derivative at $q=0$, with its horizontal normalization. There is no central commutator with the vector charge. For nonzero shifts its diagonal trace vanishes, and at zero the spin trace or the Cartan commutator is zero. The electrically differentiated generator is thus a finite sum of products of CAR fields with one resolvent on each leg, including the finite normalization from writing the products in a common order. Conjugate by $U_{s,Q}$ and integrate $s$ from $0$ to $t$. The leg norms are bounded by
$$
 \frac1L\sum_p\frac{1}{p^2+cQ^2}\le C/Q
$$
in square, uniformly on the shifted mesh. The unitary rotations on the legs do not change this estimate. For the increments insert $|e^{ipr}-1|^2$ in this sum. Splitting at $1/|r|$ gives $C\min(1/Q,|r|)$. Multiplying the two leg bounds proves (4), including any contraction scalar. In these conventions the coefficient of the differentiated connection before the outer unitary rotations, up to a common sign, is the quadratic with Fourier terms
$$
 \frac1{2L}\sum_{p,p'} e^{i(p-p')x}
 c_{p'}^\dagger(T^a_{\rm adj}\otimes\sigma_2)c_p
           \frac{k_s(p')-k_s(p)}{p'-p},
 \quad k_s(p)=\partial_s\big(\tfrac12\arctan(s f_Q(p))\big).
$$
The root shift is implicit in the matrix, and the diagonal derivative is supplied by the rotor. Establish this first for each fixed transfer. A generator truncated at angular label $R$ has difference quotients missing an $\ell^1$ tail and a boundary term $O_{n,L}(1/R)$, so the fixed-transfer quadratics converge in CAR norm. The mass rotations themselves converge strongly with adjoints by the angle-square tail, also on fixed number-form tests by the bounded Hilbert–Schmidt change. Conjugate these fixed-transfer formulas and then sum using the full resolvent factorization. This proves the pointwise estimates without requiring pointwise convergence at a moving hard boundary. The Cartan connection uses the same divided difference at zero and the planar trace just noted.

Parseval gives $\|B u\|_{L^2_x}\le C\sqrt L |t|\|u\|/Q$. Averaging the squared increment in (4) over $0<r<1/P$ gives for the shell $[P,2P)$ an additional factor $\min(1,Q/P)$ in the squared estimate, since the averaged $|e^{iqr}-1|^2$ there is bounded below. Pairing shell by shell with (2) gives
$$
 \left|V[U_{t,Q}u]-V[u]\right|
       \le C |t|\frac{1+\log Q}{Q}\langle\mathcal R\rangle_u .
 \tag{6}
$$
The right side includes the square of $B$. Indeed there are $O(1+\log Q)$ low and intermediate shells, and the higher shells sum geometrically. Common vacuum subtractions cancel. This argument compares electric forms only, so the infinite massless kinetic moment of an unrotated massive vacuum is irrelevant. The same estimate holds for $U_{t,Q}^{-1}U_{t,R}$ with the sum of the two errors on the right. Its angular generator is the difference of the generators, and the proof of (4) applies to its two summands with only unitary leg factors changed.

## Comparison of the full forms

Let $M_Q$ denote the physical integrated mass bilinear with real covariant multiplier $\eta_Q$. There is no normal-order subtraction from $M_Q$. Its norm is at most $C QL$ by the trace norm of the multiplier. Write $d_Q=(1+\log Q)/Q$. In the line vacuum convention, for $0<t\le1/4$,
$$
 \left| H_L(t)[U_{t,Q}u]-H_0[u]-t\langle M_Q\rangle_u\right|
 \le C t\,d_Q\langle\mathcal R\rangle_u
          +o_Q(t)\langle\mathcal R\rangle_u ,
 \qquad \lim_{t\downarrow0}o_Q(t)/t=0 ,
 \tag{7}
$$
uniformly in $L$. For the relative rotation, for either sign of $t$,
$$
 \left|H_0[U_{t,Q}^{-1}U_{t,R}u]-H_0[u]
       -t\langle M_R-M_Q\rangle_u\right|
 \le C|t|(d_Q+d_R)\langle\mathcal R\rangle_u+
               C_{Q,R}t^2\langle\mathcal R\rangle_u .
 \tag{8}
$$

Here is a direct kinetic verification. The rotated symbol of the positive-mass Hamiltonian is
$$
 \frac{p+t^2 f_Q}{\sqrt{1+t^2 f_Q^2}}\sigma_3+
 \frac{t\eta_Q}{\sqrt{1+t^2 f_Q^2}}\sigma_1 .
$$
The change of the diagonal excitation coefficient is at most $C t^2 |p|/(p^2+Q^2)$. The error in the second term from $t\eta_Q$ has trace norm $O_Q(t^3 L)$. For the scalar compare with the vacuum at each actual mass. Relative to the polarization diagonal in $p\sigma_3$ the diagonal change per momentum is the even function
$$
 d(p)=\frac{|p|+t^2\operatorname{sgn}(p) f_Q(p)}
                {\sqrt{1+t^2 f_Q(p)^2}}-|p| .
$$
Its total variation is $O(t^2/Q)$ and it is zero at zero. The difference between its shifted mesh sum and its line integral, with the same symmetric large cutoff, is bounded by its total variation per color. The remaining line integral uses $\sqrt{p^2+t^2}-|p|-d(p)$. Its absolute integral is $O_Q(t^2(1+|\log t|))$, by splitting below $t$, from $t$ to $2Q$, and above $2Q$ where the leading $t^2/(2|p|)$ cancels. In fact, writing $\Delta=\sqrt{p^2+t^2}-|p|$, the scalar per weight is
$$
 -\tfrac12\big(\sum-L\int dp/(2\pi)\big)d
       +\tfrac L{4\pi}\int(\Delta-d)\,dp ,
$$
since the change of the vacuum term is $-\tfrac12(\sum-L\int dp/(2\pi))\Delta$ and changing back to the reference polarization adds $\tfrac12\sum(\Delta-d)$. The differences of sums and integrals use the common symmetric cutoff. This proves the required scalar estimate by the Majorana half sum with infinite-line subtraction. Zero modes are retained in the bilinear, rather than differentiating their separate minimum eigenvalues. This calculation is equivalently the difference of the periodic Fourier sums (5) of [regulator](regulator.md) and the corresponding normal-ordering changes. For (8) the angles differ by $O_{Q,R}(|t|(1+|p|)^{-3})$ at infinity. The off-diagonal linear term is $t p(f_Q-f_R)=t(\eta_R-\eta_Q)$, and the remaining change is trace class of norm $O_{Q,R}(t^2 L)$. There is no change of line scalar for (8).

At each fixed $L$ the first rotation takes the massless free form domain onto the mass-$t$ domain. Indeed its residual angle from the exact high-momentum diagonalization is $O_{Q,t}(|p|^{-3})$, with energy-weighted Hilbert–Schmidt tail. The low part is finite-dimensional. The bounded radial derivative and soft-column differences in (4)–(5) preserve the other form conditions in both directions. In (8) the domain is unchanged. Thus (7)–(8) hold on the common reference form domain by approximation. No change has been made in the physical Hamiltonian.


## Ordered response and tangent class

**Mass proposition.** Under the fixed-circle and length propositions, the bulk right derivative in character $k$ at zero mass equals the minimum of (9) on the corresponding tangent class. Its value is finite. The comparison uses (1)–(8) at $g=1$ and the massless equality of spectral bottoms. No charged-profile or strict-sign claim enters this step.

A tangent sequence in character $k$ consists of normalized states with $L\to\infty$ and $\langle h\rangle/L\to0$. Average in both spatial translation and fermion parity before selecting the locally convergent subsequence. Both operations preserve the energy and the integrated band tests on each character. Let the mass response of a cluster point be
$$
 f=\lim_{Q\to\infty}\lim_{L\to\infty} L^{-1}\langle M_Q\rangle .
 \tag{9}
$$
Here the inner limit is on the realizing subsequence, and one may take increasing integer bandwidths. The limit is well defined whenever the individual band values converge. In fact apply (8) with both signs and use the variational lower bound $E_*$. First let the excess density go to zero at fixed $Q,R,t$, then let $t$ go to zero. This gives on every tangent sequence
$$
 \limsup_{L\to\infty} L^{-1}
   |\langle M_Q-M_R\rangle|
       \le C(d_Q+d_R).
 \tag{10}
$$
This includes arbitrary ensembles. In particular the errors after taking the band limit are uniform in the class. All responses are finite with a common bound by choosing one fixed band. Translation-averaged sequences have normal anchored limits by (19) of [arc](arc.md).

To verify the meaning of (9) in such a limit, let $b_Q$ be the real line packet with multiplier $\widehat b_Q=\sqrt{\eta_Q}$ (Fourier transform without prefactor). Its inverse transform is proportional to $QK_0(Q|x|)$ by the elementary Gaussian integral representation. It is in $L^1\cap L^2$, with only a logarithmic singularity at zero and exponential tails. Integrating all translates of the transported packet in the holonomy frame factors the band operator exactly, by the twisted Fourier series of its periodization. Truncate the packet to a compact interval first. The normalized CAR error is uniformly small in the large-length limit by the $L^2$ norm and the exponentially decreasing images, and smooth approximation on that interval has the same property. Thus the inner limit in (9) is precisely the color sum of the real one-pair expectations. In the convention (9) of [regulator](regulator.md) this is **minus** the reflected diagonal. All packet assertions in this attempt can use this positive monotone band, with $1-\sqrt{\eta_Q(p)}\le C|p|/Q$.

Define $\beta_k=\inf f$ over all these tangent limits. Diagonal selection and (10) also give attainment. The degeneracy and the real-length limits of [regulator](regulator.md) and [arc](arc.md) give
$$
 \lim_{t\downarrow0}\frac{e_k(t)-e_*}{t}=\beta_k.
 \tag{11}
$$
For the upper bound use the rotation in (7) as a trial on a sequence for (9). Take the length limit, divide by $t$, let $t\downarrow0$ at fixed $Q$, and then use (10) and the infimum. For the lower bound fix $Q$ first. Along any $t_j\downarrow0$ choose $L_j\to\infty$ long enough that both ground densities differ from their length limits by $o(t_j)$. Pull a massive minimizing state back by $U_{t_j,Q}$. The bound $\|M_Q\|\le CQL$, (7) and comparison with a massless minimizing trial show that its massless excess density is $O_Q(t_j)+o(t_j)$. The term proportional to $h$ on the right of (7) is absorbed for small $t_j$. Thus it is a tangent sequence. Its fixed-band liminf is at least $\beta_k-Cd_Q$ by subselection and (10). Now (7) gives the lower bound up to $C'd_Q$, which vanishes as $Q\to\infty$. This argument uses actual bulk energies at each positive mass. It does not differentiate the minimum at finite length.

## Polar comparison

For a homogeneous Hilbert–Schmidt amplitude $Z=UP$ in [regulator](regulator.md), with $P=|Z|$, $D=|Z^*|$, the two moduli are positive neutral amplitudes. Indeed the phase of the charge is removed by functional calculus of the standard action. They satisfy
$$
 H_0[P]+H_0[D]\le2H_0[Z].
 \tag{12}
$$
The summed kinetic one-hand expectations are unchanged. For any differentiated electric motion the amplitude is translated in the holonomy and transformed by a grading-preserving trace automorphism. The two-modulus inequality for any pair $X,Y$,
$$
 \||X|-|Y|\|_2^2+\||X^*|-|Y^*|\|_2^2\le2\|X-Y\|_2^2 ,
$$
follows by applying the self-adjoint Hilbert–Schmidt absolute-value contraction to the two off-diagonal self-adjoint dilations. The latter contraction follows by integrating $(|x|-|y|)^2\le(x-y)^2$ against the two spectral resolutions. Difference quotients give the radial or smooth mean inequality. Apply it also to the real and imaginary Hermitian current directions of every positive square in (1) of [regulator](regulator.md), then remove the common scalar. This proves (12) on the form domain. In particular the two moduli of every tangent ensemble are neutral tangent ensembles.

For a real one-leg field $A$, the diagonal on $Z$ has absolute value at most
$$
 \tfrac12\left(\|P^{1/2} A P^{1/2}\|_2^2+
                       \|D^{1/2} A D^{1/2}\|_2^2\right).
 \tag{13}
$$
This is ordinary Hilbert–Schmidt Cauchy–Schwarz after moving the two polar factors to the same side, and $\alpha(Z)=\pm Z$ only changes a sign. Decompose mixed states into parity and character before using it. Hence $\beta_0\le0$, the neutral minimum can be approached by positive amplitudes, and $\beta_k\ge\beta_0$. In particular for any tangent sequence without a prescribed character the negative of its positive diagonal cannot be below $\beta_0$. Equations (10), (12) and (13) supply exactly the finite polar test and the uniform band comparison used in [the packet argument](mass-packet.md).

[rational]: https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/bulk-mass-bound.md
[electric]: https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/electric-mass-response.md

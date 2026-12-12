# A chiral variational principle on the line

We give an alternative to the block purification, polar iteration and infrared-tightness inputs of the earlier analysis. The key is to realize a line joining with finite inverse-square current measure on a long **ordinary physical** circle. The endpoint electric action is recovered by a gradual return at infinity. There is no assumption of a known infrared vacuum list. In the following $g$ is fixed, and the response convention is that of [the mass comparison](response.md), rescaled if necessary.

## Joining and energy

Write $F$ for the quasilocal chiral field algebra on the real line, with the locally normal interval completions, $B$ for its current subnet. All states below are even, translation invariant and invariant under anchor color unless specified otherwise. For a doubled even state use the grading implementer $\Pi$ in its GNS representation, fixing its cyclic vector. A left copy $l(x)$ and a commuting anti-representation $r(y)$ of a single chiral algebra can be used. In the convention of (9) of [regulator](regulator.md) the physical reflected operator for homogeneous label $y$ is
$$
 \Theta(y)=i^{|y|} r(y^*)\Pi^{|y|},
 \qquad \chi(x,y)=\langle l(x)\xi,r(y)\xi\rangle .
 \tag{1}
$$
Indeed undoing the displayed twist makes the two actions commute and reverses order on the right, by the CAR. The grading implementer can be chosen to fix the cyclic vector also for an ensemble from an odd amplitude. On that summand undoing the twist then contributes the grading of the right label. This is exactly the sign in the mass diagonal of [response](response.md). Use $\varphi_1,\varphi_2$ for the two marginals.

For a normal state on a von Neumann algebra, with natural vector $\xi_\varphi$, set
$$
 q_\varphi(x,y)=\langle x\xi_\varphi,\xi_\varphi y\rangle
     =\langle h_\varphi^{1/4}x h_\varphi^{1/4},
             h_\varphi^{1/4}y h_\varphi^{1/4}\rangle,\qquad
 \mathcal E_\varphi(S)=2(\varphi(S^2)-q_\varphi(S,S)).
 \tag{2}
$$
Use the enveloping algebra for a state on $F$, restricting to the central support of that state before taking affiliated current generators. Indeed the representation of a locally normal state is locally normal on its cyclic space. Matrix elements on local vectors are evaluated in a larger interval and are normal there, and those vectors are dense. Thus all local unitary groups are strongly continuous on this central part, which contains the full inner orbit. For two states use the join of their central supports. We never need strong continuity in a singular representation of an interval algebra. The last formula holds for Hermitian $S$ of finite second moment by spectral truncation. Equivalently $\mathcal E_\varphi(S)=\|S\xi_\varphi-\xi_\varphi S\|^2$. The canonical joining uses $\xi_\varphi$ on standard space with left and right multiplication and the twist (1). Its two current marginals coincide.

The following facts specify the inequalities used here.

* A joining is separately normal on the two marginal support corners $M_i=p_iF^{**}p_i$ with $p_i=s(\varphi_i)$. Every positive slice of norm-bounded argument is dominated by the corresponding multiple of the marginal. On the cyclic left marginal subspace the compressions of the right operators lie in the commutant. The commutant in standard form is the right anti-representation, so this compression gives a normal UCP map $\mathcal J:M_2\to M_1$, with $\varphi_1\mathcal J=\varphi_2$ and
    $$
    \chi(x,y)=q_{\varphi_1}(p_1xp_1,\mathcal J(p_2 y p_2)).
    \tag{3}
    $$
    More explicitly one first extends the commuting representations to the bidual. Both support projections fix the joint vector, so both entries compress in the expectation. The cyclic space of the compressed left corner is its faithful standard GNS space. Compression of a commuting right representation there is completely positive on the opposite algebra, yielding complete positivity of $\mathcal J$. Interchanging sides gives the symmetric adjoint map.
* Consequently $|\chi(x,y)|^2\le q_{\varphi_1}(x,x)q_{\varphi_2}(y,y)$. For detail the compression map is contractive for each of the two endpoint norms $\varphi_i(x^*x)^{1/2}$ and $\varphi_i(xx^*)^{1/2}$ by Schwarz and preservation of the state. Interpolation at $1/2$ gives the symmetric norm in (2). More explicitly in a faithful corner,
    $$
    q_\varphi(x,x)=\pi^{-1}\int_0^\infty t^{-3/2}
       \inf_y\{\varphi(yy^*)+t\varphi((x-y)^*(x-y))\}\,dt .
    $$
    Indeed $\varphi(yy^*)=\|\Delta^{1/2}y\xi\|^2$ and $M\xi$ is the Tomita core. Minimizing by spectral calculus and integrating gives $\|\Delta^{1/4}x\xi\|^2$. Substitute $\mathcal J(y)$ as competitors at $\mathcal J(x)$ and use Schwarz with state preservation. Compression to supports in (2) is automatic. Hence, for a common real smooth current $S=J(f)$, the vector charge $\mathcal Q(f)=l(S)-r(S)$ satisfies
    $$
    \|\mathcal Q(f)\xi\|^2\ \ge\
          \tfrac12\big(\mathcal E_{\varphi_1}(S)
                          +\mathcal E_{\varphi_2}(S)\big).
     \tag{4}
    $$
* Restricting a state along a channel that intertwines the specified unitary orbits decreases $\mathcal E$ for their generators. Mixtures give the corresponding convexity. One proof uses the formula for standard affinity
    $$
    \langle\xi_\varphi,\xi_\psi\rangle=
       \pi^{-1}\int_0^\infty t^{-3/2}
       \inf_x\big\{\varphi(xx^*)+t\psi((1-x)^*(1-x))\big\}\,dt .
    $$
    This is the parallel-sum formula of [Pusz–Woronowicz][pw], obtained by the scalar square-root integral in the relative modular calculus. For nonfaithful states, put $p_\psi=s(\psi)$. Replacing $x$ by $xp_\psi$ preserves the $\psi$ term and decreases the other one. On $x\xi_\psi$ the relative Tomita operator has squared norm $\varphi(xp_\psi x^*)$. Thus by closure the infimum is the expectation of $t\Delta_{\varphi,\psi}(t+\Delta_{\varphi,\psi})^{-1}$ on $\xi_\psi$. Integration gives the positive square root, with expectation $\langle\xi_\psi,\xi_\varphi p_\psi\rangle=\langle\xi_\psi,\xi_\varphi\rangle$. The infimum and Schwarz give the channel inequality. For mixtures the infimum of the average bounds the average of the infima from below. Expand the affinity with the unitary conjugate to second order at zero using the finite generator moment. The coefficient of minus one half the squared parameter is precisely $\mathcal E$. If the ordinary second moment is unchanged, the corresponding $q$ diagonal increases. Subnormalization is allowed by homogeneity.

Let $S(f)$ use real Lie-algebra-valued profiles and let a line joining have bounded local free first moments in fixed-size windows. These imply local current second moments by [the workspace estimate](arc.md). Conversely the canonical joining of a chiral state with these free moments has such local normal representations on the two hands. Indeed the expected sum of the two local free occupation forms is the sum of their marginal values. Complete each hand with an independent auxiliary outside the tested interval as in the workspace argument. The joint high-occupation tail tends to zero, proving normality of the two-hand restriction by Fock truncation. Separate local normality alone would not imply this assertion for arbitrary factor pairs.

By stationarity and color invariance define the positive current measure $\nu_\chi$ using the Fourier convention $\widehat f(p)=\int e^{-ipx}f(x)\,dx$ and the following identity for a unit real color $a$.
$$
 \|\mathcal Q^a(f)\xi\|^2=\int |\widehat f(p)|^2\,d\nu_\chi(p).
$$
The real quadratic form determines the even measure. Polarization in color gives the sum over color components since the adjoint is irreducible with no invariant alternating form. This is the positive distribution representation of translation-invariant quadratic forms, using the local smooth continuity from the moment bounds. Write $\nu_\varphi$ for the measure of the canonical joining, so the left side is $\mathcal E_\varphi(J^a(f))$. By (4), $\nu_\chi\ge(\nu_{\varphi_1}+\nu_{\varphi_2})/2$ as measures. We use the condition
$$
 \nu_\chi(\{0\})=0,\qquad d\tau_\chi=p^{-2}\,d\nu_\chi\quad(p\ne0),
 \qquad \tau_\chi(\{0\})=0 ,
 \tag{5}
$$
where $\tau_\chi$ must be locally finite and tempered. The zero convention is essential. Denote by $k_i$ the mean free chiral energy relative to the line vacuum. For a real even compact smooth mollifier $b$ of integral one define
$$
 e(\chi)=k_1+k_2+
 \lim_{\epsilon\downarrow0}
 \left(\frac{g^2d}2\int|\widehat b(\epsilon p)|^2\,d\tau_\chi(p)
                  -a\log(1/(g\epsilon))-c_b\right),
 \quad a=\frac{g^2\kappa d}{4\pi^2}.
 \tag{6}
$$
Use the same scalar convention as [stress](stress.md), and write $e_{\rm ch}(\varphi)$ for the canonical value. The existence of the finite part in (6) will follow from (5) and the local electric identity, without requiring any asymptotic expansion of a specific ground state's two-point function.

## Finite electric transport on a line state

For compact $SU(N)$ loops the smooth vector current action exists by local normality, and has zero level. For a path $k$ equal to one before and $v$ after its compact region of change, append a return from $v$ to one on $[D,2D]$, and use $W_D(k)=\Gamma(k_D^{-1})$. We claim the strong limit
$$
 W(k)=\lim_{D\to\infty} W_D(k)
 \tag{7}
$$
exists in the cyclic doubled CAR space. Start with a return along one fixed logarithm of $v$. For two sufficiently large $D,D'$ the quotient is the exponential in that same color direction with the difference of the two return profiles. Its norm difference from identity on $\xi$ is at most the norm of the current on that profile. Its square is bounded by a constant times
$$
 \int|\widehat b_0(Dp)-\widehat b_0(D'p)|^2\,d\tau_\chi(p)
$$
for the unit return derivative $b_0$. This tends to zero by (5). The quotients are outside any fixed test support for large scales, hence the estimate gives strong convergence on the dense local orbit. The inverse works as well. Any two smooth return paths at the same scale differ by a rescaled compact loop. Such a loop is a finite product of exponentials of smooth compact profiles, by simple connectedness of $SU(N)$, smooth null homotopy and subdivision near the identity. Split Lie coordinates in a small chart into the fixed one-direction exponentials. For each rescaled profile the same estimate tends to zero by the absence of the atom in (5). Telescoping the unitaries proves independence, and in particular proves (1) of [arc](arc.md) by taking products and color conjugates at equal $D$. Total color has the ordinary state-preserving implementation with trivial center. The physical center comparison below concerns the extra winding, not that constant action.

For $k(y)=\exp(it A\int_{-\infty}^y b_1(x)dx)$ choose the same direction for the remote return. Here $b_1$ is any compact smooth test. The one-parameter limit is strongly continuous by the estimate on $\xi$ and the explicit action on local CAR. The difference of the two finite-scale actions on $\xi$, divided by $|t|$, has the same vanishing bound as above. Thus their derivatives on $\xi$ converge to the derivative of the limit, giving
$$
 \|E^a(b_1)\xi\|^2=\int|\widehat b_1|^2\,d\tau_\chi ,
 \qquad E^a(f')=-\mathcal Q^a(f).
 \tag{8}
$$
General bounded smooth families with fixed compact regions of variation obey the same estimates by decomposing a Lie-algebra path into coordinates near the identity, allowing constant tails. This gives the weak first derivatives needed in (12)–(16) of [arc](arc.md). To justify differentiation of finite products on the vector, changes of a path at fixed parameter are right-translated to the identity by (1), and the smooth logarithmic variations have a first-order expansion in each coordinate with the error bounded in the seminorm of (8). Products of the strongly continuous corrections have the usual derivative on this common vector. The paired action on compact smooth current loops equals its local CAR implementation by construction.

The identity (4) of [arc](arc.md) now holds on the line, with (8) for the fixed mean. Its fixed-workspace proof gives the finite part in (6) after integration against any unit-integral spatial weight, which by stationarity is exactly the displayed quantity. Apply the one-arc construction to an interval growing to the line. The resulting ordinary physical circles have mean energy tending to (6), and their spatially averaged finite-band tests tend to the given joining by interior preservation and the packet approximation in [response](response.md). In particular
$$
 e(\chi)\ge e_*,\qquad e_{\rm ch}(\varphi)\ge e_* .
 \tag{9}
$$
This holds whenever the respective data satisfy (5) and the stated local free moments. At equality these are genuine tangent sequences. Whether or not the sector is specified, their limiting response is bounded below by $\beta_0$ by (12)–(13) of [response](response.md).


## Equality and absence of a residual constant field

Average an actual tangent sequence under parity and spatial translation, then choose a locally convergent subsequence and take its color-invariant anchored limit $\chi$ by [arc](arc.md). For each fixed compact $b_1$ the sum over colors of the squares of the electric averages is a local positive operator. Its bounded spectral truncations are covered by the local identifications in [stress](stress.md) and [arc](arc.md). At finite length its expectation per color is
$$
 \int|\widehat b_1|^2\,d\tau_L .
$$
Indeed translate the smearing around the circle with parallel color transport, contracting color, and use Parseval in the constant gauge. For each $h_{\rm c}$ the frequencies are $(2\pi n+\alpha(h_{\rm c}))/L$, the weights are the corresponding squared electric amplitudes divided by $dL^2$ in unnormalized Fourier coordinates, and the Cartan constant includes the horizontal rotor. Explicitly, before symmetrization,
$$
 \tau_L(I)=\frac1{d L^2}\sum_{n,\alpha}\int J(h_{\rm c})
   1_{\{q\in I\}}\,\|\widehat E_n^\alpha \xi_L(h_{\rm c})\|^2\,dh_{\rm c},
 \quad
 \widehat E_n^\alpha \xi_L=
 \begin{cases}
 L(-i\partial_{h_{\rm c}})^\alpha \xi_L &\text{constant Cartan},\\
 \mathcal Q_n^\alpha \xi_L/(iq)&\text{otherwise}.
 \end{cases}
$$
Rotations to the common color basis are applied on the left after the field acts on the vector. Within each weight the frequency differences are $2\pi(n-m)/L$, so the spatial average removes off-diagonal terms. There is no derivative of a zero-mode multiplier. Equivalently the measure has total mass on each band equal to the band norm squared in (2) of [response](response.md) divided by $dL$. Across the base point use the residual-invariant periodic covariant field. The two descriptions agree first on smooth sections and then for finite-energy smears. Real tests may always use symmetrized measures. This computation is for the original ensemble without merging any marginal density.

Take a further subsequence on which the mean kinetic energies converge and $\tau_L$ converges vaguely to $\tau$. By (2) of [response](response.md) these measures have bounded mass on compact sets and uniformly bounded mass on each high dyadic shell. Thus fixed Schwartz weights pass to the limit. For a compact $f$ use (8) in the form of the local Gauss identity for $b_1=f'$ and lower semicontinuity of the square in the local normal limit. It gives $\nu_\chi\le p^2\tau$. This deduction only needs real tests since the measures are even. It extends to Schwartz Fourier tests by cutting off the inverse transforms and using the upper bound. In particular (5) holds, $\tau_\chi\le\tau$, and both marginal canonical measures have (5) by (4). The kinetic expectations of $\chi$ are bounded above by the corresponding limits, by local lower semicontinuity of the free stress on nonnegative squared spatial weights. One justification is the positive occupation sum with smooth cutoff equal to the square root of that weight and with its finite vacuum constant restored, as in (5) of [localization](localization.md).

We record the ultraviolet detail in passing from $\tau$ to the total energy. At fixed large $P$ the electric sum with $|q|>P$ after its central subtraction, **per length**, has error bounded by
$$
 C\left(P^{-2}\,\langle F_0+L\rangle/L+
               P^{-1}\sqrt{\langle F_0+L\rangle/L}\right)+O(1/(PL)).
 \tag{10}
$$
This is the creation/annihilation proof of (2) of [response](response.md) keeping the starting shell $P$. In a root basis the zero-mode commutator has coefficient per length $C/n^2$. Its absolute sum above $PL/(2\pi)$ is bounded by $C\sqrt{\langle1+L_0\rangle}/(PL)$ **per length**, which already fits (10). The bounded covariant shift in the central term costs $O(1/(PL))$. The estimate holds with any bounded multiplier of the squared amplitudes, using the corresponding weighted central term. For a sharp band boundary one may enlarge by a fixed number of lattice indices for the occupation estimate. In the central term use the same shifted boundary or a smooth spectral split. In particular the estimate applies to both the full tail and its mollified version.

The reference scalar is $-a\log|2\sin(\pi x/L)|$ after summing over colors and including $g^2/2$. With the same subtraction as [regulator](regulator.md), replacing point splitting by the $b_\epsilon$ average changes this scalar by the universal $c_b$ convention and $O(\epsilon^2/L^2)$ once the logarithm is removed. Shifting the multiplier of a high central mode from $2\pi n/L$ to $q$ costs $O(\epsilon/L)$ after summing. The derivative of the squared multiplier vanishes linearly at zero and decays rapidly at infinity. At low frequencies the difference of the raw multipliers from one is $O((\epsilon P)^2)$ and (2) controls the low raw measure at fixed $P$. Equivalently apply the centered estimate (10) to the difference of multipliers above $P$ and retain the reference scalar explicitly. Taking $P$ large and then $\epsilon$ small proves that the subtracted mollifier error tends to zero uniformly on the bounded-density sequence. It follows that (6) with $\tau$ and the limiting kinetic means equals $e_*$. This conclusion does not assert continuity of unbounded local moments under weak convergence.

Consequently
$$
 e_* \ \ge\ e(\chi)\ \ge\
      \tfrac12\big(e_{\rm ch}(\varphi_1)+e_{\rm ch}(\varphi_2)\big)
       \ \ge\ e_* .
 \tag{11}
$$
The middle inequality follows from (4)–(6), retaining all positive measure differences through mollification. All inequalities are equalities. Fatou on the nonnegative differences shows that $\tau=\tau_\chi=(\tau_{\varphi_1}+\tau_{\varphi_2})/2$, including at zero. Thus no kinetic energy was lost, there is **no electric atom at zero**, and (4) is equality for every real current packet. This proof does not assume that every limiting electric variance is determined by the divergence before comparing with the physical infimum. In particular for any fixed smooth $b_0$ of integral one
$$
 \lim_{D\to\infty}\lim_{L\to\infty}
   \sum_a\|E^a(D^{-1}b_0(\cdot/D))\xi_L\|^2=0 .
 \tag{12}
$$
Ensemble norms in this formula denote sums with the actual probabilities. The argument applies simultaneously to any finite list of tangent sequences after subselection.

## Winding and the upper trial

Choose a path $k_D$ rising from $1$ to $z$ on a region of scale $D$ in one fixed Cartan direction with derivative profile as in (12). Denote its local chiral winding by $u_D$, with the convention that its graded adjoint action realizes $k_D^{-1}$. Put $q=|u_D|$, $V_D=i^{-q}l(u_D)\Theta(u_D)$. The vector winding $V_D$ is the standard paired implementation $Z\mapsto u_D\alpha^q(Z)u_D^*$ in (9) of [regulator](regulator.md). Thus $\chi(u_D,u_D)=\omega(V_D^*)$ by (1), since $\Pi\xi=\xi$. With the revised center $C=W(k_D)V_D^*$, on a finite character-$k$ vector $V_D^*\xi_L=\zeta^k W(k_D)^*\xi_L$. In particular $|\chi_L(u_D,u_D)-\zeta^k|\le\|(W(k_D)-1)\xi_L\|$. The $\alpha$ factor compensates the grading sign of a localized odd winding on the exterior fields. The phase of the paired product is fixed by standard implementation. Choose the orientation so the charged expectation tends to $\zeta^k$. All later formulas are invariant under reversing this convention.

By (12) the finite flow $W(k_D)$ differs on the state vector from the identity by a norm tending to zero, in the indicated order. Use the calibrated quotient of [regulator](regulator.md) at each finite length before taking the fixed-$D$ limit. This proves
$$
 \chi(u_D,u_D)\longrightarrow\zeta^k .
 \tag{13}
$$
In particular by (3) each marginal satisfies $q_{\varphi_i}(u_D,u_D)\to1$. Any fixed winding $u$ of the same orientation obeys $u_D=x_Du$ with $x_D\in B$ a current unitary up to scalar, since their ratio is a liftable smooth loop. These facts replace the earlier separate radial-transport estimate.

For a neutral minimizing tangent sequence choose positive amplitudes by (12)–(13) of [response](response.md). Its marginals are equal, say $\varphi$. Its canonical joining has energy $e_*$ by (11). Its response is at most $\beta_0$ by (3) and the negative mass sign on each real packet, and at least $\beta_0$ by (9). Thus the canonical joining already attains $\beta_0$. It has the neutral broad-winding value by (13).

Let $P_j$ be the operation in [the local multiplier theorem](local-operation.md) realizing $t_{\rm adj}=r_j$ and $t_J=\zeta^j$ on the line, fixing the current algebra pointwise. Use it on the right of the canonical joining, giving
$$
 \chi_j(x,y)=q_\varphi(x,P_j(y)).
 \tag{14}
$$
This is a state by the even CP extension to the graded product. Explicitly, on $F\odot F^{\rm op}$ use $x\otimes y^{\rm op}\mapsto\langle\xi,l(x)r(P_j(y))\xi\rangle$. Positivity on squares follows from positivity of the matrix with entries $r(P_j(y_j y_i^*))$ commuting with the left action. Both represented algebras are bounded in the resulting GNS construction, giving a state on the maximal product. Joint grading invariance gives a parity implementer fixing the vector. Twist back by (1). This proof requires no spatial tensor splitting of the two local type-III algebras. If the generator realizes the conjugate simple current in the convention of the local multiplier theorem use $P_{-j}$ in place of $P_j$. Its chiral free moments agree with the originals since stress belongs to the fixed current algebra. The vector current measure is unchanged, including cross terms by spectral truncation. Hence $e(\chi_j)=e_*$. For these states the operators (7) are constructed from compact loops. Their broad actions tend to the identity on the cyclic vector by (8) and (5), and $\chi_j(u_D,u_D)\to\zeta^j$ by the current multiplicative domain. The quotient of $W(k_D)$ by the local vector winding is independent of $D$ by the endpoint-one relation. It commutes with the CAR, since the two actions are identical there. Its expectation has modulus one with the prescribed phase, so it acts by the corresponding character on the entire cyclic representation. The orientation can be checked on (13) or conjugated throughout. The physical reclosure (9) is therefore in character $j$. The mass diagonal on every real packet is multiplied by $r_j$. This proves
$$
 \beta_j\le r_j\beta_0 .
 \tag{15}
$$
This upper trial requires no representation of the full CAR through a puncture or independent gauge action on cut ends of an induced sector.

## Canonical comparison on a central part

We record one further consequence to use with the normalized field in [localization](localization.md). Let $\varphi$ minimize $e_{\rm ch}$ as above and suppose its support $p$ reduces $B$. Let $e$ be a translation-, color- and parity-invariant central projection of $pF^{**}p$ with $t=\varphi(e)>0$. On this corner take any covariant parity-preserving locally normal unital representation $\lambda$ of $F$ agreeing with the current representation $b\mapsto epb$. Write $\sigma=\varphi\circ\lambda$. Then
$$
 e_{\rm ch}(\sigma/t)=e_* .
 \tag{16}
$$
Indeed the canonical energy forms on current generators split additively over the two central parts of the faithful corner, since the support reduces the actual current unitaries. Pulling the first part through $\lambda$ can only decrease each $\mathcal E$ by the channel inequality, and its ordinary stress expectation is unchanged. On the complementary part use the state $x\mapsto\varphi((p-e)pxp)$ on $F$. Its support is $p-e$, reducing the currents. This operation also preserves the split current forms, by the support formula (2). Both states have finite local free moments by (5) of [localization](localization.md) on each smaller interval, and the summed current measures are bounded by the original. Thus (5) holds for each. After normalization their weighted energy sum is at most $e_*$ by (6), while each energy is at least $e_*$ by (9). This proves (16), omitting the second part when $t=1$. Its canonical response is at least $\beta_0$ by the unconditional polar comparison. No normal extension from an assumed dynamical phase space is used.

[pw]: https://doi.org/10.1016/0034-4877(75)90061-0

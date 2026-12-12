# Charged lower bound from the thermodynamic joining

**Scope.** Under the explicitly listed earlier analytic inputs we obtain
$$
 \boxed{\ \beta_k=r_k\beta_0,\quad
 \alpha_{N,k}=\frac{2(-\beta_0)}{g}\tan\!\frac{\pi}{2N}\sin\!\frac{\pi k}{N}
 \quad(N\ge3).\ } \tag{1}
$$
This includes the possibility $\beta_0=0$. The local multiplier theorem and localization argument are given separately. This derivation is new, subject to review, and does not certify the inherited continuum or tangent-state construction.

## Analytic input

Write $\mathcal T_k$ for the translation-averaged physical zero-excess-density class at $m=0$ and $\beta_k$ for the minimum of its centered mass density. The following precise inputs are taken from the earlier units as hypotheses for (1). The [version record](source.md) distinguishes them from independently reviewed facts.

1. The spectral and tangent results of [bulk response][bulk], [mass tangent][mt] and [tangent mass source][source] give the ordered limits, $\alpha_{N,k}=(\beta_k-\beta_0)/g$, and a common scalar convention in which minus the centered response is a limit of the positive-weight band pairing (the pairing itself may be signed). One may use a real even smooth multiplier $\eta_Q$ with $\eta_Q^2=1-\chi(p/Q)$ by choosing the cutoff accordingly. At each fixed $Q$ the mass density is minus the sum over colors of the reflected diagonals on the common packet with Fourier transform $\eta_Q$, with the usual Parseval normalization. This follows by integrating translates of the square-root filter and using translation invariance. See [tangent cone][cone] (14)–(16). Truncating the real-space Schwartz packet to compact support converges in $L^2$ and hence in CAR norm. Band removal is **after** the thermodynamic limit, with the uniform error of [tangent mass source][source] (3)–(4).
2. For any charged tangent family its two moduli are neutral tangent families, with even, color-averaged, locally normal chiral marginals $\varphi_R,\varphi_P$. The support projections $p_i=s(\varphi_i)$ reduce the current algebra by [the finite-slope result][support]. With $M_i=p_i F^{**}p_i$, the reflected joining is
    $$
    \chi_Z(x,y)=q_{\varphi_R}(p_R x p_R,\mathcal J(p_P y p_P)),
    \quad q_\varphi(x,y)=\langle h_\varphi^{1/4} x h_\varphi^{1/4},h_\varphi^{1/4} y h_\varphi^{1/4}\rangle.
    \tag{2}
    $$
    Here $\mathcal J:M_P\to M_R$ is a normal unital completely positive map with $\varphi_R\mathcal J=\varphi_P$ and $\mathcal J(p_P b)=p_R b$ for all currents. See [polar canonicality][pol], [bounded currents][fixed] (15)–(19). The pairing is conjugate linear in the first variable. In the finite Hilbert–Schmidt notation its equal-parity diagonal is $\operatorname{Tr}Z^* x^*\alpha^{|x|}(Z)x$, with $\alpha$ the Clifford grading. This follows from [chiral reflection][ref] (2)–(8) with adjointed field labels. For an odd amplitude apply the grading on one leg of the ordinary joining. On an ensemble first separate homogeneous parities and then average. The simultaneous translation and parity invariance of the joining make $\mathcal J$ covariant, by nondegeneracy of $q$ on the faithful corner. The same holds for common color rotations. We need this identity on bounded fields, not a presupposed local form for $\mathcal J$.
3. The calibrated finite transport comparison [polar finite transport][transport] (5), (9), (10), (13)–(14) holds for the original family and both moduli. Its winding consequence is derived below.
4. For each neutral lift $\varphi$, also $\varphi E$ is a neutral lift by [the physical cup and neutralization argument][cup] (7), independently of the zero-response assumption in that note. The equal-time invariant Wilson–CAR algebra is represented in the joint physical GNS space by [anchored coefficients][anchor] (27). Its image lies in the dynamical double commutant by the strong-star time-filter limit in [equal-time extension][joint] (6)–(7). We do not need a norm inclusion. Spatially invariant parity-even normal states in the GNS folium of a neutral tangent state remain tangent by [tangent closure][closure] (3). For a neutral lift its full canonical pairing can be realized by an ordinary neutral tangent family by [canonical realization][canon] (8c). These statements concern fixed proper intervals before extension.
5. The opposite inequality $\beta_k\le r_k\beta_0$ is the old physical antisymmetric cup trial, with the actual sector shift, [character][char] and [endpoint descent][end]. In particular $\beta_0\le0$ is finite.

## A winding eigenoperator for the joining

Take one generating chiral winding $u$ in a fixed interval. Replacing it by its adjoint only changes the charge orientation. There are compact current unitaries $x_s$ on increasing intervals for which $u_s=x_su$ obeys
$$
 \chi_Z(u_s,u_s)\longrightarrow \zeta^{\pm k},\qquad
 \chi_R(u_s,u_s),\ \chi_P(u_s,u_s)\longrightarrow1.
 \tag{3}
$$
Here the two latter pairings are those of the **actual** modulus ensembles. To derive (3), set $b=W_{1,I}$ in [polar finite transport][transport] (14). The left side is the calibrated center expectation. The right side is the paired action for the product of a periodic loop, a fixed coroot loop and the Weyl transform of the localized vector winding. Its chiral factor differs from $u$ by a periodic current loop, also after taking adjoints, since $u$ normalizes the current algebra. In (2) the vector action is $Z\mapsto u_s^*\alpha^{|u|}(Z)u_s$, up to the common scalar of the lift. This is the Klein correction for odd windings. More explicitly, the localized chiral factor implements the orthogonal winding with the grading twist on exterior fields when odd. The simultaneous $\alpha^{|u|}$ cancels the twist on each chirality, so this paired action implements the same vector CAR automorphism. Uniqueness up to phase follows on the full two-chirality Clifford representation. The scalar is common to the three families. On a positive modulus the displayed expression pairs to a nonnegative real number by positive congruence. Since its vector expectation tends to one, this fixes the phase in the limit. This argument retains the radial pullback until the finite-transport estimate is used. Concretely the loop product in [polar finite transport][transport] (14) is $e^{-ia f_s}d_I (w e^{iaF}w^{-1})=e^{ia\theta(x/s)}$ in its notation. The winding has been broadened, with no removal of its topological class. The current convention may replace $\zeta^k$ by its conjugate, which is immaterial in (1).

For $i=P,R$, write $v_i=p_i u p_i$, $u_{s,i}=p_i u_s p_i=x_{s,i}v_i$. These are contractions initially. The contraction bound for the symmetric realization in (2), or Cauchy–Schwarz in the two canonical norms, gives
$$
 |\chi_Z(u_s,u_s)|^2
 \le q_{\varphi_R}(u_{s,R},u_{s,R})\,q_{\varphi_P}(u_{s,P},u_{s,P})
 \le1 .
$$
Both canonical norms squared thus tend to one. Since
$$
 q_\varphi(w,w)\le\tfrac12\varphi(w^*w+ww^*),
$$
we have $\varphi_i(v_i^*v_i)=1$ and faithfulness gives $v_i^*v_i=p_i$. Hence $(1-p_i)u p_i=0$. Also $u^N$ is a current unitary up to phase by simple-current fusion. Forward invariance under $u$ therefore gives invariance under its inverse. Thus $v_i$ and $u_{s,i}$ are unitary on their corners. For a unitary $w$, $\|w h_\varphi^{1/2}-h_\varphi^{1/2}w\|_2^2=2(1-q_\varphi(w,w))$. The first entry $u_{s,R}$ in (2) can now be commuted through the half density at cost bounded by $\sqrt{2(1-q_{\varphi_R}(u_{s,R},u_{s,R}))}\,\|\mathcal J(u_{s,P})\|$ by Hilbert–Schmidt Cauchy–Schwarz, leaving
$$
 \zeta^{\pm k}
 =\lim_s\varphi_R(u_{s,R}^*\mathcal J(u_{s,P}))
 =\varphi_R(v_R^*\mathcal J(v_P)).
$$
The last equality uses the current multiplicative domain. A contraction with expectation of modulus one in a faithful state is that phase times the identity. We conclude
$$
 \mathcal J(v_P)=\zeta^{\pm k} v_R. \tag{4}
$$

## Two operations on one interval

Use [localization](localization.md) in $M_R$ for $C(x)=p_R x p_R$ and $D(x)=\mathcal J(p_P x p_P)$. On $e$ of that theorem write $C(\psi)=a\lambda(\psi)$, $D(\psi)=b\lambda(\psi)$ with $a>0$, $b$ real central. All equalities on $e$ mean compression. The ratio
$$
 z=e v_R\lambda(u)^*
$$
is an even unitary there. It commutes with the current algebra since the two unitaries implement the same spectral flow. It is translation invariant since $\tau_t u=w_tu$ with $w_t$ in the currents, and (6) of [localization](localization.md) identifies these transporters. Hence $z$ is central by the asymptotic commutation argument. Also $z^N=e$ since $u^N$ lies in the current algebra. On each central part $q_i$ with $z=\zeta^i$, the two winding coefficients relative to $\lambda$ are $\zeta^i$ and $\zeta^{i\pm k}$.

For any nonzero central subprojection $q\le q_i$ take a UCP projection of $qM_R$ onto $q\lambda(F(I))$ with $I$ containing the winding. Such a projection exists by injectivity of the local CAR factor, hyperfinite by finite-mode approximation. The restricted representation is faithful since $F(I)$ is a factor and the representation is nonzero and normal. Compose the projection with $qC$ and $qD$ and pull back by the inverse local isomorphism. These are honest local unital completely positive maps fixing $B(I)$. The projection is bimodular over its range and sends each central input to a scalar between its spectral bounds. Its normality is not required, as the two resulting maps are normal by the order bound in [the local operation theorem](local-operation.md). Applying that theorem on arbitrary joint spectral cuts gives
$$
 0\le a\le r_i,\qquad b\le r_{i\pm k}\quad\text{on }q_i .
$$
This step allows different central phases of the two operations. It would be incorrect to set $i=0$ just because one marginal came from a neutral modulus.

For $N\ge3$ all $r_j$ are nonnegative. Also $r_j r_l\le r_{j-l\bmod N}$. Indeed for $0<A\le B<\pi$ drawn from $\pi j/N$,
$$
 \sin A+\sin B-\sin(B-A)
 =\sin A\sin B\big(\tan(A/2)+\cot(B/2)\big)
 \ge 2\tan\theta\,\sin A\sin B .
$$
A zero angle gives equality directly. Consequently $ab\le r_k e$ in the central order. There is no need to bound the absolute value of $b$ by $r_{i\pm k}$.

## A realizable neutral comparison

When $e=0$ all primary diagonals of (2) vanish and the claimed lower bound follows from $\beta_0\le0$. Otherwise form the positive, generally unnormalized functional
$$
 \sigma(x)=\varphi_R(\lambda(x)),\qquad t=\sigma(1)=\varphi_R(e)>0 .
$$
This is even and invariant under translations and anchor color. Indeed (1)–(2) of [localization](localization.md) and simultaneous color covariance give invariance of $a,e$ and covariance of the normalized fields. The current identification gives $\sigma|_B\le\varphi_R|_B$. The local order bound passes to the inductive algebra and yields
$$
 \sigma\le D_N\,\varphi_R E,\qquad D_N=[F(I):B(I)].
 \tag{5}
$$
The constant is independent of the interval. We now verify realizability rather than identifying this functional with one of the original moduli.

Let $\omega_*$ have neutral lift $\varphi_R E$. Restrict to the invariant anchored algebra in its physical GNS representation and take the cyclic subspace of its vacuum vector. On that subspace (5) gives a bounded positive commutant Radon–Nikodym operator representing $\sigma$ restricted to the invariant algebra. It is invariant under spatial translations by uniqueness. Applying its square root to the cyclic vector and dividing by $\sqrt t$ gives a translation-invariant vector state normal in the **full** physical GNS representation. It retains sector zero, and parity averaging if necessary leaves the invariant tests unchanged. By input 4 it is an actual neutral tangent state. The same strong-star time filters as in [equal-time extension][joint] identify its equal-time values with the canonical extension of that tangent state. Taking the anchored lift recovers $\sigma/t$ on all tests by color and parity averaging. The canonical pairing of this lift is therefore an admissible neutral response.

For a real compact packet $y=\psi(f)$, (2) and the central coefficient bound give
$$
 \operatorname{Re}\chi_Z(y,y)
 \le r_k\,q_{\varphi_R}(\lambda(y),\lambda(y))
 \le r_k\,q_\sigma(y,y).
 \tag{6}
$$
The first inequality uses the same central factor on both sides of the symmetric embedding, with $C(y)=0$ off $e$. The second uses restriction to the represented CAR. For clarity, restrict the unnormalized state on $eM_R$ and its conjugate by $\exp(iu\lambda(y))$ along the unital representation $\lambda$ into that corner. Canonical affinity increases under restriction. The $u^2$ terms have the same ordinary second moment, leaving the inequality in (6). The normalization is $q_\sigma=tq_{\sigma/t}$. No faithfulness of $\sigma$ on the original algebra is required.

Apply (6) to the square-root mass filter at each fixed physical band by the norm approximation in input 1. The neutral comparison is independent of the band. With the physical minus sign and after band removal, every charged tangent response $f_Z$ satisfies
$$
 f_Z\ \ge\ r_k\,t\, f_{\rm can}(\sigma/t)
       \ \ge\ r_k\,t\,\beta_0
       \ \ge\ r_k\,\beta_0 .
$$
Taking the infimum and using input 5 proves (1). The result selects the entire profile for $N\ge3$ **conditional on the analytic inputs**, without assuming a finite list of physical phases or exchanging a finite-circle derivative with the bulk derivative. At $N=2$, $r_1=-1$ and the last positivity comparison does not apply.

## Rank two

There is a shorter conditional argument for the sole required coefficient than extracting an exact second profile. For three Majoranas the $SU(2)_2$ net is the even CAR net. The generating winding is odd, representing its unique nontrivial Neveu–Schwarz simple current. These assertions also follow by the two summands $1$ and spin one of the three-fermion NS branching. For any odd $y$ on an interval containing $u$, one has $yu^*\in B$. The support reduction and (4) thus give
$$
 \mathcal J(p_P y p_P)=\mathcal J((p_P yu^*)v_P)
       =-(p_R yu^*)v_R=-p_R y p_R .
$$
Every real one-leg diagonal in (2) is nonpositive. Band removal gives $\beta_1\ge0$. The finite polar bound or the antisymmetric trial gives $\beta_1\le-\beta_0$. Thus if $A=-\beta_0>0$ then
$$
 A/g\le c_2=(\beta_1-\beta_0)/g\le2A/g .
$$
Since $\sin(\pi/2)=1$, this proves precisely the required shape and strict positivity. It does not need the further [earlier rank-two analysis][n2].

[bulk]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/bulk-response.md
[joint]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/reflection-ground-extension.md
[mt]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/mass-tangent.md
[source]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/tangent-mass-source.md
[cone]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/tangent-cone.md
[pol]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/polar-current-canonicality.md
[fixed]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/current-fixed-algebra.md
[support]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/current-jensen-support.md
[transport]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/polar-finite-transport.md
[ref]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/chiral-reflection-pairing.md
[cup]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/tangent-support-induction.md
[anchor]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/anchored-coefficient-algebra.md
[closure]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/universal-tangent-support.md
[canon]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/canonical-primary-realization.md
[char]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/antisymmetric-cup.md
[end]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/endpoint-descent.md
[n2]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/output/n2-result.md

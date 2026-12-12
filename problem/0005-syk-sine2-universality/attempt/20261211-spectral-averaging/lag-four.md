# The fourth-degree identity with a relative time

This note and [the two-site identity](lag-two.md) give two positive measures determined by the same function $c$. Their comparison in [the equality argument](equality.md) identifies the density on a polynomial range of scales.

## Setting

Write $B=\sqrt N H_N$, $x=\sqrt N E$, $D=B-x$, $G=(D-i\eta)^{-1}$ and $U_s=e^{isD}$. Assume

$$
E\to E_0\in\mathbb R,\qquad \eta\to0,\qquad
\eta\ge N^{-1/4+\delta}
\tag{1}
$$

for fixed $\delta>0$. We may independently flip the sign of $E$ with probability one half. This preserves the mean density and its reflected scalar bounds by disorder symmetry. Use $[Z]=\mathbb E\sqrt N\,\tau Z$, including the flip, with $\tau$ the full normalized trace. The joint law is invariant under $(D,G)\mapsto(-D,-G^*)$. Use [calibration](calibration.md) to pass to a subsequence such that

$$
[\Im G]\to m>0,\qquad [ (T^2\Im G)^2 ]\to w,\qquad
m_*=\pi\rho(E_0),
$$

where $\rho$ is the standard Gaussian density. The single-site conjugation average is $T$. All powers of $T$ below use replacement.

Let $f$ be the [transfer characteristic function](transfer.md), $F=f^3$, $\rho_j$ the density with characteristic function $f^j$, and $d=\rho_4(0)$. Set

$$
\begin{aligned}
a(v)&=i\int_0^\infty f(u)e^{-iuv}\,du,&
b(v)&=i\int_0^\infty F(u)e^{-iuv}\,du,\\
A&=TG,& C&=T^3G,\\
\alpha&=A-a(D),& \chi&=C-b(D).
\end{aligned}
$$

The meaning of $F$ in this note is the cube of $f$, distinct from a disorder test weight. In particular $b=\rho_2*a$.

For $s\in\mathbb R$ let $Y_s Z=U_s T(U_{-s}Z)$, and put

$$
M_N(t_1,\ldots,t_j)=[G^*Y_{t_1}\cdots Y_{t_j}G].
$$

In products involving $Y$, the maps act on all matrix arguments to their right. We use the compact-time bounds, exchange estimate and common-shift derivative (4) of [the translated field](field.md). The measure construction there is not needed.

## Result

There is a bounded continuous real function $c$, the Fourier transform of a finite complex measure in the convention $\widehat\nu(s)=\int e^{isv}\nu(dv)$, such that

$$
\begin{aligned}
\lim[ U_s(\Im C)\alpha ] &= i c(s)/2,\\
\lim[ U_s(\Im A)\chi ] &= i c(-s)/2,\\
c(0)&=2(w-m\pi d)\ge0 .
\end{aligned}
\tag{2}
$$

The convergences here are locally uniform after extraction. Moreover, in distributions of $s$,

$$
\begin{aligned}
M_N(s,s,s,0)&\longrightarrow
2m\int_0^\infty F(s+u)f(u)\,du+c(-s),\\
[\cos(sD)\chi^*(\Im A)\chi]&\longrightarrow
-\operatorname{ev}_s\left(\frac{c'(s)}{16}+\int_0^\infty F(v)c(s-v)\,dv\right).
\end{aligned}
\tag{3}
$$

Here $\operatorname{ev}_s h=(h(s)+h(-s))/2$. The distribution on the second line is the Fourier transform of a finite positive even measure. All left sides of (2)–(3) are bounded uniformly in $N$ on each compact time interval. We take the two-site identity only after obtaining (2)–(3).

## Bounds for exchanging fixed marked sites

For distinct fixed sites $i,j$ and $\gamma_i(s)=U_s\gamma_i U_{-s}$ we have, in $\|Z\|_p=(\mathbb E\tau |Z|^p)^{1/p}$,

$$
\sup_{|s|\le R}\|\{\gamma_i(s),\gamma_j\}\|_p
\le C_{p,R,\epsilon}N^{-1/2+\epsilon}
\tag{4}
$$

for all finite fixed $p$ and $\epsilon>0$. This is a fixed-pair refinement of the estimate for an average in [the field note](field.md). It also holds with an arbitrary time for the second site if the time difference stays in the indicated interval.

To prove (4), take an even moment $2l$. First use the normalization $\sqrt{N a_N}H_N$ from [the transfer note](transfer.md). In any surviving coefficient of order $2j'$ in time, the $2l$ commutator lists start at $i$ and must meet $j$. Otherwise the corresponding odd monomial anticommutes with $\gamma_j$. After Wick pairing, treat each pair of occurrences as one hyperedge, even when its quartet agrees with another pair's. Each commutator list gives a path from $i$ to $j$ in this hypergraph, by the first-use condition. A cut separating $i,j$ must cross at least $l$ hyperedges, since there are $2l$ lists and any edge belongs to at most two of them. There are then $l$ edge-disjoint paths. For clarity, replace every hyperedge by an input and output vertex with a directed capacity-one arc between them. Connect every incident site to the input, and the output to every incident site, with capacity $2l+1$. The cut bound and integral max-flow theorem give the claimed paths.

Beginning with the two fixed sites, each of those paths of length $k$ adds at most $3k-1$ vertices since its final vertex is already present. Add the other edges in connected order, at cost at most three vertices each. Thus the number of free labels is at most $3j'-l$. Summing equality patterns with falling factorials of $N-2$, the coefficient is a polynomial in $1/N$ of degree at most $3j'$ divisible by $(1/N)^l$. The uniform strip bound for a fixed number of commutator lists in [conditional transfer](conditional-transfer.md) applies with the two fixed labels, since extra unitary factors have norm one. Use its disk change of variable and the [reciprocal-size polynomial bound](form-factor.md) with $O_{l,R,A_0}(\log N)$ Taylor coefficients, leaving tail $O(N^{-A_0})$ on a fixed compact time interval. This gives the $2l$-th moment bound $O_{l,R}(N^{-l}(\log N)^{4l+1})$. Changing the time by $1/\sqrt{a_N}$ proves (4).

In particular, fixed disjoint products of evolved and unevolved Majoranas may be interchanged with their graded sign at this cost. Differentiating $\Gamma_R(s)=U_s\Gamma_R U_{-s}$ with respect to the coefficient of a disjoint quartic $Q_e$ has the same bound, since the Duhamel integral contains $[Q_e,\Gamma_R(r)]$ at compact times, up to unitary conjugation. Here $\Gamma_R$ denotes a monomial on the fixed site set $R$.

Inside $[\cdot]$, such an error can accompany three resolvents among bounded unitary factors, including conjugated resolvents. Indeed use one operator bound $1/\eta$ and exponents $2p/(p-1)$ on each of the other two, using $[G^*G]=[\Im G]/\eta$. The cost is at most

$$
C N^{-1/2+\epsilon}\eta^{-2}(\sqrt N/\eta)^{1/p}=o(1)
\tag{5}
$$

by (1) with $p$ sufficiently large and $\epsilon$ sufficiently small. Fewer resolvents have analogous bounds, using $[|G|]=O(\log N)$ for just one. Removing the distinctness restrictions in a bounded number of independent indices costs at most $O(N^{-1}\eta^{-2})$ for three resolvents. These estimates also apply to the errors $T^j U_s-f(s)^j U_s$ on compact time sets by [conditional transfer](conditional-transfer.md).

## The two mixed projections

The estimates in [the marked calculation](marked.md) give

$$
[A^*(\Im C)A]+[C^*(\Im A)C]\le C_0 .
\tag{6}
$$

Indeed the two terms are $H_3,H_1$ of [the overlap note](overlap.md) after multiplication by $\sqrt N$, averaging, and allowing replacement at cost $O(N^{-1}\eta^{-2})$. To see the identification, conjugate the first trace by the triple in $\Im C$ and the second by the single site in $\Im A$. This also uses trace invariance under transposition since all unevolved conjugated resolvents are complex symmetric in the common real basis.

The positive measures $[k(D)\Im A]$, $[k(D)\Im C]$ on a test $k$ tend weakly to $m\rho_1(v)\,dv$, $m\rho_3(v)\,dv$, respectively. This follows from conditional transfer on exponentials, since the starting Poisson measure concentrates at zero, as in [the marked calculation](marked.md). By Cauchy–Schwarz and (6), the complex measures

$$
k\longmapsto [k(D)(\Im C)A],\qquad
k\longmapsto [k(D)(\Im A)C]
$$

are uniformly tight in total variation and uniformly bounded. For instance the first absolute pairing is at most $[|k(D)|^2\Im C]^{1/2}[A^*(\Im C)A]^{1/2}$. Extract weak limits and denote their transforms by $V(s)$ and $Z(s)$. They converge locally uniformly by tightness, and both transforms are purely imaginary by reflection. Define $c$ by the first line of (2). It is real by the same symmetry. At zero, $V(0)=iw$, because the real part vanishes and $[(\Im C)(\Im A)]=[(T^2\Im G)^2]$. Also $\int a(v)\rho_3(v)\,dv=i\pi d$, so $c(0)$ is as in (2). Nonnegativity follows from (3) of [calibration](calibration.md) by taking the geometric mean.

We next compute the same-half-plane expression $S_N(s)=[U_s CA]$. With $\Phi_N(s)=[U_s G]$, we have distributionally on $\mathbb R$

$$
[U_s]\longrightarrow 2m_*\delta_0,\qquad
\Phi_N(s)\longrightarrow i(m+m_*\operatorname{sgn}s).
\tag{7}
$$

The first claim follows by testing against compactly supported smooth functions, whose Fourier transforms are Schwartz, and applying [the Fourier local law](local-law.md). For the second, use reflection to discard the cosine test on $\Re G$. A sine test with smooth compactly supported frequency amplitude gives an odd Schwartz function $k$ of energy. Integrate $k(v)v/(v^2+\eta^2)$ as in [the lower bound](lower.md). Uniform bounded variation and an integrable envelope give the limit $\rho(E_0)\int k(v)/v\,dv$, with the principal-value Fourier formula supplying the sign in (7). The $\Im G$ term uses the concentration at zero.

Apply (6) of [the marked note](marked.md) with test $U_s$. In the derivative term conjugate by $\gamma_i$ as there, then replace the two disjoint averages by their transfer factors, with $o(1)$ error locally uniformly. It gives
$$
8S_N(s)=-i\partial_s(f(s)\Phi_N(s))-[U_s]
-8i\int_0^s f(s-v)F(v)\,dv\,\Phi_N(s)+o(1)
$$
in distributions. In detail $[U_s A]=f(s)\Phi_N(s)+o(1)$ uniformly on compact sets, the derivative acts distributionally on that equality, and $\eta[U_s A]\to0$ in distributions by (7). The Volterra equation for $f$ yields
$$
S_N(s)\ \longrightarrow\ S(s)=
\frac{f'(s)}{16}(m+m_*\operatorname{sgn}s).
\tag{8}
$$

In using (7)–(8) in integrals with moving endpoint $0$ we spell out the needed one-sided control. The cosine on $\Im G$ is uniformly bounded. For a smooth compactly supported amplitude on either half-line, possibly nonzero at the endpoint, its sine integral $k(v)$ satisfies $k=O(1/|v|)$ and $k'=O(1/|v|^2)$ at infinity by parts, with $k(v)=O(v)$ at zero. The same bounded-variation argument for $k(v)v/(v^2+\eta^2)$ therefore applies. This proves the one-sided version of (7) for $\Phi_N$. These statements persist for amplitudes converging in smooth norms on a common compact support, by the same uniform estimates. For (8) one can cancel the potentially singular terms **before** restricting to half-lines. Indeed $-i\Phi_N'=[U_s]+i\eta\Phi_N$, so in the distributional derivative above one has $-i(f\Phi_N)'-[U_s]=-i f'\Phi_N+(f-1)[U_s]+i\eta f\Phi_N$. The derivative of the uniformly small transfer error remains harmless by integration by parts, including its endpoint. The one-sided amplitude for $[U_s]$ now vanishes to second order at zero, so its Fourier integral and derivative are integrable and its limiting pairing is zero. This proves (8) also for the one-sided uses below.

Transposition inside the trace gives
$$
Z(s)+\overline{V(-s)}
=\lim\frac{S_N(s)-\overline{S_N(-s)}}{2i}
=-i m f'(s)/16 .
$$
The identity initially holds distributionally and then everywhere by continuity. Since $V$ is purely imaginary and
$$
\int e^{isv}\rho_1(v)b(v)\,dv
-\int e^{-isv}\rho_3(v)a(v)\,dv
=-i f'(s)/16,
$$
we obtain the second line of (2). The last scalar identity follows by subtracting the two half-line integrals and using $\int_0^s F(u) f(s-u)\,du=-f'(s)/16$.

## The relative time moment

Put
$$
J_s^{(\eta)}=i\int_0^s e^{-\eta v}F(v)U_v\,dv .
$$
Using $U_t G=e^{-\eta t}(G+i\int_0^t e^{\eta v}U_v\,dv)$ gives
$$
(Y_s^3G)^*=e^{\eta s}(C^*+J_s^{(\eta)})U_{-s}
+\text{transfer error}.
\tag{9}
$$
This error is admissible in (5). Thus
$$
\begin{aligned}
M_N(s,s,s,0)
=e^{\eta s}\bigg(&S_N(-s)-2i[U_{-s}(\Im C)A]\\
&+i\int_0^s e^{-\eta v} F(v)[U_{v-s} A]\,dv\bigg)+o(1).
\end{aligned}
$$
In distributions the integral including its factor $i$ tends to
$(m-m_*\operatorname{sgn}s) f'(s)/16$, canceling $S(-s)$. This follows by (7) after interchanging integrations on each half-line, as justified above. The remaining term $-2iV(-s)$ gives the first line of (3) by (2) and the definition of $a$. Compact-time boundedness of $M_N$ follows from [the field estimates](field.md).

## Differentiating the fourth site

Let
$$
L_N(s)=\left.\partial_t M_N(s,s,s,t)\right|_{t=0}.
$$
The common-shift equation in [the field note](field.md), with the first line of (3), shows that
$$
L_N(s)\longrightarrow
2m\int_0^\infty F(s+u) f'(u)\,du+c'(-s)
\tag{10}
$$
in distributions. Indeed the sum of all four derivatives is $-2mF(s)+o(1)$, and integrating the derivative of the first factor $F$ by parts gives (10).

The other evaluation uses a single marked commutator. We claim
$$
L_N(s)=-16\Im[(Y_s^3G)^* C A]+o(1)
\tag{11}
$$
locally uniformly. Use a uniform site $i$, a triple $R$ for the first three conjugations and a triple $J$ disjoint from $i$. Write $e=\{i\}\cup J$, $v_0=N/\binom N4$. Before integration by parts the derivative of the last conjugation is
$$
i[B,\gamma_i]G\gamma_i
=2i\sqrt{v_0}\sum_{e\ni i} J_e Q_e G^i .
$$
Here $J_e$ denotes the Gaussian variable. Use the exact site averages for $Y_s^3$ at this step. Integrate in $J_e$, with the derivative measured in the coefficient $\sqrt{v_0}J_e$ and prefactor $2i v_0\binom{N-1}3=8i$. After this operation, terms with repeated indices cost $o(1)$ by (5) and the analogous bounded-time Duhamel estimate with two resolvents. We may thus take the labels disjoint when using graded commutation.

Differentiating $G^i$ gives the trace
$$
[\Gamma_R G^*\Gamma_R(s)^* Q_e G^i Q_e G^i]
=[\Gamma_R G^*\Gamma_R(s)^* G^J G^i].
$$
The derivative of $G^*$ gives
$$
-[\Gamma_R G^* Q_e G^*\Gamma_R(s)^* Q_e G^i]
=-[\Gamma_R G^* (G^e)^*\Gamma_R(s)^* G^i]+o(1)
$$
by (4)–(5). Conjugate the latter trace by $\gamma_i$ and use the graded sign twice, with cancellation, to get
$$
-[(G^i)^*(G^J)^*\Gamma_R(s)^* G\Gamma_R]+o(1).
$$
This is the negative conjugate of the first trace after averaging, since $\Gamma_R(s)^*G\Gamma_R=\Gamma_R(s)G\Gamma_R^*$ for a monomial with a fixed adjoint sign. The derivative of $\Gamma_R(s)^*$ contributes $o(1)$ by (4). Restoring independent averages proves (11).

Denote
$$
H_N^{\rm full}(s)=[\cos(sD) C(\Im A) C^*].
$$
It equals $[\cos(sD) C^*(\Im A) C]$ by transposition. Multiply (11) by $e^{-\eta s}$, use (9), and take even parts. We obtain
$$
\operatorname{ev}_s(e^{-\eta s}L_N(s))=
-16 H_N^{\rm full}(s)
-16\operatorname{ev}_s\Re\int_0^s e^{-\eta v}F(v)S_N(v-s)\,dv+o(1).
\tag{12}
$$
The even part in the second term retains only the odd part of $\Re S$, which equals $m f'/16$ by (8). The one-sided distribution argument following (8) justifies the integration. It follows from (10)–(12) that the distributional limit of $H_N^{\rm full}$ has the form
$$
m\,h(s)-\operatorname{ev}_s c'(s)/16
$$
where $h$ depends only on $f$.

Here is a way to identify $h$ without an extra convolution calculation. Apply the same identities to $\eta=(\log N)^{-1/2}$ and the same energies. In this case $m=m_*$ by [the Fourier law](local-law.md), and $\alpha,\chi$ tend to zero in the respective seminorms
$$
[\,\alpha^*(\Im C)\alpha\,]^{1/2},\qquad
[\,\chi^*(\Im A)\chi\,]^{1/2}.
$$
Indeed truncate $G=i\int_0^\infty e^{-\eta v}U_{-v}\,dv$ at $c_1\log N$, with $c_1>0$ sufficiently small for [conditional transfer](conditional-transfer.md) at a fixed sufficiently high moment. The operator norm of the tail is at most $e^{-c_1\sqrt{\log N}}/\eta=o(1)$. The transfer errors on the initial interval tend to zero in these seminorms by Hölder with $[\Im A]=[\Im C]=O(1)$ and the operator bound $1/\eta$ on either weight. The deterministic integrals tend uniformly in energy to $a,b$ by integrability of $f,F$. Thus $c=0$ by (2), and weak convergence of the weight $\Im A$ gives
$$
h(s)=\int\cos(sv)|b(v)|^2\rho_1(v)\,dv.
$$

Finally expand $[\cos(sD)\chi^*(\Im A)\chi]$. Its full term has the limit just computed and its deterministic squared term tends to $m h(s)$. The subtracted cross term is
$$
2\Re[\,\cos(sD)\overline{b}(D)(\Im A) C\,]
\ \longrightarrow\ 2m h(s)+\operatorname{ev}_s\int_0^\infty F(v)c(s-v)\,dv
$$
by (2), the half-line formula for $\overline b$ and the uniform bound on the mixed pairings. This proves (3). The residual measures are positive with bounded mass by (6), so any vague limit is positive, finite, and has the asserted distributional Fourier transform. Reflection makes them even.

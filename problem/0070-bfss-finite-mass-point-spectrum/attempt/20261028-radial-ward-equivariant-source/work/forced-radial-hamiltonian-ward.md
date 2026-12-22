# A forced Hamiltonian Ward identity for the actual smooth full-root source

## New conclusion

The smooth full-root coefficient from the preceding batch has a genuine weighted Hamiltonian residual. Its derivative is paid by the actual left energy filter and the smooth input buffer. No Hamiltonian derivative of the original first-order forcing is assumed.

The returned Hamiltonian residual has two inverse radius powers, while the full residual has one. The complete radial Clifford intertwiner therefore pays its linear-primitive pairing. A form-domain regularization then gives an exact forced Hamiltonian Ward identity, with no position-moment premise. The companion global-radius quartic gate can be applied afterward in its actual order, retaining this identity and paying the new source terms.

The main estimates below are stated for each actual frame, with their finite constants displayed. A separate appendix explains a fixed-rank, fixed-point-state limit under a cofinal enlargement of all frame floors. That limit is not uniform on a whole physical band or in the rank, and may be carried entirely by the retained root core.

All primary inputs remain pinned to [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The immediate cache predecessor is [65343d3ff74e0164d19970fbb393606feec16058](https://github.com/TheorySwampland/research-atlas-cache/tree/65343d3ff74e0164d19970fbb393606feec16058/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-polarized-current-smooth-source), specifically its [weighted canonical Gram theorem](https://github.com/TheorySwampland/research-atlas-cache/blob/65343d3ff74e0164d19970fbb393606feec16058/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-polarized-current-smooth-source/work/weighted-canonical-gram.md).

## 1. The actual map and the smooth buffer identities

Use the full-root weighted module of the pinned [physical range theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-physical-range-current.md). Write

$$
Q_\alpha^2=H_0,\qquad T_\alpha^2=H_1,\qquad
E_\alpha=(T_\alpha+B_\alpha)F-FQ_\alpha.
\tag{1}
$$

Here $F=F_\star$ is that actual full-root analysis, including its specified auxiliary refinement when present. The input is the original physical space. The output is the actual direct sum of retained canonical products, with all centers, labels, and graded embeddings. Different terminal products are not identified.

For the actual floor $R\ge1$, put
$\Omega_i=(R^2+\rho_i^2)^{1/2}$, including every bosonic coordinate.
As in the predecessor, $K\in\mathcal R_s$ means that each required fixed variant
$\Omega_{\rm out}^{p+s}K\Omega_{\rm in}^{-p}$
extends boundedly. No uniformity of its finite constant in a varying floor or rank is implicit.

Let $a=a(H_0)$ be a smooth compact physical filter and let $k=k(H_1)$ be a smooth compact canonical filter, equal to one on a neighborhood of the physical support of $a$. Retain the predecessor's completed Gram construction:

$$
X=kFa,\quad
A=I-a^2+X^*X,\quad
\mathsf N=A^{-1/2},\quad
J=X\mathsf N.
\tag{2}
$$

The ordinary lower bound $A\ge a_0I>0$ is part of the chosen frame's calibration. All inverses act on the full physical input space, not on a sharp physical band. The established estimates are

$$
\begin{gathered}
\mathsf N\in\mathcal R_0,\qquad
[Q_\alpha,\mathsf N]\in\mathcal R_2,\qquad
(T_\alpha F-FQ_\alpha)a\in\mathcal R_1,\\
e_\alpha:=T_\alpha J-JQ_\alpha\in\mathcal R_1,\qquad
S_\alpha:=J^*e_\alpha\in\mathcal R_2 .
\end{gathered}
\tag{3}
$$

The canonical leg maps the whole input space into $D(H_1)$, because its leftmost factor is $k(H_1)$.

Choose another smooth compact physical filter $b=b(H_0)$, identically one on the spectral support of $a$. This is a genuine smooth buffer. The identity

$$
I-A=a(I-F^*F)a+aF^*(1-k^2)Fa
\tag{4}
$$

implies

$$
b(I-A)=(I-A)b=I-A,\qquad
b(\mathsf N-I)=(\mathsf N-I)b=\mathsf N-I.
$$

The second assertion follows by applying functional calculus to $A$, since
$\mathsf N-I=(I-A)f(A)$ with $f$ bounded and smooth on $[a_0,1]$.
Consequently

$$
\boxed{
Jb=J,\qquad bJ^*=J^*,\qquad
e_\alpha b=e_\alpha,\qquad S_\alpha=bS_\alpha b.
}
\tag{5}
$$

These equalities do not require $b^2=b$. They use its exact plateau. In particular $Q_\alpha b$, $H_0b$, $T_\alpha k$, and $H_1k$ are smooth compact charge functions with the required radial weighted bounds.

## 2. The Hamiltonian residual is strong and has a stronger return

Define, first on $D(H_0)$,

$$
h:=H_1J-JH_0.
\tag{6}
$$

It extends to a bounded operator on the entire physical input space and satisfies

$$
\boxed{
h\in\mathcal R_1,\qquad
S_H:=J^*h\in\mathcal R_2.
}
\tag{7}
$$

Here is the domain argument. The actual first-order error is

$$
e_\alpha
=k(E_\alpha-B_\alpha F)a\,\mathsf N
+X[Q_\alpha,\mathsf N].
\tag{8}
$$

Apply $T_\alpha$ on the left. Both terms are in its domain, and

$$
T_\alpha e_\alpha
=(T_\alpha k)(E_\alpha-B_\alpha F)a\,\mathsf N
+(T_\alpha X)[Q_\alpha,\mathsf N]
\in\mathcal R_1.
\tag{9}
$$

The operators $T_\alpha k$ and $T_\alpha X=(T_\alpha k)Fa$ have the required weighted boundedness. Formula (9) applies the charge to the smooth output filter; it never differentiates the raw vector $(E_\alpha-B_\alpha F)a\,u$.

On the right, (5) gives
$e_\alpha Q_\alpha=e_\alpha(Q_\alpha b)\in\mathcal R_1$.
Therefore

$$
\boxed{h=T_\alpha e_\alpha+e_\alpha Q_\alpha}
\tag{10}
$$

is a bounded $\mathcal R_1$ operator. On $D(H_0)$ it is exactly (6), by the original square identities. All sixteen expressions in (10) agree with the same Hamiltonian residual.

For its return, first compute on the compact physical core. Since
$[Q_\alpha,J^*J]=S_\alpha-S_\alpha^*$, expansion of
$(T_\alpha J)^*(T_\alpha J)$ gives the exact identity

$$
\boxed{
S_H=Q_\alpha S_\alpha+S_\alpha Q_\alpha+e_\alpha^*e_\alpha.
}
\tag{11}
$$

The first two products are legitimate weighted bounded operators:
$Q_\alpha S_\alpha=(Q_\alpha b)S_\alpha$ and
$S_\alpha Q_\alpha=S_\alpha(Q_\alpha b)$.
The last product has order two by (3) and the adjoint weighted variants. This proves (7), and extends (11) by bounded closure. No derivative of an arbitrary $\mathcal R_2$ operator is inferred without the buffer.

The sixteen versions of (11) also record a real compatibility relation among the source rows. In particular their average retains the positive operator
$16^{-1}\sum_\alpha e_\alpha^*e_\alpha$; the source rows have not been replaced by independent scalar errors.

For an exact original multiplet
$Q_\alpha\Psi=q\Psi\Gamma_\alpha$,
put $u=J\Psi$. Then

$$
(T_\alpha-q\Gamma_\alpha^R)u=e_\alpha\Psi,\qquad
(H_1-q^2)u=h\Psi.
\tag{12}
$$

These are actual strong equations for this graph coefficient. If $\|\Psi\|=1$, (7) gives the second-order energy expectation estimate

$$
\left|q_{H_1}[u]-q^2\|u\|^2\right|
=|\langle\Psi,S_H\Psi\rangle|
\le R^{-2}\|\Omega_0^2S_H\|.
\tag{13}
$$

The full Hamiltonian residual still has only one inverse radius. Its stronger return and the square in (11) are the additional information.

## 3. The complete radial primitive pays the Hamiltonian source pairing

Use precisely the total radial Clifford primitive from the predecessor:

$$
Y_{0,\alpha}=i[Q_\alpha,\rho_0^2/2],\qquad
Y_{1,\alpha}=i[T_\alpha,\rho_1^2/2].
$$

It includes every child and free-center direction. Its actual sliced-symbol and fermion transport, followed by the two distinct smooth filter commutators and completed inverse, give

$$
Y_{i,\alpha}^2=\rho_i^2I/2,\qquad
D_\alpha:=Y_{1,\alpha}J-JY_{0,\alpha}\in\mathcal R_0.
\tag{14}
$$

This is the already proved actual mixed intertwiner, not an assumed identity for a general linear multiplier.

For arbitrary physical input vectors $v,w$, define

$$
\mathfrak p_{H,\alpha}[v,w]
=
\langle\Omega_1^{-1}Y_{1,\alpha}Jv,\,
       \Omega_1h w\rangle .
\tag{15}
$$

The inner product is linear in its second argument. This is a weighted-dual pairing; $Y_{1,\alpha}Jv$ is not assumed to lie in $L^2$. The exact ordered decomposition is

$$
\mathfrak p_{H,\alpha}[v,w]
=
\langle\Omega_0^{-1}Y_{0,\alpha}v,\,
       \Omega_0S_Hw\rangle
+\langle D_\alpha v,h w\rangle.
$$

It first holds on weighted-domain cores and then extends as a bounded form. Hence

$$
\boxed{
|\mathfrak p_{H,\alpha}[v,w]|
\le \frac{\mathcal C_{H,\alpha}}R\,\|v\|\,\|w\|,
\qquad
\mathcal C_{H,\alpha}
=\frac{\|\Omega_0^2S_H\|}{\sqrt2}
+\|D_\alpha\|\,\|\Omega_1h\|.
}
\tag{16}
$$

Right Clifford multiplication commutes with every left map and preserves this estimate. Thus (16) applies to the actual source pairing
$\langle Y_{1,\alpha}u\Gamma_\alpha,(H_1-q^2)u\rangle_{\rm dual}$
for $u=J\Psi$.

The dependence of $\mathcal C_{H,\alpha}$ on the actual rank, filters, and frame is retained. Equation (16) alone is not a claim that these constants remain uniformly bounded as the external floor varies.

## 4. A forced Hamiltonian Ward identity without a position moment

The following lemma applies to the original physical realization and to the complete canonical product realization.

Let $H=T^2\ge0$, let $Y$ be its complete radial Clifford primitive, and let $M$ be the original signed quadratic charge multiplier. The pinned [compact-soft Ward calculation](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md) gives on the compact physical core

$$
C:=i[H,Y]=T-3M.
\tag{17}
$$

The original signed charge-form envelope extends $C$ to
$Q(H)\times Q(H)$. The preceding weighted Gram theorem proves the needed form-domain $C^1(Y)$ statement: $e^{itY}$ preserves the physical compact core, its energy satisfies Gronwall using that signed form bound, and closure gives a strongly continuous group on $Q(H)$. No absolute multiplication estimate for $|M|$ is used.

Suppose

$$
u\in D(H),\qquad f=(H-q^2)u,\qquad \Omega f\in L^2,
\tag{18}
$$

where $\Omega=(R^2+\rho^2)^{1/2}$ and $q\ge0$.
Let $\Gamma$ be a self-adjoint right involution commuting with the left operators. Define $e=Tu-qu\Gamma$. Then

$$
\boxed{
3\operatorname{Re}M[u\Gamma,u]
=q\|u\|^2+\operatorname{Re}\langle u\Gamma,e\rangle
-2\operatorname{Im}\langle Yu\Gamma,f\rangle_{\rm dual}.
}
\tag{19}
$$

No upper position moment of $u$ is required.

### Bounded primitive approximation

For $L>0$, put

$$
Y_L=Y(1+Y^2/L^2)^{-1},\qquad
W_{L,\pm}=(I\pm iY/L)^{-1}.
$$

The form-domain group estimate implies that $W_{L,\pm}$ are uniformly bounded on $Q(H)$ for sufficiently large $L$, and converge strongly to the identity there. This follows directly from their Laplace representations: the exponential graph bound for $e^{itY}$ is integrable against $e^{-s}$ once its time parameter is divided by large $L$.

The resolvent commutator identity gives, as forms,

$$
i[H,Y_L]
=\tfrac12\left(W_{L,-}CW_{L,-}
              +W_{L,+}CW_{L,+}\right).
\tag{20}
$$

The order in (20) is retained; these are not two positive sandwiches. Strong convergence of both resolvents on the form domain gives
$i[H,Y_L][v,w]\to C[v,w]$ for every $v,w\in Q(H)$.

For each fixed sufficiently large $L$, $Y_L$ is bounded and preserves the form domain. Since $u\in D(H)$, the form identity is therefore

$$
\operatorname{Re}i[H,Y_L][u\Gamma,u]
=2\operatorname{Im}\langle Y_Lu\Gamma,(H-q^2)u\rangle.
\tag{21}
$$

The real $q^2$ terms cancel exactly. Since $Y^2=\rho^2I/2$,
$\Omega^{-1}Y_Lu\to\Omega^{-1}Yu$ in $L^2$, by dominated convergence with bound $2^{-1/2}\|u\|$. Assumption (18) thus passes the right side of (21) to its weighted-dual limit. This proves

$$
\operatorname{Re}C[u\Gamma,u]
=2\operatorname{Im}\langle Yu\Gamma,f\rangle_{\rm dual}.
$$

Substituting (17) and $Tu=qu\Gamma+e$ gives (19). No product $T f$ appears in this lemma.

### Apply it to the actual smooth source

For $u=J\Psi$, the hypotheses follow from (7) and (12). In normalized source columns, let

$$
m=\|u\|,\qquad
\mathfrak j_\alpha(u)=\operatorname{Re}M_{1,\alpha}[u\Gamma_\alpha,u].
$$

Then (19) is the exact identity

$$
\boxed{
3\mathfrak j_\alpha(u)
=q m^2
+\operatorname{Re}\langle u\Gamma_\alpha,e_\alpha\Psi\rangle
-2\operatorname{Im}\mathfrak p_{H,\alpha}[\Psi\Gamma_\alpha,\Psi].
}
\tag{22}
$$

For $\|\Psi\|=1$,

$$
\left|3\mathfrak j_\alpha(u)-qm^2\right|
\le
R^{-1}\left(m\|\Omega_1e_\alpha\|
              +2\mathcal C_{H,\alpha}\right).
\tag{23}
$$

If $m>0$, division by $m^2$ gives the corresponding statement for the normalized graph coefficient. The equation is conditional on an original exact witness; it does not construct one.

The original unfiltered coefficient $F_\star\Psi$ has not been assigned the strong Hamiltonian residual (6). The legitimate differentiating step was (9), after the actual smooth output filter.

## 5. Ordered transfer through the global-radius quartic gate

This section uses the new companion [global-radius quartic gate](common-radius-quartic-source-gate.md) as an analytic input. Its geometry is not reproved here.

Write

$$
\varrho^2=1+|Z|^2+\sum_a|X_a|^2
$$

on each actual terminal pattern, including all free centers. For the canonical total Hamiltonian and form, define the companion budgets

$$
\mathscr D_N[u]^2
=24\|H_1u\|^2+96q_{H_1}[u]+768N^4\|u\|^2,
$$
$$
\mathscr G_N[u]
=q_{H_1}[u]+(4\sqrt2N^{3/2}+1)\|u\|^2.
\tag{24}
$$

For $0<\epsilon\le1$, the companion gives a smooth scalar product
$0\le\Phi\le1$, preserving $D(H_1)$, with

$$
\begin{aligned}
d_0&:=\|\varrho^2(1-\Phi)u\|
\le2^{-15}\epsilon^2N^{-2}\mathscr D_N[u],\\
d_{1,\alpha}&:=\|\varrho^{3/2}[T_\alpha,\Phi]u\|
\le\frac{\epsilon}{16}\mathscr G_N[u]^{1/2},\\
d_2&:=\|\varrho[H_1,\Phi]u\|
\le\frac{\epsilon}{6}\mathscr D_N[u].
\end{aligned}
\tag{25}
$$

All nontrivial children are retained. For each child rank $n_a$, its potential variable is $p_{n_a}=U_{n_a}/r_{n_a}^2$, and the actual parameters are

$$
\eta_a=\epsilon\sqrt{n_a/N},\quad
\delta_a=2^{-16}\eta_a^2/N^2,\quad
K_a=2^{12}n_a/\eta_a.
$$

The gate is one above the outer threshold
$p_{n_a}\ge\delta_a\varrho^{-3}$
and zero below
$p_{n_a}\le\delta_a\varrho^{-3}\exp(-K_a\varrho^2)$.
The full-radius dependence in these parameters is essential for (25).

Apply this gate in the stated order, after $J$:

$$
u_\Phi=\Phi u,\qquad
e_{\Phi,\alpha}=\Phi e_\alpha\Psi+[T_\alpha,\Phi]u,\qquad
f_\Phi=\Phi h\Psi+[H_1,\Phi]u.
\tag{26}
$$

Then $u_\Phi\in D(H_1)$ and these are its actual charge and Hamiltonian residuals at the same $q$. Also $\varrho f_\Phi\in L^2$. The form Ward lemma applies with floor one. There is no new polar normalization or spectral operation between (25) and (26).

Because the complete $Y_{1,\alpha}$ is a multiplication operator,
$[Y_{1,\alpha},\Phi]=0$. Put
$P_\alpha=\langle Y_{1,\alpha}u\Gamma_\alpha,h\Psi\rangle_{\rm dual}$.
The exact difference of Hamiltonian source pairings is

$$
\begin{aligned}
P_{\Phi,\alpha}-P_\alpha
={}&-\langle Y_{1,\alpha}(1-\Phi^2)u\Gamma_\alpha,h\Psi\rangle\\
&+\langle Y_{1,\alpha}\Phi u\Gamma_\alpha,
                 [H_1,\Phi]u\rangle_{\rm dual}.
\end{aligned}
\tag{27}
$$

The first term is now an ordinary $L^2$ pairing. Since
$\|\varrho^{-1}Y_{1,\alpha}\|\le2^{-1/2}$, (25) proves

$$
\boxed{
|P_{\Phi,\alpha}-P_\alpha|
\le\sqrt2\,d_0\|h\Psi\|
       +2^{-1/2}\|u\|\,d_2 .
}
\tag{28}
$$

In particular,

$$
|P_{\Phi,\alpha}-P_\alpha|
\le
2^{-14}\epsilon^2N^{-2}\mathscr D_N[u]\|h\Psi\|
+\frac{\epsilon}{6\sqrt2}\|u\|\mathscr D_N[u].
\tag{29}
$$

The first-order source and norm satisfy

$$
\|e_{\Phi,\alpha}\|
\le\|e_\alpha\Psi\|+d_{1,\alpha},\qquad
0\le\|u\|^2-\|u_\Phi\|^2\le2\|u\|d_0.
\tag{30}
$$

Substitution into the exact Ward formula yields

$$
\boxed{
\begin{aligned}
|3\mathfrak j_\alpha(u_\Phi)-q\|u_\Phi\|^2|
\le{}&
\|u_\Phi\|(\|e_\alpha\Psi\|+d_{1,\alpha})
+2|P_\alpha|\\
&+2\sqrt2\,d_0\|h\Psi\|
+\sqrt2\,\|u\|d_2 .
\end{aligned}}
\tag{31}
$$

Every term on the right is paid in (16), (25), and the actual source equation. If the norm remains positive, this is also a normalized current estimate after division by $\|u_\Phi\|^2$. Scalar normalization preserves the spatial support and scales the displayed source equations exactly.

The new statement is a full Hamiltonian-current transfer for this particular scalar gate and complete radial primitive. It is not a general assertion that any spatial mask preserves a Ward form. In particular the total-radius commutator debit in (25) cannot be replaced by an own-child unweighted estimate.

## 6. The actual noncommuting hard projections remain available

Let $C_a=I-P_{n_a,\tau_a}$ be the original ordinary compact-response hard projections, and let $\mathcal M_{{\rm hard},\alpha}$ be the actual graded sum of $C_aM_{a,\alpha}C_a$. The pinned [soft-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-soft-current-cancellation.md) supplies bounded operators $\mathcal J_{\tau,\alpha}$ and $\mathcal L_{\tau,\alpha}$ in the exact form identity

$$
3(M_{1,\alpha}-\mathcal M_{{\rm hard},\alpha})
=-i[H_1,\mathcal J_{\tau,\alpha}]
+\mathcal L_{\tau,\alpha}.
\tag{32}
$$

The ordinary projection's Hamiltonian commutator is already included in $\mathcal L_{\tau,\alpha}$. The required charge-graph regularity of the bounded primitive is part of the original theorem. Its norm is finite at fixed rank, uniformly for $0\le\tau_a\le1/2$. The odd soft remainders obey the actual graded square-sum estimate, so

$$
\|\mathcal L_{\tau,\alpha}\|
\le C\sup_\pi
\left(\sum_{a\in\pi}\frac{\tau_a}{(R_{n_a}^{\rm ext})^2}\right)^{1/2}.
\tag{33}
$$

For any graph coefficient $v$ covered by Section 4, let
$f_v=(H_1-q^2)v$. Boundedness of $\mathcal J_{\tau,\alpha}$ permits the actual source test

$$
\operatorname{Re}i[H_1,\mathcal J_{\tau,\alpha}][v\Gamma_\alpha,v]
=2\operatorname{Im}
\langle\mathcal J_{\tau,\alpha}v\Gamma_\alpha,f_v\rangle .
$$

Thus the exact hard-current version of (19) is

$$
\begin{aligned}
3\mathfrak j_{{\rm hard},\alpha}(v)
={}&q\|v\|^2+\operatorname{Re}\langle v\Gamma_\alpha,e_v\rangle
-2\operatorname{Im}\langle Y_{1,\alpha}v\Gamma_\alpha,f_v\rangle_{\rm dual}\\
&+2\operatorname{Im}
\langle\mathcal J_{\tau,\alpha}v\Gamma_\alpha,f_v\rangle
-\operatorname{Re}\langle v\Gamma_\alpha,\mathcal L_{\tau,\alpha}v\rangle .
\end{aligned}
\tag{34}
$$

Its additional error beyond the total current is at most

$$
\frac23\|\mathcal J_{\tau,\alpha}\|\|v\|\|f_v\|
+\frac13\|\mathcal L_{\tau,\alpha}\|\|v\|^2.
\tag{35}
$$

Apply this to either $v=J\Psi$ or $v=\Phi J\Psi$, with the strong residuals already proved. No projection is commuted through $\Phi$, $J$, a child Hamiltonian, or its own curvature. This gives the hard-current consequence directly on the actual changed graph source, rather than assigning a signed form envelope to an arbitrary weighted current.

## 7. Fixed rank and a cofinal floor: a separate quantifier statement

This section concerns one fixed rank $N$ and one fixed normalized exact physical point multiplet $\Psi$ of energy $q^2>0$. The physical filters $a,k$ remain fixed and equal one at that energy. It is not a growing-rank theorem.

Choose a cofinal family of the actual full-core constructions, with all original fixed-radius child floors enlarged together to $R$, and with their existing smooth stop and split profiles retained. If an auxiliary proof neck is used, enlarge it as prescribed by the source while keeping its standard fixed profile. The distinct output patterns can be zero-padded into one canonical direct sum; their physical product spaces remain distinct. Denote by $\iota$ the existing all-stopped root-core row.

The source's primary radial pair is the identity on $|X|\le R$. Its [universal activity pair, equations (19)--(21)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-refined-transport.md#a-universal-auxiliary-output-refinement) has active support only when
$r\ge\varepsilon_N\Omega$, with a fixed $\varepsilon_N>0$. Thus, for a fixed $c_N>0$ such as $\varepsilon_N/2$,

$$
F_R\mathbf1_{\{|X|\le c_NR\}}
=\iota\,\mathbf1_{\{|X|\le c_NR\}} .
\tag{36}
$$

This equality uses the actual retained stop row. It does not discard the root core.

Only unweighted local estimates are needed for the following limit. The original [common-frame all-form estimates](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/common-frame-connection.md), with their decreasing $R^{-3/2}$ and $R^{-1}$ charge errors and $R^{-1}$ norm-loss coefficient, give at fixed rank, after the finite actual composition,

$$
\begin{aligned}
\|(T_\alpha F_R-F_RQ_\alpha)b\|&\le C_{N,b}R^{-1},\\
\|a(I-F_R^*F_R)a\|&\le C_{N,a}R^{-1}.
\end{aligned}
\tag{37}
$$

For the auxiliary activity rows, the retained scalar stop/split pair is an isometry and its first derivative is at most $P_N/\Omega\le P_N/R$. Apply the same local all-form estimate on its active rows and the identity on its stop rows; scalar IMS pays its derivative. Finitely many stages preserve an $R$-uniform graph bound and sum an $O_N(R^{-1})$ error. A prescribed proof neck has derivative $O_N(L_R^{-1})$ with $L_R\ge R$. This explains why (37) uses ordinary local estimates, without asserting uniformity for every weighted bounded-radius remainder in the old $\mathcal R_s$ module.

The unweighted Duhamel tail estimate gives $\|\ell F_Ra\|=O_N(R^{-1})$. Equations (4) and (37) therefore imply

$$
\|I-A_R\|=O_N(R^{-1}),\qquad
A_R\ge\tfrac12I,\qquad
\|\mathsf N_R-I\|=O_N(R^{-1})
\tag{38}
$$

for sufficiently large $R$.

Put
$t_R=\|\mathbf1_{\{|X|>c_NR\}}\Psi\|$.
Contraction and (36) give
$\|F_R\Psi-\iota\Psi\|\le2t_R$.
Since $(1+H_1)k(H_1)$ is bounded and $a\Psi=\Psi$, the actual graph coefficient satisfies

$$
\boxed{
\|(1+H_1)(J_R\Psi-\iota\Psi)\|
\le C_{N,a,k}(R^{-1}+t_R)\longrightarrow0 .
}
\tag{39}
$$

The tail $t_R$ tends to zero for every $L^2$ point vector. No rate, first moment, or higher moment is assumed.

The signed curvature form is continuous in the canonical charge graph. The physical eigenstate virial identity for the complete $Y_{0,\alpha}$ follows from the same bounded approximants (20)--(21), with zero Hamiltonian residual. Hence
$\mathfrak j_\alpha(\iota\Psi)=q/3$.
Equation (39) gives

$$
\mathfrak j_\alpha(J_R\Psi)=q/3+O_N(R^{-1}+t_R),
$$
$$
\|e_{\alpha,R}\Psi\|+\|h_R\Psi\|
=O_N(R^{-1}+t_R).
\tag{40}
$$

The exact forced Ward identity (22) then implies

$$
\boxed{
2\operatorname{Im}
\langle Y_{1,\alpha}J_R\Psi\Gamma_\alpha,h_R\Psi\rangle_{\rm dual}
=O_N(R^{-1}+t_R)\longrightarrow0 .
}
\tag{41}
$$

This is the Ward contribution, namely the imaginary part of the pairing. Without a uniform bound on the weighted constants in (16), (39)--(41) do not assert convergence of its full complex absolute value. This distinction avoids replacing a per-frame $\mathcal R_s$ constant by an unproved uniform one.

For the companion gate, choose any $\epsilon_R\to0$. The graph budgets of $J_R\Psi$ remain bounded at fixed rank by (39). Equations (25)--(31) give the same current limit for $\Phi_{\epsilon_R}J_R\Psi$, with an additional $O_N(\epsilon_R)$ error. Its norm tends to one, so scalar normalization is legitimate. If the intrinsic soft parameters also satisfy $\tau_{a,R}\le\tau_R\to0$, the uniform bounded-soft-primitive estimate and (33)--(35) give

$$
\boxed{
\mathfrak j_{{\rm hard},\alpha}
\left(
\frac{\Phi_{\epsilon_R}J_R\Psi}
{\|\Phi_{\epsilon_R}J_R\Psi\|}
\right)
=
\frac q3+
O_N(R^{-1}+t_R+\epsilon_R+\sqrt{\tau_R})
\longrightarrow\frac q3 .
}
\tag{42}
$$

This conclusion retains the actual quartic support of the gate and all sixteen source equations. It provides no lower bound on exterior mass: the limit in (39) can lie wholly in the original root-core row. It therefore supplies no point-spectrum exclusion and no uniform mass-window limit as $N$ grows.

## Scope and the remaining interface

The new closed interface is the Hamiltonian Ward pairing for the specific smooth full-root coefficient and the full-radius scalar gate. It uses the actual weighted Hamiltonian residual, the smooth physical buffer, the true total radial Clifford intertwiner, and a bounded primitive approximation on the original form domain.

The unfiltered $F_\star\Psi$ is still not assigned a differentiated first-order source. A finite Clifford average or an additional spectral/polar operation has not been moved through this argument. In particular a normalized-charge averaging map can contain ordinary angular first-order commutators with $Y$; its total-$Y$ mixed intertwiner needs a separate proof. A sharp-band Gram inverse, an arbitrary spatial mask, and a child-only or free-center-only primitive remain outside the statement.

There is no claim that the complementary current is small. The original finite-mass positive point-spectrum question remains open.

This batch uses general proofs and actual source identities only. No numerical examples, matrix samples, rank scans, routine certificates, or independent audit task are introduced.


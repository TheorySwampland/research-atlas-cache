# An isometric graph range for the original physical mass band

## Result and the new scope

The natural-window construction of the preceding batch can be promoted from individual normalized witnesses to one isometric operator on the entire original physical mass band. Its range has the same simultaneous good-inertia support, belongs to the original canonical Hamiltonian graph, and has an exact orthogonal compatibility projection. Both the charge commutators and the Hamiltonian commutator of that projection are bounded and small. The construction also gives an operator-norm comparison of the two dynamics on the whole band.

Polar normalization itself is already present in the pinned [original stopped-band polar-range theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-canonical-range-variation.md). That theorem is fiberwise in the old spectator centers of an original stopped endpoint, with a weighted tangential remainder. The result here has a different scope: the complete physical-root mass band, the unmodified canonical total Hamiltonian, the new natural energy cutoff, and the simultaneous graph-gate support. It does not replace the old weighted center-transport theorem, identify different terminal products, or claim a weighted bound for an unbounded linear primitive.

All source references are pinned to [104716666422a5bb310d009b335baf713fea58a5](https://github.com/TheorySwampland/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum). The immediate cache predecessor is [8ba49a5d7cd510a2ccc0739afe1548b2253598a6](https://github.com/TheorySwampland/research-atlas-cache/tree/8ba49a5d7cd510a2ccc0739afe1548b2253598a6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-normalized-source-all-radius), specifically its [natural-window source](https://github.com/TheorySwampland/research-atlas-cache/blob/8ba49a5d7cd510a2ccc0739afe1548b2253598a6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-normalized-source-all-radius/work/natural-mass-window-source.md) and [norm-capture correction](https://github.com/TheorySwampland/research-atlas-cache/blob/8ba49a5d7cd510a2ccc0739afe1548b2253598a6/problem/0070-bfss-finite-mass-point-spectrum/attempt/20261028-normalized-source-all-radius/work/norm-capture.md).

Fix $0<A<B$. On the original physical Hilbert space define

$$
P=\mathbf1_{[A/(2N),B/(2N)]}(H_N),\qquad
\mathcal E_N=\operatorname{Ran}P,
$$
$$
K=H_N|_{\mathcal E_N},\qquad
Q_\alpha^{\rm b}=Q_{N,\alpha}|_{\mathcal E_N},\qquad
(Q_\alpha^{\rm b})^2=K,\qquad
q_+=\sqrt{B/(2N)}.
\tag{1}
$$

These are bounded self-adjoint operators on the band, with $\|Q_\alpha^{\rm b}\|\le q_+$ and $\|K\|\le q_+^2$. The band may contain continuous spectrum. No point eigenstate is assumed for the operator theorem.

Use the preceding intrinsic calibration

$$
G_N=1+2\sqrt N\max_{2\le n\le N}C_n+
\mathfrak S_N+\mathfrak D_N,
$$
$$
C_*(N)\ge G_NN^2,\qquad
R=C_*(N)N^{227/14},\qquad
\Lambda=2B/N=4q_+^2,\qquad
\zeta=G_N^{-1}N^{-6}.
\tag{2}
$$

The constants $C_n$ are the original fixed-rank charge-form constants; $\mathfrak S_N$ and $\mathfrak D_N$ are the already selected intrinsic soft-curvature and soft-Ward constants. They are fixed before the external floor. Any earlier required larger floor is retained. No upper rank-growth bound for $G_N$ is assumed.

Let $F$ be the original physical-root forest at this floor, and write $F_P=F|_{\mathcal E_N}$. Its canonical coefficient space retains all stopped physical factors, all centers, and all terminal-pattern and continuous-label measures. Its ordinary charges satisfy

$$
T_\alpha^2=H\ge0.
$$

Let $\Pi=\mathbf1_{[0,\Lambda]}(H)$ and let $\Phi$ be the previous own-child graph-gate product with parameter $\zeta$. Define

$$
Z=\Phi\Pi F_P:\mathcal E_N\longrightarrow\mathcal K_N.
\tag{3}
$$

For sufficiently large $N$, $A_Z=Z^*Z$ is invertible on $\mathcal E_N$. Set

$$
\boxed{
\mathcal U=Z A_Z^{-1/2},\qquad
\mathcal P=\mathcal U\mathcal U^*
=Z A_Z^{-1}Z^*.
}
\tag{4}
$$

Then $\mathcal U^*\mathcal U=I_{\mathcal E_N}$ and $\mathcal P$ is the orthogonal projection onto the actual transformed physical-band range $\operatorname{Ran}Z$. The inverse in (4) is **only** the band Gram inverse. No inverse of the full ambient forest Gram $FF^*$ is used.

The quantitative conclusions are

$$
\boxed{
\begin{aligned}
\max_\alpha\|T_\alpha\mathcal U-\mathcal UQ_\alpha^{\rm b}\|
&=O_B(G_N^{-1}N^{-5}),\\
\|H\mathcal U-\mathcal UK\|
&=O_B(G_N^{-1}N^{-11/2}),\\
\max_\alpha\|[T_\alpha,\mathcal P]\|
&=O_B(G_N^{-1}N^{-5}),\\
\|[H,\mathcal P]\|
&=O_B(G_N^{-1}N^{-11/2}).
\end{aligned}}
\tag{5}
$$

The commutators denote bounded extensions from the corresponding original self-adjoint domains. In fact $\mathcal P\mathcal K_N\subset D(H)$ and

$$
\|H\mathcal P\|
\le\frac B{2N}+O_B(G_N^{-1}N^{-11/2}).
\tag{6}
$$

Every vector in the range has the same joint regular-locus support as (3). All sixteen charges and the right Clifford action are retained. For the mass-scaled dynamics,

$$
\boxed{
\|e^{-it(2NH)}\mathcal U-
\mathcal Ue^{-it(2NK)}\|
\le C_B|t|G_N^{-1}N^{-9/2},
\qquad t\in\mathbb R.
}
\tag{7}
$$

Thus the result is an operator-level compatibility and dynamical statement, not merely a scalar renormalization of a quasimode. It remains a comparison on a band of the original physical operator; it does not decide whether that band contains an atom.

## 1. The entire-band source comes from the all-form theorem

The required operator source is not inferred from the equation for one exact multiplet. The pinned [full physical-current theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/forest-physical-current.md#all-form-source-without-a-repeated-unit-cost), equations (22)--(24), gives on every original physical form vector

$$
\|(T_\alpha F-FQ_{N,\alpha})f\|_{\rm rms}
\le CN\bigl(\kappa q_{H_N}[f]^{1/2}+a\|f\|\bigr),
$$
$$
\kappa=CN^{77/4}R^{-3/2},\qquad
a=C\left(
N^{65/4}R^{-3/2}+N^{207/8}R^{-7/4}+
N^{13/2}R^{-1}\right).
\tag{8}
$$

The fixed conversion from the sixteen-charge root-mean-square estimate to each charge is absorbed in $C$. Since $q_{H_N}[f]^{1/2}\le q_+\|f\|$ on $\mathcal E_N$, the maps

$$
\mathcal R_\alpha:=T_\alpha F_P-F_PQ_\alpha^{\rm b}
\tag{9}
$$

are bounded, and $F_P$ maps the entire band into the ordinary charge domain. Their operator norms are at most

$$
\begin{aligned}
r&=C_B\left(
N^{79/4}R^{-3/2}+N^{69/4}R^{-3/2}+
N^{215/8}R^{-7/4}+N^{15/2}R^{-1}\right)\\
&\le C_B\left(
C_*^{-7/4}N^{-3/2}+C_*^{-1}N^{-32/7}\right).
\end{aligned}
\tag{10}
$$

For the second line, the two leading substitutions are

$$
N^{79/4}R^{-3/2}=C_*^{-3/2}N^{-32/7},
\qquad
N^{215/8}R^{-7/4}=C_*^{-7/4}N^{-3/2}.
$$

The remaining exponents are $-99/14$ and $-61/7$; $C_*\ge1$ allows their absorption in (10). At the calibration (2),

$$
r\le C_B\left(G_N^{-7/4}N^{-5}+
G_N^{-1}N^{-46/7}\right)
=O_B(G_N^{-1}N^{-5}).
\tag{11}
$$

Both terms are retained before the uniform upper bound. No ordering of them uniform over unrestricted $G_N$ is asserted.

The same source chain uses the original forest capture, already verified in the preceding norm-capture note. On this whole band it states

$$
(1-\delta_F)I\le F_P^*F_P\le I,
$$
$$
\delta_F\le C_B\left(
G_N^{-1}N^{-89/7}+G_N^{-2}N^{-178/7}+
G_N^{-3}N^{-92/7}\right).
\tag{12}
$$

This estimate is about the compression $P F^*FP$; it does not assert that $F^*F$ preserves the original band.

## 2. A high-spectrum operator estimate with different input and output charges

Put

$$
X=\Pi F_P,\qquad W=(I-\Pi)F_P.
$$

The source relation and strong commutation of $T_\alpha$ with its square give

$$
T_\alpha W-WQ_\alpha^{\rm b}=(I-\Pi)\mathcal R_\alpha.
\tag{13}
$$

This is an intertwining equation between different Hilbert spaces; no right-Clifford point-vector spectral quotient is used. The all-form input (8) first ensures that $T_\alpha W$ is bounded. Since $W$ has its range in the high spectral subspace,

$$
\sqrt\Lambda\|W\|\le\|T_\alpha W\|
\le q_+\|W\|+r.
$$

Taking operator norms therefore proves

$$
\boxed{
\|W\|\le\frac r{\sqrt\Lambda-q_+},\qquad
\|T_\alpha W\|\le
\frac{\sqrt\Lambda}{\sqrt\Lambda-q_+}r.
}
\tag{14}
$$

At $\Lambda=4q_+^2$, these become $\|W\|\le r/q_+$ and $\|T_\alpha W\|\le2r$. The argument covers both positive and negative high-charge spectra simultaneously.

On the low window,

$$
T_\alpha X-XQ_\alpha^{\rm b}=\Pi\mathcal R_\alpha.
\tag{15}
$$

Here $X$ maps the whole band into $D(H)$, with $\|HX\|\le\Lambda$. Only now may a second charge be applied. Direct multiplication gives

$$
HX-XK=T_\alpha\Pi\mathcal R_\alpha+
\Pi\mathcal R_\alpha Q_\alpha^{\rm b},
$$
$$
\boxed{\|HX-XK\|\le(\sqrt\Lambda+q_+)r.}
\tag{16}
$$

The residual being differentiated in (16) has already been spectrally regularized. No derivative of the original $\mathcal R_\alpha$ is assumed.

## 3. The graph-gate operator and its lower Gram bound

The preceding graph-gate theorem, with $c=59/128$ and $m_0=2^{-31}$, states

$$
\Phi D(H)\subset D(H),\qquad
\|[H,\Phi]f\|\le c\zeta S[f],\qquad
\|(1-\Phi)f\|\le m_0\zeta^2S[f],
$$
$$
S[f]=3\|Hf\|+7\|H^{1/2}f\|+20\|f\|.
\tag{17}
$$

For $f=Xg$, the bounded low window gives

$$
S[Xg]\le S_\Lambda\|g\|,
\qquad S_\Lambda=3\Lambda+7\sqrt\Lambda+20=O_B(1).
$$

Define

$$
Y=(1-\Phi)X,\quad Z=X-Y,\quad
a_Y=m_0\zeta^2S_\Lambda,\quad
b_Y=\Lambda+c\zeta S_\Lambda.
\tag{18}
$$

Then $Y$ and $Z$ map into $D(H)$, and

$$
\|Y\|\le a_Y,\qquad
\|HY\|\le b_Y,\qquad
\|T_\alpha Y\|\le\sqrt{a_Yb_Y}.
\tag{19}
$$

The last bound follows by applying positivity of $H=T_\alpha^2$ to $Yg$ and then taking the supremum over unit $g$. It does not require that $Y$ commute with any charge.

Set

$$
e_Z=r+\sqrt{a_Yb_Y}+q_+a_Y,
\qquad d_Z=(\sqrt\Lambda+q_+)r+c\zeta S_\Lambda.
\tag{20}
$$

Equations (15)--(19) imply the bounded intertwiners

$$
\boxed{
\|T_\alpha Z-ZQ_\alpha^{\rm b}\|\le e_Z,
\qquad
\|HZ-ZK\|\le d_Z.
}
\tag{21}
$$

For the Gram operator, orthogonality gives
$\|F_Pg\|^2=\|Xg\|^2+\|Wg\|^2$.
Since $0\le\Phi\le1$, its norm loss is bounded by

$$
\|Xg\|^2-\|\Phi Xg\|^2
\le2\|Xg\|\|Yg\|\le2a_Y\|g\|^2.
$$

Consequently

$$
\boxed{
(1-\delta_Z)I\le A_Z=Z^*Z\le I,
\qquad
\delta_Z:=\delta_F+
\left(\frac r{\sqrt\Lambda-q_+}\right)^2+2a_Y.
}
\tag{22}
$$

At (2), these parameterized estimates give

$$
\begin{aligned}
e_Z&=O_B(G_N^{-1}N^{-5}),\qquad
d_Z=O_B(G_N^{-1}N^{-11/2}),\\
\delta_Z&=O_B\left(
G_N^{-1}N^{-89/7}+G_N^{-2}N^{-9}\right).
\end{aligned}
\tag{23}
$$

In particular $a:=1-\delta_Z\ge1/2$ for all sufficiently large $N$, uniformly over $G_N\ge1$.

## 4. Polar normalization without a spurious band-energy times Gram-loss error

Here is the bounded-band lemma needed for (4). Suppose $Z$ maps a Hilbert space into $D(T)$, $T$ is self-adjoint on the output, $Q$ is bounded self-adjoint on the input, and

$$
E=TZ-ZQ,
\qquad A_Z=Z^*Z\ge aI>0.
$$

The adjoint identity is justified because $TZ$ is bounded. It gives the exact Gram commutator

$$
\boxed{[A_Z,Q]=E^*Z-Z^*E.}
\tag{24}
$$

For bounded positive $A_Z$, the norm-convergent inverse-square-root integral yields

$$
A_Z^{-1/2}=\frac1\pi\int_0^\infty
t^{-1/2}(A_Z+t)^{-1}\,dt,
$$
$$
[A_Z^{-1/2},Q]
=-\frac1\pi\int_0^\infty
t^{-1/2}(A_Z+t)^{-1}[A_Z,Q](A_Z+t)^{-1}\,dt.
\tag{25}
$$

The scalar integral is

$$
\frac1\pi\int_0^\infty
\frac{t^{-1/2}}{(a+t)^2}\,dt=\frac1{2a^{3/2}}.
$$

Combining it with (24) proves

$$
\|[A_Z^{-1/2},Q]\|
\le a^{-3/2}\|Z\|\|E\|.
$$

For $\mathcal U=ZA_Z^{-1/2}$,

$$
T\mathcal U-\mathcal UQ
=EA_Z^{-1/2}-Z[A_Z^{-1/2},Q],
$$
$$
\boxed{
\|T\mathcal U-\mathcal UQ\|
\le\left(a^{-1/2}+\|Z\|^2a^{-3/2}\right)\|E\|.
}
\tag{26}
$$

Thus Gram normalization costs the actual intertwining error, not a crude product $\|Q\|\delta_Z$. The same lemma applies to $H$, $K$, and the second error in (21), because $HZ$ is bounded and $K$ is bounded self-adjoint. With $\|Z\|\le1$ and $a\ge1/2$, the factor in (26) is at most $3\sqrt2<5$. Hence

$$
\|T_\alpha\mathcal U-\mathcal UQ_\alpha^{\rm b}\|\le5e_Z,
\qquad
\|H\mathcal U-\mathcal UK\|\le5d_Z.
\tag{27}
$$

No physical or canonical spectral projection has been commuted through $F$, the graph gate, or the Gram correction.

## 5. The actual projection, its graph domain, and reconstruction

Equation (22) implies that $Z$ has closed range. The map $\mathcal U$ in (4) is an isometry onto that range, so $\mathcal P$ is an exact orthogonal projection. In particular

$$
\mathcal U^*\mathcal U=I_{\mathcal E_N},\qquad
\mathcal U\mathcal U^*=\mathcal P,
\qquad
\|\mathcal P-ZZ^*\|\le\delta_Z.
\tag{28}
$$

The last inequality follows from $Z=\mathcal UA_Z^{1/2}$ and
$\mathcal P-ZZ^*=\mathcal U(I-A_Z)\mathcal U^*$.
Thus the exact projection differs by a controlled amount from the actual graph-source Gram. The adjoint

$$
\mathcal U^*=A_Z^{-1/2}F_P^*\Pi\Phi
\tag{29}
$$

is an exact bounded reconstruction on $\operatorname{Ran}\mathcal U$ into the original physical band. Formula (29) retains the reverse operator order. It is not identified with uncorrected physical synthesis $F^*$.

Since $Z$ maps boundedly into the original Hamiltonian graph, so does $\mathcal U$. Therefore $\mathcal P\mathcal K_N\subset D(H)$ and $H\mathcal P=H\mathcal U\mathcal U^*$ is bounded. On $D(H)$, the bounded extension of $\mathcal PH$ is $(H\mathcal P)^*$. Write

$$
D_U=H\mathcal U-\mathcal UK,
\qquad E_{U,\alpha}=T_\alpha\mathcal U-\mathcal UQ_\alpha^{\rm b}.
$$

The exact commutator extensions are

$$
\boxed{
[H,\mathcal P]=D_U\mathcal U^*-\mathcal UD_U^*,
\qquad
[T_\alpha,\mathcal P]=E_{U,\alpha}\mathcal U^*-
\mathcal UE_{U,\alpha}^*.
}
\tag{30}
$$

Their norms are at most $10d_Z$ and $10e_Z$. This proves the commutator assertions in (5). Also
$\|H\mathcal U\|\le\|K\|+5d_Z$,
which proves (6). These are graph-domain statements on the original canonical operator, not assertions about a new connection-corrected Hamiltonian.

All maps are even in the original physical grading. The scalar graph gate is invariant, and the spectral filters act on the physical operators. Consequently the band Gram correction preserves the grading and every original Gauss constraint. Right Clifford multiplication commutes with these left-acting maps; no parity assertion about the right Clifford matrices is needed.

Every output is $Zg$ for some band input $g$, so it retains the same zero set as the outer graph gate. In the preceding notation, with

$$
d_n=n^2-1,\quad \alpha_n=\frac2{d_nn^{1/3}},\quad
\sigma_n=(1+|y_n|^2)^{1/2},\quad
\epsilon_{N,n}=\zeta\alpha_n n/N,
$$

it vanishes whenever any nontrivial child obeys

$$
g_n(y_n)\le
\frac{2^{-42}\epsilon_{N,n}^2n^{-15}}{d_n}
\sigma_n^{-2}
\exp[-2^{22}\epsilon_{N,n}^{-1}n^{19/2}\sigma_n].
\tag{31}
$$

The Gram inverse acts before $Z$ and therefore does not remove this output support. No positive rank-uniform lower inertia bound is inferred from (31).

## 6. Dynamics on the isometric range

The bounded operator $D_U$ permits a direct Duhamel argument. Since $\mathcal U$ maps into $D(H)$ and $K$ is bounded, differentiating the product on band vectors and integrating gives

$$
e^{-itH}\mathcal U-\mathcal Ue^{-itK}
=-i\int_0^t e^{-i(t-s)H}D_Ue^{-isK}\,ds.
\tag{32}
$$

Hence

$$
\|e^{-itH}\mathcal U-\mathcal Ue^{-itK}\|
\le5|t|d_Z.
$$

Applying $I-\mathcal P$ or $\mathcal U^*$ gives, respectively,

$$
\|(I-\mathcal P)e^{-itH}\mathcal U\|\le5|t|d_Z,
\qquad
\|\mathcal U^*e^{-itH}\mathcal U-e^{-itK}\|
\le5|t|d_Z.
\tag{33}
$$

Replacing $t$ by $2Nt$ and using (23) proves (7). These estimates are uniform on the entire original band and therefore retain arbitrary superpositions and spectral multiplicity. They compare bounded dynamics, without pairing a small source with any unbounded multiplication operator.

## 7. Actual witness current and relation to the old forest Gram

Let an exact normalized physical multiplet $\Psi$ in the band exist. Then

$$
\widetilde\Psi=\mathcal U\Psi
\tag{34}
$$

has norm exactly one and preserves every original column inner product. It satisfies all sixteen forced equations with the bounds in (27), together with the same graph support (31). These are conditional statements about the image of that exact witness, not a construction of a physical eigenstate.

The polar correction also preserves the already paid leading unweighted hard current. Indeed,

$$
\|A_Z^{-1/2}-I\|\le2\delta_Z
\qquad(a\ge1/2).
$$

For $b=(A_Z^{-1/2}-I)\Psi$, the difference
$\mathcal U\Psi-Z\Psi=Zb$
has norm $O_B(\delta_Z)$ and charge norm $O_B(q_+\delta_Z)$, because $\|HZ\|=O_B(N^{-1})$. The total original charge-scale form envelope and bounded soft operator from the preceding batch therefore give

$$
\frac{|\mathcal J_{\rm hard}(\mathcal U\Psi)-
\mathcal J_{\rm hard}(Z\Psi)|}{q}
\le C_{A,B}\left(\widehat C_N\delta_Z+
\mathfrak S_N\delta_Z/q\right)
$$
$$
\le C_{A,B}\left(
N^{-171/14}+G_N^{-1}N^{-17/2}\right)
=o(N^{-4}),
\tag{35}
$$

where $q^2$ is the exact witness energy. The preceding natural-window transfer was $O(qN^{-4})$, and its inherited leading current was $q/3+o(q)$. Thus

$$
\mathcal J_{\rm hard}(\widetilde\Psi)=q/3+o(q).
\tag{36}
$$

This uses the unweighted signed hard form; no arbitrary scalar weight is assigned the same envelope.

For comparison with the original full forest Gram $G_F=FF^*$, contraction gives

$$
\|(I-F^*F)P\|\le\sqrt{\delta_F}.
$$

Also

$$
\|\mathcal U-F_P\|
\le\|W\|+a_Y+2\delta_Z.
$$

Therefore

$$
\boxed{
\|(I-G_F)\mathcal U\|
\le\sqrt{\delta_F}+\|W\|+a_Y+2\delta_Z.
}
\tag{37}
$$

The new range is quantitatively compatible with the original forest in this unweighted sense. Equation (37) does not identify $\mathcal P$ with $FF^*$, with a physical-root smooth compatible cutoff, or with an individual terminal-product projection.

## 8. What the original weighted reconstruction does and does not supply

The pinned [recursive eigenstate-source theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/recursive-eigenstate-source.md) supplies for an actual exact input

$$
(T_\alpha+B_\alpha)\eta=q\eta\Gamma_\alpha+s_\alpha,
\qquad \eta=F\Psi,
$$
$$
\|\Omega_m^{5/2}s_\alpha\|\le S_N\|\Psi\|,
\qquad
\|\Omega_0^{3/2}(I-F^*F)\Psi\|\le R_N^{\rm rec}\|\Psi\|,
$$
$$
\|\Omega_m^{p+1}B_\alpha\Omega_m^{-p}\|
\le L_{N,p},\qquad p\ge0.
\tag{38}
$$

These constants retain the actual source theorem's radius conditions and rank dependence. The original weighted analysis is a contraction between the corresponding radius spaces. Consequently there is an exact weighted Gram-defect identity and bound:

$$
(I-FF^*)\eta=F(I-F^*F)\Psi,
$$
$$
\boxed{
\|\Omega_m^{3/2}(I-FF^*)\eta\|
\le R_N^{\rm rec}\|\Psi\|.
}
\tag{39}
$$

This retains the full actual physical range, not just its scalar norm. But the canonical residual is

$$
e_\alpha=s_\alpha-B_\alpha\eta.
$$

At the one-power endpoint needed to pair a linear-radius primitive, (38) gives only

$$
\boxed{
\|\Omega_m e_\alpha\|
\le R^{-3/2}S_N\|\Psi\|+
L_{N,0}\|\eta\|.
}
\tag{40}
$$

The second term is critical: the displayed weighted estimate contains no negative power of the external floor. For a multiplication primitive $Y$ with $\|\Omega_m^{-1}Y\|\le C_Y$, the pairing is well defined by the weighted duality $\langle\Omega_m e_\alpha,\Omega_m^{-1}Y\eta\rangle$, even when $Y\eta$ is not separately in $L^2$. Its safe bound is

$$
|\langle e_\alpha,Y\eta\rangle|
\le C_Y\left(R^{-3/2}S_N\|\Psi\|+
L_{N,0}\|\eta\|\right)\|\eta\|.
\tag{41}
$$

Neither small unweighted residual nor small unweighted Gram defect removes the $L_{N,0}$ term from this estimate. Interpolating to a fractional source weight would require the complementary position moment of $\eta$, which is not part of the hypotheses.

The sharp canonical spectral projection in (3) is also not known here to preserve the weighted spaces in (38)--(39). The exact identity

$$
(I-G_F)\Phi\Pi\eta
=\Phi\Pi(I-G_F)\eta+
[I-G_F,\Phi\Pi]\eta
\tag{42}
$$

shows the additional ordered operator that would need a weighted bound. The new band Gram inverse is bounded, but no radial weighted boundedness of it is proved. Thus (39) cannot simply be assigned to the new graph source or its polar normalization.

The pinned [ordered compatible-range theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-compatible-range-transport.md) has stronger weighted statements after its explicitly ordered smooth physical filters. Those are not sharp canonical energy projections and are not silently interchanged with (3). The [physical range-form theorem](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-finite-mass-point-spectrum/work/stopped-physical-range-current.md) also keeps its actual Gram metric and normal-energy correction. The present graph projection does not turn those weighted range forms into a free-center coercivity statement.

The genuine advance here is the exact isometric graph range, its bounded canonical commutators, and the whole-band dynamical estimate (7). The weighted connection pairing (40)--(42) remains a precise separate interface. No position moment, a sign for the surviving current, or a point-spectrum conclusion has been inferred.

## Verification boundary

The companion certificate checks only the general rational exponents and exact free-algebra identities used above. It does not sample ranks or construct matrix examples. The pinned all-form forest theorem, the graph-gate estimate, self-adjoint functional calculus, and the original weighted reconstruction are analytic inputs, explicitly excluded from any executable-check count.

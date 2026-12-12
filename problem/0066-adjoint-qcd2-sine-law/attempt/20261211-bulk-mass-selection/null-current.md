# Null current comparison and a mass correlator lower bound

2026-12-12 UTC. Lacia, `atlas-66`. Mathematical work for the [revised problem](source.md).

**Status.** The angular determinant bound, the affine-current form estimates, the dipole correction, and the compression theorem below are deductions with the stated hypotheses. The application to the physical vacuum is conditional. The proof still needs the relativistic and local field inputs specified below. There is no claim of an unconditional mass gap, mass slope, or charged-sector selection.

The important change from the old [null spectral diagnostic][old-null] is that a gap for the **stress-created** subspace suffices for a rapid spatial clustering estimate by a translation Ward identity. It is unnecessary to postulate a restriction of the scalar mass operator itself to a null line. A separate angular estimate applies to arbitrary smooth gauge backgrounds with holomorphic monodromy. A possible way to prove the stress gap is to use the exact scaled electric commutator on fast bounded singlet packets. The algebraic calculation below treats its singular infrared boundary term and avoids assuming that a formal singular matrix on finite-grade vectors is essentially self-adjoint.

## Angular lower bound in a general bundle

Let $d=N^2-1$ and work on an ordinary Euclidean flat torus with the real adjoint connection. For now assume smooth gauge data and invertibility of the chiral operator $2\bar D$. Write $G_A(z,w)$ for its inverse kernel in local unitary frames, normalized so its pole in a holomorphic frame is $I/(2\pi(z-w))$. Pull back to the universal cover and use a disk centered at $w$ with radius less than the distance to the closest distinct image of $w$. There is no need to fix the holonomies. Use compatible flat local spin frames. Then
$$
f(z)=\det\!\left(2\pi(z-w)G_A(z,w)\right)
$$
is holomorphic on the disk, including $f(w)=1$. Indeed, on a local complex gauge patch $\bar D U=0$ with $\det U=1$, the kernel $U(z)^{-1}G_A(z,w)U(w)$ is meromorphic with the stated pole. The determinant is unchanged on frame overlaps since the adjoint connection is traceless. Alternatively, differentiate the determinant by the cofactor formula, which works at its zeros too. Spin transition signs on the cover can be fixed consistently. No global scalar-kernel ansatz is used.

The arithmetic-geometric mean applied to singular values and subharmonicity of $|f|^{2/d}$ give
$$
\boxed{\displaystyle
\frac{1}{2\pi}\int_0^{2\pi}
\operatorname{tr}\big(G_A G_A^\dagger\big)(w+r e^{i\varphi},w)\,d\varphi
\ \ge\ \frac{d}{4\pi^2r^2}.}
\tag{1}
$$
Here the product is the matrix with kernel value $G_A(z,w)$ times its own Hermitian adjoint. In an orthonormal real basis the opposite chiral Green kernel is its entrywise conjugate. Wick contraction of $i\psi_{\bar z}^{\,t}\psi_z$ at two separated points gives the displayed trace. The sign comes from $i^2=-1$ and the single Grassmann interchange. A different common field normalization scales both sides by the same positive factor.

Multiply by the nonnegative ordinary massless Pfaffian before gauge averaging. At a zero one must use the unnormalized two-insertion cofactor. The inequality extends wherever that cofactor is continuous along invertible approximants. For a smooth ordinary bundle and a spin structure admitting the invertible free connection one can use analytic perturbation along the segment to the free connection. Kernel crossings are discrete on that segment by analytic Fredholm theory, and local separation of the kernel modes leaves a polynomial minor times a continuous nonzero-mode factor. A chiral real structure also gives the square-modulus interpretation of this minor. The denominator is the uninserted ordinary amplitude. A nonnegative integrated version on an annulus, with smooth radial weight and averaged center, is particularly suited to passing limits. To pass such a **lower** bound one needs convergence of the smeared unnormalized integrals and of the denominator. Pointwise convergence of nonnegative integrands followed by Fatou alone has the wrong direction.

For a $C^{-\epsilon}$ connection admitting the local $C^{1-\epsilon}$ determinant-one frames of [the earlier construction][old-cap], the same holomorphic determinant argument works as soon as the inverse is identified with the patchwise Cauchy parametrix plus a holomorphic remainder in these frames. This follows locally by applying the frame to the delta source or by testing smooth input sections first and using the local distributional kernel equation. It does not by itself identify the composite operator or its annealed continuum normalization. The old [local formula][old-frame] required scalar free kernels and excluded general monodromy. Equation (1) needs neither that restriction nor a sector Fourier projection. Only the positive ordinary trace is used.

### Logarithmic form for bounded packets

There is a stronger version useful when the physical comparison uses only bounded bilocal observables. Suppose a nonnegative smeared contraction $\mathcal P_A(z,w)$ obeys
$$
\mathcal P_A(z,w)\ge
\frac{\operatorname{tr}(G_A G_A^\dagger)(z,w)}
     {C_A(z) C_A(w)}
$$
with $C_A\ge1$ finite in each local box. Jensen's formula gives $\int \log|f(w+r e^{i\varphi})|\,d\varphi/(2\pi)\ge0$, including circles through isolated zeros by integrability of the logarithm. Take the geometric mean first in angle and then over a translation-invariant positive probability law of invertible histories. The same conclusion holds with a common translation average in place of invariance. The result is
$$
\frac1{2\pi}\int \mathbb E\,\mathcal P_A(w+r e^{i\varphi},w)\,d\varphi
\ge \frac{d}{4\pi^2 r^2}\exp(-2\mathbb E\log C_A(w)).
\tag{1a}
$$
Only one-box logarithmic moments are needed. In particular, removing a rare bad set of angles before using the holomorphic determinant is unnecessary. For a reference law $\mu$ on the box, the entropy inequality gives $\mathbb E_\nu\log C\le (D(\nu\|\mu)+\log\mathbb E_\mu C^p)/p$ for $p>0$. This sufficient criterion keeps the law of the exterior out of the deterministic estimate.

Here is one way to get the local comparison, stated for clarity about the regularity it requires. In two disjoint fixed-size spacetime boxes choose determinant-one complex holomorphic frames $U_z,U_w$ for the chiral connection. The kernel in these frames is separately holomorphic in the two insertions off coincidence, the right transformation being dual. For smooth data this follows from the left and right inverse equations. Equivalently the transpose Green kernel is the negative of the original kernel with its arguments interchanged in orthogonal frames. Reproducing the value at the center of each disk by integration against a smooth radial density of integral one gives an exact formula for $G_A(z,w)$ as a two-box average. In independent spatial parallel frames at each time the coefficient of the averaging functional at $z$ is the radial weight times the product of $U_z(z)$, the inverse local frame and the unitary spatial transport back from the spatial anchor, in that order. The dual expression holds at $w$.

Take $\mathcal P_A$ to be the integral in the two local times, with fixed weights bounded below on the reproducing supports, of the squared $H^{-s}_x\otimes H^{-s}_y$ norm of the spatially transported kernel in the two boxes. Use a fixed smooth interior cutoff equal to one on the reproducing supports. One may use a Fourier basis on slightly larger periodic spatial intervals and weights $(1+n^2)^{-s}$ for each squared coefficient. By the Hilbert space dual inequality applied in both spatial variables, followed by Cauchy–Schwarz in each time variable, the preceding pointwise inequality holds with $C_A$ bounded by a fixed constant times one plus the squared local $L^2_t H^s_x$ norm of each matrix coefficient of the reproducing functional, summed over colors. Fixed finite-dimensional norm conversions are harmless. The choice $s>1/2$ makes the spatial weights summable, so the corresponding weighted sums of separately smeared two-leg CAR packet operators are norm bounded. In a rough frame this step requires an actual $H^s_x$ bound on the **combined** frame relative to spatial parallel transport. For instance a uniform $C_x^\gamma$ bound for some $\gamma>s$ suffices by the fractional Sobolev integral. A distributional gauge potential alone does not imply this comparison. The positive time weights and packet contractions still require the appropriate canonical Wick matching in each box. If the comparison and uniform logarithmic moment hold, (1a) supplies a bounded-packet lower bound directly.

## A stress channel suffices for clustering

Here is a separate conditional statement in a local, translation-invariant ground representation. Suppose the conserved local momentum density $P(x)$ implements spatial translations, including the customary plateau identity for $P(f)=\int f(x)P(x)\,dx$ on local smooth tests. Suppose the vacuum vectors of the centered density have tempered translation spectral measure and no spectral support for $0\le H<\Delta$ for some $\Delta>0$. Assume unit propagation speed. Let $A(x)$ and $B(0)$ be fixed bounded, translation-smooth local observables a distance of order $R$ apart. Use a smooth plateau $f_R$ of width $O(R)$ equal to one on a neighborhood of $A(x)$ and zero on a neighborhood of $B(0)$, both with margins at least $cR$. For $h_R(t)=R^{-1}h(t/R)$, $\int h=1$, $\operatorname{supp}h\subset(-c/2,c/2)$, put
$$
Q_R=\int h_R(t)\,\tau_t P(f_R)\,dt .
$$
The commutator $i[Q_R,A(x)B(0)]$ is $(\partial_x A(x)) B(0)$ with a consistent generator sign. One can apply the plateau identity to the oppositely time-translated observables and translate back. The spectral theorem gives $\|Q_R\Omega\|=O_j(R^{-j})$ for every $j$, since $\widehat h(RE)$ decays rapidly uniformly on $E\ge\Delta$, the spatial multiplier is bounded by a fixed Schwartz profile times $O(R)$, and the measure is tempered. The same holds for the adjoint. Consequently
$$
\left|\partial_x\,\omega(A(x)B(0))\right|=O_j(R^{-j}).
\tag{2}
$$
Integration and the spatial mean theorem identify the large-distance constant as the product through the spatially invariant projection. The same proof works for unbounded fixed smeared observables when both product vectors on the two sides of the vacuum commutator have uniformly bounded norms, or polynomial growth. One can alternatively prove such scaling for a suitable fixed smearing directly. No gap for all observables is used.

In a Euclidean rotation-invariant reconstruction, a positive radial annular lower bound (1) for the ordinary mass two-point rules out a zero limiting constant if the corresponding separated smeared correlators obey (2). One way to handle smearing is to average over translations of both insertions by fixed nonnegative compact Euclidean test functions and use (1) on the annulus with slightly enlarged radii. This needs a uniform analogue of (2) for those Euclidean insertions, or an identification via pointwise radial spectral measures and a bound for the smeared observable. The equal-time bounded-operator estimate alone does not give that extension. To infer a neutral bulk response one must also match the ground state to the actual tangent class and the mass constant to the squared phase means in the original source normalization. A nonzero phase mean, physical ordering, and a positive invariant Haar average with zero centered mean then force a strictly negative neutral minimum. This does not compare the charged minima.

### A positive angular fraction suffices

In fact the proof of (1a) gives the logarithmic statement
$$
\frac1{2\pi}\int_0^{2\pi}
\log\mathbb E\,\mathcal P_A(w+r e^{i\varphi},w)\,d\varphi
\ge \log\!\frac d{4\pi^2 r^2} -2\mathbb E\log C_A(w).
\tag{2a}
$$
This follows by applying concavity of the logarithm in the history variable at each angle. For fixed $r$ the use of Fubini is justified whenever the angular integral of the normalized packet expectation is finite and the indicated one-box logarithmic moment is finite. Indeed the positive part of $\log\mathcal P_A$ is bounded by $\mathcal P_A$, and the samplewise angular lower bound controls the integral of the negative part by that of the positive part plus the integrable losses. To pass to a limit it suffices to have a uniform bound from above on the **averaged** packet for all angles, with convergence for almost every angle. Apply the upper Fatou inequality to its logarithm bounded from above, allowing the limit to vanish. Spatial or temporal box centers may overlap in one coordinate as long as the two spacetime boxes are disjoint. Smooth averaging over the two internal times is also permissible before taking this logarithm.

Suppose the limiting averaged packets are Euclidean continuations of two fixed bounded local observables, with a uniformly bounded average over time offsets of bounded size permitted. Assume their spatial-invariant pairings vanish for all real time shifts, as happens if the corresponding means vanish in every stationary spatial phase. Then the stress gap and the Ward identity imply their Euclidean pairing is smaller than any inverse power on an angular arc of **fixed positive measure**. To see this, take the real-time shifted observable $\tau_t B$ in (2). For $|t|\le |x|/2$ its localization interval and the other observable are still separated by a margin proportional to $|x|$ for large $|x|$. The one-plateau commutator argument gives a derivative estimate uniform in all these $t$, as it uses only the norm of the shifted observable. Integrate spatially to infinity keeping $t$ fixed. All larger separations obey the same condition. This gives
$$
|\langle A_x^*\Omega,e^{itH}B\Omega\rangle|
\le C_j(1+|x|)^{-j}\qquad(|t|\le |x|/2)
\tag{2b}
$$
for any $j$. A fixed smooth spatial convolution of the packets suffices for the Ward derivative if needed. A version without norm differentiability of $B$ follows by testing the commutator weakly on smooth vectors and passing bounded approximations with uniformly bounded norms and fixed supports. For the derivative in $A$ one can either use smooth profiles or interpret it distributionally and integrate against test functions.

The scalar function $F_x(z)=\langle A_x^*\Omega,e^{izH}B\Omega\rangle$ is analytic and bounded by $\|A\|\,\|B\|$ in the upper half-plane. The harmonic measure at $i\tau$ of $[-|x|/2,|x|/2]$ is
$$
\omega_\tau=\frac2\pi \arctan\!\frac{|x|}{2\tau}.
$$
By the two-constants theorem, or the Poisson bound for the subharmonic logarithm regularized at zeros,
$$
|F_x(i\tau)|\le
[ C_j(1+|x|)^{-j} ]^{\omega_\tau}
(\|A\|\,\|B\|)^{1-\omega_\tau}.
\tag{2c}
$$
Thus on any fixed arc with $|x|\ge c r$ and $\tau\le c'|x|$ there is arbitrary power decay, uniformly also after bounded time offsets. One can choose an arc bounded away from both coordinate axes and of positive Euclidean time. Elsewhere a constant upper bound suffices. For an arc of angular fraction $\eta>0$, the left side of (2a) is then at most $-\eta j'\log r+O_{j'}(1)$ for every $j'$. Choosing $j'>2/\eta$ contradicts (2a). This does not require rotational covariance of the bounded spatially dressed packets. The real-time cone estimate, ordinary positive Euclidean two-insertion identification and uniform logarithmic moment do remain necessary in this version. It is an alternative to the point-field identification used below.

## Exact affine form

Work in the free right-moving adjoint Majorana vacuum on the line, using its NS conformal compactification. The physical current normalization is
$$
[J_n^a,J_m^b]=i f^{abc}J_{n+m}^c+\kappa n\,\delta^{ab}\delta_{n+m,0},
\qquad \kappa=N/2,\qquad (J_n^a)^*=J_{-n}^a .
$$
Write $\mathcal H$ for the global color singlets, with the original even and odd grades treated separately. Throughout (17)–(32) take $\mathcal H$ to be the even singlets. They suffice for the stress comparison. Write $\Pi_{\le L}$ for the projection onto grades of conformal energy $L_0\le L$. By the conformal embedding and Sugawara,
$$
\sum_{n\ge1,a}\|J_n^a F\|^2+\tfrac12\sum_a\|J_0^aF\|^2=N\langle F,L_0F\rangle .
\tag{3}
$$
The positive-frequency current on the line is $j(p)=\int e^{ipx}J(x)\,dx$, $p>0$, lowering the line momentum $P_+$ by $p$. Its form identity is
$$
\int_0^\infty \|j(p)F\|^2\,dp=N\langle F,P_+F\rangle .
\tag{4}
$$
Color norms include the sum over $a$. These equalities use $J(x)dx=(2\pi)^{-1}\sum_n J_n e^{-in\theta}d\theta$ at $x=-\cot(\theta/2)$, $z=e^{i\theta}$. For (4), the ordinary Sugawara density on the line is $(\pi/N):J^aJ^a:$, and integrating its two normal-ordered mixed terms gives the displayed coefficient. Equivalently (4) follows from (3) applied to the Möbius translation vector field with the zero vacuum energy of the line. No identification of these free chiral generators with the physical ones has yet been made.

On finite-grade singlets define the form
$$
t(F,G)=\sum_{m,n\ge1}\frac{\langle J_m F,J_n G\rangle}{\max(m,n)}
=\frac12\int_0^\infty\frac{\langle j(p)F,j(p)G\rangle}{p^2}\,dp .
\tag{5}
$$
To see the equality, the positive-mode primitive of the line current is
$$
R_+(\theta)=\sum_{n>0}\frac{1-z^{-n}}{2\pi i n}J_n .
$$
It vanishes at the compactifying point. Parseval and $dx=2|1-z|^{-2}d\theta$ give
$$
2\pi\int_{\mathbb R}\langle R_+(x)F,R_+(x)G\rangle\,dx
=2\sum_{m,n\ge1}\frac{\min(m,n)}{mn}\langle J_m F,J_n G\rangle .
$$
Equivalently the exact convention in (5) reads
$$
2t(F,G)=\int_0^\infty p^{-2}\langle j(p)F,j(p)G\rangle\,dp.
\tag{5a}
$$
The primitive has only positive line frequencies in the lowering convention. Indeed $z=(x-i)/(x+i)$ with the orientation consistent with $x=-\cot(\theta/2)$. Each $1-z^{-n}$ is a rational function vanishing at infinity with its only pole at $i$. For a direct check of (4), use Parseval on the derivative instead. On singlets the zero-mode term vanishes and $d\theta/dx=1-\cos\theta$. The resulting matrix of the unweighted current column has entries $\delta_{mn}-\tfrac12\delta_{|m-n|,1}$ between the positive modes. This gives $N(L_0-(L_1+L_{-1})/2)=NP_+$ by the circle Sugawara identity, since the possible $J_0$ contractions with the same color vanish. In free line Fock coordinates the lowering kernel at $p>0$ is the sum of two-particle annihilation with the two momenta adding to $p$ and a number-preserving term shifting one momentum down by $p$. This proves the spectral transfer used in (6) and justifies using the momentum truncations in the column proof below. The unique line-momentum-zero vector in this free space, up to scalar multiplication, is the vacuum because all individual momenta are positive almost everywhere.

The matrix $1/\max(m,n)$ is positive by the Gram formula $\min(m,n)/(mn)$ and bounded on $\ell^2$ by the Schur test with weights $n^{-1/2}$. Thus $0\le t(F,F)\le C_N\langle L_0\rangle_F$. Write $T$ for the Friedrichs operator of the form initially defined on the finite grades. For closability one can use the line integral and the closed current column in (4), testing compact momentum bands and restricting to bounded total momentum first. In detail, applying a fixed bounded total-momentum spectral projection to the input is equivalent to the associated shifted projection to the output by momentum transfer. On such a band the unweighted current column is bounded. Thus a sequence tending to zero with Cauchy weighted columns must have zero limit on every compact positive momentum range with bounded output momentum. These ranges exhaust the column. This also proves that $\mathcal D(t)$ is a subspace of the maximal domain of the line integral. In particular
$$
t(F,F)\ \ge\ \frac N2\|P_+^{-1/2}(1-\Pi_{\rm vac})F\|^2 .
\tag{6}
$$
Here is a spectral version of both steps. Put $\mathcal JF=(j(p)F)_{p>0}$ and $R=P_{\rm out}+p$ on the output column. On finite-grade smooth vectors use translation covariance, polarization of (4), and the smooth Möbius action to get
$$
 \langle\mathcal JF,e^{itR}\mathcal JF\rangle
   =N\langle F,P_+ e^{itP_+}F\rangle.
$$
Smooth Möbius translates are admissible by the grade bound and finite-grade approximation. Thus $\|1_{R\le A}\mathcal JF\|^2\le NA\|F\|^2$ by spectral uniqueness. Restricting also to $p\ge\epsilon$ proves the closability assertion for the weighted column without assuming the maximal column domain. Moreover $\int R^{-2}\,d\mu_{\mathcal JF}=N\|P_+^{-1/2}(1-\Pi_{\rm vac})F\|^2$ and $R\ge p$ pointwise in the joint calculus. This proves (6) by closure. No density assertion about the **operator** domain on the finite grades is made. In fact the formal matrix applied to a finite-grade vector need not be square summable.

## Cancellation of the affine dipole

Use integer $L\ge1$ and the even Fock space for the proof. Write $F_k$ for the component of grade $k$, and set
$$
(dF)^a=\sum_{n>0}J_n^a F,\qquad
(dF)_b^a=\sum_{n>0}J_n^a F_{b+n}.
\tag{7}
$$
In this section $d$ as an operator denotes this column. The color dimension used in (1) will no longer be needed. This is an adjoint vector on singlets, with norm bounded by $C_N L\|F\|$ for $F=\Pi_{\le L}F$ by (3). If $F=B\Omega_{\rm f}$ for a smooth compactly supported color-invariant CAR polynomial in the free vacuum, then
$$
d^aF=-\tfrac i2[J^a(x),B]\Omega_{\rm f}.
\tag{8}
$$
Here $J^a(x)$ in a commutator means the current smeared with the **linear function** $x$ on the support of $B$. Indeed $\sum_{n>0} z^n=-1/2-ix/2$ as a boundary value away from the puncture, and the constant generator kills the commutator. Only the commutator is used. A smooth cutoff equal to $x$ on the support gives the same derivation.

For finite-grade $F$ let $\mathcal T F$ be the **formal** matrix vector of (5), defined grade by grade. If $F$ has grades at most $L$, then for $k>2L$
$$
(\mathcal T F)_k=\sum_{b\le L,a}\frac{J_{b-k}^a(dF)_b^a}{k-b}.
\tag{9}
$$
The row map $(u_m^a)_{m,a}\mapsto\sum J_{-m}^a u_m^a$ into grade $k$ has norm at most $\sqrt{Nk}$ by duality in (3). Hence
$$
\|\Pi_{K<\,\cdot\,\le2K}\mathcal T F\|
\le C_N\|dF\|\quad(K\ge2L).
\tag{10}
$$
On grades up to $A L$, (3) and the bounded matrix kernel give $\|\Pi_{\le AL}\mathcal T F\|\le C_{N,A} L\|F\|$ for each fixed $A\ge1$.

For any adjoint column $C$ in grades $\le L$ transforming as $dF$ does, choose an integer $M\ge3$, put $h=\sum_{m=L+1}^{ML}1/m$, and define a singlet
$$
\Delta_L C=\sum_{m=L+1}^{ML}\sum_a f_m J_{-m}^a C^a,\qquad f_m=\frac1{\kappa h m^2}.
\tag{11}
$$
It has grades in $(L,(M+1)L]$. The claimed bounds, uniform in $L,M$, are
$$
\|\Delta_L C\|\le \frac{C_N}{Lh}\|C\|,\qquad
\|d\Delta_L C-C\|\le\frac{C_N}{\sqrt h}\|C\|.
\tag{12}
$$
For the first bound apply the grade row estimate before summing over $k$ and then interchange the two sums. This gives a squared bound $N\sum_m(m+L) f_m^2\|C\|^2$. For the second, commute each $J_n^b$ through $J_{-m}^a$. The central term is exactly $C^b$ since $\kappa\sum m f_m=1$. The term with $J_n^b$ acting first on $C^a$ has norm at most $C_N\|C\|/h$, by the first bound applied componentwise to the column $\sum_{n>0}J_n^b C^a$. The structure-constant term, suppressing fixed color factors, is
$$
\sum_{m} f_m\sum_{n>0}J_{n-m} C
=\Big(\sum_m f_m\Big)\sum_{r\ge0}J_r C
+\sum_{u>0} h_u J_{-u} C,\qquad h_u=\sum_{m>u}f_m .
$$
The first term has norm $\le C_N\|C\|/h$, including the $J_0$ term by (3). In the last term $h_u\le C_N/(h\max(u,L))$ and $h_u=0$ for $u\ge ML$. The row estimate gives its squared norm at most $N\sum_u (u+L)h_u^2\|C\|^2\le C_N\|C\|^2/h$. This proves (12). In particular no sign assumption on structure-current contributions is needed.

Fix $M$ so large that the last bound in (12) has ratio $a<1$. Let $A=M+1$, $L_j=A^j L$, and
$$
F^{(0)}=F,\qquad C_j=d F^{(j)},\qquad
D_j=-\Delta_{L_j} C_j,\qquad F^{(j+1)}=F^{(j)}+D_j .
\tag{13}
$$
Then $\|C_j\|\le a^j\|dF\|$ and $\|D_j\|\le C_N a^j\|dF\|/L_j$, with constants now allowed to depend on the chosen $M$. The limit $F^\sharp$ exists in form norm by (5) and obeys
$$
\|F^\sharp-F\|\le C_N\|dF\|/L,\qquad
\Pi_{\le L}F^\sharp=F.
\tag{14}
$$
One can also control the graph vector of $F^\sharp$. For $U=\Pi_{\le K} U$ write $G_K(U)=\Pi_{\le2K}\mathcal T U$. The increments
$$
G_{L_{j+1}}(F^{(j+1)})-G_{L_j}(F^{(j)})
$$
are bounded in norm by $C_N a^j\|dF\|$. The part from $D_j$ uses the low-grade bound after (10), and the part from the old $F^{(j)}$ uses at most a fixed number of dyadic shells in (10). Thus these truncated vectors have a norm limit. Testing against finite grades and using form convergence in (13) identifies the limit with $TF^\sharp$ by the definition of the closed form and its core. In particular
$$
\boxed{\quad F^\sharp\in\mathcal D(T),\qquad
\|TF^\sharp-G_L(F)\|\le C_N\|dF\|. \quad}
\tag{15}
$$
For the difference $W_L(F)=TF^\sharp-G_L(F)$ one has additionally
$$
\|\Pi_{\le K}W_L(F)\|\le C_N\sqrt{K/L}\,\|dF\|\qquad(1\le K\le L).
\tag{16}
$$
Indeed the old-vector shell increments are supported above $2L$, while each $\Pi_{\le K}\mathcal T D_j$ is bounded by $C_N\sqrt{K L_{j+1}}\|D_j\|$ using (3) at the two ends of the bounded kernel. This proves (16) by summation. These estimates control the correction independently of the actual occupation of any ground state.

## A projected gap without assuming an operator core

Suppose $\mathcal K$ is a Hilbert space with commuting nonnegative self-adjoint operators $Q,K$, and $W:\mathcal H\to\mathcal K$ is an isometry which intertwines $P_+$ and $Q$. Assume $W\Omega_{\rm f}$ is a ground vector. In the application, $\mathcal K$ may be just the smallest reducing subspace generated by $W\mathcal H$ under $Q,K$. For a fixed $b_*>0$ assume the weak graph relation
$$
\left\langle W^*K\eta,F^\sharp\right\rangle
=b_* \left\langle W^*\eta,T F^\sharp\right\rangle .
\tag{17}
$$
It is required for every finite-grade singlet $F$, **every** integer $L$ at least its highest grade and the corrections (13), and a graph core of $\eta$ for $K$. It then holds throughout $\mathcal D(K)$ by continuity. The placement of $W^*$ matters. No claim is made that arbitrary finite grades are in $\mathcal D(T)$. It suffices to know (17) from mixed matrix elements. One need not identify the state space with a full light-front quantization.

Here is a proof that (17) already makes the chiral image reducing. Let $\xi=W^*\eta$ and $\zeta=b_*^{-1}W^*K\eta$. For $R>0$ fixed use in (17)
$$
F=\Pi_{\le L}\chi(L_0)\xi,\qquad \chi_k=\frac{R}{R+k}.
$$
For a fixed output grade $b$ put $x_n^b=J_n\xi_{b+n}$, a color column. In the real part of $\langle\Pi_{\le L}\xi,\mathcal T F\rangle$ the kernel is, for $m,n\le L-b$,
$$
\frac{\chi_{b+n}+\chi_{b+m}}{2\max(m,n)}
=\frac{\chi_{b+n}\chi_{b+m}}R
\left[\frac{R+b}{\max(m,n)}+\frac12+\frac{\min(m,n)}{2\max(m,n)}\right].
\tag{18}
$$
All three kernels inside the brackets are positive semidefinite. For the last, take the Schur square of $\min(m,n)/\sqrt{mn}$. The constant kernel controls the dipole. Consequently
$$
\operatorname{Re}\langle\Pi_{\le L}\xi,\mathcal T F\rangle
\ge t(F,F)+\frac{\|dF\|^2}{2R}.
\tag{19}
$$

The omitted outputs $L<k\le2L$ in $G_L(F)$ have norm bounded by $C_N(\|dF\|+R\|\xi\|)$. To see this split $F$ at $L/2$. The upper part has norm $\le 2R\|\xi\|/L$ and dipole norm $\le C_NR\|\xi\|$ by (7). Use the low-grade bound for it and the tail estimate (10) for the lower part, using the same row estimate directly at odd $L$. Its dipole norm is at most $\|dF\|+C_NR\|\xi\|$. This shell therefore contributes $o(1)(\|dF\|+R\|\xi\|)$ to the pairing at fixed $R$. Equations (15) and (16) show $\langle \xi,W_L(F)\rangle=o(1)\|dF\|$ by first truncating $\xi$ at fixed $K$ and then letting $L\to\infty$. The test-vector change on the other side of (17) costs at most $C_N\|\zeta\|\|dF\|/L$. Combining these estimates,
$$
t(F,F)+\|dF\|^2/(2R)
\le \|\xi\|\|\zeta\|+o_R(1)(1+\|dF\|).
\tag{20}
$$
First this bounds $\|dF\|$ for all large $L$ at fixed $R$. Then closedness gives $t(\chi(L_0)\xi,\chi(L_0)\xi)\le\|\xi\|\|\zeta\|$. Sending $R\to\infty$ proves $\xi\in\mathcal D(t)$.

Now use an arbitrary fixed finite-grade $F$ in (17) with $L\to\infty$. By (5), (13), (14) the corrections tend to zero in form norm with bound $C_N L^{-1/2}\|dF\|$. Since $\xi$ belongs to the form domain,
$$
\langle\zeta,F\rangle=t(\xi,F)
$$
on the initial form core. Thus $W^*\eta\in\mathcal D(T)$ and $W^*K\eta=b_*T W^*\eta$. Applying this to resolvents and adjoints proves $W\mathcal H$ reduces $K$ and carries $b_*T$. Equation (6) now gives
$$
\boxed{\qquad QK\ \ge\ b_* N/2\quad
\text{on }W(\mathcal H\ominus\mathbb C\Omega_{\rm f}).\qquad}
\tag{21}
$$
This is a theorem under (17). It concerns the visible subspace and does not assume a classification of the remaining states. The block $Q=0$ outside this subspace is unspecified.

## Proposed physical input

The following explicit hypotheses suffice for one route to (17). They are stronger than what has been checked in the older notes. A single ordinary massless ground ensemble in the infinite-volume limit is enough here. It can be reducible. It should be chosen so its mass two-point is the ordinary positive Euclidean limit in (1), with the desired spin and source matching. This section and the following conditional argument specify the checks required of that choice.

* **Relativistic vacuum.** The physical translations have strongly commuting generators $H,P$, vacuum $\Omega$ at $(0,0)$, and joint spectrum $H\ge |P|$. The propagation speed for the observables here is at most one in the units of the kinetic coefficient. Later stress identification uses the Lorentz-covariant conserved stress two-point. It does not require a boost law for a gauge-dependent bare fermion.
* **Local packet algebra and domain.** In a proper interval use the anchored chiral fields with their two CAR algebras and the two commuting currents with opposite spatial frequency conventions. The vector current is the Gauss charge, $E'=J_R+J_L$ in the common parallel frame, with electric normalization $H_E=g^2\int E^2/2$. Only smeared differences of electric fields are replaced by this equation. Assume that all smooth bounded even color-singlet CAR polynomials with their Wilson paths act on the vacuum into $\mathcal D(H)\cap\mathcal D(P)$ and have the exact commutators (22)–(24) below, in vector norm or the equivalent cutoff limit. Anchor color columns, including charged current and electric vectors used in estimates, must be evaluated in a compatible positive extension with the indicated covariance. All final matrix elements and Casimir bounds are invariant color contractions.
* **Ultraviolet occupation.** In scaled coordinates $u=x/\lambda$, the packets $\lambda^{1/2}\psi(\lambda u)$ and currents $\lambda J(\lambda u)$ have the free CAR and affine relations, including the current action on the packets. Require that every fixed positive-frequency annihilation field smeared in the scaled variables has vacuum norm bounded by $C\lambda^{1/2}\|\widehat f\|_\infty$ for a fermion and $C\lambda\|\widehat f\|_\infty$ for a current, for $0<\lambda\le1$. These are integrated **occupation** estimates, with the annihilation label reversed in the left-moving sector. It suffices that the anchored stationary state have finite total one-particle and positive-current occupation measures per unit length. Indeed Fourier scaling gives exactly these inequalities. The fermion bound also follows from the CAR density bound near momentum zero and the finite free energy density at high momentum. The current measure bound is suggested by (3) on large circles with bounded free energy per length. Its passage to the chosen anchored joint state, with the zero and holonomy conventions, must be checked. Smooth spectral splits may be passed to sharp frequency signs by approximation in the vacuum seminorm. A possible zero-frequency atom must be accounted for with the same bounds. No assumption of a thermal chiral state is needed.
* **Electric mean and locality.** For a normalized smooth mean of width $w$ at distance comparable to $w$ from the anchor, assume $\|\bar E_w\Omega\|\le C\sqrt{1+|\log(gw)|}$ for small $w$ and both signs of the displacement. Here and below, the norm is the color-column norm. This follows if a fixed-width mean has finite second moment and the two-current occupation bounds and Gauss identity hold for the differences of means. In Fourier space the difference multiplier is $(\widehat\chi(wp)-\widehat\chi(w_0p))/p$ with $w_0$ fixed. Its sup is bounded, and the squared $|p|\,dp$ norm is $O(1+|\log(w/w_0)|)$. The high-frequency term is the affine central contraction. The squared norm of the anchored mean must be represented by the same exterior gauge-invariant Casimir independently of moving the common anchor back through the empty gap. This is needed for the spacelike commutation estimate below.
* **Physical stress.** Assume the identities in the stress comparison below. In particular they concern a local stress in the same ground representation with its correct contacts and scalar subtractions. The old [ground test theorem][old-local] and [local normality][old-normal] by themselves do not yield this input or the sharp cone condition.

For clarity the commutator hypotheses are made fully explicit. Write $B_\lambda$ for spatially scaled, commonly anchored packet monomials. In unscaled coordinates put
$$
Q_\lambda=\tfrac{\lambda}{2}(H+P),\qquad K_\lambda=(H-P)/\lambda.
$$
A right-moving packet has no kinetic commutator in $H-P$. For a mixed singlet, assume
$$
\lambda(H-P)B_\lambda\Omega
=(\mathscr L B)_\lambda\Omega+\lambda^2 g^2 \mathcal V_\lambda(B)\Omega ,
\tag{22}
$$
where $\mathscr L$ is the free left-moving translation commutator at twice unit speed, using the scaled packet coordinates. The $\lambda P$ commutator is the common spatial translation derivation. Let
$$
D_y^a B=\left[J_R^a(\mathbf 1_{u<y})+J_L^a(\mathbf 1_{u<y}),B\right] .
$$
This means the sum of the finite packet variations given by multiplying each individual profile by the step and applying its color generator. It is supported in the span of the packet supports by color invariance. For a normalized smooth $\chi$ beyond those supports on either side let $h_{y,\chi}(u)=\mathbf1_{u<y}-\int\chi(v)\mathbf1_{u<v}\,dv$. Define
$$
\begin{split}
\mathcal V_\lambda(B)\Omega
={}& \sum_a\left(\int D_y^a B\,dy\right)_\lambda\bar E^a_{\lambda,\chi}\Omega\\
&+\sum_a\int\left[(D_y^a B)_\lambda (J_R^a+J_L^a)_\lambda(h_{y,\chi})
+\tfrac12\big((D_y^a)^2B\big)_\lambda\right]\Omega\,dy .
\end{split}
\tag{23}
$$
The current term is defined after integration in $y$. One does not apply a sharp step current alone to the vacuum. This is the Gauss decomposition of $\frac12\int[E^2,B]$ evaluated before removing the regulator. A global change of orientation of $E$ must be made on both the charge and the mean term. The color generators in a matched commutator use the normalization of (3). In particular, with $\chi$ exterior, assume
$$
[\bar E^a_{\lambda,\chi},(D_y^a B)_\lambda]=0
\tag{24}
$$
for the same color and the stated placement, or the identical contracted relation in the bundle. The same-color frame terms vanish in axial coordinates. Formula (23) would have to be modified if additional field-dependent contacts remained. A global additive scalar does not affect any commutator here.

## Conditional calculation of the fast matrix element

This section derives (17) from the preceding local hypotheses. We give some detail because a weak limit only for a fixed compact packet is not enough to remove a logarithmically divergent mean.

First take a right-moving singlet $B$ in the **free** packet representation, $F=B\Omega_{\rm f}$. The same-hand part of the second line of (23), including the half double commutator, is exactly
$$
\begin{split}
\pi V_\chi(F)
={}&\mathcal T F
+\sum_{m>0,a}\frac{\chi_m-1}{m}\,J_{-m}^a(dF)^a
+\sum_{m>0,a}\frac{1-\overline{\chi_m}}{m}\,J_m^a(dF)^a,\\
\chi_m={}&\int_{\mathbb R}\chi(x) z(x)^m\,dx .
\end{split}
\tag{25}
$$
The right side is initially interpreted grade by grade, with the two creation terms combined. For a real profile $\chi$ the displayed conjugation is literal. To check the identity, let $R=R_++R_+^\dagger$, with $R_+$ from (5). In a primitive one may include the zero-mode term $\theta J_0/(2\pi)$, which commutes with $B$ and drops out in the contracted action on $dF$. Then $[R^a(y),B]=D_y^a B$ and $\int D_y^a B\,dy\,\Omega_{\rm f}=-2i(dF)^a$ by (8). The same-color shifted primitive is $R(y)-R(\chi)$, and $R(\chi)$ commutes with $B$ for the allowed placements. Replacing the unshifted primitive in the commutator by this one subtracts $R(\chi)\cdot\int D_yB\,dy$. The unshifted quadratic commutator on the vacuum has coefficient $\mathcal T/\pi$ by the primitive calculation. Indeed the two-creator and two-annihilator integrals vanish because $(1-z)^2/|1-z|^2=-z$ leaves no constant Fourier coefficient. A scalar contraction cancels in the commutator. Finally $2\pi i R(\chi)\cdot dF$ supplies the two displayed boundary terms. The argument can be made between finite grades by smoothing the currents on the circle, retaining both zero modes in the same-color cancellation, and then using rapid grade decay of a smooth $B\Omega_{\rm f}$. Specifically use even angular mollifiers of compact support tending to zero. Multiply the nonzero modes of $R$ by $\widehat m_\epsilon(n)$, keeping the linear zero mode and fixing the constant at the puncture. For sufficiently small support the mollified variation vanishes near infinity by the singlet condition and the exterior mollified mean still commutes with $B$. Thus the unshifted two-creator integral can be computed over the whole line. In the shifted formula the primitives have uniformly bounded variation in their smearing variable. The $O(n^{-1})$ matrix-element estimate for $D_y B\,J_{-n}\Omega_{\rm f}$ near the end of this note gives a summable $O(n^{-2})$ bound including the primitive. The limit agrees with smoothing just the line profile $h_{y,\chi}$, which multiplies the integrated coefficient $A(p)$ below by $\widehat m_\epsilon(p)$ and converges in norm by its summable bounds. The two computations agree grade by grade by dominated convergence. The boundary singularity of the unshifted primitive is used only in this grade calculation. The shifted and combined formula has the norm control below.

Take $\chi(x)=D^{-1}\chi_0(\pm x/D)$ with $\chi_0$ smooth supported in $(2,3)$ of integral one. For $D\ge L\ge1$, $m\ge1$,
$$
|1-\chi_m|\le C\min(m/D,1),\qquad
|\chi_m|\le C_r(1+m/D)^{-r}.
$$
The second estimate follows by nonstationary phase in $x/D$ on a fixed interval with phase $D\theta(x)$ whose first derivative stays bounded away from zero there. For $F$ of grades $\le L$, (9), (25) and the row bound yield
$$
\|\pi V_\chi(F)-G_L(F)\|
\le C_N \sqrt{1+\log(D/L)}\,\|dF\|.
\tag{26}
$$
For the low grades use $|1-\chi_m|/m\le C/D$ for $m\le2L$, first on the annihilation column by (3) and then by the grade row estimate on the creation terms. For $k>2L$ the remaining creation coefficient is $\chi_{k-b}/(k-b)$, giving a squared summand at most $C_N k^{-1}(1+k/D)^{-2}\|dF\|^2$. For a general smooth vector the map in (25) is continuous in a sufficiently high fixed graph norm of $L_0$, with at most a polynomial cost in $D$ or a logarithm if the vector already has the low-grade bound. In detail split into dyadic grades. For a block of grades up to $L>D$, the low output estimate with the crude coefficient bound $2/m$ costs $\le C_N L^{3/2}\|F\|$ by (3), and the combined high output costs $\le C_N L\|F\|$. Summing these estimates and (26) gives
$$
\|V_\chi(F)\|\le C_N(1+\sqrt{\log D})\|(1+L_0)^2 F\|.
\tag{27}
$$

For each fixed initial finite-grade $F$ and starting scale $L$ in (13), let $j=j(\lambda)$ be the least integer at least $c\log\log(1/\lambda)$, with $c$ large enough that $a^j\sqrt{\log(1/\lambda)}\to0$. Let $D=\exp(C(j+1)^3)$, with $C$ a fixed sufficiently large constant, and realize $F^{(j)}$ to accuracy $o(1/\log(1/\lambda))$ in $(1+L_0)^2$ norm by smooth compact singlet packet polynomials $B^{[j]}$ supported in $[-D,D]$. Such a realization has the following elementary cost bounds.

* On the NS circle, a current creation mode acting on a finite fermion wedge raises its particle number by at most two. At grade cutoff $L_j$, its action is a sum of at most a polynomial in $L_j$ and the degree of the wedge of wedge monomials with polynomial coefficients. The same holds for $d$. Thus (13) has degree at most $C_F+4j$ and the sum of absolute coefficients in a creation-mode expansion is bounded by $\exp(C_F(j+1)^2)$, with constants depending on $M,L,F$. This follows by multiplying the polynomial bound per step, using $\log L_j=O(j+1)$.
* For each creation profile add a combination of a fixed finite set of annihilation profiles to make its jet through order $r$ vanish at the puncture. The linear system on the jets in a local spin frame is Vandermonde in the distinct annihilation frequencies and the coefficients are polynomial in $L_j$ for fixed $r$. Free normal ordering of the whole monomial ensures that the new profiles give exactly the old vector on the vacuum. Multiply the profiles by a smooth cutoff vanishing within angular distance $O(1/D)$ of the puncture. With $r$ sufficiently large, say $r\ge8$, the $H^2$ error per profile is at most a polynomial in $L_j$ times $D^{-2}$. The Fock $(1+L_0)^2$ error has the same decay times $\exp(C_F(j+1)^2)$ by the product rule on tensor powers and the contraction of antisymmetrization. Color averaging, or retaining the invariant coefficient tensors throughout, preserves this estimate.
* After changing coordinates to the line, the sum of the products of a fixed finite set of $L^1,L^2$ and smooth profile norms, the number of monomials, and any fixed powers of the support size are bounded by $\exp(\operatorname{poly}(j+1))=\lambda^{-o(1)}$. Expanding free normal ordering into contractions costs at most factorials in $C_F+4j$. The jet and coordinate changes cost fixed powers of $D$ per factor. This construction permits arbitrarily high but fixed Sobolev accuracy by increasing $r$.

Thus $B^{[j]}\Omega_{\rm f}\to F^\sharp$, while by (13), (15), (26), (27)
$$
V_\chi(B^{[j]}\Omega_{\rm f})\ \longrightarrow\ \pi^{-1}T F^\sharp,\qquad
\sqrt{\log(1/\lambda)}\,\|d(B^{[j]}\Omega_{\rm f})\|\ \longrightarrow 0.
\tag{28}
$$
Here $d$ is continuous on the $(1+L_0)^2$ domain by (7) and dyadic summation. The notation $\exp(\operatorname{poly}(j+1))$ in this argument denotes an upper bound with fixed polynomial exponent, never a fixed negative power of $\lambda$.

### Ultraviolet substitution

For packet families with the preceding costs the relevant vacuum products in the scaled physical representation differ by $o(1)$ from their free products. Here is a proof with the regularity used in (23).

For a CAR word, split each leg into free creation and annihilation parts and move annihilators to the corresponding outside by the CAR. The bare contractions are identical. The first unmatched annihilator costs $O(\lambda^{1/2})$ times the Fourier sup of its profile and the product of the other CAR norms. The estimates are also valid for individual step-truncated profiles, using their $L^1,L^2$ bounds. The finite Wick expansion and choice of scale in (28) keep the total cost below every fixed negative power of $\lambda$. This proves both norm convergence to the free vacuum seminorm and the mixed inner-product version on bounded packet words.

The integrated current on the second line of (23) has the form $\int A(p) j_\lambda(p)\,dp/(2\pi)$, with the appropriate spatial sign for each chirality. Up to that sign and a factor of modulus one,
$$
A(p)=\frac{\widehat{D B}(p)-\widehat{D B}(0)\widehat\chi(p)}p .
$$
This is an operator coefficient acting on the left of the current, with $DB$ as a function of the cut position $y$. In estimates one can use the sum of product norms in the explicit finite CAR expansion. For any fixed number of derivatives this coefficient has bounds $C_j(1+|p|)^{-2}$ with $C_j\le\exp(\operatorname{poly}(j+1))$. Near zero use cancellation and finite moments in $y$. For $|p|\ge1$ the numerator's first term is the finite CAR variation in which each leg is multiplied in turn by $e^{\pm ipu}$, divided by $\pm ip$. The endpoint constant cancels by global color invariance. Differentiation in $p$ only introduces bounded powers of the support variable. All these estimates are in the explicit operator norm or sum of product norms, without evaluating a point field.

Use a smooth partition into intervals of bounded length in momentum, and a Fourier series in each interval with a second bump equal to one on the smaller support. The resulting terms are bounded CAR coefficients times current packets with smooth compact momentum support of length $O(1)$. On the interval near integer $n$, the sum over Fourier modes of the coefficient norms has bound $C_j(1+|n|)^{-2}$. An arbitrarily prescribed polynomial decay in the Fourier mode follows by differentiating the coefficient. Each current packet acting on the vacuum has norm $O((1+|n|)^{1/2}+\lambda)$ by the assumed occupation estimate and the central term. The same statement holds for the free vacuum. This proves convergence of the defining series in the vacuum seminorm. By truncating the momentum and Fourier series at $\exp(\operatorname{poly}(j+1))$ with a sufficiently large polynomial one obtains errors tending to zero even after multiplying by the other displayed packet costs. Fourier coefficients given by integrals of CAR words can also be left in integral form since the bounds use the integral of the absolute coefficient cost.

Inner products with up to one current on each vector side obey the same substitution. Commute an annihilation current to the vacuum side, retaining its CAR commutators, and in the two-current term retain both the scalar contraction and the structure-current term. A remaining current against CAR legs can be moved to its annihilating side. The error is bounded by the occupation norm times CAR norms and at most one single-current vacuum norm. For example, after commuting the two currents, the term in which their order is reversed can be estimated by moving the outer creator across the bounded CAR coefficient and using Cauchy–Schwarz with the inner annihilator. The affine commutator of two smeared currents is a single packet with product profile, plus the common central scalar. Frequency half-packets have bounded sup norms in position from the $L^1$ Fourier norms, and products of their profiles have bounded Fourier sup by convolution. Thus no high moment of a current square is needed. All constants after truncation are still $\exp(\operatorname{poly}(j+1))$. Together these observations prove convergence for the integrated current vector, the double variation, and their mixed products with the bounded test vectors. They also give the substitution with error $o((\log(1/\lambda))^{-1})$ for the bounded dipole column in (28).

A useful consequence is the following precise form of the equal-time approximation. A sequence whose corresponding free vectors have a norm limit $F_\infty$ represents that limit isometrically in a Hilbert space ultraproduct of the physical vacuum spaces. This follows by taking inner products and norms against fixed compact CAR words, which are dense in the free singlet space after invariant color averaging. This applies to the same-hand vector in (28). No weak compactness assertion identifies an interacting annihilation current with a free annihilation current at a fixed physical momentum.

### Removal of the opposite chirality

The opposite-hand term in (23) has vanishing matrix elements against bounded vectors $\eta_\lambda$ with uniformly bounded $\|K_\lambda\eta_\lambda\|$. Here one has to keep the sign of the transfer. The creation part of the opposite current can pair with a **creation-frequency commutator** on the right. In general its norm is not determined by the one-sided column $j(p)F$ in (5). We give a time-averaging argument instead.

After the preceding Fourier truncation, approximate each opposite-current vector on the free vacuum by a finite sum of products of two smooth left CAR packets, with coefficients contracted by the structure tensor. The two-creation wave function is a fixed numerical multiple of $\widehat f(\pm(p_1+p_2))$ in positive momenta, with the appropriate antisymmetric color tensor. Its support is a bounded triangle with a bound polynomial in the retained momentum cutoff. A rectangular mesh and smooth product approximations give any prescribed inverse-polynomial $L^2$ accuracy at polynomial cost in the cutoff, profile derivative bounds, and inverse accuracy. One explicit choice is to use a smooth partition of unity on a square containing the triangle, with mesh smaller than the required accuracy divided by its diameter times a first-derivative bound, and retain a margin beyond the support. Endpoints $p_i=0$ can be discarded on a strip of sufficiently small polynomial width. The inverse Fourier transforms can be truncated to compact spatial packets at polynomial radius by integration by parts. Keep the contracted antisymmetric tensor, so there is no scalar left-vacuum term. Use (22) only after this approximation. The one-current substitution just proved controls the squared error in the physical representation, including the cross term with the approximating products. All costs can still be chosen $\exp(\operatorname{poly}(j+1))$ by choosing inverse accuracy to dominate the finite coefficient sum. The result is a sum of mixed singlet CAR polynomials $C$ with exactly two left legs and zero left vacuum component.

Translate only these left legs at their free relative speed two by a parameter $s$, using the common anchor. Call the resulting polynomial $C_s$. On $|s|\le S_\lambda=\exp(\sqrt{\log(1/\lambda)})$, the increase in the estimates is bounded by a fixed power of $1+S_\lambda$ times $\exp(\operatorname{poly}(j+1))$. In these translation estimates the weighted support factors arise from a fixed number of derivatives, and even a factor $(1+S_\lambda)^{O(j+1)}$ is $\lambda^{-o(1)}$. For the electric term of (22) choose an exterior mean beyond the entire translated support. The crude bound $\|\mathcal V_\lambda(C_s)\Omega\|\le\lambda^{-o(1)}$ follows directly from (23), the current series estimate and the logarithmic mean bound. Using (22) and differentiating the translated packets gives
$$
\left|\frac{d}{ds}\langle\eta_\lambda,(C_s)_\lambda\Omega\rangle\right|
\le \lambda^{2-o(1)} .
$$
Here one uses $\lambda(H-P)=\lambda^2 K_\lambda$ on the testing vector and on the electric remainder. Thus the original matrix element equals its $s$-average on $[0,S_\lambda]$ up to $o(1)$. The latter vector has norm tending to zero. Indeed its squared norm is given by the same double average of free inner products up to $o(1)$, uniformly by the bounded CAR estimate. In the free representation its two left legs acquire the multiplier bounded by $\min(1,1/(S_\lambda(p_1+p_2)))$. For $p_1+p_2\le S_\lambda^{-1/2}$ use the packet Fourier sup bound and the triangle area, and otherwise use the $O(S_\lambda^{-1/2})$ bound. The packet costs before translation are only $\exp(\operatorname{poly}(j+1))$, so both terms tend to zero. This argument gives weak disappearance in the stated test class, without requiring a bounded norm for an arbitrary sequence of opposite-current outputs. For the first moment of $K_\lambda$ in the corrected packet itself, the opposite-hand inner product is $o(1)$ directly by vacuum substitution and the zero left-vacuum component.

### The electric mean, energy tightness and projection

For the sign-localized test
$$
\eta_\lambda=\int h(t)e^{itK_\lambda}C_\lambda\Omega\,dt ,
\tag{29}
$$
with $C$ a fixed smooth compact right-moving singlet polynomial and $h\in C_c^\infty(\mathbb R)$, split the integral at zero. For each sign choose the mean $\chi$ on the exterior side opposite the corresponding null translation, beyond both supports at distance comparable to $\lambda D$. With speed at most one, the mean Casimir is spacelike separated from the translated $C_\lambda$ for **all** $t$ of that sign. The common anchor must drop from the Casimir as stipulated above. Consequently
$$
\|\bar E_{\lambda,\chi}\eta_{\lambda,\pm}\|
\le \|h\|_1\,\|C\|\,\|\bar E_{\lambda,\chi}\Omega\|.
$$
This is a color-column estimate by functional calculus of the exterior positive Casimir. Explicitly in a sufficiently large physical block, for $V^a=\int D_y^a B\,dy$ use
$$
 |\langle\eta,\sum_a\bar E_{\lambda,\chi}^a V^a\Omega\rangle|^2
 \le \langle\eta,C_\chi\eta\rangle\,\omega\left(\sum_a V^{a*} V^a\right),\qquad
 C_\chi=\sum_a(\bar E_{\lambda,\chi}^a)^2 .
$$
Both quantities on the right are invariant. The second uses only the fixed small block for the ultraviolet substitution, while the first uses bounded spectral truncations and propagation in the large block. No identification of open-color vectors across different blocks is necessary. The same estimate holds for time-zero bounded test vectors with both supports to the interior. Moving the same-color mean by (24) and using (28) now kills its matrix element against each of the two pieces of (29). To use the opposite-chirality estimate for a split time integral, its $K_\lambda$ norm is uniformly bounded by integration by parts, including the endpoint value $|h(0)|$. The two choices of $\chi$ have the same limiting vector in (28).

One extra step is needed when testing against the corrected packet itself, whose operator norm need not be uniformly bounded. For energy tightness of the original fixed compact packets it is simpler to choose an exterior mean at fixed physical distance, and use the following bound instead. Let $B$ be fixed and write the mean at scale $\lambda D_0$ as the mean at fixed width plus a vector current smeared by the difference of the two primitives. Choose both exterior means on the same side of the packet and let $D_0$ be fixed beyond the support. The fixed-width term costs $O_B(1)$ by the electric moment bound. For the difference, moving the current to an annihilating side costs at most $O_B(1)$ in the vacuum pairing with $B^*D_yB$, as we now check. In physical momentum its multiplier $f(p)$ has uniformly bounded sup since the wider mean has fixed width and displacement. Thus the annihilation norms are bounded by the occupation input. Commuting the creation part through the packet word produces one-leg color rotations by the corresponding half-frequency profile. On the packet, the sup of this profile grows at most logarithmically, but its **oscillation** is uniformly bounded, since
$$
\int |p|\,|f(p)|\,dp\le C_B/\lambda .
$$
In the contracted sum the constant color rotation vanishes. Indeed the packet coefficient before contracting the color index is the column $B^*\int D_y^aB\,dy$, and the same generator $J_0^a$ acts trivially on its $a$ component. This proves the required $O_B(1)$ commutator bound. All local terms at the fixed scaled width have uniformly bounded vacuum seminorm by the current argument above. Hence
$$
\sup_{\lambda\ll1}
\langle B_\lambda\Omega,K_\lambda B_\lambda\Omega\rangle <\infty
\tag{30}
$$
for each fixed $B$. The conclusion uses positivity of $K_\lambda$ and no norm estimate on $K_\lambda B_\lambda\Omega$ uniform in $\lambda$. The latter norm is bounded by $O_B(\sqrt{1+|\log\lambda|})$ directly from (23).

For completeness take a Hilbert space ultraproduct as $\lambda\downarrow0$ and use the closed subspace of vectors whose representatives have tight joint $Q_\lambda,K_\lambda$ spectral measures along the ultrafilter. Truncations by bounded joint spectral rectangles are dense there, and the limit translation groups on this subspace are strongly continuous. Equivalently one takes the closure of the union of ultraproducts of those bounded spectral subspaces. This avoids assigning unbounded generators to a possibly discontinuous group on the whole ultraproduct. Equation (30) gives tightness for $K_\lambda$, and $Q_\lambda=\lambda P+\lambda^2K_\lambda/2$ gives tightness for $Q_\lambda$ by spatial differentiation. The equal-time CAR substitution thus defines an isometry $W$ from the free chiral singlets to that subspace. It intertwines free line translations with $Q$ by the last generator identity and spatial covariance. The corrected bounded polynomials need not separately satisfy a uniform first-moment estimate. Their ultraproduct vector is $W F^\sharp$ by norm comparison with fixed packets, and therefore is tight as well.

On the reducing subspace generated from $W\mathcal H$ by $Q,K$, the vectors (29) span a graph core for $K$. Spatial translations of $C$ already give the $Q$ action on $W\mathcal H$. Convolution of a dense set of translation orbits by compact smooth functions is a graph core, by approximation of the identity in the convolution variable and boundedness of the differentiated convolution operator. Tightness ensures that these integrals and their differentiated versions agree with the corresponding ultraproduct vectors. With $B=B^{[j]}$ the matrix elements of (22)–(23) against (29) now converge by (28), opposite-hand removal, and the exterior estimate. The left hand side after division by $\lambda^2$ is evaluated by moving $K_\lambda$ to (29). This proves precisely (17) with $b_*=g^2/\pi$ in the displayed electric and current conventions.

A different normalization of $P_\pm$ or the current density changes the intermediate constants. The strict gap argument requires the positive coefficient and matched generator normalizations. With those here the lower bound is $H^2-P^2=2QK\ge Ng^2/\pi$ on the visible nonvacuum subspace under the hypotheses. No uniform convergence of compact near-null Hamiltonians in the momentum integer is used.

## Stress identification in the same vacuum

Write $U=T_{00}$ for the energy density and $V$ for the signed momentum density that integrates to $P$. Choose spatial orientation, or reverse the test profile in the Cayley computation, so the right chiral sector has $P=H$ and its lowering current uses the convention of (4). The sign changes in a reversal cancel in the electric square. A sufficient set of additional physical inputs is as follows.

1. The connected conserved stress two-point has the Lorentz vacuum spectral representation in $1+1$ dimensions. With common constants absorbed in its positive measure $d\rho(s)$, the $U,V$ coefficient column at $(E,p)$, $E=\sqrt{p^2+s}$, is $(p^2,pE)$ and the integration element is $dp\,d\rho(s)/(2E)$. This follows from conservation and the one-dimensional transverse line at each nonzero momentum under the usual reconstructed stress assumptions. Use a parity-symmetric ensemble or track the two null rays separately. Assume no remaining fluctuating invariant stress atom. The momentum-density component of such a scalar atom is zero in a Lorentz-invariant ensemble.
2. The vacuum vectors of $U(f),V(f)$ at time zero exist. The total weight $\int d\rho$ equals its free Majorana value. One way to prove the latter is the vacuum $U$ double translation commutator. In the above normalization
   $$
   \omega([U(f),[H,U(f)]])=
   \left(\int d\rho\right)\int p^4|\widehat f(p)|^2\,dp
   $$
   for real profiles. The equal-time stress algebra must produce the matching central term with the coefficient of $\int |f'|^2$ canceled by the physical stress shift and pressure identity. Finiteness of $\|V(f)\Omega\|$ for any nonconstant real test already implies $\int\sqrt s\,d\rho<\infty$ by the displayed representation.
3. For each fixed compact right singlet $B$, the commutator of
   $$
   W_\lambda(f)=\frac{\lambda}{2}\int f(x/\lambda)(U(x)+V(x))\,dx
   $$
   with $B_\lambda$ in the vacuum expectation has the free right chiral stress limit. The corresponding reflected assertion holds for the other chirality. It is enough to check the local lapse identity on a smooth packet core. The free part is the conformal weight-$1/2$ variation of each leg with the transported connection. The electric contribution has the same expression as (23) multiplied by $\lambda^2 g^2/2$ and with $f(y)$ in the integrand, so it is $O_{f,B}(\lambda^2\sqrt{1+|\log\lambda|})$ under the local inputs. A fixed Schwartz profile is allowed by locality of the commutator on the packet supports.

These assumptions avoid forming a time-zero product of two unbounded chiral stress operators in the interacting vacuum. In fact the vacuum measure of $W_\lambda(f)$ in rescaled momentum $q=\lambda p$, with the scalar mean removed, has density
$$
|\widehat f(q)|^2
\frac{q^2(q+\sqrt{q^2+\lambda^2s})^2}{8\sqrt{q^2+\lambda^2s}}\,
dq\,d\rho(s)
\tag{31}
$$
up to the common transform convention. The integrand is bounded by $C|\widehat f(q)|^2(|q|^3+|q|^2\sqrt s)$ for $0<\lambda\le1$. It tends to the free right stress momentum weight on $q>0$ and zero on the other half-line. The exact invariant mass remains $s$, and on the surviving part $Q_\lambda\to q$, $K_\lambda\to s/(2q)$, so the joint measures are tight. No light-front restriction of a scalar field was made.

For a complex profile with Fourier support compactly inside the creating half-line, the adjoint packet has vacuum norm tending to zero by (31). Its inner products with all fixed $B_\lambda\Omega$ are therefore given in the limit by the vacuum commutator in item 3, with the corresponding ordering. In the free chiral space the same commutator equals the full inner product. By item 2 and (31) the norms agree as well. Consequently the stress vector in the ultraproduct is exactly the vector of the free right chiral stress under $W$. This is a color singlet orthogonal to its vacuum. Applying (21) and testing (31) against bounded continuous functions of $2Q_\lambda K_\lambda$ forces
$$
\rho\!\left([0,Ng^2/\pi)\right)=0
\tag{32}
$$
in the conventions of (22)–(23), with the corresponding other-ray comparison if the null weights are separated. This yields the required stress-channel hypothesis of (2), conditional on the listed physical inputs. It gives no dimension formula for a physical vacuum space.

## A possible removal of the local mass regulator

A useful extra estimate under the same packet hypotheses concerns spacetime-smoothed mass insertions. It avoids assuming that a point mass operator has a bounded vacuum norm at a fixed time. Let $f$ be a fixed compact smooth spatial test, $\chi$ a real even compact smooth profile with integral one, and define
$$
B_\delta(f)=i\sum_a\int dx\,dr\, f(x)\chi_\delta(r)
\psi_R^a(x+r)\psi_L^a(x-r),\qquad
\chi_\delta(r)=\delta^{-1}\chi(r/\delta).
\tag{33}
$$
All legs are parallel-transported to one frame, equivalently using the adjoint link between the two endpoints. Time smoothing with a compact smooth $h$ is denoted by $B_\delta(h,f)=\int h(t)\tau_t B_\delta(f)\,dt$. At fixed $\delta$ these are bounded by the trace norm of the two-leg kernel through the CAR. Their norms and any fixed number of spatial derivatives grow at most polynomially in $\delta^{-1}$. This follows for example by expanding the kernel smoothly on a fixed box in both variables, summing the absolutely convergent Fourier coefficients after integration by parts. The same estimates extend the packet identities by approximation at fixed $\delta$.

Let $b_\delta(r)$ be the compact primitive of $\chi_{\delta/2}-\chi_\delta$. It has the form $b(r/\delta)$ for one smooth compact $b$, hence height $O(1)$, support $O(\delta)$ and $L^2$ norm $O(\sqrt\delta)$. Call the bilinear formed with $b_\delta$ instead of $\chi_\delta$ by the name $A_\delta(f)$. The free time derivation on its right and left legs is, up to orientation, $\partial_r$ on their product. Thus
$$
B_{\delta/2}(f)-B_\delta(f)
=\pm\left(i[H,A_\delta(f)]-i[H_E,A_\delta(f)]\right)
\tag{34}
$$
on the vacuum under the transported commutator hypothesis. This identity uses the two opposite characteristic speeds. Assume in addition the following fixed-workspace number bound. On the proper interval supporting these packets, the two anchored CAR legs are represented by a density with finite first free occupation moment in a product-chirality reference Fock space. The reference opposite-chirality contraction can be taken zero, for instance with the NS product reference. A bounded smooth cross contraction is harmless. The older [local normality][old-normal] and [packet workspace][old-refresh] support this type of estimate, but it should be verified for the precise reference chosen.

The Hilbert–Schmidt bound on the kernel in the first term of (34) gives
$$
\|A_\delta(f)\Omega\|\le C_f\sqrt\delta .
\tag{35}
$$
To verify the number estimate explicitly, decompose a quadratic CAR form into pair creation, annihilation and number-preserving parts. On particle number $n$ a pair annihilator with Hilbert–Schmidt kernel $a$ has norm at most $\sqrt n\|a\|_2$. Indeed write it as a sum of the row annihilators of $a$ times the individual annihilators and apply Cauchy–Schwarz to their norms. The identity $\sum_i\|c_i\Psi_n\|^2=n\|\Psi_n\|^2$ gives the bound. The same argument with bounded row creators gives the number-preserving estimate. The adjoint gives the pair-creation bound with $\sqrt{n+2}$. These bounds persist under projections onto the one-particle frequency subspaces. The possible scalar contraction just mentioned is $O_f(\delta)$.

For the electric term divide the endpoint center $x$ into $O_f(\delta^{-1})$ smooth cells of length $O(\delta)$ by a partition of unity with fixed rescaled profile bounds. Both endpoints of each cell lie in a common interval of length $O(\delta)$. The kernel of its $A_\delta$ becomes $\delta$ times a uniformly smooth compact two-leg kernel upon the coordinate and two fermion scalings. Thus (23), with the same electric commutator for mixed legs and with $\lambda=\delta$, bounds the electric commutator of that cell applied to the vacuum by $C_f g^2\delta^2\sqrt{1+|\log(g\delta)|}$. One factor of $\delta$ is the scaled kernel and one is the integration of the electric commutator. Uniformity follows by expanding the rescaled smooth kernels with rapid coefficient decay in a fixed box, using the current series bounds and the electric mean at that scale. The profile and the common anchor can be translated cell by cell. All insertions are invariant. Summing and moving the other time derivative to $h$ gives
$$
\|(B_{\delta/2}(h,f)-B_\delta(h,f))\Omega\|
\le C_{h,f}\big(\sqrt\delta+g^2\delta\sqrt{1+|\log(g\delta)|}\big).
\tag{36}
$$
The same holds for the adjoints. In particular the dyadic vacuum vectors converge with $O_{g,h,f}(\sqrt\delta)$ error. This estimate is local and uses no spectral gap. It does not identify the limit with the annealed two-insertion cofactor solely by commuting the Hamiltonian.

Under the stress gap, apply (2) to the bounded packets at spatial separation $R$ and integrate out to infinity at fixed $\delta$. The constants are at most polynomial in $\delta^{-1}$ by the product norm bound. For the original comparison at separation $R$, take $\delta$ dyadic of order $R^{-a}$ with $a>4$. Equation (36) controls both the two-point and the projected constant by Cauchy–Schwarz uniformly in $R$. Taking the decay order in (2) sufficiently high therefore gives $o(R^{-2})$ convergence to the constant for the limiting smeared mass vectors. If their two-point is the Wightman continuation of the ordinary Lorentz-scalar mass correlator, the latter away from coincidence has the positive Euclidean radial representation $v+\int K_0(\sqrt{s}\,r)\,d\mu(s)$ with conventional positive factors absorbed. A possible massless nonvacuum scalar spectral piece must be treated consistently with existence of this representation on arbitrary compact tests in two dimensions. On the spacelike region the same radial function is evaluated at the spacelike distance. For nonnegative compact real $h,f$ with integrals one, monotonicity gives a lower bound for the smeared two-point at large $R$ by the Euclidean radial function at $R+C_{h,f}$. In particular (1) and a zero projected constant contradict the $o(R^{-2})$ bound. This last step needs the Wightman identification just specified and the exact nonzero source normalization. The required ground-phase disintegration and center calibration remain separate.

## Verification route in a fixed physical workspace

The occupation hypothesis can be weakened, and the domain assumption can be isolated to a fixed circle. This section records the reduction in order to specify the relation to [the stress construction](stress.md). It is conditional on the bundle and local sewing identifications there and in [the previous local argument][old-normal].

### A fixed-circle replacement for the occupation input

Suppose the invariant local tests and their bounded products on one fixed interval have a normal realization in the parallel frame by a density of finite first free energy on a reference circle of fixed circumference $\ell$. Put the seam outside this interval. A spin change at the seam does not affect the following local argument. The Ramond zero modes have finite dimension. The sufficient free first moment is $\operatorname{Tr}\sigma(1+L_{0,R}+L_{0,L})<\infty$, with the appropriate fixed vacuum shift. Color-invariant estimates on a proper interior block can use the actual Haar-integrated density in that frame. For the current column the sum of color norms is the invariant quantity, and one can first average the state over common anchor color.

On the circle of scaled length $\ell/\lambda$, take $p_n=2\pi n\lambda/\ell$, with the appropriate spin shift for fermions. For a scaled current packet, the lowering coefficients are $(\lambda/\ell)\widehat f(p_n)$. By Cauchy–Schwarz and (3) the occupied lowering norm is at most
$$
C_\sigma \left(\sum_{n>0}(\lambda/\ell)^2|\widehat f(p_n)|^2\right)^{1/2}
\le C_\sigma \sqrt\lambda\,\|f\|_2
\tag{37}
$$
for an interior packet, by Parseval. A compact momentum packet used in the coefficient expansion obeys the same bound with its finite mesh norm, uniformly bounded by the length of the support and the Fourier sup. For fermions the packet coefficients are proportional to $\sqrt{\lambda/\ell}\,\widehat f(p_n)$. Using the free occupation moment as weight gives the bound
$$
C_\sigma^2 \sum_{n>0}\frac{\lambda\,|\widehat f(p_n)|^2}{n}
\le C_{\sigma,\ell}\lambda\big((1+|\log\lambda|)\|f\|_1^2+\|f\|_2^2\big)
\tag{38}
$$
on the squared annihilation norm. Split the sum at $1/\lambda$. Fixed zero modes have small coefficients and are controlled separately. These bounds suffice in place of the stronger powers in the ultraviolet occupation input. The Fourier splitting uses the full **reference** state for the estimates. The unsplit invariant packet is the local observable whose GNS norm is computed, so the argument needs no infinite-line extension of a single half-frequency mode of the physical state.

For the integrated current variation, expand directly in the discrete momenta using the same $A(p)$ as above, and assign the value at zero by continuity of the Fourier transform of $h_{y,\chi}$. The decay and the unit-cell Fourier-series bounds are uniform on the mesh. Coefficients with compact momentum support yield rapidly decreasing spatial packets on periodization. They agree with their line versions up to an arbitrarily high power of $\lambda$ on boxes of size $\exp(\operatorname{poly}(j+1))$, with the same statement for any fixed number of derivatives. This follows by summing the Schwartz tails over all nonzero images. The current-current vacuum scalar on the mesh differs from its integral by $O(\lambda)$ times the moment and first-derivative bounds on the frequency packet. For mixed current and CAR contractions one can use the single-particle commutator of the current with each packet first, then the free CAR contractions. The free circle two-point distribution differs from the line distribution on such boxes by a smooth $O(\lambda)$ kernel with polynomial control of all fixed derivatives, by the elementary sine or cotangent series. Alternatively in the contraction involving the two-creation current vector use its compact triangular momentum support, for which the same Riemann-sum bound holds up to the two axes. These comparisons, (37)–(38), and absolute truncation bounds in the current series establish the ultraviolet substitutions with the requisite precision on the fixed workspace. For the fixed-width mean difference in (30), the physical primitive has bounded $L^2$ norm on the fixed circle, so its annihilation estimate costs $O(1)$, as required. On the discrete Fourier series the bound on the half-profile oscillation follows by summing the same rapidly decaying multipliers.

For clarity about (25), one can first take matrix elements on a finite left grade. In $D_y B$ every monomial has at most one sharp endpoint profile. Its Fourier coefficients are $O((1+|n|)^{-1})$ uniformly in $y$ by integration by parts. All remaining packet profiles are smooth. In a matrix element of $D_yB\,J_{-n}\Omega_{\rm f}$ the two creations at total momentum $n$ must contract against these profiles or a fixed finite-grade vector. At least one of the two high-frequency sums therefore has arbitrary smooth decay or finite support, while the other costs $O((1+|n|)^{-1})$. Splitting at $n/2$ shows that the full sum is $O((1+|n|)^{-1})$. The primitive adds another $1/n$, so the matrix elements are absolutely summable. Smoothing the sharp cuts in the same color first gives this calculation with uniform bounds, since mollification does not increase the bounded-variation norm. This justifies the matrix-element primitive manipulation without assigning a finite vacuum norm to a pointwise unsmeared electric field. $D_y^2 B$ is taken in its bounded CAR meaning, with both step variations on the same leg allowed.

### Vacuum domain from a fixed-circle graph

On a circle with the graph domain in [stress.md](stress.md), a bounded smooth singlet CAR polynomial supported off the seam preserves the common graph domain. In that frame it is independent of the holonomy, and its free commutator differentiates the packet profiles. On another chart the same assertion uses the smooth transition. With a color frame placed off the support, the electric commutator with a field uses its transported generator and the downstream step. The difference between the upstream and negative downstream steps is a constant generator, which vanishes on the invariant polynomial. Two successive same-color variations agree in either convention because that constant generator commutes with its own component. The two legs of the electric square give (23) by the Leibniz identity, with the scalar subtraction canceled. One may mollify the primitive first. In the same-color product there is no derivative of that color basis since $f^{aab}=0$. A smooth exterior mean on either side has zero same-color action on $D_y^a B$. This gives (24). In particular one can place the base point on the same exterior side when interpreting the mean Casimir.

On this fixed circle the integrated current sum in (23) even converges in norm as a map from the form domain to the Hilbert space. In the smooth frame the large mode coefficients are $O_B(|n|^{-2})$ in CAR norm by the two integrations in the coefficient calculation. The current mode norm relative to $(1+L_0)^{1/2}$ is $O(\sqrt{1+|n|})$, summable after that weighting. The electric mean is bounded from the form domain by the smooth horizontal and current bounds. The double variation consists of bounded CAR products. At fixed packet scale these bounds justify removing the electric mollifier and justify linear combinations of packet products with rapid coefficient decay. They require the equality of the closed electric term with this primitive prescription, including its subtracted scalar.

Let $C(B)=[H,B]$ denote the resulting fixed-circle operator on the form domain. Duhamel's identity on the graph core and the form bound give strong convergence
$$
t^{-1}(\tau_t B-B)\Psi\longrightarrow i C(B)\Psi
$$
on every form-domain vector, with difference quotients uniformly bounded from the form domain for $|t|\le1$. This follows first on the graph domain, then by density and conservation of the shifted full-circle form norm. Use the physical block density $\sigma$ for a slightly larger interval with $\operatorname{Tr}\sigma(H+c)<\infty$. Spectral decomposition of $\sigma$ and dominated convergence give the same convergence in the vacuum seminorm of the block, provided the short-time evolutions are exactly identified with those of the target by local sewing. The resulting local unbounded-vector expression can also be read by first approximating the smooth current and electric fields by bounded spectral tests in this state. For the integrated singular term use compact smooth approximants to $h_{y,\chi}$ after the $y$ integration, with the summable bound just given. This argument proves the vacuum domain and the needed single derivatives from the stated finite-circle and normal-block hypotheses. No uniform global second energy moment is required. A localized lapse commutator in item 3 of the stress identification has the same proof on the fixed block when that local charge is matched in the thermodynamic representation.

## Proof boundary for reuse

* Equations (1) and (3)–(21) are respectively a local complex-analytic estimate and an affine representation argument, the last comparison conditional on (17). The latter includes the full graph correction and the truncation argument.
* Equations (22)–(32) give a conditional route to the stress gap. The fixed workspace above reduces occupation and packet-domain assumptions to the earlier continuum graph and local representation assertions. They must hold for **the same vacuum** as the cone, the exterior Casimir propagation, the stress Ward identity and the Lorentz spectral law. A mere fixed-momentum compactification, a current bound in a different GNS space, or an upper propagation velocity larger than one does not suffice.
* Equations (33)–(38) address local smoothing and comparison. To use the point mass route one must still identify the resulting spacetime mass two-point with the annealed scalar in (1), justify its rotation and phase projection in that vacuum, and fix its precise physical-band normalization. The [bounded mass packet](mass-packet.md) bypasses this point-field route. Charged-sector minimization is separate in either case.
* This is a proposed proof chain for review. No claim here promotes the older continuum construction, the required Lorentz and stress identifications, or the new comparison itself to an independent certification of the regulated proposition.

[old-null]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/null-spectral-bridge.md
[old-cap]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/rough-holomorphic-cap.md
[old-frame]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/noncompact-insertion.md
[old-local]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/tangent-local-core.md
[old-normal]: https://github.com/ACACIA0047/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/work/local-normal-tangent.md
[old-refresh]: https://github.com/ACACIA0047/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/primary-refresh-energy.md

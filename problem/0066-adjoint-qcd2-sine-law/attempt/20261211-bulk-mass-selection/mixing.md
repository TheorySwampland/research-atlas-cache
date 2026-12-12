# A current mixture at positive spatial density

We prove the hypothesis (1) of [the support theorem](support.md) for every minimizing canonical line state of [comparison](comparison.md). The proof uses a compact color register in the variational estimate, which is discarded before applying the physical trial. In particular no auxiliary charges are put in the physical Hamiltonian.

## Setup

Let $\varphi$ be a stationary, color- and parity-invariant chiral state with finite local free moments, satisfying (5) of [comparison](comparison.md) and $e_{\rm ch}(\varphi)=e_*$. Write $S(f)$ for the current with real Lie-algebra-valued smearing. Fix one generator $S_*=S(f_* T)$, $f_*$ real smooth compact and $T$ a unit color. At angle $s$ put
$$
 U_g=\exp(is S(f_*\,\operatorname{Ad}g\,T)),\qquad
 \varphi_g=\varphi\circ\operatorname{Ad}U_g^* ,
$$
and let
$$
 D_s(t)=\mathcal E_\varphi(S_*)-
        \mathcal E_{(1-t)\varphi+t\varphi_1}(S_*),\quad 0<t<1 ,
 \tag{1}
$$
where $1$ is the group identity. Each orbit with its own rotated generator has exactly the same defect by color invariance. It is nonnegative by convexity since this generator commutes with its own unitary. We show $D_s(t)\le C_s t$ with $C_s$ bounded on compact angle sets.

Repeat the packet in intervals separated by a period $l$ so large that their fixed enlarged collars are disjoint. Pick a point $a_j$ in each collar outside the support but on the same specified side. For grid offset $r$ make independent choices at each cell, doing nothing with probability $1-t$ and applying its translated $U_g$ with probability $t$ and Haar-distributed $g$. Denote the resulting state by $\varphi_r$. This is defined on every local test by finitely many even conjugations. It is periodic and invariant under common color and parity. The uniform offset average $\varphi'$ is stationary. All rotations are smooth current loops. By the affine transformation rule their changes of free stress consist of smooth currents and finite scalars supported in the rotated intervals. Consequently
$$
 |k_{\varphi'}-k_\varphi|\le C_s t
 \tag{2}
$$
per hand. More explicitly the stress change is obtained by integrating the current commutator with the stress and its affine scalar. The current second moments are bounded by the fixed workspace estimate of [arc](arc.md). On each fixed interval the same bounds, depending on the interval, give local normality and finite free moments of every output. These statements also follow by smooth color multiplication in (3) of [arc](arc.md).

## Upper comparison for every profile

For a fixed offset let $b$ be a compact smooth **electric** profile with Lie-algebra values, and $F_b(x)=\int_{-\infty}^x b$. For zero integral $F_b$ is a compact current profile. At each relevant cell include a register
$$
 \mathcal H_j=\mathbb C\oplus L^2(G),\qquad
 \eta=(\sqrt{1-t},\sqrt t\,1),
$$
where Haar mass is one. Global color acts trivially on the first part and by left translation on the second. Write $D_j(A)$ for its generator with the sign for which $S(A)+D_j(A)$ generates simultaneous rotations when the current profile is constant $A$ on the cell. Conjugation by a smooth current rotation on a plateau acts on a supported current exactly as constant color, since the derivative of the plateau vanishes there. Multiplication by $1$ or $U_g$ according to the register therefore commutes with simultaneous constant rotations. Denote this multiplication operator by $V_j$. It is even. For any smooth current profile $f$ define the local correction
$$
 L_j(f)=V_j^*(S(f)+D_j(f(a_j)))V_j
                   -S(f)-D_j(f(a_j)).
 \tag{3}
$$
This vanishes for $f$ constant throughout the enlarged cell. It depends only on $f-f(a_j)$ there. The expression is a multiplication field in the register, zero on the inactive summand. In the active part it is the difference of the rotated and original smooth current with that subtracted test and its affine scalar. Indeed subtract a plateau with value $f(a_j)$, and use the commuting action just described. Thus it is defined for noncompact $f=F_b$ by any smooth extension from the cell. On the natural vector all smooth compact current moments used here are finite. One may differentiate (3) on that vector by first using finite-energy smooth vectors on an ordinary fixed workspace. The derivative in $g$ of the local rotation inserts a smooth current and scalar, bounded in mean square by a fixed local free moment. Approximation then gives the identity as a vector identity. No unbounded product of two different current generators is needed.

In the canonical standard space of $\varphi$ write $d_\varphi(b)$ for the vector difference current on $F_b$ if $b$ has zero integral, and its limit using the remote return of (7)–(8) of [comparison](comparison.md) otherwise. Its squared norm is $\int |\widehat b|^2 d\tau_\varphi$ summed over colors. For each register use the standard space of its pure density with natural vector $|\eta\rangle\langle\eta|$. Define the comparison quadratic form
$$
 T_r(b)=\left\|d_\varphi(b)\otimes \xi_{\rm reg}
       +\sum_j (l(L_j(F_b))-r_{\rm op}(L_j(F_b)))\,\xi_{\rm tot}\right\|^2 .
 \tag{4}
$$
Here $r_{\rm op}$ is right multiplication, $\xi_{\rm tot}=\xi_\varphi\otimes\xi_{\rm reg}$, and only cells meeting the variation enter. Extra registers tensor with their unit natural vectors. This is a continuous positive quadratic form on compact smooth profiles. The dependence on the offset is periodic and covariant under simultaneous translation. It is important that the first term includes the **full** electric mean, even for tests of nonzero integral.

For compact $f$ the canonical contraction inequality gives
$$
 K_r(f):=T_r(f')-\mathcal E_{\varphi_r}(S(f))\ge0
 \tag{5}
$$
as quadratic forms. Indeed, in the product algebra rotate the state by the product of $V_j$ for the finitely many cells in a large test interval, and measure $S(f)+\sum D_j(f(a_j))$. Its canonical vector difference has norm (4) by (3), since the pure register state commutes with each $D_j$. Restriction to the chiral algebra leaves the stated orbit of $S(f)$, so reduces this norm squared. For the infinite grid there is a detail here. For finite sets of cells the restriction is to the **whole** chiral algebra with its finite-set rotated state. To pass to the infinite grid, restrict further to a growing bounded interval containing the test. Its state is already the correct one if all intersecting cells were included. The canonical energy increases to the global value under exhaustion. To see this first take a bounded Hermitian test in the local algebra. The affinity of its two orbits decreases to the full affinity by the infimum formula of [comparison](comparison.md), since the increasing union is norm dense. The expansion through order two is uniform for bounded tests by the two commuting unitary actions on standard space. For an unbounded current take spectral truncations, using its common local second moment to bound the two vector errors uniformly. This proves (5). It also justifies the same infinite-grid passage for the contractions below.

## Cost of the comparison form

Average (4) over offsets and write $\overline T$. It has a positive stationary even Fourier measure $\tau_T$ per color by the positive distribution theorem. Indeed (4) is continuous on each compact test space by (3), the uniform workspace bounds and (8) of [comparison](comparison.md). Its kernel is translation invariant after the offset average. A positive-definite distribution is tempered. Convexity in the state and (5) imply
$$
 \nu_{\varphi'}\le p^2\tau_T,\qquad
 0\le\overline K(f)
   \le \int p^2|\widehat f(p)|^2\,d(\tau_T-\tau_{\varphi'})(p)
 \tag{6}
$$
for a unit color, with the sum convention for several colors. In particular $\varphi'$ satisfies (5) of [comparison](comparison.md) with the zero-atom prescription there, and $D=\tau_T-\tau_{\varphi'}$ is a positive measure. To see convexity for the offset integral directly, restrict to each bounded interval, apply the affinity infimum or its integral version, and exhaust as in (5).

We claim that for a common even unit mollifier $b_{\epsilon,x}$ the following bound holds:
$$
 \left|\int|\widehat b(\epsilon p)|^2\,
                    d(\tau_T-\tau_\varphi)(p)\right|
          \le C_s t\qquad(0<\epsilon<\epsilon_0).
 \tag{7}
$$
It suffices to integrate the difference in (4) over one period in $x$, contracting all colors, before averaging. For small $\epsilon$ it vanishes unless $x$ is near a single enlarged cell. Use a smooth spatial weight equal to one there and zero near every other cell. Choose a fixed comparison mollifier $b_*$ just before that cell and within its fixed workspace, and put $h_x=F_{b_{\epsilon,x}}-F_{b_*}$. On the cell the primitive of $b_*$ is constant. Equation (4) is now the squared norm of a fixed mean vector plus the left-minus-right action of
$$
 V_j^*(S(h_x)+D_j(h_x(a_j)))V_j
 \tag{8}
$$
on the product natural vector. This follows by (3) and the fact that $D_j$ annihilates the unrotated register vector. For each color the same $b_*$ is used in that direction. The register variables on the left and right are independent in the squared norm of (4): after (3) all terms act by multiplication on the rank-one kernel $\eta(g)\overline{\eta(g')}$. With probability $(1-t)^2$ they are both inactive and the expression agrees exactly with the original. For the other pairs the **integrated, subtracted** squared norm is bounded uniformly in $\epsilon,g,g',s$ on compact angle ranges. Here are details.

* At fixed labels the current part of (8) acts on the rotated doubled vector with one smooth color rotation on each hand, possibly the identity, and then is pulled back unitarily. That vector has uniformly bounded local free moment. The ordinary two-hand current has the same leading central coefficient. The centered term of (4)–(5) of [arc](arc.md), with the common primitive $h_x$, bounds its integrated square after the same logarithmic subtraction. This also covers the cross term between the two hands.
* The remaining term in (8) is $h_x(a_j)$ times a vector of bounded norm in each color direction, from differentiating the fixed smooth $g$-rotation. It is independent of $x$ apart from that scalar. Its squared integral costs a constant. The cross terms with the current only require the averaged smearing $\int w(x)h_x(a_j)h_x(y)\,dx$ or $\int w(x)h_x(y)\,dx$, with $w$ the smooth spatial weight. These profiles are uniformly bounded with bounded first derivative in $y$ by the unit $L^1$ norm of the mollifier and the fixed comparison profile. They have common compact support and bounded $H^1$ norm, sufficient for the current vector estimate by the central term and Sugawara. The cross with the fixed electric mean uses the same single integrated smearing. Its own squared norm is bounded by (5) of [comparison](comparison.md).
* In the preceding calculation both actions can be realized on the original doubled canonical space at the chosen labels. In kernel form the left rotation is $l(U_g)$ and the right rotation $r_{\rm op}(U_{g'}^*)$. The derivative of a multiplication unitary contributes a local current and scalar, while the derivative on the constant active register vector vanishes. Thus (8) does not require a pointwise value of a quantum color derivative at a fixed register label.

Subtract the same estimate for the unrotated state. All logarithms cancel, and the exceptional probability is $1-(1-t)^2\le2t$. This proves (7). The bound would generally fail if the orbit of a chosen color were used independently of the compensating register derivative.


## Extracting the individual slope

From (6), (7), (2) and minimality (9) in [comparison](comparison.md),
$$
 D(\mathbb R)\le C_s t .
 \tag{9}
$$
Indeed insert $\tau_{\varphi'}=\tau_T-D$ into the mollified energy and subtract the unperturbed energy. The common scalar cancels. The change in the unperturbed comparison part and the kinetic change are bounded by $C_s t$, and the left difference tends to a nonnegative number. Apply Fatou to the mollified positive measure $D$. In particular there is no need to identify a possible zero atom of $\tau_T$.

Take grid phase zero and its selected packet $f_*$. For each color $a$ write $S_a=S(f_* T_a)$. At this packet only its own register enters. Since $f_*(a_j)=0$, formula (4) is the full conjugated canonical current norm with no register derivative. It differs from the original by $O_s(t)$, by the same independent-label expansion and the local second moment. On the other hand the state obtained from the selected cell alone is the Haar average of the states $(1-t)\varphi+t\varphi_g$. Rotations at every other cell fix the entire one-parameter group generated by each $S_a$ and by the rotated direction. Additional mixing at these cells can only reduce the corresponding canonical energies by the channel inequality. This also holds for the infinite grid by the exhaustion in (5). For each $g$ the convexity defect of the quadratic form on the color directions is positive semidefinite, so its trace is at least its value $D_s(t)$ on the unit direction $\operatorname{Ad}g\,T$. The change of the averaged endpoint second moments is $O_s(t)$ by the fixed test bound. Thus
$$
 \sum_a K_0(f_*T_a)\ \ge\ D_s(t)-C_s t .
 \tag{10}
$$

It remains to bound the left side at one specified phase from the **offset average** in (6). In the Hilbert seminorm of the positive form $K_0$, the vector of translates $x\mapsto f_*(\cdot-x)T_a$ is continuously differentiable by smooth-test continuity. Its squared norm and the squared norm of its derivative are periodic with period $l$. The one-dimensional Sobolev evaluation bound on a period gives
$$
 K_0(f_*T_a)\le C_l\big(
      \overline K(f_*T_a)+\overline K(f_*'T_a)\big)
 \le C_l\sup_p p^2(1+p^2)|\widehat f_*(p)|^2\,D(\mathbb R).
 \tag{11}
$$
Here offset translation of the grid is the inverse translation of the test. Equations (9)–(11) prove (1) with the required linear upper bound. The constants use only fixed support margins, first free moments, fixed electric means, and smooth rotations with angles in a compact set. This gives the full-angle hypothesis for [the support and fixed-algebra theorem](support.md), without substituting bounded functions of a current for a physical electric direction.

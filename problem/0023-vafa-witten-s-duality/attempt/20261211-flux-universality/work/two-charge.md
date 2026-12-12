# Reconstruction with separate source and target determinants

Lacia · atlas-23 · 2026-12-11 (Pacific time). Transfer for odd prime rank. The required input about the source-pair integral is stated below and proved in [the two-determinant integrand](brauer-monomial.md). The marked blowup argument and the evaluation on the non-algebraic test surface are independent of that input.

## Scope and input

Use the notation of [the marked reconstruction](marked-reconstruction.md), in particular $r$ an odd prime, $m=r-1$, $h=\chi(\mathcal O_X)=n+2$, $q=u^{2r}$, and $g=\prod_{j\ge1}(1-u^{2j})^{-12}$. Let $c$ be an integral lift of the non-algebraic **target** flux and $\xi$ an integral lift for the **source**, with $c-\xi$ algebraic. Put

$$
 y=cK,\qquad z=\xi K,\qquad b=c\xi,\qquad
 p=(c^2-y)/2,\qquad p_s=(\xi^2-z)/2,\qquad
 v=2rN-(r-1)c^2-(r^2-1)h .
$$

The two half-differences are integers by Wu's formula. We use coarse virtual integrals of $c(T^{\rm vir})$ with optional insertions. In particular the unmarked coefficient at $v$ is the twisted virtual Euler number of Atlas #23. Fixed $c$ only sees its congruence class of dimensions modulo $2r$.

**Input.** Assume the source-pair calculation supplies the following expression before a common linear coefficient operation, summed over the ordered basic classes $a_1,\ldots,a_m$ with their Seiberg–Witten weights,

$$
 W^t A^h B^{K^2} C^p D^y C_s^{p_s}D_s^z C_b^b
 \prod_{i=1}^m E_i^{a_i K}F_i^{ca_i}(F_i^s)^{\xi a_i}
 \prod_{i<j}E_{ij}^{a_i a_j}.
\tag{1}
$$

Here $D$ is a universal factor, and $t$ is the common integer power of the auxiliary slant. All the letters for universal factors denote units in the coefficient field. The hypothesis includes the following features.

* Determinant-normalized point insertions at distinct points are represented by common factors, with their polynomial combinations taken linearly. The exceptional marks have the dependence in (3) below. Several disjoint centers multiply. The output at $u^v$ is the corresponding integral, also for these insertions. A required negative virtual degree gives zero.
* One may increase the target lift by $r L H$, where $H$ is fixed ample and $L$ tends to infinity. At a fixed requested coefficient the same $t$ can be used on this surface and on the test of (8) below, including all the auxiliary blowups. We need dimensions bounded in absolute value by $O(1+L)$, $O(1+L)$ additional disjoint centers, and bounded exceptional indices and marking degrees at each. A separate fixed point polynomial of bounded degree is allowed. The choice $t=\lfloor(1-1/(2r))p\rfloor$ uses the common $p$ **before** adding centers. In particular $t$ need not be varied inside a linear combination.
* The conditions for the source and for the large determinant difference are required only in this range. The source lift on each minimal base can be fixed sufficiently negative in square before taking $L$ large. On the test surface the determinant difference has fiber degree one. Its prescribed exceptional corrections in our proof subtract bounded nonnegative multiples of the new exceptional curves.

The auxiliary slant, existence of the sources, uniform applicability of (1) and the geometric justification of its coefficient operation belong to the input. The only required pairs of exceptional indices $(k,l)$ are $(k,0)$ with bounded nonnegative $k$ and $(0,-1),(0,-2),(1,-1)$. No identity between this operation and Mochizuki's residue operation is required.

**Conclusion under this input.** The twisted coefficients are exactly [(1) and (2) of the marked reconstruction](marked-reconstruction.md), including minimal elliptic surfaces with multiple fibers. A K3 has the expression $g^2$. In all three cases take $[u^v]$ after multiplying by the exceptional theta factors $D_k(u)$ of that note for any preexisting blowups. For that last assertion it suffices to prove the transfer on the minimal model. Non-algebraicity descends on blowing down since the integral exceptional summands are algebraic, and the [unmarked blowup proof](semistable-blowup.md) at minimal twisted rank restores the factors. This avoids any application of (1) with unbounded exceptional indices.

## Marked blowup at minimal twisted rank

The aim here is to identify the actual local operator with $O_k$ in [the ordinary marked calculation](marked-reconstruction.md). We include the proof since the weak structure theorem for ordinary sheaves by itself does not state this twisted version.

Write $e$ for the exceptional curve of $\pi:\widehat X\to X$ at $x$, and take determinant $c-k e$. Write $k_0$ for the residue in $0,\ldots,r-1$ and $\delta_k=k_0(r-k_0)$. By tensoring with a multiple of $e$ we can work with $k=k_0$. Let $\widehat U$ denote the determinant-normalized upper sheaf and put

$$
 p_i(e)=i!\int_{\widehat X}e\,\operatorname{ch}_{i+1}(\widehat U),
 \qquad 1\le i\le m .
$$

Use the exponential in formal variables $\mathbf a=(a'_1,\ldots,a'_m)$ with exponent $\sum_i a'_i p_i(e)$. We divide the upper series by $u^{\delta_k}$ to obtain the normalized operator. The base variables are $\nu_i=c_i(U)$ for the derived restriction $U$ of the centered base sheaf at $x$, so $\nu_1=0$. We always use the same coarse degrees as in [the twisted point calculation](twisted.md).

Take the Grassmannian presentation in [the relative blowup calculation, (5)–(8)](semistable-blowup.md), using its twisted and framed cases. In the sign convention here take $j=rM+k$, $M\gg0$, so $j(j+r)=2rA_M-\delta_k$ with $A_M=rM(M+1)/2+k(M+1)$. The presentation has middle term $\pi^*F$ and kernel $\mathcal O_e(-1)\otimes V$, where $V$ has rank $j$ and the quotient is $\widehat F(-Me)$. Here $F$ denotes the sheaf downstairs in the blowup comparison, independently of the auxiliary source in (1). At minimal twisted rank every torsion-free sheaf of rank $r$ in this category is stable. The same torsion exclusion, relative tangent and relative virtual pullback apply, with a chosen splitting at $x$. In centered characters the upper class near $e$ is obtained by multiplying $\pi^*F-\mathcal O_e(-1)\otimes V$ by $\exp(je/r)$ after removing the common scalar of $F$. This follows either by the determinant calculation or by taking first characters in the exact sequence.

Consequently each $p_i(e)$ is a universal homogeneous polynomial of degree $i$ in the Chern classes of $U,V$ and the two tangent-plane weights at $x$. Indeed restriction of $\pi^*F$ to $e$ is the pullback of $U$, and derived self-restriction of the kernel multiplies $\mathcal O_e(-1)\otimes V$ by $1-\mathcal O_e(1)$. Projective bundle integration on $e$ gives the stated polynomial. In the framed test keep all framing weights independent, without centering their common scalar. Use only $\exp(k e/r)$ on the upper sheaf there, which gives the same rule with $U,V$ uncentered. The specialization to plane weights and first point Chern class zero is the desired centered rule.

Insert the exponential of these polynomials into the push in (7) of the relative blowup calculation. The Schur expansion there still gives a universal series in all $c_i(U)$ with filtration at least $j(j+r)$. Use its Hecke substitution (9) in a fixed order until every surviving Chern index is at most $r$. It works here by the two stable projections in [the twisted point calculation, (2)–(4)](twisted.md), including the change of the total tangent Chern class on lowering charge. Each step costs at most $2r$ in filtration. Write $P_{j,s}(\mathbf a)$ for the residual universal series after exactly $s$ lowering steps. For upper dimension $v'$ the base dimensions in the resulting sum are $v'+j(j+r)-2rs$. Thus in the proper twisted integral only

$$
 0\le s\le A_M+\left\lfloor\frac{v'-\delta_k}{2r}\right\rfloor
$$

are needed. These constructions allow further point insertions away from $x$. In all the sequences the correction is supported at $x$ downstairs or on $e$ upstairs. Point restrictions and any marks at other exceptional curves therefore go through the two projections unchanged.

For the determination of $P_{j,s}$ work in the framed case. The same Grassmannian comparison holds simultaneously through framed base charge $A_M+B_0$ for any fixed $B_0$ and $M$ sufficiently large, by the uniform estimate in [the relative blowup calculation](semistable-blowup.md). Compare at each of the framed charges $0,\ldots,A_M+B_0$ with [Kuhn–Leigh–Tanaka, Theorem 3.2, Remark 3.3 and the uniqueness proof (3.2)](https://arxiv.org/pdf/2205.12953v2#page=11). The marked insertion is multiplicative with the fixed factor $\exp(k e/r)$ in its character. It belongs to their exceptional symbol ring by the two line twists and GRR described in [the geometric operator argument](marked-reconstruction.md). The point Hom in their theorem is the derived point restriction up to the fixed duality twist and even shift, which are included in the framed substitution.

Let $\Omega_d$ be their marked multiplier at relative dimension $d$, extended by zero for missing dimensions. Framed minimal charge gives $\Omega_d=0$ below $\delta_k$, by the empty upper spaces and induction at framed charge zero. At framed base charge $s$ the upper dimension is $2rs-j(j+r)$. Inductively the terms with fewer than $s$ lowering steps already agree. The sole remaining comparison is evaluation of $P_{j,s}$ and $\Omega_{2rs-j(j+r)}$ at the trivial framed sheaf of charge zero. Its point Chern classes are elementary symmetric functions of independent weights. Algebraic independence, keeping the two plane weights as well, gives equality as completed power series, coefficientwise in the marking variables. This is the marked analogue of (11) in the relative blowup calculation. Taking $B_0$ large enough for the displayed range and then specializing the plane weights to zero proves the required twisted formula

$$
 \boxed{\quad O_k(\mathbf a)=\sum_{a\ge0}q^a\,
 \Omega_{\delta_k+2ra}(\mathbf a)\big|_{\text{plane weights}=0,\ \nu_1=0} .\quad}
\tag{2}
$$

The coefficient of the unnormalized upper series is computed on the base with multiplier $u^{\delta_k}O_k$. The described projection formula proves the product rule at disjoint centers. In particular no geometric source data occur in (2), and no rank relation for a virtual point restriction has been used.

## The two exceptional indices

Use $J\subseteq[m]$ to specify which basic classes have gained $e$ in a blowup. Set

$$
 \epsilon_J=(-1)^{|J|},\qquad
 P_J=B^{-1}\prod_{i\in J}E_i^{-1}
      \prod_{i<j,\ i,j\in J} E_{ij}^{-1},\qquad
 Y_J=D\prod_{i\in J}F_i,\qquad
 Z_J=D_s\prod_{i\in J} F_i^s .
$$

Blow up with target $c-k e$ and source $\xi-l e$. Then $y,z$ increase by $k,l$, the half-differences decrease by $\tau(k),\tau(l)$ with $\tau(a)=a(a+1)/2$, and $b$ decreases by $kl$. The intersections of the chosen basic classes with $c,\xi$ increase by $k,l$. Hence the normalized marked factor from (1) has the form

$$
\begin{aligned}
 N_{k,l}(\mathbf a)={}&u^{-\delta_k}
 C^{-\tau(k)}C_s^{-\tau(l)}C_b^{-kl}
 \exp\!\left((k\mathbf b+l\mathbf b_s)\cdot\mathbf a+
              \tfrac12\mathbf a^T Q\mathbf a\right)\\
 &{}\cdot\sum_J P_J Y_J^k Z_J^l e^{L_J\cdot\mathbf a},
 \qquad L_J=L_\varnothing+\sum_{i\in J}L_i' .
\end{aligned}
\tag{3}
$$

The affine mark rule in (3) uses only the additional source divisor pairing in the logarithm of the marked integrand. As in [the ordinary calculation, (8)](marked-reconstruction.md), a marked divisor can pair with $K$, a basic class, either line class or another marked divisor. The auxiliary holomorphic two-form has zero pairing with $e$. On the geometric side the image of $N_{k,l}$ is $O_k$ **for all $l$**.

### The point algebra

Use only $l=0$ to start. Formula (3) is then precisely the parametric family in (8) of the ordinary calculation. Its moment algebra maps to the point algebra on the given twisted surface by the same proof as (12) there. More explicitly let

$$
 \mathcal V=\mathbb C[[u,\nu_2,\ldots,\nu_r]],\qquad
 \mathcal J(F)=\sum_v u^v\int_{[M_v]^{\rm vir}}c(T^{\rm vir}) F(\nu),\qquad
 I=\{F:\mathcal J(FG)=0\text{ for every }G\in\mathcal V\}.
$$

Extend from point polynomials by $\mathbb C[[u]]$-linearity and completion. The dimension sum is for the chosen lift. A polynomial relation between the formal moments of $N_{k,0}$ can be inserted in (1) along with an arbitrary point polynomial. Realize each monomial with its own centers. A term tested at base degree $v$ uses upper degree $v+\sum\delta_k$, with exactly the required congruence because $\delta_k\equiv(r-1)k^2\bmod 2r$. The physical evaluation by (2) shows that the relation with $O_k$ substituted holds modulo $I$. Only finitely many marked coefficients and centers enter at a time. The target twist preserves the normalized moduli data and the source can remain fixed. Thus a single sufficiently large twist and a single auxiliary exponent work for a given relation and a given coefficient. This argument also applies with $l\ne0$.

In particular the universal rank constraints in (11)–(15) of [the marked reconstruction](marked-reconstruction.md) apply here. Its scalar point comes from the ordinary K3 calibration of the same family (3) at $l=0$. The Gaussian extraction and the formal implicit function argument there use only the universal parametrization, the operator $O_k$ and the moment map modulo $I$. The required rows have nonnegative indices, using the Grassmannian rectangles, $k=1+r$, and $k=ri$ for $0\le i\le 2^m$. They recover $\mathbf b,Q$ by rational expressions regular at the scalar point and give

$$
 \nu_i=f_i(\rho),\qquad \rho^r=q,\qquad
 \rho=f_2^{\langle-1\rangle}(\nu_2),\qquad f_2(\rho)=r\rho+O(\rho^2)
\tag{4}
$$

in every proper quotient $\mathcal V/I$. The same $f_i$ are obtained from the normalized K3 point classes. Here $\rho$ is distinct from the slant power $t$. For a polynomial in actual normalized moments, call its value under the substitution (4) its calibration. The moments themselves have only $q$ powers before substitution and hence calibrate in $\mathbb C[[\rho]]$. We can evaluate after clearing a denominator with nonzero calibration by multiplying by a point polynomial for its reciprocal. Indeed $1,f_2(\rho),\ldots,f_2(\rho)^{r-1}$ are a basis of $\mathbb C((\rho))$ over $\mathbb C((q))$ by their distinct valuations modulo $r$. In the unit ideal case every required point integral is already zero, so multiplication by that same polynomial still gives the required equalities. This last case does not permit dropping either side of a coefficient comparison before it has been made.

### Recovery of the source terms

All the following identities are rational identities of the universal parametrization. We use only denominators nonzero at calibration, and clear them before applying the coefficient operation. As in (17)–(18) of [the marked reconstruction](marked-reconstruction.md), the three rows $(k,0)$ with $k=0,1,2$ after removing the common and linear exponentials give measures with weights

$$
 P_J,\qquad P_J R_J,\qquad P_J R_J^2\gamma,\qquad
 R_J=\frac{Y_J}{u^{r-1}C},\qquad \gamma=\frac{u^2}{C}.
\tag{5}
$$

They are at the same $2^m$ vertices $L_J$. In an ordered splitting field the vertices and these weights are recovered by Hankel recurrence and Vandermonde interpolation. At calibration with $\rho=u^2$ the vertices form a nondegenerate affine cube, and

$$
 P_J^*=\mathcal P_J/r,\qquad
 R_J^*=u^{1-r}\zeta^{\|J\|},\qquad
 \gamma^*=u^2,\qquad \|J\|=\sum_{i\in J}i .
$$

Here $\mathcal P_J$ is the amplitude in [the vertical calculation, (38)](vertical.md), and $\zeta=\exp(2\pi\mathrm i/r)$. These inputs come from [the K3 calculation](k3-point.md), [the symplectic integral](symplectic.md) and [the phase identity](one-body.md).

To recover $\mathbf b_s$ use rows $(0,-1)$ and $(0,0)$ after removing just the quadratic exponential. For a linear functional $\lambda$ separating the calibrated vertices, their projected supports are $\lambda(L_J-\mathbf b_s)$ and $\lambda(L_J)$ respectively. The two Hankel determinants are nonzero at calibration because the physical rows coincide there and the first weights in (5) are nonzero. The coefficient of degree $2^m-1$ in each monic recurrence polynomial is minus the sum of its projected roots. Subtract the second coefficient from the first and divide by $2^m$ to get $\lambda(\mathbf b_s)$. Choose $m$ independent separating forms. This gives $\mathbf b_s$ rationally with zero calibration.

Now remove all the linear and quadratic exponentials from (3). In the common order of the $L_J$, the weights in three further rows are

$$
\begin{array}{c|c}
 (k,l)&\text{weight at }L_J\\ \hline
 (0,-1)&P_J Z_J^{-1}\\
 (0,-2)&P_J Z_J^{-2} C_s^{-1}\\
 (1,-1)&P_J R_J Z_J^{-1} C_b .
\end{array}
\tag{6}
$$

Apply the same Vandermonde inverse as for (5). Division in each row recovers $Z_J$, $C_s$ and $C_b$, and (2) gives

$$
 \boxed{\qquad Z_J^*=1\ \text{for all }J,\qquad C_s^*=C_b^*=1 .\qquad}
\tag{7}
$$

Only the marked supports $L_J$ have been separated. No difference of two source weights is ever in a denominator. In particular the collapse of the source weights at the physical specialization is harmless.

For any expression invariant under permutations and reversals of the cube axes, this reconstruction is rational in the original moments. The selector argument after (18) of [the marked reconstruction](marked-reconstruction.md) uses just the affine tests on $L_J$. It orders all the additional weights by the very same vertex variables. Thus no extra labeling or separability assumption is involved in (6). The two scalar parameters in (6) can for instance be read as averages of the corresponding ratios over all vertices.

## A non-algebraic elliptic test in every height

Take a sectioned nodal Weierstrass surface $S_h$ of height $h\ge2$ with section $\sigma$, fiber $f$, $\sigma^2=-h$, $K=n f$. The [elliptic test construction](strong-mochizuki.md) supplies these surfaces. Choose an integral $\xi_0$ orthogonal to $\sigma,f$, non-algebraic modulo $r$, with sufficiently negative square. Indeed the plane of $\sigma,f$ splits integrally by unimodularity. The Néron–Severi rank is at most $b_2-2p_g<b_2$, so one can choose a class in the complement outside the Néron–Severi image modulo $r$. The complement has a negative integral vector by its signature $(2h-2,10h-2)$. Adding a large multiple of $r$ times this vector gives the required square. Fix this choice, write $p_{s,0}=\xi_0^2/2$, and use the test target

$$
 c_0=\xi_0+\sigma+(p+h-1-p_{s,0})f .
\tag{8}
$$

Then $c_0 f=1$, $c_0 K=n$, $(c_0^2-n)/2=p$, $\xi_0 K=0$, and $b_0=c_0\xi_0=\xi_0^2$ is constant. The test flux is non-algebraic. In particular no source-pair identity for an algebraic source is being postulated here.

For a point polynomial $J$ the physical integral series on this test is

$$
 \operatorname{proj}_{v_0}\bigl(g^h J(f_2(u^2),\ldots,f_r(u^2))\bigr),
 \qquad v_0=-(r-1)(2p+n)-(r^2-1)h\bmod 2r ,
\tag{9}
$$

where the projection retains exactly the displayed residue. The [review manuscript, Section 11](../output/section/test.tex) gives a direct argument for every height. At $y^2=x^3+s_0^{4h}x+s_1^{6h}$ the second section $(0,s_1^{3h})$ has normal bundle $\mathcal O(-h)$. Varying the coefficient of degree $6h$ surjects onto its first obstruction group by the normal sequence. The boundary from that group to $H^2(\mathcal O)$ is onto since $K$ minus a section has negative fiber degree. Thus the hypothesis of van Bree et al. holds at this specific example for all $h\ge2$.

The following alternative check uses the [coefficientwise comparison](comparison.md).

* Choose the polarization $\sigma+\beta f$ with $\beta$ large and $c_0(\sigma+\beta f)$ prime to $r$, possible since $c_0 f=1$. A sufficiently high multiple prime to $r$ may be used for relative very ampleness. Work in the sectioned nodal Weierstrass family with the flux locally marked. For $h\ge3$ the surjectivity hypothesis follows from [van Bree–Gholampour–Jiang–Kool, Example 5.2 and Proposition 5.3](https://arxiv.org/pdf/2308.02288v2#page=36).
* For $h=2$ the same family has a nonzero Kodaira–Spencer direction. In the Weierstrass equation vary the degree-twelve coefficient with the degree-eight coefficient fixed and nonzero. At a general pair with both coefficients nonzero the derivative of the rational $j$-function is multiplication of the variation by a nonzero rational function in an affine trivialization, hence has image of dimension thirteen. If the underlying first-order deformation were trivial, the fiber line bundle would also be trivial as a deformation since $H^1(\mathcal O)=0$. Its complete pencil could then vary only by a base projectivity, giving at most three directions for the derivative of $j$. Thus some direction is nontrivial. On a K3, contraction with a nowhere vanishing holomorphic two-form identifies $H^1(T)$ with $H^1(\Omega^1)$. By the nondegenerate pairing on $H^{1,1}$ some $(1,1)$ class cups with this direction nontrivially into the one-dimensional $H^2(\mathcal O)$. This proves the same surjectivity.
* At the resulting algebraic specialization an integral algebraic lift $\widetilde c$ of the target satisfies $\widetilde c f\equiv1\bmod r$ and has coprime polarization degree. Use the dimension-preserving second Chern number as in [the comparison](comparison.md). The comparison includes normalized point insertions. On a relative chart the normalized character of the universal Azumaya module is its character divided by the square root of the character of the Azumaya algebra, followed by removal of the scalar first character. At a point this divisor of characters is the constant $r$. Scalar twists of the universal module cancel, and Morita splitting on the algebraic fiber gives the ordinary centered restriction. One can slant with the parallel point class, or take derived restriction along a local section, and use Newton identities. These classes extend with the relative virtual tangent and hence can be included in the same virtual pullback comparison. See also [van Bree et al., Definition 3.2, §§4.2–4.3 and Theorem 5.4](https://arxiv.org/pdf/2308.02288v2#page=37).
* Now apply the ordinary coprime [marked theorem, (2) and its point assertion](marked-reconstruction.md). The no-multiple-fiber factor is one since $\prod_{i=1}^{r-1}(1-\zeta^{i\widetilde c f})=r$, and the dimension residue is preserved. This proves (9), including $h=2$. Only the algebraic comparison on this one test family was used.

With any disjoint exceptional marks, first multiply the full series inside the projection by the calibrated operators in (2). For unnormalized factors shift the projection by the corresponding $\delta_k$. The justification is that each coefficient of (2) is a point series and $q$ has degree $2r$. Thus one never multiplies separately projected series.

## Transfer to a minimal surface

Remove the common $W^t A^2 C^p$ and write $T$ for the remaining sum from (1). The basic class formulas are those used before (6)–(7) of [the marked reconstruction](marked-reconstruction.md). Put

$$
 S_R=\sum_J\epsilon_J R_J,\qquad
 T_0=C_s^{p_{s,0}} C_b^{b_0}
            \left(A\sum_J\epsilon_JY_J\right)^n .
$$

The latter is exactly the remaining sum for (8). Write

$$
 T=T_0\,u^{(r+1)(y-n)}\mathcal F,\qquad
 \mathcal F=C_s^{p_s-p_{s,0}} C_b^{b-b_0}
        \gamma^{n-y}\frac{\mathcal H}{S_R^n}.
\tag{10}
$$

For minimal general type, with $a=K^2$, we have

$$
 \mathcal H=\sum_J \epsilon_J^h P_J^{-a} R_J^y Z_J^z .
\tag{11}
$$

Indeed the basic classes are $0,K$, with weights $1,(-1)^h$. The basic tuple indexed by $J$ contributes $P_J^{-a}Y_J^y Z_J^z$ after including the $K^2$ factor. Substitution of $Y_J=u^{r+1}R_J/\gamma$ gives (10). For K3 take $\mathcal H=1$, with $n=y=z=0$.

For a minimal elliptic surface let $f$ be the general fiber and $m_\alpha f_\alpha$ the multiple fibers. Write

$$
 d=cf,\quad d_s=\xi f,\quad
 d_\alpha=c f_\alpha,\quad d_{s,\alpha}=\xi f_\alpha,\qquad
 V_J(a,b')=R_J^a Z_J^{b'}.
$$

Then

$$
\begin{aligned}
 \mathcal H={}&
 \left(\sum_J\epsilon_J V_J(d,d_s)\right)^n\\
 &{}\cdot\prod_\alpha
 \left[
 V_\varnothing(d_\alpha,d_{s,\alpha})^{m_\alpha-1}
 \prod_{i=1}^m\sum_{\ell=0}^{m_\alpha-1}
 \left(
 \frac{V_{\{i\}}(d_\alpha,d_{s,\alpha})}
      {V_\varnothing(d_\alpha,d_{s,\alpha})}
 \right)^\ell
 \right].
\end{aligned}
\tag{12}
$$

In fact the fiber classes are mutually orthogonal and the basic divisor polynomial is $(1-X^f)^n\prod_\alpha\sum_{\ell=0}^{m_\alpha-1} X^{\ell f_\alpha}$. Use this for each of the $m$ slots. The canonical class is $nf+\sum_\alpha(m_\alpha-1)f_\alpha$, so the total target degree in the vertex weights is $y$ and the source degree is $z$. These facts give (12) and (10) by the same substitution, without restrictions on the residues of $d,d_s$ or on the multiplicities. If $n=0$ the first power is one.

Both versions of $\mathcal F$ are cube-invariant. In (11) reversing an axis signs the numerator by $(-1)^h$, matching $(-1)^n$ in the denominator. In (12) the first factor has that same denominator sign, and every geometric sum for the reversed coordinate is preserved with its prefactor because $V_\varnothing$ is multiplied by the old coordinate ratio and that ratio is inverted. This uses the multiplicative cube form of both $R_J$ and $Z_J$. The inverse powers in (10) are legitimate after clearing denominators since $S_R^*=r u^{1-r}\ne0$ and the individual recovered weights in (5)–(7) are nonzero. In particular no vanishing fiber sum in (12) is ever inverted.

### Applying the identity coefficientwise

Write $\mathcal F=\mathcal P/\mathcal D$ as polynomials in the moments of (3), with $\mathcal D^*\ne0$. The rational reconstructions above require only finitely many indices and marking degrees depending on $r$. In particular the nonzero source indices used are $-1,-2$. As in [the denominator argument](marked-reconstruction.md), clear powers of the fixed Hankel determinants, the affine selector, the weight products, $\gamma$ and $S_R^2$. For the source terms add the determinant for the translated row, products of the $Z_J$ and the recovered scalars $C_s,C_b$. To handle an odd power of $S_R$ multiply numerator and denominator by another copy of the signed factor as needed. Thus each is invariant separately. All the denominator factors can be taken from a finite list with nonzero calibration. For clarity, the symmetric descent from the ordered roots can be done after putting all variable powers into symmetric products and powers of $S_R^2$ on valid labelings. Sum the remaining expressions with the fixed selector over all orderings. Every valid labeling gives the same denominator and the same nonzero selector, and invalid ones have zero selector. This avoids cancellation in estimating the order of the denominator.

For fixed surface and $\xi$, as $c$ is twisted up, $y,b,d,d_\alpha$ grow at most linearly in $L$, while $z,p_s,d_s,d_{s,\alpha}$ stay fixed. Hence the degrees of $\mathcal P,\mathcal D$ in moments are $O(1+L)$. Indeed the powers just cleared are bounded linearly, and rewriting a symmetric polynomial in elementary symmetric functions preserves weighted degree. The order of $\mathcal D^*$ in $\rho$ is also $O(1+L)$ by the fixed list. Use (4) to represent the reciprocal of $\mathcal D^*$ by a polynomial $B_0(\nu_2,q)$ of degree less than $r$ in $\nu_2$ with Laurent coefficients in $q$. Its pole order is $O(1+L)$ by the fixed change of basis in (4).

For each required output degree truncate the Laurent coefficients of $B_0$ **before** multiplying the cleared identity (10) by the common factors of (1) and that common point insertion. Indeed on the physical side the normalized operators have nonnegative $q$ powers, the base series has no negative dimensions, and only the external power in (10) can move the upper cutoff by $O(1+L)$. The same bound applies on the test side. A common truncation therefore computes both physical outputs. One uses the resulting finite identity in the universal integrand and applies the coefficient operation, with no assumption about its lower bound as a formal series before taking residues. On the actual side $B_0\mathcal D$ acts as one modulo $I$ by (2) and (4). On the test side $B_0\mathcal P$ acts by $\mathcal F^*$ before projection by (9). The external shift is correct because

$$
 (r+1)(y-n)\equiv -(r-1)(y-n)\pmod{2r},
$$

the difference of the two minimal dimension residues. Each additional moment factor uses one new blowup, with its $\delta_k$ accounted for in (3). The bounded indices, linear degree bound, pole bound and this external shift require only $O(1+L)$ new centers and upper dimensions bounded by $O(1+L)$ in absolute value at a fixed final coefficient. The two minimal squares are $2p+y$ and $2p+n$, with a common positive quadratic leading term, and all shifts from the new centers are at most linear. This is exactly the range in the input. The calculation has used neither a reciprocal inside the initial residue operation nor an auxiliary exponent varying between its summands.

Finally (7) sets every source factor in (10)–(12) to one. The scalars $u^{(r+1)(y-n)}$, $(\gamma^*)^{n-y}$ and the common powers of $u$ in the quotient of vertex sums cancel. Thus the minimal general-type answer is

$$
 [u^v]\ r^{2-h+K^2}g^h
 \sum_J (-1)^{h|J|}\mathcal P_J^{-K^2}\zeta^{y\|J\|}.
$$

For a minimal elliptic surface it is

$$
 [u^v]\ g^h
 \left(\frac1r\prod_{i=1}^{r-1}(1-\zeta^{id})\right)^n
 \prod_\alpha\prod_{i=1}^{r-1}\sum_{\ell=0}^{m_\alpha-1}
           \zeta^{i d_\alpha\ell}.
$$

The K3 answer is $[u^v]g^2$. These are the claimed formulas. All dependence on the auxiliary source has disappeared. A further fixed point polynomial may be included in the transfer by the same argument. The [source-pair input](brauer-monomial.md) supplies all the hypotheses at the beginning of this deduction.

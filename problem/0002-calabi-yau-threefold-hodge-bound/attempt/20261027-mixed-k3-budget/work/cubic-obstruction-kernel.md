# A two-degree detector and the complete cubic obstruction

Date: 2026-10-27 (Asia/Shanghai). Status: new deduction, complete relative to the explicitly cited source input and the preceding [full weighted cubic detector](low-weight-window.md). These inputs retain their recorded pending-review status. The result removes the independent higher syzygy tail from the cubic obstruction and gives an explicit finite necessary-and-sufficient integration test. It does not produce a nonzero tangent or prove the uniform Hodge bound.

## Result

Use the actual nonfibred minimum-selector source of the [universal weighted cutoff](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-quartic-negative-tangent-cutoff.md), with $V=H^3\ge730$. Write

\[
R=P/I=\bigoplus_{n\ge0}H^0(X,nH),\qquad
E_d=(I/P_+I)_d,\qquad
S_j=\operatorname{Tor}_2^P(R,\mathbf C)_j.
\tag{1}
\]

The polynomial variables have weights at most four, the equation weights are at most eight, and the first-syzygy weights are at most twelve. Let $\mathcal E\to I$ be a fixed minimal homogeneous equation presentation, $\mathcal Z$ its first-syzygy module, and $N=\mathcal Z/\mathcal Z_{\mathrm{Kos}}$. All maps below use the actual full ring and actual syzygy coefficients, not an arbitrary Artin algebra with the same Hilbert vector.

**Theorem 1 — the full weight-nine obstruction detector.** For fixed lifts of the minimal syzygies, restriction gives an injection

\[
\boxed{
T_R^2(-9)\hookrightarrow
\operatorname{Hom}_{\mathbf C}(S_9,\mathbf C)
\oplus\operatorname{Hom}_{\mathbf C}(S_{10},R_1).
}
\tag{2}
\]

Thus weight-eleven quadratic values and weight-twelve cubic values carry no independent obstruction data. Changing a weight-ten lift can add a linear multiple of a weight-nine syzygy; the displayed coordinates depend on the chosen lifts, but their joint detection property does not. There is no claim that constants on $S_9$ alone detect the group.

Let $c_3:T_R^1(-3)\to E_3^*$ be the cubic equation-constant map and put $K=\ker c_3$. The previous note detects $K$ by compatible quartic linear values modulo cubic translations in the full weighted branch. The next theorem resolves the remaining integration test into explicit equations on those actual classes.

**Theorem 2 — forced second correction and complete third obstruction.** Fix an actual conormal representative of $\xi\in K$, polynomial lifts $u_i$ of its values on minimal equations $F_i$ of degree $d_i\le8$, and give $t$ weight three. Choose $u_i=0$ for $d_i\le3$.

If the primary obstruction vanishes, the second correction

\[
v\in C_6:={\operatorname{Hom}}(E_6,\mathbf C)
\oplus{\operatorname{Hom}}(E_7,R_1)
\oplus{\operatorname{Hom}}(E_8,R_2)
\tag{3}
\]

is unique in this first-order gauge. For each chosen minimal syzygy $\sigma=\sum_i a_i[F_i]$ of weight $j$, choose homogeneous coefficients $b_i,c_i$ with

\[
\sum_i a_i u_i=\sum_i b_iF_i,\qquad
\sum_i a_i v_i-\sum_i b_i u_i=\sum_i c_iF_i.
\tag{4}
\]

Then the full third obstruction vanishes if and only if both of the following tuples vanish in their stated coefficient spaces:

\[
\boxed{
\begin{aligned}
\tau_9(\sigma)
&=-\sum_{d_i=6}b_i v_i=0
&& (\sigma\in S_9),\\
\tau_{10}(\sigma)
&=-\sum_{d_i=6}b_i v_i
  -\sum_{d_i=7}b_i v_i
  -\sum_{d_i=4}c_i u_i=0
&& (\sigma\in S_{10}).
\end{aligned}}
\tag{5}
\]

The first tuple is scalar-valued, the second $R_1$-valued. There is no adjustable third-order equation correction, because $d_i-9<0$ for every equation. Once (5) holds, the source's $T_R^2(-m)=0$ for $m\ge12$ removes every later obstruction. The exact polynomial family

\[
\boxed{\mathcal R=P[t]/(F_i+t u_i+t^2v_i)_i}
\tag{6}
\]

is flat over $\mathbf C[t]$. For $\xi\ne0$, the source's intrinsic extension theorem gives the already specified canonical Gorenstein Fano extension with normal polarization $3H$ and $27V\le V_4$.

Neither vanishing of the primary obstruction nor the two tuples in (5) is automatic. This result replaces the unspecified full tertiary obstruction by a concrete finite test with only constant and linear output.

## Source input

The proof uses the following established source statements, at commit `8fd695b4692cba500887221f9a827c61d0c0cb93`.

1. [The weighted Francia strand](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-francia-top-resolution-strand.md) gives the equation/syzygy bounds above, $T_R^2(-m)=0$ for $m\ge12$, and the actual regular parameter sequence of weights $(1,1,2,2)$.
2. [The universal tangent cutoff](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/weighted-quartic-negative-tangent-cutoff.md) gives $T_R^1(-m)=0$ for every $m\ge4$.
3. [The quintic-weight kernel note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/quintic-weight-linear-integration-kernel.md) supplies exact representatives of the weight-eleven/twelve syzygies, their multiplication identities, regular-parameter reduction of $N$, radical localization, and the moving-pencil intersection lemma.
4. [The intrinsic extension theorem](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/nef-big-negative-weight-extension-integration.md) applies to a nonzero integrated cone tangent of weight $-3$ in this actual source class.

The proof below spells out the new use of these statements, including why actual full-ring values, rather than arbitrary Artin classes, vanish.

## Eliminate the weight-eleven tail

Since no equation has degree nine or higher, there is no relation-module coboundary of degree $-9$. The standard source cotangent presentation gives

\[
T_R^2(-9)=\operatorname{Hom}_R(N,R)_{-9}.
\tag{7}
\]

Suppose $h$ has zero values on the chosen $S_9$ and $S_{10}$. It is zero by degree on every smaller syzygy, so it vanishes on the entire submodule generated through weight ten.

For general actual parameters, set

\[
Q=R/(s_1,s_2,\theta_1,\theta_2),\qquad
\deg s_i=1,\quad\deg\theta_i=2.
\tag{8}
\]

The source identifies $N_Q=N\otimes_RQ$ after adding the parameter equations and passing modulo the equation Koszul syzygies. Thus $h$ reduces to an actual $h_Q:N_Q\to Q$, still zero through weight ten. No injectivity from a full obstruction group into a single Artin obstruction group is asserted.

The algebra $Q$ is Gorenstein with socle $Q_6=\mathbf C\sigma$. Write $z$ for a primitive cubic lift and $w_i$ for primitive quartic lifts. Its exact equations

\[
F_{ik}=w_iw_k,\qquad G_{zk}=zw_k
\tag{9}
\]

have weights eight and seven. The exact syzygies

\[
T_{z,i;k}=z[F_{ik}]-w_i[G_{zk}]
\tag{10}
\]

span the weight-eleven minimal syzygies modulo lower syzygies. Fix $u\in Q_2$. Choose $a,b\in Q_3$ with $zb=0$ and $ab=\sigma$, possible by the actual perfect pairing and $\dim Q_3\ge2$. Write $uw_k=\lambda ab$. Put

\[
R_{u,k}=uw_k-\lambda ab,
\quad H_{b,i}=bw_i,
\quad L_{z,b}=zb.
\tag{11}
\]

The source's exact syzygy identity is

\[
uT_{z,i;k}=zU_{u;i,k}-w_iV_{u;z,k}+\lambda aA_{z;i;b},
\tag{12}
\]

where

\[
\begin{aligned}
U_{u;i,k}&=u[F_{ik}]-w_i[R_{u,k}]-\lambda a[H_{b,i}],&&\deg U=10,\\
V_{u;z,k}&=u[G_{zk}]-z[R_{u,k}]-\lambda a[L_{z,b}],&&\deg V=9,\\
A_{z;i;b}&=z[H_{b,i}]-w_i[L_{z,b}],&&\deg A=10.
\end{aligned}
\tag{13}
\]

Every value on the right of (12) is zero. Therefore

\[
h_Q(T_{z,i;k})\in(\operatorname{ann}_Q Q_2)_2.
\tag{14}
\]

In the source's weight-minus-ten detector, this same identity produced an annihilated *linear* value. Here the value is quadratic, so linear-annihilator vanishing is insufficient. The actual radical localization resolves this difference.

Fix $s_1,s_2$, hence the full canonical divisor $D=C+Z$ and its integral moving component $C$. Let

\[
W_C=\operatorname{im}\bigl[H^0(D,2K|_D)\to H^0(C,2K|_C)\bigr].
\tag{15}
\]

For every fixed original weight-eleven syzygy, its value $q\in R_2$ reduces into the radical (14) for every general quadratic pencil. The source's radical localization gives

\[
q|_C\in\langle\theta_1|_C,\theta_2|_C\rangle.
\tag{16}
\]

The image pencil varies through a dense open set of two-dimensional subspaces of $W_C$, with $\dim W_C>2$. Their intersection is zero; hence $q|_C=0$. The moving curves from general linear pairs cover a dense open of the source, so the fixed section $q$ is zero. Thus every weight-eleven value of $h$ vanishes in the full ring.

## Eliminate the weight-twelve tail

The exact top syzygies

\[
S_{i,j;k}=w_i[F_{jk}]-w_j[F_{ik}]
\tag{17}
\]

span weight twelve modulo lower syzygies. Their values under $h_Q$ now have degree three. The source multiplication identity $Q_5=Q_2Q_3$ writes

\[
xw_k=\sum_\alpha u_\alpha z_\alpha
\qquad(x\in Q_1, u_\alpha\in Q_2, z_\alpha\in Q_3).
\tag{18}
\]

Using

\[
R_{x,k}=xw_k-\sum_\alpha u_\alpha z_\alpha,\qquad
B_{x;i,k}=x[F_{ik}]-w_i[R_{x,k}]-\sum_\alpha u_\alpha[z_\alpha w_i],
\tag{19}
\]

the exact identity is

\[
xS_{i,j;k}=w_iB_{x;j,k}-w_jB_{x;i,k}
+\sum_\alpha u_\alpha\bigl(w_i[z_\alpha w_j]-w_j[z_\alpha w_i]\bigr).
\tag{20}
\]

The $B$ syzygies have weight nine; the parenthesized syzygies have weight eleven. They all have zero value. Consequently

\[
Q_1 h_Q(S_{i,j;k})=0.
\tag{21}
\]

Fix an original weight-twelve syzygy and its actual value $q\in R_3$. For fixed linear parameters choose $x\in R_1$ with $x|_C\ne0$, which the moving canonical system permits. Relation (21), for every general quadratic pencil, implies

\[
(xq)|_C\in\theta_1|_C W_C+\theta_2|_C W_C.
\tag{22}
\]

The source's moving-pencil intersection lemma states, in exactly this actual range,

\[
\bigcap_{P'\subset W_C\text{ general free pencil}}P'W_C=0.
\tag{23}
\]

Its hypotheses are a free birational series on integral $C$ with dimension $s\ge3$ and degree $d>s-1$; here the source verifies $d-(s-1)\ge2V/5-12>0$. Thus (22) forces $xq|_C=0$. Integrality of $C$ and $x|_C\ne0$ imply $q|_C=0$. Varying the linear pair gives $q=0$ on the source. All syzygy generator values now vanish, proving (2).

This argument does not set an arbitrary Artin cubic annihilator to zero. It uses one fixed full-ring section across varying pencils and varying actual moving curves. That distinction is necessary: the annihilator in a single Artin quotient can be nonzero.

## A finite primary solve

Here is a concrete presentation of the second-order problem which uses the preceding tangent cutoff. Define the finite coefficient space

\[
A_6=\bigoplus_{j=6}^{12}\operatorname{Hom}_{\mathbf C}(S_j,R_{j-6}).
\tag{24}
\]

Evaluation of the actual first-syzygy differential defines

\[
\Delta_6:C_6\longrightarrow A_6,\qquad
(v_i)_i\longmapsto\left(\sum_i a_i v_i\right)_\sigma.
\tag{25}
\]

Its kernel is the degree-minus-six conormal space. There is no ambient derivation of degree $-6$, since all variable weights are at most four. Therefore the actual $T_R^1(-6)=0$ gives

\[
\boxed{\Delta_6\text{ is injective}.}
\tag{26}
\]

For $\xi\in K$ and the chosen first equation values $u_i$, choose the first decompositions in (4). The primary representative has the raw values

\[
h_2(\sigma)=-\sum_i b_i u_i\pmod I.
\tag{27}
\]

The primary obstruction vanishes precisely when

\[
\boxed{h_2\in\operatorname{im}\Delta_6,\qquad
v=-\Delta_6^{-1}(h_2).}
\tag{28}
\]

The sign in (28) matches $F+t u+t^2v$. The vector $h_2$ is already a compatible actual obstruction representative; (28) is not imposing compatibility on arbitrary elements of $A_6$. Formula (26) makes $v$ forced rather than an independent parameter available for killing the next obstruction.

The same elementary constant calculation as in the source's [cubic primary note](https://github.com/TheorySwampland/calabi-yau-threefold/blob/8fd695b4692cba500887221f9a827c61d0c0cb93/research/calabi-yau-threefold-hodge-bounds/work/cubic-primary-obstruction-constant-vanishing.md) remains valid with quartic generators and equations through degree eight: on a weight-six syzygy its first error lies in $I_3$, so only equations of degree at most three occur in its decomposition and $h_2$ is zero there. Higher equations contribute neither to that decomposition nor to a weight-six constant coboundary. This does not annihilate the remaining primary components.

## The third-order formula

Suppose (28) holds, and choose polynomial lifts of the forced $v$. The second decompositions in (4) then exist. The partially corrected syzygy has coefficients $a_i-tb_i-t^2c_i$; multiplication by the deformed equation vector gives at order three

\[
h_3(\sigma)=-\sum_i b_i v_i-\sum_i c_i u_i\pmod I.
\tag{29}
\]

Its class belongs to $T_R^2(-9)$. Since equation weights are at most eight, there are no relation-module coboundaries of this degree and no third equation correction. The complete group is detected by (2).

For $j=9$, the coefficient degrees in (4) are

\[
\deg b_i=6-d_i,\qquad \deg c_i=3-d_i.
\tag{30}
\]

The $c_i u_i$ terms vanish because $u_i=0$ for $d_i\le3$. The only surviving $b_i v_i$ terms have $d_i=6$, giving the first line of (5). Equivalently, if

\[
B_9(\sigma)=\left[\sum_i a_i u_i\right]\in E_6,
\tag{31}
\]

then $\tau_9=-v_6\circ B_9$ in this gauge.

For $j=10$, the degree bounds are

\[
\deg b_i=7-d_i,\qquad \deg c_i=4-d_i.
\tag{32}
\]

Only sextic and septic second corrections survive in the first sum in (29), while only quartic first values survive in its second sum. This gives the second line of (5). The term $c_i$ on a quartic equation is a scalar; it is the corresponding primitive quartic coefficient of the second error in (4). The forced octic correction can enter these scalar coefficients through that second error, even though it does not occur directly as a separate $b_i v_i$ term in (5).

Together, (2) and (29) prove that (5) is equivalent to the entire third obstruction vanishing. The intermediate decompositions and gauges need not be canonical; the vanishing criterion is. There is no ambiguity from choosing a different second lift in the fixed gauge, by (26).

## Polynomiality, flatness and a legitimate dimension test

Choose a linear section from the finite-dimensional vector space $K$ into actual conormal representatives, and fixed linear polynomial lifts and decompositions of homogeneous ideal elements. Then $u$ and $b$ are linear in the tangent coordinates, while $h_2$ is quadratic. Extend the inverse of the injective map $\Delta_6$ linearly from its image to all of $A_6$. This defines a quadratic vector $v$ on all of $K$, which is the genuine forced correction on the primary-zero locus. Off that locus it has no deformation-theoretic meaning.

After the primary equations are imposed, the second errors lie in $I$ and their decompositions $c$ can be chosen by fixed linear sections. Extending the relevant linear projections off the primary-zero locus makes (5) cubic polynomials in the original tangent coordinates. This constructs the finite polynomial test without treating $v$ as a freely adjustable second-order variable.

When this test succeeds, the intrinsic obstruction sequence extends the deformation to every order: the first remaining order is four and its weight is $-12$, where the source's obstruction vanishing applies. Positive grading prevents any equation term of order three or higher, since $d_i\le8<9$. Thus, in the fixed polynomial presentation, the complete formal family has the equations in (6). Its $t$-adic completion is flat.

The grading now gives ordinary flatness of (6). A homogeneous element annihilated by $t$ would remain nonzero in the completion, because the grading is nonnegative and $\deg t=3$; this contradicts completed flatness. Hence $t$ is a nonzerodivisor. Any polynomial in $t$ with nonzero constant term is also a nonzerodivisor by taking the lowest nonzero homogeneous component of a putative annihilated element. It follows that the algebra is torsion-free, hence flat, over the principal ideal domain $\mathbf C[t]$.

For completeness, let $p$ be the dimension of the span of the actual primary values $[h_2(\xi)]$ in $A_6/\operatorname{im}\Delta_6$. Let $q$ be the dimension of the image of the injection (2), so $q=\dim T_R^2(-9)$ and

\[
q\le\dim S_9+r\dim S_{10}.
\tag{33}
\]

There are at most $p$ primary quadratic equations. On their zero locus, the cubic tuple lies in the fixed $q$-dimensional image in (2). Choose a linear projection onto that image to obtain $q$ cubic equations on all of $K$; imposing them together with the primary equations gives exactly the required zeros. Therefore

\[
\boxed{\dim K>p+q\ \Longrightarrow\ \text{a nonzero integrated cubic class}.}
\tag{34}
\]

This is a conditional criterion with actual finite matrices and actual obstruction maps. No source bound for $p$, $q$, or a positive lower bound for $\dim K$ is supplied here. Its substantive new input is the proof that $q$ is measured entirely by the constant/linear detector (2), and the explicit formula (5) for every remaining component.

## Remaining obstruction

The unresolved problem in this branch is now precise: determine whether an actual nonzero compatible quartic tuple in the previous detector satisfies the primary linear-completion test (28) and the two cubic tuples (5). The higher syzygy values cannot contribute an additional independent obstruction once those tuples vanish.

The special finite-base theorem eliminating the entire degree-minus-six constant kernel is not available for the full weighted fixed-curve/Francia class. Nor does the source's higher tangent vanishing imply that the forced second correction is zero. Those two possible shortcuts were not used. The result controls the full tertiary obstruction while leaving the primary problem and nonzero tangent production open.

# 本批成果：实际 Pfaffian 复形与首个统一缺口

日期：2026-10-28。**完整二阶 compound 单射尚未证明；$N=3q+3$ 的第一壁和原始完整 RC 命题均仍开放。** 本批得到以下四项一般性进展，所有范围均针对各自明确的实际对象。没有新增完整 RC 参数区间。

统一记号为 $q=2h+1=2r-1$、$\dim U=q$、$\dim E=q+1=2r$、$Z=E\otimes\mathbb C^2$、$W=Z\oplus\mathbb Cz$。实际 body 三空间是 $L=\langle B_+,B_0,B_-\rangle$；$\Omega$ 是同一组三个 alternating matrices 组成的 ternary net，$A=\Lambda^2U$。

## 1. 真正剩余的 conic common-Pfaffian 分支得到一个完整排除

对所有奇数 $q\ge9$，存在非空 actual-net open，使对 body conic 上每个系数点 $t$，

$$
\ker(\Lambda^2\Omega)\cap
\left((P(t)\wedge U)\otimes
[V_{\operatorname{Sp}(E)}(2^{r-2})\otimes S_1]\right)=0.
$$

这是 first-interior scalar body channel $(a,b)=(r-2,0)$ 上的完整 common-vector 源排除，包含系数秩二及更大的源，不需要先固定可能依赖于 $\Omega$ 的辅助 pencil。

其证明将实际目标商 $S_3/\mathcal H_3$ 精确实现为
$\Delta=\partial_y^2-4\partial_x\partial_z$，再把同一 net 的 raw 方程约束到

$$
\dim(L_0+RL_0+R^2L_0)=6.
$$

这里 $R$ 是相对于实际非退化 skew block 的 self-adjoint 矩阵，$L_0$ 来自其真实列。固定 $t$ 时，失败集余维至少二；沿一维 conic 取 incidence 后仍为 proper locus。完整退化层，包括 minimal polynomial 至多二的矩阵，均计入。

同时完整确定 tangent-pair 的中间度 radical。若 $V_a$ 是 degree-$2a$ 的实际 primitive $V(2^a)$ 副本，则

$$
\operatorname{Ann}(B_+,B_0)_{2r}
=\bigoplus_{a=0}^{r}B_+^{r-a}V_a,
$$

$$
\operatorname{Ann}(B_+,B_0)_{2r}
\cap(B_+,B_0)\Lambda^{2r-2}Z
=\bigoplus_{a=0}^{r-1}B_+^{r-a}V_a.
$$

这精确解释了为什么 nonisotropic 分支的零交论证不能直接延伸到 conic。上述 radical 的存在并不证明 actual raw source 存在；本批进一步排除了其中 first-interior 通道的实际来源。

完整证明：[rank-two-geometry.md](../work/rank-two-geometry.md)。

## 2. 在两个完整体型之和上，闭合全部系数秩的实际 eta 单射

令 $B_{\rm low}$ 为 $\Lambda^{q-1}Z$ 中 invariant 与
$V_{(2)}=\operatorname{Sym}^2E$ 两个完整 isotypic components 之和，包含其全部 multiplicities。对每个奇数 $q\ge171$，generic actual pair $(\Omega,\eta)$ 满足

$$
X_\Omega\cap(A\otimes B_{\rm low})\cap\ker(\eta\wedge-)=0,
\qquad
X_\Omega=\ker(\Lambda^2\Omega).
$$

这允许两类之间任意混合，涵盖所有原始 coefficient-flattening ranks，特别是当前真正剩余的 rank 至少二层。它不允许把与其它体型混合的源投影后直接作同样结论，因为 $\eta$ 不保持体型。

关键的新工具是在每个 scalar body type 上的径向检测。其实际 multiplicity kernel $K_{j,\Omega}$ 满足

$$
K_{j,\Omega}\cap(A\otimes\rho S_{s-3})=0,
\qquad s=r-j.
$$

对实 net，以 $X=\rho Y$ 和合法测试 $T_\Omega\overline Y$，完整 Frobenius 配对给出
$\int_{\mathbb S^2}\|T_\Omega Y\|^2=0$；实际 scalar Pfaffian kernel 的最低次数再排除 $Y$。代数开放性将此结论转移到 general complex nets。这里没有假定整个 compound 配对正定。

因此一个只作用在 body factor 的 harmonic projection 在实际核上单射。它给出原始 rank-$t$ 源的 projective 维数界

$$
t(a+b'-t)-1,
\quad a=\binom q2,
\quad b'=q+\frac{(q+1)(q+2)(q-2)}2.
$$

原始系数空间的 eta rank 仍使用完整 spectator 公式；本批得到其便于比较的线性下界

$$
R(S)=\dim(S\wedge\Lambda^4W)
\ge t\,\frac{(q+3)(q+2)(q+1)(q+6)}{360}.
$$

对 $q\ge170$，此每秩预算严格超过 $a+b'$，所以全部 rank strata 的 incidence 同时闭合。$171$ 是奇数范围的充分阈值，未声称最优。

结合已完成的 cubic-primitive theorem，完整保留
$(\Lambda^2\Omega)x=\eta\gamma$ 中的 $\gamma\in A^*\otimes\Lambda^3W$，得到实际 cohomology 结论

$$
\Lambda^2\Omega:
A\otimes(B_{\rm low}\cap\ker\eta)
\hookrightarrow A^*\otimes H_\eta^{q+3}(W).
$$

源 degree $q-1<q$ 没有 incoming eta boundary；目标的完整 incoming image 已由 cubic primitive theorem 处理。

完整证明及同一实际 cokernel 上的 Cartan 方阵整理：[body-and-incidence.md](../work/body-and-incidence.md)。

## 3. 完整 corrected differential 与第一壁之间的严格桥接

对同一实际矩阵引入

$$
C_\lambda=\eta+\lambda\Psi(\beta),\qquad
\Psi(\beta)=e^B\omega_U.
$$

仅在 $\lambda\ne0$ 时取消 volume pair，得到完整模型
$d_\eta+\lambda N_\beta$。经实际 eta contraction 后，第一壁的整个 strand 恰为

$$
\bigoplus_{k=1}^{h}\Lambda^kU\otimes H_\eta^{q+1-k}
\xrightarrow{\ \delta(\lambda)\ }
\bigoplus_{\ell=h}^{q-1}\Lambda^\ell U\otimes H_\eta^{2q+1-\ell},
$$

$$
\delta(\lambda)=\sum_{m\ge1}(-1)^{m-1}\lambda^m
\pi N_\beta(sN_\beta)^{m-1}\iota.
$$

这里允许不截断的 formal series；它来自有限矩阵求逆，是零点正则的有理矩阵。全部 eta primitive repairs 都在式中，目标 $U$-degree $h$ 的额外行也被保留。

**条件定理：** 若同一实际 $(\eta,\beta)$ 的全部 $k=1,\ldots,h$ 反对角 compound 在相应 $H_\eta$ 上同时单射，则反三角首项单射，故完整 $\delta(\lambda)$ 对 generic 非零 $\lambda$ 单射。这给出第一壁核等式，并通过有限复形的开放性推广到 full generic $C$。

所以全部 compound 条件一旦成立，后续高修正不必逐项为零。只闭合 $k=2$ 仍然不够：其后的精确剩余是保留低阶 image 的 Schur map
$D-CA^{-1}B$，源仍含 $k=3,\ldots,h$。

另有无条件的家族内必要性结论：对奇数 $q\ge5$ 及任意 $\lambda\ne0$，

$$
\{x\in\Lambda^2U\otimes\Lambda^{q-1}W:
\eta x=0,\ (\Lambda^2\beta)x=0\}
\hookrightarrow H_{C_\lambda}^{q+1}.
$$

degree-two 输入在完整 $N_\beta$ 中只有二阶反对角项，且全部 reduced incoming degree-one image 不含 $U$-degree two，故这些 literal cycles 无法被其它高项消去。该结论本身不产生非零核，更不构成 generic RC 反例。

完整证明：[transfer-and-filtration.md](../work/transfer-and-filtration.md)。

## 4. 高阶 primitive 检测的统一 binomial 改进

令 $P_s=\partial^sV(2^r)$ 为真实共同 socle 的 contraction space，$D_r=\dim V(2^r)$。本批证明，对所有非零 $\gamma\in\Lambda^{s+2}W$、$1\le s\le r-2$，

$$
\operatorname{rank}(\gamma:P_s\to\Lambda^{2r+2}W)
\ge\frac{rD_r}{2(2r+1)\binom{2r+s}{s}}.
$$

相较已有 $(2r+1)^s$ 损失，此处通过 a-half 的多重 Euler 重构和 Vandermonde 求和，保留 occupation inverse 后得到更小的 binomial 损失。

它给出精确的充分 incidence 判据，并推出：

- 对每个奇数 $q\ge19$，第三 compound 的完整四形式 target primitive 被 generic full eta 排除。
- 对每个奇数 $q\ge8191$，一个共同 eta open 同时排除所有
  $2\le k\le\lfloor(q+1)/4\rfloor+1$ 的 target primitives，且对固定 body 三空间内的所有 actual matrices 同时有效。

第二个显式阈值为便于证明的保守界，不主张最优。上述结论只去掉 target primitives，仍保留每个 raw kernel 与 eta-cycles 的交。已有二阶 cubic primitive 的较强范围 $q\ge9$ 继续采用。

完整证明：[binomial-primitive-detector.md](../work/binomial-primitive-detector.md)。

## 5. 第一壁与完整 RC 的剩余

当前首先缺少的是完整 actual second-compound 源中其它体型、跨体型混合、nonisotropic common-Pfaffian pencils，以及含 nondecomposable 辅助 bivector 的 pencils 的统一控制。现有两个排除定理没有给出所有 $\Sigma_{t,r}(\Omega)$ 的充分维数界。

二阶整体闭合后，仍须证明同一实际矩阵上的更高 compounds，或直接处理完整 Schur residual。第一壁尚未完成，因而没有将工作冒进到声称更大 $N$ 的归纳已经闭合。

本批对关键计算作了定点核对：实际 Laplacian 三式、Krylov incidence 的全部退化层、径向 Frobenius 测试的次数、原始 coefficient rank 的维数界、spectator 第三与第四影、完整微分的 incoming image，以及 binomial 界的严格标量余量。没有有限物理实例验秩。来源与既有结果的边界见 [source-audit.md](../source-audit.md)，续研入口见 [HANDOFF.md](../work/HANDOFF.md)。

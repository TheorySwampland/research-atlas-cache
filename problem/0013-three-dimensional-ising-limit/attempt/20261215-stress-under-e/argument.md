# 从磁极限到固定模板的短证

记号沿用[主定理和读数 (C)](ATTEMPT.md)。旧稿的应力构造与格点估计仍取其各自前提。这里仅核对接合处。

## 原格读数

**先换磁单位。** 记 $G(x)=\mathbb E_\nu[s_0s_x]$。由 [Ising I 的轴向比较 (8)][mms]，$q_k$ 随 $k$ 非增，且 $q_{\|x\|_1}\le G(x)\le q_{\|x\|_\infty}$。新版 E 的混合矩收敛和分离二点给出

$$
Z_R^2 q_{\lfloor tR\rfloor}\ \longrightarrow\ t^{-2\Delta}
\qquad(t>0).
\tag{1}
$$

固定 $0<\epsilon<t/6$。取两枚非负、积分一、支撑在 $\ell^1$ 半径 $\epsilon$ 内的光滑磁窗，第一枚中心在零。第二枚移到 $(t-3\epsilon)e_1$ 时，任意跨窗格点对的 $\ell^1$ 距离至多 $\lfloor tR\rfloor$，故双窗期望给 (1) 左端的上界，除以两窗的格点 Riemann 和即可。第二枚移到 $(t+3\epsilon)e_1$ 时，$\ell^\infty$ 距离大于 $\lfloor tR\rfloor$，给下界。先送 $R\to\infty$ 再送 $\epsilon\downarrow0$，两界相合。由单调性在紧正 $t$ 区间上一致。

于是 $Z_R g_R\to1$，其中 $g_R=\sqrt{q_{\lfloor R\rfloor}}$。[v5 的磁单位][unit-v5]可以沿原序列使用。取 $R=n,t=1,2$ 相除即得 $q_n/q_{2n}\to2^{2\Delta}$ 及 $\Delta_n\to\Delta$。将一枚非负单位窗沿空间方向平移到无穷远，与另一枚同类窗的二点因场中心化和 [OS 聚类][cluster]趋零，代入单位幂核即知 $\Delta>0$。这比 $\Delta>1/2$ 所需的输入少。这里没有消除可能的慢变振幅。任意方向的点核或带外部测试的极限仍需另证。

**再消同一个剪切因子。** 写 $H_*=\operatorname{diag}(1,-1,0)$，$W=H_*:T$。只要求某个最终非零的 $L_n$ 使 $n^3 J/L_n\leadsto-W$ 在 (C) 指定的 $JJ$ 和 $Jss$ 两个分离构形成立，磁点各乘 $Z_n$。可用 [v5 定理 4(a)][shear] 和[原稿的分离配对][cal]，包括[点磁端的控制][sharp]。不能用仅有单次光滑窗的弱收敛替代。

由 [v5 (14)–(15)][norm]，$I_{e_3}H_*I_{e_3}=H_*$ 且 $H_*:H_*=2$。在 $z=0$，$x=e_1$，$y=-e_1$ 上，$\widehat V=e_1$，$H_*:(e_1e_1^\top-\mathbf1/3)=1$，三点除以磁二点留下 $2^3$。因此

$$
\frac{n^6 A_n}{L_n^2}\longrightarrow 2C_T,\qquad
\frac{n^3 M_n}{L_n q_{2n}}
 \longrightarrow-\frac{\langle W(0)\sigma(e_1)\sigma(-e_1)\rangle}
                        {\langle\sigma(e_1)\sigma(-e_1)\rangle}
 =\frac{3\Delta}{\pi}.
\tag{2}
$$

因为 $\Delta>0$、$C_T>0$，所以 $A_n>0$ 和 $M_n\ne0$ 对充分大 $n$ 成立。取第一式除以第二式平方，再乘 $9\Delta_n^2/(2\pi^2)$，正是 (C)。无需分别拟合振幅、符号或极限速率。$M_n$ 使用普通四自旋期望，勿逐项扣去跨端的 Wick 配对。

作为数值核对，[Chang 等表 1](https://arxiv.org/pdf/2411.15300#page=4)给出自举估计 $\Delta\simeq0.518148806$、$C_T/C_T^{\rm free}\simeq0.946538675$，按[同文 (2.4)–(2.8)](https://arxiv.org/pdf/2411.15300#page=8) 的 $C_T^{\rm free}=3/(32\pi^2)$，预期 $|M_n|/(q_{2n}\sqrt{A_n})\to 3.68983$ 左右。这只作对照，未测量原格数据。用自由标量单位写 (C) 即 $C_T/C_T^{\rm free}=48\lim_n\Delta_n^2 q_{2n}^2 A_n/M_n^2$。

## 从剪切到一般位移

1. 沿用 [v5 定理 1 的无附加改进位移构造][local]及其[全磁阶 Ward 式 (1.11)][ward]，先取增益 $w=0$ 得 $T^{(0)}$。其对称性、局部性和分离乘积另用[定理 2(b)][shell]。这里无需 E。
2. 令 $\mathcal C(\rho,G)=\sum_i\langle\sigma(\rho f_i)\prod_{j\ne i}\sigma(f_j)\rangle$。在每个观测中心 $z$，伸缩律使 $(1+t)^\Delta\sigma(z+(1+t)(\,\cdot-z))$ 保持同律。叠加固定噪声后纯伸缩响应逐单元为零。由 [v5 (3)、(11)][trace]，对 $H^\circ=H-\mathbf1\,\operatorname{tr}H/3$，

    $$
    \langle T^{(0)}(\rho\mathbf1)G\rangle=-\Delta\mathcal C(\rho,G),\qquad
    \langle T^{(\Delta)}(H)G\rangle
       =\langle T^{(0)}(H^\circ)G\rangle .
    \tag{3}
    $$

    这是该构造的局部结论。任意守恒张量上的全局伸缩荷不足以推出 (3)。
3. 原格恒有 $B:H=B:H^\circ$。[固定模板 (1)、(8)][unit]和[混合极限 (1)][mixed]只需应用到 $H^\circ$，便由 (3) 得主定理的任意 $H$ 公式。令 $H=e(v)$ 即得 (W)，**不要求** $\operatorname{div}v=0$。这里没有把无散度情形的格点幂余量推广到一般速度。$v$ 在 $0$ 附近等于 $e_1$、在 $e_1$ 附近为零时，[负外通量 (1.12)][ward] 为 $-K'(1)=2\Delta$。
4. [两类剪切分离极限][pair]识别同一 $B$ 的普通二点。任意有限组互离插入要用[互离小盒外预测及乘积界][cal]，分别把各槽条件到自己的边界，再用共同收敛及一致可积性。初级性可走 [v5 定理 8][primary] 或下述磁对短证。转动和反演给 (T)，局部伸缩的环带积分给 $\Delta=-4\pi(2/3)c_{\sigma\sigma T}$。联合反射正性给 $C_T\ge0$，若取零，反射 Cauchy–Schwarz 使分离的 $T\sigma\sigma$ 在可用平面隔开的构形消失，违反上述非零系数。有限性用 [v5 (5)][shell]。

**模板之内的唯一性。** 若另一对常数也满足同一目标，分离 $T_{11}-T_{22}$ 与 $T_{12}$ 分别乘上两个常数比。将轴上磁对转 $45^\circ$，$T_{11}-T_{22}$ 变为 $\pm2T_{12}$，非零三点迫使两个比相同。平移荷固定公比为一。这只固定上述两参数模板。[更大类的刚性][rigid]另有前提。

## 原平移约定

令 $m_x=\tanh(\beta_c\sum_{y\sim x}s_y)$，$V_x=m_x(s_x-m_x)/(1-m_x^2)$。原格可选

$$
B^{(w)}(x)=B(x)+\frac{w-\Delta}{3}\mathbf1\,V_x .
\tag{4}
$$

$w=\Delta$ 保留纯二次模板，$w=0$ 则实现 [v5 (2)][local] 的纯平移约定。$V_x$ 有界、只读一圈，一般不是二次式。由[单站公式 (2.2)][site]，给定其余自旋后 $V_x$ 的均值为零，$s_xV_x$ 的均值为 $m_x$。故插入 $V_x$ 对分离乘积严格无影响。

在 $G_R$ 中按格点 $x$ 出现次数展开。出现零次的项为零。恰一次的项与 $\sum_i\mathbb E_\nu[X_R(\rho f_i)\prod_{j\ne i}X_R(f_j)]$ 中仅第 $i$ 腿取 $x$ 的项相同。记 $b_R=Z_R R^{-3}$，由磁矩界，出现至少两次的两边余项合计为 $O(R^3 b_R^2)=o(1)$，例如 [v5 (1)][local] 与 (1) 即够。故 $\sum_x\rho(x/R)\mathbb E_\nu[V_xG_R]\to\mathcal C(\rho,G)$。由 (3) 得 (4) 的符号。此处只复用[单站接触系数][contact]，免去一般非固定极限上的迹外壳与普通自配对校正。

## 题面对照

* [锁定原 E][old]（`3cb1ac6f`）为 $\exists\nu,\mu,\Delta$，使 `IsQFTTangent ν μ ∧ IsConformalField μ Δ`。[原定义][olddef]要求某一正单位、某一趋零列的弱收敛与全部混合矩、中心化、OS 矩及一个正反射配对，另有伸缩联合律和同一维数的光滑分离共形核。没有全格距、单位二点、跨单位分类、同一场的非高斯见证或显式 Wightman 族。当前 [`exists_conformal_qft_limit`][short] 保留存在子列的量词，现用的 [`IsSubsequentialQFTLimit`][qft] 已显式要求 Wightman 重建。
* [新版 E][new] 对每个 $\nu$ 同时给出 $z,\mu,\mathcal W,\Delta$，在强 Schwartz 对偶上[全正格距依律及所有混合矩收敛][limit]。同一[非零中心化场][ng]有 OS II 矩、非零 Wightman 重建、非高斯边际、每组非负非零测试的严格负四阶累积量和非零截断 Wightman 四点。[规范化与分类][class]要求单位分离二点和原有共形律。对同一 $\nu$ 的任意正单位 $w$、任意趋零列 $a_j$ 的非零弱极限，沿原列 $w(a_j)/z(a_j)\to c>0$，其场律为唯一的 $c\sigma$ 的律，伸缩维数只能是 $\Delta$，有重建且任意重建在 $k$ 阶为 $c^k\mathcal W_k$。
* 主张唯一的是归一化的磁场律、维数、重建族。格距乘子可再乘 $1+o(1)$。与 [Atlas #13](../../problem.md) 的纯幂单位及 $1/2<\Delta<1$ 分开。[纯幂和严格下界][other]另列。两版都未给应力、壳的条件独立、点磁端收敛或自旋二谱。新版题面核对的是 2026-12-15 的本地工作树，`Challenge.lean` 的 SHA-256 前缀为 `78cfabe7c3141e93`。声明为 `sorry`，[状态][status]为 `Partial upstream`。

## 依赖边界

| 所用结论 | 额外工作与原文位置 | E 的作用 |
| --- | --- | --- |
| 平移荷和局部插入 | [v5 定理 1、2][local]。严格磁幂、混合、碰撞与局域加噪变形、屏蔽、外观测估计。分离乘积另需极限壳分隔和磁多项式稠密性。原格 Markov 性未必传至弱极限 | 无需 E，可先做单条欧氏磁极限 |
| 剪切的分离识别 | [定理 4(a)][shear]、[单位方格 (2)–(3)][face]。强条件核，磁点控制，双镜扇区的主项、非零重叠与余项。普通弱收敛不提供这些算子估计 | E 给出共同磁极限，不固定剪切强度 |
| 固定一圈与重叠 | [定理 4(b)][shear]、[矩阵窗 (4)–(9)][unit2]、[v5 (5.2)][near]。两类仿射比较和可和余项，单近腿的奇磁投影与近场一致估计。仅定性 $L_n\to\ell_D$ 不替代混合引理 | 这些可先在原候选前提下做。伸缩律给 (3)，全格距给共同结论 |
| 初级性与系数 | [v5 定理 8][primary] 的径向重建、离散谱及磁偶空间反演奇扇区能量严格高于二。也可在已经使用磁对投影时走下段 | 只给磁场的共形律。原 E 的见证换成单位二点后，配合本行额外条件即可做该条极限的场论部分 |
| 只求 (C) | (1)、(2) 所列轴向比较与分离输入 | 不用跨单位分类、非高斯四点符号、Wightman 唯一性或证明 E 的中间估计 |

以上是充分路线。[旧证据表][evidence]的八项均有条件。严格幂的近期短证见[另一尝试 (1)][power]，本端未重做。定理 3 的大类刚性、5 的长尾修正、6(c,d) 和 7 的逆推与平面判据均不必进入主链。

## 已有磁对投影时的初级性短证

这是本次补充的条件推导。若已用[正交磁对的剪切首项 (1)–(2)][proj]，初级性这一步可省去单独的径向谱假设。它不能反过来证明该投影。为避免循环，采用不先假定初级性的[双镜估计路线][mirror]，或直接把下式当作投影输入。

令 $P_r(u)=(2r)^{2\Delta}\sigma(ru)\sigma(-ru)$。对正交单位向量 $u,v$，记 $H=uu^\top-vv^\top$。假定与固定外磁窗配对时 $P_r(u)-P_r(v)=a_r\,T(0):H+o(r^3)$，$|a_r|\asymp r^3$。另用 $\Delta>1/2$、已知的张量相似变换律、分离正则性和磁场的共形律。取外磁窗乘积 $G$，各支撑互不相交并远离零。令 $k_b(x)=2(b\cdot x)x-|x|^2 b$，$\mathcal K_b$ 为其对外磁插入逐腿求和的作用，单腿为 $k_b\cdot\nabla+2\Delta b\cdot x$，$\mathcal P_c$ 同理为平移导数。

在 $\pm ru$ 上，特殊共形增益相消，两点速度相同，等于 $r^2 k_b(u)$。分离磁核的特殊共形恒等式和平移恒等式相减给

$$
\langle P_r(u)\,\mathcal K_b G\rangle
   =r^2\langle (P_r(u)-1)\,\mathcal P_{k_b(u)}G\rangle
   =O_G(r^{2+2\Delta}).
$$

末步只需格点 GKS 和[选一腿的配对上界][wick]。对非负窗，中心化两磁点与外磁积的协方差非负。上界中两内点互配一项被扣去，其余项的两内点都配外点，在固定分离下有界。先用分离窗取场极限再缩内窗，乘 $(2r)^{2\Delta}$ 即得所需幂。平移导数移到外窗上，以固定非负光滑窗控制其绝对值。

对 $u,v$ 相减再除 $a_r$，因 $2\Delta>1$ 得 $\langle(T(0):H)\mathcal K_b G\rangle=0$。这些 $H$ 张成全部对称无迹矩阵。结合[相似变换律][scaling]，按 [v5 的避极点积分与壳延拓][extend] 即得维数三的初级变换和分离应力乘积的协变。此法不对展开余项求导。若仅走连续应力路线而没有磁对主项，则保留 v5 的径向证明。

[mms]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L514-L534
[cluster]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTInfra/Axiom/OsterwalderSchrader/ScalarField.lean#L74-L84
[sharp]: ../20261212-ising-trace-ward/fixed.md#L94-L105
[wick]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L133-L187
[unit-v5]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L228-L245
[local]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L247-L341
[ward]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L956-L997
[shell]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L324-L341
[site]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L1056-L1083
[scaling]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L1184-L1190
[rigid]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L343-L382
[shear]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L384-L443
[near]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L1821-L1858
[trace]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L2172-L2191
[primary]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L2388-L2507
[extend]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L2497-L2518
[norm]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v5/en/paper.tex#L2520-L2555
[unit]: ../20261212-ising-trace-ward/unit.md#L5-L17
[unit2]: ../20261212-ising-trace-ward/unit.md#L36-L96
[face]: ../20261212-ising-trace-ward/face.md#L22-L42
[cal]: ../20261212-ising-trace-ward/calibrate.md#L39-L51
[mixed]: ../20261212-ising-trace-ward/mixed.md#L5-L23
[pair]: ../20261212-ising-trace-ward/force.md#L5-L17
[contact]: ../20261212-ising-trace-ward/coefficient.md#L27-L48
[proj]: ../20261212-ising-trace-ward/shear.md#L5-L28
[mirror]: ../20261211-scale-rigidity/mirror/stress.md#L1-L22
[power]: ../20261215-unique-cft/work/direct-power.md#L1-L13
[evidence]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/paper/stress-evidence.md#L1-L27
[old]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/3cb1ac6f220125060ea5463d13f57245c1469758/lean/ConstructiveQFT/Model/Ising3D/ScalingLimit/Challenge.lean#L35-L39
[olddef]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/3cb1ac6f220125060ea5463d13f57245c1469758/lean/ConstructiveQFT/Model/Ising3D/ScalingLimit/Foundation/ContinuumField.lean#L131-L142
[new]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/86c37d4bbe2adeb91b4643b18e1caff113115bd5/QFTModel/Ising3D/QuantumFieldTheory/ScaleAndConformalCovariance/Challenge.lean#L19-L21
[short]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/86c37d4bbe2adeb91b4643b18e1caff113115bd5/QFTModel/Ising3D/QuantumFieldTheory/ScaleAndConformalCovariance/Challenge.lean#L56-L57
[other]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/86c37d4bbe2adeb91b4643b18e1caff113115bd5/QFTModel/Ising3D/QuantumFieldTheory/ScaleAndConformalCovariance/Challenge.lean#L40-L48
[qft]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/Definition.lean#L160-L182
[ng]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/Definition/NonGaussianField.lean#L18-L24
[class]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/Definition/MagnetizationLimit.lean#L20-L46
[limit]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/QFTModel/Ising3D/QuantumFieldTheory/Definition.lean#L76-L85
[status]: https://github.com/ACACIA0047/constructive-qft--comparator/blob/86c37d4bbe2adeb91b4643b18e1caff113115bd5/QFTModel/Ising3D/QuantumFieldTheory/ScaleAndConformalCovariance/STATUS.toml#L1-L12

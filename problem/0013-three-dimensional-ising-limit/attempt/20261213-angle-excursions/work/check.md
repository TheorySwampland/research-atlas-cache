# Carbon 两轮推导的核对

读的是 `1623f7b7` 所收[第一稿](../../20261213-scale-angle-rigidity/work/heat-angle-slope.md)、[第二稿](../../20261213-scale-angle-rigidity/work/dilation-spectral-concentration.md)和[结论表](../../20261213-scale-angle-rigidity/ATTEMPT.md)。下文保留原稿的上游假设，给出若干补证。最重要的量词差别是单条切线、放大后的一阶极限、整条轨道上的不变平均。

## A、B 与 C

[原题 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限) 要求沿全部正实格距收敛，含全部混合矩。对换过确定性正归一化的任意非零弱子列极限，还要求只差一个正常数。[已核的场极限定理](https://github.com/TheorySwampland/three-dimensional-ising--lean/blob/90bf29fe63ea8bdc8c07896cf9082d7ee2d4be45/research/positive-fourth-lean/output/PositiveFourth.lean#L14-L39)给出选定的同一整数倒数子列，含每个非零非负测试的严格负四阶累积量和一组分离四点。没有许诺任意二幂子列。

“反射正性、GKS 和 Lebowitz 就够做非高斯”漏掉了严格性。高斯 Wick 配对正好使四阶亏损为零。[非高斯稿引言](https://github.com/ACACIA0047/research-release/blob/b00ff674c112bf36484592ea7f7bc4cb231b1fae/paper/ising/zh/tex/zh/intro.tex)说明为什么需要选取易感率记录尺度，并用折叠流与能量估计在同一列保留正的亏损。

“把场混合仍保留负四阶累积量”也没有一般保证。若均值为零、条件场律指标为 $i$，单窗 $Y$ 满足

$$
 \kappa_4(Y)=\mathbb E_i\,\kappa_{4,i}(Y)
                   +3\operatorname{Var}_i(\mathbb E_iY^2).
$$

即使每份律都聚类、都非高斯，取一对局部测试 $f,g$ 和它们的远平移副本，若各律的 $C_i(f,g)$ 不同，混合后的连通四点在远距极限可趋于 $\operatorname{Var}_i C_i(f,g)>0$。两份中心化且聚类的场做有限混合就能检验此式。若改指随格距切换不同场律，则还需实现为同一原格的兼容嵌套观测。缓慢漂移、周期轨道和一般游走也须区分。按 [07 的局部长度结论](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)末节，若所有实际切线分别固定，已有排除多个固定聚点的候选路线。

## 第一稿的五项式与放大极限

第一稿 (2) 的两时内积及通解成立。[夹角稿 (4)–(5)](excursion.md)给了较短的解法。原式称 $tu/(t+u)$ 为调和平均，数值上它是调和平均的一半，原公式实际使用的因子正确。

取 $r_i=\sqrt{b(X_i)}$，$P(X_i)\le K_0r_i$，沿用第一稿 (7) 的假设

$$
     \int_\mathbb R e^{-2\delta|\tau|}E_{e^\tau}(X_i)\,d\tau=o(r_i^2).
$$

[夹角稿 (6)](excursion.md) 在 $b\ge\epsilon$ 上排除这样的序列，所以 $r_i\to0$。第一稿 (8) 给
$\ell_i(t)=(L_{X_i}(t)-L_{X_i}(1))/r_i$ 的局部等度连续性。五项式除以 $r_i$ 后右端在每个正紧矩形上按 $L^2$ 趋零，含中点项。每个局部一致极限满足 $\mathcal D\ell=0$，且 $\ell(1)=0$。差 $\ell(2t)-\ell(t)$ 在零端是 $O(t^{-\delta/2})$，排除 $1/t$ 项，留下

$$
                      \ell(t)=c_1\log t .                         \tag{1}
$$

在这套逐点假设下 $c_1=0$ 会与[分离下界 (3)](excursion.md)矛盾。将其右边除以 $r_i$，夹角项用加权 Cauchy–Schwarz，范数差项用 (8) 及控制收敛。可积性来自 $s^{-5/2}e^{-1/(4s^2)}\max(s,s^{-1})^\delta$ 的两端。故 (1) 确实指出了一种局部障碍。原来有界的 $L_{X_i}$ 经 $1/r_i$ 放大后丢失了统一有界性。例如只看标量函数时，$L_\epsilon(t)=\tanh(\epsilon\log t)$ 一致有界，但 $L_\epsilon(t)/\epsilon$ 在每个正紧段上趋于 $\log t$。这个例子只说明两种极限有别，没有构造出 Ising 切线。

### 需要补上的两个导数极限

局部一致收敛本身不能逐点求导，(7) 也只控制平均夹角。

* 对 $F_X(t)=c_X(Qe^{-tH}U)$，由 [03 夹角 (2)](../../20261211-ising-c4-03-even-channel/ray/angle.md) 得 $(F_{X_i}(t)-2t)/(tr_i)-4t\ell_i'(t)\to0$ 于局部 $L^2$。第二项按分布趋于 $4c_1$。[03 压力稿 (1) 后](../../20261211-ising-c4-03-even-channel/ray/pressure.md) 的逐点式给 $|F'_X(t)/4-1/2|\le CP(\sigma_{-\log s(t)}X)$，故 $(F_{X_i}-2t)/r_i$ 在正紧段等度 Lipschitz。分布极限由此提升到局部一致极限 $4c_1t$。
* 第一稿 (12) 的高斯积分正确。按 (1) 取两个 $u$ 作差，$a_X(u)=2a(\sigma_{-\log u}X)$ 给 $[a_{X_i}(u)-a_{X_i}(1)]/r_i\to 2c_1a_*\log u$。要得 (13) 的导数结论，用 [02 单纤维 (2)](../../20261211-ising-c4-02-entropy/infinite/fiber.md) 的两式。记 $N=\nu(1)Z$、$B_X^{\rm tr}=\Re\langle Z,N\rangle$，与波范数 $B_s$ 区分。[03 的包络上界](../../20261211-ising-c4-03-even-channel/ray/relative.md)给 $\|N\|\lesssim P,\ B_X^{\rm tr}\lesssim P^2$，$v_1,v'_1$ 一致有界，故 $|\dot a|+|\ddot a|\lesssim P$。在有界伸缩段 $P(\sigma_\tau X_i)=O_\tau(r_i)$，紧性允许对上面的差商极限求一次导数，得到 $\dot a(\sigma_\tau X_i)/r_i\to-c_1a_*$。

这里 $a_*=\sqrt\pi/(2B_*)$，$B_*=\lim_i B_1(X_i)$。上述两步仅用各稿的逐点部分。

### 维数三判据到底读到什么

[t16w 的薄面相位 (2)](../../20261211-conformal-locality/ray/phase.md) 可以对 $M^2\chi(M)=e^{-t_0M^2}-e^{-t_1M^2}$ 使用。它消掉的是 $Q$ 的标量迹读数。第一稿 (9) 中却有有界乘子 $\nu(1)=1-\mu(e^{ix})$。这两次取样没有同一个共形生成元的消去理由。

[t16w 的固定点分析](../../20261211-conformal-locality/ray/near.md) (3)–(6) 中 $O$ 来自 $\Theta_i/\sqrt{b_i}$，而 $X_*$ 本身的迹为零。传递 $N_i/r_i$ 时可补如下截断。取 $\chi(0)=1$，$\chi$ 为偶 Schwartz 函数、余弦时间支在 $[-1,1]$，令 $J_i=J_{\ell,i}/r_i$。由 [02 正长度关系 (1)](../../20261211-ising-c4-02-entropy/balance/zero.md)，在 $\Lambda_i>l$ 上 $Z_i/r_i=-J_i[\chi(lM_i)]/2$。由同稿的 $|\nu_i(1)|\le\min(2,\Lambda_i^2/2)$ 以及 [03 质量环上界 (3)](../../20261211-ising-c4-03-even-channel/ray/relative.md)，当 $0<l\le1$，

$$
 \left\|\frac{N_i}{r_i}
           +\frac12\nu_i(1)J_i[\chi(lM_i)]\right\|
                \le C_{K_0} l^{3/2-\delta}.                     \tag{2}
$$

确实 $\|J_i[\chi(lM_i)]\|\le C l^{-1/2-\delta}$。对 $\Lambda_i\le l$ 内的 $Z_i/r_i$，在各 $(d/2,d]$ 上改用 $\chi(dM_i/2)$ 再乘 $d^2/2$，所得几何级数可和。零长度处 $\nu_i(1)=0$。故先固定 $l$，用[有界乘子的强传递](../../20261211-ising-c4-02-entropy/infinite/operator.md) (1) 和固定窗传递，再送 $l$ 至零。这还说明不能只从标量 $b_i$ 收敛就读出该向量。

若按同一 Ward 规范传递另一腿 $v_1$ 和各固定伸缩像，得到的式子为

$$
 -c_1 a_*=
 2\sum_h e^{(3-h)\tau}
       \Re\langle v_{1,*},\nu_*(1)Z[O_h]\rangle .
 \tag{3}
$$

$Z[O_h]$ 表由 (2) 极限定义的正长度边界项。同维先合并。不同实指数的线性无关性只使 $h\ne3$ 的这些**配对系数**为零，不能删除整个 $O_h$ 态。精确的系数还要核对 [02 的应力射线 (1)](../../20261211-ising-c4-02-entropy/track/quotient.md) 所留的非零倍数与 [02 的两偏振约定](../../20261211-ising-c4-02-entropy/balance/dispersion.md)。仅识别射线不足以固定 (3) 的符号。

因此可以保留 (3) 作为有条件的维数选择规则。把该配对认成通常分离三点 $\langle T T O_3\rangle$ 的非零倍数，还需给出具体涂抹、接触项和归一化的计算。`near.md` (6) 用的是 $\langle T O_h O_h\rangle$，这是另一组三点。三维允许应力、应力、标量的张量结构，见 [Córdova、Maldacena、Turiaci 第 4 节](https://arxiv.org/pdf/1710.03199#page=14)。允许运动学结构不能推出该算子存在、耦合非零或形变恰好边际。[三维 Ising 应力 bootstrap 表 6](https://arxiv.org/pdf/2411.15300#page=30) 将其余偶标量的假设 $\Delta\ge3$ 和已知 Ising 谱的数值预期约 $3.83$ 分列。前一条件本身允许等号，后一数字不能用来识别所有尚待分类的格点切线。

### Bessel 模型

第一稿命题 4 取 $\alpha=\delta_\nu\in(0,1/2)$。应指定零端的自伴实现。可在 $f(\lambda)\lambda^\alpha$ 上取闭型 $\int_0^\infty |f'|^2\lambda^{2\alpha}\,d\lambda$，用加权一阶 Sobolev 空间的自然边界，容许 $f(0)\ne0$，源取 $U(f\lambda^\alpha)=f(0)$。此端点迹存在由 $\int_0^1\lambda^{-2\alpha}d\lambda<\infty$ 得到。以此约定直接积分核对了平行关系与

$$
 B_s=\tfrac12\Gamma(1/2+\alpha)s^{-2\alpha},\qquad
 A_s=B_s^{-1},\qquad
 \Delta_\nu^+(p)=\tfrac{\pi^2}{3}\alpha^2+O_p(\alpha^3).
$$

在每个固定 $\alpha>0$，$B_s$ 在一端发散、另一端趋零。源的谱增长也变为 $L^{1+2\alpha}$，由热核在源处为常数乘 $t^{-1/2-\alpha}$ 读出。这违反第一稿采用的全尺度一致界。模型展示保留部分算子关系时的斜率机制，不能据它断言满足所有上游假设。对任意有限段先取很小的 $\alpha$ 与固定 $\alpha$ 后考察整条尺度轴，是两种不同的极限。

## 第二稿的伸缩谱与双迹

**定理 1。** 若外部 $b$ 质量对总夹角的比无界，先令总 $b$ 质量为一，不保证外部质量仍有正下界。例如两者可以分别按 $1/i$、$1/i^2$ 趋零。可按外部 $b$ 质量归一为一，在该紧集直接用 $P/\sqrt b\le\|P\|_\infty/\sqrt{\min_{\mathcal O^c}b}$，只对 $Q_E^2/b$ 作一次 Markov 估计。这样无需再控制归一化后的全空间 $\int P^2dm_i$。也可直接用[夹角稿 (6)–(7)](excursion.md)，后者还指明夹角出现在哪个有限尺度窗。

**定理 2。** 零频原子消失与乘子估计可用。证明对有限质量指示函数作测试，避免了将有界原函数当成 $L^2(m)$ 元素。低频检验点 $(3,1)$ 位于矩形边界，连续性已足够。中频用五项式的核，高频只需保留相差常数的两个相位，另外三项的交叉平均消失。权 $\omega^2/(1+\omega^4)$ 在零处消失，所以无原子本身不能排除不同测度的谱向零集中。

若接入停留段估计，还可直接给出统一的低频界。记 $f=\log B_1$，$g=\partial_\tau(f\circ\sigma_\tau)|_0$。由第一稿 (8) 前的逐点估计 $|g|\lesssim P$，故[夹角稿 (1)](excursion.md) 前半段给 $\|g\|_1\lesssim\int b\,dm$。对 $A_Tg=T^{-1}\int_0^T g\circ\sigma_\tau\,d\tau$ 同时有 $\|A_Tg\|_1\le\|g\|_1$ 和 $\|A_Tg\|_\infty\le 2\|f\|_\infty/T$。时间平均的谱乘子在 $|\omega|\le1/T$ 模有正下界，故

$$
 \int_{|\omega|\le\epsilon} dE_g(\omega)
      \lesssim \|A_{1/\epsilon}g\|_2^2
      \lesssim \epsilon\int b\,dm.                                \tag{4}
$$

代入第二稿 (3) 取固定小 $\epsilon$ 即另得全局夹角下界。这条证明不需要无穷测度上的统一遍历收敛速度。

**定理 3。** 若只用外部估计和 [t16w 斜率稿 (3)](../../20261211-conformal-locality/ray/slope.md)，可以保留 $9/(8\pi)$ 这个条件极限。记 $C(X)=2\langle T_{12}^E(0)T_{12}^E(e_3)\rangle_X$、$D_0(X)=D_{0,X}(1)$。在单位时间段上用斜率稿 (3)。小尺度包络 $W$ 连续，固定点上为零，$|D_0|\lesssim W^2$，$\int W^2dm\lesssim\int b\,dm$，见[记录稿](../../20261211-conformal-locality/ray/record.md)。坏集 $\{\max_{0\le t\le1}W(\sigma_tX)\ge\epsilon\}$ 是与固定集分离的紧集，由夹角稿 (7) 知其质量至多 $C_\epsilon\int E_1dm$。在好集积分后补回坏集，端点差在全空间上由不变性相消，得到

$$
 \left|\int C D_0\,dm-\frac9{8\pi}\int b\,dm\right|
 \le o_{\epsilon\downarrow0}(1)\int b\,dm+C_\epsilon\int E_1\,dm.
 \tag{5}
$$

因此在 $\int b\,dm_i=1,\ \int E_1\,dm_i\to0$ 的假想序列上有原稿的加权极限。若再采用完整的停留段和分离下界，这样的测度列已被[夹角稿 (1)](excursion.md)排除。

[02 双迹谱 (1)](../../20261211-ising-c4-02-entropy/beam/trace.md) 在其自身的可积性前提下给 $\overline D(1)=0\Rightarrow G_X\equiv0$ 且整份双迹系数几乎处处消失。须先用这条逐条消失的结论，才可在 (5) 中放入权 $C$。单有一个带符号积分为零不允许随意加权。得到的是零双迹与小夹角退化不相容，**仍须单独排除零双迹、夹角有量的情形**。[03 夹角 (1) 后](../../20261211-ising-c4-03-even-channel/ray/angle.md) 已写出这一支的夹角比较。

# BFSS 局部 singlet 扩秩屏障与带荷传输目标

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 将独立 tensor-color 扩秩的分析推进到任意纠缠源态；在原 Hamiltonian 中保留正的混合四次项，区分局部 singlet 支持与目标全局 Gauss 投影。  
**状态：** 第八批解析推导完成；原题仍未解决，新证明尚未经独立复核。  
**当前结论：** 在原 tensor-color 坐标映射下，只要各源副本仍处于各自的 singlet 子空间，任意副本纠缠、任意辅助态及其纠缠都不能消除固定倍数扩秩的正能量密度下界。要绕过这个屏障，需要允许局部带荷分量或改变映射；全局 singlet 投影所需的联合 Gram/能量控制仍缺失。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保持原 Hamiltonian、耦合 \(g_N^2=1/N\)、正标量质量、完整普通 singlet 迹、能量零点及先 \(N\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。目标仍为
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}.
\]
对辅助构造的能量下界不等于原 BFSS 热态的能量下界，也不是原题的反例。

本批起始读取的缓存 main 为 `41a5df193447fd8d4e73c72265beb73a39cf6fb4`；本尝试入口仍与第七批 `d4fa3e9576feea686896179f139d9f9a39801e87` 一致。源 main 核对为 `104716666422a5bb310d009b335baf713fea58a5`，保持只读。直接接续 [独立扩秩障碍](work/tensor-amplification-gap.md) 与 [相对熵 virial 控制](work/relative-entropy-virial.md)。只修改本尝试目录，不修改题面、源仓库或其它问题。

前七批提交依次为 `df64c7a`、`a04c5fa`、`9df9425`、`f62d90a`、`0e38ab2`、`c6b75e1`、`d4fa3e9`。[第七批完整入口](https://github.com/ACACIA0047/research-cache/blob/d4fa3e9576feea686896179f139d9f9a39801e87/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留此前结果、来源和索引；所有旧证明文件继续保留。

## 第八批：任意相关局部 singlet 的算符屏障

令源秩为 \(n\ge2\)、固定倍数为 \(q\ge2\)、目标秩为 \(M=qn\)。沿用匹配动能和质量项的实际酉坐标映射
\[
X_I=q^{-1/2}\sum_{\mu=0}^{q^2-1}A_I^\mu\otimes s_\mu
+I_n\otimes B_I/\sqrt n,
\qquad s_0=I_q/\sqrt q,
\]
其中 \(\{s_\mu\}\) 是 Hermitian 正交基。源副本各自包含全部原玻色与费米模式，辅助因子补齐所有剩余目标模式。

把目标 Hamiltonian 压缩到 \(q^2\) 个源物理 singlet 子空间的张量积，辅助因子完全不加 singlet 限制，记为 \(K_{\mathrm{loc},m}\)。在紧支光滑局部 singlet 形式核上得到精确分解
\[
K_{\mathrm{loc},m}
=\sum_\mu(T_\mu+a_\mu V_\mu+b_\mu F_\mu+m^2W_\mu)
+H_{\mathrm{aux},m}+\mathcal R_{\mathrm{loc}},
\]
\[
a_\mu=q^{-1}\operatorname{Tr}s_\mu^4,
\quad b_\mu=q^{-1/2}\operatorname{Tr}s_\mu^3,
\quad H_{\mathrm{aux},m}\succeq0,
\quad\mathcal R_{\mathrm{loc}}\succeq0.
\]
局部 singlet 选择规则使跨副本 Yukawa 项精确消失；不同 commutator 通道的交叉项也消失或由迹恒等式抵消，留下完整的正混合四次项。这里没有把相关四次矩替换成独立 Gaussian 矩，也不要求辅助态独立、纯净或居于真空。

对每个非恒等辅助方向，迹零条件加强 Cauchy–Schwarz 为
\[
b_\mu^2\le a_\mu-q^{-2}\qquad(\mu\ge1).
\]
结合伸缩后的超荷正性与既有纯玻色能隙，得到
\[
\boxed{
K_{\mathrm{loc},m}\succeq
9e^{-6}(n^2-1)(q^2-1)q^{-4/3}I,
\qquad
\frac{K_{\mathrm{loc},m}}{(qn)^2}\succeq\kappa_q I,
}
\]
\[
\kappa_q=\frac{27}{4}e^{-6}(1-q^{-2})q^{-4/3}>0.
\]
这是与源态无关的形式下界，允许任意副本间和副本—辅助纠缠，不需要 Gibbs、Spin(9) 对称或 virial 假设。正质量时适用于通常的闭形式压缩；质量零时适用于指定局部紧支核的 Friedrichs 闭包。下界不赋予质量零 Gibbs 迹有限性。

每个固定 \(q\) 的下界为正，包括跨秩判据使用的二倍和三倍；不声称它在 \(q\to\infty\) 时一致远离零。数值下界弱于第七批的 \(1/2\)，但适用态类更大。证明见 [local-singlet-tensor-gap.md](work/local-singlet-tensor-gap.md)。

## 第八批：辅助自由熵与带荷传输要求

辅助 Hamiltonian 为
\[
H_{\mathrm{aux},m}=n^{-1}T_q+V_q+n^{-1/2}F_q+nm^2W_q.
\]
对任意 \(m,\beta>0\)，完整辅助迹的初等振子上界是
\[
Z_{\mathrm{aux}}(\beta)
\le 2^{8(q^2-1)}
\exp\!\left[\frac{32\beta(q^2-1)}{n^2m^2}\right]
[2\sinh(\beta m/(2\sqrt2))]^{-9(q^2-1)}.
\]
固定 \(q,m\) 与紧正逆温区间时，其对数上界为 \(O(1)\)。因此任意混合、激发且纠缠的辅助态也不能用自由熵补回广延缺口；不能只看辅助熵而忽略其能量。

若任意联合态 \(\omega\) 的每个源边缘态均为同一个物理态 \(\sigma\)，记
\[
e_\sigma=n^{-2}\langle H_{n,m}\rangle_\sigma,
\quad\delta_\sigma=n^{-2}D(\sigma\|\rho_{n,\beta,m}),
\]
并令 \(\mathcal I(\omega)\ge0\) 为包括辅助因子的总相关信息，则
\[
\boxed{
\frac{S(\omega)-\beta\langle H_{qn,m}^{\mathrm{amb}}\rangle_\omega}{(qn)^2}
\le p_{n,m}(\beta)-\beta(\kappa_q-e_\sigma)-\delta_\sigma
-\frac{\mathcal I(\omega)}{(qn)^2}
+\frac{\log Z_{\mathrm{aux}}(\beta)}{(qn)^2}.
}
\]
当源能量密度不超过 \(\kappa_q/2\) 时，损失非消失。该式允许实际 Gibbs 边缘态，也允许受控固定 Fock Gibbs 边缘态。其证明不使用长篇广延热覆盖或 dilute-block 下界。只有把小源能量条件落实到题面低温、小质量区域的可选推论，才继承此前明确记录的热迹上下界及其顺序量词。

源边缘态支持于 singlet 子空间时，联合态自动支持于它们的局部 singlet 张量积。这不是“密度矩阵规范不变”所能替代的条件：规范不变的边缘态仍可能含带荷表示。

真正的目标 singlet 投影 \(\Pi_M^s\) 通常不保持上述局部支持，所以仍可能绕过屏障。有限窗口中，对候选嵌入 \(J\) 定义
\[
G=J^*\Pi_M^sJ,\qquad A=J^*\Pi_M^sH_M^{(L)}\Pi_M^sJ.
\]
存活子空间的极分解给出精确传输 Hamiltonian \(G^{-1/2}AG^{-1/2}\)。本批写明了所需的联合 Gram/能量形式比较及核的热控制，但**没有证明该缺失估计**。另给出一个有限窗口内局部带荷权重的必要下界，只有 \(O(M^{-2})\) 量级，未把它夸大为宏观带荷比例。详见 [charged-tensor-transport-budget.md](work/charged-tensor-transport-budget.md)。

## 保留结果与证据边界

前七批的空间及 Fock 局域化、费米占据屏障、谱传输、显式限制核、半径集中、固定 Fock 指数精度热力学归约，以及独立 Gibbs 扩秩的较强下界均保留。它们各自的质量适用范围、来源依赖和未解边界未被升级。

本批为解析推导，未新增算例、数值校准或测试，也未重复运行旧脚本。证明依赖的既有纯玻色能隙及 ambient 超荷正性已在新正文中定位；新选择规则、四次项分解、系数严格余量和辅助熵预算均给出完整推导。未使用子智能体独立复核，未作形式验证。

## 尚未闭合

固定小正质量的全序列大秩能量极限、随后的零质量能量极限，以及低温 \(t^{14/5}\) 渐近与精确系数仍未证明。

本批将“增加副本相关”细化为必要的结构要求：在现有 tensor-color 映射下，仅纠缠物理 singlet 副本不够，必须研究局部带荷表示在目标 Gauss 约束下的耦合，或采用不同的秩传输。下一实质缺口是这种传输的完整相互作用与熵控制，而不是更多独立副本或小秩算例。

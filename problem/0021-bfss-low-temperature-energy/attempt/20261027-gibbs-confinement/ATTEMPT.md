# BFSS 非消失局部带荷权重与投影能量约束

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 在固定广延 Fock 窗口内，用精确局部 Haar 二阶矩控制混合四次相互作用，估计真正的跨局部 singlet 扇区耦合，再约束全局 Gauss 投影的 Gram 与能量。  
**状态：** 第九批解析推导完成；原题仍未解决，新证明尚未经独立复核。  
**当前结论：** 上一批随秩消失的 \(O(M^{-2})\) 必要带荷权重，已提升为固定倍数、固定 Fock 窗口中的正的秩一致下界；并得到能量过滤 Gram 的严格收缩及一族联合 Gram／能量下界。成功扩秩所需的能量上界、Gram 核热控制与熵比较仍缺失。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保持原 Hamiltonian、耦合 \(g_N^2=1/N\)、正标量质量、完整普通 singlet 迹、能量零点，以及先 \(N\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。目标仍为
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}.
\]
本文的“局部带荷”相对于 tensor-color 源副本的各自 gauge action；目标态仍可严格满足原 \(SU(M)\) Gauss 约束。辅助构造的屏障不是原题反例。

本批起始读取缓存 main 为 `bf2338ae376af55a86085c033bdac87e53348bc6`，本尝试入口及第八批证明仍与 `f218fb57c3e82ecbdaa6a93b12f54524a43033a3` 一致。源 main 读取为 `104716666422a5bb310d009b335baf713fea58a5`，保持只读。直接接续第八批的局部 singlet 能隙、带荷预算，以及第六批的高 Fock 尾与固定窗口热力学逼近。

前八批提交依次为 `df64c7a`、`a04c5fa`、`9df9425`、`f62d90a`、`0e38ab2`、`c6b75e1`、`d4fa3e9`、`f218fb5`。[第八批完整入口](https://github.com/ACACIA0047/research-cache/blob/f218fb57c3e82ecbdaa6a93b12f54524a43033a3/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留此前常数、量词、来源与索引；全部旧证明文件继续保留。只修改本尝试目录。

## 第九批：真正跨扇区耦合只有广延阶

令 \(M=qn\)、\(n,q\ge2\)，保持第八批的 tensor-color 坐标映射及局部源 singlet 投影 \(P\)。令 \(\mathsf P_L\) 为目标频率一玻色总数不超过 \(L=\lceil KM^2\rceil\) 的投影，\(K\ge1\)，并在完整 ambient 有限空间中定义
\[
K_L=\mathsf P_L H_{M,m}^{\rm amb}\mathsf P_L,
\qquad Q=1-P.
\]
\(P\) 与数截断对易，但不与原 Hamiltonian 对易。

粗略的 \(\|K_L\|=O(M^3)\) 含有很大的同副本四次势，而这些项本身不改变局部 singlet 支持。本批将其精确分离，用局部 Haar 二阶矩证明任意非单标签的四次迹满足
\[
\left\|\operatorname{Tr}_n(A_1^{U}A_2^{U}A_3^{U}A_4^{U})\right\|_{L^2(d\mathbf U)}
\le\frac{\sqrt{7/3}}n\prod_{j=1}^4\|A_j\|_{\rm HS}.
\]
同标签矩阵使用同一个 Haar 旋转；不同源标签独立。证明覆盖三加一、二加二及其它标签分配，保留三源同标签加一辅助项的精确迹抵消。

局部物理波函数的点态费米范数在这些旋转下不变，故上述轨道平均可转成实际算符列估计，而不假设物理态随机或副本独立。结果为
\[
\boxed{\|QK_LP\|\le\Lambda_{q,K}M^2,\qquad m\ge0,}
\]
\[
\Lambda_{q,K}=144q^2(q^2+1)^4(2K+10)^2+8\sqrt{K+5}.
\]
常数未优化，对辅助正交基一致。该式只约束非对角块，**没有**声称整个 \(K_L\) 的范数也是 \(O(M^2)\)。质量项与 \(P\) 对易，因此非对角界不损失逆质量常数。证明见 [local-singlet-offdiagonal.md](work/local-singlet-offdiagonal.md)。

## 第九批：非消失带荷概率与边缘态距离

沿用第八批明确的局部能隙
\[
PK_LP\succeq\kappa_qM^2P,
\qquad
\kappa_q=\frac{27}{4}e^{-6}(1-q^{-2})q^{-4/3}>0.
\]
对任意 \(0<a<\kappa_q\)，写
\[
d_a=\Lambda_{q,K}^2/a,
\qquad c_a=\kappa_q-a+d_a.
\]
完整 Hamiltonian 的正性与新非对角估计给出
\[
\boxed{M^{-2}K_L\succeq c_aP-d_aI.}
\]
因此任意有限窗口态 \(\tau\)，只要其实际能量密度不超过 \(e<\kappa_q\)，就满足
\[
\boxed{
\operatorname{Tr}[(1-P)\tau]\ge\delta_{q,K}(e),
\qquad
\delta_{q,K}(e)=
\frac{(\kappa_q-e)^2}{\kappa_q^2-e^2+4\Lambda_{q,K}^2}>0.
}
\]
这不是 \(O(M^{-2})\) 的下界，而是在固定 \(q,K,e\) 后不随源秩 \(n\) 消失的正数。允许任意副本相关及任意辅助态；它不表示宏观颜色自由度比例或广延 Casimir 已有下界。

若 \(\tau_\mu\) 为各源边缘态，则对任意各自支持于物理 singlet 的比较态 \(\sigma_\mu\)，还有
\[
\sum_{\mu=0}^{q^2-1}\|\tau_\mu-\sigma_\mu\|_1\ge2\delta_{q,K}(e).
\]
故不仅精确保持局部 singlet 支持不够，低能目标态也不能使所有源边缘态同时在迹范数中逼近这类支持。

## 第九批：能量过滤与联合 Gram 约束

令 \(\Pi=\Pi_M^s\) 是真正的目标 Gauss 投影。对任意局部 singlet 等距嵌入 \(J\)，能量过滤 Gram 满足
\[
\boxed{
J^*\Pi\mathbf1_{[0,eM^2]}(K_L)\Pi J
\preceq(1-\delta_{q,K}(e))I,
\qquad e<\kappa_q.
}
\]
这是整个低能子空间的算符估计，不损失本征态数。未过滤的 \(J^*\Pi J\) 不必满足这个收缩界。

对此前待控制的真实 Gram 与能量矩阵
\[
G=J^*\Pi J,\qquad A=J^*\Pi K_L\Pi J,
\]
极分解及 \(P\succeq JJ^*\) 给出本批的一侧联合形式估计
\[
\boxed{A\succeq M^2(c_aG^2-d_aG),\qquad0<a<\kappa_q.}
\]
等价地，在 \((\ker G)^\perp\) 上，传输 Hamiltonian 为
\(\widetilde H=G^{-1/2}AG^{-1/2}\)，且
\(M^{-2}\widetilde H\succeq c_aG-d_aI\)。若投影后的某个传输态能量密度不超过 \(e<\kappa_q\)，其原源态的 Gram 期望至多为 \(1-\delta_{q,K}(e)\)。

这些是**下界及必要条件**。所需的上界
\[
A\preceq G^{1/2}(H_{\rm ref}+o(M^2))G^{1/2}
\]
仍未证明；Gram 核的热权重及熵增益也没有闭合。固定的投影概率损失只产生有界对数成本，本身不能排除热力学有效的后选择。证明见 [charged-low-energy-gram.md](work/charged-low-energy-gram.md)。

## 完整谱与实际热态的适用范围

利用第六批的保留重数谱传输，对每个固定 \(0<m\le1\)、固定 \(q\) 和 \(e<\kappa_q\)，可取充分大的固定 \(K(m,e)\)，使原完整物理低能谱投影 \(S_e\) 满足
\[
S_ePS_e\preceq
[1-\delta_{q,K}(e)+Ce^{-cM^{3/2}}]S_e.
\]
不假定该低能窗口非空，也不假定其内部有谱隙。这一谱结论不依赖长篇热覆盖或 dilute-block 下界。

对固定正质量、紧正逆温区间，第六批的实际 Gibbs 逼近同样将带荷下界传递回原热态；它是原能量密度低于 \(\kappa_q\) 时的定量结论，不先假定平面极限存在。只有进一步将小能量条件落实到指定低温、小质量区域时，才沿用此前明确注明的广延热上界与 dilute-block 下界。该可选应用保留先固定温度及小正质量、再取 \(M=qn\to\infty\) 的量词。

有限窗口算符界允许 \(m=0\)，但完整谱与 Gibbs 传递要求固定正质量；截断系数及最终带荷常数不一致于 \(m\downarrow0\)。

## 证据边界与剩余目标

本批为解析推导，未新增算例、数值校准、参数扫描或旧脚本重跑。Haar 二阶矩有自含 Schur 平均证明，标准来源为 Collins–Sniady 的 Haar 积分论文；新正文逐项标明继承的局部能隙、Fock 谱传输及可选热输入。未使用子智能体独立复核，未作形式验证。

前八批所有仍有效的结论、来源等级与质量范围保留。当前核心仍是允许必要局部带荷成分的真正秩传输：控制 Gauss 投影后的能量上界、核热权重和熵，而不只是获得一个非零的投影成功率。

固定小正质量的全序列大秩能量极限、随后的零质量能量极限，以及 \(t^{14/5}\) 渐近和精确系数，均未由本批证明。

# BFSS 热平均旁观块间隙与扩大筛选范围

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 改进实际筛选几何的跨块间隙，而非继续增加同秩谱近似精度；利用九维平移的热核平均，并把新间隙代回完整归一化态的能量预算。  
**状态：** 第十八批解析推导完成；原题仍未解决。  
**当前结论：** 对有界 expander 旁观块与任意角块，构造了 \(O(n)\) 个固定平移，使每个角块至少四分之三的分支具有 \(c\Lambda^2 n^{-2/9}\) 跨块间隙，并给出不含分支数损失的局域化。实际带荷恢复范围由 \(q=o(n^{3/5})\) 扩大到 \(q=o(n^{41/63})\)；相应 Casimir 罚项指数由 \(a<1/5\) 扩大到 \(a<19/63\)。固定参数热极限及匹配态数渐近仍未得到。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保持原 Hamiltonian、\(g_n^2=1/n\)、全部原费米模式、普通完整 singlet 迹、正标量质量、未扣除的能量零点，以及先 \(n\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。原目标仍为
\[
\frac{e(t)}{t^{14/5}}\longrightarrow
\frac9{14}4^{13/5}15^{2/5}(\pi/7)^{14/5}.
\]

本批开始读取的远端 main 为 `7b6a3310fb9d36d07a3cd8be5a0e9bc171b434f1`，入口 blob 为 `d51b8a9a0b888f00ef471b614baa465e4db278da`，即第十七批。源 main 读取为 `104716666422a5bb310d009b335baf713fea58a5`，保持只读。[第十七批完整入口](https://github.com/TheorySwampland/research-atlas-cache/blob/7b6a3310fb9d36d07a3cd8be5a0e9bc171b434f1/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留全部此前索引、量词及依赖；旧证明文件不修改。

提交准备时读取 `d4674b2931b240ca0ecfbf37a0fdf85578e954a9`，本尝试入口 blob 未变化；提交保留该远端的全部并行更新。

本批直接读取源平移 expander 间隙、固定旁观块 reach 和未专门化的完整轨道动能预算，并接续已记录的全法向 cutoff、角块导数、点态势预算及第十五批统一谱筛选通道。只在本尝试目录新增两篇证明并更新本入口。

## 第十八批：新的确定性跨块间隙

设 \(B=(B_I)_{I=1}^9\) 是大小为 \(q\) 的有界 Hermitian expander，具有与 \(q\) 无关的正 adjoint 间隙及范数界。对任意大小为 \(n\) 的 Hermitian 九元组 \(A\)，定义有限维矩阵
\[
K_{A,B}(v)=\sum_I(A_I\otimes I-I\otimes B_I^{\mathsf T}-v_I I)^2.
\]
这里的 \(K\) 是矩形 intertwiner 惯量，不是物理 BFSS Hamiltonian。

首先证明：在无迹矩阵空间中，\(K_{B,B}(v)\) 对所有实平移 \(v\) 都有统一正下界。再由 Lieb 迹凹性及常系数酉平行输运的 Brownian bridge 恒等式得到
\[
\int_{\mathbb R^9}\operatorname{Tr}e^{-sK_{A,B}(v)}\,dv
\le n(\pi/s)^{9/2}
\left[1+2^{9/2}(q^2-1)e^{-g_*s/2}\right]^{1/2}.
\]
该估计不需要 \(A\) 的算符范数上界，也没有假设 BFSS 扭曲热迹或费米路径积分被积函数为正。

取 \(s\asymp n^{2/9}\)，在一个固定九维立方体内离散平移，得到 \(J_n=O(n)\) 个与 \(A\) 无关的分支。每个角块至少四分之三的分支具有 \(c\Lambda^2 n^{-2/9}\) 的矩形间隙。因可用分支占固定正比例，相应规范不变分割满足
\[
\sum_j\chi_j^2=1,\qquad
\sum_j|\nabla\chi_j|^2\le C\Lambda^{-2}n^{2/9},
\]
右侧不再多付 \(J_n\) 因子。旧的 \(\Lambda^2q/n\) 间隙仍有效；在本批需要的 \(q=o(n^{7/9})\) 范围，新界更强。完整证明见 [heat-averaged-spectator-gap.md](work/heat-averaged-spectator-gap.md)。

## 第十八批：完整相互作用下的恢复尺度

对原来同一个硬电荷范围 \(C_\lambda\le32nq^2\)，保留整个法向 Gaussian、实际矩阵 Gram 归一化及完整 flavor 平均。令
\[
b_{nq}=1+q^2/n,\qquad
\mathcal A_{nq}=n^{2/9}(q/n)b_{nq},\qquad
z_{nq}=q^3n^{-23/9}(1+q^2/n)^2.
\]
选择几何小参数为 \(z_{nq}^{1/7}/4\)、\(\Lambda^2=\mathcal A_{nq}z_{nq}^{-3/7}\)，逐项保留垂直、角块、轨道、Jacobian、局域化和全部乘法相互作用，得到实际物理输出
\[
\langle H_{n+q,m}^s\rangle_{\Phi(\sigma)}
\le\langle H_{n,m}^{\rm amb}\rangle_\sigma
+C n^2z_{nq}^{1/7}.
\]
特别地，\(q=o(n^{41/63})\) 时能量密度误差趋零，熵损失仍为次广延阶。

新管宽比旧管宽大，因此不能继续套用旧的混合四次势简化。本批单独保留并控制了新的 \(u^2\langle|A|^2\rangle\) 项；否则上述范围扩大并无证明。完整预算见 [heat-improved-screen-recovery.md](work/heat-improved-screen-recovery.md)。

## 第十八批：真实热迹与谱计数的扩大适用范围

对
\[
\widehat H_{n,m}^{a,c}=H_{n,m}^{\rm amb}+cn^{-a}\mathcal C_n,
\qquad 0\le a<19/63,
\]
其中 \(\mathcal C_n\) 是总 Gauss Casimir，固定严格正质量与有限低能窗口。仍取 \(q_n\asymp n^{(1+a)/2}\)，新误差为
\[
\epsilon_n=O(n^{-\eta_a}),\qquad
\eta_a=\frac{19-63a}{126}>0.
\]
经整谱径向极分解，得到同一窗口内适用于所有输入态、与温度无关的完全正保迹通道：
\[
\Psi_n^*(H_{n+q_n,m}^s)
\le H_{n,m}^{\rm amb}|_{\mathscr E_n}+\epsilon_n n^2I,
\qquad \Psi_n(I)\le\Gamma_nI,
\quad\log\Gamma_n=O(n^{1+a}\log n).
\]
在固定紧正逆温区间内选择同一足够大窗口，进一步有
\[
\log\widehat Z_n+
\beta cn^{-a}\langle\mathcal C_n\rangle_{\widehat\rho_n}
\le\log Z_{n+q_n,m}^s+C n^{2-\eta_a}.
\]
对应实际累计态数具有 \(O(n^{-\eta_a})\) 密度阈值偏移与 \(e^{o(n^2)}\) 因子损失。此前的全整数秩压力上下包络分别相等、右正则化谱包络分别相等的推导，因而扩展到这一更弱罚项范围。这里仍未把上、下包络视为同一个值。

## 证据边界与剩余目标

新热平均几何论证在正文给出；Lieb 迹凹性及常系数平行输运是明确引用的标准工具。物理恢复仍继承源法向管、全 fermion 动能和点态势估计的既有证据等级，未重复独立复核。热应用仅用初等振子上界和不变 Gaussian 下界，不使用长篇广延热覆盖或 dilute-block 下界。全部未截断谱／热结论先固定正质量，常数不一致于零质量。

本批扩大了允许的筛选规模，却没有改变同一 \(a\) 下所需缓冲 \(q_n\asymp n^{(1+a)/2}\)。第十六批降秩罚项预算仍为 \(O(rn^{-a})\)，只在 \(r=o(n^a)\) 时趋零。因此两向构造仍不能直接拼成同秩闭环；需继续改进实际边缘电荷、筛选载体或另寻秩比较机制。

本批未新增算例、数值抽样、参数扫描或旧脚本重跑，未调用不可用的子智能体，也未作独立或形式验证。新推导尚待后续复核。前十七批所有仍有效的结果及其原有条件保留。固定参数全序列能量极限、随后零质量能量极限，以及匹配的 \(9/14\) 低能态数渐近和 \(t^{14/5}\) 精确系数仍未证明。

# BFSS 整个低能空间上的线性筛选通道

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 将逐态归一化的带荷恢复改造成整个低能空间上的单一线性通道；同时控制能量形式与恒等算符的像，传递 Rényi 熵、积分态数及实际热态的 Casimir 能量。  
**状态：** 第十五批解析推导完成；原题仍未解决，新推导尚未经独立复核。  
**当前结论：** 构造了与输入态和温度无关的完全正保迹跨秩通道，适用于给定低能窗口中的所有密度矩阵。规范化能量增量趋零，所有 Rényi 熵的损失均为次广延阶；得到凸谱函数与 Riesz 均值比较，并在实际 Gibbs 比较中保留原先舍去的有利罚项能量。尚未选出固定参数唯一热极限或求得匹配低能态数。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与并行接续

保留原 Hamiltonian、\(g_n^2=1/n\)、全部原费米子、普通完整 singlet 迹、正标量质量、未扣除的能量零点，以及先 \(n\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。目标仍为
\[
\frac{e(t)}{t^{14/5}}\longrightarrow
C_{\rm target}=\frac9{14}4^{13/5}15^{2/5}(\pi/7)^{14/5}.
\]

本轮最初读取 `57ace64969e6f33862352ec3d7a16ea15819d31a` 时，远端仍为第十三批。准备提交时，读取 `bb714a434a8cff08717dac0e146a0af7d15a21a4`，发现同方向的第十四批已经发布；其入口 blob 为 `b0ad844a1c9dc4b1d232d523efc2d489c65fd401`。因此保留远端成果，不覆盖或重复认领最小熵／实际态数比较，转而推进统一线性恢复。后续读取 `68c46c859f978c32ebf29d53eb9fc8c46e827061` 时，该入口未变化。

[第十四批完整入口](https://github.com/ACACIA0047/research-cache/blob/bb714a434a8cff08717dac0e146a0af7d15a21a4/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md)、[最小熵筛选](work/min-entropy-screening.md) 与 [谱计数比较](work/casimir-spectral-counting.md) 保留此前常数、量词、提交和证明索引。源 main 为 `104716666422a5bb310d009b335baf713fea58a5`，保持只读。源带荷恢复的实际分支等距映射、完整 flavor 平均和点态势预算仍为明确继承项。本批只更新入口并新增两篇证明，旧文件不修改。

## 第十五批：先线性化整个谱空间的径向局域化

固定 \(0<m\le1\)、\(0\le a<1/5\)、\(c>0\) 与有限能量密度窗 \(E_*>0\)。记
\[
\widehat H_n=H_{n,m}^{\rm amb}+cn^{-a}\mathcal C_n,
\quad \mathcal C_n=\sum_A(G_n^A)^2,
\quad S_n=\mathbf1_{[0,E_*n^2]}(\widehat H_n),
\quad \mathscr E_n=S_n\mathscr H_n^{\rm amb}.
\]
\(\mathcal C_n\) 为总 Gauss Casimir。令
\[
q_n=\left\lceil\sqrt{R+1}\,n^{(1+a)/2}\right\rceil,
\quad R=\max\{1,E_*/c\},\quad M_n=n+q_n,
\quad \gamma=(1-5a)/14>0.
\]

第十四批使用的 \(f\rho f/\operatorname{Tr}(f\rho f)\) 随输入态而变。本批改用整个 \(\mathscr E_n\) 上的径向 Gram。由 \(m^2W_n\le H_{n,m}^{\rm amb}\)、\(W_n=n|X|^2/2\)，直接有
\[
S_n|X|^2S_n\le(2E_*/m^2)nI.
\]
取径向截断尺度 \(K_n=K_0n^\gamma\)，得到
\[
G_n=S_nf_n^2S_n,\qquad
(1-\delta_n)I\le G_n\le I,\qquad
\delta_n\le\tfrac12n^{-\gamma}.
\]
于是 \(V_n=f_nS_nG_n^{-1/2}\) 是固定的线性等距映射，不丢弃核。利用标量局域化恒等式，在不假设 \(G_n\) 与能量对易的情况下控制其能量形式。

对后续几何恢复，另证明其常数可由 \(\langle T\rangle/n^2\)、\(\langle V+m^2W\rangle/n^2\)、\(\langle|X|^2\rangle/n\) 控制，独立于有限硬半径。这样才可使用增长的 \(K_n\)，而不是将它代入一个未控制的 \(C_{K_n}\)。这些正矩在整个径向像空间中一致有界。

## 第十五批：单一物理通道的联合算符界

把固定径向极分解、源规范 twirl 和完整 flavor 平均的带荷筛选组合，得到一个完全正保迹通道
\[
\Psi_n:\mathcal D(\mathscr E_n)\longrightarrow
\mathcal D(\mathcal H_{M_n}^s).
\]
它对同一窗口内所有输入态同时成立，且与温度无关。其输出是真正的目标 singlet 态，使用原秩 \(M_n\) 耦合与相同质量。联合预算为
\[
\boxed{
\Psi_n(I_{\mathscr E_n})\le\Gamma_nI,
\qquad
\Psi_n^*(H_{M_n,m}^s)
\le H_{n,m}^{\rm amb}|_{\mathscr E_n}+\varepsilon_n n^2I,
}
\]
\[
\log\Gamma_n=O(n^{1+a}\log n)=o(n^2),\qquad
0\le\varepsilon_n\le Cn^{-\gamma}.
\]
这里能量参考是**未加罚项**的原 ambient Hamiltonian，强于仅以 \(\widehat H_n\) 作上界。无界目标能量的通道伴随按有限源空间上的二次型定义。证明见 [统一谱筛选通道](work/uniform-spectral-screen-channel.md)。

这是实际线性通道，不只是逐态存在性；但它不是等距编码或可逆恢复。源 twirl 可以抹去相干性，不能据此声称保真度或纠缠得到保留。

## 第十五批：Rényi 熵、积分态数与实际热态

令 \(B_n=\lceil\Gamma_n\rceil\)。通过输出谱的分组 majorization，证明对所有 \(0\le\alpha\le\infty\)，
\[
\boxed{S_\alpha(\Psi_n\rho)\ge S_\alpha(\rho)-\log B_n.}
\]
同一预算适用于任意有限参考系统的联合输入，且不依赖参考维数。von Neumann 条件熵也满足相同损失界；这仍不是相干信息恢复定理。

对任意非负、凸、单调下降且目标迹有限的标量谱函数 \(g\)，有限特征值序与真实输出态中的标量 Jensen 不等式给出
\[
\operatorname{Tr}_{\mathscr E_n}
 g(H_{n,m}^{\rm amb}|_{\mathscr E_n}+\varepsilon_n n^2)
\le\Gamma_n\operatorname{Tr}_s g(H_{M_n,m}^s).
\]
没有使用错误的指数算符单调性。特别地，对 \(0\le x\le E_*\)，得到完整算符的 Riesz 均值比较
\[
\boxed{
\operatorname{Tr}_{\rm amb}(n^2x-\widehat H_n)_+
\le\Gamma_n\operatorname{Tr}_s
[n^2(x+\varepsilon_n)-H_{M_n,m}^s]_+.
}
\]
该积分态数比较不再付出谱 Markov 步骤中的逆窗口概率因子，但没有将积分态数认作无缓冲的逐能级比较。

在任意固定紧正逆温区间，利用初等振子上界与不变 Gaussian 下界选取足够大的同一 \(E_*\)。将同一通道应用于实际低能条件 Gibbs 态，并控制其能量加权高能尾，得到
\[
\boxed{
\log\widehat Z_n+
\beta cn^{-a}\langle\mathcal C_n\rangle_{\widehat\rho_n}
\le\log Z_{M_n,m}^s+\log B_n+
\beta\varepsilon_n n^2+Cn^2e^{-dn^2}.
}
\]
与此前的基本热迹比较不同，这里保留了实际罚项平均能量；不需要对罚项系数作凸割线或交换求导与大秩极限。另给出适用于任意低能输入态的相对熵传递式。完整推导见 [Rényi／Riesz 与热传递](work/renyi-riesz-screen-transport.md)。

## 证据边界与剩余目标

谱窗口与几何参数可在整个指定温度区间固定，全部结论先固定严格正质量。本批不依赖长篇广延热覆盖或 dilute-block 下界；源带荷恢复几何及其动能预算仍保持原有证据等级，未重新认证。没有新增算例、数值校准、扫描、旧脚本重跑、子智能体独立复核或形式验证。

通道需要实际源谱投影和径向 Gram，没有高效算法结论。它的目标秩是 \(n+o(n)\)，不是提供平方秩熵放大的乘法扩秩。强化热迹式中仍有移动的目标秩，故不能直接推出每个整数秩上的同秩压力差或罚项能量密度趋零。

前十四批的谱包络、基态包络及其原有条件全部保留。本批新增统一通道及联合能量／熵／谱测试控制，没有计算匹配的 \(9/14\) 低能态数。固定参数全序列能量极限、随后的零质量极限和精确 \(t^{14/5}\) 系数仍未解决；这些仍是下一实质目标。

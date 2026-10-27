# BFSS 趋零 Casimir 罚项与实际跨秩热迹比较

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 不再提高同秩有效谱的精度；改对一个明确的完整 ambient 热态验证带荷筛选条件，通过次线性补秩建立真实热迹比较。  
**状态：** 第十三批解析推导完成；原题仍未解决，新证明尚未经独立复核。  
**当前结论：** 对任意固定 \(0\le a<1/5\)、\(c>0\)，加入 \(cN^{-a}\sum_A(G_N^A)^2\) 的完整 ambient 模型，与原物理模型具有完全相同的全整数秩压力上下极限。证明通过实际带荷 Gibbs 态及 \(O(N^{(1+a)/2})\) 个颜色的筛选恢复，不再把关键映射留作待证假设。所得同秩压力逼近为密度一结论，不是 Gibbs 态的迹范数逼近，也尚未证明压力上下极限重合。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保留原 Hamiltonian、耦合 \(g_N^2=1/N\)、完整普通 singlet 迹、正标量质量、未扣除的能量零点，以及先 \(N\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。原目标仍为
\[
\frac{e(t)}{t^{14/5}}\longrightarrow
C_{\rm target}=\frac9{14}\,4^{13/5}15^{2/5}(\pi/7)^{14/5}.
\]
本批的罚项是一个经过比较的辅助 ambient 模型；在原物理空间上它严格为零，未改变原题的定义。

起始远端 main 为 `4b924fac5da773c8acbb316e1d97616898276211`，即第十二批，入口 blob 为 `7cfaa561765924da5b93b8a96237a467c60e6ba6`。源 main 再次读取为 `104716666422a5bb310d009b335baf713fea58a5`，保持只读。源研究入口已完整重读。本批直接读取源 [moment screen recovery](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/moment-screen-recovery.md) 的完整条件与参数推论，并采用既有单侧秩连续模。

[第十二批完整入口](https://github.com/ACACIA0047/research-cache/blob/4b924fac5da773c8acbb316e1d97616898276211/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留此前常数、量词、提交、来源和全部证明索引。只更新本入口并新增两篇证明；旧证明、题面、其它尝试及源仓库不作修改。

## 第十三批：对真实带荷 Gibbs 态实现筛选

在完整 ambient 空间中，令
\[
\mathcal C_N=\sum_A(G_N^A)^2,\qquad
\widehat H_{N,m}^{a,c}=H_{N,m}^{\rm amb}+cN^{-a}\mathcal C_N,
\qquad
\widehat Z_N=\operatorname{Tr}_{\rm amb}e^{-\beta\widehat H_{N,m}^{a,c}}.
\]
这里 \(\mathcal C_N\) 是包含玻色轨道与全部费米贡献的**总** Gauss Casimir，而不是只对费米子的 Casimir。它与原 ambient Hamiltonian 强对易；其核恰为原 singlet 空间。

固定 \(0<m\le1\)、紧正逆温区间，以及有正下界的紧 \(c\) 区间。对 \(0\le a<1/5\)，本批证明存在固定 \(R,C\)，使
\[
q_N=\left\lceil\sqrt{R+1}\,N^{(1+a)/2}\right\rceil,
\qquad \gamma_a=\frac{1-5a}{14}>0
\]
满足
\[
\boxed{
Z_{N,m}^s\le\widehat Z_N,
\qquad
\log\widehat Z_N\le\log Z_{N+q_N,m}^s+C N^{2-\gamma_a}.
}
\]
这是实际完整热迹的不等式，不是形式矩预算。输出使用题面规定的秩 \(N+q_N\) 耦合及同一个质量和温度。

关键的条件验证是：先以指数小热误差限制到
\(\mathcal C_N\le RN^{2+a}\) 及固定的 \(|X|^2\le KN\) 空间区域。对中心中性的最高权写
\(\ell_\lambda=\frac12\sum_i|\lambda_i|\)，证明
\[
C_\lambda\ge N\ell_\lambda,\qquad
\log d_\lambda\le2\ell_\lambda\log N.
\]
因此全部筛选形状条件成立，表示与电荷标签的总熵损失至多
\(O(N^{1+a}\log N)=o(N^2)\)。源恢复定理所需的矩预算满足
\[
\mathfrak B\le C_RN^a,
\qquad
\frac{q_N}{N}\,(N^a)^2
=O(N^{-(1-5a)/2}).
\]
这给出上述真实能量／自由熵误差，并解释 \(a<1/5\) 的范围；端点没有纳入结论。

当 \(a>0\) 时罚项的系数趋零，但这不是算符范数趋零：最小非零 Casimir 为 \(2N\)，故最小带荷惩罚仍为 \(2cN^{1-a}\)。不能把结论误写成不加任何罚项的 ungauged BFSS 与原模型等价。

完整论证见 [vanishing-casimir-screening.md](work/vanishing-casimir-screening.md)。

## 第十三批：全整数秩压力极限问题的等价改写

记
\[
p_N=N^{-2}\log Z_{N,m}^s,\qquad
\widehat p_N=N^{-2}\log\widehat Z_N.
\]
新比较给出
\[
0\le\widehat p_N-p_N
\le p_{N+q_N}-p_N+C N^{-\gamma_a}.
\]
\(N+q_N\) 的相邻值最终相差至多二。结合已有单侧有界补秩连续模，得到每个固定正质量和温度处的严格结论
\[
\boxed{
\limsup_N\widehat p_N=\limsup_Np_N,
\qquad
\liminf_N\widehat p_N=\liminf_Np_N.
}
\]
因此，对任意一个上述固定 \(a,c\)，**明确的 ambient 多项式 Hamiltonian 家族具有全序列压力极限，当且仅当原物理压力具有该极限，且值相同。** 后续按原顺序取质量包络仍保持等式。

这不是把待证跨秩映射换一个名字：本批已用源带荷恢复定理构造并估计了所需输出态。尚未证明的是新 ambient 家族本身的压力收敛，而不是本批的比较不等式。该家族的定义不含 Haar 投影或 singlet 基，但没有据此声称计算高效。

## 第十三批：同秩热力学的密度一控制

对任意固定紧正逆温区间，证明了非负压力差的定量均值界
\[
\sup_{\beta\in I}\frac1N\sum_{n=N}^{2N-1}
(\widehat p_n-p_n)\le C N^{-\gamma_a}.
\]
因而在一个自然密度为一的秩集合上，同秩压力差趋零；利用统一的一阶热矩，还得到所选紧温度区间上的一致版本。相对熵的精确解释为
\[
N^{-2}D(\rho_N^s\|\widehat\rho_N)=\widehat p_N-p_N.
\]
这里只控制相对熵密度，不控制迹距离。

另以罚项系数的凸割线证明，其实际平均能量贡献满足
\[
\sup_{\beta\in I}\frac1N\sum_{n=N}^{2N-1}
\frac{c n^{-a}\langle\mathcal C_n\rangle_{\widehat\rho_n}}{n^2}
\le C N^{-\gamma_a}.
\]
用温度凸割线的积分版本，而不是交换求导与极限，再得到
\[
\frac1N\sum_{n=N}^{2N-1}\int_I
\left|
\frac{\langle H_{n,m}^{\rm amb}\rangle_{\widehat\rho_n}}{n^2}
-E_{n,m}(1/\beta)
\right|d\beta
\le C N^{-\gamma_a/2}.
\]
熵密度也有同阶积分均值界。故对几乎每个固定温度，原相互作用能量在两种 Gibbs 态中的差沿自然密度一秩集合趋零。

**没有**由此推出所有整数秩的能量差趋零、每个温度的能量极限、非 singlet 概率消失或同秩 Gibbs 态趋近。压力上下包络相同，也仍可能是两个不同的值。

完整推导见 [casimir-pressure-envelope.md](work/casimir-pressure-envelope.md)。

## 依赖与下一目标

本批关键继承项是源带荷 moment-screen 恢复定理及有界补秩连续模。它们的上游几何证明没有重新认证。所用实际热预算仅来自初等 ambient 振子上界、一个不变 Gaussian 下界，以及此前径向加权估计的算符部分；**不需要长篇广延热覆盖或 dilute-block 下界，也不限制为足够低温**。所有量词仍先固定严格正质量，常数不一致于 \(m\downarrow0\)。

Casimir 能量罚项本身是已有工具；正文注明 Halimeh–Lang–Hauke 的 primary-source 背景，未从该文导入任何 BFSS 大秩定理。本批新增的是趋零系数下真实 Gibbs 态的筛选、次线性补秩热迹比较，以及由此推出的全秩压力包络和密度一热力学关系。

本批为解析推进，没有新增算例、参数扫描、旧脚本重跑、子智能体独立复核或形式验证。前十二批仍有效的结论及其原有来源等级保留。

下一实质目标可直接落在
\(H_{N,m}^{\rm amb}+cN^{-a}\mathcal C_N\)
这个明确的无 singlet 支持限制的算符家族上：证明其固定参数压力收敛，或建立匹配的低温压力渐近。后者在第十二批桥接定理的原有条件下可传回原模型的领先能量系数，但该渐近尚未得到。每个所需固定温度的全序列能量极限、随后的零质量能量极限，以及目标 \(t^{14/5}\) 系数，仍未解决。

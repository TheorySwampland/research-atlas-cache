# BFSS 低能谱压缩与半占据限制核

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 实际 Gibbs 局域化、费米占据数屏障、低能子空间的统一谱传输，以及剩余限制核的显式构造。  
**状态：** 四批推导及模型校准完成；原始命题仍未解决，新增结果尚未经独立复核。  
**当前结论：** 占据数边缘的指数排除已提升为整个低能子空间上的算符范数估计，并得到保留重数的指数小谱误差；但全部八种费米子均半占据时，仍存在 \(\exp[(1.84795\ldots-o(1))N^2]\) 维的限制核，其玻色占据仅为 \(N\)。真正的跨秩相互作用比较仍缺失。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保持原 Hamiltonian、耦合 \(g_N^2=1/N\)、正标量质量、完整普通 singlet 迹和能量零点。原题依次要求 \(N\to\infty\)、\(m\downarrow0\)、\(t\downarrow0\)，以及
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}.
\]
辅助压缩、试探空间和质量路径均不改变这个题面。

只读源：[bfss-low-temperature-energy-2@1047166](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2)。本批核对源 main，仍是该快照。缓存起始读取头为 `8f42b6d47354b8a884c09c5aeef94debb59a4a38`，本尝试入口仍为第三批版本。只修改本尝试，不修改源仓库、题面或其它问题。

前三批提交为 [df64c7a](https://github.com/ACACIA0047/research-cache/commit/df64c7a7de067fdbc229ef9a375953c70922e004)、[a04c5fa](https://github.com/ACACIA0047/research-cache/commit/a04c5fa0f083d9b6d4fc67241b924589ee3d0a31)、[9df9425](https://github.com/ACACIA0047/research-cache/commit/9df94255a8bd736242d0dd2c61dc19ba066ade07)。[第三批完整入口](https://github.com/ACACIA0047/research-cache/blob/9df94255a8bd736242d0dd2c61dc19ba066ade07/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留此前的常数与量词；所有证明文件继续保留。

## 第四批：统一低能谱比较

记
\[
g=(27/16)e^{-6},\quad K=\lfloor gm^2N^2/4096\rfloor,\quad
\delta=2^{-K},\quad S=\mathbf1_{[0,gN^2/2]}(H),
\]
\[
Q=\prod_{j=1}^8\mathbf1_{\{K<n_j<N^2-1-K\}},\qquad
C=H|_{Q\mathcal H}^{\rm form}.
\]
此前逐个本征态的尾界，不能通过简单求和直接成为整个低能子空间上的范数界，否则会损失低能态数。本批使用有隙比较算符的 Sylvester 方程，在 \(S\mathcal H\) 上直接闭合与此前相同的递推。所得估计还控制被删除分量的形式范数。

对 \(0<m\le1\)、\(K\ge3\)，存在等距映射 \(U:S\mathcal H\to Q\mathcal H\)，满足
\[
\|U-\iota_S\|\le8\delta,\qquad
\|CU-U(H|_{S\mathcal H})\|\le\eta_{N,m},
\]
\[
\eta_{N,m}=\frac{16\sqrt{6g}}mN^2\delta+32gN^2\delta^2.
\]
因此，按重数排列的每个低能级满足
\[
\boxed{\lambda_j(H)\le gN^2/2
\ \Longrightarrow\ 
0\le\lambda_j(C)-\lambda_j(H)\le\eta_{N,m}.}
\]
另得到移位能量阈值下的计数函数夹逼、对应低能部分热迹比较，以及显式时间范围内的动力学误差。没有假定低能级之间存在谱隙，也没有把压缩子空间误当成原 Hamiltonian 的不变子空间。

这些新谱结论只采用前三批已证明并注明来源的算符估计，**不依赖广延热覆盖或 dilute-block 压力下界**。它们仍是同秩的受控压缩，不是跨秩映射。详见 [spectral-bulk-equivalence.md](work/spectral-bulk-equivalence.md)。

## 第四批：半占据区的大核

取 \(d=N^2-1\)、\(r=\lfloor d/2\rfloor\)，令
\[
\mathscr S_N=\big[(\Lambda^r\mathfrak{sl}_N\mathbb C)^{\otimes8}\big]^{SU(N)}.
\]
利用自对偶性、重数平方恒等式与保留阶乘分母的 Weyl 维数估计，证明
\[
\dim\mathscr S_N\ge
\frac{\binom dr^8}{(8N)^N9^{N(N-1)}e^{3N^2/2}}
,\qquad
\liminf_{N\to\infty}N^{-2}\log\dim\mathscr S_N\ge c_*,
\qquad c_*=8\log2-\log9-3/2>1.8479.
\]
最后的指数表述只表示下界，不声称精确增长率。

将第一玻色矩阵的行列式创建算符作用于频率一 Gaussian，得到归一化向量 \(\phi_{\det}\)。于是
\[
\mathcal K_N^{\rm mid}=\phi_{\det}\otimes\mathscr S_N
\subset Q\mathcal H_{\rm phys}\cap\ker R_{N-1}^{\rm sl}.
\]
全部种类均为中间占据，玻色总占据仅为 \(N\)；\(N\ge4\) 时也没有任何单种类超出目标外幂容量。完整 Hamiltonian 的试探压缩精确为
\[
\boxed{
P_{\mathcal K}HP_{\mathcal K}
=\left[\frac{45+9m^2}{4}(N^2-1)+\frac{9+m^2}{2}N\right]P_{\mathcal K}.
}
\]
相较同一费米家族配普通 Gaussian，行列式关系只增加 \((9+m^2)N/2\) 的试探能量。

这说明仅凭占据数、维数或 \(o(N^2)\) 玻色次数，仍不能消除剩余核。**该空间的试探能量密度远高于上述低能谱窗口，因此不据此声称低温 Gibbs 权重大，也不构成原题反例。** 详见 [middle-occupation-kernel.md](work/middle-occupation-kernel.md)。

## 保留结果与证据边界

第一批给出实际 Gibbs 空间指数矩及 \(R\sqrt N/m\) 的充分硬壁尺度；采用源广延热迹定理后，在明确质量窗口内得到压力、态、能量与标量矩的指数小误差。第二批给出全占据扇区的全温压力删除、特定低温实际权重，以及几乎所有固定质量处的实际半径集中。第三批将端点排除扩展到宽度 \(K\) 的近空/近满带，并在已注明的热迹上下界前提下证明低温压力、Gibbs 态与规范化能量的指数压缩。前三批完整依赖不因本批的纯谱结果而被撤销或升级。

本批新增证明没有使用子智能体独立复核，也不是形式证明。外部文献仅核对物理规范与标准表示论恒等式，不用数值或全息预测替代原题证明。

## 证明入口

当前入口为 [统一谱传输](work/spectral-bulk-equivalence.md) 与 [半占据大核](work/middle-occupation-kernel.md)。前批论证依次见 [空间尾](work/gibbs-radius-tail.md)、[硬壁压力](work/dirichlet-pressure-transfer.md)、[能量窗口](work/energy-window-transfer.md)、[内部核](work/interior-kernel-obstruction.md)、[自旋压缩](work/balanced-spin-compression.md)、[全温压力删除](work/extreme-sector-pressure-deletion.md)、[玻色能隙](work/bosonic-compression-gap.md)、[低温端点权重](work/low-temperature-extreme-weight.md)、[半径集中](work/mass-averaged-radius-concentration.md)、[占据数屏障](work/occupation-barrier.md)、[占据 bulk 热力学](work/occupation-bulk-transfer.md) 和 [前批来源记录](work/source.md)。

## 校准

新增 [脚本](script/check_spectral_bulk.py) 与 [运行记录](output/spectral-bulk-verification.json)。运行命令：

~~~bash
uv run --no-project --offline python script/check_spectral_bulk.py
~~~

使用 NumPy 2.3.5。24 个正块带状模型中的 120 个整谱投影递推均通过，形式恒等式残差小于 \(5\times10^{-15}\)，交织恒等式残差小于 \(1.8\times10^{-14}\)。精确字符计算得到八种类中央占据 singlet 维数：\(N=2\) 时为 91，\(N=3\) 时为 6275420928。另验证 199 个 Weyl 分母界、500 组精确有理数常数，以及 \(N=2,3,4\) 的稀疏行列式 Fock 向量、限制消失和完整试探能量，最大能量残差小于 \(3\times10^{-14}\)。

这些是解析推导的代数与模型校准，不是 BFSS Gibbs 模拟、独立认证或目标系数证据。前三批未修改的校准没有重复运行。

## 尚未闭合

固定小质量的全序列大秩能量极限、随后的零质量能量极限，以及 \(t^{14/5}\) 渐近和精确系数均未证明。

本批把低能谱完整保留在 occupation bulk 中，同时明确其代数核仍然很大。下一关键目标是对这个 bulk 构造真正的跨秩传输或热替代，并控制正交归一化后的完整相互作用；不能把本批的同秩谱等价当作该步骤已完成。

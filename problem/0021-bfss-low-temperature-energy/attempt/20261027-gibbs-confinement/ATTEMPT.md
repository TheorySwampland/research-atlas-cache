# BFSS 高占据尾部与有限 Fock 秩归约

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 控制完整低能子空间的高玻色占据尾部，以固定的广延 Fock 截断保留实际热力学，并消除跨秩迭代中的固定截断误差累积。  
**状态：** 第六批推导及模型校准完成；原题仍未解决，新证明尚未经独立复核。  
**当前结论：** 每个固定正质量和紧正逆温区间，都有一个与秩无关的充分截断系数，使玻色占据不超过 \(KN^2+O(1)\) 的有限 singlet 矩阵，以 \(e^{-cN^{3/2}}\) 型误差保留完整压力、Gibbs 态和规范化能量。新热力学证明仅用初等振子上下界，不依赖此前的广延热覆盖或 dilute-block 定理。有限矩阵之间的跨秩相互作用比较仍缺失。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保持原 Hamiltonian、耦合 \(g_N^2=1/N\)、正标量质量、完整普通 singlet 迹、能量零点，以及先 \(N\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。目标仍为
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}.
\]
本批辅助截断并不表示这些极限已经存在。

只读源为 [bfss-low-temperature-energy-2@1047166](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2)。本批读取源 main，仍为此快照；缓存起始头为 `b9088d9e1230e2e7b902200e4b7806a9d01c6478`，本尝试仍是第五批版本。重新读取仓库指南、尝试规则及直接相关的 Galerkin 来源，只修改本尝试目录。

前五批提交为 `df64c7a`、`a04c5fa`、`9df9425`、`f62d90a`、`0e38ab2`。[第五批完整入口](https://github.com/ACACIA0047/research-cache/blob/0e38ab20fe43899500edf0591f818de503b4a1e6/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留此前的常数、来源、量词及索引。所有旧证明文件继续保留。

## 第六批：高玻色数的整谱尾界

记 \(\mathcal N=T+W-9(N^2-1)/2\)、\(W=N|X|^2/2\)、\(P_j=\mathbf1_{\{\mathcal N\le j\}}\)。保留完整 Yukawa 耦合的初等估计给出
\[
H_{N,m}\succeq\frac{m^2}{2}\mathcal N-\frac{32}{m^2}N^2,
\qquad
\|H_{N,m}P_j\|\le\frac{128(j+N^2)^2}{N},
\qquad 0<m\le1.
\]
原算符在玻色数上的带宽为四。对高占据部分采用随占据数变化的平方根指数权重，控制共轭算符的实部，再在有限截断中解 Sylvester 方程。估计与外截断及低能态数无关；以 Hermite 形式核和 Ritz 收敛去除外截断。

对任意固定能量密度 \(e\ge0\)，设
\[
\alpha=m^2/2,\quad\gamma=32/m^2,\quad\tau=m/128,
\quad\kappa=1+2(\gamma+e+2)/\alpha,
\]
\[
L=\lceil(2\kappa+3)N^2\rceil+4,
\quad c_\kappa=\tau(\sqrt2-1)\sqrt{\kappa+2},
\quad r_N=384(\kappa+2)^2N e^{-c_\kappa N^{3/2}}.
\]
得到整个低能谱子空间上的估计
\[
\boxed{
\|\mathbf1_{\{\mathcal N\ge L-4\}}\mathbf1_{[0,eN^2]}(H_{N,m})\|
\le\min\{1,r_N\}.
}
\]
额外四级保护带使 Ritz 能量误差含两个小尾因子。若 \(C=P_LHP_L\)、\(M_L=128(L+N^2)^2/N\)，则在 \(r_N<1\) 时，每个 \(\lambda_j(H)\le eN^2\) 都满足
\[
0\le\lambda_j(C)-\lambda_j(H)
\le\frac{(M_L+2eN^2)r_N^2}{1-r_N^2}.
\]
重数保留，没有把逐本征态界直接求和，也没有假定低能级之间有谱隙。证明见 [high-number-spectral-tail.md](work/high-number-spectral-tail.md)。

## 第六批：固定有限截断保留实际热力学

对每个固定 \(0<m\le1\) 和紧区间 \(I\Subset(0,\infty)\)，可选取一个充分大的固定 \(K=K(m,I)\)，使
\[
C_N=H_{N,m}|_{P_{\lceil KN^2\rceil+4}\mathcal H_{\rm phys}}
\]
在充分大秩下、\(\beta\in I\) 一致满足
\[
\begin{aligned}
0\le N^{-2}(\log Z_H-\log Z_C)&\le C_0e^{-cN^{3/2}},\\
\|\rho_H-\rho_C\|_1&\le C_0e^{-cN^{3/2}},\\
N^{-2}|\langle H\rangle_{\rho_H}-\langle C_N\rangle_{\rho_C}|
&\le C_0e^{-cN^{3/2}}.
\end{aligned}
\]
这里 \(\rho_C\) 在补空间上延拓为零，所有原费米态均保留。投影在整个温度区间上固定。非有界能量仍通过邻近温度的凸割线单独证明。

所需实际热迹上界直接来自频率为 \(m/\sqrt2\) 的比较振子，下界来自一个规范不变 Gaussian 试探向量。因此这项新结论在任意固定正温度成立，且不依赖此前长篇热覆盖或 dilute-block 下界。代价是截断系数及常数不一致于 \(m\downarrow0\)。

相较旧来源的 \(C_{m,I}(1+\log K)/K\) 误差，本批无需再令 \(K\to\infty\)。在任一充分大固定 cutoff 下，完整压力、能量与各自有限矩阵量具有相同的秩上下极限。新增截断误差沿几何秩序列可求和，因而不会在假设的二倍、三倍秩迭代中累积成固定损失。**这只是移除了截断误差障碍，尚未证明所需的二倍或三倍跨秩不等式。** 详见 [finite-fock-rank-reduction.md](work/finite-fock-rank-reduction.md)。

## 保留结果与证据边界

前五批的实际空间局域化、费米占据屏障、质量一致的低玻色数屏障、谱压缩、显式限制核以及几乎处处半径集中均保留。它们原有的质量范围、热迹依赖和未解边界没有被本批撤销或升级。

新上端谱屏障需要严格正质量，不能把前批低端屏障的 \(m=0\) 适用性移植过来。有限矩阵维数仍为 \(e^{O_{m,I}(N^2)}\)，不声称数值计算高效。也没有从压力逼近推出其平面极限可微。

## 校准

新增 [脚本](script/check_high_number.py) 和 [运行记录](output/high-number-verification.json)。运行方式：

~~~bash
OPENBLAS_NUM_THREADS=1 uv run --no-project --offline python script/check_high_number.py
~~~

NumPy 2.3.5 下，**414 个参数或模型例子通过**：84 个精确有理数阈值与取整例子、42 个完整列常数例子、192 个平方根权重差分例子、24 个正块带状矩阵及其 72 个热态例子。加权 Sylvester 最大相对残差小于 \(1.2\times10^{-12}\)，保护带 Ritz 恒等式残差小于 \(1.5\times10^{-13}\)，相对熵恒等式残差小于 \(2.6\times10^{-14}\)。

这是常数和有限模型校准，不是相互作用 BFSS 热模拟、同行独立复核、形式证明或目标系数证据。没有调用子智能体进行独立复核；未修改的旧脚本没有重复运行。

## 尚未闭合

固定小正质量下完整序列的大秩能量极限、随后零质量能量极限，以及低温 \(t^{14/5}\) 渐近和精确系数均未证明。

后续核心现在可以放在一个固定广延 Fock 窗口中：构造保留完整相互作用的跨秩热替代或乘法秩传输，控制归一化后的 Hamiltonian 与剩余代数核。有限矩阵归约不是这一跨秩步骤的替代。

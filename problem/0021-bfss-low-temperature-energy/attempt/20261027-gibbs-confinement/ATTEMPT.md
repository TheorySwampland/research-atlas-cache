# BFSS 低玻色占据屏障与热力学压缩

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 从费米占据数局域化推进到玻色占据数；以色 Casimir 控制完整 Yukawa 力，再用有限带宽与加权 Sylvester 方程控制整个低能子空间。  
**状态：** 第五批推导及代数/模型校准完成；原题仍未解决，新结果尚未经独立复核。  
**当前结论：** 证明质量一致、包含 \(m=0\) 的低玻色占据谱屏障。沿用明确的源热迹上下界后，上一批构造的整个半占据行列式大核在实际低温 Gibbs 态中被指数抑制；删除更大的低玻色占据区对压力、态与能量只有 \(\exp(-cN^{3/2})\) 型误差。广延玻色占据区中的剩余核及跨秩比较尚未闭合。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与来源

保持题面规定的 Hamiltonian、耦合 \(g_N^2=1/N\)、正标量质量、完整普通 singlet 迹、能量零点及极限顺序。原题依次要求 \(N\to\infty\)、\(m\downarrow0\)、\(t\downarrow0\)，以及
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}.
\]
任何辅助截断或质量一致估计，都不表示这些极限已经存在。

只读源仍为 [bfss-low-temperature-energy-2@1047166](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2)。本批再次读取源 main，仍为该快照。缓存起始读取头为 `29c46c1fee123aade799faf28af8778f3f232bc3`，本尝试入口仍为第四批版本。只修改本尝试目录，不修改源仓库、题面或其它问题。

前四批提交为 [df64c7a](https://github.com/ACACIA0047/research-cache/commit/df64c7a7de067fdbc229ef9a375953c70922e004)、[a04c5fa](https://github.com/ACACIA0047/research-cache/commit/a04c5fa0f083d9b6d4fc67241b924589ee3d0a31)、[9df9425](https://github.com/ACACIA0047/research-cache/commit/9df94255a8bd736242d0dd2c61dc19ba066ade07)、[f62d90a](https://github.com/ACACIA0047/research-cache/commit/f62d90aebdb428221006664c8e28508fa9620bd8)。[第四批完整入口](https://github.com/ACACIA0047/research-cache/blob/f62d90aebdb428221006664c8e28508fa9620bd8/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留此前的常数、量词和记录；所有证明文件继续保留。

## 第五批：质量一致的低玻色占据屏障

令 \(d=N^2-1\)、\(D=9d\)，采用前批行列式见证所用的频率一振子数
\[
\mathcal N=T+W-D/2,\qquad W=N|X|^2/2,
\qquad P_j=\mathbf1_{\{\mathcal N\le j\}}.
\]
该数不与原 Hamiltonian 对易；投影保留全部费米子及完整 singlet 条件。

将 Yukawa 项写成 \(F=\sum_{I,a}x_I^aJ_I^a\)。本批从伴随外代数的最高权证明
\[
\sum_{I,a}(J_I^a)^2\preceq240N(N^2-1)I,
\qquad
\|FP_j\|\le\sqrt{480(N^2-1)(j+1)}.
\]
这使低占据区的费米相互作用预算不再额外损失一个费米维数因子。与动能的直接振子估计结合，对 \(L=\lfloor N^2/1024\rfloor\)、\(N\ge32\) 得到
\[
P_LH_{N,m}P_L\succeq N^2P_L,
\qquad \|H_{N,m}P_L\|\le128N^3,
\qquad0\le m\le1.
\]
利用原算符在玻色数上的带宽四，对压缩矩阵作指数加权，并保留实部误差的二阶小量，得到：若
\[
k=\lfloor L/2\rfloor,\qquad
S=\mathbf1_{[0,N^2/2]}(H_{N,m}),\qquad a_*=2^{-20},
\]
则对 \(N\ge256\)、\(0\le m\le1\)，
\[
\boxed{\|P_kS\|\le\min\{1,512N e^{-a_*N^{3/2}}\}.}
\]
这是整个低能子空间的算符范数界，不按本征态数求和。质量零时即使谱子空间无限维也适用，但并不赋予质量零 Gibbs 迹有限性。

对正质量，将原算符压缩到 \((1-P_k)\mathcal H\)，再经极分解构造等距传输，得到每个 \(\lambda_j(H)\le N^2/2\) 的低能级（保留重数）满足
\[
0\le\lambda_j(C)-\lambda_j(H)
\le\frac{(128N^3+3N^2/2)\varepsilon_N^2}{1-\varepsilon_N^2},
\qquad\varepsilon_N=512N e^{-a_*N^{3/2}}<1.
\]
这仍为同秩谱比较。上述新谱推导不依赖源广延热覆盖、dilute-block 下界或前批十四实费米压缩能隙。完整证明见 [boson-number-barrier.md](work/boson-number-barrier.md)。

## 第五批：实际 Gibbs 权重及能量传递

沿用源记录中的广延热迹上界与 dilute-block 正压力下界，存在有限 \(\beta_b\)：对任意紧 \(I\Subset(\beta_b,\infty)\)，存在 \(m_0(I)>0\)，使每个固定 \(0<m<m_0(I)\) 在充分大秩下、\(\beta\in I\) 一致满足
\[
\operatorname{Tr}(P_k\rho_H)
\le2^{18}N^2e^{-2a_*N^{3/2}}+e^{-N^2/2},
\]
\[
\begin{aligned}
0\le N^{-2}(\log Z_H-\log Z_C)&\le C_{m,I}N^2e^{-a_*N^{3/2}},\\
\|\rho_H-\rho_C\|_1&\le C_{m,I}N^2e^{-a_*N^{3/2}/2},\\
N^{-2}|\langle H\rangle_{\rho_H}-\langle C\rangle_{\rho_C}|
&\le C_{m,I}N^2e^{-a_*N^{3/2}/2}.
\end{aligned}
\]
压力比较使用前批投影变分引理，但新投影的交叉能量由有界列 \(HP_k\) 直接控制；能量再次通过邻近温度上的凸割线证明，而不是由迹范数推断。

前批构造的半占据行列式核具有至少 \(\exp[(1.84795\ldots-o(1))N^2]\) 的维数，但其玻色占据恰为 \(N\)。当 \(N\ge2048\) 时，整个试探空间均包含于 \(P_k\)，所以其实际低温概率也满足上述界。此前的代数维数及试探能量公式保持不变；本批补上的是其真实热权重，而非从试探能量猜测热权重。

热力学结论仍以源上下界为前提，且保持先固定小质量、再取大秩的量词。没有由质量一致的谱结论推出任意对角质量路径的热极限。详见 [boson-bulk-transfer.md](work/boson-bulk-transfer.md)。

## 保留结果

前四批的实际空间指数矩、逆质量硬壁、费米占据边缘排除、低能谱压缩、几乎所有固定质量处的半径集中，以及显式大核构造均保留。它们的原有条件、来源等级和未解边界不因本批而撤销或升级。

当前证明入口为 [低玻色数屏障](work/boson-number-barrier.md) 与 [实际热力学传递](work/boson-bulk-transfer.md)。相关前批入口为 [半占据大核](work/middle-occupation-kernel.md)、[费米 bulk 谱比较](work/spectral-bulk-equivalence.md)、[费米占据屏障](work/occupation-barrier.md)、[投影热力学传递](work/occupation-bulk-transfer.md) 和 [来源记录](work/source.md)。完整前批索引见上方固定提交的第四批入口。

## 校准与证据边界

新增 [脚本](script/check_boson_barrier.py) 与 [运行记录](output/boson-barrier-verification.json)。在尝试目录运行：

~~~bash
OPENBLAS_NUM_THREADS=1 uv run --no-project --offline python script/check_boson_barrier.py
~~~

本次环境为 NumPy 2.3.5、SciPy 1.17.0。新增 **2120 个代数/模型例子通过**：5 个伴随外代数 Casimir 例子（最大 Fock 维数 4096）、21 个振子截断例子、2022 个秩的精确有理数常数检查、24 个整谱子空间加权 Sylvester/极分解/Ritz 比较例子、48 个实际矩阵组的点态四次势范数检查。Casimir 最大误差小于 \(3\times10^{-14}\)，加权 Sylvester 残差小于 \(2.4\times10^{-14}\)。

这些检查不是相互作用 BFSS 热模拟、独立同行复核、形式证明或原题系数证据。没有调用子智能体进行独立复核；未修改的前批脚本没有重复运行。标准带状矩阵衰减思想的来源已注明，新加权子空间证明在正文中自含给出。

## 尚未闭合

固定小正质量的全序列大秩能量极限、随后的零质量能量极限，以及低温 \(t^{14/5}\) 渐近和精确系数均未证明。

当前障碍进一步集中到：费米占据位于中间区、玻色占据为 \(O(N^2)\) 时，仍可能有热力学重要的限制核。行列式乘上高阶创建多项式即可留下这类代数关系。本批未证明整个核可删，也未构造真正的跨秩等距映射；仍需控制完整相互作用的跨秩传输或热替代。

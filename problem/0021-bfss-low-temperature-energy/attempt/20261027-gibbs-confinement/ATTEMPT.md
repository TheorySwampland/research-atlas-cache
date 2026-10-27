# BFSS 实际 Gibbs 局域化与费米占据数屏障

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 实际 Gibbs 空间局域化、费米限制核的相互作用控制、占据数有限带宽递推及热力学传递。  
**状态：** 三批推导和校准完成；原始命题仍未解决。  
**当前结论：** 从全占据端点推进到宽度 \(K=\lfloor gm^2N^2/4096\rfloor\) 的近空、近满占据带。低能本征态在这些带中的权重指数衰减；沿用明确列出的源热迹上下界后，删除八个种类的全部这些带，对压力、实际 Gibbs 态及规范化能量均只有指数小误差。完整限制核与跨秩比较尚未闭合。

开始日期：2026-10-27（Asia/Shanghai）。接续日期：2026-10-28（Asia/Shanghai）。

## 题面与接续

保持原 Hamiltonian、耦合 \(g_N^2=1/N\)、正标量质量、完整普通 singlet 迹和能量零点。原题要求先 \(N\to\infty\)，再 \(m\downarrow0\)，最后 \(t\downarrow0\)，并证明
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}.
\]
辅助截断不改变这个题面，也不被当作上述极限已经存在。

只读源为 [bfss-low-temperature-energy-2@1047166](https://github.com/ACACIA0047/bfss-matrix-model/tree/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy-2)。第三批重新读取源 main，仍为该快照；缓存起始读取头为 `499f1ec7697b2d9cb43e71c922b02bf4924bd56e`，本尝试文件仍与第二批一致。只修改本尝试目录，不修改题面、源仓库或其它问题。

首批发布为 [df64c7a](https://github.com/ACACIA0047/research-cache/commit/df64c7a7de067fdbc229ef9a375953c70922e004)，第二批发布为 [a04c5fa](https://github.com/ACACIA0047/research-cache/commit/a04c5fa0f083d9b6d4fc67241b924589ee3d0a31)。此前的 [完整入口](https://github.com/ACACIA0047/research-cache/blob/a04c5fa0f083d9b6d4fc67241b924589ee3d0a31/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留两批的详细常数与比较；证明文件均继续保留。

## 第三批：占据带的指数排除

### 算符结论

令 \(d=N^2-1\)、\(W=N|X|^2/2\)、\(g=(27/16)e^{-6}\)。每个复伴随费米种类由一条 \(\Gamma^9\) 正本征方向和一条负本征方向配成，记其占据数为 \(n_j\)。将该种类的 Yukawa 耦合记为 \(D\)，保留其余十四实费米子的比较算符记为 \(G\)。

本批明确补足了 **ambient retained module** 的适用范围：带有少量粒子或空穴的物理 singlet，其余费米因子未必自身是 singlet，不能只引用 retained-singlet 的能隙。利用未施加 Gauss 约束前的自旋求和超荷恒等式，同一平衡自旋计算给出
\[
G\succeq gN^2+m^2W.
\]
设 \(P_k\) 是某一种类的“至多 \(k\) 粒子”或“至多 \(k\) 空穴”投影。完整 CAR 估计给出
\[
\|D(X)P_k\|^2\le64(k+2)W(X),\qquad
P_kD=P_kDP_{k+2}.
\]
于是原 Hamiltonian 的每个归一化本征态，在 \(E\le gN^2/2\) 时满足
\[
\|P_k\psi_E\|^2
\le\frac{256(k+2)}{gm^2N^2}\|P_{k+2}\psi_E\|^2.
\]
取 \(K=\lfloor gm^2N^2/4096\rfloor\)，迭代 \(K\) 次得到
\[
\boxed{\|P_K\psi_E\|^2\le4^{-K}.}
\]
这一步不依赖源仓库的广延热覆盖或 dilute-block 下界；它控制的是原算符本征态，不是冻结振子。

### 实际热力学结论

沿用 [source.md](work/source.md) 和新证明中逐项列出的广延热迹上界、dilute-block 正压力下界。存在有限 \(\beta_*\)，对任意紧区间 \(I\Subset(\beta_*,\infty)\)，存在 \(m_0(I)>0\)：每个固定 \(0<m<m_0(I)\) 下，充分大秩时在 \(\beta\in I\) 一致成立
\[
\operatorname{Tr}[(1-Q)\rho_H]
\le16(4^{-K}+e^{-N^2/2}),\qquad
Q=\prod_{j=1}^8\mathbf1_{\{K<n_j<d-K\}}.
\]
将原算符压缩到 \(Q\mathcal H_{\rm phys}\)，得到 \(C\)。写
\(\alpha_m=(g\log4/4096)m^2\)，则
\[
\begin{aligned}
0\le N^{-2}(\log Z_H-\log Z_C)&\le C_{m,I}e^{-\alpha_mN^2/4},\\
\|\rho_H-\rho_C\|_1&\le C_{m,I}N e^{-\alpha_mN^2/8},\\
N^{-2}|\langle H\rangle_{\rho_H}-\langle C\rangle_{\rho_C}|
&\le C_{m,I}N e^{-\alpha_mN^2/8}.
\end{aligned}
\]
能量另经邻近温度上的凸割线证明，没有从迹范数接近直接推断非有界能量接近。投影不随温度变化。

从秩 \(N\) 限制到 \(N-1\) 时，单个种类的所有超出目标外幂容量的态满足 \(d-n_j\le2N-2\)。固定正质量下最终有 \(K\ge2N-2\)，所以本批覆盖了**全部这种超容量扇区**，而不只是原先全占据端点。低占据处的张量关系和玻色迹恒等式造成的限制核仍未被排除。

质量依赖的带宽只是充分估计，常数未优化。热力学结论保留先固定小正质量、再取全秩序列的量词；没有从继承的压力下界推出任意对角质量路径上的结论。

证明见 [occupation-barrier.md](work/occupation-barrier.md) 与 [occupation-bulk-transfer.md](work/occupation-bulk-transfer.md)。

## 前两批的保留结果

首批证明原 Gibbs 态的实际空间指数矩，并将充分硬壁半径改进为 \(R\sqrt N/m\)。采用源广延热迹定理后，在 \(e^{-\eta N}\le m\le1\) 的窗口内得到压力、迹范数、能量及固定次调节项矩的指数小截断误差。旧单元已有固定质量的实际硬壁归约，本尝试不重复认领该方法。

第二批证明，任意固定正温度和正质量下，删除一个或八个全占据种类扇区的规范化压力成本为 \(O_{m,I}(N^{-1})\)。这项全温度结果仍然保留；第三批的指数结果只在规定的低温、小质量区域成立。第二批还给出实际半径方差的对数质量积分界：每个固定温度下，几乎所有固定正质量处的规范化半径沿全秩序列自平均，但中心仍可依赖秩。

## 证明入口

| 文件 | 内容 |
| --- | --- |
| [gibbs-radius-tail.md](work/gibbs-radius-tail.md) | 截断 Agmon 权重、实际指数矩与半径尾 |
| [dirichlet-pressure-transfer.md](work/dirichlet-pressure-transfer.md) | 空间硬壁的 entropy–IMS 与相对熵传递 |
| [energy-window-transfer.md](work/energy-window-transfer.md) | 质量窗口内能量和标量矩传递 |
| [interior-kernel-obstruction.md](work/interior-kernel-obstruction.md) | 空间局域化本身不能删除的内部大核见证 |
| [balanced-spin-compression.md](work/balanced-spin-compression.md) | 空/满压缩、CAR 非对角界、平衡超荷平方 |
| [extreme-sector-pressure-deletion.md](work/extreme-sector-pressure-deletion.md) | 全温度的全占据扇区压力删除 |
| [bosonic-compression-gap.md](work/bosonic-compression-gap.md) | 显式玻色能隙和十四实费米压缩 |
| [low-temperature-extreme-weight.md](work/low-temperature-extreme-weight.md) | 第二批端点权重的多项式界与源热输入 |
| [mass-averaged-radius-concentration.md](work/mass-averaged-radius-concentration.md) | 实际半径的几乎处处全序列集中 |
| [occupation-barrier.md](work/occupation-barrier.md) | 近空/近满占据带的有限带宽递推与指数权重 |
| [occupation-bulk-transfer.md](work/occupation-bulk-transfer.md) | 占据数 bulk 的压力、Gibbs 态及能量传递 |
| [source.md](work/source.md) | 前两批的源版本、继承边界与验证记录 |

## 校准与证据边界

在尝试目录运行：

~~~bash
uv run --no-project --offline python script/check_confinement.py
uv run --no-project --offline python script/check_compression_and_response.py
uv run --no-project --offline python script/check_occupation_barrier.py
~~~

前两批保留 1095 个局域化检查与 55 个压缩/响应模型例子。本批未因文件未变而重新运行它们。

新增脚本使用 NumPy；记录运行版本为 2.3.5。新增 **2156 项检查通过**：24 个有限 Fock 系数矩阵及 192 个粒子/空穴投影检查、495 个精确有理数递推积检查、1400 个正 Jacobi 模型本征向量递推检查、45 个不对易 Gibbs 压缩例子。见 [校准脚本](script/check_occupation_barrier.py) 和 [运行记录](output/occupation-barrier-verification.json)。

这些是代数、常数及模型校准，不是 BFSS 模拟、独立同行复核或形式证明。第三批没有使用子智能体独立复核。热力学应用继续以源广延热上界及 dilute-block 下界为明确前提；新算符递推、投影变分引理与能量传递的论证写在新文件中。

## 尚未闭合

原题所需的固定小质量全序列大 \(N\) 能量极限、随后的零质量能量极限，以及低温 \(t^{14/5}\) 渐近和精确系数，均未由本批推出。

接续重点是：占据数 bulk 内剩余限制核的热贡献，及完整 singlet Hamiltonian 在跨秩映射下的双侧比较。旧源已有单侧相对秩连续模；局部连续性、半径自平均和本批指数截断都不能单独选出唯一平面极限。

# 接近线性秩差的双向压力比较

## 结论

固定正质量 $m$ 和正紧逆温区间 $I$。记 $L_n=\log(en)$，$p_n=n^{-2}\log Z^s_{n,m}(\beta)$。本批纸面推导给出
$$
\boxed{\quad
 r_n=o(n/L_n^{171})\quad\Longrightarrow\quad
 \sup_{\beta\in I}|p_{n+r_n}-p_n|\longrightarrow0 .
\quad}
\tag{1}
$$
特别地，对任意固定 $\delta>0$，所有 $0\le r_n\le n^{1-\delta}$ 都适用。没有假定任何热压极限，也没有假定此前提出的动能小量 $M$，或假定实际位置具有量子扩张隙。带荷与物理热迹的同一秩结论为
$$
\boxed{\quad
 \lambda_n/L_n^{171}\to\infty
 \quad\Longrightarrow\quad
 \sup_{\beta\in I}\frac1{n^2}\log
 \frac{\operatorname{Tr}_{\rm amb}e^{-\beta(H^{\rm amb}_{n,m}+\lambda_n\mathcal C_n/n)}}
      {Z^s_{n,m}(\beta)}
 \longrightarrow0 .
\quad}
\tag{2}
$$
这包括 $\lambda_n/n=c n^{-b}$ 的每个固定 $c>0,\ b<1$。此处只主张压力结论。此前[实矩阵字](real-word.md)在更窄秩差范围给定量双向谱计数及不同的显式收敛速率。

## 主比较

设 $\rho_n$ 为环境态，按[自旋求和的正性](moving-parameter.md)其能量非负。若期望 $\le C n^2$，且
$$
 z_n:=n^{-3}\operatorname{Tr}\rho_n\mathcal C_n,\qquad
 L_n^{171} z_n\longrightarrow0.
$$
则
$$
 \limsup_n \frac{S(\rho_n)-\beta\operatorname{Tr}\rho_n H^{\rm amb}_{n,m}
                            -\log Z^s_{n,m}(\beta)}{n^2}\le0
\tag{3}
$$
对每个 $\beta=\beta_n\in I$ 成立。

证明中，对后六个矩阵添加迹向振子基态，应用[不变相位 (2)–(3)](invariant-phase.md)的混合酉信道。它不降低熵，平均能量增量为 $o(n^2)$，总 Casimir 分布严格不变。由[扰动后的谱隙](phase-volume.md)，新位置的坏概率趋零。用[共轭平均式 (1)](mixing-frame.md)，输入的两个有界化阵列正是[局部扰动](defect-noise.md)中相同的 18 个 Hermitian 字母。两组各占一半的概率及实化微分的收缩性质满足该证明的条件，标签总数按 $37$ 个符号计算。新增迹方向是色平凡的，动能形式在这些方向仍有系数 $1/(2n)$，字母的平方和界用完整 Hermitian 基同样成立。投影回原题时，六个独立迹振子的基态能和热迹对数在比较两端至多增加 $O_{m,I}(1)$。

若取固定 $0<a<1/400$，谱隙阈值为 $\gamma=n^{-164a}/(2L_n^6)$，所需字长 $O(n^{164a} L_n^7)$。于是 $z_n=O(n^{-\delta})$ 先已足够，只需 $164a<\delta$。为得到式 (3) 的对数版本，下面把尺度逐项改为 $n^a=C_* L_n$。取 $C_*$ 为足够大的固定常数，勿与[共轭平均](mixing-frame.md)的字长常数混淆。此时所需字长为 $O(L_n^{171})$。将 $r$ 取为 $\max(1,\lceil n z_n\rceil)$，则 $dr/n\to0$，得 (3)。

### 对数尺度的统一性

记 $s=C_* L_n$。把[检测矩阵](defect-detector.md)至[扰动小球](phase-volume.md)中的 $n^a$ 一律换成 $s$，即
$$
 K=\lceil n/s\rceil,\qquad h=s^{-16},\qquad\tau=s^{-72},
 \qquad t=s^{-82}.
$$
这里是检查各个估计常数的直接代换，不能从每个固定 $a$ 的极限形式直接令 $a\to0$。

* 偏 Fourier 截断的失概率 $O(s^{-1/10})$；球网对数和标架网对数中以 $\log s$ 取代 $a\log n$。标架网的系数为 $2(4+1/2+1/20)$，小球节约的系数至少 $3(4-1/2-1/20)$。低秩修补的秩为 $O(n s^{-2+1/10})$，即使每自由度付 $O(\log n)$ 也可能不够。此处须用真实半径比。修补 HS 半径为 $\sqrt n\,s^{1/20}$，容差为 $\sqrt k\,s^{-4}/30$，比值至多 $C s^{4+1/2+1/20}$，两个标架的算符范数网及中间 HS 网每自由度都只付 $O(\log s)$，总开销为 $o(nk\log s)$。故大维数切口仍成立。
* 驻点和 Poisson 聚合只需 $K/n\to0$、$\sqrt\tau/h,\tau^{1/4}/h\to0$，以及固定的指数截尾 $L=1000\log(en)$。因此活动区的常数与 $s$ 无关，$\operatorname{rank}B\le C K$，$\|dB\|_{2\to2}\le C\sqrt{s L_n}/\tau$。
* [有阻尼标架](bulk-frame.md)中仍有 $\lambda_2\ge0.94\tau$、$\lambda_1\le C \tau K/n$。此时 $d_0=100L_n/\tau$，$d_0\lambda_1$ 未必趋零。取 $C_*$ 足够大，保证 $b_0=e^{-d_0\lambda_1}\operatorname{Tr}R/n\ge0.95$。用 $\|R_0-b_0 I\|_2^2=O(K)$ 代替 $\|R_0-I\|_2^2=O(K)$，$A$ 的单位空间余维仍为 $O(K)$。半长和全长的 Choi 比较、微分和误差界均保持，有限离散的步数仍充分大。
* 相位的归一化能量代价至多 $C(t+s^{-19}L_n^3)=o(1)$。弱谱向量在除前 $2K$ 个指标外的平方质量为 $O(K/n+t/(h L_n^3))=O(1/L_n)$。为保证原证明中的 $k\le4K$，需要这个上界小于 $1/(2(1+\log n))$，可再增大 $C_*$，因为 $K/n\le1/(C_* L_n)+1/n$。两次网的总对数开销 $O(K k\log n)=O(nk)$，仍被 $(C/\sqrt{L_n})^{c n k}$ 吸收。这里使用的是[原始层选](defect-noise.md)，不需要其末节的对数改进。

这就给出上述谱隙与字长尺度。由于 $n/L_n^{171}$ 只在极大的秩下有意义，式 (1) 不作为有限秩数值精度保证。

## Casimir 罚项

取式 (2) 左边分子的 Gibbs 态。令 $\widehat H_n$ 为该罚项算符。$\widehat H_n\ge H^{\rm amb}\ge0$，其热迹介于物理和全环境迹之间，固定质量正紧温区由振子界和不变高斯下界有 $\log\widehat Z_n(\beta/2)\le Cn^2,\ \log\widehat Z_n(\beta)\ge-Cn^2$。割线给 $\operatorname{Tr}\rho_n \widehat H_n\le C n^2$。故 $z_n\le C/\lambda_n$。在 (3) 中减去非负的罚项能量，得到 (2) 的上界，物理子空间直接给下界零。

## 双向角块

升秩与降秩用[两向角块态](two-way-rank.md)的能量、熵预算，各损失 $O(Nr)$。升秩态的 Casimir 已有 $O(N^2r)$。降秩态同样满足该界，可用[上一尝试的角块 Gauss 估计](../../20261027-gibbs-confinement/work/corner-gauss-budget.md)。给出不依赖其长推导的短证，以保持本批可独立核对。

在上秩 $N$ 的物理 Gibbs 态上，令 $P$ 为 Haar 秩 $n=N-r$ 投影，$P_0=P-(n/N)I$。取颜色矩阵形式的 Gauss 生成元，选取 $G=-\mathrm i\sum_i[X_i,p_i]_0-\sum_\alpha(\psi_\alpha\psi_\alpha)_0$，下标零指去除色迹。这里 $p_i$ 为实际动量，不除以 $N$。由 $[t^b,t^c]=i f_{bca}t^a$ 和 $\{\psi_\alpha^b,\psi_\beta^c\}=\delta_{\alpha\beta}\delta_{bc}$ 展开，正是题定的总生成元，标量接触项在去迹时消失。每个色矩阵的迹分量和其余部分对易（费米情形是反对易），故用全矩阵乘积再去迹与先在角块去掉各自迹向相同。对角块生成元，在每个乘积中间插入 $P$、两端压到 $P$ 后去掉角块迹。中间 $P$ 的标量部分恰为 $(n/N)$ 乘完整生成元的角块，湮灭物理输入。因去迹和左右压缩均为收缩，在对 $P_0$ 的二阶矩取平均前可去掉两端投影与去迹。

对任何算符值矩阵乘积 $A P_0 B$ 作用在物理向量 $\phi$ 上，Haar 二矩给
$$
 \mathbb E_P\sum_{ij}\|(A P_0 B)_{ij}\phi\|^2
 \le\frac{nr}{N(N^2-1)}\sum_{ijkl}\|A_{ik} B_{lj}\phi\|^2 .
$$
这只用无迹空间上的各向同性协方差，不交换 $A,B$。费米乘积的和至多 $C N^4$，由 CAR 逐元界。对玻色乘积，按正交基重排该和，所需平均为 $\langle \sum_b p_b |X|^2 p_b\rangle=O(N^4)$，反序仅加标量对易项的 $O(N^2)$。对每个本征向量以 $|X|$ 乘子测试方程，利用形式下界 $T\le H+C_m N^2$（可调整动能常数）、半径二阶矩界和 Gibbs 能量二阶矩 $O(N^4)$ 即得前一估计。原输入共轭不变，固定 $P$ 的 Casimir 期望就是其平均，故为 $O(N^2r)$。

在两个方向套用 (3)，$z\le Cr/n$。对未归一化对数热迹得到双向 $o(n^2)$ 误差；由正质量下的热压绝对界恢复各自的归一化。对任意 $\beta_n\in I$ 均可应用，因此结论在 $I$ 一致，式 (1) 得证。

## 尚缺的尺度

(1) 不保证跨倍秩比较。即使有任意 $r=o(n)$ 的双向连续性，一条 $\sin(\log n)$ 型的有界标量序列也能满足该连续性并且不收敛。这个例子只检验逻辑，和实际 BFSS 热迹无关。式 (2) 也没有引入任何可直接计算的压力极限。

# 排除大维数的近公共不变子空间

本节将[旧稿的宏观不可约性](https://github.com/TheorySwampland/bfss-matrix-model/blob/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-low-temperature-energy/work/gibbs-block-irreducibility.md)改为只用总动能和半径矩的次线性维数版本。以下使用本次 `macro` 子代理的偏 Fourier 论证。结论能用于[共轭平均](mixing-frame.md)的部分谱，但不能排除小秩缺陷。

## 大小和动量截断

在秩 $n$ 的相对空间上，允许任意额外的有限维或可分 Hilbert 系数。取归一化态满足
$$
 \langle |X|^2\rangle\le Cn,\qquad
 \langle\sum_{i,a}p_{ia}^2\rangle\le C n^3.
$$
混态可纯化。固定 $0<\alpha<1/4$，令 $\epsilon=\alpha/20$。记 $k_0=\lceil n^{1-\alpha}\rceil$。以概率 $1-O_C(n^{-2\epsilon})$，同时对所有秩 $k_0\le k\le n/2$ 的正交投影 $P$ 有
$$
 \sum_i\|(I-P) X_iP\|_2^2\ge k n^{-2\alpha} .
\tag{1}
$$
下标 $2$ 为 HS 范数。还可将 $X_i$ 同时替换为谱截断 $D_i=\max(-n^\alpha,\min(X_i,n^\alpha))$，并保持同一结论。本文对截断后的位置不再要求无迹。

事实上 $|X|\le n^{1/2+\epsilon}$ 的失概率至多 $C n^{-2\epsilon}$。把波函数投影到总动量球 $|p|\le T=n^{3/2+\epsilon}$，$L^2$ 误差至多 $C^{1/2}n^{-\epsilon}$。先对所得波函数估计整个坏集的质量，最后一次性用 $L^2$ 三角不等式再平方，故误差不用乘网点数。

固定一投影 $P$，九组非对角块对应实正交坐标维数 $D=18 k(n-k)$。在这些坐标的任意平移球、半径 $M\sqrt k n^{-\alpha}$ 中，总动量截断后波函数的概率至多
$$
 \frac{\operatorname{vol}_D(B_{M\sqrt k n^{-\alpha}})
       \operatorname{vol}_D(B_T)}{(2\pi)^D}
 \le (C_M n^{-\alpha/2+\epsilon})^D .
\tag{2}
$$
常数 $M$ 吸收复跨块与实正交坐标的 $\sqrt2$。对这 $D$ 个坐标作部分 Fourier 反演、Cauchy–Schwarz，再在其余变量中积分即得第一式，第二式用 $D\ge9kn$、$k\ge k_0$。球心可为任一固定矩形九元组。

## 投影与低秩修补

在复 $n\times k$ 等距标架集用算符范数取网，网格 $c n^{-3\alpha/2-\epsilon}$。该集合在同一范数的单位球内，故由体积比可取网点数至多
$$
 (C n^{3\alpha/2+\epsilon})^{2nk}.
$$
标架移动使相应投影的算符范数变化至多两倍网格。球约束内，替换投影在跨块 HS 范数上至多花 $4c\, n^{1/2-3\alpha/2}\le4c\sqrt k n^{-\alpha}$。对 $D_i$ 也有同一界，因为 $\sum_i\|D_i\|_2^2\le |X|^2$。

若截断情形发生失败，原 $X_i$ 的跨块在某个网点上距一组低秩跨块至多 $M\sqrt k n^{-\alpha}$。事实上 $\sum_i\operatorname{rank}(X_i-D_i)\le n^{1-2\alpha+2\epsilon}=o(k)$，这些跨块的总 HS 半径至多 $n^{1/2+\epsilon}$。对每个固定标架，令 $h=\lceil n^{1-2\alpha+2\epsilon}\rceil$，把各修补块写成两个算符范数至多一的等距标架乘一个 HS 半径至多 $n^{1/2+\epsilon}$ 的小矩阵，允许零填充。分别用算符范数网和 HS 网，取每项误差至多 $\sqrt k n^{-\alpha}/30$，所需对数基数 $O(n h\log n)=o(nk\log n)$。所以 (2) 可以用固定球心的并来估计。这一步也包含不截断情形。

对所有标架、修补网点和 $k$ 求和，主指数至多
$$
 [2(3\alpha/2+\epsilon)-9(\alpha/2-\epsilon)+o(1)]nk\log n.
$$
方括号负，得 (1)。该证明不依赖 Gibbs 的正路径表示，特别适用于两向角块比较中的环境态。

## 谱隙的剩余问题

置 $U_i=\exp(i D_i/n^\alpha)$。在 $[-1,1]$ 上标量指数满足 $|e^{ix}-e^{iy}|\ge(\sin 1)|x-y|$，按 $D_i$ 本征基计算 $[U_i,P]$ 即得
$$
 \sum_i\|(I-P) U_i P\|_2^2\ge c k n^{-4\alpha}
 \quad (k_0\le k\le n/2).
\tag{3}
$$
这里单位阵列与 Hermitian 阵列的两个跨块 HS 范数均相等。对 $k<k_0$ 没有此保证。

如另能证明 (3) 在小秩也成立，则[共轭平均](mixing-frame.md)的谱隙至少 $c' n^{-8\alpha}$。为验证这一蕴含，对任一无迹 Hermitian 试探矩阵在其本征基上写权重 $w_{ij}=\mathbb E|U_{ij}|^2$，$U$ 仍包括逆元和恒等步，故 $w$ 对称且双随机。每一至多半数的指标集的出边权至少 $h$ 乘其基数，$h=c''n^{-4\alpha}$。若 $a_i\ge0$ 支撑在至多半数点上，对 $a_i^2$ 的水平集积分有 $\sum_{ij} w_{ij}|a_i^2-a_j^2|\ge2h\sum_i a_i^2$。Cauchy–Schwarz 及 $\sum_{ij}w_{ij}(a_i+a_j)^2\le4\sum_i a_i^2$ 给 $\frac12\sum_{ij}w_{ij}(a_i-a_j)^2\ge (h^2/2)\sum_i a_i^2$。对本征值减去中位数后的正、负部分分别使用，交叉项非负，且移去中位数不减少无迹向量的平方和。得到所述隙，复矩阵分解为两个 Hermitian 部分即可。

当 $\alpha<1/16$ 时，这一补足会使 $r=o(n^{1-8\alpha}/\log n)$ 的比较越过平方根范围。可以用光滑单调谱截断代替折线截断，或逐点使用 Lipschitz 谱函数的弱微分。因为截断到有界区间的实函数在 HS 中是收缩，且 $D_i$ 可有迹，需注意[共轭微分证明](mixing-frame.md)中的 $D_a(U)$ 的迹。该证明只要求均值 $B_a$ 无迹，由逆元配对仍有 $\operatorname{Tr}B_a=0$，其余平方和界只用微分为 HS 收缩。因而该修改不引入额外假设。小秩部分尚待利用 Gibbs 最优性。

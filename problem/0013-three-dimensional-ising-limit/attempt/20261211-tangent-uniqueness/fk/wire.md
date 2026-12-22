# 一条预定路径在大 FK 簇上的实际命中

取三维最近邻临界零场自由态，写 $B_R=[-R,R]^3\cap\mathbb Z^3$、$G(x,y)=\langle\sigma_x\sigma_y\rangle$、$q_R=G(0,Re_1)$、$g_R=\sqrt{q_R}$、$a_R=R g_R$，$R$ 为正整数。用[删点与尺度比较](../../20261211-critical-magnetic-path/paper/scale.tex)的三个输入

$$
 G(x,y)\le q_{|x-y|_\infty},\quad \chi_R=\sum_{x\in B_R}G(0,x)\asymp R^3q_R,\quad
 c(r/R)^{1/2}\le a_r/a_R\le C(r/R)^\gamma\quad(1\le r\le R),\tag{1}
$$

其中 $0<\gamma<1/2$ 固定。第三式左侧用 $\chi_R/\chi_r\le C(R/r)^2$，右侧用反向严格增长 $\chi_r/\chi_R\le C(r/R)^{1+2\gamma}$。

给定 $R$ 个确定站组成的 $S=\{z_1,\ldots,z_R\}$，只须 $|z_i-z_j|_\infty\ge |i-j|$。任何穿过 $R$ 个连续坐标层的格路径，都可在每层任选一站得到这样的表。用 $N_C=|S\cap C|$ 记录各个零场自由 FK 簇的命中数。高矩估计允许在任意删点、删边或降温后的自由图上应用，删去的站不计。

**路径上的高矩。** 对每个 $k>1/\gamma$，

$$
  \mathbb E\sum_C N_C^k\le C_k a_R^k.\tag{2}
$$

**四阶的全历史费用。** 同一记录还满足

$$
 \mathbb E\sum_C N_C^4\le C R\,\mathfrak B_R,\qquad
 \mathfrak B_R=\sum_{x\in B_R}G(0,x)^2.\tag{3}
$$

若 $\mathfrak B_R\le A R^3q_R^2$，(3) 的右侧至多 $C A a_R^4$，不需 $4\gamma>1$。这类尺度的二幂序号有正下密度，前提及证明见[非高斯子列稿](../../20261211-critical-magnetic-path/paper/field.tex)。下方的 (4) 只用 (2)。

**命中位置和体积。** 设 $S\subset B_R$，在全格定义 $X_R=(R^3g_R)^{-1}\sum_{z\in B_R}\sigma_z$。在满足 $-\kappa_4(X_R)\ge d>0$ 的尺度，存在 $c>0$、$L<\infty$ 仅依赖 $d$ 和原模型，使原态及任何包含完整 $B_{LR}$ 的自由子图上的 FK 律均满足

$$
 \mathbb P\!\left(\exists C:\ |C\cap B_{3R}|\ge c R^3g_R,\quad N_C\ge c a_R\right)\ge c.\tag{4}
$$

故即使把路径每层的代表站独立地以概率 $\min(1,1/a_R)$ 保留，打到同一个大簇仍有一致正的概率。(4) 对独立于该 FK 试验的随机站表可条件使用。若先按有源电流揭示路径，再只在余图补自由 FK，则路径上的站已不属于余图，(4) 不能原样套用。

## 高次同簇计数

先证偶数 $k>1/\gamma$。划分指标为 $B$ 个连续区间，长度相差至多一，$B$ 为只依赖 $k$ 及 (1) 常数的大整数。对给定簇记各段命中数为 $n_i$，总数为 $n$。当 $\max_i n_i\ge n/(4k)$ 时有 $n^k\le(4k)^k\sum_i n_i^k$。否则在该簇的 $n$ 个命中中有放回独立抽 $k$ 次，每次排除先前入选区间及其相邻区间后，保留的比例至少 $1/4$。所以 $n^k$ 由 $4^k$ 乘以该簇中区间两两不邻且不同的有序 $k$ 元组数上盖。

令 $T_k(R)$ 为 (2) 左边除以 $a_R^k$ 后，对所有表及自由子图取上确界。$R\ge2B$ 时，上述分开的每组格点相距至少 $R/(2B)$。偶数站同簇概率不超过其 Ising 全矩，因为各簇分别取公平符号后，该矩计数各簇均含偶数枚标记的事件。Wick 配对上界、GKS 与 (1) 使每组概率至多 $C_{k,B}g_R^k$。于是

$$
 T_k(R)\le C_{k,B}+ (4k)^k B C^k (2/B)^{\gamma k}\max_{1\le s\le\lceil R/B\rceil}T_k(s).
$$

取 $B$ 使最后系数小于 $1/2$，初段 $R<2B$ 用 $\sum_C N_C^k\le R^k$ 即得归纳。对一般实 $k>1/\gamma$，下节给出由更高偶数矩下降的方法。

## 按元组直径求和

记 $M_I=\max_C |C\cap\{z_i:i\in I\}|$。任意固定 $p>0$，由已证偶数矩得 $\|M_I\|_p\le C_p a_{|I|}$。在长度至多 $8s$ 的一段 $I$ 内令 $X$ 为该段中同簇且下标相差至少 $s$ 的有序点对数。由 (1) 得 $\mathbb E X\le C a_s^2$。展开 $X^2$，若两对分属不同簇，给定第一簇的完整记录后第二对在剩余自由图连通，概率不超过原图二点。若两对同簇，其总数至多 $M_I^2 X$。故

$$
 \mathbb E X^2\le(\mathbb E X)^2+\mathbb E[M_I^2 X]\le C a_s^4+C a_s^2\|X\|_2,
 \qquad \|X\|_2\le C a_s^2.
$$

对 $k>2$，每簇在全表中的 $N_C^k$ 可由 $C_k N_C^{k-2}$ 乘以其同簇有序点对数上盖，但要保留直径分级，应改用该簇排序后首四分之一和末四分之一的点对。更直接的做法是处理每个有序点对 $i<j$，赋权为 $[1+\#\{l:i<l<j,\ z_l\in C\}]^{k-2}$。对首末四分位点对求和即知，总权加上单点数至少 $c_k\sum_C N_C^k$，常数覆盖不足四点的簇。将 $s\le j-i<2s$ 的点对用 $O(R/s)$ 段长度至多 $8s$ 的区间覆盖，$s$ 取二幂。每段期望权至多 $\mathbb E[X M_I^{k-2}]\le C_k a_s^k$。所以

$$
 \mathbb E\sum_C N_C^k\le C_k\left(R+\sum_{s\le R\ \mathrm{dyadic}}(R/s)a_s^k\right).\tag{5}
$$

这给实数版 (2)。在 $k=4$，$a_s^4/s=s^3q_s^2$ 被 $s/8\le|x|_\infty\le s$ 的平方腿和上盖至常数，由 MMS 下界及定倍比较即得。对小 $s$ 单独用 $G(0,0)=1$，环带重叠次数有界，证明 (3)。还可在 (5) 截取 $s\le\rho R$，控制近距簇记录。

## 预定穿越线与同一枚大簇

先取全空间 FK，置 $m_C=|C\cap B_R|/(R^3g_R)$、$Q=\sum_C m_C^2$。独立簇颜色给

$$
 2\mathbb E\sum_C m_C^4=-\kappa_4(X_R)+3\operatorname{Var}Q\ge d.
$$

同时 $\mathbb E Q^p\le \mathbb E X_R^{2p}\le C_p$ 对正整数 $p$ 由 Jensen 和 Wick 上盖成立。因此小于 $\delta$ 或大于 $A$ 的 $m_C$ 对四次和的平均贡献至多 $C(\delta^2+A^{-2})$。先固定足够小的 $\delta$ 和足够大的 $A$，得 $\mathbb E\sum_{m_C\ge\delta}m_C\ge c_d$。由点计数至少一站 $x_0\in B_R$ 满足 $\mathbb P(m_{C(x_0)}\ge\delta)\ge c'_d g_R$。对每个 $x\in B_R$ 作平移 $x-x_0$，用 $B_{3R}$ 收容所有平移窗，得

$$
 \mathbb P\big(|C(x)\cap B_{3R}|\ge\delta R^3 g_R\big)\ge c'_d g_R.\tag{6}
$$

在含完整 $B_{LR}$ 的自由子图，将其与全格作单调耦合。每个 $x\in B_R$ 所属簇在 $B_{3R}$ 损失的点数均值至多 $C R^3 q_R/L$。确实，在全格先用带源单流的奇边骨架，若它出盒，必首抵某个面，首抵后续腿可由镜像端支付。未出盒的路径权在自由盒中只增。每对 $x\in B_R,y\in B_{3R}$ 的二点差故由六个距 $\gtrsim LR$ 的像端二点之和上盖，(1) 给 $C q_R/L$。等价地可直接用[六面自由盒比较](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-fk-geometry/work/free-box-screen.md)。取 $L$ 足够大，Markov 不等式将 (6) 传给子图，门槛与概率常数均折半。

在实际试验中记 $\mathcal H$ 为达到这一下调体积门槛的簇集。由 (6) 得 $\mathbb E\sum_{C\in\mathcal H}N_C\ge c a_R$；由 $B_{3R}$ 的 $Q$ 矩上界，$\mathbb E|\mathcal H|^p\le C_{p,d}$。所以

$$
 \mathbb E\max_{C\in\mathcal H}N_C\ge c''a_R
$$

可由先在 $|\mathcal H|$ 的大阈值处截断取得，因为 $\|\max_C N_C\|_2\le C a_R$。最大值在空集取零。二阶矩不等式即证 (4)。

## 一枚指定远根，不需要四阶缺口

令 $x$ 为给定格点，$t\ge R$。表 $S$ 的各站到 $x$ 的距离都在 $[c_0t,C_0t]$，$0<c_0<C_0$ 固定。令 $N=|S\cap C(x)|$，再将 $S$ 每站以 $\min(1,1/a_R)$ 的概率独立保留，命中保留站的数量记为 $\tilde N$。则在**一切半径**上有

$$
 \mathbb P(N>0)\ \ge\ \mathbb P(\tilde N>0)\asymp\frac{q_t}{g_R}.                       \tag{7}
$$

此式在全格成立；若 $t=R$，取边长充分大固定倍的自由盒，且 $x,S$ 与盒边相隔充分大固定倍的 $R$，也成立。特别地，任意预先给定的穿盒路径即使每层仅留一站，距该盒 $R$ 的确定站碰到这份记录的自由 FK 概率仍至少 $c g_R$。在[接线臂与 $g_R$ 同阶的半径](../core/wired.md)上，该下界达到任意外接线的上界量级。

取奇数 $k>1/\gamma$，沿用 (2) 的区间分割。对任意长度 $s\le R$ 的连续子段 $I$，记 $N_I=\#\{i\in I:z_i\in C(x)\}$。在任意自由子图上有

$$
    \mathbb E N_I^k\le C_k(q_t/g_s)a_s^k.                          \tag{8}
$$

确实，在长度 $s$ 处若分成 $B$ 段后的命中数不集中，则同样取 $k$ 枚两两分开的标记。连同 $x$ 一共偶数枚，在 Wick 配对中恰有一条腿使用 $x$，故每组同簇概率至多 $C_{k,B}q_t q_s^{(k-1)/2}$，其中 $s\ge2B$。求和贡献至多 $C_{k,B}q_t s^k g_s^{k-1}$。集中时用各子段 (8) 的归纳假设，上盖相对于父段的费用至多 $(4k)^k B C^k(2/B)^{\gamma k}$，还可利用 $g_s/g_{\lceil s/B\rceil}\le1$。选 $B$ 使系数小于 $1/2$，初段用 $N_I^k\le s^{k-1}N_I$ 和 $E N_I\le C s q_t$。这证明 (8)。

在全格，MMS 和定倍比较给 $E N\ge c_1 R q_t=c_1(q_t/g_R)a_R$，大自由盒用六面比较保留此下界。在一阶和 (8) 之间插值得 $E N^2\le C(q_t/g_R)a_R^2$，因而 $E\tilde N\asymp q_t/g_R$ 且 $E\tilde N^2\le C q_t/g_R$，由二阶矩即证 (7)。

若某组尺度上另有 $\mathbb P(N>0)\le C q_t/g_R$，则有高阈值结论

$$
           \mathbb P(N\ge c a_R)\ge c\, q_t/g_R.                      \tag{9}
$$

确实，此时 $E[N\mathbf1_{N<\epsilon a_R}]\le C\epsilon(q_t/g_R)a_R$，余下部分用 (8) 与 Hölder 即得 (9)。特别在 $t=R$ 且所用距离的接线单臂具备上盖时，(9) 适用。只有 (7) 及 (8) 不需要这一额外条件。

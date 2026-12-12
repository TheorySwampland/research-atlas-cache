# 极值固定点的首次退出

依赖 t15m 当前的[有限阶共轭](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)、[局部长度 (5)–(6)](../../20261211-ising-c4-07-radial-comparison/drift/length.md)、[单射与记忆](../../20261211-ising-c4-07-radial-comparison/flow/fixed.md)、[停留段的图表选择](../../20261211-ising-c4-07-radial-comparison/orbit/length.md)。这些均为候选，未在本端独立审核。下文只用固定点附近的长度估计，不假设所有实际切线各有尺度律。

令 $\mathcal K$ 为方差一实际切线紧集，$D_r X=X^{[r]}$，$\mathcal F$ 为其中对全部 $D_r$ 不变的场律。$\alpha(Z),\omega(Z)$ 分别为 $D_r Z$ 在 $r\downarrow0$ 和 $r\to\infty$ 时的聚点集。它们非空紧。

**端点判据。** 假设 $\mathcal F$ 上存在连续实函数 $d_0$，并且每个 $Z\in\mathcal K\setminus\mathcal F$ 满足
$$
 \alpha(Z),\omega(Z)\subset\mathcal F,\qquad
 \sup_{X\in\alpha(Z)}d_0(X)<\inf_{Y\in\omega(Z)}d_0(Y).
 \tag{1}
$$
则在上述候选输入下 C 成立。不要求沿轨道的任何有限时间段上都有单调性。第一项还可放宽到下面证明实际用到的端点性质。

## 原格的一个退出段

由非空性和前提，$\mathcal F$ 非空。选其上一枚 $d_0$ 取最大值的点 $P$。取 t15m 对 $P$ 所用的固定大整数倍率 $b$、局部图表 $j$、编码 $q$ 和能量 $E$。令 $\mu_h$ 为原格 $R_h=R_0 b^h$ 上的磁律，$R_0$ 满足该稿的初始对齐条件。即使有非固定切线，$P$ 也是这条离散列的聚点：将实现 $P$ 的任意正实半径列夹在相邻 $R_h$ 之间，半径比取子列收敛，再用 $P$ 对固定倍率不变。

若 $\mathcal K\ne\{P\}$，$\mu_h$ 也有异于 $P$ 的聚点。否则同一个夹逼给全部实半径都趋于 $P$。取以 $P$ 为心的小球，半径 $\delta$，满足下列条件。

* 闭球内均可使用图表 $j$，其中的固定点可用同一张单射 $q$。
* 对有限原格段在本图表内启动，扣掉固定 $m$ 个初始步后，若所有磁律都在闭球内，则余下条件比落在局部长度邻域。这里正是[一次停留稿的图表论证](../../20261211-ising-c4-07-radial-comparison/orbit/length.md#靠近固定点集的区间)，只用 $P$ 自身的不动性。
* 另一个离散聚点在闭球外。

取 $h_i\to\infty$ 使 $\mu_{h_i}\to P$，令 $k_i>h_i$ 为首次距 $P$ 至少 $\delta$ 的时刻。$k_i-h_i\to\infty$，因为任意固定步数内仍趋于 $P$。取 $\mu_{k_i}\to Z$。由固定倍率换元，对任一 $n\ge1$ 有
$$
      \mu_{k_i-n}\longrightarrow D_{b^{-n}} Z,\qquad
      d(D_{b^{-n}} Z,P)\le\delta .
 \tag{2}
$$
$Z$ 不是固定点。否则 (2) 左端也趋于 $Z$，允许停在 $k_i-1$；下节直接给 $Z=P$，矛盾。证这一点时直接把 $Z$ 看作自己的全部负端聚点即可。

## 负端只能为起点

取任一 $Q$ 为 $D_{b^{-n}}Z$ 的聚点。若 $Z$ 不固定，$Q\in\mathcal F$ 由 (1) 保证；若 $Z$ 固定直接有 $Q=Z$。由 (2) 及对角选择，可以令 $n_i\to\infty$，$u_i=k_i-n_i$，使
$$
       \mu_{u_i}\to Q,\qquad u_i-h_i\to\infty,\qquad u_i<k_i .
$$
原格在 $h_i$ 层以允许的仪器重新启动，到 $u_i$ 都用同一个图表。另取 $l_i$ 使 $l_i-h_i\to\infty$ 足够慢、$l_i<u_i$ 且 $\mu_{l_i}\to P$。在 $l_i$ 和 $u_i$ 两处，最后任意固定步数都在同一图表，终点分别趋于真正不动点，因此[记忆比较](../../20261211-ising-c4-07-radial-comparison/flow/fixed.md#启动与取极限)给出条件比分别趋于 $q(P),q(Q)$。该比较只要求所取两个终点固定，中间时刻无需趋于固定点集。

两端能量均趋零，整段 $[l_i,u_i]$ 已落入局部长度邻域。[长度上盖 (6)](../../20261211-ising-c4-07-radial-comparison/drift/length.md#短路径估计)使两端条件比的距离趋零，故 $q(P)=q(Q)$。单射给 $Q=P$。

综上 $Z$ 确为非固定点，且 $D_{b^{-n}} Z\to P$。用固定倍率换元与 $P$ 的全尺度律，得到 $\alpha(Z)=\{P\}$。现在 (1) 会给 $\mathcal F$ 上比最大值还大的值，矛盾。故 $\mathcal K=\{P\}$。按照[量词说明](average.md#量词和缺口)得 C。

实际只需有一个固定点 $P$ 满足：每个非固定 $Z$，若全部充分远的负整数 $b$ 倍伸缩都在 $P$ 的所选小邻域内，则它们的聚点均固定；且不存在 $\alpha(Z)=\{P\}$ 的非固定轨道。判据 (1) 只是能选出这样一个 $P$ 的一种充分条件。

## 在低阶单向判据中的应用

只对每枚 $X\in\mathcal K$ 和 $s=2,3$ 要求[低阶局部条件](four.md)。若方向总为**输入 $X$，输出 $D_s X$**，可以完全不要求两条尺度协变场之间另有耦合。确实，[同轨道换算 (3)](order.md)与[低阶两端比较 (1)](four.md)仍先给每条轨道的两端所有聚点都有尺度律。若 $X$ 非固定，则至少一枚 $s=2,3$ 满足 $D_s X\ne X$，由取等条件知
$$
  \lim_{r\downarrow0}\frac{A_X(sr)}{A_X(r)}
       >
  \lim_{r\to\infty}\frac{A_X(sr)}{A_X(r)} .
$$
对每一对端点 $U\in\alpha(X),V\in\omega(X)$，这就是 $s^{-\Delta_U}>s^{-\Delta_V}$。故 $d_0(U)=\Delta_U$ 满足 (1)，维数的连续性可由固定参考窗的二倍比直接看出。若方向总相反，用 $d_0=-\Delta$ 即可。尚未为真实格距构造该联合律。

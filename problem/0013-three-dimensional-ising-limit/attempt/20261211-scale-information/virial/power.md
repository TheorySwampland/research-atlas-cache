# 原格同心串不需事先知道任何场单位

ising-04，Lacia。使用 [稀疏同心串 (1)–(4)](array.md)、[无单位识别 (1)–(5)](unscaled.md)、[两倍率与端点判据](lacunary.md#为何只要一侧) 的同题候选输入。目标为 [三维最近邻、单位耦合、精确临界、零场、无限体积自由态](../../../problem.md) 的 [完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。本页检验本身只用原格自旋和有限次乘方，没有 $g_R$ 或其它待选磁单位。

## 判据

固定面 $\Pi=\mathbb Z^2\times\{0\}$、$n=e_3$，$T_j=(\sigma_{jn}-\sigma_{-jn})/2$。取任一开方形 $O\Subset\mathbb R^2\setminus\{0\}$ 和任一无界正整数集 $\mathcal I$。对每枚 $O$ 内有限有理开矩形并 $E$，要求正面积。取正整数 $m\in\mathcal I$。给任意正整数列 $R_j$，写
$$
    W_R=\left(\sum_{z\in\mathbb Z^2\cap R E}\sigma_{(z,0)}\right)^{2m},
    \qquad
    U_N(\lambda)=\prod_{j=1}^N W_{\lambda R_j},
               \qquad \lambda\in\{1,2,3\} .
$$
要求 $R_1$ 足够大使各枚方格集合非空，$R_{j+1}\ge L_j R_j$。下界 $L_j\to\infty$ 可事先任意指定且不小于按 $O$ 选定的充分大常数。取任意正整数 $H_N$ 使 $H_N/R_N\to\infty$。置
$$
           D_N(\lambda)=
               \frac{E[T_1T_{H_N}U_N(\lambda)]}{E U_N(\lambda)} .
$$
以下对数只在 $N$ 充分大时使用，届时分子分母严格正。任选固定 $\eta\in\{-1,1\}$。则 C 等价于对上述所有选择及 $\lambda=2,3$ 有
$$
 \boxed{\qquad
          \limsup_{N\to\infty}
                 \frac{\eta}{N}\log\frac{D_N(\lambda)}{D_N(1)}
                                      \le0 .
      \qquad}                                                       \tag{1}
$$
若 C 失败，则对每个方向各有一枚固定的 $m,E,\lambda$ 和一条符合下界的半径列，使上式左边为严格正的极限，任意合规的 $H_N$ 均可。各项相应的绝对对数差有 $O_{E,m,O}(N)$ 上盖。

## 从有限端到单端面矩

给一条半径列 $R\to\infty$，按单位距离二点为一收敛至切线 $X$。有
$$
         \frac{E[T_1T_H W_R]}{E[T_1T_H]\,E W_R}
                            \longrightarrow T_m^X(E)               \tag{2}
$$
当 $H/R\to\infty$，右端见 [同阶比值定义](unscaled.md#结论)。在推导中可给每个 $W_R$ 乘 $(R^2 g_R)^{-2m}$，不改变左端。此时正是 $Y_R(f_R)^{2m}$，$f_R$ 取对应单位格胞的面指标，在缩放至 $O$ 的坐标中以边长 $1/R$ 作格胞。它有共同紧支、上盖为一、几乎处处趋于 $\mathbf1_E$。普通矩的收敛由面 Wick 和分离传递。左端分子的刻度极限按 [单枚环带传递](array.md#单枚环带的极限) 的证明，具体核对两处。

* 该稿 (4) 和近端改 $T_j/j$ 的误差用到 $V$ 时只付 $\pi(|V|)$。这里 $V=(R^2g_R)^{-2m}W_R\ge0$，期望有共同有限上盖。远端 $H$ 可先改为固定大倍率，误差对上式比值为 $O((R/H)^\gamma)$ 加固定大倍率的同类误差。
* 在两枚固定正物理高度取格极限时，面窗全部槽都在两枚远离面源的锚点小盒以外。先给定这些盒外，控制两点插入，再按普通面 Wick 去面标碰撞，移动的格胞边界不影响极限。最后送近端高度至零和固定大倍率至无穷，得 $B_{2m}^X(\mathbf1_E)$。

分母的极限 $S_{2m}^X(\mathbf1_E)>0$，得 (2)。$T_m^X(E)$ 在归一切线紧集上连续且严格正，由 [单端连续性](single.md#解析性和锚点合并) 及 [无单位稿 (2)](unscaled.md#一枚辅助点对)。因此 $R,H/R$ 都足够大时，(2) 左端在仅依赖 $E,m$ 的正紧段上。有限项只要集合非空，条件于整面表后协方差严格正，故比值也正。后者还可在有限格图用连接两端的一条半空间内固定路径和 FKG 给出正下盖，常数在这里允许依赖 $H$。

## 多枚环带

对给定 $N$，用 [原格串 (2)](array.md#对同一份面记录取两种期望) 的有限 $H_N$ 版分解。因各 $W$ 非负且只读指定的环带，不要求单站系数小，有
$$
      \log\frac{D_N(\lambda)}{D_N(1)}
       =\sum_{j=1}^N
           \log\frac{E[T_1T_{H_N} W_{\lambda R_j}]\, E W_{R_j}}
                       {E[T_1T_{H_N} W_{R_j}]\, E W_{\lambda R_j}}
                   +O\left(\sum_{j<N}L_j^{-\gamma}\right).         \tag{3}
$$
所有分母均正，误差为 $o(N)$。因 $H_N/R_j\ge H_N/R_N$，(2) 的紧性结论适用于 $N\ge j\to\infty$，有限个首项也可用 [真面标记 (1)](array.md#对同一份面记录取两种期望) 的无穷远极限控制。对任一固定有限站指数偶幂，至少一项展开给常数且其余偶磁矩在单流删除后非负，故所需的无穷远极限为正。得 $O(N)$ 上盖。

若 C 成立，任意 $N\ge j\to\infty$ 使 (3) 各项对数趋零。这给 (1)。反之，对实现任一 $X$ 的正整数列按要求抽取稀疏子列，(3) 除以 $N$ 的极限为
$$
                \log T_m^{\sigma_{\log\lambda}X}(E)
                                      -\log T_m^X(E) .
$$
若 (1) 对一侧成立，这组连续读数沿两种步长共有单边方向。它们为可数表，在归一切线上由 [同阶比值识别](unscaled.md) 共同单射。故 [两步积分](lacunary.md#为何只要一侧) 给在任一非定常切线上严格递增的连续函数，按 10 端 [极值固定点退出 (1)](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md) 得 C。逆否命题同样给失败时的线性下盖。

**限制。** 这里证明的是 (1) 作为判据的充分必要性及不带方向的线性费用。尚未证明 (1)。在每个半径上单独有标记偶矩至多为无标记偶矩，并不使两个不同半径之间有序。

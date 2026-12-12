# 可逆比较链在任意时长的位移尾

**条件证明，ising-c4-05。** 用[实幂交换 (2)–(4)](balance.md)、[正梯度 Doob 核](doob.md)、[一步位移 (1)–(2)](jump.md)及其上游。下面构造一个用同一响应比的可逆过程。它的水平一步位置概率与原 Doob 核逐图样可比。它的路径律是另一个对象，不能由一步比较把下述任意时长估计直接转给原核。

## 两种移动

状态为 $(i,\xi)$，$i$ 是水平标记，$\xi$ 是整面。定义
$$
 \begin{aligned}
      K_{ij}(\xi)&=\Gamma_\xi(\sigma_{u_i},\sigma_{u_j})r_{ji}(\xi),
                              && j\ne i,\\
      B_i(\xi,d\eta)&=Q_{ii}(\xi,\eta)\,T(\xi,d\eta).
 \end{aligned}
$$
$r_{ji}$ 是[同层比值](ratio.md)，$Q_{ii}$ 是[跨层比值](doob.md)。取充分小的固定 $\epsilon>0$，以概率 $\epsilon K_{ij}$ 到 $(j,\xi)$，以概率核 $\epsilon B_i$ 到 $(i,\eta)$，其余概率留在原处。由[一步位置](jump.md)，
$$
    K_{ij}\asymp\alpha_j^\xi(1+|i-j|)^2\asymp P_{ij}(\xi,\Omega),
                   \qquad B_i(\xi,\Omega)\asymp1 .
$$
因此可以令留在原处的概率至少一半。对角位置概率也与 $P_{ii}(\xi,\Omega)$ 可比。

按[交换 (2)](balance.md)，$\rho_{2,i}(d\xi) K_{ij}(\xi)=\rho_{2,j}(d\xi)K_{ji}(\xi)$，且 $\rho_{2,i}(d\xi)B_i(\xi,d\eta)$ 对两图样交换对称。因此从标记位置看图样，以 $\rho_{2,0}$ 为平稳可逆律。水平步长作为标记保留，反向时只需将步长取负。以下取这个平稳初态，$X_0=0$，$X_m$ 记累计位移。写 $Y_m$ 为从当前位置看到的图样，$\Delta_m=X_{m+1}-X_m$。

**结论。** 有一致常数使每个整数 $n\ge1$、实数 $R\ge1$ 满足
$$
 \boxed{\quad
      \Pr(|X_n|>R)\asymp
        \Pr\big(\max_{k\le n}|X_k|>R\big)
                            \asymp\min(1,n/R).
 \quad}                                                            \tag{1}
$$
且 $t\mapsto n^{-1}X_{\lfloor nt\rfloor}$ 在每个有限时间区间的 Skorokhod $J_1$ 拓扑下紧，弱极限有非退化平稳增量。没有证明该增量独立。

## 长跳率的二阶矩

令 $p_R(Y_0)=\Pr(|\Delta_0|>R\mid Y_0)$。有
$$
               E p_R\asymp R^{-1},\qquad E p_R^2\lesssim R^{-2}.    \tag{2}
$$
第一项直接按[一步平均 (2)](jump.md)求和。对第二项只需估计 $l<|j|\le 2l$ 的二幂环。由[局部密度 (3)](balance.md)，该环的二阶矩上盖可在 $\pi$ 中计算，因为各处的 $K_{0j}$ 可由半宽 $c l$ 局部平方振幅上盖，锚点的重权则只须读半宽 $c l$ 的原点片，二者分离。对同一环上的 $j,k$，令 $d=1+|j-k|$，则
$$
 E_\pi[\alpha_j(c l)^2\alpha_k(c l)^2]
                     \lesssim d^{-6} (d/l)^{3+2p} .                \tag{3}
$$
当 $d\asymp l$ 时取小半径分离。若 $d\ll l$，如[同一中心两枚根 (5)](loss.md)分出半宽 $c'd$ 的两枚局部因子，各自平方平均至多 $C d^{-3}$。共同外因子 $V_j(Kd,l)/g_l$ 的二次矩至多 $C(d/l)^3$，上确界至多 $C(d/l)^p$，见[两段 (7)、(10)](../second.md)及[严格自由壁臂](../../20261211-conformal-locality/surface/arm.md)。故四次矩给 (3)。$d=1$ 用 $\alpha_j(c l)\lesssim l^{-p}$ 乘二阶界即可。对 $k$ 按 $d$ 壳求和，$2p-1>0$ 给上盖 $C l^{-4}$，再计 $O(l^2)$ 枚 $j$，最后各档开根求和得 (2)。

## 反向鞅与最大值

对 $b\ge1$，置 $Z_k=\sum_{a<k} \Delta_a\mathbf1_{|\Delta_a|\le b}$，$m(Y_a)$ 为此步截断增量给定 $Y_a$ 的均值。由标记可逆性，正向、反向分别有鞅
$$
  F_k=Z_k-\sum_{a<k}m(Y_a),\qquad
  G_k=Z_{n-k}-Z_n-\sum_{a=n-k+1}^{n}m(Y_a),\qquad 0\le k\le n .
$$
两个末端二阶矩都至多 $C n b$，由 (2) 的一阶尾积分。直接相减得
$$
           2Z_k=F_k-(G_n-G_{n-k})+m(Y_0)-m(Y_k).
$$
由鞅最大值不等式和 $E\max_{k\le n}|m(Y_k)|^2\le (n+1)E|m(Y_0)|^2$，
$$
                      E\max_{k\le n}|Z_k|^2\le C n b.              \tag{4}
$$
取 $b=R$，加上任一步超过 $R$ 的概率至多 $C n/R$，给 (1) 的最大值上盖。

## 终点下盖

先取 $R\ge K n$，$K$ 大固定。每个时刻 $a<n$，令 $E_a$ 为 $|\Delta_a|>4R$ 且 $|X_a|\le R$、$|X_n-X_{a+1}|\le R$。前一坏事件与长跳同时发生的概率至多
$$
             E[\mathbf1_{\{|X_a|>R\}}p_{4R}(Y_a)]
                          \le C R^{-1}\sqrt{n/R}
$$
由 Markov 性、(2) 和刚证上盖。后一坏事件与长跳的交用反向可逆性同样处理。故取 $K$ 足够大有 $\Pr(E_a)\ge c/R$。若 $a<b<n$，两步同时长跳的概率至多 $C/R^2$。确实给定 $Y_{a+1}$ 和 $Y_b$，反向第一跳和正向第二跳的概率乘积平均为 $E[p_{4R}(Y_{a+1})p_{4R}(Y_b)]$，用 (2)。相邻时刻也成立。于是由两项容斥下盖，增大 $K$ 可得 $\Pr(\bigcup E_a)\ge c' n/R$。这些事件都使终点距离大于 $R$。若 $R<K n$，以 $K n$ 的下盖和单调性即可完成 (1)。

## 路径紧性

在固定 $[0,T_0]$，只留大于 $\delta n$ 的跳，$\delta>0$ 固定。跳数期望至多 $C T_0/\delta$，最大缩放跳长超过 $L$ 的概率至多 $C T_0/L$。由上节两步上盖，任意两跳相隔时间至多 $\lambda$ 的概率至多 $C T_0(\lambda+1/n)/\delta^2$，靠近两个端点的跳也以 $C(\lambda+1/n)/\delta$ 上盖。因此这些阶梯路径在 $J_1$ 下紧，因有界跳数、跳长及跳时分离的闭参数集合紧。删去的小跳部分，其缩放上确界的二阶矩由 (4) 上盖于 $C T_0\delta$，先送 $n\to\infty$，再送 $\delta\downarrow0$ 即得原路径紧性。在任意确定时刻附近，最大位移由平稳性和 (1) 上盖，故极限在该时刻几乎处处连续，平稳增量与非退化由有限维分布传递。

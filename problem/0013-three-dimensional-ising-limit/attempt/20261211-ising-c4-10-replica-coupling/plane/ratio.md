# 单面上一个单向比值的有限性强制完整 C

采用[复合公式 (1)](compose.md)、[单面磁荷决定尺度律](charge.md)和[极值固定点首次退出稿](../hinge/exit.md)的候选输入。最后一项依赖 07 端的局部长度估计，全文未独立核验。此处把**每条切线上单独的单边估计**接到实际全极限选择。未证明该估计。

## 判据

设 $\mathcal K$ 是固定高斯体窗方差一的全部实际切线，$T_sX=X(e^s\,\cdot)/\|X(e^s\,\cdot)(f)\|_2$ 表对数尺度流。只在每条切线自己的平面迹上，取[复合稿](compose.md)的正权平滑与单变量递增奇多项式生成的 $\mathcal V$，定义
$$
    \Lambda(X)=
       \sup_{\substack{G\in\mathcal V\\p_X(G)>0}}
                    \frac{b_X(G)}{p_X(G)}
       =\sup_{\substack{G\in\mathcal V\\\mathcal L_- G>0}}
                    \frac{\left.\partial_s\right|_0\mathcal L_+G(D_s)}
                         {\mathcal L_-G(D)} .                       \tag{1}
$$
只需上界，无需绝对值。结论是
$$
             \boxed{\quad
    \text{Comparator C}\quad\Longleftrightarrow\quad
                        \forall X\in\mathcal K,\quad\Lambda(X)<\infty .
              \quad}                                               \tag{2}
$$
不要求常数在 $\mathcal K$ 上一致。甚至只要有一条切线满足有限性，便知该条切线的**全部正向聚点**都有同一维数 $\Lambda(X)$ 的尺度律。后一个结论不依赖 07 端。

## 正向聚点

下文 $\alpha(X)$、$\omega(X)$ 指 $T_sX$ 在 $s\to-\infty,+\infty$ 的聚点集。沿一条完整轨道，$\Lambda$ 不变。事实上把所有窗作同一个尺度变换并乘同一个正常数在 $\mathcal V$ 上是双射。两份磁荷按同一单位换算，故分子分母乘同一因子。线性测试保证 $\Lambda\ge0$。

设 $\Lambda=\Lambda(X)<\infty$，取 $Z\in\omega(X)$，$s_j\to+\infty$，$X_j=T_{s_j}X\to Z$。取 $h_j=e^{-s_j}$，则[复合稿](compose.md)的 $U_j$ 恰为 $X$。任取 $p_Z(W)>0,\ p_X(V)>0$ 的两枚读数。在 $X_j$ 的复合读数上使用 $b\le\Lambda p$，取极限得
$$
             b_Z(W)+\frac{b_X(V)}{p_X(V)}d_Z(W)
                          \le \Lambda p_Z(W) .
$$
先取极限，后令 $b_X(V)/p_X(V)$ 上趋于 $\Lambda$，得到
$$
                     b_Z(W)\le\Lambda(p_Z(W)-d_Z(W)).              \tag{3}
$$
此处不必预先给出一枚取到上确界的读数，也没有跨阶数的收敛速度要求。

线性读数 $D(g)$ 在 (3) 两边都是零。取 $g\ge0$ 非零，对任意正奇数 $m\ge3$ 令
$$
        \phi_\epsilon(t)=t+\epsilon t^m+
                                   m^2\epsilon^2 t^{2m-1}.
$$
任意实 $\epsilon$ 下它都是递增奇多项式，因为导数是关于 $\epsilon t^{m-1}$ 的严格正二次式。$\epsilon$ 充分小时 $p_Z(\phi_\epsilon(D(g)))>0$。对正负 $\epsilon$ 取线性项，(3) 强制 $b_Z=\Lambda(p_Z-d_Z)$ 在 $D(g)^m$ 上取等。非负窗极化、再把有号窗拆成两枚非负窗，得到全部奇多项式上的等号。偶部恒零。因此 $B_Z=\Lambda R_Z$，由[比例与尺度律](charge.md#比例与尺度律)知 $Z$ 是维数 $\Lambda$ 的固定点。

若 $X$ 自身有尺度律、维数为 $\Delta$，则 $b_X=\Delta(p_X-d_X)$，而 $d_X\ge0$ 在 $\mathcal V$ 上成立。故 $\Lambda(X)\le\Delta$，再对 $Z=X$ 用刚证的结论即有等号。维数由固定参考窗的二倍比唯一决定。

## 一个负向固定点的约束

若 $\Lambda(X)<\infty$ 且 $P\in\alpha(X)$ 是维数 $\Delta_P$ 的固定点，则
$$
        b_X(W)+\Delta_P d_X(W)\le\Lambda(X)p_X(W)
                       \qquad(p_X(W)>0,\ W\in\mathcal V).          \tag{4}
$$
这次以 $X$ 作为不变的宏观律，取一列 $h_j\downarrow0$ 使复合稿中的微观律趋于 $P$，最后在 $P$ 上逼近 $\Lambda(P)=\Delta_P$。取线性 $W$ 给 $\Delta_P\le\Lambda(X)$，若相等则按 (3) 的双向扰动得 $X$ 自身固定。因此对于任何非固定 $X$，
$$
 \Delta_P<\Delta_Z=\Lambda(X)\qquad
      (P\in\alpha(X)\text{ 固定},\quad Z\in\omega(X)).              \tag{5}
$$

## 退出段只需一个负向聚点固定

现对所有 $X$ 假定 (1) 有限。固定点集非空且紧，因任意 $\omega(X)$ 皆由固定点组成。取其中维数最大的点 $P$。若 C 失败，按[退出稿](../hinge/exit.md#原格的一个退出段)在原格 $R_0 b^n$ 上取从趋向 $P$ 到第一次离开小球的段，$b>1$ 为该稿的固定整数。设末端律趋向 $Z$，距 $P$ 至少为选定的正半径。对每个 $m\ge1$，$T_{-m\log b}Z$ 仍在小闭球内。

集合 $\alpha(Z)$ 非空、紧且对整条流不变。取 $Y\in\alpha(Z)$，任一 $Q\in\omega(Y)$ 必是固定点并属于 $\alpha(Z)$。于是也能沿整数 $b$ 的负幂取到 $Q$，因为若 $T_{-s_j}Z\to Q$，只需把 $s_j$ 改动一个有界数量再取子列，固定点不受该改动影响。

现在用[退出稿的负端证明](../hinge/exit.md#负端只能为起点)，只用这一枚固定点 $Q$。取停留段内部趋于 $P$ 与趋于 $Q$ 的两个终点，都远离启动处，按同一图表的记忆比较得到两端字母状态极限 $q(P),q(Q)$。局部长度上盖使两端状态相同，单射给出 $Q=P$。此步没有要求所有负向聚点都固定。尤其 $Z$ 不可能本身固定，否则 $Z=Q=P$。于是 (5) 给出 $\omega(Z)$ 中某个固定点维数严格大于 $\Delta_P$，矛盾。

故所有归一化切线相同。由[既有量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得到全部正实网格的场律与混合矩收敛，非零性及任意正单位下非零弱极限的唯一比例。反之 C 给出唯一切线，归一化放大仍是该条切线，连续乘法性给某个维数的尺度律。已证此时 (1) 等于该维数。

## 待证部分

(1) 的所需上界仅比较同一条切线的两个**独立同律**副本。若能证明它，不再需要对两种格距构造联合律，也不必假设二点指数收敛。[三阶正性](opening.md)只给三阶变分非负时 $b\ge0$，方向和测试类均不足以给出 (1) 的上界。

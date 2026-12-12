# 有光线原子必有对数条带的真面能量

**ising-05，Lacia，候选证明。** 采用[终面评分 (1)](score.md)、[单块更新 (1)](update.md)、本端[标记热流 (3)](../action/color.md#结论)、07 [标记交织](../../20261211-ising-c4-07-radial-comparison/shell/transfer.md)和所列前提。下面在一枚实际磁切线上工作，不取伸缩平均。

## 必要条件

若光向位置概率有非零原子谱，则存在**同一枚**固定物理紧能带源 $\psi$ 和常数 $0<c,C<\infty$，使
$$
 \boxed{\quad
       \lim_{R\to\infty}\liminf_{\delta\downarrow0}
       \left\|\mathbf1_{\{R<|x|<C\log(1/\delta)\}}
                             D W_\delta\psi\right\|^2 \ge c .
      \quad}                                                        \tag{1}
$$
$D$ 为目标网的真面梯度，$x$ 为实验室空间纵坐标，横坐标不限制。用源上的 $D$ 和[大推进稿](../boost/limit.md)的 $B_\delta$ 表达，同一结论为
$$
 \boxed{\quad
       \lim_{R\to\infty}\liminf_{\delta\downarrow0}\sqrt2\delta
       \left\|\mathbf1_{\{R\delta<|x|<C\delta\log(1/\delta)\}}
                            D B_\delta^*\psi\right\|^2\ge c .
       \quad}                                                       \tag{2}
$$
这里 $W_\delta$ 在源到目标之间先作推进再换长度单位，物理能量在换单位时乘 $\delta$，梯度位置随真面坐标同换单位。位置加权的对应由[能量测度换元 (3)](../energy/rank.md#质量在每个开片非零)或[标记能带的换元](../../20261211-ising-kac-fold/mirror/band.md)得到，常数吸收 $\sqrt2$。

## 从传递回到原波

令 $w=W_\delta\psi$，其中 $\psi$ 取[单块更新 (1)](update.md)固定源。因 $W_\delta^* A W_\delta=(b+\delta^2 a)/\sqrt2$，目标能量在一枚共同紧带 $[0,L]$。令 $t$ 为[终面评分 (1)](score.md)所选，取 $f=e^{tA}w$。于是
$$
    P_t f=w,\qquad
    \|f\|^2-\|P_d f\|^2\le 2d L e^{2tL}\|\psi\|^2,\qquad
    DP_{t-s} f= D e^{sA}w=e^{sK}D w .                               \tag{3}
$$
$K$ 是标记生成元。最后一步用交织，$D w$ 在 $K\le L$，不需假设整个标记空间有物理谱锥。

对任一 $\alpha>0$，有 $C_{\alpha,t,L}$ 使全部 $s\in[0,t]$、位置集合 $U$ 和 $r\ge1$ 满足
$$
 \|\mathbf1_U e^{sK}D w\|
 \le C_{\alpha,t,L}\|\mathbf1_{U^{+r}}D w\|+
       (\alpha+C_{\alpha,t,L}r^{-\sigma})\|D w\| .                 \tag{4}
$$
确实在 $[0,t]\times[0,L]$ 上以 $s$ 的连续函数为系数、$e^{-\lambda}$ 为自变量的有限多项式一致逼近 $e^{s\lambda}$ 至 $\alpha$。误差只作用于完整的 $D w$，故只需能带上的费用。对多项式则可先将 $D w$ 分为 $U^{+r}$ 及其补，前者用每一项收缩，后者用[标记热流 (3)](../action/color.md#结论)于固定有限个正整数时间，单位项在远处为零。这样不把 $e^{sK}$ 作用在截位置后的向量上。

取 $V=\{R<|x|<C_0\log(1/\delta)\}$ 为[单块更新 (1)](update.md)的区域，$r=R/4$。由[终面评分 (1)](score.md)和 (3)–(4)，
$$
 \int_V\|Q_z w\|^2d^2z
   \le C_1d+C_d\alpha^2+
      C_{d,\alpha}\left(R^{-\sigma}
                     +\|\mathbf1_{V^{+2r}}D w\|^2\right) .          \tag{5}
$$
常数可依赖 $t,L,\psi$，与 $R,\delta$ 无关。先固定 $d$ 充分小，再固定 $\alpha$ 充分小，使首两项之和低于更新正下盖的一半。固定 $R$ 后对 $\delta$ 取下极限，最后送 $R\to\infty$。由 $V^{+2r}\subset\{R/2\le |x|\le 2 C_0\log(1/\delta)\}$ 对充分小的 $\delta$ 成立，得 (1)。

## 还缺的位置估计

(2) 与[平方根宽度集中 (1)](../evolution/critical.md)相容。它要求在紧接真面尺度与任何较小幂次尺度之间的一条特定带保留正量。若能对任一固定紧带源及 $C<\infty$ 证明 (2) 的双下极限为零，即可排除原子。只控制 $|x|/\delta$ 的每个固定宽度窗，或只控制固定的横位置和任一固定面积小片，不直接给该结论。即使无原子，仍需处理弥散部分才可接回完整 C。

# 按最深列数改变惩罚的一条限制

**条件证明，ising-c4-05。** 用[体积惩罚](penalty.md)、[平片传递](flat.md)和[薄片测试 (3)](insert.md)。给定 $0<\rho<1$、$1\le k\le P^2$，令 $T_k(h)$ 为一个周期里最大的 $k$ 个深度之和，$w_0=1+\rho k/P^2$。考虑
$$
  G_k(h)= b_{P,a}(h)-\lambda b_{P,b}(h)
                 -\delta c_0\big(w_0\sum h_j-\rho T_k(h)\big),
       \qquad \delta=1-\lambda>0 .                                \tag{1}
$$
$0<\lambda<1$。这是把 $k$ 个低权位置也交给最大化选择。$G_k$ 对全图竖直平移不变。每处权都至少 $1-\rho$，故[体积惩罚 (2)](penalty.md)的证明保留。更直接地，固定任一最大图后，把低权放在这图的最大 $k$ 列，固定权目标在此图仍取最大值。

设 $h$ 是最大图，$H=\max h$。存在只依赖 $\lambda,\rho$ 和候选输入的 $M<\infty,\epsilon>0$，使 $k\ge M$、$4M\sqrt k\le P$ 时
$$
       \boxed{\quad
       \max_{j\in D_{\lfloor M\sqrt k\rfloor}(i)}(H-h_j)
                    \ge \epsilon\sqrt k\qquad\text{对所有 }i .
       \quad}                                                       \tag{2}
$$
这条强制起伏即使两份容量相同仍出现。

反设有一列 $k\to\infty$、$R/\sqrt k\to\infty$、$R\le P/4$ 及 $e=o(\sqrt k)$，在 $D_R(i)$ 满足 $H-h_j\le e$。若 (2) 失败，取 $M\to\infty,\epsilon\to0$ 得这样的列。缩小 $R$，使 $R/\sqrt k$ 仍趋于无穷且 $e R^2=o(k^{3/2})$。用[整平估计 (2)](insert.md)将内部固定小倍 $R$ 的片强制改到 $H$，得 $h^0$。以该平片中心标定 $A_a,A_b$，二者至多为一，因这是所有位置中壁高最低的一层。由于 $T_k$ 对 $\ell^1$ 的 Lipschitz 常数是一，
$$
                           G_k(h)-G_k(h^0)=o(k^{3/2}).
$$

先取 $\sqrt k\ll l\ll R$ 和 $m=\lfloor\tau l\rfloor$，$\tau>0$ 固定小。插入 $\pm m\mathbf1_{D_l(i)}$，$T_k$ 变化至多 $km$。由[平片 (3)](flat.md)和[薄片 (3)](insert.md)，与极大图比较、再除以 $c_0m|D_l|$，得到
$$
          |A_a-\lambda A_b-\delta w_0|
                      \le C\tau\log(2+1/\tau)+o(1).                 \tag{3}
$$
这里 $km/(m|D_l|)\to0$，故让 $\tau\downarrow0$ 后左边趋零。

再取 $l=\lfloor\sqrt{k}/4\rfloor$，$m=\lfloor\tau l\rfloor$，只作加深变动。这次 $T_k(h^0)=kH$，且 $|D_l|\le k$，故 $T_k$ 的增加恰好为 $m|D_l|$。同一计算变为
$$
          A_a-\lambda A_b-\delta(w_0-\rho)
                    \le C\tau\log(2+1/\tau)+o(1).
$$
由 (3) 得 $\delta\rho\le0$，矛盾。证毕。

因而在最深位置 $i$ 附近，给一个 $\sqrt k$ 附近的尺度加这种权，能迫使该处邻域不整平。它没有迫使同一张极大图在任意多档尺度同时起伏。简单叠加许多这样的惩罚还受每处权下界限制。

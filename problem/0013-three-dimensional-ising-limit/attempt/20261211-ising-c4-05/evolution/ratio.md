# 相邻真实层上同一远响应的归一比值

**条件证明，ising-c4-05。** 使用[给定层的方差界](../layer.md)、[半环](../annulus.md)、[对数混差](distortion.md)、[两站差](hessian.md)和 t13v 的[相对投影 (1)](../../20261211-ising-kac-fold/extremal/order.md)。记 $v_i(\eta)=\eta_i$，$D_i$ 仍为半差。定义
$$
 h_N(i,\eta)=D_i T^N v_i(\eta),\quad
 h_N(j;i,\eta)=D_j T^N v_i(\eta),\quad
 m_N(i,\xi)=E_{\nu_\xi} h_N(i,\eta),\qquad N\ge1 .
$$
$\xi$ 是 $\eta$ 下方一层，以下 $L^q(\nu_\xi)$ 仅对 $\eta$ 积分。所有 $h_N$ 严格正。对任意 $q\in[1,\infty)$，存在 $Z_i(\xi,\eta)>0$，使
$$
 \boxed{\quad
  \left\|h_N(i,\eta)/m_N(i,\xi)-Z_i(\xi,\eta)\right\|_{L^q(\nu_\xi)}
                             \le C_q N^{-\epsilon}.
 \quad}                                                            \tag{1}
$$
同一结论对倒数成立。极限和各归一量的正负有限幂均有一致矩上盖，常数不依赖初始层 $\xi$。这是逐行的结论，即使 $\xi$ 在原格真分布下很少见也允许。注意 $\xi$ 是相邻的一层，并未在独立真底面之间作此比较。

## 同一图样的两个标记

令 $d=1+|j-i|$。有连续函数 $r_{ji}(\eta)>0$ 满足
$$
 \begin{aligned}
   \frac{h_N(j;i,\eta)}{h_N(i,\eta)}
       &= r_{ji}(\eta)[1+O((d/N)^\gamma)] && (N\ge C d),\\
   \frac{h_N(j,\eta)}{h_N(i,\eta)}
       &= r_{ji}(\eta)[1+O((d/N)^\gamma)] && (N\ge C d),\\
    r_{ji}(\eta)&\asymp a_{u_j}^\eta(d)/a_{u_i}^\eta(d),\\
    h_{N+1}(i,\eta)/h_N(i,\eta)&=1+O(N^{-\gamma}).
 \end{aligned}                                                      \tag{2}
$$
特别，$r_{kj}r_{ji}=r_{ki}$，两向的大小至多 $C d^D$。这里 $u_i=(i,1)$，$a^\eta$ 表[侧顶振幅](../wall.md)。通过[单站系数](calibration.md)可将 $h_N(j;i,\eta)$ 换成 $\kappa_j(\eta)\Gamma_\eta(\sigma_{u_j},\sigma_{(i,N)})$，$\kappa_j$ 与 $N$ 无关，有统一正的上下界。

第一行在 $s\asymp d$ 同时包住 $u_i,u_j$，对两个不同远端的壁预测应用[半环 (2)](../annulus.md)。在 $\Sigma_s$ 上用与两根作协方差的正泛函，给出两个远端的两根配对比在相对 $O((d/\min(N,M))^\gamma)$ 内相同。第三行先在 $N\asymp C d$ 时用[贴壁 (1)](../wall.md)及 Harnack，再用刚证的比较传远。有限小尺度用有限能。粗多项式下盖同[整块稿 (3)](coefficient.md)。于是极限正且对每对固定 $i,j$ 一致收敛，保持连续性。

从 $(i,N)$ 移到 $(j,N)$，或由 $(i,N)$ 移至 $(i,N+1)$（此时令 $d=1$），取半宽 $N/4$ 的清洁盒。依[中转稿 (3) 的相对投影用法](../relay.md)，两枚点读数的磁荷均为一。把移后点先在半宽 $\asymp d$ 的自身小盒壁上预测，范数为 $O(g_d)$，未移点也同样处理。给定大盒壁后用 t13v 的相对投影，乘上与根配对的正泛函，得相对 $O((d/N)^\gamma)$ 误差。故第二、四行成立。

## 对数改动

在任意图样下
$$
       |D_k\log h_N(i,\eta)|\le C (1+|k-i|)^{-p},\qquad p>1.        \tag{3}
$$
$k=i$ 时导数为零。对 $k\ne i$，将 $\sigma_{(i,N)}/g_N$ 换为清洁小盒壁上的有界预测，$i$ 的梯度与 $a_{u_i}^\eta(cN)$ 可比。对 $k$ 的二次差按[两站差 (3)](hessian.md)的近端论证，保留 $i$ 端 $a_{u_i}^\eta(cN)$，$k$ 端用 $C(1+|k-i|)^{-p}$。远端 $|k-i|\gtrsim N$ 时 $i$ 端仍用半径 $cN$，$k$ 端可取小固定倍 $|k-i|$，因为点读数在 $i$ 的上方。两种 $k$ 符号的 $i$ 端振幅一致可比，除得 (3)。有界小 $N$ 同理或直接用实场二点上盖和有界路径。

若 $M\ge N$，在 $i$ 的 $Q_l$ 内任意改动底图样，$C l\le N$，则
$$
        \operatorname{osc}_{Q_l}\log
                   \frac{h_M(i,\eta)}{h_N(i,\eta)}
                           \le C(l/N)^\delta .                     \tag{4}
$$
这直接来自[两段对数混差 (1)](distortion.md)的两个不同远端，因单站系数消去。

## 条件对数矩

先记一个仅用条件 Poincaré 的事实。若有界实函数 $U$ 满足 $\sum_k\|D_k U\|_\infty^2\le b^2$，则对 $|t|b\le c$ 有
$$
       E_{\nu_\xi} e^{t(U-E_{\nu_\xi} U)}\le \exp(C t^2 b^2).        \tag{5}
$$
确实对 $e^{tU/2}$ 用[条件 Poincaré 界](../layer.md)，由半差公式得方差至多 $C t^2 b^2 E e^{tU}$，因为单步指数变化倍数至多 $e^{|t|b}$。移项得对数矩母函数 $L(t)\le 2L(t/2)+C't^2 b^2$。中心化后递推到零即得 (5)。

对 $U_N=\log h_N(i,\eta)$，(3) 给 $Q_l$ 外平方和至多 $C l^{2-2p}$。给定任意固定有限 $t$，取足够大的固定 $l$，把 $Q_l$ 内图样填正。填正后可用 (5)，而填正的费用由 (3) 沿有限次翻转求和，是只依赖 $l$ 的常数。故 $U_N-EU_N$ 有任意固定阶的一致双向指数矩。

再取 $V=U_M-U_N$，$M\ge N$。设 $l=\lfloor\sqrt N\rfloor$，填正费用现在由 (4) 为 $O(N^{-\delta/2})$。填正后平方和仍至多 $Cl^{2-2p}$，故 (5) 给
$$
          \|V-EV\|_{L^q(\nu_\xi)}
                 \le C_q (N^{-\delta/2}+N^{-(p-1)/2}).
$$
这里 (5) 在 $|t|=c/b$ 处给 $b$ 倍的任意有限矩界。用 $|e^x-e^y|\le |x-y|(e^x+e^y)$ 和前段一致指数矩，$e^{\pm(U_N-EU_N)}$ 以同一幂速度在任意固定 $L^q$ 中 Cauchy。两种极限乘积为一。正向均值有界且由 Jensen 至少一，再按自身均值归一得到 (1) 及其倒数式。可沿二幂取点态极限作共同可测版本，每个 $\xi$ 下均几乎处处成立。

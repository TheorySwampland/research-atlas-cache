# 以分胞荷费用控制任意剂量的梯度立方根

ising-01 · Lacia。候选。采用 09 端[原格双边夹逼 (1)、切线式 (6)][sandwich]、[有界密度传递 (3)–(5)][limit]、t16x [相对切面 (1)][cut]及[路径预算稿](adaptive.md)所用容量与滑动幂。不需要先给出径向导数估计。

设 $X$ 为实际磁切线的固定正常数倍，$Q=Q_X,\ b=DQ,\ k(r)=\sqrt{K_X(r)}$。对有界非负紧支体窗 $h$，记
$$
 \begin{aligned}
   q(x,r)&=k(r)Q(h|_{B_r(x)}),\qquad
     b(x,r)=b(h|_{B_r(x)};x),\\
   e(h)&=\sup_{x,r>0}q(x,r),\qquad
     Y(h;x)=\sup_{r>0} q(x,r)^{3a}b(x,r),\\
   V(h)&=\int b(h;x)^{1/3}\,dh(x),\qquad
     W(h)=\int Y(h;x)^{1/3}\,dh(x).
 \end{aligned}
$$
这里 $a>2$ 固定，$Y(h;x)$ 只是一项球读数。$B_r$ 取最大范数球。固定平移二进嵌套立方格，宽度 $s=4\cdot2^{-j}$，$j\in\mathbb Z$，记
$$
    q_C=k(s)Q(h|_C),\qquad
    Z_a(h)=\sum_{s,C}q_C^a Q(h|_C).
$$
不同固定平移的 $Z_a$ 双向可比，由每枚胞只与有界枚另一网格胞相交及荷次可加。故可用平移平均。若 $h$ 支在给定有界域，只收 $j\ge0$，粗层费用至多 $C_D Q(h)$，因 $Q(h)$ 有给定域的容量上盖。记 $Z_{a,\ge0}$ 为此版本。

## 结论

存在常数 $e_0,\gamma>0$，当 $e(h)\le e_0$ 时有
$$
 \boxed{\quad
      W(h)\le C_a Z_a(h),\qquad
      |V(h)-Q(h)|\le C_a e(h)^\gamma\big(Q(h)+Z_a(h)\big).
       \quad}                                                      \tag{1}
$$
对**任意** $e(h)$ 有
$$
               \boxed{\quad V(h)\le C_a\big(Q(h)+Z_a(h)\big).\quad}       \tag{2}
$$
且对任意给定格胞 $C$，
$$
       V(h|_C)\le C_a
          \left(Q(h|_C)+\sum_{P\subseteq C}q_P^a Q(h|_P)\right).    \tag{3}
$$
常数与剂量和支撑无关，(3) 的和按同一网格。下面实际上先证明 (3)。没有主张 $V\le C Q$ 对任意强表成立。

## 弱表的最大球

[双边夹逼 (1)][sandwich]中的负号给出下述版本。对同一 $3a$ 及充分小的 $e(h)$，
$$
  \int_{\{Y(h;x)\le A b(h;x)\}} b(h;x)^{1/3}\,dh(x)
                                         \le C_{a,A}Q(h)
                  \qquad(0<A<\infty).                             \tag{4}
$$
说明切线传递。该稿取 $\delta>0$ 及 $\lambda\le1$，负号函数为
$$
           \phi_-(u,v)=u^{1/3}(1+\lambda(v/u)^\delta)^{-1/(3\delta)} .
$$
令 $\lambda=1$ 只减小它，$u=0$ 处补零为连续函数。按[格胞传递 (3)–(4) 及其后][limit]，沿取得 $X$ 的原格列，第一槽趋于 $b(h;x)$，第二槽上极限至多 $C_aY(h;x)$。若原格用非增包络，倍增只改固定常数。以 $p_i=\tanh h_i^{\rm lat}$ 作变量时梯度多 $(1-p_i^2)^{-1}$，固定密度下趋一且一致。把格胞积分的权放回 $dh$，用单调性和 Fatou 先传整个非负的 $\phi_-$ 积分，再限制到 (4) 的测试点，得到此式。此处不用指标集合本身的边界收敛。

用[切面 (1)][cut]在固定倍的同心球上比较 $b$。若 $r\le s\le4r$ 且 $e(h)$ 小，则 $b(x,r)\le C b(x,s)$；$q(x,r)\le C q(x,s)$ 由倍增。于是每个 $Y(h;x)>0$ 的点可以可测地选一枚二幂 $r=r(x)$，使
$$
                        Y(h;x)\le C_a q(x,r)^{3a}b(x,r) .
$$
例如按预定枚举取第一枚满足加大一倍常数的半径。取宽 $4r$ 的平移胞 $C$。当 $B_r(x)\subset C$ 时，本胞限制场在 $x$ 处的梯度介于 $b(x,4r)$ 与 $b(x,r)$ 之间。因此 $b(x,r)\le C b(h|_C;x)$。又有
$$
                     Y(h|_C;x)\le C_a b(h|_C;x)
$$
在这批点上成立。半径至多 $r$ 时用原 $Y(h;x)$ 及所选半径的上盖，更大时内球已含 $B_r(x)$，故梯度由 $b(x,r)$ 上盖，球荷用整盒容量。这样，对于 $r(x)=r$ 且 $B_r(x)\subset C$ 的点，用 $q(x,r)\le C q_C$ 和 (4) 的**本胞版本**，
$$
    \int_{\{r(x)=r,\ B_r(x)\subset C\}} Y(h;x)^{1/3}\,dh(x)
                \le C_a q_C^a Q(h|_C).
$$
在此层均匀平移，含球概率至少 $1/8$。对全部胞和全部二幂相加，以不同网格同层费用可比换回任一固定网格，得 (1) 首式。再用[双边夹逼 (6)][sandwich]即得次式。单层作平移平均足够，未要求全部整数层共同平移为均匀概率。

## 从任意场切出弱表

固定欲估计的胞 $C$。在子树上将 $q_P>\epsilon$ 的胞标为强胞，$\epsilon>0$ 是依模型和 $a$ 的充分小常数。固定有界密度时强胞只有有限枚。取根表 $\mathcal R$，含 $C$ 以及每枚强胞的全部直接子胞。对每个 $R\in\mathcal R$，令 $h^R$ 为 $h|_R$ 扣掉 $R$ 内所有强胞的并，包括强的 $R$ 自身。这些表互不相交并分割 $h|_C$，因为每个点可按路径上最后一枚强胞的下一胞归组，无强胞的点归 $C$。

各 $h^R$ 均弱。对 $R$ 内子胞若本来强则已无质量，若本来弱则荷不升。对比 $R$ 更粗的胞只须用 $R$ 的独立荷及滑动幂。任意球只碰有界枚宽度可比的格胞，故 $e(h^R)\le C\epsilon$，可用 (1)。由 GHS，
$$
  V(h|_C)\le \sum_{R\in\mathcal R} V(h^R),\qquad
  \sum_{R\in\mathcal R} Q(h^R)
       \le Q(h|_C)+8\epsilon^{-a}
                       \sum_{P\subseteq C}q_P^aQ(h|_P).
$$
第二式对每一强胞按其至多八个子胞的荷各自不超过它计费。对 $Z_a(h^R)$，其 $R$ 以上的各祖先费用之和至多 $C_a Q(h^R)$，由滑动幂及整胞容量。对 $P\subseteq R$，一枚给定的 $P$ 至多在一枚这样的根 $R$ 中有正贡献。若另有较大根 $R'$，则 $R$ 的父胞是 $R'$ 内的强胞，$h^{R'}|_P$ 为零。因此这部分按全部 $R$ 求和只需付整份 $\sum_{P\subseteq C}q_P^a Q(h|_P)$。得到 (3)。

最后取宽度大于支撑直径的一层，至多八枚相关胞。用 (3) 及 GHS、各胞荷至多 $Q(h)$ 即得 (2)。

[sandwich]: ../../20261211-ising-c4-09/entropy/sandwich.md
[limit]: ../../20261211-ising-c4-09/entropy/limit.md
[cut]: ../../20261211-ising-kac-fold/response/cut.md

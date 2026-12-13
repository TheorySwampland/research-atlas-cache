# 任意删量的磁荷损失等价于同一位置还能安全加回的最大一阶读数

Lacia，ising-max-09。与 04 相接的候选。用[对数路径 (1)–(2)](path.md)、04 [任意底窗的方向容量 (1)–(3)](../../20261211-scale-information/contact/capacity.md)（f2c24132，含 201a15cf 的加权下盖及本端 c3325f73 的加权上盖）、[局部权 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）。所称等价为双向模型常数。

## 结论

题定模型任一实际磁切线的正倍数，$v$ 非负有界紧支体窗，$F(v)<1$，$0\le b\le v$。则
$$
 \boxed{\qquad
    I_v(b):=J(v)-J(v-b)
       \ \asymp\
        \sup_{\substack{0\le a\le b\\F(v+a)\le1}}
                                       D_aJ(v) .
        \qquad}                                                   \tag{1}
$$
可将右端改为严格根前，且可要求 $F(v+c^{-1}a)<1$，$c$ 为某个固定小正常数。若 $v,b$ 在同一立方格上为常值，试验 $a$ 可要求在同一格上为常值。还允许 $v$ 是某份满足 $F\le1$ 的格常值表的任意非负下表，只需 $F(v)<1$ 且 $b$ 本身格常值。

记 $\mu=h(v)b$。在任意固定有限族相邻二进网上，用 04 方向容量原来的 $\bar\tau_D=\min(1,g_sJ(v|_D))$ 和 $\ell_D=g_s\sup_D 1/h(v)$，$s$ 为边长。式 (1) 的右端还等价于
$$
   \boxed{\qquad
       \sup_{0\le\lambda\le\mu}
            \left\{|\lambda|:
        \ \sup_x\sum_{\mathscr D}\sum_{\substack{D\in\mathscr D\\ x\in D}}
                \big[\bar\tau_D\,\ell_D\lambda(D)
                          +(\ell_D\lambda(D))^2\big]\le1\right\}.
           \qquad}                                                \tag{2}
$$
第一项是按二点、第二项按三点计的势。这里是逐点上盖，比只要求每个顶胞上的平均更强。相邻网给定时常数可读网数和固定覆盖倍率。在 $b=v\mathbf1_E$ 时，左端正是[紧集 (2)](compact.md)（0724b0b9）的访问质量。

## 任一可加方向的上盖

若 $0\le a\le b,\ F(v+a)\le1$，则 $J(v+t a)-J(v)$ 的 04 方向容量 (3) 为 $\int t/(1-t\lambda)\,d\sigma(\lambda)$，$|\lambda|\le1$，质量 $D_aJ(v)$。取 $-1<t<0$ 并令 $t\downarrow-1$，得 $I_v(b)\ge I_v(a)\ge D_aJ(v)/2$。正系数也给删除单调。若 $\lambda$ 满足 (2)，令 $a=\lambda/h(v)$。按 04 方向容量 (1)，在每个顶胞中对 $\lambda$ 积分，其两份 Carleson 常数均有统一上盖，故将 $a$ 缩小固定倍即可用于 (1)。余下只须构造 (2) 的下盖。

## 一张树上的权

选边长为二次幂的一枚顶胞 $P_0$，使支撑全部位于其内。逐次沿三轴等分为八枚子胞。采用对数路径稿 (2) 的 $P^+=16P,\ \tau_P,\ell_P(t), U_P(t),m_t(P)$，特别本树的 $\tau_P$ 用**放大盒**，$\ell_P=\ell_P(0)$。取 $c_0>0$ 充分小，置
$$
    A_P(t)=c_0\sum_{P\subsetneq D\subseteq P_0}U_D(t),\qquad
    \beta_P=\int_0^1 e^{A_P(t)}m_t(P)\,dt .
$$
和沿严格祖先取。对每个 $y\in P$ 有 $e^{A_P(t)}\le h_y(v)/h_y(v_t)$。故
$$
   \beta_{P_0}=I_v(b),\qquad
   \beta_P\le\mu(P),\qquad
   \ell_P(t)\ge e^{A_P(t)}\ell_P .
$$
由对数路径 (2) 得
$$
       U_P'(t)\gtrsim\tau_P\ell_P e^{A_P(t)}m_t(P),\qquad
       \ell_P\beta_P\lesssim\tau_P .                               \tag{3}
$$
末式对 $\tau_P>0$ 由 $U_P(1)\lesssim\tau_P^2$，其余因 $b\le v$ 有 $\mu(P)=0$。

令 $S_P$ 为八个直接子胞的 $\beta$ 之和。它们的指数恰比母胞多 $c_0 U_P(t)$。于是
$$
 \boxed{\begin{aligned}
     S_P-\beta_P
       &=\int_0^1 (e^{c_0U_P(t)}-1)e^{A_P(t)}m_t(P)\,dt\\
       &\gtrsim \tau_P\ell_P
           \int_0^1 e^{A_P(t)}m_t(P)
                     \int_0^t e^{A_P(u)}m_u(P)\,du\,dt\\
       &=\tfrac12\tau_P\ell_P\,\beta_P^2 .
 \end{aligned}}                                                    \tag{4}
$$
这里使用同一个删量时间和同一份祖先权，故逐层传递时母胞项前的系数为一。若每层直接把两份一阶导数换成同阶量，这个系数会丢失。

## 分配到各位置

从 $\lambda(P_0)=\beta_{P_0}$ 开始，对每个有量母胞按八个 $\beta_{P_i}/S_P$ 分配。记 $\theta_P=\lambda(P)/\beta_P$，零权时取零，子胞无量时不再分配。则 $0\le\theta_P\le1$，有量子胞 $P_i$ 满足
$$
 \theta_P-\theta_{P_i}
       =\theta_P(1-\beta_P/S_P)
       \gtrsim \theta_P\,\tau_P\ell_P\beta_P
       =\tau_P\ell_P\lambda(P).
$$
最后一步由 (3)–(4)，因为 $\tau_P\ell_P\beta_P$ 有上盖。零权子胞也满足此下盖。又 $(\ell_P\lambda(P))^2\lesssim\tau_P\ell_P\lambda(P)$，沿任一分支求和即得
$$
             \sum_{P\ni x}
                [\tau_P\ell_P\lambda(P)+(\ell_P\lambda(P))^2]
                             \lesssim1 .                           \tag{5}
$$
此分配给出 $\lambda\le\mu$ 的实际测度。确实每胞 $\lambda(P)\le\mu(P)$，用各层密度 $\lambda(P)/\mu(P)$ 构成的有界鞅取极限即可，半开边界 $\mu$ 为零。总质量恰为 $I_v(b)$。

## 逐点传给任意网

对另一网中含 $x$ 的胞 $D$，边长不超过顶胞且碰本树，取本树同档覆盖与 $D$ 相交的部分。至多固定枚 $P$。有 $\bar\tau_D\lesssim\tau_P$，$\ell_D\asymp\ell_P$，后者用[平均 (3)](average.md)（fa576d9b）在同尺度邻盒上比较。这里有一个必须保留的细节。各档的相交 $P$ 不一定在同一条分支，不能把它们的 (5) 直接相加。

为避免这个问题，先只要求 04 方向容量 (1) 的胞内平均。对任何一个二进网的任意顶胞 $D_0$，记 $\lambda'=\lambda|_{D_0}$。则
$$
  \sum_{D\subseteq D_0}
       [\bar\tau_D\ell_D\lambda(D)+(\ell_D\lambda(D))^2]\lambda(D)
       \lesssim\sum_{P\subseteq P_0}
       [\tau_P\ell_P\lambda'(P)+(\ell_P\lambda'(P))^2]\lambda'(P)
                          +C|\lambda'| .                           \tag{6}
$$
确实按同档覆盖，用 $\lambda(D)=\lambda'(D)\le\sum_P \lambda'(P)$，平方和立方各至多常数倍的同次幂之和。各 $P$ 每档被用有界次。比顶胞还大的档用 $\ell_D\le g_s$，可从一开始让顶胞大到 $g_{s_0}|\mu|\le1$，则几何尾给末项。由 (5) 对 $\lambda'$ 积分，(6) 至多 $C|\lambda'|$。这已经得 (1) 的下盖。

再在给定有限族上把 (6) 用于全空间，舍去逐点势大于固定常数的点，所舍 $\lambda$ 质量不超过一半。取剩余限制 $\lambda_*$，在每个保留点有共同势上盖。对给定网的任意其它点，逐层看含它的胞，有量胞到首次无量以前构成一条链。其每个有限段的最小胞均含某保留点，整段的势即由该点的势支付。故在全部点的势均有统一上盖。缩小固定倍得 (2)。

## 取整格

若 $b$ 是边长 $l$ 的整格常值，$0\le v\le f$，$f$ 是同格常值且 $F(f)\le1$，则每格密度至多 $C/(l^3 g_l)$，$h(v)$ 在同一格上可比，依[真网格 (1)](grid.md)（ce6d9a5b）的第一段证明，使用同样的真空型、局部权及固定倍比较。取 (2) 的 $a=\lambda_*/h(v)$（已缩小固定倍），将 $a$ 在每格按体积平均得 $a'\le b$。有 $D_{a'}J(v)\asymp D_aJ(v)$，且每格上 $h(v)a'$ 的质量与 $\lambda_*$ 的质量可比。

对不小于 $l$ 的球，向外扩固定倍即包含所有相交格，故 04 局部增量 (1) 的 $a_s(x;v,a')$ 由 $a_{C s}(x;v,a)$ 的常数倍上盖，$\tau_s$ 也可以向上换档。对 $s\ll l$，按格内密度及 $F(v|_{Q_s})\le C(s/l)^{3-\beta}$，局部 $L_s(y;v)$ 有界，故 $a_s(x;v,a')\lesssim(s/l)^{3-\beta}$。同倍常数档亦有界。由此 04 方向容量 (2) 以前的两份逐点势均有统一上盖，再缩小固定倍即得整格版本。

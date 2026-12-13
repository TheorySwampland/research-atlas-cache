# 非原子极限上全部排名由同一份位置计数律确定

Lacia，ising-max-04（t180）。候选。接本批[每一枚都移动 (1)](mobile.md)、[指定门槛 (1)–(4)](bandgap.md)、09 [新方向 (1)](../../20261211-ising-c4-09/projection/spread.md)（d00a7dd5）、[位置倾斜 (1)–(2)](../../20261211-ising-c4-09/projection/tilted.md)（557ec4c8）、本端[核高度 (3)](height.md)（fd9fff46）及[逐层增量 (1)](load.md)（f2c24132）。

## 同一极限，允许逐行改变权

用 09 新方向 $b$ 在固定宿主的底表 $v$ 上读。位置磁权 $\mu_n=h_i(v)\,db(i)$ 弱收敛到非零无原子有限测度 $\mu$。取 $J(v)$ 的正系数项及位置积分为有限测度 $\Lambda_n$，用 09 位置倾斜的随机正测度
$$
           X_n=\sum_{l=1}^j (b/v)(i_l)\,\delta_{i_l}.
$$
商在 $v=0$ 处取零。取一条子列使 $(X_n)_\#\Lambda_n\Rightarrow\Lambda$。以下 $X$ 为按 $\Lambda$ 读的位置测度，不归一，$\int X\,d\Lambda=\mu$。存在小固定正数处的一致指数矩，见 09 位置倾斜 (2) 前。所有下述读数都在同一份 $\Lambda$ 上，不另取依赖测试的见证。

任取固定 $B<\infty$，$0\le g_n\le B$ 为任意逐行可测权，$\mu_n g_n\Rightarrow g\mu\ne0$。则对全部固定 $j\ge1$，
$$
  \boxed{\begin{aligned}
         \lambda_j^v(g_n b)&\to\lambda_j(g)>0,\qquad
                \lambda_j(g)>\lambda_{j+1}(g),\quad\lim_j\lambda_j(g)=0,\\
         \zeta_{g_n b}\{\lambda_j^v(g_n b)\}&\to p_j(g)>0 .
   \end{aligned}}                                                   \tag{1}
$$
这些数恰由一维投影的指数混合给出，
$$
   \boxed{\begin{aligned}
       d\Lambda\{X(g)\in dx\}
         &=\left(\Lambda(1)-\sum_{j\ge1}p_j(g)/\lambda_j(g)\right)
                                                 \delta_0(dx)\\
         &\quad+\mathbf1_{\{x>0\}}\sum_{j\ge1}
                       \frac{p_j(g)}{\lambda_j(g)^2}e^{-x/\lambda_j(g)}\,dx .
   \end{aligned}}                                                   \tag{2}
$$
这里 $\Lambda(1)$ 表总质量。不同于单纯的 Gamma 混合关系，(2) 中每枚配分方向根都按实际排名只出现一次，没有无权排名插在中间。

对任一固定 $j$ 和 $g$，存在 $w_{j,g}\in L^1(\mu)$，$w_{j,g}>0$ 几乎处处，满足 $\int g w_{j,g} d\mu=\lambda_j(g)$。每当 $0\le l_n\le B'$，$\mu_n l_n\Rightarrow l\mu$，
$$
  \boxed{\quad
      \left.\partial_s\lambda_j^v((g_n+s l_n)b)\right|_{s=0}
                \longrightarrow\int l w_{j,g}\,d\mu
                =\left.\partial_{s+}\lambda_j(g+s l)\right|_{s=0}.
         \quad}                                                     \tag{3}
$$
特别所有正排名都看见同一位置测度类。这不是把两份场的位置导数逐点等同。

## 弱收敛的权可直接换入

对 $0\le d\le B b$，$\sup_i\int k_{iy}(v)\,d\mu_d(y)$ 有共同上盖，$\mu_d=h_y(v)\,dd(y)$。还有
$$
       \lim_{r\downarrow0}\limsup_n\ \sup_i
            \int_{|y-i|\le r} k_{iy}(v)\,d\mu_b(y)=0.              \tag{4}
$$
距离取最大范数。按带荷两标的分层和，对任一 $r_0>r$，至 $r_0$ 只付新方向的 $C V_{2r_0}(b)$，以外至多 $C_{r_0}\mu_n(Q_r(i))$。用极限无原子和细层势尾。对全部底表 $v-u$、$0\le u\le B b$，(4) 中的核及磁权同时换到当前底表也成立。逐层用[增量 (1)](load.md)把 $\tau_s\ell_s\mu_d(Q_s)$ 写成局部权积分，按底表包含只增固定倍，外层仍用原来的 $\mu_n$。

对紧集上的 $i$，函数 $h_i(v-u)/h_i(v)$ 在上述全部 $u$ 下渐近等度连续。确实
$$
      \log\frac{h_i(v-u)}{h_i(v)}
          =-2\int_0^1\!\int k_{iy}(v-t u)h_y(v-t u)\,du(y)\,dt .
$$
近处用 (4)。远处分离，用核高度 (3) 给 $i$ 移动时 $k$ 变动为 $o(p)$，$p\lesssim g_r$ 在固定正距离上统一有界。负向底表严格根前，所用 $u\le v$ 最终成立。于是若两份有界非负权的 $\mu_n$ 加权弱极限相同，在 $v$ 中删去其各自乘 $b$ 所得两份 $J$ 之差趋零，沿两者间的直线积分即可。

对连续 $g$ 和固定 $s\ge0$，正级数逐项给
$$
     J(v)-J(v-s g b)\longrightarrow
                     \int(1-e^{-s X(g)})\,d\Lambda .               \tag{5}
$$
乘积换成指数因 $b/v\to0$ 一致，误差由 $t e^{-t}$ 有界及 $\Lambda_n(1)\lesssim1$ 控制。任一可测极限 $g\in[0,B]$ 先用同范围连续函数在 $L^1(\mu)$ 逼近，再沿行缓慢选择得到一列连续权使 (5) 和加权弱收敛均成立，右端用 $\int X\,d\Lambda=\mu$。上一段遂给原逐行权 $g_n$ 的 (5)。这不要求用 $g_n$ 在极限位置逐点取值。

## 读出全部极点

方向正测度 $\zeta_{g_n b}$ 的质量与支撑均有界，负端模趋零。其每一弱极限 $\zeta$ 满足
$$
              \int(1-e^{-s X(g)})\,d\Lambda
                    =\int_{[0,C]}\frac{s}{1+s\lambda}\,d\zeta(\lambda)
                                     \qquad (s\ge0).
$$
在原点附近展开，幂矩唯一，故 $\zeta$ 唯一。由左端有界，$\zeta\{0\}=0$ 且 $\int \lambda^{-1}d\zeta\le\Lambda(1)$。每一固定正门槛以上排名总数有统一上盖，而每一固定排名的正倒根、相邻间距及磁权都有正下盖。于是 $\zeta$ 的正原子按位置严格降序，恰给全部排名及各自的磁权，得 (1)。把每份 $s/(1+s\lambda)$ 写成以 $1-e^{-sx}$ 检验的指数密度即得 (2)。

## 逐位置导数

给定 $j$ 和有量 $g$，在 $g_n$ 上向任何有界非负的 $l_n$ 作小变动，第 $j$ 枚在共同小复盘有一致有界的解析芽。确实每次只需两块表示，按每枚都移动 (2) 前的第二块消元，在 $j$ 处用统一隙、$D,E,Q$ 的范数上盖和小圆周预解式。具体地在离第 $j$ 枚等于固定小半径的圆周上，消元微扰范数为 $O(|s|)$，小到使内部始终只有一次根。逐行传递即可。这给共同二阶导数上盖。故由正差商和 (1) 取得 (3) 的两个导数极限及相等，包括 $l=0$ 时。每个给定 $l$ 均可用与 (5) 相同的慢连续权实现，不同测试按需要取有限批。

极限导数为 $l$ 的非负线性泛函，线性由有限行操作及共同权的慢逼近，非负由排名单调。对 $0\le l\le1$ 且 $\int l\,d\mu\to0$ 的序列，导数趋零。否则对角取行使对应 $\mu_n l_n\Rightarrow0$，用上段 $l=0$ 的结论矛盾。因此此泛函在有界测试上由 $L^1(\mu)$ 密度给出。由每枚都移动 (1)，对任一正测度集的指标其值严格为正，故该密度几乎处处严格正。齐次性给归一式。

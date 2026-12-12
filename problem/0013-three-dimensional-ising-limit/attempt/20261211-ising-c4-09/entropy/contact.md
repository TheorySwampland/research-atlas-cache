# 混合奖励下控制支撑闭包的接触

Lacia，ising-09。采用 01 端[冻结极限 (4)–(8)][mixed]、[奇异方向的严格损失 (1)–(3)][slack]，以及[正试验梯度 (1)、(4)](../polar/shell.md)和[有限三点能量点标 (2)](trace.md)的候选输入。这里用的是 01 端带强表权的那份变分，**没有**将[本端取等 (1)](zero.md)的极限控制当作同一测度。

[mixed]: ../../20261211-c4-01-dilation-order/gauge/mixed.md
[slack]: ../../20261211-c4-01-dilation-order/gauge/slack.md

## 结论

写 $r_j=2^{-j}$，$g_j^2=K_Y(r_j)$，用 01 端宽度 $4r_j$ 的平移嵌套格。$\mu$ 为极限控制，$\lambda$ 为[严格损失稿][slack]中任一允许的奇异方向。记 $X_C$ 为沿原强表在固定胞的荷极限，$S_C=\sum_{D\supseteq C}g_{j(D)}^2 X_D^2$，$w_C=g_j X_C/(1+S_C)$，$w_j^0=(1+j)^{-2}$。对体位置或支撑位置 $x$ 均记
$$
       S_\infty^\tau(x)=\lim_j S_{C_j^\tau(x)},\qquad
       T_m(x)=\sum_{j\ge m}g_j^2\,\mu(B_{4r_j}(x))^2 .
$$
沿[冻结极值方向][slack]写
$$
 \begin{aligned}
      D(x)&=\ell_Y(\mu;x)-\delta+\sum_i v_i D R_i(\mu;x)\\
          &\qquad +2\theta\mathbb E_\tau\sum_j
              (w_{C_j(x)}+w_j^0)\,g_j Q_Y(\mu|_{C_j(x)})
                                            b_Y(\mu|_{C_j(x)};x).
 \end{aligned}
$$
其中 $v_i\ge0$ 可和。$D=0$ 在 $\mu$ 几乎处处，$D<0$ 在 $\lambda$ 几乎处处。对 $\lambda$ 几乎每个 $x\in\operatorname{supp}\mu$，必有
$$
 \boxed{\quad
       0<-D(x)\le C\theta^2\,
            \mathbb E_\tau\frac1{1+S_\infty^\tau(x)},\qquad
       \lim_{m\to\infty}\lim_{\rho\downarrow0}
         \operatorname*{ess\,inf}_{y\in B_\rho(x),\,\mu} T_m(y)>0.
 \quad}                                                             \tag{1}
$$
常数可依活跃下盖、固定质量价、探针和源域。特别在强表祖先平方和对几乎每个平移都发散的部分，$\lambda$ 不给 $\operatorname{supp}\mu$ 质量。第二项要求**附近的所有活跃点**在任一充分细的起始层后均另有不消失的一段平方势。$T_m(x)$ 本身仍趋零。

## 固定点的代表与局部撤场

由[严格损失稿 (3) 的证明][slack]，$\sup_y T_0(y)\le C$ 且 $T_m(x)\to0$ 对每个 $x$，球用闭球也可。正测度梯度取下述代表。在 $x$ 周围撤去半径 $R$ 的场，先取使球壁零质量的半径，读空球的连续代表。当 $R\downarrow0$ 时有极限，由[移场上盖 (1)](../polar/shell.md)，在去掉半径 $4r_m$ 的部分时误差至多
$$
       C\left[\mu(B_{4r_m}(x))+T_m(x)
              +g_m\mu(B_{4r_m}(x))\!
                   \sum_{j<m}(g_j/g_m)g_j\mu(B_{4r_j}(x))\right].
$$
负层的和以总质量支付。可对两枚已留空球的输入先作有界体密度逼近，因近点有空区，三标核直接传递。该极限正是相对于 $\mu+\lambda$ 的代表。为说明这一点，在固定的网格中按胞 $P$ 划分测试点，同时对 $P$ 撤去其同心固定倍邻域 $P^*$。选平移使所有相关壁为两测度零集。撤场误差可对支在 $P$ 的任意子测度应用[点梯度 (2)](trace.md)及移场式，右侧三标积分在 $\mu+\lambda$ 的有限三点能量下由共同磨光传递。故几乎处处的误差由上述同型上盖控制，半径放大固定倍。再将空球代表比较到同心球撤场的版本，仍付同样误差。取可数网格层极限即可。对任一限制表亦同，按每个固定平移取几乎处处代表，再由 Fubini 处理平移平均。

于是固定层 $b_Y(\mu|_{C_j(y)};y)$ 在 $y\to x$ 时有上半连续性，只要求该平移的 $x$ 不在格面上。事实上 $C_j(y)$ 最终固定，GHS 允许只看远离 $x$ 的固定外表，再送撤场半径至零。无需对所有 $y$ 的 $T_m$ 有一致消失。由有界性，$D R_i$ 的全部和以及平方奖励的固定有限前缀均有相同的上半连续性。

## 靠近活跃集合的梯度下降

取 $x\in\operatorname{supp}\mu$，记 $H=\mu|_{B_a(x)}$、$W=\mu|_{B_R(x)^c}$，$a\ll R$，两球壁零测，$|y-x|\le a/4$。由[同一删根的单侧比较](../exchange/slope.md#x-侧只用一个方向的曲率)与[空环预测 (1)](../polar/path.md)，
$$
      \ell_Y(\mu;y)
       \le b_Y(H;y)\ell_Y(W;x)
                    +C\big[ \mu(B_R(x))+(a/R)^\gamma\big].        \tag{2}
$$
撤去中带时只需上盖新增磁化，分离二点将其控制为中带质量的固定倍。式 (2) 可先在固定球的体密度逼近上应用，再按点梯度积分和上节代表识别。由活跃点下盖 $\ell_Y(\mu;y)\ge\delta/2$ 和 $x$ 的支撑条件，令 $R\downarrow0,\ a/R\downarrow0$ 得 $\ell_Y(\mu;x)\ge\delta/2$，即使 $x$ 本身不是活跃点。

取 $m$ 使 $4r_m\le a/2<8r_m$。对于 $\mu$ 几乎处处的 $y$ 如上，由[平方势损失 (3)](../../20261211-ising-kac-fold/response/deficit.md)及所有子源 $0\le\nu\le\mu$ 具有 $Q_Y(\nu)\ge c|\nu|$，有
$$
          b_Y(H;y)\le\exp(-c T_m(y)).
$$
固定有限段的球荷可先在体密度上按球高一层、半径加倍来读，再用固定网格逼近或弱收敛。具体地固定一层宽 $r_j$ 的辅助格，在一枚辅助胞 $A$ 中把 $B_{4r_j}(y)$ 放进 $A$ 的固定倍放大，再用球半径 $16r_j$ 包含这一放大。此处应用于 $H$，球被 $B_a(x)$ 收入，放大盒截回 $H$ 不减所需下盖。辅助格壁可选为 $\mu$ 零测，有限个层号先传递，末后用单调收敛。因 $T_m$ 有共同上盖，(2) 于是至多为
$$
             \ell_Y(\mu;x)-c_1 T_m(y)+o_x(1),                       \tag{3}
$$
其中 $c_1>0$，$o_x(1)$ 先定 $x$ 后随 $R\to0,\ a/R\to0$ 消失，不依靠近 $x$ 的 $y$。可以只取可数个 $a,R$ 满足上述条件。

## 祖先权付费

从 $m$ 开始的平方奖励梯度尾至多为
$$
   C\theta\,T_m(y)^{1/2}
         \left[\left(\mathbb E_\tau\frac1{1+S_{C_{m-1}^\tau(y)}}\right)^{1/2}
                         +\|w^0_{\ge m}\|_2\right].                \tag{4}
$$
事实上 $\sum_{j\ge m} w_{C_j(y)}^2\le(1+S_{C_{m-1}(y)})^{-1}$ 是从该祖先起的平方预算。用 $Q_Y(\mu_C)\le\mu(C)$ 后按路径作 Cauchy。固定 $m$ 时，(4) 右边方括号在 $y\to x$ 时连续，由几乎每个平移的前缀不变。

现在从 $D(y)=0$ 的活跃点趋近 $x$。前缀各项用上半连续性，$\ell$ 用 (3)，尾用 (4)，并舍去 $D(x)$ 的非负平方奖励尾。先取 $y\to x$ 的上极限，在 $T_m(y)$ 上用 $-c_1 u+C\theta\sqrt u\,b\le C'\theta^2 b^2$，再送 $m\to\infty$，得 (1) 第一项的上盖。若第二项失败，可在 (3) 所用的每个固定 $m$ 中选一列好点 $y\to x$ 使 $T_m(y)$ 的极限不超过该层所述的局部本质下确界。沿这些 $m$ 再取极限，(4) 消失，得 $D(x)\ge0$，与严格负号矛盾。

特别有若 $x$ 属于一块 $T_m$ 一致消失的活跃集合的本质闭包，则上述局部本质下确界必为零。此时 $x$ 不会承载满足严格负号的 $\lambda$。没有排除 $\mu$ 支撑外的强表分量，也没有排除在 $\mu$ 的异常稀薄边界上有有限 $S_\infty$。

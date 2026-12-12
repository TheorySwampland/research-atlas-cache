# 首个不一致的奇阶决定近临界表的指数阶

使用[联合下盖](ratio.md)、[相邻合并](split.md)、[有限反射游走](walk.md)的候选输入。沿用联合下盖稿的立方、两标起点和磁荷比例 $\rho>0$。假定对某个 $m\ge2$，
$$
 \begin{split}
       D^{2h+1}Q_X(0)&=\rho^{2h}D^{2h+1}Q_Y(0)
                                                \quad (1\le h<m),\\
       D^{2m+1}Q_X(0)&\ne\rho^{2m}D^{2m+1}Q_Y(0).
 \end{split}                                                       \tag{1}
$$
特别地三次张量成比例。用真实 $D^p$ 导数，不除阶乘。若两枚全空间切线不同，总有一个充分大的固定立方使归一磁荷有某个不一致阶，见[远端恢复](../charge.md)。此处仅处理三次项仍可配准的情形。

## 同表两向指数

首步复制强度比 $\delta$，其后 $j$ 步均为 $1+\delta$，得表 $E$。最后一次常权复制强度比一，得 $E'$。每个终深按[联合下盖](ratio.md)选择实际半径，可同时满足
$$
 \boxed{\qquad
       \mathcal J_*(E)+\frac{J_f(E')}{M' b_{R'}}
                     \le C e^{-c j\delta^{m+1}} .
 \qquad}                                                           \tag{2}
$$
上盖对任意 $j$ 和充分小的 $\delta$ 成立。若 $j\delta^{m+2}\le c_1$，$c_1>0$ 固定充分小，另有同两种量各自的 $c e^{-C j\delta^{m+1}}$ 下盖。

所以五次为首差时，只要 $j\delta^3$ 有界就能保留正比例，若 $j\delta^3\to\infty$ 则在所选表上共同量趋零。例如 $j\asymp\delta^{-4}$ 时已无此统一下盖。若再多一阶匹配到五次，则[联合下盖 (2)](ratio.md)可直接用于 $j\delta^4$ 有界的深度。没有在未核对首差时把三次匹配换成五次匹配。

## 每一段的读数与偏差

写
$$
       \eta=\delta^{m-1},\qquad N=\lceil\delta^{-1}\rceil .
$$
一段用 $N^2$ 步。对某一父读数，记两份磁荷为 $a=\ell_X(V), b=\lambda\ell_Y(V)>0$，定义
$$
       x=\frac{b-\rho a}{b+\rho a}\in(-1,1),\qquad
                      R_x=|x|+\eta .
$$
每段开始将父读数均分为 $N$ 路，仍取 $A=a/N$，$B=b/N$，$H=A+B$ 为固定参考单位。此段用[反射游走](walk.md)中的偏差
$$
          \zeta_r=\xi R_x\psi_r/N,\qquad
                \psi_r=\sin(\pi(r-1)/(N-1)).
$$
$x$ 取在整段开始时，段内不变。端点偏差为零，仍有一半概率原地不动。若磁荷按这两份偏差移动，按[游走稿 (4)](walk.md)及其平稳分布证明，每个时刻的两组概率 $u_r^X,u_r^Y$ 均满足
$$
    |N u_r^i-1|\le C\xi R_x,\qquad
              |N u_r^i-Nu_{r'}^i|\le C\xi R_x/N
                                    \quad (|r-r'|\le2).             \tag{3}
$$
这两界只需将该稿的 $\xi$ 换成 $\xi R_x$，常数在充分小的范围内一致。写 $a_r=a u_r^X,b_r=b u_r^Y$，$u=a_r/H,v=b_r/H$。由 (3) 及 $\xi$ 充分小，
$$
 \left|\frac{v-\rho u}{v+\rho u}\right|+\eta\asymp R_x,\qquad
     |u-u'|+|v-v'|\le C\xi R_x/N\quad(|r-r'|\le2).                 \tag{4}
$$
第一式用到初始值恰为 $x$，其变化至多 $C\xi R_x$。允许某个父磁荷极小。

## 在根比值附近仍连续选出实际分裂

说明[合并稿 (3)–(4)](split.md)在这里的改动。只需改变有限探针的组合系数，不能把该稿的 $N=\lceil\delta^{-m}\rceil$ 直接改小而保留原偏差。

沿用该稿 $Q_X(\omega;u,v,w),Q_Y(\omega;u,v,w)$ 的正弦定义，写 $H_{wh}(u,v)$ 为其差的 $\omega^{2h}$ 系数。首项是固定的非零倍数乘
$$
         (u^2\rho^2-v^2) D^3 Q_Y(0)[w,w,w] .
$$
选一枚非零非负光滑归一权即可令三次作用非零，由[三近一远](../../quadratic/overlap.md)。在 $v=\rho u$ 时，由 (1) 有某张非负光滑归一权使 $H_{wm}(u,v)$ 绝对值有正下盖。具体地，正弦差等于两份归一磁荷在虚源上的差除以一次参数，再乘相同配分乘积。低阶为零时，首差精确为固定倍的 $u^{2m}$ 乘 (1) 中的差张量在 $w$ 上的对角作用。所有非负光滑窗的对角作用若都为零，极化即使张量为零。这里 $u+v$ 一直在 $[1/2,2]$。

仍取 $\omega_l=l\sqrt\delta$ 及逆矩阵 $c_{hl}$，令
$$
    B_{wh}(u,v)
       =\delta^{-1}\sum_{l=1}^m c_{hl}
                      (Q_X-Q_Y)(\omega_l;u,v,w)
       =\delta^{h-1}H_{wh}(u,v)+O(\delta^m).
$$
余项连同一阶导数一致，由前 $m$ 个频率消元。对上述有限组 $w$，
$$
            c R_x\le \left(\sum_{w,h} B_{wh}^2\right)^{1/2}
                           \le C R_x,\qquad
                       \|\nabla_{u,v}B\|\le C .                    \tag{5}
$$
事实上，第一行 $h=1$ 控制离根比值的距离，在根比值的固定邻域又由第 $m$ 行给出 $c\eta$。$O(\delta^m)=o(\eta)$ 可吸收。上盖因为 $h<m$ 的 $H_{wh}$ 在根比值为零，且为光滑有界函数。再用 (4)。

在[合并稿 (6)](split.md)中用新系数
$$
          c_{wl}^*
              =\frac{2\zeta_r}{\delta}
                     \frac{\sum_h B_{wh}c_{hl}}{\sum_{w,h} B_{wh}^2}.
$$
由定义，$\sum_{w,l}c_{wl}^*(Q_X-Q_Y)/2=\zeta_r$。由 (5)，$|c_{wl}^*|\le C\xi$，且相邻两路的系数差至多 $C\xi/N$。具体地，两路的 $B$ 向量差为 $O(\xi R_x/N)$，分式的变化至多 $C\xi/(NR_x)$，而前置系数至多 $C\xi R_x$，前置系数自身的变化至多 $C\xi R_x/N$。故即使 $x=0$ 也保留所需上盖。

这正是[合并稿 (7)–(8)](split.md)使用的系数条件。该两式还需 $N\sqrt\delta\ge1$，在此成立。于是保留该稿高斯补偿、两路平方差估计与有限表精确修正，可逐步实现 (3) 这两种确定性转移，并保证
$$
                 E_{\max}'\le E_{\max}/(1+\delta)+C .
$$
先固定 $K$ 再取 $\xi$ 足够小。起始两标作完强度比 $\delta$ 的一步常权平均后，按自身两磁荷计算的两层投影平方和为 $O(1/\delta)$，由[合并稿 (1)](split.md)直接得到。这已经满足归纳初值。每段 $N^2$ 步后按[游走稿 (6)](walk.md)的同一证明有余量保持下段所需的 $K/\delta$。上述阈值与常数不依赖父节点的 $x$。

## 归一差的鞅

每段末按余弦系数 $(1\mp\varphi_r)/2$ 合为两支。由[游走稿 (5)](walk.md)和 (3)，第一层送入正支的比例为 $(1+d)/2$，第二层为 $(1-d)/2$，其中
$$
                     c\xi R_x\le d\le C\xi R_x\le1/4 .             \tag{6}
$$
负支比例相反。若以 $b+\rho a$ 为节点质量，则两支的质量份额及新比值为
$$
          p_\pm=\frac{1\mp d x}{2},\qquad
                x_\pm=\frac{x\mp d}{1\mp d x}.
$$
所以 $p_+x_++p_-x_-=x$，且每个跳步满足
$$
           |x_\pm-x|=\frac{d(1-x^2)}{1\mp d x}
                    \asymp \xi (|x|+\eta)(1-x^2).
$$
右侧中 $\xi$ 固定充分小。在线段 $[x,x_\pm]$ 上，$1-y^2$ 与 $1-x^2$ 一致可比，$|y|+\eta$ 与 $|x|+\eta$ 亦然。

采用凹函数
$$
       F_\eta(x)=\sqrt{1-x^2}
                       +\int_{|x|}^1\arctan(u/\eta)\,du,\qquad
       -F_\eta''(x)=(1-x^2)^{-3/2}+\frac{\eta}{x^2+\eta^2}.
$$
有 $1-|x|\le F_\eta(x)\le C\sqrt{1-x^2}$。在每个跳步上对二阶导数积分，首阶由鞅性抵消，故
$$
 \begin{aligned}
    F_\eta(x)-\sum_\pm p_\pm F_\eta(x_\pm)
      &\ge c\xi^2\left[
           (|x|+\eta)^2\sqrt{1-x^2}+\eta(1-x^2)^2\right]\\
      &\ge c'\eta F_\eta(x).
 \end{aligned}                                                     \tag{7}
$$
末式在 $|x|\le1/2$ 用第二项，在其余区间用第一项。由于 $\min(a,b/\lambda)\le C(b+\rho a)(1-|x|)$，每个完整段按 (7) 使可用的上盖收缩 $1-c'\eta$。总段数 $\lfloor j/N^2\rfloor$，余下零散层只作常权复制。于是微分同翻按[远端微分式 (2)](../skeleton/infinitesimal.md)至多为 $C\exp(-c j\delta^2\eta)$。这给出 (2) 的第一项。最后一次常权复制按[游走稿 (8)](walk.md)保留同阶上盖，亦可与[一次复制 (3)](../skeleton/decision.md)同时选择。此即第二项。

## 结论的边界

这里两种不同的幂来自两处。近根位置的单层偏差可能小到 $\delta^m$，而离开根比值以后只需用三次项给出的 $\delta |x|$。最终并非在固定配比处独立重复小概率试验。对当前权比作这种自适应选择，得到了 $m+1$。若实际两切线的全部归一磁荷都相同，本页的首差假设不成立。证明未排除存在异律切线，也未证明无穷多个先验层级可以共用一张固定的无限表。

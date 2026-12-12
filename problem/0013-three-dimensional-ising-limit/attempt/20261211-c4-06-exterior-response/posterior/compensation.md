# 加切向修正后法向通量进入能量型域

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 使用[标记梯度 (1)–(7)](marked.md)、[法向通量 (1)–(7)](normal.md)、[单点能量转移 (3)](gradient.md)、[动量读数 (3)–(4)](momentum.md)和 05 [刚体转动 (5) 前][frame]及其候选输入。固定实际切线。先取[标记梯度稿](marked.md)中上确界不超过一的 $F$。$d=1+|y|$，$y$ 是梯度标记，$L_g$ 为真面法向算子，$L_1=A$。普通的面权偏导记为 $\partial_i$，下标 $i,j=1,2$ 取重复求和约定。下文 $\nabla_y$ 一直是真面能量梯度。

## 切向修正

对于固定 $g\in C_c^\infty(\mathbb R^2)$，记
$$
           E(g,u)=C_{33}(g,u)-u C_{i3}(\partial_i g,u)
$$
其中 $C_{ij}$ 是[标记梯度稿](marked.md)的条件协方差。则
$$
 \boxed{\begin{aligned}
    \partial_u E(g,u)&=-u C_{ij}(\partial_i\partial_jg,u),\\
   L_g u_F&\in\operatorname{Dom}A^{1/2},\\
   \|\nabla_y(L_g u_F+E(g,u))\|
                  &\le C d^{-3}u\|\partial^2 g\|_\infty
                                       \qquad (0<u<c_*) .
 \end{aligned}}                                                     \tag{1}
$$
同一上盖可用于不紧支的光滑权，允许至多一次增长、一阶和二阶导数有界。

确实 $\partial_u C_{33}(g,u)=C_{i3}(\partial_i g,u)$，两次应用分离守恒得首行。固定的正高度紧段上，公式先在普通二次空间弱导数意义下成立。用[标记梯度 (1)](marked.md)还可在型域积分，因型域嵌入二次空间为单射，且谱截断保证可测性。积分到零时，
$$
          \|\nabla_y\partial_u E(g,u)\|
                                  \le C d^{-3}\|\partial^2 g\|_\infty.
$$
同时 $E(g,u)\to-L_g u_F$ 于普通二次空间，由[法向稿 (2)–(3)](normal.md)，切向项为 $O_g(u^\kappa)$。故型域闭性给 (1)。这里只对正高度作分离微分，未直接假定零高度压力有梯度。

说明非紧支权。以固定光滑截断 $\chi(z/R)$ 乘 $g$，在每个 $u$ 固定后用[标记梯度 (2)](marked.md)。有 $|z|\lesssim d+b$，故各档多付 $C_g(d+b)$。对 $b\le C d$ 求和得 $C_{g,u}d^{-2}$，对远环用 $p>1$ 求和也满足此界。固定 $y$ 时尾趋零，$d^{-2}$ 在整个水平面平方可积。因此 $E(g,u)$ 的梯度在二次空间收敛。普通二次范数用[法向稿 (2)–(4)](normal.md)的远环界，分别对 $E(g,u)$ 和 $L_g u_F$ 求和。用两截断之差作 (1) 的测试，其二阶导数在固定紧集趋零、全局有共同上盖。先在固定 $u$ 取尾，再让 $u$ 变小，即知 $L_g u_F$ 的梯度也收敛。取极限恢复 (1) 原常数，因为截断的额外二阶导数项为 $O_g(R^{-1})$。

对 $g_k(z)=e^{-ik\cdot z}$，$r=|k|$，用 $u=c/(1+r)$，(1) 及[标记梯度 (1)](marked.md)立给
$$
             \|\nabla_y L_{g_k}u_F\|\le C d^{-3}(1+r).              \tag{2}
$$

## 双端都保留一次零点

现在要求
$$
             \|\nabla_y L_{z_j}u_F\|\le C d^{-3},\qquad j=1,2.       \tag{3}
$$
对 $F$ 是高度一的迹点、或其它应力分量的分离壳代表，满足 (3)。由[刚体转动][frame]，$L_{z_j}u_F$ 是同一位置的点导数和张量分量的预测组合。用[点插入与导数 (1)–(2)][point]取固定壳替身，按[平方标定 (8)][square]即可。若 $F$ 是迹点，则 (1)–(3) 及以下各上盖均可再乘 $C\mathfrak a_X(1)$，其中 $\mathfrak a$ 是[真面能量域稿](domain.md)的振幅包络。确实迹没有张量转动项，且[迹振幅 (3)–(5)](amplitude.md)和 05 [保留幅度的点壳 (4)][balance]的证明在固定尺度还可多取一次位置导数。

令 $0<r\le1$，
$$
                 g(z)=g_k(z)-1+i k\cdot z,\qquad
                 \rho(b)=\min(r^2 b,r).
$$
则
$$
 \boxed{\quad
          \|\nabla_y L_g u_F\|
              \le C d^{-3}(1+\log d)\rho(d),\qquad
          \int\|\nabla_y L_g u_F\|\,d^2y
              \le C r^2(1+|\log r|)^2 .
       \quad}                                                       \tag{4}
$$
这里的 $\rho$ 非质量谱。证明首式时，$d$ 有界直接用 (1)，在固定高度 $c<c_*$ 以[标记梯度 (2)](marked.md)分别估计 $E(g,c)$ 的两项。对有界部分用权与导数为 $O(r^2)$；无穷远按下一段的升层计算。以下取 $|y|$ 足够大，先扣掉
$$
             \ell_y(z)=g(y)\,\frac{y\cdot z}{|y|^2},\qquad
                            h(z)=g(z)-\ell_y(z).
$$
$\ell_y$ 斜率至多 $C\rho(d)$，故梯度费用由 (3) 给出。余下 $h(0)=h(y)=0$。$\ell_y$ 由当前标记决定，只是计算 $\nabla_y$ 取值之后的线性组合，没有对系数再求导。可用[标记梯度 (3) 下](marked.md)的共同版本。

对 $h$ 在[标记梯度稿 (2)](marked.md)的各档 $b$ 取光滑分割，首盘可调整至固定倍数，固定高度取 $c$ 充分小。各层记为 $h_b$，满足
$$
       b^{-1}\|h_b\|_\infty+\|\partial h_b\|_\infty
                                  \le C\rho(\max(b,d)).
                                                                    \tag{5}
$$
当 $b\ll d$ 时，按靠近的那个中心使用 $h$ 在该中心的零点。其余情形用 $|g(z)|\le C |z|\rho(|z|)$。若 $d$ 有界则不用扣 $\ell_y$，有界档 $b$ 的下限为固定正数，(5) 仍成立。

按 (1)，$L_h u_F$ 加 $E(h,c)$ 所付梯度至多 $C d^{-3}r^2$。对固定大小的起始盘用[标记梯度 (2)](marked.md)即可。对其他档的压力项 $C_{33}(h_b,c)$，将高度自 $c$ 升至 $c_1 b$，$c_1>0$ 固定充分小。各档均与 $F$ 有水平余量，标记也与各档分离。终值用 (5) 首项，积分用
$$
        \partial_u C_{33}(h_b,u)=C_{i3}(\partial_i h_b,u),
                  \qquad
        \int_0^{c_1 b} b^{-1}(u/b)^{\kappa-1}du\le C .
$$
因而该档的总梯度费用至多
$$
          C d^{-3}\min(1,(d/b)^p)\rho(\max(b,d)).
$$
$E$ 的切向项在高度 $c$ 直接乘一次 $c$ 后也有此界。对 $b\lesssim d$ 求和有至多 $C(1+\log d)$ 档，对 $b\gg d$ 用 $\rho(b)\le (b/d)\rho(d)$ 及 $p>1$。这证明 (4) 首式。以 $d=1/r$ 为分界按面积积分即得次式。仅在水平原点扣仿射项时，标记端的小环上没有 (5) 的 $b$，会损失这里的一次幂。

## 每个水平动量的型域

沿用[法向稿 (1)](normal.md)的 $(L_g u_F)_p$，其中动量 $p$ 可与定义面权的动量不同。对 $V=L_g u_F$，$g$ 为上面 (2)、(4) 的任一种，有
$$
  \boxed{\quad
       \|\Lambda_p^{1/2} V_p\|_p
                \le\int\|\nabla_y V\|\,d^2y
                         \quad\text{对每个 }p .
        \quad}                                                       \tag{6}
$$
可先取中心化翻号偶的有界紧支真面读数 $G$。按[单点能量转移 (3)](gradient.md)及型域梯度的平移，
$$
 \begin{split}
    &\left(\int e^{ip\cdot y}\nabla_y V\,d^2y,\
             J_p\Lambda_p^{1/2}e^{-t\Lambda_p}G\right)\\
    &\qquad =\int e^{-ip\cdot z}
                         \langle V,A\tau_z e^{-tA}G\rangle\,d^2z .
 \end{split}                                                        \tag{7}
$$
正高度 $t$ 下两份梯度按一次范数可积，在正紧时段一致。确实对第二份直接用正高度读数的梯度尾。于是取卷积可得 (7)，无需先将一般 $V$ 的逐动量梯度假定为 $J_p$ 的像。

在 $t\in[a,b]$ 积分，$0<a<b<\infty$。右侧等于
$$
              (V_p,(e^{-a\Lambda_p}-e^{-b\Lambda_p})G)_p .
$$
先由[动量空间的谱反演](momentum.md)在分布意义成立。其逐点版本由两边连续得到，右边按[法向稿 (2)–(4)](normal.md)的面片展开绝对收敛于动量范数，尾部对 $p$ 一致，各有限片配对连续。左边使用 (7) 的绝对积分。由此对每个 $p$，
$$
       |(V_p,\Lambda_p^{1/2} H)_p|
                    \le\left(\int\|\nabla_y V\|d^2y\right)\|H\|_p,
       \quad H=\frac{e^{-a\Lambda_p}-e^{-b\Lambda_p}}
                         {\Lambda_p^{1/2}}G .
$$
这些 $H$ 在半次幂图范数中稠密，因为乘子乘 $(1+\Lambda_p)^{1/2}$ 有界、无核，$\ker\Lambda_p=0$，局部面读数稠密。故由自伴性得 (6)。若 $F$ 无确定奇偶须分别处理，此处只需翻号偶扇区。

特别在 $p=k$，取 $F$ 为 $(0,1)$ 的迹点，$U_{1,k}$ 为它的预测纤维，$Y_k(F)=(L_{g_k}u_F)_k$，有
$$
 \boxed{\begin{aligned}
 \|\Lambda_k^{1/2}[Y_k(F)-(\Lambda_k+r^2)U_{1,k}]\|_k
                 &\le C\mathfrak a_X(1)\,r^2(1+|\log r|)^2
                                                    && (0<r\le1),\\
 \|\Lambda_k^{1/2}Y_k(F)\|_k
                 &\le C\mathfrak a_X(1)\,r
                                                    &&(r\ge1).
 \end{aligned}}                                                      \tag{8}
$$
仿射项用[真面能量域 (4) 下](domain.md)的旋转符号，$L_{z_i}u_F=\partial_iU_1$，故 $-ik_iL_{z_i}$ 取同动量后贡献 $+r^2U_{1,k}$。

**范围与版本**　(1) 是真面能量型域的强逼近。单独的 $C_{33}(g,u)$ 未在此证明按同一型域收敛，尤其不可从普通二次空间上 $u C_{i3}\to0$ 推出其梯度消失。[下一页](half.md)将 (8) 用于整份逆质量余项。采用标记梯度 1d5147843e25、法向通量 6a7b651902cc、单点能量转移 fd9b5342e7e9、真面能量域 f35ff6e4ed39、05 标架 6751e1b2a50f。

[frame]: ../../20261211-ising-c4-05/evolution/frame.md
[point]: ../../20261211-conformal-locality/local/point.md
[square]: ../../20261211-ising-c4-05/energy/square.md
[balance]: ../../20261211-ising-c4-05/energy/balance.md

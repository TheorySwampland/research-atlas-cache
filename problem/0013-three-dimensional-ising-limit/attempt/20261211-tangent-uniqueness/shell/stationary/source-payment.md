# 单个动量壳偏小时其前段须付的费用

采用[积分端点 (1)–(7)](source-border.md)、[高斯窗 (1)–(2)](source-window.md)、[热时间 (3)–(5)](source-history.md)及各自的候选前提。固定本题原格实际切线 $X$，取 $K_X(1)=1$。以下不另加热流历史条件，所有渐近对实际切线一致。令 $r\to\infty$，取
$$
 \begin{aligned}
   d_X(r)&=m_X(r,r),\quad
   B_X(r)=\int_{3/r^2}^1\sqrt{m_X(r,r x)}\,\frac{dx}{\sqrt x},\\
   N_X(r)&=1/(r K_X(r)),\qquad
   \theta=2\beta-1\in(0,1/2),\qquad
   \kappa=2\theta/(2-\theta).
 \end{aligned}
$$
$m_X$ 为 07 无穷远源的径向梯度密度比。$B_X$ 只是一个积分，和真面二次位置算子分开。

## 下盖

对任意 $X_j$、$r_j\to\infty$，省略下标 $j$。有
$$
 \boxed{\begin{aligned}
   & c\le B_X(r)\le C\sqrt{N_X(r)},\qquad
                  d_X(r) B_X(r)^\kappa\ge c,\\
   & B_X(r)\longrightarrow\infty
          \quad\Longrightarrow\quad d_X(r) B_X(r)^\kappa
                                                \longrightarrow\infty,\\
   & d_X(r) N_X(r)^{\theta/(2-\theta)}\longrightarrow\infty .
 \end{aligned}}                                                     \tag{1}
$$
末行加强[大动量稿 (7)](source-disk.md)。若 $d_X(r)\to0$，必有
$$
                 B_X(r)\gg d_X(r)^{-(2-\theta)/(2\theta)}
$$
其中 $\gg$ 表比值趋无穷。对大 $B_X(r)$，还可任选 $0<l\le1$ 满足
$$
       l^{3/2}g_X(l)\, B_X(r)=1,\qquad g_X=\sqrt{K_X}.
$$
则第二行有更精确的版本
$$
 \boxed{\qquad
       B_X(r)\to\infty
          \quad\Longrightarrow\quad lK_X(l)d_X(r)\longrightarrow\infty .
       \qquad}                                                      \tag{2}
$$
这也适用于用 $M_X(1,r)=\|W_{r,1}\|^2$ 替换 (1)、(2) 中的 $d_X(r)$。不声称 $d_X(r)$ 自身有共同正下盖。

## 一份缩短的热时间

记 $B'_X(r)=\int_0^1\sqrt{M_X(s,r)}\,ds$。有
$$
             B'_X(r)\asymp B_X(r),\qquad B_X(r)\ge c>0
                                    \qquad (r\text{ 充分大}).        \tag{3}
$$
确实 $m_X(r,r x)$ 在该段至多 $C N_X(r)$，给 (1) 的上界。若沿某列 $B_X(r)\to0$，可先令 $X\to X_*$。由非增性 $d_X(r)\to0$，与[积分端点 (2)](source-border.md)矛盾。按[时间稿 (5)](source-history.md)及其后两条单调夹逼，
$$
        c B_X(r)-o(1)\le B'_X(r)\le C B_X(r)+o(1).
$$
具体只在 $s\ge4/r^2$ 上用高斯平均，下盖按 $x=2s$、上盖按 $x=s$。起点损失和 $s<4/r^2$ 的费用均为 $O(r^{-1}\sqrt{N_X(r)})$。开方后的高斯平均误差按原稿可积且积分趋零。故 (3) 成立。

若 $B_X(r)\to\infty$，所列 $l$ 存在，因 $l^{3/2}g_X(l)$ 连续、在一处为一且在零端趋零。对任意这样的 $l$，由滑动磁幂有
$$
       l\longrightarrow0,\qquad
       lK_X(l)\le C l^{-\theta}\le C' B_X(r)^\kappa .
$$
换长度单位 $Y=X_{[l]}$，令 $r'=r/l,\ t=l^2$。由[换元公式](source-disk.md#热方程的源)，
$$
 \begin{aligned}
        t M_Y(t,r')&=lK_X(l) M_X(1,r),\\
        \int_0^t\sqrt{M_Y(s,r')}\,ds
                &=l^{3/2}g_X(l)\,B'_X(r)\le C.
 \end{aligned}                                                      \tag{4}
$$
并有 $t\ge(r')^{-2}$。在[积分端点 (6)–(7)](source-border.md#时间端点)只求从零到 $t$ 的费用，使用 $[l_0/4,l_0/2]$ 支付档 $[l_0,2l_0]$ 时只需 $l_0\le t$。因此 (4) 次行及 $t\to0$ 已经足够，毋须 $t$ 以后的上盖。对每个固定的双楔质量窗 $f$ 都有
$$
         \|b^Y_{r',t}(\cdot;f)-\overline{f(0)}
                       G_t(\cdot-2r't e_1)\|_1\longrightarrow0 .
$$

取 $f(0)=1$，在以 $2r't e_1$ 为心、半径 $\sqrt t$ 的圆盘上积分。高斯质量为固定正常数，由 Cauchy，
$$
             c_0\le \liminf_j
             \sqrt{t M_Y(t,r')}\ \|f\|_{L^2(\rho_Y)} .
$$
可选这类固定窗使 $\sup_Y\|f\|_{L^2(\rho_Y)}$ 任意小。确实 $\rho_Y([0,d])\le C d^{2\alpha-1}$ 于 $0<d\le1$，大端也有共同多项式上盖。先取支在任意小区间的偶光滑窗，中心值一；再用 05 [双楔波 (4)][packet]的稠密性在 Schwartz 拓扑逼近，除以中心值。因此 $t M_Y(t,r')\to\infty$。代回 (4) 给 (2) 的热流版本。这里先固定每一枚窗再取列极限，未要求将越来越窄的窗放在一致估计中。

## 回到一枚动量

由[高斯窗 (2)](source-window.md)在 $t=1$ 应用，中心为 $2r$。非增性和 $p<r$ 的指数尾给
$$
       2\pi M_X(1,r)\le d_X(r)+O(r^{\theta-1}\log^3 r).
$$
乘以 $B_X(r)^\kappa$ 后误差仍趋零，因
$\theta-1+\theta\kappa/2=(3\theta-2)/(2-\theta)<0$。故得 (2) 及 (1) 第二行。当 $B_X(r)$ 有界，由[积分端点 (2)](source-border.md)在 $x=1,2$ 及实际切线紧性，$d_X(r),M_X(1,r)$ 的下极限均严格为正。与 (3) 及第二行合起来得第一行。最后 $N_X(r)\to\infty$ 一致，因 $\alpha>1/2$。在 $B_X(r)$ 有界列用上述共同正下盖，在 $B_X(r)\to\infty$ 列用前两行即得末行。

上述估计对 $d_X(r)$ 取小值的可能性给出代价。与识别固定所需的锐**上盖**仍有距离。

[packet]: ../../../20261211-ising-c4-05/energy/packet.md

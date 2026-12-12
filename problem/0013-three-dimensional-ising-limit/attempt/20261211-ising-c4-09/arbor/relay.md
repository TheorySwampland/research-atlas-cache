# 大磁荷下混合导数的下界趋于单极的系数二

Lacia，ising-max-09。候选。采用 04 [外壁 (1)–(4)](../../20261211-scale-information/potential/bound.md)（b05a7449，含 09 [无源半圈](entire.md)、[有限站时钟](clock.md)和[只用一张相位 (2)](phase.md)），04 [正方向三角 (4)](../../20261211-scale-information/gap/cone.md)及[混合导数 (2)–(5)](../../20261211-scale-information/gap/relay.md)（12ef8741），09 [单站加角 (2)](../projection/lift.md)（e999ae0a）。本页把混合导数稿远处比较中的 $g_L J\ll1$ 条件去掉。无需对两枚微分方向作空间分离。

## 结论

题定三维最近邻单位耦合、精确临界、零场、无限体积自由态的任一实际磁切线 $X$，可取任意正倍数。$u,a,b$ 是支在同一 $Q_R$ 中的非负有界体窗，$F_X(u)<1$，$g_R=g_X(R)$，令
$$
        J=J_X(u)=\frac{\ell_X(\sin X(u))}{E\cos X(u)},\qquad
        J_a=D_aJ_X(u),\quad J_{ab}=D_aD_bJ_X(u),\qquad
        T=g_R J .
$$
$\ell_X(X(f))=\int f$。有模型常数 $C,\zeta>0$，在 $T\ge1$ 时
$$
              \boxed{\qquad
                   J J_{ab}\ \ge\ (2-C T^{-\zeta}) J_a J_b .
              \qquad}                                             \tag{1}
$$
小 $T$ 仍有 $J_{ab}\ge0$。允许逐行改变场、窗、正单位、尺度和密度上盖。这里给的是下盖，不要求同一位置两个方向的二阶导数还有相同的上盖。

## 从原表到单站平移

固定本行，先用实现格。接下来到传格处都用原格单位，$R$ 表对应格半宽，必要时扩大趋一倍，$g=g_R$ 为原格二点根，$J,J_i$ 亦按原格，$J_i=D_i J$。用 $u$ 表已经换成格单位的源，在 $\Sigma=\partial Q_{8R}$ 取
$$
       A_\Sigma=E[e^{i\sigma(u)}\mid\sigma_\Sigma]/M(u).
$$
在充分晚的格上有
$$
 \boxed{\qquad
       \|A_\Sigma\|_\infty\le C(1+gJ),\qquad
       \|D_a A_\Sigma\|_\infty\le C g J_a ,
 \qquad}                                                          \tag{2}
$$
任意非负格方向 $a$ 支持于 $Q_R$。首式用 04 外壁 (2) 及 09 单相位 (2)，检查相位与截顶的半宽用 $8R$。

为得次式，取任一站 $i\in Q_R$，$\lambda=1/g+J$。按单站加角 (2)，可只增加 $i$ 的角且仍严格在首根以前，使新表满足
$$
       A'_\Sigma=A_\Sigma+\lambda D_i A_\Sigma,\qquad
       J'=J+\lambda J_i,\qquad q'_j=q_j+\lambda \Gamma_{ij}.
                                                                    \tag{3}
$$
$J$ 的式子从点版本送远，或对单站的分子分母直接计算。此处只用一个有限 $\lambda$，撇号表示新表。

核对新表的适用范围。对于这份固定体窗，$M(u)$ 在晚期有本行自己的正下界，$gJ$ 有本行自己的有限上界，由 t13s [远端传递 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)（176765b9）。原表在全部 $i\in Q_R$ 上 $q_i\le C_{\rm 行}g$。确实用给定 $\sigma_i=+,-$ 的零场有序耦合与正弦的一阶 Lipschitz 界，
$$
    |E[\sigma_i\sin\sigma(u)]|
         \le \sum_j u_j G_{ij}\le C_{\rm 行}g ,
$$
最后一步用体窗有界、格胞换算和二点局部可积性。所需外环上的 $j$ 也有同一上盖，且其最小半径为 $8R/6>R$。所以 $\Gamma_{ij}\le G_{ij}+q_i q_j\le C_{\rm 行} g^2$，由 (3) 得 $q'_j\le C'_{\rm 行}g\to0$，对全体 $i$ 一致。这样原表及每张新表都可在原格应用 04 外壁 (2) 和 09 单相位 (2)。**没有**把新表当作固定的有界体窗。$J_i\ge1$ 来自 $\Gamma_{iy}\ge G_{iy}$ 后送远。因此
$$
       \|D_i A_\Sigma\|_\infty
        \le C(1+gJ)/\lambda + C g J_i\le C' g J_i .
$$
乘非负 $a_i$ 求和得 (2)。只有进入原格定理的行号用过 $C_{\rm 行}$。

## 远一点的四个读数

以下用 $gJ\ge1/2$。选 $L\gg R$，$z=L e_1$，$G_L=g_L^2$，$d=R/L$。将 $A_\Sigma$ 再投影到 $\partial Q_{\lfloor L/8\rfloor}$，记为 $1+E+i O$，分别按自旋翻号的偶、奇读数分开，$E$ 均值零。令 $B$ 为中心自旋给定该壁的预测，$B_z$ 为 $z$ 给定自身半宽 $L/8$ 盒壁的预测。由 t13s [有号投影 (1)–(2)](../../20261211-tangent-uniqueness/higher/signed.md)和[偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)（176765b9），(2) 给某个 $\gamma>0$ 使
$$
 \begin{aligned}
    \|O-J B\|_\infty&\le C d^\gamma g_L J,&
    \|E\|_\infty&\le C d^\gamma (g_L/g)^2 g J,\\
    \|D_a O-J_a B\|_\infty&\le C d^\gamma g_L J_a,&
    \|D_a E\|_\infty&\le C d^\gamma (g_L/g)^2 g J_a .
 \end{aligned}                                                     \tag{4}
$$
奇部远系数为 $J,J_a$，因给壁不改变与无穷远自旋的配对。偶部原壁范数上盖用 $1+gJ\le3gJ$。给定壁的算子始终用零场，故导数和投影可交换。未对近似余项求导。

复用 04 混合导数 (4) 的两壁计算，
$$
 \begin{aligned}
      q_z &= E_0[O B_z], & \Gamma_{az}&= E_0[(D_a O)B_z],\\
      J_z &=1+J q_z+\ell(E B_z),&
         J_{az}&=J_a q_z+J\Gamma_{az}+\ell((D_a E)B_z).
 \end{aligned}
$$
两壁上 $E_0[B B_z]=G_L$，$\|B_z\|_\infty\le C g_L$，远端泛函在直径 $O(L)$ 的宿主上由 $C/g_L$ 乘一次范数上盖。因此 (4) 给
$$
 \begin{aligned}
    q_z&=G_L J(1+O(d^\gamma)),&
    \Gamma_{az}&=G_L J_a(1+O(d^\gamma)),\\
    J_z&=1+G_L J^2(1+O(d^\gamma)),&
    J_{az}&=2G_L J J_a(1+O(d^\gamma)).
 \end{aligned}                                                     \tag{5}
$$
比如最后一项的绝对误差另有 $C d^\gamma G_L J_a/g$，用 $1/(gJ)\le2$ 吸收。因此不论 $G_L J^2$ 多大 (5) 都成立。

## 同一个中间点

假设 $a,b$ 非零，04 正方向三角 (4) 用远标、固定中间站 $z$ 给
$$
       \frac{J_{ab}}{J_a J_b}
        \ \ge\ \frac{J_{az}/J_a+J_{bz}/J_b-2q_z}{J_z}
        \ \ge\ (2-C d^\gamma)\frac{G_L J}{1+G_L J^2}.
                                                                    \tag{6}
$$
取 $L$ 为 $R(gJ)^{1/(2\beta)}$ 的充分大固定倍数并取整，$\beta$ 为滑动上幂。$g_L/g\gtrsim d^\beta$，故 $G_L J^2\gtrsim gJ$。于是原格已有 (1)，指数可取 $\zeta=\min(1,\gamma/(2\beta))$，常数吸收小 $gJ$ 范围。

固定输入后传格，$J,J_a,J_b,J_{ab}$ 同除以格胞磁单位，$g$ 乘该单位。由远端传递 (3)、固定窗指数矩及非零分母，四个量都收敛到题定切线的相应读数。若实际 $T\ge1$，晚期格的 $gJ\ge1/2$。故得 (1)。在实际体窗的连续坐标上不必为中间站 $z$ 另选一个共同极限。

## 使用范围的核对

04 b05a7449 的新部分，本端只核了[实场归纳 (1)–(7)](../../20261211-scale-information/potential/induction.md)的先后次序、[体积递推 (1)–(4)](../../20261211-scale-information/potential/volume.md)的迹与两种谱截取、[半圈矛盾 (3)–(9)](../../20261211-scale-information/potential/growth.md)的阈值及增长。小盒数固定在选大实强度前，Cayley 回传在开右半平面进行。体积式的 $k\log k$ 系数不随步长趋零，负谱只用实际极限的平方和。递推只用任意给定起点后的有限个固定倍率，所有时刻沿同一半圈列。未见这几步的矛盾，仍按候选及部分复核使用，没有重审更上游的整链。

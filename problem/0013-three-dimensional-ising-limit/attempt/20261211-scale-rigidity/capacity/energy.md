# 任意正源的磁荷等价于二点核给出的三次能量容量

固定三维最近邻、精确临界、零场、无限自由态。以下使用[正源合并定理 (1)](loss.md)的条件输入。**结论不要求任何切线有尺度律，也不要求二点唯一。** 对有限支撑的 $h_i\in[0,\infty]$，$Q(h)$ 为[合并稿](loss.md)里的原格磁荷。对非负有限测度 $\nu$ 记 $|\nu|$ 为总质量、$d(x,y,z)$ 为三点在最大范数下的直径，$q_r=G(r e_1)$、$q_0=1$。置
$$
  \mathcal E(\nu)=\sum_{x,y,z}q_{d(x,y,z)}\nu_x\nu_y\nu_z,\qquad
  C(h)=\sup\{|\nu|:0\le\nu\le h,\quad \mathcal E(\nu)\le|\nu|\}.
$$

**定理。** 常数不依赖直径、站数、强度及源的形状，
$$
              \boxed{\qquad c C(h)\le Q(h)\le C_0 C(h).\qquad}      \tag{1}
$$
特别是对任意非空有限站集 $D$，
$$
      Q(+\infty\,{\bf1}_D)\asymp
                    \big[\min_{\nu\in\mathcal P(D)}
                                        \mathcal E(\nu)\big]^{-1/2}. \tag{2}
$$
$\mathcal P(D)$ 是其上的概率。此处只比较常数倍，不据此声称比值或形状常数收敛。

## 下界

对非负有限站场 $f$，
$$
 Q(f)\ge |f|-P_3(f),\qquad
        P_3(f)=-[t^3]Q(tf)\le C_1\mathcal E(f).       \tag{3}
$$
说明第一步。对有限图每个远站 $u$，$z\mapsto m_{zf}(u)$ 在右半平面全纯且实部非负，是实轴取实值的奇函数。由[正实部与离散表示][pick]所用的半平面表示，
$$
        m_{zf}(u)=\int_{[0,\infty)} \frac{z}{1+\lambda z^2}
                                                     d\rho_u(\lambda)
$$
其中测度非负。只需在正实轴上用 $1/(1+x)\ge1-x$。亦可由 $\tan$ 型极点展开取系数；零附近解析，故前两项有限。于是 $m_f(u)\ge[t]m_{tf}(u)+[t^3]m_{tf}(u)$。先自由耗尽，再同除 $G(u)$ 送远，系数传递只用有限支撑，且 $\ell(\sigma_i)=1$。

第二步是四点换源上界。令 $x,y$ 达到三点直径。对第四点 $u$，
$$
      0\le-\kappa_4(\sigma_x,\sigma_y,\sigma_z,\sigma_u)
                                      \le 2 G(x-y)G(z-u).
$$
由标准双电流式，或[三标源荷稿][vertex]，允许重合。除 $G(u)$ 送远，带上 $1/3!$ 求和即得 (3)。所以若 $0\le\nu\le h$，$\mathcal E(\nu)\le|\nu|$，取固定 $0<t_0\le1$ 使 $C_1 t_0^2\le1/2$，用 FKG 得 $Q(h)\ge Q(t_0\nu)\ge t_0|\nu|/2$。

## 上界的质量分配

将 $h$ 的支撑放进一枚边长 $2^J$ 的格立方，按二幂划分到单站。对树上的盒 $B$ 令 $a_B=Q(h{\bf1}_B)$，$r_B$ 是边长。设孩子为 $B_i$，写 $a_i=a_{B_i}$，$S=\sum_i a_i$。有
$$
   S-a_B\ge c q_{r_B}\big(S^3-\sum_i a_i^3\big).                   \tag{4}
$$
确实把至多八个孩子依次合并。到第 $j$ 个之前的磁荷按单调性至少是每个已加孩子的磁荷，因而至少为部分和的八分之一。每次按[合并稿 (1)](loss.md)花费至少常数乘 $q_{r_B}$ 及该步部分和立方的增加量，因为 $(a+b)^3-a^3-b^3=3ab(a+b)$。相加即得 (4)。

在根赋质量 $s_B=a_B$，每步按 $s_i=s_B a_i/S$ 分给孩子，$S=0$ 时全部赋零。因为 $a_B\le S$，始终 $s_B\le a_B$。末端质量组成 $\nu$，满足
$$
             |\nu|=Q(h),\qquad \nu_x\le Q(h_x{\bf1}_x)
                                    =\tanh h_x\le h_x .
$$
关键望远镜是
$$
 \begin{aligned}
    \frac{s_B^3}{a_B^2}-\sum_i\frac{s_i^3}{a_i^2}
         &=s_B^3\left(\frac{1}{a_B^2}-\frac{1}{S^2}\right)\\
         &\ge (s_B/S)^3(S-a_B)\\
         &\ge c q_{r_B}\big(s_B^3-\sum_i s_i^3\big).                \tag{5}
 \end{aligned}
$$
零质量项取零，整盒无质量时不作除法。末端 $a_x\le1$，从而树上求和得
$$
 \sum_{B\ \mathrm{非叶}} q_{r_B}\big(s_B^3-\sum_i s_i^3\big)
                              +\sum_x\nu_x^3\le C Q(h).
$$

## 不必随机移动网格

按[合并稿引入的滑动幂](../response/addition.md)，$\sum_{j\ge i}q_{2^j}\le C q_{2^i}$，并有固定倍径的比较。对 $\nu$ 的每个有序三元组，(5) 的差项正好将其质量积计在最小的共同祖先，若三点重合则计在叶。加上全部更大祖先的权仍只多常数。因此
$$
                  \sum_{B} q_{r_B} s_B^3\le C Q(h).               \tag{6}
$$
三点可能跨过分割面，最小共同祖先的边长可以远超直径。为此按真实直径分二幂层。直径在 $(2^{j-1},2^j]$ 的三点，其所在边长 $2^j$ 的格盒必在同一盒及它的固定个邻盒之内。故该层质量积之和至多 $C\sum_{r_B=2^j}s_B^3$，由有限项和的立方上盖和有界重数即得。重合三点直接用单站项。乘各层 $C q_{2^j}$ 用 (6) 得 $\mathcal E(\nu)\le C Q(h)$。再把 $\nu$ 缩小固定倍，满足容量约束即证 (1) 上界。(2) 由齐次性。

## 与其它容量的区别

(2) 用的是含三个独立位置、读其直径的能量，核为零场二点。它描述给定正源本身在无穷远的磁荷。此前的[双流容量][current]使用平方二点核，控制的是另一种分量命中量。与 t13v 的[硬钉磁荷选择][selector]衔接时，(1) 提供统一的几何上盖和下盖，未固定其精确比例。

[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[vertex]: ../../20261211-tangent-uniqueness/rigidity/vertex.md
[current]: ../../20261211-tangent-uniqueness/core/hit.md
[selector]: ../../20261211-ising-kac-fold/extremal/capacity.md

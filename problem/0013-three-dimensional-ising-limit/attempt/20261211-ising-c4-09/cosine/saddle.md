# 一盒多窗的首根面系数界

沿用[远移稿](retreat.md)的模型、实格宽和输入，另用[正虚窗](../tube.md)、[首根凸性](../angle.md)及[差窗下盖](difference.md)。本页给单盒多重指标估计，用于两盒内各有有限多种固定窗的格上比较。不需 C。以下仍为所引候选稿下的推导。

## 结论

给定有限张非零非负光滑紧支实窗 $f_1,\ldots,f_d$，不必线性无关，支撑可重叠。用原格方差单位，写
$$
  X_s(z)=\sum_{i=1}^d z_i X_s(f_i),\qquad M_s(z)=E e^{\mathrm i X_s(z)},
     \quad H_s(z)=u_s^{-1}\ell(\sin X_s(z)),\quad J_s=H_s/M_s .
$$
令 $F_s(v)$ 为 $M_s(t v)$ 的第一正根倒数，定义在非负正交锥上。对 $\alpha\in\mathbb N^d$，$N=|\alpha|$，置
$$
   D_s(\alpha)=\max_{v\ge0,\ F_s(v)\le1} v^\alpha,\qquad
   W_s(\alpha)=\frac{\sqrt{1+N}}{D_s(\alpha)\prod_i\sqrt{1+\alpha_i}} .
$$
空次幂取一。存在常数 $s_0,c,C,R>0$，只依这张表和参考单位。对任意 $s\ge s_0$、在闭多圆盘 $|z_i|\le R$ 的邻域全纯的 $B$，有
$$
 \boxed{\begin{aligned}
  |[z^\alpha] B/M_s|&\le C W_s(\alpha)\sup_{|z_i|\le R}|B(z)|,\qquad &&\text{全部 }\alpha,\\
          [z^\alpha] J_s&\ge c W_s(\alpha) &&(N\text{ 奇}),\\
          [z^\alpha] J_s^2&\ge c W_s(\alpha) &&(N\ge2\text{ 偶}).
 \end{aligned}}                                                     \tag{1}
$$
上盖对任意分子有效，包括两盒投影留下的解析误差。常数无须随次数增长。

## 首根面的紧性及正方向

$F_s$ 坐标非减、凸、正齐次。各坐标轴首根落在固定正紧区间，故 $F_s=1$ 的非负部分留在 $c_0\le\sum_i v_i\le C_0$。$R$ 取大于 $2C_0+2$。沿任意趋于无穷的实格宽序列，可再取一列有实际切线 $X$，$M_s,H_s$ 及各固定阶导数在复紧集上一致收敛，由[磁荷传递 (3)][charge]、Wick 和解析性。对任何 $F_s(v)=1$ 的变点再取收敛子列，极限仍为首根点，由极限的单根及 Lee–Yang。由[严格 Rayleigh (1)][ray]、[远端严格界 (1)][far]及径向导数为负，有一致的
$$
     c_1\le -\partial_i M_s(v)\le C_1,\qquad
     c_1\le H_s(v)\le C_1
                   \quad(F_s(v)=1,\ v\ge0) .                       \tag{2}
$$
特别地，每个这样的点可用任一坐标作首根图的解析隐函数，图的邻域和各固定阶导数界可统一选取。极限 $F$ 也有同样的首根面性质。若 $0\le w\le v$ 且 $w\ne v$，则 $F(w)<1$，因从 $v$ 出发的一小段严格下降，再用单调性。格上对所有充分大的 $s$ 亦然。

固定切线上的首根点 $v$。在多圆盘 $|z_i|\le v_i$ 内，极限配分仅在 $z=v,-v$ 消失。确实由[正虚窗及其符号扩张](../signed.md)，只要 $F(|\Re z|)<1$ 即无零。余下须逐项 $z_i=\pm v_i$。若两种非零符号都有，则相应正、负子窗各严格在首根前，由[差窗下盖](difference.md)仍不为零。这里 $|\Re z|$ 先在系数上逐项取绝对值，所以不需各窗互离。

## 固定次数的严格性

对固定奇数 $N$ 和任意给定 $\alpha$，先证切线极限的 $[z^\alpha]J$ 严格正。取 $\alpha_i>0$，对 $z_i$ 求一次导数。格上先把 $\ell$ 写成一枚远自旋除以相应二点。按[删根式 (2)–(3)][delete]，在有限自由宿主上，导数在零的级数是各个正向标记 $x$ 与远站 $y$ 的二点权乘
$$
         E_{xy,\varnothing}\exp(2 b_D(z)),\qquad
         b_D(z)=\log\frac{M_D(z)}{M_s(z)} ,
$$
再加权求和，分母、分子暂均用有限宿主，远站归一及 $u_s$ 换元如[磁荷传递][charge]。这里 $D$ 是删去双流完整根分量后的余图，$b_D$ 每个系数非负。其二次项是原图与余图的磁方差二次型之差的一半。

固定这一张窗表，原图每一对窗的二点都有统一正下界，由二点全尺度下盖取两块分离小窗即可。取足够大的固定 $A$。在
$$
                  \operatorname{Var}_{D} X_s(A\mathbf1)\le1
$$
事件上，余图每一对窗的二点都至多 $A^{-2}$，故 $b_D$ 二次项的每个二次系数都有统一正下界。该事件有统一正比例的带端权。具体用[远端严格界证明 (2) 之前的删根小方差事件][far]，以 $A\sum_j f_j$ 为所需的固定方差窗，$x$ 取在 $f_i$ 的正平台内，$y$ 在足够远处。该稿在 Cauchy–Schwarz 之后给事件质量至少 $c G(x,y)$，并允许 $y$ 在格极限前任意远，有限自由宿主按各位置充分耗尽。故在指数级数中只保留 $(N-1)/2$ 份二次项，其 $z^{\alpha-e_i}$ 系数有正下界。乘回正平台上的格权，总量经 $u_s^{-1}$ 和远站二点归一仍有固定正下界，因为 $A_s u_s=s^3$。先自由耗尽再送远站，最后取格极限，固定阶系数按[磁荷传递][charge]收敛。$N=1$ 也直接由积分读出。由紧性得任意有限多个固定奇次数的第二行。第一行在有界次数只需零附近小圆及 $W_s(\alpha)$ 的正下界。

## 最大点与一维留数

以下允许 $s,N$ 同时趋于无穷，证明沿每列都能取子列满足 (1) 前两行的同阶界。若缺统一常数和门槛，即能令 $s\to\infty$ 且相应比值无界或趋零，固定次数已排除，故此方法足够。对第一行可设 $\sup |B|\le1$，分子允许随列变化。

取 $D_s(\alpha)$ 的最大点 $v$。删去 $\alpha_i=0$ 的坐标，其系数提取就是在该坐标取零，最大时也可把它置零。抽子列使剩余下标固定。最大点各剩余坐标正，$F_s(v)=1$。令 $j$ 是 $m=\alpha_j$ 最大的一项，也取定同一 $j$。由拉格朗日乘子及 (2)，
$$
     \frac{v_i\partial_i M_s(v)}{v_j\partial_j M_s(v)}
           =\frac{\alpha_i}{m},\qquad
             v_i\asymp \alpha_i/N,\qquad v_j\asymp1 .             \tag{3}
$$
再取子列使 $v$ 收敛、$\alpha_i/N$ 有极限、每枚 $\alpha_i$ 或固定或趋于无穷。记 $I$ 为除 $j$ 外占比有正极限的下标。其余下标的 $v_i\to0$。

对 $i\ne j$ 取 $z_i=v_i e^{\mathrm i\theta_i}$，记这些参数为 $z'$。先提取 $z_j^m$。当 $I$ 的所有角都在零附近时，$z_j$ 在 $v_j$ 附近有单根 $r(z')$。在 $I$ 的所有角都在 $\pi$ 附近时有相反的根 $-r(-z')$。若 $I$ 为空，两项同时保留。角邻域取小而固定，所有小占比坐标的角不受限。除这两种根外，所有根离开 $|z_j|\le v_j(1+\delta)$，$\delta>0$ 沿此子列固定。这由前述极限多圆盘的零集和局部单根图，按紧性即得。

具体可在相应角邻域将每个指定的简单极点从 $B/M_s$ 中减去，剩余函数在 $|z_j|\le v_j(1+\delta)$ 一致有界。根图内用解析除法与 (2)，图外用紧性，角邻域边界上指定根也与 $|z_j|\le v_j$ 保持正距。若没有指定极点，原函数已有该界。故将所取系数乘以 $D_s(\alpha)=v^\alpha$ 后，除 $O((1+\delta)^{-m})$ 外，正根贡献是下式的归一角积分，
$$
  \frac{-B(r,z')}{r\partial_j M_s(r,z')}
     (r/v_j)^{-m}\exp\left(-\mathrm i\sum_{i\ne j}\alpha_i\theta_i\right).
                                                                      \tag{4}
$$
负根贡献由全体坐标取反得到。$B=H_s$、$N$ 奇时它和正根贡献相同。

## 所有增长速度的角积分

在正根图内有
$$
      |r|/v_j\ge1+c\sum_{i\ne j} v_i(1-|\cos\theta_i|).            \tag{5}
$$
确实零点要求 $F_s(|\Re z|)\ge1$。正根图取小邻域，$\Re r>0$，其余坐标的实部绝对值不超过 $v_i$。首根图在实非负坐标上的偏导由 (2) 统一严格负，代入这些缩小的坐标即得 (5)。由 (3)，(4) 的模因此被
$$
                    C\exp\left(-c\sum_{i\ne j}\alpha_i\sin^2\theta_i\right)
$$
控制。逐角积分给 $C\prod_{i\ne j}(1+\alpha_i)^{-1/2}$，恰与 (1) 第一行需要的量可比。

证 $B=H_s$ 的下盖。对趋于无穷的 $\alpha_i$，按靠近零或 $\pi$ 把圆分为两个半圆，从所选中心用 $x_i/\sqrt{\alpha_i}$ 作角坐标。有界的 $\alpha_i$ 保持全圆。换元后上式给统一可积的高斯上盖。正根图中 $i\in I$ 只需零分支。为算逐点极限，在 $z'=v'$ 处写 $d_i=v_i(e^{\mathrm i\theta_i}-1)$。由 (3) 和解析隐函数，
$$
 -m\log(r/v_j)=
      \sum_{i\ne j}\alpha_i(e^{\mathrm i\theta_i}-1)
       +m\sum_{i,l\ne j} B_{il}d_i d_l+O(m\|d\|^3),                \tag{6}
$$
其中矩阵实且有界。若某个增长的下标用了 $\pi$ 分支，把这些下标的次数之和记为 $b$。则 $b\to\infty$、$b=o(m)$。在固定换元角下，第一项实部为 $-2b+O(1)$，其它项 $O(1+b^2/m)=o(b)$，故贡献趋零。

当所有增长下标都用零分支时，$d=O(m^{-1/2})$。第一项和 (4) 的线性相位抵消后，增长下标给 $-\sum x_i^2/2+o(1)$；二次项沿子列趋于一个实二次型，因为 $\sqrt m\,d_i$ 在这些下标上极限为纯虚线性式，固定次数下标上趋零。总的实二次型由 (5) 至多为 $-c\sum x_i^2$。故高斯积分严格正。每枚固定次数 $a$ 的角则独立给
$$
    \int_{-\pi}^\pi e^{a(e^{\mathrm i\theta}-1)-\mathrm i a\theta}
                           \frac{d\theta}{2\pi}
                        =e^{-a}a^a/a!>0 .
$$
(4) 的首因子沿子列趋于严格正数，由 (2) 即得。支配收敛表明在除去增长角的 Jacobian 后，正根项趋于严格正数。与负根项相加，得 (1) 第二行。

最后对正偶 $N$，取最大下标 $j$。第二行已经使 $J_s$ 逐项非负，且 $[z_j]J_s\gtrsim1$。有 $W_s(\alpha-e_j)\gtrsim W_s(\alpha)$。当 $N$ 大时，在 $\alpha-e_j$ 的最大点，$v_j$ 按 (3) 仍有统一正下界，故 $D_s(\alpha)\gtrsim D_s(\alpha-e_j)$；有界次数用紧性。保留一次项乘 $\alpha-e_j$ 项即得第三行。

[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[far]: ../../20261211-scale-rigidity/zero/remote.md
[delete]: ../../20261211-conformal-locality/choice/magnetic/delete.md

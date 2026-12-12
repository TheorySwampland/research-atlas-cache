# 相交法向交换差在整个光滑域上的极限

**第三批，候选条件证明。** 沿用[单磁推进 (1)–(4)](boost.md)的单位与符号。本页只用[三阶余量 (1)](current.md)的无权版本，另用本端[能量图 (2)、(4)](../action/graph.md)和 t16x [实时磁网 (1)–(5)](../../20261211-ising-kac-fold/modular/energy.md)、[楔半圈](../../20261211-ising-kac-fold/modular/wedge.md)，t16w [点插入 (2)](../../20261211-conformal-locality/local/point.md)、[刚体通量 (8) 后](../../20261211-conformal-locality/choice/comparison/flux.md)及其候选前提。以下用 Poincaré 群的光滑向量域 $\mathcal S_P$，固定任一实际磁切线。无需伸缩律或双楔表示。

## 结论

记 $n$ 为 $x$ 方向动量，$B_x,B_y$ 为正向推进生成元，$J$ 为逆时针平面转动生成元，三者取自伴约定，群为 $e^{ir B_i},e^{irJ}$。$B_\epsilon=e^{-i\log(\epsilon)B_x}$，$\tau=\sqrt2\epsilon$。位置权 $f,g$ 光滑紧支实值，记
$$
     C(f,g)=[L_g,L_f],\qquad v=g\nabla f-f\nabla g .
$$
对于 $\phi,\psi\in\mathcal S_P$，写 $\phi_\epsilon=B_\epsilon^*\phi$ 等。令 $r=-\log\epsilon$，
$$
        \nu_r(F)=\tau\langle\phi_\epsilon,L_F\psi_\epsilon\rangle .
$$
相同两槽时这是一份非负测度。写 $\dot\nu$ 表对 $r$ 求导，则有
$$
 \boxed{\begin{aligned}
    \tau\langle\phi_\epsilon,C(f,g)\psi_\epsilon\rangle
       &=i\nu_r(v_x)+\tfrac i2\big(\dot\nu_r(v_x)
                             +\nu_r(x\operatorname{div} v)\big)
                                      + O_{f,g,\phi,\psi}(\tau^{p-1}),\\
    \lim_{\epsilon\downarrow0}\tau
          \langle\phi_\epsilon,C(f,g)\psi_\epsilon\rangle
                   &=i\langle\phi,H_{v_x(0,\cdot)}\psi\rangle .
 \end{aligned}}                                                      \tag{1}
$$
$0<\tau\le1$，$1<p<\min(3/2,p_{\rm wall})$。$C$ 仍为弱配对。第一行保留同一推进下的真实梯度及其导数。第二行才将 $L$ 换为光向荷，未在这一步附加速率。第一行误差对固定共同支撑、函数 $C^4$ 范数有界及有界的光滑向量族一致。对 $g=1$ 也成立，此时将给出一条关于 $\nu_r$ 的方程。

## 欧氏预测与群生成元的同一图

需要在 $\mathcal S_P$ 上使用如下结论。若有限个紧支实第一权 $f_j$ 和紧支或仿射第二权 $g_j$ 满足
$\sum_j(g_j\nabla f_j-f_j\nabla g_j)=0$，则[三阶余量 (1)](current.md)的上盖仍成立，仿射 $L_{c+d\cdot Y}$ 在左边用 $cA+d\cdot B$。说明这一步以避免假设所有解析向量都是真面有界预测。

按实时磁网稿，取实时间磁字的真空向量分布，依次插槽为 $(z_j,Y_j)$，从左到右满足 $0<\Im z_1<\cdots<\Im z_m$，空间 $Y_j$ 实。先以光滑紧支位置测试涂抹。首点和相邻差在前向管内，向量值全纯，见楔半圈稿在 (2) 下的管表示。其实 Poincaré 变换通过各点的共同实变换作用。因而向量属于 $A,B_i,J$ 的公共图，图分量由相应位置微分给出，尤其
$$
             iB_i=\sum_j\left(Y_{j,i}\partial_{z_j}
                                      +z_j\partial_{Y_{j,i}}\right)
                                                                    \tag{2}
$$
作用于点字。可先在管内各坐标逐点微分，再做紧支积分。这里用一般时空管，移动时同时改变虚空间坐标。

在 $z_j=i t_j$ 的子集，向量恰为正高度的欧氏磁字预测，可用有界紧支的读数表示。具体对分离高度上的每一枚磁点用两两不交的有缓冲小球，取点插入稿的有界磁壳代表。在任一底面测试下逐个替换，不改变乘积的预测。固定小支撑组上可在同一外壳把中心连续移动，积分后仍为有界预测。微小的共同欧氏旋转只需旋转这份代表，因壳与底面和其它壳仍互隔。由刚体通量，$L_{Y_i}$ 就是欧氏旋转速度 $(\dot t,\dot Y_i)=(Y_i,-t)$ 的负导数。为核对适用范围，可在旋转群上取小光滑卷积，把代表换为沿该速度强可微的有界读数。刚体通量的弱式由固定缓冲的应变壳与近似传递到这些读数，见同稿 (8) 后的刚体证明。卷积去掉时导数按点壳导数界在预测空间收敛。$L_{Y_i}$ 的配对一致由其对称性给出，将它移到固定有界正高度测试上即可。按 (2) 在纯虚时间的符号，此负导数正是 $B_i$。$L_1=A$ 也同样成立。

[三阶余量 (9)](current.md)给出该零速度组合的配对等式，右边延拓为物理型域上的连续配对。左边各紧支 $L_f$ 在 $\operatorname{Dom}A$ 上到 Hilbert 空间连续，仿射权刚已识别。于是两边在两槽的时间变量各自全纯或反全纯。由纯虚时间子集上的等式和唯一性，等式在各个开管内成立。

取时间实边界时先在所有实变量上以光滑紧支测试积分。严格正的虚间隔相当于在相邻场间和最左端加正阻尼，见实时磁网稿 (4)。插入阻尼的向量按各阶能量图收敛到实时间字。$B_i,J$ 的图分量用 (2) 及旋转公式，在测试上分部积分即可，虚间隔乘导数的余项趋零。先用位置与时间乘积测试，再按有限阶半范数估计取一般测试，或直接按向量值温和分布边界操作。故在实时间磁多项式的真空向量上也有等式。

此族的复张成在 $(1+A,B_x,B_y,J)$ 联合图中可逼近 $\mathcal S_P$ 的任意元素。它在原空间稠密且在实 Poincaré 群下不变。用紧支光滑群卷积将原空间逼近传到图中，卷积再由群轨道的有限和在图中逼近，最后用近恒等卷积。这就给所需的零速度组合上盖。只在该图下逼近，未对每个单独的弱交换差作额外闭包断言。

## 去掉横向生成元

实时间坐标 $(s,x,y)$ 下，三种速度场为
$$
        x\partial_s+s\partial_x,\qquad
        y\partial_s+s\partial_y,\qquad
        -y\partial_x+x\partial_y .
$$
直接共轭后有
$$
  B_\epsilon(B_y+J) B_\epsilon^*=\epsilon(B_y+J),\qquad
  [J,L_F]=i L_{x\partial_y F-y\partial_x F}.
                                                                    \tag{3}
$$
首式可将相加速度写作
$y(\partial_s-\partial_x)+(s+x)\partial_y$，推进把 $s-x$ 的方向和变换前的 $s+x$ 系数都乘 $\epsilon$。次式由真面能量的旋转协变，先按型在光滑向量上求导即可。

写 $\mathscr L_{\epsilon,F}=\tau B_\epsilon L_F B_\epsilon^*$。由[能量图 (4)](../action/graph.md)，$\mathscr L_{\epsilon,F}$ 在 $\operatorname{Dom}A\to\mathcal H$ 一致有界，强趋 $H_{F(0,\cdot)}$。对每枚光滑紧支 $F$，在 $\phi,\psi$ 间有
$$
 \begin{aligned}
 \tau B_\epsilon C(F,1) B_\epsilon^*
       &=i\mathscr L_{\epsilon,\partial_x F}
                            +\tau [a,\mathscr L_{\epsilon,F}],\\
 \tau B_\epsilon C(F,y) B_\epsilon^*
       &=i\mathscr L_{\epsilon,y\partial_x F-x\partial_y F}
                       +\epsilon[B_y+J,\mathscr L_{\epsilon,F}].
 \end{aligned}                                                       \tag{4}
$$
首行用[单磁推进 (2)](boost.md)中只需真面平移协变的证明。右端的交换差都将无界生成元放在输入端，余量是 $O(\tau)$。第二行不能把 $B_y$ 单独视为小量。

纵向 $B_x$ 与推进对易。在固定光滑槽的配对下，
$$
 \tau B_\epsilon C(F,x)B_\epsilon^*
    =[B_x,\mathscr L_{\epsilon,F}]
       \longrightarrow [B_x,H_{F(0,\cdot)}]=-iH_{F(0,\cdot)} .
                                                                    \tag{5}
$$
后一个等式用 $H_l=bG_l$ 及 $G_l$ 与纵向推进对易，无需 $H_l$ 保持光滑域。特别
$$
       \dot\nu_r(F)=-\nu_r(F)
               +i\tau\langle\phi_\epsilon,C(F,x)\psi_\epsilon\rangle
                  \longrightarrow 0 .                              \tag{6}
$$
只能由 (5) 得此处定性收敛。

## 余量与一阶方程

给定任意紧支速度 $v$，用
$$
      C_v=\tfrac12\big(C(xv_x+yv_y,1)-C(v_x,x)-C(v_y,y)\big).
$$
$C_v$ 的速度恰为 $v$。按[三阶余量 (1)](current.md)，取 $s=\tau$，因两槽的能量均为 $O(\tau^{-1})$，
$$
        \tau\langle\phi_\epsilon,(C(f,g)-C_v)\psi_\epsilon\rangle
                                      =O(\tau^{p-1}).
$$
(4)、(6) 给
$$
 \begin{aligned}
    2\tau\langle\phi_\epsilon,C_v\psi_\epsilon\rangle
      &= i\nu_r\big(\partial_x(xv_x+yv_y)
                               -y\partial_x v_y+x\partial_y v_y\big)
          +i\big(\dot\nu_r(v_x)+\nu_r(v_x)\big)+O(\tau).
 \end{aligned}
$$
故有 (1) 第一行。由 (6) 和一次位置极限，$x\operatorname{div}v$ 在 $x=0$ 恒零，遂得第二行。

特别对 $v=\nabla F$，一方面取 $C(F,1)$ 用 (1)，另一方面用 (4) 首行，消去相同的法向荷，得到
$$
 \boxed{\quad
             \dot\nu_r(\partial_x F)+\nu_r(x\Delta F)
                             =O_{F,\phi,\psi}(\tau^{p-1}) .
 \quad}                                                            \tag{7}
$$
这里 $F$ 为光滑紧支实面权，$\Delta=\partial_x^2+\partial_y^2$。误差可按固定支撑的 $C^4$ 范数线性控制，因原始反对称权中第一权仅线性出现。另由 (4) 直接可得[单磁推进 (4)](boost.md)在 $\mathcal S_P$ 上的版本。对 (7) 不能直接以无界或不紧支的 $F$ 测试。

**范围。** (7) 是单条切线内沿推进的一阶关系。$r$ 不是磁场单位的伸缩时间。目前不能据此将切线伸缩的积分改成边界项。

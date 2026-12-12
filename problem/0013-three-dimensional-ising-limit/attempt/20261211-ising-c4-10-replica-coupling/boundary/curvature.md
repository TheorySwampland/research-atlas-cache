# 两个球面预测方差的曲率

ising-10（t17r），Lacia。模型固定为题定三维临界原格，单位用 $K_X(1)=1$。采用 05 [球面线性磁迹分隔 (1)](../../20261211-ising-c4-05/globe/sphere.md)、t16v [平面分隔](../../20261211-tangent-uniqueness/fk/sharp.md)、t16w [磁点壳代表](../../20261211-conformal-locality/local/point.md)与[分离核](../../20261211-conformal-locality/stress/kernel.md)、03 [混合分部 (1)](../../20261211-ising-c4-03-even-channel/boundary.md)、t16x [强入口](../../20261211-ising-kac-fold/generator/strong.md)和 t16y [磁点单频 (3)–(5)](../../20261211-scale-rigidity/lacunary/pole.md)及各自的候选前提。这里让 05 [互逆点稿](../../20261211-ising-c4-05/globe/pole.md)中的两个高度保持固定，只让球面趋平。用全部球面记录的两个预测方差就能对单磁点在最大二次位置型上的谱方差给下盖。

## 一枚实际切线

固定实际切线 $X$，写 $K=K_X$，$c>0$。取 $0<|\kappa|<1/c$，令
$$
   \Sigma_\kappa=
     \{(y,z)\in\mathbb R^2\times\mathbb R:
              2z=\kappa(|y|^2+z^2+c^2)\},\qquad \Sigma_0=\{z=0\}.
$$
球心在 $e_3/\kappa$，半径 $\sqrt{\kappa^{-2}-c^2}$。以 $\mathcal G_\kappa$ 记球面线性磁迹产生的资料，$\kappa=0$ 时为真平面的一切磁迹资料。用磁点与球面有正距的小壳代表取条件投影，
$$
   U_\kappa=E[X(c e_3)\mid\mathcal G_\kappa],
   \qquad V_\kappa=E[X(-c e_3)\mid\mathcal G_\kappa],
   \qquad N_\kappa(c)=\|U_\kappa\|_2^2.
$$
两枚固定磁点互为球面反演像，分属两侧。球面分隔、平面反射及 $\kappa=0$ 时的平面分隔给
$$
   \|V_\kappa\|^2=N_{-\kappa}(c),\qquad
   \langle U_\kappa,V_\kappa\rangle=K(2c)=N_0(c).
$$
$U_0=V_0=:u_c$。各 $N_\kappa$ 只读**同一磁点**的预测方差，角标负号是将球心移到另一侧。对固定 $c$，$\kappa$ 足够小时，磁点可用共同的内部壳代表，故范数一致有界。

写 $A$ 为真面物理正时间生成元，$C=D^*|y|^2D$，$L_c=C+c^2A$。则
$$
 \boxed{\begin{aligned}
   &N_\kappa(c)N_{-\kappa}(c)\ge N_0(c)^2,\\
   &\liminf_{\kappa\to0}\frac{1}{\kappa^2}
             \log\frac{N_\kappa(c)N_{-\kappa}(c)}{N_0(c)^2}
             \ \ge\
          \frac{\|P_{u_c^\perp} L_c u_c\|_2^2}{K(2c)} .
 \end{aligned}}                                                      \tag{1}
$$
$L_c u_c$ 是实际二次向量，按 t16x 的强入口在正高度的论证和 t16v [最大域 (2)](../../20261211-tangent-uniqueness/harnack/rotation/radial.md)的识别。第一式就是 Cauchy。不先假定球面预测向量在 $\kappa=0$ 可微，也不要求二点纯幂。

## 一次响应

在平面上取磁多项式 $P$。这里只取每个单项中各窗支撑互隔的光滑紧支实窗。用同一水平面积、同一测试函数，将所有窗口抬到球面靠近零平面的那一片，称为 $P_\kappa$。对固定紧集及充分小 $|\kappa|$，抬升的高度为
$$
   z_\kappa(y)=\frac{\kappa(|y|^2+c^2)}
                 {1+\sqrt{1-\kappa^2(|y|^2+c^2)}} .
$$
换面积元的光滑权可包含在球面测试中。所有这类 $P_\kappa$ 的有限组内积趋于 $P$ 的相应内积。由磁矩的 Wick 上盖、图上距离至少为水平距离，且 $2\beta<2$，直接用支配收敛即可，跨两个单项不要求窗互隔。

写内积为实双线性。则
$$
   \langle U_\kappa,P_\kappa\rangle,\quad
   \langle V_\kappa,P_\kappa\rangle\longrightarrow\langle u_c,P\rangle,
   \qquad
   \lim_{\kappa\to0}\left\langle
            \frac{U_\kappa-V_\kappa}{\kappa},P_\kappa\right\rangle
                              =\langle L_c u_c,P\rangle .            \tag{2}
$$
前两项和极限中的配对都可在真实空间直接用分离磁矩计算。对一个单项，在每个 $y_j$ 做高度导数，两个磁点的差由反射贡献两倍，故所求为
$$
  \int \sum_j (|y_j|^2+c^2)
      \left.\partial_{z_j}S_{n+1}
                 (c e_3,(y_1,z_1),\dots,(y_n,z_n))\right|_{\mathbf z=0}
                  \prod_i f_i(y_i)\,d^2 y_i .                     \tag{3}
$$
由 03 的混合分部，沿用[一次法向分部的镜像极限](normal.md#证明)，这是 $\langle L_c u_c,P\rangle$。具体地先将二次权乘大截断。03 (1) 的第二行对第 $j$ 个面磁腿给带位置权的标记测度。按近层协方差的定义与整面条件独立，配其余面磁腿就是在该窗上对一对镜像磁点作法向差商。分离核在固定支撑上一致可微，差商给 (3) 的该项。撤截断时所有窗上早已一致，左边用正高度点的强入口。这个步骤未将 $P$ 放在 $A$ 的型域中。

这些平面多项式的线性张成在 $L^2(\mathcal G_0)$ 中稠密。普通紧支磁多项式的稠密性由各有限组磁窗有全部指数矩。对一般乘积，先将坐标空间中两点相距小于 $\eta$ 的部分去掉，二次误差趋零。确实平方展开后 Wick 的每个配对核乘积都局部可积，且有限个对角集为面积零。在余下紧集上用充分小片的光滑乘积分割逼近，并用同一可积上盖即可。

## 两个预测方向的面积

用实 Hilbert 空间的二阶外积，规范取 $\|v\wedge w\|^2=\|v\|^2\|w\|^2-\langle v,w\rangle^2$。由 (2)，对任意有限组上述 $P_i,Q_i$，
$$
   \lim_{\kappa\to0}
    \left\langle
     \frac{U_\kappa\wedge V_\kappa}{\kappa},
               \sum_i P_{i,\kappa}\wedge Q_{i,\kappa}\right\rangle
       =\left\langle L_c u_c\wedge u_c,\sum_i P_i\wedge Q_i\right\rangle .
$$
测试端的范数由上述有限组内积收敛而收敛，且所有此类测试的平面极限稠密。Cauchy 给
$$
 \liminf_{\kappa\to0}
      \frac{N_\kappa(c)N_{-\kappa}(c)-K(2c)^2}{\kappa^2}
       \ge \|L_c u_c\wedge u_c\|^2
       = K(2c)\|P_{u_c^\perp}L_c u_c\|^2.
$$
这给 (1)。确实若对数商的下极限有限，则沿取到该下极限的列，乘积除 $K(2c)^2$ 趋一，故可用一阶等价。

## 一处上盖与完整 C

取固定正高度 $c=1$，或任一全体切线共用的正数。在所引候选输入下，
$$
  \boxed{\quad
       \text{完整 C}
      \quad\Longleftrightarrow\quad
       \liminf_{\kappa\downarrow0}
          \kappa^{-2}\log\frac{N_\kappa(c)N_{-\kappa}(c)}{N_0(c)^2}
                       \le0
                 \quad\text{对每条实际切线}.
         \quad}                                                     \tag{4}
$$
充分性由 (1)，在每一实际切线上得到正高度磁点本身是 $L_c$ 的本征向量。将长度单位改变任意正实倍数，得到各切线全部正高度的同一结论。调用 t16y [磁点稿 (3)–(4)](../../20261211-scale-rigidity/lacunary/pole.md#从饱和到尺度律)、t16x [逐槽速度](../../20261211-ising-kac-fold/generator/velocity.md#逐槽尺度判据)以及 07 [固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)得 C。不用先证该本征向量在翻号奇扇区最低。

反之 C 给唯一归一切线有尺度律，按 t16w [共形提升](../../20261211-conformal-locality/ward/sum.md)取得反演律。关于 $\Sigma_\kappa$ 的反演固定球面每一点且局部尺度因子为一。两端点交换时，磁场的因子是固定正常数。因此 $U_\kappa$ 与 $V_\kappa$ 正比，第一行对每个允许的 $\kappa$ 均取等。可先与支撑互隔的球面磁多项式配对，再用上述稠密性在固定球面上的同一证明。故 (4) 为必要条件。

若 C 失败，至少有一枚实际切线的乘积亏损对每个充分小的 $|\kappa|$ 都有严格的 $c_X\kappa^2$ 下盖。这是对整面条件预测的读数。没有由球面分隔单独推出所需的相反上盖。

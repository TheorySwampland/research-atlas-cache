# 平面两条窄带的条件互信息极限

**ising-c4-05 子研究，Lacia 的条件证明。** 使用[短带的混合差 (3)–(8)](coupling.md)、[线标记比较 (1)–(6)](line.md)、[弧长二次变差 (1)](variation.md)和[两点响应 (1)–(3)](../energy/kernel.md)。全部上游保持候选状态。本页把短带的近似扩展为固定长两条带的积分极限。

## 结论

任一实际切线 $X$，$U=(-d,d)\times I$、$V=(-d,d)\times J$，$I,J$ 是固定有界开区间且相隔正距。给定两带外的全部记录 $o$，记联合表为 $\rho_o$，边际乘积为 $\rho_o^0$，商为 $r_o$。令 $C_d=C(X_{[d]})$ 为[首胞单位](unit.md)。固定正磁参考 $H$；$k,c_F$ 为该参考下的双点核，$\mathcal M_H^I,\mathcal M_H^J$ 是[弧长能量](variation.md#结论)。位置 $y,z$ 均在两带中心线上。则
$$
 \boxed{\begin{aligned}
     \frac{I_o(U:V)}{2d^4 C_d^2}
        &\longrightarrow \iint_{I\times J} k(y,z)^2\,
                            \mathcal M_H^I(dy)\mathcal M_H^J(dz)
                                      &&\text{于 }L^1(\pi),\\
     \frac{E I_o(U:V)}{2d^4 C_d^2}
        &\longrightarrow\iint_{I\times J}j_X^\circ(|y-z|)\,dy\,dz .
 \end{aligned}}                                                     \tag{1}
$$
$E I_o$ 即通常的条件互信息。$j_X^\circ$ 是 03 [无参考平方单位 (4)](../../20261211-ising-c4-03-even-channel/plane/energy.md#无参考窗的单位)中的径向核。

还有一组双线性式。对实有界正高度读数 $F$ 取 $u_F=E[F\mid\xi]$，按给定 $o$ 的乘积律对两侧都作中心化，得 $U_F=u_F^\circ$。增加一个指标 $0$，记 $U_0=r_o-1$，$c_0=2k$。则任意两个指标 $F,G$ 有
$$
 \boxed{\quad
        \frac{E_o^0[U_F U_G]}{d^4 C_d^2}
           \ \longrightarrow\
        \iint_{I\times J} c_F(y,z)c_G(y,z)
                            \mathcal M_H^I(dy)\mathcal M_H^J(dz)
                          \quad\text{于 }L^1(\pi).
       \quad}                                                       \tag{2}
$$
$E_o^0$ 指按 $\rho_o^0$ 积分。对给定的一枚 $F$，支撑留固定正高度余量。取 $F=G=0$，由 $\|\log r_o\|_\infty\to0$ 得 (1) 首行。特别，取两组固定区间对作 $E I_o$ 的比，极限中的 $C_d$ 完全消去。这里没有把 $C_d$ 当作收敛数列。

## 整条带内的核替换

按[逐胞稿](line.md)的网格分两带，胞中心为 $y_i,z_j$，取该稿的只读 $o$ 的正权 $a_i,a_j$ 及 $S_U=\sum_{i\in U}a_i^2$、$S_V=\sum_{j\in V}a_j^2$。$A_U,A_V$ 为 $u_H$ 在 $\rho_o^0$ 下的单侧中心化投影。记
$$
                 h_{ij}^F=E[c_F(y_i,z_j)\mid o].
$$
对固定全底表上任意一对胞的改动，先在原格有
$$
   |\Delta_s\Delta_l(U_F-h_{sl}^F A_U A_V)|
                      \le C_F d^\eta a_s a_l,\qquad s\in U,\ l\in V ,
                                                                    \tag{3}
$$
指标 $0$ 在这一步以 $\log r_o$ 代 $U_0$。原格上 $h_{sl}^F$ 使用如下有限窗的条件均值。后续将通过混合鞅差传递 (3) 的后果，并不要求在连续场上逐对改动一枚胞有处处定义的版本。

确实按[短带稿 (3)–(6)](coupling.md)逐对使用胞改动秩一式。那里只在**替换成同一中心系数**时需要整条带长度小。此处每对保留自己的中心，在离开对角的固定几何，先以 $r=d^\theta$ 替换近窗的尺度，得到
$$
     \frac{\Gamma_\xi(A_r^{y_s},A_r^{z_l})}
             {\Gamma_\xi(A_r^{y_s},H)\Gamma_\xi(A_r^{z_l},H)}
$$
及相应的三阶截断比，误差为 $O_F(r^{\eta_0})$。每改一胞，涉及的矩的绝对变化至多 $C_F(d/r)^p$，由点窗清洁壳及严格壁臂。分母有多项式下界，故在全部 $O(d^{-1})$ 个胞上求和后，比值的变化至多 $C_F d^{p-1}r^{-D}$。取 $\theta$ 足够小，仍有严格正幂。改成给定 $o$ 的系数可行。对两侧 $u_H$ 的单胞增量，改动整个对侧的代价至多 $C a_i\sum_{j\in V}a_j\le C d^{p-1}a_i$，故仍可换成 $A_U,A_V$ 的相应增量。所有界对整条带的不同胞一致。

由双端比值的 Hölder 估计，可再缩小 $\eta>0$ 得
$$
     |h_{sl}^F-h_{ij}^F|\le C_F d^\eta
                       [(1+|s-i|)^\eta+(1+|l-j|)^\eta].
                                                                    \tag{4}
$$
原格用两枚半径 $r$ 的近窗时，右边另有的 $C_F r^{\eta_0}$ 可由上述缩小指数吸收。传到切线后，有限窗的条件均值与真正的 $h_{ij}^F$ 也差 $O_F(d^\eta)$。前段的改胞稳定性又给
$$
             \max_{i,j}\|h_{ij}^F-c_F(y_i,z_j)\|_\infty
                                       \le C_F d^\eta .
                                                                    \tag{5}
$$

## 两向增量的平方和

在 $\rho_o^0$ 的两份条件边际上分别按纵向自左至右逐胞揭示。记两列 Doob 增量为 $D_i,D'_j$。它们在乘积律下交换，混合部分分解成正交和。先对每一固定 $i,j$ 把 $D_i D'_j$ 作用在 $U_F-h_{ij}^F A_U A_V$ 上。按[逐胞稿 (5)](line.md)的冻结证明，(3)–(4) 给
$$
  |D_i D'_j U_F-h_{ij}^F (D_i A_U)(D'_j A_V)|
       \le C_F d^\eta (c_\eta*a)_i (c_\eta*a)_j ,
                 \quad c_\eta(n)=(1+|n|)^{1-2p+\eta}.
$$
卷积分别在两带上作。上一节 $\eta$ 还可取小于 $2p-2$，故 $c_\eta$ 可和。将所有混合差相加，用正交及 Young 不等式，二次误差至多 $C_F d^\eta\sqrt{S_U S_V}$。在 $F=0$ 时，上式先用 $\log r_o$。$\log r_o$ 与 $r_o-1$ 的二次距离至多 $C d^{2p-2}\sqrt{S_U S_V}$，由[窄带条件混合 (2)](seam.md)和[线标记平方上盖](line.md)。取双侧中心化后误差不增。

令 $z_i$ 表[增量稿](innovation.md)的 $H$ 真实预测鞅差，即只在 $U$ 内揭示、$V$ 保持未读。$z_j'$ 交换两带。两者分别是 $E[H\mid o,\xi_U]$ 和 $E[H\mid o,\xi_V]$ 在各自条件边际的增量。按短带稿 (8) 的证明，
$$
 \sum_i E_o^0|D_i A_U-z_i|^2
       +\sum_j E_o^0|D'_j A_V-z'_j|^2
                     \le C S_U S_V .
$$
确实这里只用 $r_o-1$ 的卡方上界和 $u_H$ 有界，不用整带长度小。$\sum E_o^0 |z_i|^2\le C S_U$，另一侧相同。故替换两列增量后，二次误差至多 $C\sqrt{S_U S_V}(\sqrt{S_U}+\sqrt{S_V})$，由 $S_U,S_V\le C d^{2p-1}$ 可吸收。得到
$$
   \boxed{\qquad
   \left\|U_F-\sum_{i,j}h_{ij}^F z_i z'_j\right\|_{2,0}
                       \le C_F d^\eta\sqrt{S_U S_V}.
           \qquad}                                                  \tag{6}
$$
(6) 可由原格传到切线。每个固定 $d$ 只有有限组已给片，$z_i,z'_j$ 用[片迹强逼近](../../20261211-tangent-uniqueness/fk/subplane.md)，系数用前节有限窗。涉及 $r_o$ 的范数上界先逐三组张量测试，再用条件二次对偶，详见[短带稿末节](coupling.md#传递细节)。$S_U,S_V$ 可按线标记稿 (3) 的正窗单位在格上先替换再传。随后把有限窗系数换成 $h_{ij}^F$，正交平方和使费用不随胞对数增加。

## 条件极限

记
$$
     \nu_d^I=\frac{\sum_i E[z_i^2\mid o]\delta_{y_i}}{d^2 C_d},
          \qquad
     \nu_d^J=\frac{\sum_j E[(z'_j)^2\mid o]\delta_{z_j}}{d^2 C_d}.
$$
由正交性，(6) 的主项互配给 $(h_{ij}^F h_{ij}^G)$ 对两测度乘积的积分，再乘 $d^4 C_d^2$。误差除以此因子后在一次均值中为 $O(d^\eta)$，因 $E S_U S_V\le C d^4$，$C_d$ 一致离零。按 (5)，可换成 $c_F(y_i,z_j)c_G(y_i,z_j)$。

每份 $\nu_d$ 配固定连续权由[弧长变差 (1)](variation.md)在一次空间趋于对应的 $\mathcal M_H$。两测度总量的乘积至多 $C d^{-4} S_U S_V$，后者由[线标记稿 (1)–(3)](line.md)的弧长近似量乘积一致可积。故对固定的连续张量权，乘积读数依概率收敛并在一次空间收敛。用 $c_F,c_G$ 在互隔紧片上的确定 Hölder 模及一致上盖，先在固定精度网格上用连续分割逼近，随后去网格即可用随机连续权，得 (2)。

最后，按[双端响应 (3)](../energy/kernel.md#与随机测度配对)的同一计算，离对角时
$$
   E\iint k(y,z)^2\mathcal M_H^I(dy)\mathcal M_H^J(dz)
                          =\iint j_X^\circ(|y-z|)\,dy\,dz .
$$
确实在固定小尺度 $r$ 上，取两端的平方标记密度 $d_X(r)\Gamma_\xi(A_r^y,H)^2$，把核用同尺度的双端比值替代。乘起来的均值正是 $d_X(r)^2 E\Gamma_\xi(A_r^y,A_r^z)^2$，在分离几何上有统一上盖并按 03 [无参考单位 (4)](../../20261211-ising-c4-03-even-channel/plane/energy.md#无参考窗的单位)收敛。弧长标记的二次收敛给乘积的一致可积性，核的 Hölder 模允许上述相同的网格替换。这证明 (1) 次行。整个证明未把普通二维测度直接限制到零面积直线。

**状态。** 此公式确定同一宽度下各条带条件互信息的比例，及其与分离点平方核的关系。没有证明 $C(X_{[d]})$ 有极限，也没有从已知正号得到 $j_X^\circ(R) R^6$ 的尺度单调性。

# 两枚最低粒子能产生四枚最低粒子

**条件证明候选，尚未独立核验。** 取同一实际零场临界磁切线，要求欧氏不变。沿原格距列的严格升温零场，$m$ 为所获实际场的最低粒子质量。沿用[全能量渐近完备 (1)](atom-full.md)、[Poincaré 交织 (5)](atom-local.md)、[投去四体的复角界 (5)](production-angle.md)及 t13y 的[交叉角下盖 (1)、(10)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md)（research-task@65b7b49a859f307ebefad317be343484e69e5e07）的全部前提。最后一稿只须关于总吸收 $I$ 的结论，不用常规点上由 $I$ 向通道流失的换算。式 (10) 仅用于下文的小窗加强。

用 $v=E_{\rm cm}^2/(4m^2)$。在两枚最低标量粒子的正偶角动量 $j$ 上，记 $P_{4,j}(v)$ 为散射到**恰四枚、每枚质量 $m$** 的总概率。对所有其它末态，包含弹性差，记入出之差的平方范数密度为 $H_j(v)$。则存在 $8$ 的一枚开邻域 $J$ 和 $\eta>0$，使
$$
   \boxed{\begin{aligned}
          & 2 I_j(v)/\sqrt v=P_{4,j}(v)+H_j(v),
                          \qquad H_j(v)\ge0,\\
          & \int_J H_j(v)\,dv
                    \le C e^{-j(\operatorname{arcosh}(11/7)+\eta)},\\
          & \Lambda_{P_4}(8)=\Lambda_I(8)
                            =\operatorname{arcosh}(11/7).
   \end{aligned}}
 \tag{1}
$$
这里 $\Lambda_U(v)$ 为使 $\sum_{j=2,4,\ldots}e^{\beta j}\int_{J'} U_j$ 在某开邻域 $J'\ni v$ 有限的 $\beta$ 的上确界。使用[无量纲分波](symmetric.md)的 $I_j=\sqrt v(1-\operatorname{Re} S_j)$。没有在单点取散射矩阵值。特别是 $8$ 的任一邻域内，有无穷多个正偶角动量发生 $2\to4$ 粒子产生。该断言比离开最低双粒子通道更具体，也与一枚局域场在真空上制备三粒子不同。

## 一枚有界的面源

取 $m=1$。在[锐时面场](sharp-time.md)取实平滑非负径向窗 $f$，积分为一且支撑足够小，使其 Fourier 变换在 $|p|=\sqrt7$ 附近为正。由[最低磁壳](shell.md)，$M(f)\Omega$ 的最低粒子波函数是光滑非零的磁壳权乘此变换。可用
$$
                         A=\sin(c M(f))
$$
在同一球面得到非零的单壳波函数 $a(p)$，这里 $c>0$ 充分小。确实
$\|(A-c M(f))\Omega\|=O(c^3)$，由[面上有限矩](two-plane.md)。投影到最低壳后仍然成立。由[单壳局部光滑性 (1)](local-polar.md)，差的波函数在该紧域上一阶导数一致有界。若在某点差的绝对值至少为固定正倍 $c$，则在半径正比 $c$ 的二维球仍保留一半，给 $L^2$ 范数下界正比 $c^2$，矛盾。故可固定一枚这样的有界实奇源。它与时间反向相同。

## 投影后的角动量

在两粒子有序坐标转到酉的 $(P,\theta)$ 坐标，取紧支在[所获角带 (5)](production-angle.md)的小总动量片内、在中心旁为一的实光滑权 $b(P)$。在该酉坐标上取有序波包
$$
                b(P)e^{ij\theta}
                 a(k_1(P,\theta))\overline{a(-k_2(P,\theta))}.
$$
作通常的对称投影，记所得对称波包为 $g_j$。在[有界双腿约化 (2)](local-polar.md)中，所用的未加单壳振幅的有序波包等于 $b(P)e^{ij\theta}$ 经酉换元并除以 $\sqrt2$。因 $W_+-W_-$ 只读这两枚最低壳，有
$$
     \boxed{\qquad
       \|(1-\Pi_4^+)(W_+-W_-)g_j\|\le C e^{-\lambda j},
                        \qquad \lambda>\lambda_*=\operatorname{arsinh}\sqrt{2/7}.
                      \qquad}
 \tag{2}
$$
验证时向任一垂直四最低粒子出态的单位 $\Psi$ 配对。在约化式右侧只有解析 Jacobian、两枚能量权及 $B_A$ 与实测试相乘，见[壳上测度的核对 (4)](vacuum-lsz.md)。在非零阈差的小片内可沿[扩大的角带](production-angle.md)移线。$a$ 仅在左边，不需对它作复除法。

记 $\mathcal D=W_+-W_-$ 限在两枚最低壳。正算子
$$
       \mathcal D^*(1-\Pi_4^+)\mathcal D,\qquad
       \mathcal D^*\Pi_4^+\mathcal D
                      = W_-^*\Pi_4^+ W_-
$$
都交织自由平移及 Lorentz 变换。后一式用两枚、四枚出态正交。因而按[旋转分解](angular.md#弹性算子与分片)在每个偶角动量上是只读 $v$ 的非负乘子，分别就是 $H_j,P_{4,j}$。二者之和按等距性等于 $2(1-\operatorname{Re}S_j)$。这给 (1) 第一式，含一切可能的其它出态。

$g_j$ 的第 $j$ 个分量为 $b(P)$ 乘
$$
            C_0(P)=\int a(k_1(P,\theta))
                          \overline{a(-k_2(P,\theta))}
                                      \frac{d\theta}{2\pi}.
$$
因 $j$ 为偶数，对称投影不改变它。$P=(4\sqrt2,0)$ 时积分是壳上模方的角平均，严格为正，邻域内模有正下界。对 (2) 平方，用正乘子分解只留此一项，在 $b=1$ 中保留小的总空间动量球及 $v$ 的小区间 $J$，得到 (1) 第二式，因为 $2\lambda_*=\operatorname{arcosh}(11/7)$。这个估计不曾按各枚重粒子的自旋或质量分别取常数再求和。

## 用交叉下盖读出生产

由[交叉角下盖 (1)–(6)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md)，$\Lambda_I(8)=2\lambda_*$。该项用低能 $v=2$ 的正下盖及单切口积分把实右端传到 $8$，在这里不涉及任何四体结论。若 $\Lambda_{P_4}(8)>2\lambda_*$，由 (1) 前两行缩小邻域即可使 $\Lambda_I(8)>2\lambda_*$，矛盾。另一方向由非负性即得。

更定量地，写 $b_3(v)=2\operatorname{arsinh}(4/\sqrt{v(v-1)})$。由同稿 [式 (10)–(12)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/angle-edge.md#a-lower-bound-at-finite-angular-momentum)，有 $w_j\to8$ 及无穷多正偶 $j$，使
$$
        \boxed{\quad
           e^{j b_3(w_j)} \int_{|v-w_j|\le1/j} P_{4,j}(v)\,dv
                    \gtrsim j^{-3}\log^{-4}j .
                 \quad}
 \tag{3}
$$
同一小窗、同一权下所有余项 $H_j$ 的积分为 $O(e^{-\eta j/2})$，由 (1) 直接得到。故在这些小窗中，四枚最低粒子的产生概率占全部入出差平方积分的比例趋于一。若改读非弹性概率，分母夹在四枚产生概率和全差之间，也有同样的比例。这个结论没有断言所有高角动量上、或者每个实能量点上的比例极限。

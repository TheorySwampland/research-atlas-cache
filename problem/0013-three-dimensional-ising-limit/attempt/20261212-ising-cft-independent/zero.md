# 一枚局部复零点同时保留任意远的磁腿

本页 $Y$ 为[正场](magnetic.md)的实际齐次磁场律，$\kappa$ 任意实数，$s>0$。无需 D、E 或孤立粒子。使用[同场根接触](rare.md)、[临界有号首项](../20261211-tangent-uniqueness/higher/signed.md)及另外两项临界零点的候选前提，见末节。给定光滑非负、非零概率窗 $\psi$，支在单位球。取 $\psi_\rho(x)=\rho^{-3}\psi(x/\rho)$。有一个固定的充分小 $\rho>0$，正常数 $M_\rho$ 及一个有限复数 $w_*$ 满足
$$
 \boxed{\quad
        V=Y(\psi_\rho)/M_\rho,\quad Z(w)=E e^{w V},\qquad
        Z(w_*)=0,\quad
    |E[A e^{w_* V}]|\ge c_\rho\int f(x)C(x)\,d^3x .
                     \quad}
 \tag{1}
$$
这里 $A=Y(f)$，$f$ 是支在单位球外的**任意**非负紧支光滑窗，$C$ 是实际有场截断磁二点。常数与 $f$ 的位置、幅度无关。没有把有场下的零点断言为纯虚数；零点是对局部源 $w$ 的。这一步要求相对控制，即使远腿已经指数小时也生效。

## 任意远的单根作外测试

回到原格，记 $b=\lfloor\rho R\rfloor$，$l=\lfloor K b\rfloor$，$K$ 充分大但先固定，$l\ll R$。设 $H$ 是读半径 $l$ 盒面的函数，$x$ 距中心至少 $R/2$。在实际格上，
$$
            |\operatorname{Cov}(\sigma_x,H)|
                   \le \frac{C}{g_l}
                            \operatorname{Cov}(\sigma_x,\sigma_0)
                                   \|H\|_\infty .
 \tag{2}
$$
取 $x$ 两值分别作条件，两份副本上的实背景相同。单调耦合差只能落在 $x$ 的分歧根。用[根命中 (3)](rare.md)于 $l$ 盒，该根命中盒面的概率至多 $C/g_l$ 乘其抵达中心的概率。乘回 $x$ 两种取值概率的积，得 (2)。$\rho$ 小时可容纳所需固定倍缓冲，系数不随 $K,\rho$ 改变。对支在更里面的变量，可先用给定盒面的条件均值替代。实部、虚部分别使用。

取
$$
        V_R=b^{-3}g_b^{-1}\sum_i \psi(i/b)\sigma_i,\qquad
        H_R(w)=g_b\,\ell_0(e^{w V_R}),
$$
$\ell_0$ 为无量纲临界磁荷，$\ell_0(\sigma_0)=1$。与热荷 $L$ 区分。在真实宿主、固定复紧集上，一致有
$$
 \left|
     g_b\operatorname{Cov}(\sigma_x,e^{w V_R})
              -H_R(w)\operatorname{Cov}(\sigma_x,\sigma_0)
 \right|
     \le [C K^{-\zeta}+o_K(1)]
                           \operatorname{Cov}(\sigma_x,\sigma_0).
 \tag{3}
$$
这里 $o_K(1)$ 表固定 $K$ 先送 $R$ 取上极限，再令 $\rho\downarrow0$ 趋零，与远处的 $x$ 无关。

确实把 $l$ 盒内磁场撤掉，再把内半盒的温度改回临界。对给定 $l$ 壁的 $e^{w V_R}$ 条件期望误差为 $o_K(1)$。撤场用[边界带磁指数](strip.md#从外壳向内补场)和 Cauchy，$V_R$ 在本单位有共同次高斯界。改温用[固定阶磁矩比较 (2)](replace.md#尺度相同的磁窗对细微温差稳定)的体窗版，近对磁点按 Wick 删去后逐温度键积分，再以共同次高斯界传给复指数。对 $\sigma_0/g_b$ 的条件期望误差也为 $o_K(1)$，由[点型稿](point.md#两次回到临界)。在恢复的临界内半盒中，临界有号首项对任意外图样给
$$
 \left| E[e^{wV_R}\mid{\rm wall}]
              -E_0 e^{wV_R}
              -\ell_0(e^{wV_R}) E[\sigma_0\mid{\rm wall}]\right|
            \le C(g_l/g_b) K^{-\zeta}.
$$
若先给内半盒边界，平均到 $l$ 壁后仍为同式，$|H_R(w)|\le C$。恢复到真实之差仍为 $o_K(1)$。最后用 (2) 乘回 $g_b/g_l$，固定 $K$ 时该比值有界，得 (3)。同一条件估计与磁单点上盖也给
$$
               |E e^{w V_R}-E_0 e^{w V_R}|
                            \le C g_l/g_b+o_K(1).
 \tag{4}
$$

## 固定一枚共同零点

由[点型 (2)](point.md)，沿原列 $u_R g_b\to M_\rho=\sqrt{G_X(\rho e_1)}$。固定 $\rho$ 时，$V_R$ 在实际态趋向 (1) 中的 $V$，在临界态趋向 $X(\psi_\rho)/M_\rho$，两项均含复指数。$H_R$ 的同列极限 $H_\rho$ 由[磁荷传递 (3)](../20261211-tangent-uniqueness/transport/charge.md)给出，使用尺度 $b$ 的原格单位 $1/g_b$。把 (3) 按非负磁窗 $A$ 求和再传，得
$$
  \left|M_\rho\operatorname{Cov}(A,e^{wV})
               -H_\rho(w)\int f(x) C(x)\,d^3x\right|
        \le \eta_\rho\int f(x) C(x)\,d^3x,\qquad
                         \eta_\rho\to0 .
 \tag{5}
$$
对每个复紧集可取一致误差，上述极限先用任一固定 $K$，最后令 $K\to\infty$。

从 $\rho\downarrow0$ 中取一列使归一临界场 $X(\rho\,\cdot)/M_\rho$ 收敛至某一实际临界磁切线 $X'$。由原格统一矩与紧性，可以在每个固定 $\rho$ 处取足够大的原列格距指标再对角选择，未把 $X'$ 等同于 $X$。磁荷也收敛至 $H'(w)=\mathcal L_{X'}(e^{wX'(\psi)})$，因远端比值近似在全部切线上一致。由 (4) 和 $g_l/g_b\le C K^{-\alpha}$，沿这条列 $Z$ 在复紧集一致趋向 $Z'(w)=E e^{w X'(\psi)}$。此处撇号表示另一场，非求导。

采用 t16v 的[首零点 (1)、(11)](../20261211-tangent-uniqueness/field/simple-zero.md)和冻结尺度稿的[远端严格式 (1)](../20261211-scale-rigidity/zero/remote.md)。在 $Z'$ 的第一枚正虚零点 $w_0$，有 $H'(w_0)\ne0$。这些结论的磁场单位可乘任一固定正常数。在其小圆内实际 $Z$ 有零点，由 Rouché；同时 $|H_\rho|$ 在小圆及内部有正下界。选该列中一枚固定 $\rho$ 使误差小于此下界的一半。由 (5) 在任一该圆内零点得到 (1)。整个选择只作一次，不随三条磁腿的位置漂移。

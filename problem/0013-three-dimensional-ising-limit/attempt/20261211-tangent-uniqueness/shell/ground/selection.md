# 二次权首态的一个一维不确定度检验足以得到 C

沿用[转动稿 (2)–(4)](boost.md)、[比例稿 (1)](ratio.md)及本页所列的候选前提。三维最近邻单位耦合、精确临界零场无限自由态。以 $A$ 记物理时间生成元，$P_t=e^{-tA}$，$D$ 为真面物理梯度。$v_r$ 是 $B_r=r^{-1}D^*(r^2+|y|^2)D$ 的单位递增非真空首态。$J_1$ 为第一水平轴的自伴推进，$\partial_1$ 是移动支撑的反对称水平导数。

## 条件

下列各项等价，其中第二、三项都只在各自一条实际切线的半径一测量。

1. [完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。
2. 每条实际切线都满足
$$
      \boxed{\quad
        \|J_1 v_1\|\ \|\partial_1 v_1\|
                    \ \le\ \tfrac12\|D v_1\|^2 .
                 \quad}                                           \tag{1}
$$
3. 每条实际切线都满足 $J_1 v_1=\partial_1 v_1$。
4. 每条实际切线都满足 $v_1=u_1^0/\|u_1^0\|$，其中 $u_t^x$ 是正高度磁点预测。

**仍待证**的是 (1)。真实无条件界方向相反。由[提升域与配对](boost.md)，(1) 是一次 Cauchy 饱和。在每个固定 $r$ 变换长度单位，首态随之变换，水平轴可互换；由[比例稿 (1)](ratio.md)第二项推出第三项。下面证明第三项推出第四项，关键是两个相隔固定倍的首态在共同远处的物理时间下方向相同。

## 共同远时间

使用 07 端[零高度弱局部性 (1)–(5)](../../../20261211-ising-c4-07-radial-comparison/exterior/boundary.md)、[分离时间 (1)–(3)](../../../20261211-ising-c4-07-radial-comparison/exterior/time.md)及[磁归一 (1)–(2)](../../../20261211-ising-c4-07-radial-comparison/exterior/record.md)。这组稿另用本端[递增楔实](cone.md)与[强局部性](compact.md)。以下需要的推论没有使用 (1)。任意两个固定 $r,s>0$ 有
$$
       \boxed{\quad
       \lim_{T\to\infty}
       \frac{\langle v_r,P_{2T}v_s\rangle}
                 {\|P_T v_r\|\,\|P_T v_s\|}=1 .
           \quad}                                                  \tag{2}
$$
事实上在原切线 $X$ 的长度单位改成 $T$ 后，两向量成为 $X_{[T]}$ 中 $P_1v_{r/T}$ 与 $P_1v_{s/T}$。由 07 端磁归一 (2)，每份除以自己的正单位后二次靠近同一 $u_1^0$。以单位轴距二点定标，$\|u_1^0\|=g_{X_{[T]}}(2)$ 一致离零，故得 (2)。这里的全切线一致性是实质要求。

也可把 07 端选纪录与时间模的部分换成本端估计。对 $V_r(f)=\int f(x)v_{r,x}\,d^2x$，以任意一枚固定正概率窗 $\psi$ 取 $Z_r=\|V_r(\psi)\|/\|\xi(\psi)\|$，须使 $\psi$ 在原点附近严格正。由[平移核 (1)、(2)](../../harnack/rotation/window.md)，$Z_r\asymp\sqrt{M_r(1)}$，且
$$
             \|V_r(\psi_a)/Z_r\|\le C g_X(a),\qquad r\le a\le1.
$$
半宽为 $C a$ 的片可用固定个平移覆盖，或用[平移核 (3)](../../harnack/rotation/transport.md)比较固定倍半径。故[磁归一 (3)](../../../20261211-ising-c4-07-radial-comparison/exterior/record.md)可直接取损失零。另一组[单磁窗上盖](../stationary/probe.md)、[短时间损失](../stationary/short.md)及[时间模改进](../stationary/loss.md)也可供核对。共同的弱局部性步骤是：首态平均的转动误差为 $D^*H$，其中
$$
       H(y)=\int f(x)(y_i-x_i)D_y v_{r,x}\,d^2x,\qquad
                 \|H\|^2\le r\lambda_r\|V_r(|f|)\|^2 .
$$
这是[互测 (3)](tail.md)展开前的两槽计算。正时间后 $P_tD^*$ 范数至多 $C/\sqrt t$，故弱极限可绕一侧半面向上转半圈进入楔标准实空间。由递增性和[一孔根号比较 (2)](cone.md)，它只读同侧真面，再按[单孔 (2)](hole.md)和[强收敛 (2)](compact.md)恢复范数。最后用局部奇磁秩一认出 $\xi$，详细证明见上述 07 三稿，未把一般楔实空间等同于面迹。

## 首态的全时间射线

现假设第三项。由[转动稿 (4)](boost.md)取 $x=0$，令 $h(r)=r\lambda_r$，
$$
 \begin{aligned}
   \langle v_r,P_{2T}v_s\rangle&=
        k_{rs}\big[(r+s)/(r+s+2T)\big]^{d_{rs}},\\
    d_{rs}&=(h(r)-h(s))/(r-s),\qquad d_{rr}=h'(r).
 \end{aligned}
$$
(2) 首先要求 $k_{rs}>0$。其次对数中 $\log T$ 及常数项分别给
$$
    d_{rs}=\tfrac12\big(h'(r)+h'(s)\big),\qquad
     k_{rs}(r+s)^{d_{rs}}=(2r)^{h'(r)/2}(2s)^{h'(s)/2}.              \tag{3}
$$
第一式正是每一段上 $h'$ 的积分等于梯形面积。把同一段等分成两半再用一次，得 $h'$ 在中点取两端平均，故仿射。由 $\lambda_r$ 在整个正半轴有界，$h(r)=\lambda r$。置 $w_r=(2r)^{-\lambda/2} v_r$，则
$$
       \langle w_r,P_t w_s\rangle=(r+s+t)^{-\lambda},\qquad
                           P_t w_r=w_{r+t}.                         \tag{4}
$$
第二式直接计算差的平方。这里不需要在两个首态的不同谱分量之间另建等距同构。

由 07 的磁归一 (2)，固定 $t>0$，$P_t v_r$ 除去正系数后在 $r\downarrow0$ 强趋 $u_t^0$。而 (4) 将相同方向写为 $v_{r+t}$，强趋 $v_t$，故二者正比例。得到第四项。也可用 07 端[射线传递 (1)](../../../20261211-ising-c4-07-radial-comparison/pole/transport.md)核对 (4)。

## 回到全律与反向

第四项下，正高度点随平移和长度换元均为相应二次位置算子的本征向量。由 t16y [正高度点 (3)–(4)](../../../20261211-scale-rigidity/lacunary/pole.md)，t16x [强入口](../../../20261211-ising-kac-fold/generator/strong.md)和[逐槽修正](../../../20261211-ising-kac-fold/generator/velocity.md)，每条实际切线各有尺度律。再用 07 的[慢漂移排除](../../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)和[全量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)，得到完整 C。这里保留 07 端上游假设，未独立核完该长链。

反向，C 使唯一归一切线具有尺度律，t16y [正高度点 (5)](../../../20261211-scale-rigidity/lacunary/pole.md)给 $u_r^0$ 是 $B_r$ 的本征向量。该磁点与 $v_r$ 的重叠严格正，由正窗首态重叠和[清洁中转 (2)](../../../20261211-ising-c4-05/relay.md)在同尺度上换点。因此本征值等于 $\lambda_r$，由单重性即第四项。点的刚体公式给第三、二项。

固定正质量的[自由标量反测](../../../20261211-ising-c4-05/boost/massive.md)说明只有二次位置首态、同一真面及逐模型吸引性时，不确定度饱和可失败。该模型的磁幂下盖及全尺度统一性不符。当前未知如何在实际临界 Ising 排除 (1) 的严格反向。

# 对楔两槽中一槽很小时的真面二阶矩

本端 ising-c4-07，Lacia。采用 05 [扩张窗 (1)–(5)](../../20261211-ising-c4-05/energy/wave.md)、[真空势相消 (2)–(8)](../../20261211-ising-c4-05/energy/tail.md)、[磁算子版本 (1)–(3)](../../20261211-ising-c4-05/energy/packet.md)、[纵窗的两次端点零 (2)](../../20261211-ising-c4-05/energy/radial.md)、t16w [单磁长度图](../../20261211-conformal-locality/light/scalar.md)及其候选前提。本页取同一实际切线上的一对紧含于相反楔的**复磁测试**。主要用途是位置矩在一槽的物理谱很小时有一致小量，尽管该测试在非物理频率上可以很大。

## 测试和上盖

坐标为 $2du\,dv-dy^2$。$A$ 是物理时间能量，$a,b$ 分别与 $u,v$ 对偶，$k$ 为横动量。$U_\epsilon$ 是[推进坐标](channel.md)的纵向实推进，$\epsilon\in(0,1]$，$\phi_\epsilon=U_\epsilon^*\phi$。$J_\perp$ 表垂直于推进轴的实推进生成元。设
$$
 \begin{gathered}
    C=\varphi(F),\quad J=\varphi(G),\quad \phi=C\Omega,\quad\psi=J\Omega,\\
    Z_+=C^*J\Omega,\qquad Z_-=J^* C\Omega .
 \end{gathered}
$$
$F$ 的紧支撑在 $u>0>v$，$G$ 的紧支撑在 $u<0<v$，亦允许互换两槽。$K\ge2$ 上盖两支撑上的 $|u|,|v|,|y|,|u|^{-1},|v|^{-1}$。磁场与各平移导数在能量光滑域使用，见 05 磁算子稿 (1)。以 $D$ 表真面梯度，置
$$
   N_\epsilon(l;\phi,\psi)
        =\sqrt2\epsilon\,\langle D\phi_\epsilon,l D\psi_\epsilon\rangle .
$$
$l=x^2$ 或 $y^2$，$x$ 是真面纵坐标，二次位置按型配对。存在连续 Schwartz 半范数 $p_0$、常数 $D_0,C_0<\infty$ 和 $\sigma>0$，使在 $p_0(F),p_0(G)\le1$ 时有如下结论。

取 $0<d\le1$。若其中一槽，例如 $\phi$，另有一枚普通 Schwartz 磁代表 $F_0$ 使
$$
  \varphi(F_0)\Omega=\phi,\qquad p_0(F_0)\le d,\qquad
     \|\mathbf1_{A\le2} Z_+\|+\|\mathbf1_{A\le2} Z_-\|\le d ,
                                                                    \tag{1}
$$
则
$$
 \boxed{\quad
       \sup_{0<\epsilon\le1}|N_\epsilon(l;\phi,\psi)|
                        \le C_0 K^{D_0} d^\sigma .
       \quad}                                                       \tag{2}
$$
$F_0$ **不需要**支在楔内。它只用于真空向量的估计，不用于算子乘积。后两份低能条件对沿同一零坐标作反向高频调制的两槽可由分部积分获得。没有把 $C^*\Omega$ 或两份 $Z$ 的全范数当成小量。

## 统一使用的图

$Q_\epsilon^\ell$ 按 [Laplace 稿](laplace.md)的记号。选择 $p_0$ 足够大，支付以下有限组图及 05 所用的测试半范数。在归一后有
$$
 \begin{aligned}
    |N_\epsilon(l;\phi,\psi)|&\le C\epsilon^{-2}d ,\\
    \|(1+A)^{1/2}\phi\|+\|\sqrt{\mathcal Q}\phi\|&\le C d,\\
    \|(1+A)^{1/2}\psi\|+\|\sqrt{\mathcal Q}\psi\|
                +\sum_\pm(\|(1+A)Z_\pm\|
                 +\|J_\perp(1+A)Z_\pm\|)&\le C .
 \end{aligned}                                                       \tag{3}
$$
首行用 05 单侧粗界于 $F_0,G$。次行的光面矩由 t16w 单磁长度图及其时空 Schwartz 版本对 $F_0$ 成立。末行用真实磁场的能量界和 Poincaré 协变，推进微分落在两个测试上，故不要求 $C,J$ 是有界算子。下文 $C_K$ 表这些固定上盖再乘 $K$ 的有限幂，可以逐处改动幂。$K$ 增大常数倍后仍如此。

对任一 $0<l_0\le1$，有
$$
    \|\mathbf1_{|k|\le l_0}(1+A)Z_\pm\|
                            \le C(d+\sqrt{l_0}) .                  \tag{4}
$$
低能部分用 (1)。对其余部分，先在 $A\ge1$ 平滑截断，在 $A\ge2$ 恒一。此截断与 $J_\perp$ 的交换差有一致上盖，因为 $|k|\le A$。在横向实推进的轨道上，纵向动量 $n$ 不变，$k=\sqrt{n^2+M^2}\sinh t$，$A=\sqrt{n^2+M^2}\cosh t$，故 $dk/dt=A$。在每条轨道上上述支撑中 $|k|\le l_0$ 占的快度长度至多 $2l_0$。可用推进搬运标架，使轨道测度为 $dt$，图导数为 $\partial_t$。也可直接将轨道上的平方范数作一维 Sobolev 估计，取快度区间 $[-1,1]$ 上的上确界，再用群作用和谱定理积分，结果相同。特别后一证明不需控制内部重数或更换标架的导数。真空已经在低能部分，证 (4)。

## 分环

取 05 二阶尾稿的平方窗 $f_L$，$L$ 取二幂，$d_L=(l/L^2)f_L$。仍是固定组形状的乘积窗。以下给
$\sum_L L^2|N_\epsilon(d_L;\phi,\psi)|$ 的上盖。窗口 $L\le C K$ 及中央剩余盘由总能量 Cauchy 和 (3) 控制为 $C_K d$。增大几何门槛后，在其余窗使用 05 二阶尾稿 (3)，即写
$$
        N_\epsilon(d_L;\phi,\psi)=\sqrt2\epsilon(T_L+V_L),
                   \qquad \theta=\epsilon L.
$$
$T_L$ 是真实应力，$V_L$ 是欧氏真空乘法势。下述上盖在 $\theta>K$ 时有时仍需使用 $\theta\le H$ 的公式，届时把 05 的门槛换成 $C K H$。为避免下端跟着变动，几何门槛 $L\le C K H$ 全部先用 $C_K H^2 d$ 即可。取任意 $H\ge2$，远端 $\theta>C K H$ 仍用原门槛的 05 二阶尾稿 (8)，总费用为
$$
                C_K H^{1-p_*},\qquad p_*>1.                         \tag{5}
$$
这里及下文只用原稿的绝对上盖，不需其有限零线段的定性消失。对复测试，在后者的真空项必须分别保留 $Z_+, Z_-$。这是因为与 $C$ 类空的半段把 $C^*$ 移入 $C^*J\Omega$，与 $J$ 类空的另一半段则读 $J^* C\Omega$。两个支撑互相类空，故在大环可以选同一次序抵消。支撑挪动和势项误差使用 05 磁算子稿对分离实虚测试的推广。涉及一槽小量处按复配对计算，不对实部和虚部分别要求 (1)。

### 应力项

在 $\theta\le C K H$ 中，先扣除 05 扩张窗 (1) 的两份主波。$l=y^2$ 时第一份是
$\langle\phi,H_{d_L(0,\,\cdot\,)}\psi\rangle$，其 $L^2$ 加权绝对和至多 $C d$。这里用 $\sum L^2d_L(0,y)\le C y^2$ 和 (3)。第二份带 $\epsilon^2$，只用其位置窗有界和 $a$ 型上盖，整个 $L^2$ 加权绝对和至多 $C_K H^2 d$。$l=x^2$ 时两主波皆零，纵窗在原点至一次为零，余波用 05 纵窗加强稿 (2) 所用的三次分部。

余波分别与 $Z_\pm$ 配对。按 05 扩张窗 (2) 后的能量负图上盖，作用 $(1+A)^{-1}$ 后二次范数至多 $C_K H^C \epsilon/L$，且截在 $|k|>L^{-1/2}$ 后可另省任意固定的 $L$ 负幂。确实该上盖中的 $q=L k$ 有任意多项式衰减，能量权上的对数代价可由 $H$ 的有限次幂支付。由 (4)，余项乘 $L^2$ 因而至多
$$
            C_K H^C \theta(d+L^{-1/4}).
$$
按 $L$ 求和后至多 $C_K H^C(d+\epsilon^{1/4})$。特别只需要波的横向实推进图和低能小量，未把任意高能产品当作强紧族。

### 真空势项

在 $0<\theta<\eta$，$0<\eta<1/2$，使用 05 二阶尾稿 (6)，有
$$
        \sum_{\theta<\eta}\epsilon L^2|V_L|
                              \le C_K \eta(1+|\log\eta|).
$$
在 $\eta\le\theta\le C K H$，先按高度 $r$ 在 $\delta L$ 切开，$0<\delta<1/2$。对 $r\ge\delta L$ 直接用应力预测上确界 $C r^{-3}$，乘积 $W_\epsilon=\overline{\phi_\epsilon}\psi_\epsilon$ 的一次范数只有 $C d$，由 (3)。故该段
$$
             \epsilon L^2|V_{L,\ge\delta L}|
                               \le C\theta\, d/\delta ,
$$
用到了 $\|\partial_i\partial_j d_L\|_1\le C$。对 $r<\delta L$，在 05 二阶尾稿 (5) 中，位置窗支撑到可交换片的距离下盖为 $C_K^{-1} H^{-C}\eta L$，用该稿的 $c(|x|+\epsilon L^2)$ 和替换后的门槛即可。于是以 $\min(1,(r/d_{\rm geo})^{p_*})\le (r/d_{\rm geo})^{p_*}$ 支付乘法误差。在两份半面线性项使用 05 扩张窗 (5) 证明中的小高度界，即 $r^2$ 乘配对至多 $C_K H^C L^{-1}(r/L)^{1/4}$。合起来得
$$
    \epsilon L^2 |V_{L,<\delta L}|
        \le C_K H^C\theta
            \big(\eta^{-p_*}\delta^{p_*-1}+\delta^{1/4}\big).
$$
这里不需低能改善，也没有把有号真空势的全高度绝对值逐点放大。几何和 $\sum_{\theta\le C K H}\theta\le C K H$，所以在此中间段只另付 $C_K H$。

## 分配幂次

合并得某个固定 $D_1$ 使总上盖为
$$
  C_K\left[
    H^{1-p_*}+\eta(1+|\log\eta|)
      +H^{D_1}
        (d+\epsilon^{1/4}+d/\delta+
                         \eta^{-p_*}\delta^{p_*-1}+\delta^{1/4})\right] .
$$
先设 $\rho=d+\epsilon$ 足够小，取 $\delta=\rho^{1/2}$、
$\eta=\rho^\nu$ 且 $0<\nu<(p_*-1)/(4p_*)$。括号内各项在 $H$ 以前有共同严格正幂。最后取 $H=\rho^{-\omega}$，$\omega>0$ 充分小。得 $C_K\rho^\gamma$，某个固定 $\gamma>0$。当 $\epsilon>d^{1/4}$ 改用 (3) 首行，至多 $C d^{1/2}$；其余有 $\rho\le 2d^{1/4}$。$d$ 不小时直接用 05 的整份一致上盖，亦可沿用各段估计取固定参数。于是 (2) 成立。

本稿保留 05 全部候选上游。所得幂与这些估计的常数无关，取决于固定测试半范数的阶数、门槛的固定多项式次数及 $p_*$。只处理带一小槽和低能小量的异槽矩阵元，不声称一般紧支磁测试已经有大推进的二阶矩上盖。

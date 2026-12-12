# 远端磁荷与局部比值

本端 ising-c4-09，Lacia。使用[退出时间比较](exit.md)、[实场斜率](../slope.md)和 t13s [远端磁泛函 (2)–(4)](../../20261211-tangent-uniqueness/transport/charge.md)。本页先在原格做有限份观测，不把临界白噪声当成逐点函数。

## 远端的时变响应

在题定原格记 $Q(h)=\ell(e^{h\cdot\sigma})/E e^{h\cdot\sigma}$，$b_i(h)=\partial_i Q(h)$，$h$ 为有限支撑任意实场。固定一个有限站集 $D$，包含场、观测、读数的支撑。$\ell$ 在 $D$ 上由一枚有界函数 $B_D$ 实现，即

$$
    E[B_D U]=\ell(U),\qquad
 B_D(\eta)=\frac{\ell(\mathbf 1_{\{\sigma|_D=\eta\}})}
                   {\Pr(\sigma|_D=\eta)} .
$$

给定实场后 $E_h B_D=Q(h)$，并有
$\operatorname{Cov}_h(B_D,\sigma_i)=b_i(h)$。对非负系数窗 $F=\sum_i f_i\sigma_i$，记 $b_F=\sum_i f_i b_i$，$g=\sum_i f_i>0$。取 [退出稿](exit.md)的逐站观测，后验场为 $h_t$。$C_t(F,B_D)=b_F(h_t)$，且

$$
 \begin{aligned}
 A_t &=\int_0^t\sum_j q_j C_s(F,X_j)b_{X_j}(h_s)\,ds,\\
 0&\le b_F(h_t)\le g,\qquad d[b_F]_t\le4(g-b_F(h_t))\,dA_t,\\
 EA_\infty&=b_F(h),\qquad A_\infty\le_{\rm cx}\tau_{g-b_F(h)}^{[g]} .
 \end{aligned}                                                       \tag{1}
$$

末行假定 $b_F(h_\infty)=0$，意为该条件协方差的极限为零，完整揭示 $F$ 即足够。$\tau_l^{[g]}$ 从 $\sqrt l$ 出发在 $\pm\sqrt g$ 退出。未完整揭示时用 $A_t+b_F(h_t)$ 也有同一比较。证明只需将三阶界的一腿用远站除以零场远端二点，在余下有限支撑上取极限。观测后仍在同一个有限支撑上施加实场，故三阶界对每份实际历史有效。$D$ 扩大不改变所有已用读数。

还可把 (1) 的积分看成两个鞅的交叉二次变差。给定报告时 $E_t B_D=Q(h_t)$ 且 $E_tF=m_F(h_t)$，于是

$$
     dQ(h_t)=\sum_j\sqrt{q_j}\,b_{X_j}(h_t)\,dI_j,\qquad
                 A_t=[m_F,Q]_t .                                   \tag{2}
$$

这给出零场开始时与磁窗大小无关的反向矩界。例如在 $g=1$ 时，任意 $p>0$ 有 $EA_\infty^{-p}\le2^{p+1}\Gamma(1+p)$，用[退出稿 (4)](exit.md)积分。

## 两层独立先验

在两张可不同的真实原格中，取有限表 $X_j^\ell=\alpha_j^\ell\sigma^\ell_{i(j)}$，$\ell=1,2$，$j$ 用同一有限下标，$\alpha_j^\ell>0$ 可不同，站可重复。第二层整体翻号后仍是同一个零场自由态。记 $D_j=X_j^1+X_j^2$，此时 $D$ 表表和而非站集。取 $w_j>0$，

$$
 H_\ell=\sum_j w_j X_j^\ell,\qquad
 H=H_1+H_2,\qquad g_\ell=\sum_j w_j\alpha_j^\ell .
$$

$T(D),H-T(D)$ 都逐坐标非减。例如把 t13v [差表读数 (1)](../../20261211-ising-kac-fold/contact.md)的第二层预先翻号。取两层各自的远端函数 $B_\ell$。记

$$
 R_\ell=\frac{\operatorname{Cov}(T,B_\ell)}{g_\ell},\qquad
 d_j^\ell=C_t(H,X_j^\ell),\qquad
 r_j^\ell=\frac{C_t(T,X_j^\ell)}{d_j^\ell}.
$$

在先验乘积中，给出两层各自的逐站观测。允许**两侧所有速度读同一份过去的联合报告**。两层的驱动噪声各自独立，给定报告后按似然仍为两层实场乘积。故 $d_j^\ell\ge w_j C_t(X_j^\ell,X_j^\ell)>0$，$0\le r_j^\ell\le1$。$0\le C_t(T,B_\ell)\le C_t(H,B_\ell)$ 先用正远站再送远可得。特别 $R_\ell\in[0,1]$。

写

$$
  a_j^\ell=\frac{d_j^\ell b_{X_j^\ell}(h_t)}{g_\ell},\qquad
  P^\ell_j=q_j^\ell a_j^\ell .
$$

完整揭示后，条件协方差均为零。由 (2) 及相同的协方差分解，

$$
   E\sum_j\int_0^\infty P^\ell_j\,dt=1,\qquad
       R_\ell= E\sum_j\int_0^\infty P^\ell_j r_j^\ell\,dt .          \tag{3}
$$

确实 $B_\ell$ 与对侧报告坐标在后验独立，所以 $C_t(T,B_\ell)$ 的负漂移只出现本侧项。对有限停时 $u$ 截断，第二式右侧应补 $E C_u(T,B_\ell)/g_\ell$，第一式补 $E b_{H_\ell}(h_u)/g_\ell$。

## 在同一位置配平

选取

$$
       q_j^1=\frac{a_j^2}{a_j^1+a_j^2},\qquad
       q_j^2=\frac{a_j^1}{a_j^1+a_j^2}.
$$

在有限时间内两项分子都严格正。$b_i(h)>0$ 可从有限支撑倾斜的幅度得出。具体地，零场两份独立样本给定一致站及其符号，分歧域为双倍键零场铁磁。对 $\operatorname{Cov}(\sigma_i,\sigma_y)$ 的两份样本差乘积先取条件期望，有非负值，且倾斜权只看一致站。所以实场协方差至少为 $e^{-4\|h\|_1}$ 乘零场协方差。先有限盒再自由耗尽、送远即可。各项在有限支撑场空间实解析，局部 Lipschitz，观测方程的漂移与扩散系数有界，所以全程有解。此时

$$
    P_j^1=P_j^2=P_j=\frac{a_j^1 a_j^2}{a_j^1+a_j^2}.
$$

不要求该协议最终揭示两侧。记 $A=\int_0^\infty\sum_j P_j dt$。两层在同一时空下的积分恰好相同，均只计当前揭示的部分。由 (3) 的有限时间版及余项非负性，

$$
 \boxed{\quad
  1-(R_1-R_2)\ \ge     E\int_0^\infty\sum_j P_j(1-r_j^1+r_j^2)\,dt .\quad}             \tag{4}
$$

对 $T$ 换成 $H-T$ 得另一方向。这里的 $r_j^\ell$ 仍是整个后验的比值，未变成逐坐标差分。

## 共同累计量的下界

取 $A_t=\int_0^t\sum_jP_jds$，$c_\ell(t)=b_{H_\ell}(h_t)/g_\ell$。有 $A_t+c_\ell(t)$ 为二次有界鞅，$c_\ell\in[0,1]$。每层都有极限 $c_\ell(\infty)$。对每个 $j$，$q_j^1+q_j^2=1$，故至少一边该坐标的总精度无穷。该侧 $X_j^\ell$ 的值由全部报告决定。事实上对 $Z_j^\ell$ 作 $\sqrt{q_j^\ell}$ 加权积分并除以累计精度即得，在精度趋无穷的事件上鞅强律适用。因而该侧 $b_{X_j^\ell}(h_\infty)=0$。仅凭此点尚允许两侧各自有未定坐标。

记 $\pi_j^\ell=w_j\alpha_j^\ell/g_\ell$，$p=\sum_j\min(\pi_j^1,\pi_j^2)$。$b_{X_j^\ell}/\alpha_j^\ell\in[0,1]$。逐位置用上面的一侧确定，便有 $c_1(\infty)+c_2(\infty)\le\sum_j\max(\pi_j^1,\pi_j^2)=2-p$。这给出

$$
 \boxed{\quad EA\ge p/2,\qquad
       \Pr(A\le u)\le \exp\left(-\frac{(p-2u)^2}{16u}\right)
                            \quad(0<u<p/2).\quad}                   \tag{5}
$$

事实上 $N=2-c_1-c_2-2A_t$ 从零开始，是两侧鞅之和。两侧驱动的创新布朗坐标不同，所以由 (1)，

$$
       d[N]\le 4(2-c_1-c_2)\,dA_t\le 8\,dA_t .
$$

在 $A\le u$ 上，$N_\infty\ge p-2u$。对正指数鞅先停在有限时间再用 Fatou，取指数参数 $(p-2u)/(8u)$ 即得。若同一层的 $\alpha_j^\ell$ 不依赖 $j$，两边倍率任意，均有 $p=1$，故 $EA\ge1/2$，$1/A$ 的任意固定正阶矩有统一上界。$A$ 本身的正阶矩由[退出稿 (3)](exit.md)作用于 $A+c_1(\infty)$ 即得。

逐位置的共同累计权与[退出稿 (5)](exit.md)中的两个总和取小者不同。这里适应地选择了两张格观察的相对速度，保持每一层每一站的独立噪声，没有增加层间键。实际格上的局部比值含义和缺口见[两格稿](grid.md)。

# 锐时应力中的外侧乘法

固定任一实际磁切线 $X$。使用 08 的[实时间局域应力 (1)–(5)](../../../20261211-ising-c4-08-even-spectrum/operator.md)、[分离守恒](../../stress/separated.md)、[真面通量 (1)–(2)](../../choice/comparison/flux.md)、[远片投影 (3)](../../choice/comparison/remote.md)及 05 的[法向能量 (1)–(2)](../../../20261211-ising-c4-05/energy/normal.md)等候选输入。不假定尺度律，不使用逆质量向量的菱形局部性。

令 $\mathcal H=L^2(\pi)$ 为真面二次空间，$A\ge0$ 为物理时间生成元，$P_s=e^{-sA}$，$\mathcal D_\infty=\bigcap_{m\ge0}\operatorname{Dom}(1+A)^m$。内积右线性。对 $f\in C_c^\infty(\mathbb R^2;\mathbb R)$，记 $\mathsf T(f)$ 为 08 稿 (3)–(4) 的**实时间**零时 $00$ 分量的型，即 $\mathsf T(f)$ 对应 $-T^E_{33}(f,0)$。另记
$$
   W_t(f)=\int f(z)E[T^E_{33}(z,t)\mid\xi]\,d^2z,\qquad
   \mathcal E_f(v,u)=\int f(z)\overline{D_zv}D_zu\,d\mu(\xi,z).
$$
$D$ 为 05 的真面梯度，只需其正型及链式法则。$\mathcal E_f$ 初始定义在 $\operatorname{Dom}A^{1/2}$，$|\mathcal E_f(v,u)|\le\|f\|_\infty\|A^{1/2}v\|_2\|A^{1/2}u\|_2$。$M_b$ 表有界函数 $b$ 的乘法。

## 单侧贴面

令 $\mathcal C$ 为 $v=P_s G$ 的线性张成，$s>0$，$G$ 是只读有界面片的有界真面函数。它在每个 $\operatorname{Dom}(1+A)^m$ 的图范数稠密，先用 $P_s$ 固定平滑再令 $s\downarrow0$。对任意 $v\in\mathcal C$、$u\in\mathcal D_\infty$ 有
$$
   \boxed{\qquad
     \lim_{t\downarrow0}\langle u,M_{W_t(f)}v\rangle
                   =\mathcal E_f(u,v)-\mathsf T(f)[u,v] .
   \qquad}                                                         \tag{1}
$$
由共轭也允许交换两槽。这里只要求**一槽**为有界正高度紧支预测，没有把两任意光滑能量向量的乘积预设在贴面乘法的域内。

确实，先取 $v=P_sG$。将 $G$ 放在正高度 $s$，对 $0<t<s/4$，用真面分隔及 08 稿 (3)，
$$
 \begin{aligned}
   -\mathsf T(f)[P_tu,P_{s-t}G]
     &=E\big[\overline{u(\xi_0)}\,T^E_{33}(f,t)\,G(\xi_s)\big]\\
     &=\langle u,M_{W_t(f)}v\rangle
                   +\langle u,B_3(t;f,G(\xi_s))\rangle .
 \end{aligned}
$$
第一行左侧的负号来自实时间 $00$ 的约定，空间积分照常。$B_3$ 是[真面通量 (1)](../../choice/comparison/flux.md)的条件协方差。由该稿和法向能量公式，它在二次空间的极限与 $u$ 配对恰为 $-\mathcal E_f(u,v)$。后一句先对预测核上的 $u$ 用法向能量定义，再按型连续性推广。点应力的平移和条件化可在 $t$ 固定时用一枚分离小壳代表，故左槽只需二次可积。最后 $P_tu\to u$、$P_{s-t}G\to v$ 在所有固定阶图范数成立，$\mathsf T(f)$ 按 08 稿 (4) 是其中某有限阶上的连续型，得 (1)。

## 去掉全部外侧奇性

设 $O$ 为平面上的一个有界开片，$\operatorname{supp}\nabla^2 f$ 到 $O$ 距离至少 $d>0$。则存在实有界乘法 $V_{f,O}$ 和一族有界实函数 $C_t$，后者只读 $O$ 外真面，满足
$$
    \boxed{\quad
         W_t(f)-C_t\longrightarrow V_{f,O}\quad\text{于 }L^\infty,
                \qquad
         \|V_{f,O}\|_\infty\le C d^{-1}\|\nabla^2 f\|_1 .
    \quad}                                                         \tag{2}
$$
$C_t$ 自身的上盖允许依赖 $t$。$\nabla^2$ 指普通空间 Hessian，取各分量绝对值积分之和。若 $f$ 在 $O$ 的邻域为常数，(2) 正适用。

为证，写 $U_{ij}(z,s)=E[T^E_{ij}(z,s)\mid\xi]$。点壳代表给 $|U_{ij}|\le C s^{-3}$ 及其正高分离导数上盖。由两次守恒，
$$
    W_t(f)=\sum_{i,j=1}^2
        \int_t^\infty (s-t)\int
                   (\partial_i\partial_j f)(z) U_{ij}(z,s)\,d^2z\,ds .
                                                                    \tag{3}
$$
确实 $\partial_s^2 T^E_{33}=\sum_{i,j\le2}\partial_i\partial_j T^E_{ij}$，无穷端 $W_s$ 及 $s\partial_s W_s$ 都趋零。先在有界真面测试上计算，再用上述一致上盖即可。

对所有 $z\in\operatorname{supp}\nabla^2 f$，令 $\Pi$ 为给定 $O$ 外真面后的条件均值。对 $s\le d/20$，
$$
               \|(1-\Pi)U_{ij}(z,s)\|_\infty
                               \le C s^{-3}(s/d)^{1+\kappa}.        \tag{4}
$$
这是[远片投影 (3)](../../choice/comparison/remote.md#预测到面片)的同一证明。真面给出时，可先在点 $z$ 周围半宽 $d/4$ 的方片条件下改变其余面资料。各 $T_{ij}$ 分量都能用半径 $s/8$ 的有界壳代表，固定这枚方片后用[严格壁臂 (1)](../../surface/arm.md)，上界只用上确界和支撑，与取迹无关。格到场按[片迹强逼近 (2)](../../../20261211-tangent-uniqueness/fk/subplane.md)。把片内预测再与 $\Pi$ 比较，至多多付二倍。

在 (3) 中对 $s\le d/20$ 的部分以 $\Pi U_{ij}$ 替换并保留，取其为 $C_t$，其它部分不放入 $C_t$。差额的被积式有可积上盖
$$
          C\|\nabla^2 f\|_1 s^{-2}\min(1,(s/d)^{1+\kappa}) .
$$
由正幂 $\kappa$，可在上确界范数中送 $t\downarrow0$，得 (2)。这里只须将时间和位置积分理解成二次空间积分，并按绝对上盖得到上确界的 Cauchy 性。没有假设 $W_t$ 本身的二次极限存在。

## 交换子

设 $B$ 有界，$B,B^*$ 保持 $\mathcal D_\infty$ 并在该 Fréchet 空间连续，且 $B$ 与 $O$ 外所有真面乘法对易。则
$$
 \boxed{\begin{aligned}
    \mathsf T(f)[u,Bv]-\mathsf T(f)[B^*u,v]
       &=\mathcal E_f(u,Bv)-\mathcal E_f(B^*u,v)\\
       &\quad-\langle u,[M_{V_{f,O}},B]v\rangle
                           \qquad(u,v\in\mathcal D_\infty).
 \end{aligned}}                                                     \tag{5}
$$
先取 $u,v\in\mathcal C$。两次使用 (1)，每次都有一槽不变，乘法项中的 $C_t$ 在交换子中精确相消。余下部分由 (2) 用算子范数传极限。于是 (5) 在预测核上成立。右侧两项和左侧都已知在 $\mathcal D_\infty$ 连续，用共同图范数逼近即得。此顺序不需要 $\mathcal C$ 在 $B$ 下保持不变。

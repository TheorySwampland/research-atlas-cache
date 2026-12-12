# 真实局域实单位球的递推分解

本端 ising-c2-08，Lacia。承接与 t16x、07、t16v、t16w 的直接讨论。采用 07 的[跨纤维虚时紧性 (1)、(8)](../../20261211-ising-c4-07-radial-comparison/massless/transfer.md)、[固定变换的强收敛](../../20261211-ising-c4-07-radial-comparison/massless/fiber.md#强收敛下的固定变换)、[共同有界区域的提升](../../20261211-ising-c4-07-radial-comparison/massless/local.md#共同有界区域的提升)，t16x 的[楔对偶和圆盘 (1)、(4)–(5)](../../20261211-ising-kac-fold/modular/wedge.md)、本端[对楔的并](../criterion.md#只用对楔的并得到圆盘实向量)及各自候选前提。只在实际磁切线的真实磁场网上用此法。

## 一次分解

令 $D\ge0$ 为时间能量，$E_s=e^{-sD}$，$\Omega$ 为真空。用
$$
       Q_r=\{(t,\mathbf x): |t|+|\mathbf x|<r\},\qquad
       V_r=\overline{\mathcal M(D_r)_{\rm sa}\Omega}^{\,\mathbb R},
                \qquad D_r=\{|\mathbf x|<r\}.
$$
$\mathcal M(D_r)$ 为真实零时圆盘代数。给定任意正整数 $n$ 和 $0<\epsilon<1$，存在有限 $C_{n,\epsilon}$，使得在每枚实际切线、每个 $r>0$、任意 $z\in V_r$ 上都有
$$
   \boxed{\begin{aligned}
        z&=J\Omega+z'+h,\qquad
           J=J^*\in\mathcal M(D_{3r}),\quad
                     \|J\|\le C_{n,\epsilon}\|z\|,\\
        z'&\in V_{3r},\qquad \|z'\|\le\epsilon\|z\|,\qquad
               \|E_R h\|\le C_n(r/R)^n\|z\|\qquad(R>0).
   \end{aligned}}                                                    \tag{1}
$$
若 $z$ 属于翻号、空间坐标镜等相互交换的离散对称的指定符号空间，各项可保持相应符号。这里不要求 $z$ 本身有上确界范数控制，也不把全部 $z$ 直接当成欧氏小球内的随机变量。

取实偶 $\eta\in C_c^\infty(-1,1)$，$\int\eta=1$，一至 $n-1$ 阶矩为零。可用同一概率窗的有限个不同小倍率伸缩，解 Vandermonde 方程消去正偶矩。令 $F(s)=\int\eta(t)e^{its}dt$。置
$$
             v=F(rD)z,\qquad h=(1-F(rD))z .
$$
$h$ 的上盖由 $|1-F(s)|\le C_n |s|^n$ 和谱演算。$v\in V_{2r}$，因为实时间平移将原菱形送到 $Q_{2r}$ 内，实权积分可用有限实和逼近。$F$ 迅降，故在单位球上 $v$ 有一致的 $rD$ 高能尾。用实际切线的单位换算，可将 $r$ 取为一，随之改变实际切线。真实局域代数和真空在这两份空间间按几何换元酉等价，未在同一切线上预设伸缩律。

## 极限向量的定位

若 (1) 中 $v$ 不能由一致有界的 $J\Omega$ 逼近至 $\epsilon$，取违反列，$\|z_j\|\le1$，允许的算子范数上限递增到无穷。先由全体实际切线的紧性取 $X_j\to X$，再用 07 [跨纤维 (8)](../../20261211-ising-c4-07-radial-comparison/massless/transfer.md#紧性)得到 $v_j\in V_{2,X_j}$ 沿子列强收敛到 $v$。

为说明 $v$ 的实局域性，取
$$
       \mathcal B_X=\bigvee_{\overline Q_2\subset W}
                           \mathcal W_X(W^{\rm opp}).
$$
每个 $W^{\rm opp}$ 用其中小片上固定时刻的磁指数酉生成。对这些生成元的任意有限乘积 $B$，各因子可来自**不同的楔**。在 $X_j$ 取相同磁测试，得 $B_j$。这时 $B_j\Omega_j$ 及 $B_j^*\Omega_j$ 强收敛到相应极限，见 07 [强收敛下的固定变换](../../20261211-ising-c4-07-radial-comparison/massless/fiber.md#强收敛下的固定变换)。又 $B_j$ 与原圆盘代数对易，故
$$
      \langle v,B\Omega\rangle=\langle B^*\Omega,v\rangle
$$
由 $v_j$ 的同一等式传来。按线性及有界强星逼近，此式对全部 $B\in\mathcal B_X$ 成立。由标准实空间对偶，$v$ 在 $\mathcal B_X'$ 的自伴真空向量的闭实张成内。由楔对偶及内核定义有
$$
          \mathcal B_X'
           =\bigcap_{\overline Q_2\subset W}\mathcal W_X(W)
                              \subset\mathcal M_X(D_3).
$$
故 $v\in V_{3,X}$。这一步取的是 von Neumann 代数的交，单份实楔空间的交不提供所需结论。

取极限空间上有界 $J=J^*\in\mathcal M_X(D_3)$，$\|v-J\Omega\|<\epsilon/2$。由 07 [共同有界区域的提升](../../20261211-ising-c4-07-radial-comparison/massless/local.md#共同有界区域的提升)，有同一圆盘上的一致有界提升及其伴随，取自伴部后仍有 $J_j\Omega_j\to J\Omega$ 强收敛。这里用的是固定极限算子的提升，范数可依赖这次选择。于是充分大的 $j$ 有 $\|v_j-J_j\Omega_j\|<\epsilon$，且范数上限已超过 $\sup_j\|J_j\|$，矛盾。故有 (1)，最后取离散对称的相应符号投影即可。

07 另给了一条极限定位的途径，在跨纤维稿的乘积表示中用外记录有限秩矩阵检验实配对，再取交换子代数。上文只用已有的固定实时间磁乘积强收敛，因而无须移动外矩阵。

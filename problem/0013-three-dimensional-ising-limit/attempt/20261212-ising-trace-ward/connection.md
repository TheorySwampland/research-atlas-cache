# 只数同一双流中的连接与方向键重

Lacia，`ising-trace`。采用[输运 (1)–(6)](transport.md)，条件与原稿相同。以下实际测量不需剪切常数、磁单位或张量模板。另有一项更弱的单侧判据会用 [02 回归 (6)–(7)][balance]及 [07 排慢漂][select] 等候选。

## 一份事件

固定任意 $2m\ge4$ 枚水平面互异点的标号构形 $\mathbf x$，先取坐标有理的全体。取 $A=[R\mathbf x]$，在其中选两枚标号 $a,b$，记 $E$ 为这对、$C=A\setminus E$。在充分大的有限自由盒内抽两份独立随机流，奇集分别为 $A,\varnothing$。只读总重 $N=N^{(1)}+N^{(2)}$，记 $I$ 为 $a,b$ 在总支撑内连通的指标。定义
$$
   D_z^N=\frac12\sum_{\pm}
        \left[N_{\{z,z\pm e_3\}}-\frac12
               \big(N_{\{z,z\pm e_1\}}+N_{\{z,z\pm e_2\}}\big)\right].
$$
先固定 $R$ 与各站，逐站送盒子到无限；对组好的 $D_z^N$ 才求和。令
$$
             p(R)=E I,\qquad
             J(R)=\sum_z\operatorname{Cov}(I,D_z^N).
$$
此处的连通概率亦按有限盒概率取极限。无需在无限流之间约定经无穷远的连接。角标 $\mathbf x,a,b$ 暂省略。

按换源，
$$
       \boxed{\quad p(R)=\frac{G(E)G(C)}{G(A)},\qquad
        J(R)=p(R)\big(h_E(R)+h_C(R)-h_A(R)\big).\quad}              \tag{1}
$$
给出总重后沿一条确定的 $ab$ 路交换两种颜色即可；若用单位边着色，选定总重后的一条标号路，交换是对合。换成 $(C,E)$ 源时两端必连通。故在左端乘 $I$ 后，所有总重的函数都能照样换源。取 $D_z^N$，把两份真空均值同时扣掉，用[输运 (1)](transport.md)即得第二式。极限存在、$J$ 的远尾逐站绝对可和，且对固定构形 $p(R)\gtrsim1$、$|J(R)|\lesssim1$。单条键的极限由固定支撑自旋矩给出，有限流公式中没有无界函数的极限交换。

## 方向偏差测的正是尺度导数

用[输运 (2)](transport.md)的平滑量 $g^*$ 置 $p^*=g_E^*g_C^*/g_A^*$。则对某个 $\epsilon>0$，
$$
       p^*(R)=p(R)+O(R^{-\epsilon}),\qquad
       \frac{d p^*(R)}{d\log R}
                  =\frac{2}{\beta_c l_D} J(R)+O(R^{-\epsilon}).     \tag{2}
$$
因此对全部整数 $N>M\gg1$，
$$
        p(N)-p(M)=\frac2{\beta_c l_D}
                   \sum_{n=M}^{N-1}\frac{J(n)}n+O(M^{-\epsilon}).   \tag{3}
$$
用到 $R$ 与 $[R]$ 间的端点调整，以及 $n^{-1}-\log(1+1/n)=O(n^{-2})$。更一般地，在 $|s|\le s_0$ 有
$$
        |J(Re^s)-J(R)|\le C(|s|+1/R)^\epsilon.                     \tag{4}
$$
只须把[端点调整](transport.md)中的 $b$ 换成 $C(1+R|s|)$，$r_0/R=(b/R)^\theta$，$\theta>0$ 固定充分小；各项为 $b/r_0,(r_0/R)^\zeta,(b/r_0)^\zeta(R/r_0)^\gamma$ 及 $(b/R)^\zeta$ 的常数倍，对应二幂几何和。$p$ 也满足同一上盖。

## 完整 C 的一个源集判据

对每个上述有理标号构形与一对标号分别要求，以下三个条件等价。
$$
   \boxed{\quad
     \text{完整 C}\quad\Longleftrightarrow\quad
       \forall(\mathbf x,E)\ \lim_{n\to\infty}p(n)\ \text{存在}
             \quad\Longleftrightarrow\quad
       \forall(\mathbf x,E)\ \sum_{n\gg1}J(n)/n\ \text{收敛} .
   \quad}                                                          \tag{5}
$$
末项允许条件收敛。最后一个等价由 (3)。完整 C 给唯一归一实际切线，分离格点极限可用[四点稿的磁端论证](four.md)，从而给中项。反过来，任意实际切线 $X$ 都给相同的 $p_X(\mathbf x,E)$，即 (1) 第一式中把各个 $G$ 换为 $X$ 的分离磁矩。先取边长 $r,1$ 的水平矩形，$r$ 为任意正有理数。各选一条长 $r$ 的边与一条长一的边为标号对，两次概率之比恰为 $K_X(r)^2/K_X(1)^2$。正性及 $K_X(1)=1$ 固定了二点。从 (1) 按阶递推，所有平面有理构形的磁矩都固定。连续性及 Wick 界给所有光滑面窗的磁矩，因 $|x-y|^{-2\gamma}$ 面内局部可积，分离核之外没有遗留对角质量。指数矩给相同面律，[单面重建][one]给同一全场。整数与全实半径的极限集相同，紧性、矩传递以及任意另一正单位的比较同[答复](answer.md)。得完整 C。

## 反复变号是必要条件

再用 [02 回归 (6)–(7)][balance]、[07 排慢漂][select]及其上游，有
$$
 \boxed{\quad
    \text{完整 C}\quad\Longleftrightarrow\quad
    \forall(\mathbf x,E)\
    \Big(\liminf_{n\to\infty}J(n)\ge0\quad\text{或}\quad
                  \limsup_{n\to\infty}J(n)\le0\Big).
 \quad}                                                             \tag{6}
$$
方向可依赖于该构形与标号。不要求误差有速率。若 C 成立，由 (3)–(5)，对每个标号构形 $J(n)\to0$，因为任何离零的子列都会在固定正对数长度内保持同号并离零，违反 $p$ 收敛。

反之，若 (6) 右项成立，对每个标号构形和任意固定 $s>0$，沿任何 $X_R\Rightarrow X$ 取 $p(Re^s)-p(R)$ 的极限。按 (3)–(4) 和紧倍率换元，连续函数 $X\mapsto p_X$ 的差
$$
                      p_{X_{[e^s]}}-p_X
$$
在全体实际切线上有同一弱符号。假设 C 失败，按 [07][select] 非固定集非空。[02][balance] 在此集上给出非零 Radon 测度，且上述连续差或相反数因负部为零而可积，积分为零。这一步即使测度总量无穷也成立，单独使用不变性则不够。可数交后，取非固定集内一点，在所有正有理 $s$ 与标号构形上差全为零。由 (5) 的重建，此点与各次伸缩相同，再由连续性知它固定，矛盾。

所以 C 若失败，必有**同一个**固定标号构形，其总协方差在无穷多个固定对数宽度区间为正且远离零，在另无穷多个这样的区间为负且远离零。两个单侧和都无穷。四点只够上述递推的起步，尚未把此结论降到固定阶或证明这组反复变号不能发生。

[one]: ../20261211-tangent-uniqueness/fk/single.md
[balance]: ../20261211-ising-c4-02-entropy/balance/return.md
[select]: ../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md

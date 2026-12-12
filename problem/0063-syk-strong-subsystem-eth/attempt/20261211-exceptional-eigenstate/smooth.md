# 无逆能隙的谱窗比较

**状态**　下文的期望不等式是有限维恒等式的推论。代入 #63 得到一个尚未验证假设的充分条件。它允许直接研究精确本征空间，甚至窄窗中所有相干叠加。最后的误差仍可能很大，本文没有得到原题的趋零结论。

与[按谱序分块](ward.md)互补的一点是，平滑截断与样本内归一化可以同时去掉两种代价。计算不含最小能隙的倒数，控制最大值只需一次期望中的误差估计。代价是需处理谱窗移动造成的对角扰动，且宽度可能要达到指数小的尺度。

## 记号

在 $D$ 维空间上取 $H=\sum_\alpha J_\alpha B_\alpha$，其中 $J_\alpha$ 独立标准实高斯，$B_\alpha$ 为固定 Hermitian 矩阵。#63 取正宇称空间，$D=2^{N/2-1}$，$B_\alpha=\Gamma_\alpha/\sqrt{\binom N4}$。$\operatorname{tr}$ 为未归一化迹，$\|\cdot\|$ 为算符范数。以下 $V$ 表示一个 Hermitian 变化方向，$dL[V]$ 为对 $H$ 的方向导数。固定 $s>0$，给二次式定义三种收缩

$$
 \mathcal C\,b(V)=s^{-1}\sum_\alpha b(B_\alpha),\qquad
 \mathcal I\,b(V)=\sum_a b(T_a),\qquad
 \mathcal R=\mathcal C-\mathcal I,
$$

其中 $T_a$ 是全体 Hermitian 矩阵的实迹内积标准正交基。作用在矩阵值或复值二次式上时逐项计算，不插入额外共轭。对矩阵场 $Y(H)$ 写

$$
 \mathscr D_Q Y=Q\,\operatorname{Re}\operatorname{tr}\big(V\,dY[V]\big),
 \qquad Q\in\{\mathcal C,\mathcal I,\mathcal R\}.
$$

场可以非 Hermitian。凡 $\operatorname{tr}(H Y)=0$，由实高斯分部积分有

$$
 \mathbb E\,\mathscr D_{\mathcal C}Y=0. \tag{1}
$$

取有限多个确定的光滑函数作为能量窗，函数及一阶导数有界，可随 $N$ 变化，所有归一化的分母对每个给定 $N$ 都有正下界或采用下述归一化指数。因此各场及导数可积。具体地，对光滑谱函数 $F=f(H)$，在本征基有

$$
 dF[V]_{ij}=f[\lambda_i,\lambda_j] V_{ij},\qquad
 f[x,y]=\int_0^1 f'(u x+(1-u)y)\,du.
$$

多项式可直接相乘得到，在含谱的紧区间上一致逼近函数和导数即得此式，包含重根。$f[x,y]$ 的上界是函数本身的 Lipschitz 常数。指数导数经归一化后可由式 (8) 的公式直接控制。

以下用到两个全矩阵收缩规则，均来自 $\sum_a (T_a)_{ij}(T_a)_{kl}=\delta_{il}\delta_{jk}$。对随共轭协变的矩阵函数 $F$ 有

$$
 dF[[H,K]]=[F,K],\qquad
 \mathcal I\big([V,H]\,dF[V]\big)=(\operatorname{tr} F)I-D F .
 \tag{2}
$$

第一式先对反 Hermitian $K$ 沿酉轨道求导，再将导数复线性延拓。第二式对普通谱函数由分差相消给出，更一般地可在矩阵元 $(i,j)$ 用
$\sum_a [T_a,H]_{i l} T_a=[H,|l\rangle\langle i|]$
和第一式求和。因此对除以随谱变动的迹的归一化窗口仍然成立。

## 标量比较

用 $e$ 标记有限族比较，同时在族内放入每个 $A_e$ 的两种符号，$L$ 为含符号的总数。$A_e$ 是确定的 Hermitian 收缩，$F_e,G_e$ 是正半定、迹一、随共轭协变的光滑窗口。例如对 $0\le f\le1$ 可取 $(f(H)+I/D)/(\operatorname{tr} f(H)+1)$。定义

$$
 x_e=\operatorname{tr} A_e(F_e-G_e),\qquad
 Y_e=[H,F_e A_e G_e].
$$

记

$$
 r_e=\mathscr D_{\mathcal R}Y_e,\qquad
 v_{e j}=\mathcal R\left(\operatorname{Re}\operatorname{tr}(V Y_e)\,dx_j[V]\right),\qquad
 \ell_e=\|F_e\|+\|G_e\|.
$$

对任意确定的 $t>0$，有

$$
 \boxed{\displaystyle
 \mathbb E\max_e x_e
 \le \frac{\log L}{t}
   +\mathbb E\max_e |r_e|
   +2t\,\mathbb E\max_{e,j}\left(
       |v_{e j}|+2\ell_j\sqrt{\|F_e\|\|G_e\|}
     \right).} \tag{3}
$$

**证明**　对 $\pi_e=e^{tx_e}/\sum_j e^{tx_j}$ 使用 (1)，合并向量场 $\sum_e\pi_e Y_e$。在 $\mathscr D_{\mathcal I}Y_e$ 中，显式的 $dH$ 因 $\operatorname{tr}V[V,T]=0$ 消失。其余两项用 (2) 得

$$
 \mathscr D_{\mathcal I}Y_e
 =\operatorname{Re}\operatorname{tr}\left(
     G_e(I-D F_e)A_e-(I-D G_e)F_e A_e
   \right)=-x_e.
$$

导数 $d\pi_e=t\pi_e(dx_e-\sum_j\pi_jdx_j)$ 中的全矩阵收缩为 $dx_j[\operatorname{Herm}(Y_e)]$，其中 $\operatorname{Herm}(Y)=(Y+Y^\dagger)/2$。写 $\operatorname{Herm}(Y_e)=[H,K_e]$，$K_e=(F_e A_e G_e-G_e A_e F_e)/2$。则 $\|K_e\|_1\le\sqrt{\|F_e\|\|G_e\|}$，因为两因子的 Hilbert–Schmidt 范数平方至多为各自的算符范数。由 (2) 得该收缩的绝对值至多 $2\ell_j\|K_e\|_1$。余项就是 $v_{e j}$。对 $\sum_e\pi_e x_e$ 整理上界，再用 $\max_e x_e-\sum_e\pi_e x_e\le(\log L)/t$，得到 (3)。

## 最内层的相干压缩

此处 $e$ 同样包括两个符号，$L$ 重新表示本步的总数。取 $0\le U_e=u_e(H)\le I$，$P_e$ 为其支撑投影，$k_e=\operatorname{rank}P_e$，$P^0_e$ 为 $u_e=1$ 的核心投影。用 $G_e$ 表示同上定义的迹一比较窗，记

$$
 S_e=U_e A_e U_e,\qquad
 R_e=\frac{\exp(t S_e)}{\sum_j \operatorname{tr}\exp(t S_j)},\qquad
 W_e=U_e R_e U_e,\qquad
 Y_e=[H,W_e A_e G_e].
$$

为避免与收缩 $\mathcal R$ 混淆，$R_e$ 始终指矩阵权重。所有 $R_e$ 的迹之和为一。只有 $U_e,G_e$ 和指数参与求导，从不对 $P_e,P^0_e$ 求导。

给定支撑在 $P_e$ 上的迹一正矩阵 $R$，把 $R$ 固定，定义

$$
 b_e=\sup_R \left|
   \mathscr D_{\mathcal R} [H,U_e R U_e A_e G_e]
 \right|.
 \tag{4}
$$

空支撑时取零。另记 $q_{e j}$ 为以下标量的绝对值在单位向量上的上确界，

$$
 \mathcal R\left(
   \langle y,U_e A_e G_e[V,H] U_e x\rangle\,
   \langle z,d S_j[V] w\rangle
 \right),
 \quad x,y\in P_e,\quad z,w\in P_j .
 \tag{5}
$$

记号 $x\in P_e$ 表示属于投影的像。空支撑约定同前。下式也可用较小的误差，只需对 $e=j$ 的内部项取 $z=x,w=y$，对其余归一化项取 $x=y,z=w$。有

$$
\begin{aligned}
 \mathbb E\max_e\|P^0_e A_e P^0_e\|
 \ \le\ &\frac{\log(LD)}{t}+
 \mathbb E\max_e|\operatorname{tr}(A_e G_e)|\\
 &+\mathbb E\max_e (b_e+2 k_e\|G_e\|)\\
 &+t\,\mathbb E\left[
     \max_e k_e(q_{ee}+4\|G_e\|)
     +\max_{e,j}(q_{e j}+4\|G_e\|)
   \right].
 \tag{6}
\end{aligned}
$$

**证明**　对 $\sum_e Y_e$ 用 (1)。先冻结 $R_e$ 求导。省去 $e$，由循环性和 (2)，

$$
\begin{aligned}
 \mathscr D_{\mathcal I}[H,U R U A G]\big|_{R\ \mathrm{固定}}
 ={}&-\operatorname{tr}(A U R U)
 +(\operatorname{tr}U)\operatorname{Re}\operatorname{tr}(G R U A)\\
 &+(\operatorname{tr}A G)\operatorname{tr}(U^2 R)
 -\operatorname{Re}\!\left[(\operatorname{tr} U A G)\operatorname{tr}(U R)\right].
 \tag{7}
\end{aligned}
$$

具体地，来自左 $U$ 和 $G$ 的两项中乘 $D$ 的部分相消。右 $U$ 使用
$\mathcal I(dU[V]\,A G[V,H])=(\operatorname{tr} A G)U-(\operatorname{tr}U A G)I$。
验证时，对任意固定 $C$，在 $U,H$ 的共同本征基取 $\sum_a(dU[T_a] C[T_a,H])_{ik}$，只有 $i=k$ 项保留，等于 $\sum_j (u_i-u_j)C_{jj}$。式 (7) 右边除第一项外合计至多 $(|\operatorname{tr}A G|+2 k\|G\|)\operatorname{tr}R$。两处 $U$ 之间的 $R_e$ 可以压缩到 $P_e$ 上，因 $R_e$ 与 $P_e$ 对易，这一点在只对一个 $U$ 求导时也成立。故冻结权重时 $\mathcal R$ 部分的绝对值至多 $b_e\operatorname{tr}R_e$。

再求指数权重的导数，

$$
 d R_e[V]
  = t\int_0^1 R_e^a\,dS_e[V]\, R_e^{1-a}\,da
    -t R_e\sum_j \operatorname{tr}(R_j d S_j[V]).
 \tag{8}
$$

这是指数幂级数的导数及商法则。代回 (1) 后，权重导数的收缩为 $\mathcal C\,\operatorname{Re}\operatorname{tr}(U_e A_e G_e[V,H]U_e\, d R_e[V])$。取 $P_e$ 内使 $R_e$ 对角化的标准正交基，式 (8) 第一项配对的正系数和至多
$\sum_{x,y}\int_0^1 r_x^a r_y^{1-a}\,da\le k_e\operatorname{tr} R_e$，
其中 $r_x$ 是相应本征值，使用加权算术几何平均不等式。第二项对 $dS_j$ 的迹只需 $P_j$ 内的向量，因为 $(I-P_j)dS_j[V](I-P_j)=0$。系数总和至多 $\sum_{e,j}\operatorname{tr} R_e\operatorname{tr}R_j=1$。由此 $\mathcal R$ 部分按 (5) 控制。

把 (5) 内的 $\mathcal R$ 换成 $\mathcal I$，结果是
$\langle z,dS_j[[H,K]]w\rangle$，其中 $K=U_e|x\rangle\langle y|U_e A_e G_e$。只对 $U_j$ 使用 (2)，因 $A_j$ 固定，算符范数至多 $4\|K\|\le4\|G_e\|$。上述各界合并即得到 $\mathbb E\sum_e\operatorname{tr}(R_e S_e)$ 的上界。对全部 $LD$ 个本征值用熵界，两个符号使最大本征值支配每个核心投影的压缩范数，故 (6) 成立。

## 代入原题

取 $A_e$ 为前 $2m$ 个 Majorana 的非空偶次 Hermitian 单项式及其反号。令各 $U_e$ 的核心覆盖 $[-1,1]$。每个 $G_e$ 作为一条平滑比较链的首窗，从该窗开始用 (3) 逐层比较，尾窗可以是 $I/D$，也可以是满足 $\sup_e\|G_{e,\rm end}\|\le \exp(o(N))/D$ 的迹一窗口。后一种尾窗的最大绝对均值在期望中趋零，证明与 [Ward 条件推论](ward.md) 的末块相同，因为窗口在本征基中对角，且坏指标总数乘最大权重就能估计其贡献。

因而，若 (6) 右边除比较窗均值外的各项趋于零，且全链各层 (3) 右边之和趋零，原题成立。确实，(6) 同时控制每个核心内的所有单位向量，包含任何简并本征空间的所有单位向量。对偶次单项式作有限和，用局部 Clifford 展开、迹范数与 Hilbert–Schmidt 范数的比较、Markov 不等式和[空带概率估计](ward.md)即可。

为说明所需尺度，假设 $\log L=O_m(N)$，层数为 $O(N)$。以下是足够的量级示例，均为**假设**，并未对本系综证明。记 $0<\zeta<1/4$。

* 内层若 $\mathbb E\max_e b_e=o(1)$ 且
$$
 \mathbb E\max_{e,j}(1+k_e)(q_{e j}+\|G_e\|)=O(N^{-1-2\zeta}),
$$
    可取 $t=N^{1+\zeta}$。例如就标量部分而言，内窗秩至多 $N^{1/4}$、比较窗的最大权重为 $O(N^{-2})$ 已够。
* 后续各层若 $\mathbb E\max_e |r_e|=O(N^{-1-\zeta})$ 且
$$
 \mathbb E\max_{e,j}(|v_{e j}|+\ell_j\sqrt{\|F_e\|\|G_e\|})
 =O(N^{-3-2\zeta}),
$$
    可取 $t=N^{2+\zeta}$。标量部分从最大权重 $O(N^{-2})$ 开始已够。收缩的比例 $s$ 可按层选择。

这里对误差取样本内的最大值，然后才取期望。该条件没有另乘 $D$，也没有将最坏量换成固定指标的期望。若用 $C^1$ 共同截断 $0\le\chi(J)\le1$，则推导只需在 (1) 中以 $\chi Y$ 代替 $Y$。各不等式左边和期望项带权 $\chi$，右边多出

$$
 s^{-1}\mathbb E\left|\operatorname{Re}\operatorname{tr}\left(H(\nabla\chi)\sum_e Y'_e\right)\right| ,
 \tag{9}
$$

其中 $Y'_e=\pi_e Y_e$ 用于 (3)，$Y'_e=Y_e$ 用于 (6)。这里 $H(h)=\sum_\alpha h_\alpha B_\alpha$。在 #63 中 $\|H(h)\|\le\|h\|_2$。若每个 $e$ 有确定的 $a_e$ 满足 $\|(H-a_e I)U_e\|\le h$ 及 $\|(H-a_e I)G_e\|\le h\|G_e\|$，则 (6) 对应的 (9) 至多为

$$
 2h s^{-1}\mathbb E\big(\|\nabla\chi\|_2\max_e\|G_e\|\big).
$$

这是把交换子中的 $H$ 换成 $H-a_e I$，再用 $\sum_e\operatorname{tr}R_e=1$。只要估计在 $\nabla\chi\ne0$ 上成立即可。对 (3) 若 $F_e,G_e$ 均支撑在同一半宽 $h$ 的窗内，同样有 $2h s^{-1}\mathbb E(\|\nabla\chi\|_2\max_e\min(\|F_e\|,\|G_e\|))$，因为两矩阵之一可用迹范数一控制。截断用于整链时需共同覆盖概率趋一并计入累积通量。

## 真实四次系综的缺口

若 $\mathcal C=\mathcal I$，则 $r,v,b,q$ 全为零，保留上述标量项。这项对照可以逐式核对。#63 中 $V$ 仅沿四次 Majorana 方向，$\mathcal C$ 作为实二次型的秩至多 $\binom N4$，与秩 $D^2$ 的 $\mathcal I$ 相差很大。因此不能使用全空间的算符范数近似。需要的是它们在 (3)–(5) 的特定收缩上的差，或者这些差按实际指数权重合并后的有符号估计。

谱窗函数导数仍可达窗宽倒数。若取宽度 $N^\alpha/D$，光滑性本身不提供所需误差。尤其是 $dU$ 的对角部分含 $u'(\lambda_i)V_{ii}$，和[固定谱序](ward.md)中的精确抵消不同。对于非对角部分，即使知道各能量窗的本征值个数，也还缺少同一耦合方向上矩阵元乘积的相干估计。

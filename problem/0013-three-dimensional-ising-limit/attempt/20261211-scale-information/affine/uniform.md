# 把局部磁残差和晚报告误差传给整个梯度测度

ising-04，Lacia。采用[薄带改进 (1)](screening.md)、[次高斯残差 (1)](residual.md)、[直线版本 (1)–(5)](jacobian.md)、[共同标记 (1)–(7)](entrance.md)及各自候选输入。题定原格的一条实际切线在固定立方 $D$ 内使用未观测外部的创新实现。以 $\gamma$ 表创新白噪声律，$\mathfrak M(dB,dx)$ 表第四轮标记。$M_t(B)$ 是原后验均值，$X=\mathcal X(B)$ 在 $\gamma$ 下取真实样本，$\mathcal X^\sharp$ 为[整数时刻极限 (3)](jacobian.md)。沿用 $\phi_h,X_h,A_h,F,c_h,W_h$ 的[残差稿记号](residual.md)。对任意输入场 $U$ 也写 $W_h(U)=A_h F(U_h/A_h)-c_h U$。常数 $A_h,c_h$ 均用原切线指定。

## 结果

固定 $f\in C_c^\infty(D)$，内紧集 $E\Subset D$，取整段二幂宽 $h=2^{-j}$、$w=2^{-i}$，$i\ge i_0$ 足以保留所需紧内缓冲。对每个固定 $\vartheta>0$，当 $j-i\ge\vartheta j$ 时，有
$$
 \boxed{\quad
   \int \sup_{y\in E} |(f W_h(\mathcal X^\sharp))*\phi_w(y)|
                \,d\mathfrak M
                \le C_{f,E,\vartheta} A_w (h/w)^{\eta/2}.
        \quad}                                                      \tag{1}
$$
其中 $\eta>0$ 取[次高斯残差 (1)](residual.md)中的小正幂。对任意 $D_0>0$，取充分大的固定整数 $J$，$T_j=2^{Jj}$，则还有
$$
 \int \max_{i_0\le i\le j}
     \sup_{y\in E}|(\mathcal X^\sharp-M_{T_j})*\phi_{2^{-i}}(y)|
                       \,d\mathfrak M
                              \le C_{D_0,E,J}2^{-D_0 j}.           \tag{2}
$$
这两项均在整个标记下使用，包括创新路径边际对 $\gamma$ 的奇异部分。证明用有限时间网格，不需要预设梯度关于高斯律绝对连续。

## 直线上的上盖

令 $e=\mathbf1_{[0,1]}\mathbf1_D/\sqrt{|D|}$，$X^\lambda$ 表 $B+\lambda e$ 上连续延拓的终值，$M_t^\lambda$ 表相应的有限时间读数。对只读内紧集 $E$ 中标记位置的非负费用，若在各条直线上其大小由非负函数 $H(B)$ 上盖，则
$$
   \int \mathbf1_{\{x\in E\}} H(B)\,d\mathfrak M
       \le C E_\gamma\!\left[
           \sup_{|\lambda|\le1}H(B+\lambda e)
                        (X^1-X^{-1})(f_0)\right],                 \tag{3}
$$
$f_0$ 可取任一非负光滑内窗，在 $E$ 上至少一。对不限制 $x$ 的费用取 $0\le f_0\le1$ 穷尽 $D$，同样可用右边两因子的 Cauchy 上盖，第二因子有一致的每个固定阶矩。此处 $H$ 在两边均取相应直线上的版本，以下仅用连续路径上可由可数稠密表求上确界的测试。按[共同标记 (6)](entrance.md)，$\mathfrak M\le C \mathcal J_e$。对[直线表示 (1)](jacobian.md)用 $\varphi(z)\le C\int_{z-1}^{z+1}\varphi(v)dv$，交换 Stieltjes 积分和 $v$ 积分，即得 (3)。不限制 $x$ 时的一致矩来自固定 Cameron–Martin 平移、原二点界与 Wick。

## 有限时间的网格

在 $\gamma$ 下取 $|\lambda|\le1$。由[薄带改进 (1)](screening.md)，对任意 $\epsilon>0$、任意 $L<\infty$，每个固定 $T\ge2$ 有
$$
 \Pr_\gamma\left\{
    \sup_{\lambda\ne\lambda'}
     \frac{\|M_T^\lambda-M_T^{\lambda'}\|_\infty}
                 {|\lambda-\lambda'|}
                  >\exp(T^\epsilon)\right\}
                                      \le C_{\epsilon,L}T^{-L}.     \tag{4}
$$
事实上格上[参数导数 (5)](sweep.md#整族的参数网格)的二次范数上盖乘 $C_T$ 从二次到上确界的范数，得到 $C\exp(K_T^*)$。按 (1) 取比 $\epsilon$ 小的幂和足够高的矩。传到切线只须对有限个有理参数对、有限个格胞无关的非负光滑概率窗传递，阈值可先留固定倍余量，再取可数穷尽。固定时间原来已有确定的 $C e^{CT}$ 灵敏度，故可延拓。原报告均值及其平移取[直线稿末端的有限时间版本](jacobian.md#为何终端场可以共用)。

对确定参数，真报告表示直接给
$$
     \|(X^\lambda-M_T^\lambda)(v)\|_{L^q(\gamma)}
                         \le C\sqrt{q/T}\,\|v\|_2\quad(q\ge2).      \tag{5}
$$
先取零平移，$X(v)-Y_T(v)/T$ 是仪器高斯误差，其条件均值也有同样上盖。再用 Cameron–Martin 和 Hölder，平移密度的二阶范数有统一界，只需把 $q$ 换为 $2q$。同理，[原残差 (1)](residual.md)对每个固定 $|\lambda|\le1$ 的终值仍有相同形式的全部矩上盖。

现在取 $T=T_j$。对任意固定 $D_1$，可先依它选 $J$ 充分大，再选 $\epsilon>0$ 充分小。用步长至多 $\exp(-2T^\epsilon)$ 的均匀参数网格，网点数至多 $C\exp(2T^\epsilon)$。对每个固定参数，在支于内紧集的空间坐标上，(5) 给
$$
    \left\|\sup_{y\in E}
          |(X^\lambda-M_T^\lambda)*\phi_{2^{-i}}(y)|
                       \right\|_q
                    \le C_E \sqrt{q/T}\,2^{7i/2}.                  \tag{6}
$$
用空间二阶 Sobolev 嵌入，将至多二阶导数的二次空间范数按 Minkowski 与 (5) 上盖即可。$E$ 可预先扩大固定一点。取 $q$ 为至少 $T^{2\epsilon}$ 的相邻整数，按 Markov 及全部参数网点、$i_0\le i\le j$ 并界。只要 $J(1/2-\epsilon)>7/2+D_1$，除任意 $O_L(2^{-Lj})$ 的概率，(6) 所用读数同时不超过 $2^{-D_1j}$。在 (4) 的好事件上，网点之间的 $M_T^\lambda$ 相差至多 $\exp(-T^\epsilon)$。对非负空间窗，终值在相邻网点间按序夹逼，故
$$
 \sup_{|\lambda|\le1}\max_{i_0\le i\le j}\sup_{y\in E}
           |(X^\lambda-M_T^\lambda)*\phi_{2^{-i}}(y)|
                            \le C2^{-D_1j}                          \tag{7}
$$
亦除任意 $O_L(2^{-Lj})$ 的概率成立。相邻网点之间的终值差在这批窗上也有同一上盖。$i_0$ 只需足以覆盖下文任何预定的内紧集。

例外费用用端点上盖。对所有非负的磨光窗，$X^\lambda$、$M_T^\lambda$ 均夹在 $\lambda=\pm1$ 的值之间，故左侧任何固定阶范数至多 $C_q(1+j)2^{7j/2}$，按端点的二点矩、Wick、条件 Jensen 及同一空间 Sobolev 即可。用 (3) 和 Cauchy，选 $D_1>D_0$，得到 (2)。

## 残差也可通过相同网格

任取 $\vartheta>0$，先固定 $D_1$ 充分大和 $J$ 使上段成立，再缩小 $\epsilon$ 使
$$
                          J\epsilon<\eta\vartheta/4 .
$$
考虑读数 $((f W_h(X^\lambda))*\phi_w)(y)$。对给定参数网点，选空间确定网格，步长 $2^{-C_1 j}$，其中 $C_1$ 为固定充分大的数。按 (5) 后的残差上盖和同样的 $q=\lceil T^{2\epsilon}\rceil$，对全部参数网点、空间网点和允许的 $i$ 并界，除概率 $O_L(2^{-Lj})$ 外，全部读数至多 $C_f A_w (h/w)^{\eta/2}$。这是因为 $\sqrt q(h/w)^{\eta/2}$ 趋零，且网点数的对数至多 $C(j+T^\epsilon)$。

空间方向插值只需粗的多项式阶上盖。第一项 $A_h F(X_h^\lambda/A_h)$ 有界，配 $\partial\phi_w$ 后至多 $C A_h/w$。对于线性项 $X^\lambda$，在固定稍大的内紧集上有
$$
        \left\|\sup_{|\lambda|\le1}
                  \|\zeta X^\lambda\|_{H^{-2}}\right\|_q
                                                          \le C_q
                                  \qquad(q<\infty),                 \tag{8}
$$
$\zeta$ 光滑紧支，所需紧集上为一。确实基点 $X^0$ 用 Fourier 系数二次加权，$\sum_{k\in\mathbb Z^3}(1+|k|^2)^{-2}<\infty$，每个系数按统一的二点与 Wick 上盖。其余差为局部测度，切后总变差由两端之差的光滑读数上盖。可在固定大环面上算这些范数。于是线性项的空间一阶导数由 (8) 乘 $C_f w^{-9/2}$ 上盖。$C_1$ 取足够大，空间插值误差在任意幂小例外外更小于所需量级。

参数网点间，非线性项用 Lipschitz 及 (7) 后的相邻终值差。线性项的窗可能有号，但绝对值有 $C_f\phi_w(y-\cdot)$ 上盖，正路径的增量仍由 (7) 控制。故同一估计对全部 $|\lambda|\le1$ 成立。例外事件上各项的固定阶范数由 (8) 和 $|F|\le1$ 给出 $2^{Cj}$ 的粗上盖，使用 (3) 吸收，得 (1)。

**范围。** (1) 的常数允许依赖相对层差 $\vartheta$，不保证只要 $j-i\to\infty$ 就一致。它对 $x$ 积分前用了空间上确界，因此适用于依赖整份驱动的终端标记位置。

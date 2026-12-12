# 任意变方向的薄谱带和长线平均

**ising-05，Lacia，候选证明。** 采用[任意方向不变态](invariant.md)、[真面梯度稿的输入](trace.md)及 07 [跨纤维虚时紧性](../../20261211-ising-c4-07-radial-comparison/massless/transfer.md)。这里不使用原子假设。

## 应力与梯度

在实际切线 $Y$ 中取物理能量 $A$、平移 $P$，$v$ 为欧氏范数一的任意时空向量，$I$ 为一段实区间。固定 $L<\infty$，
$$
             E(v,I)=\mathbf1_{A\le L}\mathbf1_{P\cdot v\in I}.
$$
任一有界片 $K$ 及光滑紧支位置权 $f$ 有
$$
 \boxed{\quad
 \lim_{h\downarrow0}\sup_{Y,v,|I|\le h}
       \big(\|\mathbf1_K D E(v,I)\|+\|L_f E(v,I)\|\big)=0 .
 \quad}                                                            \tag{1}
$$
$D$ 是真面梯度。亦可将左侧括号换成 $\|E(v,I) T_{00}(f,0) E(v,I)\|$。

反设，取违反的 $Y_j,v_j,I_j,w_j$，$w_j$ 为薄带内单位向量。抽取 $Y_j\to Y_*$，$v_j\to v_*$，区间中心趋于 $p_*$，最后一项由谱锥和共同物理能带有界。任一自由超滤下 $w=[w_j]$ 满足 $U(sv_*)w=e^{isp_*}w$，因带宽及方向差趋零。由[不变态 (1)](invariant.md)此向量诱导目标真空态。按[真面梯度稿 (2)](trace.md#固定支撑)及其以下的同一证明，固定面应力的二次读数趋零，两个梯度范数也趋零。复窗应力分实虚两部分或极化即可。矛盾。

## 局域有界算子

令 $P_L=\mathbf1_{A\le L}$。$C$ 可取任意一个固定有界圆盘中的局域元，$\|C\|\le1$，用 $C^\circ=C-\langle\Omega,C\Omega\rangle 1$。有
$$
   \lim_{h\downarrow0}\sup_{Y,v,|I|\le h,C}
             \|E(v,I) C^\circ E(v,I)\|=0 .                        \tag{2}
$$
先在一个支于 $[-\eta,\eta]$ 的固定光滑时间概率窗内卷积，代价在共同能带夹取下至多 $2L\eta$。卷积后的列与伴随均保持能量紧性，属于 [07 局域列](../../20261211-ising-c4-07-radial-comparison/massless/local.md)的生成类。故可在 (1) 的反设论证中使用。最后送 $\eta\downarrow0$。

固定 $p\in L^1(\mathbb R)$，有一致的算子范数小量
$$
       \lim_{R\to\infty}\sup_{Y,v,C}
       \left\|P_L\int p(s)U(Rsv)C^\circ U(-Rsv)\,ds\ P_L\right\|=0 .
                                                                    \tag{3}
$$
先以一次范数将 $p$ 换成 Fourier 支撑在 $[-N,N]$ 的 Schwartz 函数。如此所得算子对 $P\cdot v$ 的谱差至多 $N/R$，将谱切成宽 $2N/R$ 的半开段，仅余三条块对角。每个块都被压缩在宽 $4N/R$ 的一段内，故块范数被 (2) 的上盖乘 $\|p\|_1$ 控制。每一条块对角的范数取块上确界即够。先令 $R\to\infty$ 再去 $p$ 的逼近，即得 (3)。沿线段的一般 Cesàro 平均是指标窗的情形。(3) 对 $T_{00}(f,0)$、$L_f$ 或 $D^*\mathbf1_K D$ 也适用，因为三者夹取到 $P_L$ 的范数有一致上界，且 (1) 给所需的窄带结论。

这里给的是未指定速度的严格小量。即使对正算子，也不能把 $R^{-1}$ 归一的长线平均直接换为整条直线的积分。

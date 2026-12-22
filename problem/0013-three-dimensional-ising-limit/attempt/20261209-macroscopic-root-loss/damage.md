# 普通长根实际删掉多少方差

在[伸缩指数条件 (4)](profile.md)或[局部幂段条件 (11)](history.md)下，记 $D_C=Q_C/V_R$，$w_t=J_t/B_t$，$E=\{\rho_x\ge\lceil\epsilon R\rceil\}$，$0<\epsilon\le c_0$ 固定。在**普通双无源律**中，对每个 $x\in Q_R$ 有

$$
 \begin{aligned}
 E_{00}D_C^2&\asymp h_R w_R^2,\\
 E_{00}[D_C\mid E]&\asymp_\epsilon w_R,\qquad
 P_{00}\{c_\epsilon w_R\le D_C\le C_\epsilon w_R\mid E\}
       \ge c_\epsilon .                                               \tag{14}
 \end{aligned}
$$

在 (4) 下 $w_R\asymp 1/(\log R)^{1-\gamma}$。普通长根以固定条件概率实际删掉这个量级的整盒方差。由原准则的 $d\nu_{x,R}/dP_{00}=D_C V_R/F_x^2$，还可在原宏观到达样本中以固定条件概率保留上述双侧损失。固定对数幂子类已有大根的远窗删损下界，及普通长根的同阶条件均值。(14) 控制全部普通根的平方损，并覆盖伸缩指数和允许旧峰的两类历史。[普通长根的发生率和条件磁损](https://github.com/TheorySwampland/ising-model-cache/blob/d031c0e2489d7ab453faaa6696b612cb7ff4e1b5/research/critical-3d-ising-yang-mills-transfer/work/critical-vacuum-root-radius.md) · [固定对数幂的远窗删损 (2)–(4)](https://github.com/TheorySwampland/ising-model-cache/blob/f2ad6bc3c4da78e52912d03c46b9c3ae177b2025/research/critical-3d-ising-yang-mills-transfer/work/magnetic-projection-saturation.md)

## 同一份报告的二阶矩

平移锚到原点。在普通真空图中，距锚 $t$ 的固定倍扩环的站数记为 $M$。对该环内任一 $y$，有 $E[M^2\mid y\in C_0]\le C u_t^2$。用真空四标单圈在 $0,y$ 处剪成两链，含 $k$ 个自由标的一链有一条长度至少 $|y|/(k+1)$ 的腿。以 $C G(0,y)$ 支付该腿，其余每个站付一次 $C u_t$ 的行和，最后除去同簇率 $G(0,y)^2$。同理 $E[M\mid y\in C_0]\le C u_t$，或直接用 Cauchy–Schwarz。[单圈及重标](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/vacuum-multiple-disk.md)

在 (4) 的[低势站计数 (8)–(9)](profile.md)中，$S_{t,k}\le M$。以一站为标，把 $S_{t,k}^2$ 上盖为 $\sum_y\mathbf1_{\{y\in C_0,\,y\ {\rm 低}\}}M$，给定 $y\in C_0$ 后用上面的二矩，再在端距环用 (8) 作 Cauchy–Schwarz。这给

$$
 \|S_{t,k}\|_2\le C (J_tu_t)^{1/2} n^{-k/8},\qquad n=\lfloor m_t\rfloor .
$$

按 (9) 求各首次达标层的 $L^2$ 范数。仍可取一层 $p=8$ 块和充分大的固定层数系数 $D$。前系数 $e^{Ci}$ 被 $n^{-p(i-1)/8}$ 吸收，全低末项以同一方法支付。由 $J_t=h_tu_t$，得到

$$
 \left\|\sum_{y\in K:\,t\le|y|_\infty<2t} e_K(y)\right\|_2
       \le C h_t^{-1/2}w_t .
$$

在 (11) 下，正常站的总荷上盖为 $C M/B_t$，而 $\|M\|_2\le C(J_tu_t)^{1/2}$。对低势例外，把上段的 $n^{-k/8}$ 换成任意逆对数幂，以给定 $y$ 的低势尾及同一 Cauchy–Schwarz 得到，因而也有此式。对 $K=C_0\cap Q_T$，把二幂环相加。$h_t^{-1/2}$ 的空间幂为 $3/4$，$w_t$ 的倍径比至多任意小空间幂乘常数，故

$$
          \|\operatorname{cap}_*(C_0\cap Q_T)\|_2
                     \le C h_T^{-1/2} w_T .                          \tag{15}
$$

锚点的单项以常数支付。此处 $K$ 一直是所测的集合，环上的 $e_K$ 是同一个 $K$ 的平衡荷。

为在外部所有尺度求二矩，保留原投影开方的形式。置 $T_j=L_0 2^jR$，则

$$
 \sqrt{D_C}\le C\sqrt{h_R}\sum_{j\ge0}
     \frac{h_{T_j}}{h_R}\sqrt{1+u_{T_j}/u_R}\,
           \sqrt{\operatorname{cap}_*(C_0\cap Q_{T_j})}.
$$

取 $L^4(P_{00})$ 范数并用 (15)。第 $j$ 项除以 $h_R^{1/4}\sqrt{w_R}$ 后至多为 $C_\delta 2^{(-3/8+\delta)j}$，$\delta>0$ 可任意取小。这来自 $h_T/h_R$ 的 $-3/2$ 次幂、$\sqrt{u_T/u_R}$ 的 $3/4$ 次幂以及容量平方根范数中的 $h_T^{-1/4}$。几何求和得 $E_{00}D_C^2\le C h_R w_R^2$。[开方投影系数](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/localized-magnetic-root-projection.md)

最后 $P_{00}(E)\asymp_\epsilon h_R$，由原判据的六面上界及一张宏观壳的普通两访下界得到，两个包络均保证宏观腿可比。由 (12) 与 $F_x^2/V_R\asymp h_R$ 有 $E_{00}[D_C\mathbf1_E]\asymp h_R w_R$。故条件均值 $\asymp w_R$，条件二矩 $\lesssim w_R^2$。Jensen 给 (14) 第一行的下界，Paley–Zygmund 和 Markov 给第二行的区间概率。改回原损失律时区间内每条报告至少带 $c_\epsilon w_R$ 的损失，除以条件均值即可。

原四阶恒等式中的平方损失项也由此确定了量级。若 $\mathcal A=\sum_{x\in Q_R} E_{00} Q_{C_x}^2/F_x$，原稿一般给 $d_R^2/8\le\mathcal A/V_R^2\le2d_R/3$。由 (14) 以及 $F_x\asymp u_R$、$|Q_R|h_R\asymp u_R$ 得 $\mathcal A/V_R^2\asymp w_R^2\asymp d_R^2$。两个条件分支上，平方损项均处于原区间的下端量级。[单步真实删簇的原区间 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/vacuum-erasure-magnetic-time.md)

# 极窄谱窗中任意矩阵的阶数分布

**结论**　对 [#63](../../problem.md) 的四次模型，允许附加任意确定自伴背景。在下述窄窗中，所有像落在窗内的矩阵，不论秩和系数怎样依赖样本，其全 Clifford 阶数分布都集中在 $N/2$ 附近。若窗宽为 $N^{-3/2}e^{-\delta N}$，则中心化阶数的四阶矩至多 $C_\delta N^2$。结论允许指数秩，可对能量位置取上确界。证明用[预解算符](resolvent.md)的乘积不等式及[矩阵方向](matrix.md)的 Fourier 权方法，选择自旋器作为辅助空间。

## 陈述

设 $H=B+\sum_I x_I\Gamma_I/\sqrt M$，其中 $B$ 确定自伴，$x_I$ 为独立实标准高斯，$M=\binom N4$。$P_J=\mathbf1_J(H)$。使用全空间；若只取正宇称块，保留的矩阵再补到全空间，在其余输出分量取零。全空间矩阵记作

$$
 X=\sum_{S\subset[N]} x_S^{(X)}\Gamma_S,\qquad
 \|X\|_2^2=\tau_0 X^\ast X=\sum_S |x_S^{(X)}|^2 .
$$

对任意固定 $b>0$，存在 $C_b$ 使以至少 $1-e^{-bN}$ 的概率，全部 $1\le L\le N$、全部 $|J|\le N^{-3/2}e^{-L}$ 及所有 $X=P_J X$ 同时满足

$$
 \boxed{\quad
 \sum_S (N-2|S|)^4 |x_S^{(X)}|^2
 \le C_b\,\frac{N^3}{L}\,\|X\|_2^2 .
 \quad}
 \tag{1}
$$

取伴随可将条件换为 $X=XP_J$。例如当 $L=\delta N$ 时，任意这样的非零矩阵的阶数在 $|s-N/2|\ge u\sqrt N$ 处的平方质量比例不超过 $C_{b,\delta}/u^4$。正宇称补零的偶次情形，(1) 还可直接以正宇称的低于 $N/2$ 的代表阶来写，因为两种互补标号的四次权相同。

同一结论有加权形式。给定实矩阵 $F\in\mathbb R^{N\times N}$，在全自旋矩阵的 Hilbert 空间上写

$$
 K(F)X=\sum_{i,j}F_{ij}\gamma_i X\gamma_j .
$$

对预先指定的任意 $O(N)$ 维实系数子空间，除去上述概率的坏事件，对该子空间中所有 $F$，有

$$
 \boxed{\quad
 \|K(F)^2 X\|_2^2
       \le C_b\,\frac NL\,\|F\|_{\rm F}^4\,\|X\|_2^2 .
 \quad}
 \tag{2}
$$

$\|\cdot\|_{\rm F}$ 是未归一化 Frobenius 范数，常数可依赖子空间维数的线性上界。取对角子空间时，这也控制任一预选坐标系中任意子集的占据阶数。因 $K(I)$ 在阶 $s$ 上的乘数为 $(-1)^s(N-2s)$，(2) 蕴含 (1)。

## 矩阵方向的乘积估计

为核对辅助空间维数和权重，把所用证明写出。给定一组确定的自伴算符 $D_I$ 作用在辅助 Hilbert 空间 $\mathcal V$，$\dim\mathcal V\le e^{c_0N}$。在 $\mathcal S\otimes\mathcal V$ 上令

$$
 Z=\sum_I V_I\otimes D_I,\qquad V_I=\Gamma_I/\sqrt M,
 \qquad w(p)=\left\|\sum_I p_I D_I\right\|.
$$

$v$ 在下式中为物理空间单位向量。先假定

$$
 \sup_v w\big((\langle v,V_Iv\rangle)_I\big)\le C_0,\qquad
 \left\|\sum_I D_I^2\right\|\le C_0 M .
 \tag{3}
$$

常数独立于维数。我们证明

$$
 \sup_{|J|\le N^{-3/2} e^{-L}}
     \|(P_J\otimes I)Z(P_J\otimes I)\|
 \le C_b N/L .
 \tag{4}
$$

取 Fourier 权为 $e^{a w(p)}$，用 $\|\cdot\|_a$ 记加权的 $L^2$ 范数，包含辅助因子。按 [resolvent.md (2)](resolvent.md) 的连续性方程，以此权的平方代替欧氏指数权，有

$$
 \|e^{it(H-E)}f\|_a\le e^{C_0 a|t|}\|f\|_a .
$$

确实，点态概率流除以密度给出 $V_I$ 在一个物理混态中的各期望，故其 $w$ 至多为 $C_0$，这里用到半范数凸性。$w$ 的方向导数绝对值至多为方向向量的 $w$，截断并卷积仍可用同一上界。积分 Laplace 表示得到 $R_t=(I-it(H-E))^{-1}$ 在该权下范数至多二，只要 $a C_0 t\le1/2$，伴随也同样。下文 $R_t$ 均在辅助因子上补恒等。

令 $\partial_D=\sum_I D_I\partial_{x_I}$ 仅对辅助因子作用，$S_t=R_t Z R_t$。$\partial_D$ 的 Fourier 乘子范数恰为 $w(p)$，故

$$
 it S_t f=\partial_D(R_t f)-R_t\partial_D f,\qquad
 \|S_t f\|_{a'}+\|S_t^\ast f\|_{a'}
 \le\frac{8}{t(a-a')}\|f\|_a,\quad 0\le a'<a.
$$

于是 $Y_t=S_t^\ast S_t$ 满足 [resolvent.md (5)](resolvent.md)。并且 $R_T^\ast R_T\preceq R_t^\ast R_t$ 在 $T\ge t$ 时仍成立，
$Y_T\preceq (R_t^{-1}R_T)^\ast Y_t(R_t^{-1}R_T)$，故同篇的 (6)–(8) 完全适用。

取 $k=N$，$t_j=N^{3/2}e^{jL/N}$，$a_j=(8C_0t_j)^{-1}$，可设 $C_0\ge1$。对初始 Fourier 高斯 $p$（独立方差 $1/4$），由 (3) 与高斯矩阵列矩估计，$\mathbb E w(p)\le C\sqrt{NM}$；其 Lipschitz 常数至多为 $C\sqrt M$，由 Cauchy–Schwarz 即得。因此

$$
 \mathbb E e^{2a_0 w(p)}
    \le\exp\big(C a_0\sqrt{NM}+C a_0^2 M\big)\le e^{C'N}.
$$

与总矩阵维数相乘仍为 $e^{O(N)}$。代入同篇的 (10)，得到对每个中心
$\mathbb E\|Y_{t_N}\|^{2N}\le e^{C'N}(C N^2/L^2)^{2N}$。
按背景本征值盖网、对整数 $L$ 取并集并放大常数，得到
$\|R_{t_N} Z R_{t_N}\|\le C_b N/L$。窗的投影落在 $R_{t_N}^{-1}$ 有常数界的子空间内，左右压缩后即是 (4)。这里用同篇最后的网格转移，总中心数为 $e^{O(N)}$，矩阵高斯列与背景截断的常数可依赖 $b,c_0,C_0$。

## 自旋器辅助空间

取 $\mathcal V=\overline{\mathcal S}$，用向量化将右乘 $\gamma_j$ 记成辅助因子上的 $\overline{\gamma_j}$。先给定 $\|F\|_{\rm F}=1$，用两个实正交基作奇异值分解，将 $K(F)$ 写为

$$
 K(F)=\sum_i r_i U_i,\qquad U_i=L_{\eta_i} R_{\xi_i},
 \qquad r_i\ge0,\qquad \sum_i r_i^2=1 .
$$

$\eta_i,\xi_i$ 是相应两套 Majorana，$U_i$ 为对易的自伴对合。由于四次高斯系综在任意基中仍是独立标准高斯，(3)–(4) 可用在 $\eta$ 基中。即使所选自旋块固定，也可先在全空间中写该基变换的系数，不要求实际共轭保持所选块。取

$$
 D_I=\sqrt M\, r_I\overline{\Gamma_I(\xi)},\qquad
 r_I=\prod_{i\in I} r_i .
$$

则 $Z=\sum_{|I|=4}r_I\prod_{i\in I}U_i$，因为反转四个不同指标时符号为正。由 $\sum r_I^2\le1/4!$ 得到 (3) 的第二式。第一式来自任意两份态的加权 Clifford 估计。设 $a_I$ 为物理态在 $\Gamma_I(\eta)$ 上的期望，$b_I$ 为辅助态的相应期望。由 [purity.md (23)](purity.md) 和 Cauchy–Schwarz，

$$
 \left|\sum_{|I|=4} r_I a_I b_I\right|
 \le \left(\sum_{|I|=4} r_I a_I^2\right)^{1/2}
      \left(\sum_{|I|=4} r_I b_I^2\right)^{1/2}
 \le\prod_i(1+r_i^2)^{1/2}\le e^{1/2}.
$$

因此 (4) 控制了 $Z$。在这些对合的联合谱中，写 $p_k=\sum_i (r_i u_i)^k$，$u_i\in\{\pm1\}$。则 $p_2=1$，$|p_3|,p_4\le1$。Newton 恒等式给出

$$
 24 Z=p_1^4-6p_1^2+3+8p_1p_3-6p_4
       \ge \tfrac12 p_1^4-C .
$$

按算符序压缩，再用 (4)，得到 (2) 对固定 $F$ 成立。为同时处理所给系数子空间，在其单位球上取固定小半径网。对每个固定投影，$(P_J\otimes I)K(F)^4(P_J\otimes I)$ 是 $F$ 的四次齐次算符值多项式。极化恒等式使对应对称四线性式在四个单位球的范数至多为该多项式单位球最大值的 $4^4/4!$ 倍。故网距取小常数即可吸收误差，网有 $e^{O(N)}$ 点。这完成证明。

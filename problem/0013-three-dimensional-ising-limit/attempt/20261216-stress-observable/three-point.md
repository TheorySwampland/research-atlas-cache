# 从原格至多六自旋的期望确定应力三点

采用 [共同单位](ATTEMPT.md#共同单位)。物理目标是测出分离 $\langle TTT\rangle$ 的两个结构系数。[旧稿](../20261215-stress-under-e/three-point.md) 已给出两种轴向测量及其比值。本页用磁点对给出的**带符号定标**，直接求出两个系数。最终公式不含 $C_T$、$\ell_D$、$\ell_F$，也不必先知道三点函数非零。

## 读数

按 [Chang 等，式 (2.4)–(2.8)](https://arxiv.org/pdf/2411.15300#page=8) 的约定，写

$$
\langle TTT\rangle=n_B\langle TTT\rangle_B+n_F\langle TTT\rangle_F .
$$

两个基底分别来自一枚自由实标量和一枚自由 Majorana 费米子，均按单位平移荷归一。$n_B,n_F$ 是张量结构系数。下面只讨论三点互异的核。记

$$
\begin{aligned}
J&=P_1-P_2,& D&=P_3-\tfrac{1}{2}(P_1+P_2),\\
q_n&=\mathbb{E}[s_0s_{ne_1}],&
\Delta_n&=\frac{\log(q_n/q_{2n})}{2\log 2},\\
M_n&=\mathbb{E}[J(0)s_{ne_1}s_{-ne_1}],&
A_n&=\mathbb{E}[J(0)J(ne_3)],\\
X_n&=\mathbb{E}[D(-ne_3)D(0)D(ne_3)],&
Y_n&=\mathbb{E}[J(-ne_3)D(0)J(ne_3)] .
\end{aligned}
$$

**命题。** 对同一原格态，以下右端从充分大整数 $n$ 起有定义，且

$$
\boxed{\displaystyle
\begin{pmatrix}n_B\\ n_F\end{pmatrix}
=\frac{2048}{15}\lim_{n\to\infty}
\left(\frac{\Delta_n q_{2n}}{M_n}\right)^{\!3}
\begin{pmatrix}
16X_n-60Y_n\\
75Y_n-14X_n
\end{pmatrix}.}
\tag{1}
$$

只用两种最近邻键差和原格磁点。$A_n$ 只供下文独立校验。这个结果把物理数据化为原格极限，没有给出两个实数的闭式值或有限格距的误差。

## 推导

令 $S=4\pi$，$W=\operatorname{diag}(1,-1,0)$，$N=\operatorname{diag}(-1/2,-1/2,1)$。因 $W:B=-J/\ell_D$、$N:B=-D/\ell_D$，取格距 $a=1/n$ 的 [联合分离极限][separated]，得到

$$
\frac{n^9}{\ell_D^3}
\begin{pmatrix} X_n\\ Y_n\end{pmatrix}
\longrightarrow -
\begin{pmatrix}
\langle T_N(-e_3)T_N(0)T_N(e_3)\rangle\\
\langle T_W(-e_3)T_N(0)T_W(e_3)\rangle
\end{pmatrix}
=\frac{1}{256 S^3}
\begin{pmatrix}675&540\\126&144\end{pmatrix}
\begin{pmatrix}n_B\\ n_F\end{pmatrix}.
\tag{2}
$$

[张量计算](structure.md) 给出两个极化足以确定全部三点的理由和右端矩阵。这里三个负号的乘积为负，三段距离的乘积为 $2$。

令 $g_n=3\Delta_n q_{2n}/(\pi M_n)$。[二点测量的证明][calibration] 中 `eq:raw-M` 已给出

$$
\Delta_n\to\Delta>0,\qquad
\frac{n^3 M_n}{\ell_D q_{2n}}\longrightarrow\frac{3\Delta}{\pi},
\qquad
\frac{n^6 A_n}{\ell_D^2}\longrightarrow 2C_T .
\tag{3}
$$

特别地 $g_n\ell_D/n^3\to1$，所以 (2) 的 $n^9/\ell_D^3$ 可以换成 $g_n^3$。矩阵满足

$$
\begin{pmatrix}16&-60\\-14&75\end{pmatrix}
\begin{pmatrix}675&540\\126&144\end{pmatrix}
=3240\,\mathbf{1}.
$$

由 $256(4\pi)^3(3/\pi)^3/3240=2048/15$ 即得 (1)。若 $C_T$ 已知，(3) 也允许用 $(2C_T/A_n)^{3/2}$ 代替 (2) 左端的比例因子。这个写法使用 $\ell_D>0$ 的符号约定。

## 与原比值的关系

取 $U_n=2X_n+15Y_n$。[应力自身的伸缩荷](charge.md) 和 [球面积分](structure.md#伸缩荷的校验) 另给

$$
n_B+n_F=\frac{C_T}{C_T^{\mathrm{free}}}>0,
\qquad C_T^{\mathrm{free}}=\frac{3}{2S^2}.
\tag{4}
$$

因此 (2) 给出 $U_n$ 最终严格为正。将 (1) 中两分量相加，再取第二分量与和的比值，得

$$
\lim_{n\to\infty}\frac{75Y_n-14X_n}{2X_n+15Y_n}
=\frac{n_F}{n_B+n_F}.
$$

同时由 (2)–(4) 恢复原稿的独立检验

$$
\frac{6075}{1024}\lim_{n\to\infty}\frac{A_n^3}{U_n^2}
=n_B+n_F.
$$

故若只求两个系数，(1) 可以先于 (4) 使用。若还要证明旧读数的分母最终非零，(4) 给出了物理理由。

[separated]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L208
[calibration]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L1465

# 只用剪切的自关联定标

[主测量](ATTEMPT.md#共同结论) 通过两枚磁点固定剪切的符号和大小。这里从三应力的伸缩荷出发，给出不测 $q_n,q_{2n},M_n$ 也能取得 $C_T,n_B,n_F$ 的另一组公式。再放回一对磁点，可独立核对磁维数。

## 三个剪切读数

取原格期望 $A_n,X_n,Y_n$，并记

$$
U_n=2X_n+15Y_n,\quad V_{B,n}=16X_n-60Y_n,\quad V_{F,n}=75Y_n-14X_n .
$$

**推论。** $U_n$ 最终严格为正。取 $S=4\pi$，有

$$
\boxed{\displaystyle
\lim_{n\to\infty}\frac{6075}{1024}\frac{A_n^3}{U_n^2}
\begin{pmatrix}
1\\ V_{B,n}/U_n\\ V_{F,n}/U_n
\end{pmatrix}
=\begin{pmatrix}
C_T/C_T^{\mathrm{free}}\\ n_B\\ n_F
\end{pmatrix}.}
\tag{1}
$$

[旧三点稿](../20261215-stress-under-e/three-point.md#系数核算) 已给出总系数和费米子份额的两个比值。此处把它们合在同一个实验中，所需的伸缩荷来自 [逐槽共形作用](../20261216-stress-observable/charge.md#围住一枚应力)。

**证明。** 仅为推导记 $h_n=n^3/\ell_D$，$N=n_B+n_F$。由 [两种共线极化](../20261216-stress-observable/three-point.md#推导) 和 [二点](measurement.md#应力二点系数)，

$$
h_n^3 U_n\longrightarrow\frac{3240}{256 S^3}N,\qquad
h_n^3 V_{i,n}\longrightarrow\frac{3240}{256 S^3}n_i
\quad(i=B,F),\qquad h_n^2 A_n\longrightarrow2 C_T .
$$

[伸缩荷给出](../20261216-stress-observable/structure.md#伸缩荷的校验) $N=2S^2 C_T/3>0$。故 $U_n$ 最终严格为正，$V_{i,n}/U_n\to n_i/N$。两种读数的阶数相差一，正好可以测量剪切的换算因子，

$$
\frac{h_n U_n}{A_n}\longrightarrow\frac{135}{32S},
\qquad
\widetilde{g}_n=\frac{135}{128\pi}\frac{A_n}{U_n},
\qquad
\frac{\widetilde{g}_n}{h_n}\longrightarrow1 .
\tag{2}
$$

将 $\widetilde{g}_n$ 用在 $\widetilde{g}_n^2 A_n/(2C_T^{\mathrm{free}})$，得到 (1)。

## 两种磁维数测量

在上述读数外只需再测 $M_n,q_{2n}$。由 (2) 和 [磁三点定标](measurement.md#应力二点系数)，

$$
\boxed{\displaystyle
\Delta_\sigma
=\lim_{n\to\infty}\frac{\pi}{3}\frac{\widetilde{g}_n M_n}{q_{2n}}
=\frac{45}{128}\lim_{n\to\infty}\frac{A_n M_n}{U_n q_{2n}} .}
\tag{3}
$$

这个式子只用一个磁点间距，不含对数。它可与 [二自旋公式](measurement.md#磁场标度维数) 交叉核对。两条公式的证明依赖不同。二自旋公式只需磁极限，(3) 还使用了三应力的伸缩荷。没有关于两种测量在有限样本下谁更精确的结论。

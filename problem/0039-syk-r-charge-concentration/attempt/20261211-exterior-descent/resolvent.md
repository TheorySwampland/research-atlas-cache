# 奇维端点的指数上界

本次证明。关键是保留高斯分部积分中矩阵元复用产生的线性算子。估计只用有限维矩阵，不取任何谱的极限。该结果取代 [矩估计](moment.md) 在下述范围的上界。

## 定理

设 $p,q\ge1$，$n=2p+q$，$M=\binom np$，$D=\binom{p+q}p$，$B=\binom{2p}p$。以 $k$ 记一般 $C\in\Lambda^q\mathbb C^n$ 的乘法 $\Lambda^p\to\Lambda^{p+q}$ 的核维数，包含所有入射边界。

对任意 $\eta>0$、整数 $0\le h\le p$，有

$$
\left(\frac{k}{\eta M}\right)^2
\le 1+\left(\frac p{p+q}\right)^{h+1}\eta^{-2}
+\frac{B}{D}\eta^{-4}
\sum_{j=0}^h\binom pj\binom{p+q}j\frac{\sqrt{\binom{p+q-j}q}}{D}.
\tag{1}
$$

特别地，若 $q\ge1000$ 且 $q\le p\le1.001q$，则

$$
\boxed{k\le 2M e^{-q/100}.}
\tag{2}
$$

## 精确平均恒等式

固定体积，以 $\Lambda^p$ 的标准基标记矩阵两端。对每个 $q$ 元子集 $A$，$L_A$ 是 $(u,v)\mapsto\operatorname{top}(u e_A v)$ 的实矩阵。于是 $L_A^\mathsf T=(-1)^p L_A$。它只在 $I,J,A$ 互不相交并覆盖全部指标时有非零元，取值 $\pm1$。各矩阵两两支撑不交，各有 $B$ 个非零元，且

$$
\sum_A L_A^*L_A=\sum_A L_A L_A^*=D I_M .
$$

令 $g_A=(x_A+i y_A)/\sqrt2$，其中 $x_A,y_A$ 是独立的标准实高斯变量。定义

$$
X=D^{-1/2}\sum_A g_A L_A,\qquad
R=(X^*X+\eta^2 I_M)^{-1},\qquad F=\eta R,
\qquad \tau=M^{-1}\operatorname{tr},\quad m=\mathbb E\tau(F).
$$

几乎必然 $\dim\ker X=k$，故 $k/M\le\eta m$。对角酉变换的外幂及指标置换保持系数分布，$F$ 按相应的酉共轭变换。不同基向量的对角特征标不同，指标置换又传递，故 $\mathbb E F=m I_M$。

在矩阵空间上定义复线性算子

$$
T(Y)=D^{-1}\sum_A L_A^*Y^\mathsf T L_A.
$$

注意这里取转置。由 $X^\mathsf T=(-1)^pX$ 有 $(XX^*+\eta^2 I_M)^{-1}=R^\mathsf T$。复高斯分部积分 $\mathbb E[\bar g_A f]=\mathbb E[\partial_{g_A} f]$ 作用于 $XR$ 时，$X^*$ 在该偏导下为常量，得到

$$
\partial_{g_A}(XR)
=D^{-1/2}(I_M-XRX^*)L_A R
=D^{-1/2} F^\mathsf T L_A F.
$$

因此

$$
1-\eta m=\mathbb E\tau(X^*XR)=\mathbb E\tau(F T(F))
=m^2+\mathbb E\tau(Y^* T(Y)),\qquad Y=F-m I_M.
\tag{3}
$$

最后一步用了 $Y^*=Y$、$\mathbb E Y=0$ 和 $T(I_M)=I_M$。所有导数在固定 $\eta>0$ 下可积。

## 协方差估计

矩阵空间采用未归一化的 Hilbert–Schmidt 内积。将 $Y$ 看成这个复 Hilbert 空间里的随机向量，其协方差算子 $\Sigma=\mathbb E|Y\rangle\langle Y|$ 满足

$$
\operatorname{tr}\Sigma\le M\eta^{-2},\qquad
\|\Sigma\|_{\rm op}\le (B/D)\eta^{-4}.
\tag{4}
$$

第一式来自 $\|F\|_{\rm op}\le1/\eta$。第二式可用高斯 Poincaré 不等式。具体地，$F$ 是 Hermitian 矩阵

$$
\mathcal X=\begin{pmatrix}0&X^*\\X&0\end{pmatrix}
$$

的预解式 $(\mathcal X-i\eta I)^{-1}$ 的左上角块除以 $i$。预解式的导数在 Hilbert–Schmidt 范数上至多放大 $\eta^{-2}$ 倍。由支撑不交及复高斯的 $\sqrt2$ 归一化，

$$
\|d\mathcal X\|_{\rm HS}^2=2\|dX\|_{\rm HS}^2
=(B/D)\sum_A(dx_A^2+dy_A^2).
$$

对任意 Hermitian 测试矩阵 $H$，实函数 $\operatorname{tr}(HF)$ 的梯度范数至多为 $\|H\|_{\rm HS}\sqrt{B/D}\,\eta^{-2}$。对一般复测试矩阵写成两个 Hermitian 矩阵的实虚组合，复方差为两者实方差之和，平方范数同样相加。这给出 (4)。

为使常数可核，实高斯 Poincaré 的这一步也可直接由插值证明。设 $G,G'$ 独立标准高斯向量，$G_t=tG+\sqrt{1-t^2}G'$。对 $\mathbb E f(G)f(G_t)$ 求导并分别对 $G,G'$ 分部积分，二阶项相消，导数等于 $\mathbb E\langle\nabla f(G),\nabla f(G_t)\rangle$。将 $t$ 从零积到一，用 Cauchy–Schwarz 得 $\operatorname{Var}f\le\mathbb E\|\nabla f\|^2$。

## 按矩阵坐标的差集分块

写 $I=A_1\sqcup S,\ J=A_2\sqcup S$，其中 $A_1,A_2$ 互不相交且各有 $j$ 个元素。固定这两个有序差集，矩阵元 $(I,J)$ 张成的子空间在 $T$ 下不变。因为每项读入的坐标为

$$
\bigl([n]\setminus(J\cup A),\, [n]\setminus(I\cup A)\bigr)
=(A_1\sqcup S', A_2\sqcup S'),
$$

其中 $A$ 避开 $I\cup J$，$S'$ 在 $[n]\setminus(A_1\cup A_2\cup S)$ 内遍历所有 $p-j$ 元子集。该块的阶数为 $M_j=\binom{n-2j}{p-j}$。每行每列恰有 $D_j=\binom{p+q-j}q$ 个非零元，绝对值均为 $1/D$。块算子范数至多 $D_j/D\le(p/(p+q))^j$，核范数由秩和平方和估计至多为 $M_j\sqrt{D_j}/D$。这些界允许任意实际外积符号。

用 $T_{\le h}$ 和 $T_{>h}$ 记对应的块直和。全部 $j$ 块的阶数之和是 $M\binom pj\binom{p+q}j$，这是按 $I$ 再按 $J$ 计数。因此

$$
\begin{aligned}
|\mathbb E\tau(Y^*T(Y))|
&=M^{-1}|\operatorname{tr}(T\Sigma)|\\
&\le M^{-1}\bigl(\|T_{>h}\|_{\rm op}\operatorname{tr}\Sigma
+\|T_{\le h}\|_1\|\Sigma\|_{\rm op}\bigr).
\end{aligned}
$$

将 (4) 和各块的界代入 (3)，再用 $m\ge k/(\eta M)$ 即为 (1)。

## 数值常数的解析界

取 $h=\lfloor q/25\rfloor$、$\eta=e^{-q/100}$。有 $p/(p+q)<0.51$，故 (1) 的第二项小于 $e^{(-0.67/25+0.02)q}<1$。写 $s=p-q$，则

$$
B/D=\prod_{a=1}^s\frac{p+q+a}{q+a}\le 3^s,
\qquad
D\ge\binom{2q}q\ge4^q/(2q+1).
$$

对 $1\le j\le q/25$，以 $\binom uj\le(eu/j)^j$ 和 $(eu/z)^z$ 在 $0<z\le u$ 上递增得

$$
\binom pj\binom{p+q}j
\le (25^2 e^2\cdot1.001\cdot2.001)^{q/25}
< e^{0.37q}.
$$

$j=0$ 也满足该界。因 $\sqrt{D_j}/D\le1/\sqrt D$，(1) 的第三项至多为

$$
(q+1)\sqrt{2q+1}\exp\!\left[(0.001\log3+0.04+0.37-\log2)q\right]<1
$$

对 $q\ge1000$ 成立。于是 $k/(\eta M)<\sqrt3<2$，得到 (2)。

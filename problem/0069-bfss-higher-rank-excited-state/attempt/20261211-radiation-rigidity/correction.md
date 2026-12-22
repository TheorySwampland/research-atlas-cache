# 五阶子动量项的勘误与同能消去

[入口](ATTEMPT.md) · 2026-12-11 · atlas-69

## 判决

旧单元 [第 96 批子动量公式 (8)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-fifth-order-child-metric.md) 的三项只计算了直接逆度量、冻结二玻色子返回和冻结粒子空穴返回。紧接公式的完备性论据有一处错误。共同势能的交换子降低动量次数后，共同动能的交换子又可把它升回来。在同一正 Gram 约定下，原表还须计入

$$
-\frac{1}{4m^5}\operatorname{Op}^{\mathrm W}
\bigl(p^{\mathsf T}(\nabla^2 U)p\bigr).
\tag{1}
$$

这里 $m=\sqrt{3/2}|C|$，$C$ 是 $2+1$ 的质量归一化九维中心坐标，$B\in\mathbb R^{27}$ 为子坐标，$p=-i\partial_B$，$T=p^2/2$，$U=\sum_{i<j}|B_i\times B_j|^2$，$V$ 是子 Yukawa 线性乘子，$H_2=T+U+V$。式 (1) 是子 Cartesian 变量的 Weyl 有序式，完整保留中心 Clifford 载体。

[第 101 批正规形 (10)–(11)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-fifth-order-normal-form.md) 所留的 $m^{-5}\mathcal M$，与 (1) **之和恰为交换子**。所以即使旧稿的其余系数都正确，原来的 $\mathcal M$ 也不能单独作为第五阶真实同能有效相互作用。在本次重建之前，不采用旧稿基于非零五阶压缩的物理源估计。这个更正不涉及作为抽象乘法算子的 $\mathcal M$ 自身能否严格正压缩。

## 正 Gram 二次返回

给出遗漏项的局部推导。只需在固定支撑的子 Schwartz 测试上提取有限阶系数，中心的系数导数另计一次 $m^{-1}$。在快真空与其正交补上记保留块 $L$，补块 $D_f$，从保留块到补块的耦合 $C_1$。设 $\mathscr S X=D_f X-XL$。在线性耦合处图为 $X=-\mathscr S^{-1}C_1$。这里的逆是正快能量的有限递推，不要求 $D_f-L$ 有全局谱隙。

插入单一正 Gram 归一化的列 $\binom{1}{X}(1+X^*X)^{-1/2}$ 并只取关于此耦合的二次项，得

$$
\begin{aligned}
&C_1^*X+X^*C_1+X^*D_f X-\tfrac12\{L,X^*X\}\\
&\qquad=-\tfrac12\bigl(C_1^*\mathscr S^{-1}C_1+
(\mathscr S^{-1}C_1)^*C_1\bigr).
\end{aligned}
\tag{2}
$$

这由 $\mathscr S X=-C_1$ 及其伴随相加直接得到，已含归一化折返。对真空导数耦合，在这里要用的首项为

$$
C_1=-i m^{-1}d_a p_a,\quad
d_a=m(1-I_q I_q^*)\nabla_a I_q|_{B=0},\quad
\mathscr S=m h_0+\operatorname{ad}_{T+U+V}+\cdots.
\tag{3}
$$

$h_0$ 是在标量背景下除以 $m$ 的快激发能，$I_q$ 为二次基态。重复指标求和，$a$ 走遍二十七个子坐标。暂只跟踪两次共同算子插入，故可在首项取 $h_0,d_a$。在运动快标架中 $T$ 使用平凡部分，导数落在快系数或标架上时有额外逆距离，不能在这两次插入的阶数再出现。为避免歧义，$B=0$ 只用于取快系数的零阶 Taylor 项，绝不把微分算子中的 $U(B)$ 先置零。

### 首项归一化

有

$$
h_0d_a=2d_a,\qquad d_a^*d_b=2\delta_{ab}I,
\qquad d_a^*h_0^{-3}d_b=\tfrac14\delta_{ab}I.
\tag{4}
$$

下述计算也核对了[旧稿同一递推中的式 (9)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-fifth-order-child-connection-source.md)。将中心沿第九轴。纵向子变分 $Z$ 是迹归一化的二阶无迹 Hermitian 矩阵。对角化后，两个根各有十六个实玻色坐标，频率为 $m+t z_j$，$z_j$ 是 $Z$ 的本征值。归一化实振子基态的频率导数平方范数为 $1/(8m^2)$，故纵向变分给出 $2\operatorname{Tr} Z^2/m^2$。激发在二量子层，费米占据投影不变。

横向变分的玻色频率一阶变化为零。确实，$S$ 的一阶变化为零，磁项线性部仅连纵轴与横轴，法标架在标量背景的纯旋转不改变各向同性 Gaussian。费米占据为 $\Pi_-\mathbb C^{32}$ 的外代数顶次，其中 $\Pi_\pm=(1\pm\Gamma^9)/2\otimes I_2$。占据变分的粒子空穴块为 $-\Pi_+(\Gamma^i\otimes Z)\Pi_-/(2m)$，行列式导数的正交部分平方范数为此矩阵 Hilbert–Schmidt 范数平方，即 $2\operatorname{Tr}Z^2/m^2$。粒子空穴激发能是 $2m$。不同横向的交叉迹由 $\operatorname{tr}_{16}((1-\Gamma^9)\Gamma^i\Gamma^j)/2=8\delta_{ij}$ 消失。横纵产生的快激发相互正交，得 (4)。用中心动量替换其中一端时，色迹 $\operatorname{Tr}Z=0$，故中心与子的一阶混合项也不会在此处补回 (1)。

### 被漏掉的有序词

把 (3) 的共同算子交换子迭代两次，(2) 中相应项为

$$
-\frac1{8m^5}\sum_a\{p_a,[H_2,[H_2,p_a]]\}.
\tag{5}
$$

事实上两端各贡献 $m^{-1}$，三次快逆贡献 $m^{-3}$，中间的系数是 (4)。在 (5) 中

$$
[H_2,p_a]=i(U_a+V_a),\qquad
[H_2,[H_2,p_a]]
=\tfrac12\sum_b\{p_b,U_{ab}\}+i[V,V_a],
\tag{6}
$$

其中 $U_a=\partial_a U$，$U_{ab}=\partial_a\partial_b U$，$V_a=\partial_a V$ 为常矩阵。旧稿的 [connection source (10)–(11)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-fifth-order-child-connection-source.md) 已明确计入 $i[V,V_a]$ 的项。旧稿[静态六次项](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/binary-scalar-sextic.md)指出 $[U,[U,p_a]]=0$ 亦正确。可是 $[T,[U,p_a]]$ 不为零。代入 (5) 得

$$
-\frac1{16m^5}\sum_{a,b}\{p_a,\{p_b,U_{ab}\}\}
=-\frac1{4m^5}\operatorname{Op}^{\mathrm W}\!\sum_{a,b}p_a p_b U_{ab},
$$

即 (1)。等号使用动量与任意 Weyl 算子的反交换子等于 Weyl 符号乘 $2p_a$ 的量子化。这样包含了所有常数序修正，无需另添静态常数。

只有共同 $U$ 而没有后一动能插入时，它消耗一个动量，不可能在两端均为一次导数的返回中给出 $p^2$。若把任一端提高为直接的非对角二次动量耦合，其起阶至少是 $m^{-3}p^2$，与 $m^{-1}p$ 交叉并用两次快逆至少是 $m^{-6}$。本项不属于冻结分母对 $B/m$ 求导两次的三项，也不属于纯静态真空 Taylor 展开。标量 $B^2p^2$ 类的依次 $U,T$ 插入恰在 $m^{-5}$。这指出了一个具体遗漏，未将旧稿其它类别的完备性当作已独立核实。

### 可辨认的反例

取 $B_1=e_1,B_2=e_2$ 为两条正交单位子色向量，$p=B$，余分量均零。$p$ 在规范水平方向，$\sum_i B_i\times p_i=0$。$U(B)=1$，沿该方向的二阶导数为 $12$，故 (1) 的 Weyl 符号为 $-3m^{-5}$。它在物理高频相位 $|B|^2/2$ 上已经可见，不能以 Gauss 约束删除。只用一个空间矩阵和同轴动量作检查时 $U$ 恒为零，恰好看不到此项。

## 消去

置 $F=\nabla U$，$g=-F/4$，$D_g=\frac12(g\cdot p+p\cdot g)$。在物理 Schwartz 核心上

$$
\begin{aligned}
-i[D_g,H_2]
&=\operatorname{Op}^{\mathrm W}(p^{\mathsf T}(\nabla g)p)-g\cdot\nabla(U+V)\\
&=-\tfrac14\operatorname{Op}^{\mathrm W}(p^{\mathsf T}(\nabla^2U)p)
+\underbrace{\tfrac14(|F|^2+F\cdot\nabla V)}_{\mathcal M}.
\end{aligned}
\tag{7}
$$

势交换子由一阶乘积法则给出，动能是二次符号，因此 Weyl 交换子没有三阶余项。$D_g$ 规范不变。将 (1) 加入旧稿正规形，相当于将其坐标向量场 $g_{\rm old}$ 改成 $g_{\rm old}-\nabla U/4$，并同时去掉单列的 $\mathcal M$。在任意可作该交换子配对的同能子空间 $P_\lambda$，右端压缩为零。例如对子 Schwartz 本征向量，或更一般地 $D_g\psi$ 属于 $D(H_2)$ 且等式按弱配对可延拓时成立。该结论无需假定子点谱简单。

用 $m^{-5}D_g$ 作有限阶坐标变换还会使中心动能产生六阶及更高项。对固定子 Schwartz 测试可在大子半径作平滑截断后展开，因任意阶尾界可使截断误差高于所取阶数。此处只断言五阶系数的有序恒等式。去掉五阶力后，原先据此建立的排斥、物理自能以及通道源阶数都须按更正后的算子重新核对。独立于这次系数审计的[超荷检验](ward.md)另给出基态通道的矛盾。

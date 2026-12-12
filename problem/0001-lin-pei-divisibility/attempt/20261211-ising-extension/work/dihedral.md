# 五阶二面体 Ising 代数

**结论。** 在[原题](../../../problem.md)的 $V$ 中，设有一个保持真空和权的标准 $5A$ 顶点子代数 $U$，则 $6\mid D$。这解决所有偶参数 $n$ 的此类情形。假设指定的是 [Lam–Yamada–Yamauchi，§3.5 的代数](https://arxiv.org/html/math/0503239#S3.SS5)，并未假定任意两个 Ising 对合乘积阶为五就能推出这个嵌入。以下为本次推导。

## 分支

$U$ 的中心荷为 $16/7$，含共形子代数
\[
 E=I\otimes L(25/28,0)^{\otimes2},\qquad I=L(1/2,0).
\]
由[上述文献的引理 3.11 和附录 C.2](https://arxiv.org/html/math/0503239)及 [Dong–Zheng，定理 5.2](https://arxiv.org/html/2002.11482#S5.SS1)，九个简单模的多变量特征标如下。置 $i,j\in\{1,3,5\}$，记 $(7,8)$ 极小模型的第 $(i,s)$ 个特征标为 $\phi_{i,s}$，最低权为 $h_{i,s}=((7s-8i)^2-1)/224$。三个 Ising 标签为 $0,\psi,\sigma$，相应特征标记为 $\chi_\delta$。则
\[
 F_{ij}(\tau_0,\tau_1,\tau_2)
 =\sum_{\delta}\chi_\delta(\tau_0)
   \sum_{(s,t)\in H_\delta}\phi_{i,s}(\tau_1)\phi_{j,t}(\tau_2),
\]
\[
\begin{aligned}
 H_0&=\{(1,1),(3,5),(5,3),(7,7)\},\\
 H_\psi&=\{(1,7),(3,3),(5,5),(7,1)\},\\
 H_\sigma&=\{(2,4),(4,2),(6,4),(4,6)\}.
\end{aligned}
\]

$E$ 的三个应力张量在 $V$ 内都为准初级态。一般地，若 $e\in V_2$ 是正则子代数 $A$ 的应力张量且 $A_1=0$，则 $V$ 作为弱 $A$ 模有到真空副本的 $A$ 模收缩 $\pi$。任取 $x\in V_1$，$e_2x$ 在真空线上，而 $e_2\pi(x)$ 的 $A$ 权零分量消失，所以 $e_2x=0$。斜对称给 $x_2e=0$。由 $L_V(1)x=0$、不变型和 $x_{-2}\mathbf1=L_V(-1)x$ 得 $L_V(1)e=0$。此处极小模型的正则性见 [Dong–Li–Mason，定理 3.13](https://arxiv.org/pdf/q-alg/9508018#page=11)。因此三个应力张量及其余项相互交换，参见[分支公式中对平移算子的论证](parafermion.md#branching-law)。

令 $H=L_V(0)-L_U(0)$。它与 $U$ 的模作用交换。因 $E$ 正则，各 $H$ 本征空间是有限长度的 $E$ 模。事实上可出现的联合最高权只有有限种，每一种的最高态在固定 $H$ 本征值下属于单一环境分次。故此空间作为 $U$ 模也有有限长度，而且是普通模。沿其组成列取迹，得到带互补变量 $z$ 的分解
\[
 Z(\tau_0,\tau_1,\tau_2,z)=\sum_{i,j}F_{ij}(\tau_0,\tau_1,\tau_2)B_{ij}(z),
\]
其中 $B_{ij}$ 按 $H-n+c_U/24$ 分次计组成重数，具有非负整数展开。上述最高态界也给出下截断和在上半平面乘积上的正常收敛。没有使用交换子的正则性。由 [Krauel–Miyamoto，定理 1](https://arxiv.org/pdf/1501.00124#page=4) 的真空情形和 $V$ 的全纯性，$Z$ 在四个变量同时作模变换时不变。各极小模型标签的首指数两两不同，故三个独立变量的乘积特征标线性无关。九个 $F_{ij}$ 支撑不交，也线性无关。只在最后取对角才允许有 $F_{ij}=F_{ji}$。

## 奇水平

定义
\[
 A_{i i'}=\frac2{\sqrt7}\sin(\pi ii'/7),\qquad
 B_{s s'}=\tfrac12(-1)^{(s+1)(s'+1)}\sin(\pi ss'/8).
\]
这里矩阵 $B$ 与分支函数 $B_{ij}(z)$ 分开使用。由[极小模型的模变换公式 (4.26)](https://arxiv.org/pdf/1704.05168#page=23)，选奇指标 $i,i'$ 后 $(7,8)$ 模型的 $S$ 矩阵就是 $A\otimes B$。记 $K_\delta=\sum_{(s,t)\in H_\delta}e_s\otimes e_t$。$B\otimes B$ 固定 $K_0+K_\psi$ 并互换 $K_0-K_\psi,\sqrt2K_\sigma$。确切地说，置 $v_l=e_l+e_{8-l}$，$w_l=e_l-e_{8-l}$，则
\[
 K_0+K_\psi=v_1^{\otimes2}+v_3^{\otimes2},\quad
 K_0-K_\psi=w_1^{\otimes2}-w_3^{\otimes2}.
\]
$B$ 在 $v_1,v_3$ 上是正交矩阵，且 $Bw_1=v_2/\sqrt2+e_4$，$Bw_3=v_2/\sqrt2-e_4$。代入即得。因 Ising $S$ 矩阵在归一化后的这三个方向有同样作用，合并三个变量后得到
\[
 \rho(S)=A\otimes A,\qquad
 \rho(T)=\zeta_3\,D_7\otimes D_7,\qquad (D_7)_{ii}=\zeta_7^{2i^2}.
\]
第二式用到 $h_{i,s}-h_{1,s}\equiv2(i^2-1)/7\bmod1$ 和 $-c_U/24=-2/21\equiv1/3+4/7\bmod1$。这里 $\zeta_l=\exp(2\pi i/l)$。

$A,D_7$ 正是二次型 $2x^2/7$ 的奇 Weil 表示 $R$ 在 $e_i-e_{-i}$ 基上的两个矩阵。其 Gauss 和为 $i\sqrt7$，且对奇指标有 $\sin(8\pi ii'/7)=-\sin(\pi ii'/7)$。所以 $\rho$ 通过水平 $21$，是三阶特征与 $R\otimes R$ 的积，两个生成元及其逆都在二处整，见[奇水平公式](parafermion.md#odd-level)。前面的独立性给出 $B_{ij}(z)$ 列的变换为 $\rho^{-t}$。取对角后三个变量上的 $F$ 列和分支列满足[模曲线判据](stabilizer.md)的所有整性和配对假设，权均为零。

## 固定空间

由[椭圆曲线模型](theta.md#椭圆曲线模型)，$\bar R$ 在几何四元数群商 $H$ 上为 $P_2=\langle1,x,x^2\rangle$ 的某次 Frobenius 扭转或其对偶。这里从 $x^2/7$ 的系数改成 $2x^2/7$ 对应再将矩阵元平方。三阶特征在四元数群上平凡。两因子用的是**同一个**表示。

平移 $a$ 对 $x,x^2$ 增加 $a,a^2$ 倍的 $1$。因 $a=1,\omega$（$\omega$ 为本原三次根）给出的两行无关，可换基使两个生成元为 $1+E_{01},1+E_{02}$。若 $X$ 是原模的张量平方中的固定张量，$Y$ 为对偶平方的固定张量，则分别由 $gXg^t=X$ 及 $g^tYg=Y$ 得
\[
 X=\begin{pmatrix}a&b&c\\b&0&0\\c&0&0\end{pmatrix},
 \qquad
 Y=\begin{pmatrix}0&0&0\\0&d&e\\0&f&g\end{pmatrix}.
\]
它们的配对为零。对偶和同时扭转不改变此结论。由模素数判据 $2\mid D$，由 Ising 应力张量迹 $3\mid D$。这证明了 $6\mid D$。此处秩九的模不是 $H$ 上自由模，不能直接使用模四判据。

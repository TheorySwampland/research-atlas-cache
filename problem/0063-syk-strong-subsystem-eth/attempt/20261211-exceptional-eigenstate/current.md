# 全部 Majorana 方向的二阶转移各向同性

**结论**　对 [#63](../../problem.md) 的真实模型，记 $h=\sqrt N H/4$，取 $Y_v=-i[h,\gamma(v)]$。取足够小的绝对常数 $c_0>0$、$T=c_0\log N$。以至少 $1-Ce^{-cN}$ 的概率，同时对所有实单位方向 $v$ 成立

$$
 \boxed{\quad
 \left\|\frac1T\int_0^T e^{ith}(Y_v^2-I)e^{-ith}\,dt\right\|
       \le C(\log(2+T))^{-1/2}.
 \quad}
 \tag{1}
$$

无下标范数为全自旋空间算符范数。特别地，对每个精确本征态 $h\psi=e\psi$，定义频率矩
$G_{ij}=\langle\gamma_i\psi,(h-e)^2\gamma_j\psi\rangle$。则在同一事件上

$$
 \boxed{\quad
 \sup_\psi \|\operatorname{Re}_{\rm entry}G-I_N\|_{\rm op}
      \le C(\log\log N)^{-1/2}.
 \quad}
 \tag{2}
$$

这个界对所有方向，包括依样本和依本征态选择的最坏方向同时成立。它将 [minorization.md (2)](minorization.md) 的二阶下界从预选方向上的 $1/2$ 提到所有方向上的 $1-o(1)$，同时给出 $1+o(1)$ 的上界。证明依赖[独立三次式的时间平均](cubic.md)。本篇处理的是如何把删去一根方向后的估计转回包含这根方向的实际样本。

## 固定一根方向

先在以 $v$ 为第一根的实正交基中写 $v=e_1$。令 $M=\binom{N-1}3$，$g$ 为该基中的标准实四次系数，$\gamma_I$ 表示不带相位的有序乘积。于是

$$
 h=-\frac1{2\sqrt M}\sum_{|I|=4}g_I\gamma_I=b+V,\qquad
 Y=Y_v=-\frac i{\sqrt M}\sum_{a<c<d\atop a>1}g_{1acd}\gamma_a\gamma_c\gamma_d,
 \quad V=-\frac i2\gamma_1Y=\frac12[h,\gamma_1]\gamma_1.
 \tag{3}
$$

这里 $b$ 由不含首标号的四元组构成。本篇的 $Y_v$ 与 [cubic.md (13)](cubic.md) 的 $Y_v$ 相差负号，平方和 $V$ 均不受记号选择影响。固定方向时它与 $Y$ 独立。记 $R=Y^2-I$。对自伴 $K$ 写 $\alpha_t^K(X)=e^{itK}Xe^{-itK}$。

我们使用 [cubic.md](cubic.md) 的如下结论。对满足该篇四次平均转移条件的背景 $b$，任意固定 $B>0$，除 $Y$ 的条件概率至多 $e^{-BN}$ 外，

$$
 \left\|\frac1T\int_0^T\alpha_t^b(R)\,dt\right\|
       \le C_B(\log(2+T))^{-1/2}.
 \tag{4}
$$

取该篇对删去任一根标号的共同背景条件事件。该事件的失败概率 $Ce^{-cN}$ 只需支付一次。后面会对各固定方向分别使用 (4)，不在给定共同事件后重新声称独立性。

## 平方与单根方向的交换子

下面所有确定界在同一个概率至少 $1-Ce^{-cN}$ 的事件上对所有 $v$ 成立。首先，$X_v(z)=\alpha_z^h(\gamma(v))$ 在某个固定复条带 $|\operatorname{Im}z|\le\rho$ 上一致有界，见 [diffusion.md (3)](diffusion.md) 所引的 Cai–Zhan–Zlokapa 估计及混合反对易子论证。Cauchy 估计给 $\|Y_v\|\le C$。

将 $g$ 作全交替四线性延拓。还有

$$
 \sup_{\|u_j\|=1}|g(u_1,u_2,u_3,u_4)|\le C\sqrt N .
 \tag{5}
$$

确实每组固定单位输入的方差至多一，取四个球面的固定小半径网，用高斯尾及逐列吸收即得。由 (3)，$D_w=\{\gamma(w),Y_v\}/2$ 是二次式
$i\sum_{i<j} A_{ij}\gamma_i\gamma_j$，其系数矩阵 $A$ 在实单位方向 $u,z$ 上的值至多为 $|g(v,w,u,z)|/\sqrt M$。这里允许统一的相位符号。故 (5) 给 $\|A\|_{\rm op}\le C/N$。

对于任何二次式 $D$ 和最高 Clifford 阶为 $l$ 的算符 $Z$，有
$\|[D,Z]\|\le 2l\|A\|_{\rm op}\|Z\|$。这是因为 $A$ 除以算符范数后在标准正交斜块矩阵的共轭轨道的凸包中。对轨道中的矩阵，$e^{itD}Z e^{-itD}$ 是次数至多 $2l$ 的三角多项式，逐矩阵元应用 Bernstein 不等式，再由线性得一般情形。于是

$$
 \boxed{\quad
 \|[R,\gamma(w)]\|
    =2\|[Y_v,D_w]\|\le C/N ,
 \qquad \|w\|=1 .
 \quad}
 \tag{6}
$$

这里需要的是二次式产生的单粒子旋转速度。二次式本身的物理算符范数容许为常数。

## 对任意有限阶测试的交换子

记 $L_i Z$ 和 $R_i Z$ 为去掉左端或右端一根 Majorana 的 Clifford 导数。具体对坐标单项式 $\gamma_S$，若 $i\notin S$ 则二者均为零，否则分别为 $\gamma_i\gamma_S$ 与 $\gamma_S\gamma_i$。对集合 $I$，定义 $L_I\gamma_S=\gamma_I\gamma_S$、$R_I\gamma_S=\gamma_S\gamma_I^\ast$ 于 $I\subseteq S$ 时，其余情形为零。各自都可用逐根导数复合得到，符号只依赖于排列。

设 $\mathcal N$ 乘以 Clifford 阶，$Z$ 是最高阶不超过 $l$ 的同宇称算符，也允许取这种算符组成的矩形列。则

$$
 \left\|\sum_i (L_i Z)^\ast L_i Z\right\|
 \le C l^2\|Z\|^2 .
 \tag{7}
$$

确实按奇偶性 $L_i Z=(\gamma_i Z-(-1)^{\deg Z} Z\gamma_i)/2$，矩形列左边的 $\gamma_i$ 作对角重复。直接求和得
$\sum_i (L_i Z)^\ast L_i Z
 =(Z^\ast\mathcal N Z+(\mathcal N Z)^\ast Z-\mathcal N(Z^\ast Z))/2$。
对 $Z$ 和 $Z^\ast Z$ 分别用 [retarded.md (4)](retarded.md) 的多项式 Markov 不等式即可。矩形列的版本同样成立，因为每一次独立标号变号都是左右酉变换。逐次将所得列作为新输入，得到
$\|\sum_{|I|=r} (L_I Z)^\ast L_I Z\|\le C_r l^{2r}\|Z\|^2$。
对于从右去掉标号的行范数，可以取伴随后用同一估计。

$R$ 除标量外只有四次分量。由 (6)，
$\|\sum_i (R_i R)(R_i R)^\ast\|\le C/N$。
以这一步为起点再用 (7)，对 $1\le r\le4$ 均有

$$
 \left\|\sum_{|I|=r}(R_I R)(R_I R)^\ast\right\|
 \le C/N .
 \tag{8}
$$

若 $Z$ 为任意算符，因为 $R$ 为偶算符，有精确公式

$$
 [R,Z]=\sum_{r=1}^4(-1)^{r+1}2^r
               \sum_{|I|=r}(R_I R)(L_I Z).
 \tag{9}
$$

对两项支撑的交数为 $p$ 的单项式，每个共同子集 $I$ 给相同的原序乘积。系数之和是 $1-(1-2)^p$，恰为交换子中的系数。按线性即得 (9)。用行列算符 Cauchy–Schwarz 和 (7)、(8)，对最高阶为 $l$ 的任一同宇称 $Z$，

$$
 \boxed{\quad
 \|[R,Z]\|\le C N^{-1/2}(1+l)^4\|Z\|.
 \quad}
 \tag{10}
$$

## 转回实际的演化

由 (3)，$\alpha_z^h(V)=[h,X_v(z)]X_v(z)/2$。在稍窄的固定条带上，这个乘积的范数由 $X_v$ 及其一阶时间导数一致控制。按 [retarded.md (5)](retarded.md) 令 $z\mapsto \tanh(c z)$ 将所用条带映到单位圆盘。第 $k$ 个幂级数系数的算符范数至多为常数，且 Clifford 阶至多为 $4+2k$，因为 $V$ 四次，每次与 $h$ 对易最多再提高二阶。对展开的各项用 (10) 后求和，得

$$
 \|[R,\alpha_t^h(V)]\|\le C e^{C|t|}/\sqrt N,\qquad t\in\mathbb R .
 \tag{11}
$$

现在用一次 Duhamel 比较，内层取完整的 $h$，

$$
 \begin{aligned}
 \|\alpha_t^b(R)-\alpha_t^h(R)\|
 &\le\int_0^t\|[V,\alpha_{t-u}^h(R)]\|\,du\\
 &=\int_0^t\|[\alpha_{u-t}^h(V),R]\|\,du
 \le C e^{Ct}/\sqrt N ,\qquad t\ge0.
 \end{aligned}
$$

把 $c_0$ 取小可使 $0\le t\le T$ 时上界为 $O(N^{-1/4})$。因此背景的 (4) 推到原模型。这里没有比较两个 Hamiltonian 的精确本征向量，也没有假设删去一根方向后的本征态与完整模型的本征态接近。

## 全方向与谱压缩

在实单位球面取半径 $1/8$ 的网，大小至多 $17^N$。对每个网点，先对满足该方向背景条件的 $b$ 使用 (4)，再对 $b$ 积分。令 $B>\log17+1$，故所有网点同时满足 (4) 的失败概率至多为共同背景事件的失败概率加 $e^{-N}$。与 (5)、条带事件相交，用 (11) 及其后的比较转到 $h$，得到 (1) 的网点版本。对全部实 $v$，把 $R$ 延拓成 $Y_v^2-\|v\|^2 I$。在完整的 $h$ 下，(1) 的时间平均是 $v$ 的二次齐次自伴矩阵多项式。任一单位向量的期望值都是实二次型，可按其对称系数矩阵的算符范数吸收网格误差。由此得 (1)。

对任意 $h$ 的谱窗 $P=\mathbf1_{[E-w,E+w]}(h)$，$w T\le1$，同一估计还给出

$$
 \sup_{\|v\|=1}\|P(Y_v^2-I)P\|\le C(\log(2+T))^{-1/2}.
 \tag{12}
$$

对压缩后的时间平均用 [retarded.md (3)](retarded.md) 的 sinc 逆级数即可。对 $h\psi=e\psi$，实单位 $v$ 上有
$v^{\mathsf T}(\operatorname{Re}_{\rm entry}G)v=
 \|(h-e)\gamma(v)\psi\|^2=\|Y_v\psi\|^2$，
故 (12) 推出 (2)。再作极化，所有实单位 $v,w$ 都有
$\|P(\{Y_v,Y_w\}/2-\langle v,w\rangle I)P\|\le C(\log(2+T))^{-1/2}$。

说明剩余缺口时取正交的 $v,w$。在有序乘积 $Y_vY_w$ 中，(12) 控制的是对称组合。反对称组合 $[Y_v,Y_w]/(2i)$ 的期望仍然可能影响[复 Gram 充分条件](minorization.md)中的非对角项。特别地，此处没有把二阶矩实部的算符范数收敛当作局部极化趋零。

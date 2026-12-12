# 从超荷直接控制剪切与原子维里式

本节消去[费米插入](fermion.md) 对固定秩外区估计的依赖。它也将[第三个谱和式](moment.md) 的位置矩条件减弱为 $\langle\alpha^2\rangle_W<\infty$。只需原题的算符实现及[核心超荷代数](rotation.md#算符与空间)。以下 $C$ 是与秩、能量和半径无关的常数，可以随固定截断轮廓改变。

## 单方向估计

令
\[
 D_i=(x_i\cdot p_i+p_i\cdot x_i)/2,\quad
 C_{\beta i}=\sum_a x_i^a(\theta^a)^t\gamma^i e_\beta,\quad
 g_i=C_{\beta i}^2=G_{ii}/2 .
\]
核心上
\[
 D_i=\frac1{16}\sum_\beta\{Q_\beta,C_{\beta i}\},\qquad
 \|[h,C_{\beta i}]u\|
 \le C\big(\|\nabla u\|+\|\sqrt{V_B}u\|\big). \tag{1}
\]
第一式在一、二伽马之间取迹，括号项为零，动量换序贡献正是对称化常数。第二式中动能只给 $-i\sum_a p_i^a(\theta^a)^t\gamma^i e_\beta$，其范数为 $\|p_i u\|/\sqrt2$。Yukawa 项与单个费米子对易仍是一次费米子，颜色系数是 $[x_j,x_i]_{\mathfrak k}$，旋量系数为单位伽马乘积，乘以模一的常数。CAR 和八个方向的三角不等式给出 (1)，没有颜色维数损失。

对支撑在 $r\le 2R$ 的物理核心向量，$R\ge1$，写 $b=\|Qu\|$、$m=\|u\|$，所有实单位超荷的范数相同。Yukawa 点态下界为 $-4\sqrt{2N(N^2-1)}\,r$。这是将实反对称单体矩阵正交化为二阶块后，用块频率的平方和与秩作 Cauchy 估计所得。具体地，单体矩阵 $\sum_i\operatorname{ad}_{\mathfrak k}(x_i)\gamma^i$ 的 Hilbert–Schmidt 平方为 $32Nr^2$，每个二阶块贡献至多半个频率。故
\[
 \|\nabla u\|+\|\sqrt{V_B}u\|
 \le C\left(b+N^{3/4} R^{1/2}m\right).
\]
另一方面，由 $C_{\beta i}^2$ 为标量，
\[
 \begin{aligned}
 \|Q_\beta C_{\beta i}u\|^2
 &=\operatorname{Re}\langle Q_\beta(g_i u),Q_\beta u\rangle
   +\operatorname{Re}\langle C_{\beta i}u,[h,C_{\beta i}]u\rangle\\
 &\le C\left(R^2 b^2+R m b+N^{3/4} R^{3/2}m^2\right).
 \end{aligned}
\]
这里 $C_{\beta i}$ 本身是规范单态乘子，$\|[Q_\beta,g_i]\|\le C R$ 在支撑上成立。结合 (1) 得
\[
 \boxed{\quad
 \max_i\|D_i u\|\le C\left(R\|Qu\|+N^{3/8}R^{3/4}\|u\|\right).
 \quad} \tag{2}
\]
重点在余项的半径幂次严格小于一。按二进壳求和，立刻得到 $\|\langle r\rangle^{-1}\sum_iD_i u\|\le C(\|Qu\|+N^{3/8}\|u\|)$。

## 本征空间上的弱维里式

设 $Q_\beta\psi=p\psi$，$\|\psi\|=1$，取 $u=\chi_R\psi$，其中 $\chi_R$ 为标准径向内截断。局部光滑性给出 $u$ 属于核心。记 $D=\sum_iD_i$，$Q_\beta=Q_{\beta,{\rm kin}}+M_\beta$。有
\[
 \|(Q_\beta-p)u\|\le C R^{-1}\|\mathbf1_{R<r<2R}\psi\|,\qquad
 \|D u\|\le C(1+R|p|+N^{3/8}R^{3/4}).
\]
因此 $i[Q_\beta,D]=Q_\beta-3M_\beta$ 的期望趋零，即
\[
 \lim_{R\to\infty}\langle\psi,\chi_R^2 M_\beta\psi\rangle=p/3. \tag{3}
\]
这里不主张绝对收敛。固定能量完整多重态上对每个 $\Gamma_\beta$ 取其自身的本征基，便可按迹使用此式。[输入自旋校准](fermion.md#输入自旋的校准) 的所有截断统一取 $\chi_R^2$ 即可，未引入整个弱形式图域的假设。

## 由形状矩恢复半径和剪切

取 $u=\chi_R W$ 为壳层截断，$\chi_R$ 支撑在 $R/2<r<2R$，导数至多 $C/R$，下文范数为归一化列范数。记 $m_R=\|u\|$，$m'_R=\|\mathbf1_{\rm shell}W\|$，$a_R=\|\alpha u\|$。本征方程给 $b\le q m_R+C m'_R/R$。令 $f=G_{11}-G_{22}$、$B=x_1\cdot\partial_1-x_2\cdot\partial_2$。$B$ 散度为零，$Bf=2(G_{11}+G_{22})$。输入的旋转迹和实径向截断给
\[
 R^2m_R^2\le C\int(G_{11}+G_{22})|u|_\tau^2
 \le C a_R\| (D_1-D_2)u\|
 \le C a_R\big((qR+N^{3/8}R^{3/4})m_R+m'_R\big).
\]
将主项以 Young 不等式吸收，可写成
\[
 R^2m_R^2\le C\left((E+N^{3/4}R^{-1/2})a_R^2+a_R m'_R\right). \tag{4}
\]
取有界重叠的二进平方分割，内球另计。若 $\langle\alpha^2\rangle_W<\infty$，则
\[
 \langle r^2\rangle_W\le
 C\left(1+(E+N^{3/4})\langle\alpha^2\rangle_W+
                  \langle\alpha^2\rangle_W^{1/2}\right)<\infty.
\]
再次对 (2) 的壳层版本平方求和，利用 $[D_i,\chi_R]=O(1)$，得所有 $D_i W\in L^2$。估计 (4) 也可单独使用，在远壳上直接限制形状过小的占据。

## 两次能量矩给出的第四次权

若 $\langle\alpha^2\rangle_W<\infty$，则 $A_{ii}W\in D(h_N)$ 且
\[
 (h_N-E)A_{ii}W=-2i\left(D_i-\tfrac19\sum_j D_j\right)W .
\]
这是分布恒等式，两边均为 $L^2$，用物理核心的本质自伴性即可。九个实剪切生成元 $D_i$ 的幺正群分别缩放一个方向，强对易。记 $U_i=(h_N-E)A_{ii}W$，由联合谱演算得 $U_1^*U_2-U_2^*U_1=0$，无需把两个生成元的乘积直接作用于 $W$。

取该等式在[不同能量推导](transition.md#六级与十级的对易性) 中的十级分量。十级谱测度为 $256D_{10}(1-y)^2 d\beta$，$D_{10}\ne0$，$y=\lambda/E$。再乘 $(\lambda-E)^2$ 积分即得 $\int (1-y)^4d\beta=0$。这样[层外下界](moment.md) 在仅有四极矩平方可积时也成立。

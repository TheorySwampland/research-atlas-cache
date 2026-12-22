# 三阶嵌入能窗的排除

[入口](ATTEMPT.md) · atlas-69 · 2026-12-11

## 主结论

设普通旋转标签 $\lambda=(n,b,m,d)$ 使用正交坐标。对任何 $SU(3)$ 真实本征向量序列，若 $m\to\infty$，则

$$
\boxed{\quad
\liminf\frac{E-F(b,m,d)}{n^{2/3}}\ \ge\
\gamma_*=\frac32\,6^{1/3}.
\quad}
\tag{1}
$$

等价地，对每个 $\gamma<\gamma_*$，存在有限 $m_0(\gamma)$，使得只要 $\lambda_3\ge m_0$，整个普通同型分量在 $E\le F(\lambda_2,\lambda_3,\lambda_4)+\gamma\lambda_1^{2/3}$ 无本征向量。这里 $F$ 为[角动量一节](angular.md)的三荷极小值。任意行比、整权与半整权、两种颜色共轭号都包括在内。没有对大标签族的第三行和第二行之比加正下界。

该常数来自中性外快模式的最低正激发和外部角动能的和。证明对允许运动的真空支使用强方程的正交换子。结果不假设 $\gamma_*$ 可以由真正的本征值达到。由[二聚体开放端构造](opening.md)可将 $F$ 换成各自的普通扇区阈值，见末段。

## 证明

反设存在 $m\to\infty$、归一化普通 $\lambda$ 本征场 $u$，且 $E\le F_*+\gamma k$，其中 $k=n^{2/3}$，$F_*=F(b,m,d)$，$0<\gamma<\gamma_*$ 固定。[角动量 (1)](angular.md) 给 $E\lesssim k^2$，$\Omega=b^{2/3}m^{-1/3}=o(k)$。

### 内部质量

取 $a>0$ 充分小。在 $|X|\le 8ak$ 上[角动量 (4)](angular.md)给出的三阶形式下界为

$$
H_3\ge F_*-C\Omega+\frac{(n-C)^2}{11(8ak)^2}-C' a k
\ge E+c_a k .
$$

先固定 $a$ 再令 $m$ 大即可。对支撑在该球且在 $|X|\le 6ak$ 等于一的实径向截断 $\chi$ 用本征方程，

$$
c_a k\|\chi u\|^2\le q_3[\chi u]-E\|\chi u\|^2
=\tfrac12\||\nabla\chi|u\|^2\le C_a k^{-2}.
\tag{2}
$$

于是 $|X|\le6ak$ 内的质量趋零。

### 外部必须有宏观质量

由[真实补间隙与强源](shift.md)，在 $r=|y|>ak$ 取同一快真空收缩 $f$，其中 $y$ 是外中心变量，保留子 $SU(2)$ 全部谱以及全部中心 Clifford。容许按有限覆盖次数约定选择规范化。置 $K=H_2-\Delta_y/2$，$e=(K-E)f$。在每个二进环带 $r\asymp R\gtrsim ak$ 及其固定缓冲上有

$$
\|f\|_R\lesssim n_R,\qquad
\|e\|_R\lesssim (E+R)R^{-3}n_R,\qquad
\sum_R n_R^2\lesssim 1 .
\tag{3}
$$

有需要时在[补间隙证明](shift.md)中先将 $a$ 换成其固定小倍数，以保持严格缓冲。由 (2)，除去三单体区、非对易区和二分侧界的任意次小量，剩下只可能在二分内片。那里 $|X|/r$ 可取小于 $3/2$，在 $|X|>6ak$ 有 $r>4ak$。同场补场平方范数之和至多 $C\sum_R (E+R)R^{-4} n_R^2=O_a(k^{-2})$。从而

$$
\liminf\|\mathbf1_{\{r>4ak\}} f\|^2>0 .
\tag{4}
$$

### 真空支的角动量

按 $y$ 球谐次数分为 $f_{\rm lo}$（$\ell\le n/2$）和 $f_{\rm hi}$（$\ell>n/2$）。这个投影与 $K$、径向截断和联合旋转对易。真空截面及所有子截断旋转等变，因此 $f$ 的总类型仍为 $\lambda$。

在低次数部分有真正的内部能量差

$$
H_2-E\ge c k m^{2/3}.
\tag{5}
$$

说明从玻色界到这条全域界的步骤。每个允许的内部类型 $\mu$ 都有 $\mu_2\ge m-C$。在子模型中固定一条空间色列 $X^i\in\mathbb R^9$，其余两条列相对它的横向分量记为 $Z$。由三个色列表示下的 $U(B)$，余列动能与势至少包含频率 $\sqrt2 |X^i|$ 的十六维横向振子。稳定这条轴的 $\operatorname{Spin}(8)$ 类型第一坐标至少为 $\mu_2$，横向振子第 $j$ 层连同费米纤维的第一坐标至多 $j+C$。平行变量不带这种旋转。故 $H_{\rm B,2}\ge c \mu_2 |X^i|$ 对充分大的 $\mu_2$ 成立。逐一固定三个色列再平均，得到 $|B|\le C\mu_2^{-1} H_{\rm B,2}$ 的形式界，不需要在最大色列之间插入切换。因而 $H_2\ge(1-C/\mu_2)H_{\rm B,2}$。结合[角动量 (8)](angular.md)，$F_*\lesssim k m^{2/3}$，得 (5)，对高于所需内部能量的部分同样有效。

对 $f_{\rm lo}$ 用在 $r\ge3ak$ 为一、$r\le2ak$ 为零的径向截断 $\eta$。由 (3)、(5) 和截断交换子，

$$
c k m^{2/3}\|\eta f_{\rm lo}\|^2
\le\|\eta f_{\rm lo}\|\|\eta e\|+C_a k^{-2}\|f\|^2,\qquad
\|\eta e\|\le C_a k^{-1}.
$$

可先再乘有限外截断取极限。故 (4) 中的质量必须留在 $f_{\rm hi}$ 上。球面 Laplace 本征值为 $\ell(\ell+7)$，从而

$$
\liminf\ n^{-2}
\int_{r>4ak} r^2|\nabla_y f|^2\,dy\,dB>0 .
\tag{6}
$$

### 强源与正交换子

取平滑非减平方截断 $\zeta(r/(ak))$，到 $2ak$ 为零，从 $3ak$ 起为一。令

$$
v=\zeta r^2 y,\qquad A_v=\tfrac12(v\cdot p_y+p_y\cdot v),
\quad \mathcal D=\int \zeta r^2|\nabla_y f|^2.
$$

有 $Dv\ge\zeta r^2 I$，$\|\Delta_y\operatorname{div}_y v\|_\infty\le C$。因此

$$
\begin{aligned}
\mathcal D-C\|f\|^2
&\le \langle f,i[K,A_v] f\rangle\\
&\le 2\sum_R \|e\|_R
\left(C R^2\mathcal D_R^{1/2}+C R^2 n_R\right)
\le\tfrac12\mathcal D+C_a(1+E/k)^2 .
\end{aligned}
\tag{7}
$$

$\mathcal D_R$ 只取本环带动能。最后一步使用 $R^2\|e\|_R\lesssim(1+E/R)n_R$，平方求和并用 Young 不等式。所有子 Hamiltonian 项与 $A_v$ 对易。

核对无穷远极限。固定当前的本征值，由[临界尾 (2)](tail.md)有 $\sum_R R^2 n_R^2<\infty$。将 $f$ 在逐环带上局部化，以 (3) 及 $H_2\ge0$ 得 $\|\nabla_y f\|_R^2\le C_a(1+E)n_R^2$（允许再扩大缓冲）。因此 $\mathcal D<\infty$，可先对 $v$ 乘半径 $T$ 的外截断，新增项由 $C_{a,E}\sum_{R\asymp T}R^2n_R^2$ 控制，趋于零。这里无须预设 $A_v f$ 在全空间平方可积。也可只对 $r^2|\nabla_y f|^2$ 的尾作外极限，式 (3) 的强源已保证其交叉项可求和。

由 $E\lesssim k^2$，(7) 得 $\mathcal D\le C_a k^2$。而 (6) 要求至少为固定正倍的 $n^2=k^3$，矛盾。由此证明 (1)。

## 与真实阈值的关系

[开放端构造 (1)](opening.md)给出普通角类型与给定颜色共轭号的实际允许子能量 $e_{\lambda,\chi}$。因此本质谱底 $\tau_{\lambda,\chi}$ 满足

$$
\tau_{\lambda,\chi}\le e_{\lambda,\chi}\le F_*+C b^{2/3}m^{-1/3}(1+\log(2+m))
=F_*+o(n^{2/3}).
$$

因此 (1) 的分子也可用 $E-\tau_{\lambda,\chi}$ 或 $E-e_{\lambda,\chi}$。对任一固定 $\gamma<\gamma_*$，所有充分大的第三行均有 $E>e_{\lambda,\chi}+\gamma n^{2/3}$。特别地，从 $e_{\lambda,\chi}$ 到 $e_{\lambda,\chi}+\gamma n^{2/3}$ 的闭区间已经位于该扇区本质谱中，同时没有本征向量。证明 (1) 本身不需要这个输入。这里的本质谱底指扇区限制，与全物理空间的零阈值分开。

对精确正 superspin，若有这一类型的本征向量，将它分解到普通旋转类型。至少一项非零，且标签仅差固定 Clifford 权。由 (1) 和[角动量 (1)](angular.md)，$F_*$ 的变动是 $O(\Omega)=o(n^{2/3})$。故相同首项下界适用于该 superspin 的三荷函数。若再采用[旧稿的 superspin 阈值上界 (4)](https://github.com/TheorySwampland/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-higher-rank-excited-states/work/full-anisotropic-su2-remainder.md)，也得到相对于其阈值的版本。没有把不与 superspin 对易的空间截断施加于精确 superspin 投影。

## 未决情形

(1) 是下界。即使当第三行无界时，它仍允许能量落在首个外快激发的最低成本之上。第三行有界而第一、二行增长，以及固定旋转类型的径向高激发也不在 (1) 的量词内。因此该结果没有证明 $SU(3)$ 的正点谱有共同上界。

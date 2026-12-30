# 固定格点应力的横面比值和真空二点

[横面稿](../20261212-ising-trace-ward/ratio.md) 提出用两种最近邻键差测量零横向动量。[Ising Cache 的真空二点稿][diagonal] 用随尺度缩小的磁点对实现局部扣除。本页直接对 [固定格点模板](ATTEMPT.md#共同单位) 做这两项计算。只用同一模板的移动格点二点极限和原格对称性。

## 从移动格点到可求和的界

令 $A,C$ 为实对称无迹矩阵，

$$
K_{A,C}(z)=\mathbb{E}[(A:B(0))(C:B(z))],\qquad
L_{A,C}(x)=\frac{C_T}{\lvert x\rvert^6}A:(I_x C I_x).
$$

$K$ 是偶函数。中心反演下两端同为普通二阶张量，四面平均使非对角槽也满足这一点。由 [移动格点二点极限][moving]，

$$
\sup_{d\le\lvert az\rvert\le D}
 \left\lvert a^{-6}K_{A,C}(z)-L_{A,C}(az)\right\rvert
 \xrightarrow[a\downarrow0]{}0,\qquad
\lvert K_{A,C}(z)\rvert\le C_{A,C}(1+\lvert z\rvert)^{-6}.
\tag{1}
$$

这里 $0<d<D<\infty$ 任取。若第一式不成立，在闭环带上选一列反例，取 $az$ 的收敛子列即得矛盾。取 $a=1/\lvert z\rvert$ 得远处上界，剩下有限个点用模板有界性。若取到的格距重复，可先抽取严格递减子列。于是 $K$ 的零阶和二阶绝对矩都有限。

## 横面

记 $J=P_1-P_2$，$D=P_3-(P_1+P_2)/2$，$A_n=\mathbb{E}[J(0)J(ne_3)]$，

$$
S_Z(n)=\sum_{u\in\mathbb{Z}^2}\mathbb{E}[Z(0)Z((u,n))],
\qquad Z=J,D .
$$

**命题。** 两个级数绝对收敛，且

$$
\boxed{\displaystyle
\frac{S_J(n)}{n^2 A_n}\longrightarrow\frac{\pi}{4},
\qquad
\frac{S_D(n)}{S_J(n)}\longrightarrow0 .}
\tag{2}
$$

两个分母最终为正。前者给出不依赖 $\ell_D$ 或 $C_T$ 的常数，后者是纵向应力在零横向动量的首项消失。

为同时算出长波系数，取 $P=\mathbf{1}-e_3\otimes e_3$，$\Pi_{e_3} C=PCP-\tfrac{1}{2}\operatorname{tr}(PC)P$。对 $t\ne0$ 有

$$
\int_{\mathbb{R}^2} L_{A,C}((u,t))\,du
=\frac{\pi C_T}{4\lvert t\rvert^4}A:\Pi_{e_3}C .
\tag{3}
$$

确实，取 $m=(u,t)/\lvert(u,t)\rvert$，$v=\lvert m_3\rvert$。同一极化下角因子为 $A:A-4\lvert Am\rvert^2+4(m^{\mathsf{T}}Am)^2$。横面转动及反射把对称无迹空间分成横向无迹、混合、轴对称三块，交叉项积分为零。在每块取一枚代表，方位角平均后有

| $A$ | 方位角平均 $p(v)$ | $2\int_0^1 v^3p(v)\,dv$ |
| --- | --- | --- |
| $W=\operatorname{diag}(1,-1,0)$ | $2v^4$ | $1/2$ |
| $(e_1\otimes e_3+e_3\otimes e_1)/2$ | $3v^2/2-2v^4$ | $0$ |
| $N=\operatorname{diag}(-1/2,-1/2,1)$ | $3/2-9v^2+9v^4$ | $0$ |

末列乘 $\pi C_T\lvert t\rvert^{-4}$ 即为积分。因 $W:W=2$，得 (3)。

$J=-\ell_D W:B$，$D=-\ell_D N:B$。取 $a=1/n$，用 (1) 在有界横面上作 Riemann 求和，外尾由 $(1+\lvert u/n\rvert^2)^{-3}$ 控制。由 (3) 在 $t=1$ 的值，

$$
n^4 S_J(n)\longrightarrow \frac{\pi}{2}\ell_D^2C_T,\qquad
n^4 S_D(n)\longrightarrow 0,\qquad
n^6 A_n\longrightarrow 2\ell_D^2 C_T .
$$

这给出 (2)。没有在有限格距上设 $S_D(n)=0$。

## 真空二点的局部扣除

对相对坐标测试 $h$ 记 $h^+(x)=(h(x)+h(-x))/2$，定义

$$
R_h(x)=h^+(x)-h(0)-\tfrac{1}{2}x^{\mathsf{T}}D^2h(0)x .
$$

**命题。** 对每个光滑紧支 $h$，

$$
\lim_{a\downarrow0} a^{-3}\sum_{z\in\mathbb{Z}^3}K_{A,C}(z)R_h(az)
=\int_{\mathbb{R}^3} L_{A,C}(x)R_h(x)\,dx .
\tag{4}
$$

偶化对原配对无影响。两个减项分别是 $a^{-3}h(0)\sum_z K(z)$ 和 $(2a)^{-1}\sum_{i,j}\partial_{ij}h(0)\sum_z z_i z_j K(z)$。各个系数由原格全体距离的二点确定，允许随格点极化而变。

$R_h$ 在零附近为 $O(\lvert x\rvert^4)$，远处为 $O(1+\lvert x\rvert^2)$。由 (1) 对半径分层求和，$\lvert az\rvert\le d$ 部分至多 $C d$，$\lvert az\rvert\ge D\ge1$ 部分至多 $C/D$。中间用一致极限。若原测试为 $H(y,y+x)$，对每个 $y$ 取 $h_y(x)=H(y,y+x)$，再作 $a^3\sum_{m\in\mathbb{Z}^3}$、$y=am$。紧支和各阶导数界一致，故 (4) 对任意光滑紧支的双点联合测试成立，包括穿过对角线的测试。

## 长波响应

记 $\widehat{K}(q)=\sum_z K(z)e^{-iq\cdot z}$。对 $k\ne0$ 置 $P_k=\mathbf{1}-\hat{k}\otimes\hat{k}$，$\Pi_k C=P_k C P_k-\tfrac{1}{2}\operatorname{tr}(P_k C)P_k$。有

$$
\boxed{\displaystyle
\lim_{a\downarrow0}
\frac{\widehat{K}_{A,C}(ak)-\widehat{K}_{A,C}(0)
 +\tfrac{a^2}{2}\sum_z(k\cdot z)^2K_{A,C}(z)}{a^3}
=\frac{\pi^2 C_T}{24}\lvert k\rvert^3 A:\Pi_k C .}
\tag{5}
$$

在 $k=0$ 取零。取 $h(x)=e^{-ik\cdot x}$，上面的近远界仍成立。此时 $R_h=\cos(k\cdot x)-1+(k\cdot x)^2/2$。在连续积分中把第三轴取为 $\hat{k}$，使用 (3)，再用

$$
\int_0^\infty \frac{\cos s-1+s^2/2}{s^4}\,ds
=\tfrac{1}{6}\int_0^\infty\frac{1-\cos s}{s^2}\,ds
=\frac{\pi}{12}.
$$

最后一步也可写 $s^{-2}=\int_0^\infty t e^{-ts}\,dt$，先积 $s$ 得 $\int_0^\infty(1+t^2)^{-1}dt$。这给出 (5)。它和 (4) 只处理两应力的真空核。含外部磁场时，碰撞处还可能出现依赖场的局部项。

[diagonal]: https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-stress-reconstruction/work/vacuum-stress-diagonal.md
[moving]: https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/stress-tensor/v6/en/paper.tex#L248

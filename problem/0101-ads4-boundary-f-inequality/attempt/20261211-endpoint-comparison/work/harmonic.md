# 光滑球谐给出的谱余项下界

## 结果

[反射正谱核](spectral.md)给出余项的正谱表示。这里进一步处理有高阶接触项的中间调节。有限径向墙上若直接变分墙的位置，位移算符可以比边界流的相关算符更奇异。此时不宜要求调节层面的整个余项积分绝对收敛。只需一个**下界**，而且下界只用有限多个光滑球谐。

设 $G$ 是单位 $S^3$ 上旋转不变、半球反射正的实标量二点分布，$M=2\pi^2$。以 $s_j=j(j+2)$、$A_j=M g_j$ 记第 $j$ 级球谐的归一化响应。常数核 $c$ 只贡献 $A_0=c M^2$。离重合点的正谱写成 $c+\int G_\lambda\,d\rho(\lambda)$，其中 $G_\lambda=(-\Delta+\lambda)^{-1}$、$\lambda>0$。这一分解不需要标度次数小于六。

固定 $m\geq 1$，令 $I_m(s)$ 为在 $s_0,\ldots,s_m$ 取值 $A_0,\ldots,A_m$ 的次数至多 $m$ 的插值多项式。若标度次数小于 $2m+5$，则对 $s>0$ 定义

$$
\begin{aligned}
\mathcal A(s)&= I_m(s)
 -cM^2\prod_{j=1}^{m}\frac{s_j-s}{s_j}\\
 &\quad+M(-1)^{m+1}\prod_{j=0}^{m}(s-s_j)
 \int_{(0,\infty)}
 \frac{d\rho(\lambda)}{(\lambda+s)\prod_{j=0}^m(\lambda+s_j)} .
\end{aligned}
\tag{1}
$$

该延拓在 $s_j$ 处取值 $A_j$，$j\geq1$。允许 $A_0-\mathcal A(0^+)=cM^2$。以 $s=3$ 附近的导数定义

$$
R=\frac{A_0-A_1}{3}+\mathcal A'(3),\qquad
R_m=\frac{A_0-A_1}{3}+I_m'(3).
$$

则

$$
\boxed{
R-R_m=\frac{cM^2}{3}\prod_{j=2}^{m}\frac{s_j-3}{s_j}
+3M\int_{(0,\infty)}
\frac{1}{\lambda(\lambda+3)^2}
\prod_{j=2}^m\frac{s_j-3}{\lambda+s_j}\,d\rho(\lambda)\ \geq0.
}
\tag{2}
$$

这里的 $R$ 只有在实际开核的联合导数等于 $-\mathcal A'(3)$ 时才对应[半球响应](response.md)的余项。特别地，$m=2$ 允许标度次数小于九，覆盖纯幂次数八，且

$$
R\ \geq\ \frac{3}{40}\left(A_2-A_0-\frac83(A_1-A_0)\right).
\tag{3}
$$

右边的 $A_2$ 取任一二次球谐，归一化与前面相同。二次接触多项式可使右边变成负数。若调节的光滑球面响应已收敛到仅允许常数和一次接触项的极限，极限右边非负。对调节序列只需传递不等号，不需得到 $R$ 本身收敛。

## 证明

大 $\lambda$ 收敛性也可直接由非负离点分解验证。取固定距离带 $d(x,y)\in[\delta,2\delta]$。在 $\lambda\in[\delta^{-2},4\delta^{-2}]$ 上，显式 Green 核在该带上有下界 $c_1/\delta$，$c_1>0$ 与小 $\delta$ 无关。选 $\operatorname{sd}G<p<2m+5$。带上正质量为 $O(\delta^{3-p})$，故 $\rho([\delta^{-2},4\delta^{-2}])=O(\delta^{1-p})$，给出 $\int_1^\infty\lambda^{-m-2}d\rho<\infty$。在远离重合的固定开集上，小 $\lambda$ 的核渐近于 $1/(M\lambda)$，故 $\int_0^1 d\rho/\lambda<\infty$。式 (1) 及其在正实轴附近的导数因此有定义。

给定距离 $\theta$，第 $j$ 级球谐平均权为 $\sin((j+1)\theta)/((j+1)\sin\theta)$。它在零的 $2k$ 阶 Taylor 系数是 $s_j$ 的至多 $k$ 次多项式，因为 $(j+1)^2=s_j+1$。对任意额外的整数级 $j>m$，减去前 $m+1$ 个节点的插值，所得权为 $O_j(\theta^{2m+2})$。按标度次数，配对只取决于离点核且绝对可积。对各 $G_\lambda$ 的乘子 $M/(\lambda+s)$ 用多项式插值余项公式，对常数核单列，即得 (1) 与全部整数值相符。两种不同 $m$ 给出相同延拓，可逐一对 $\lambda$ 验算插值恒等式。

对式 (1) 在 $s=3$ 求导。$s_0=0$ 贡献 $3$，每个 $s_j$、$j\ge2$ 的负号抵消 $(-1)^{m+1}$，即得 (2)。所有次数不超过 $m$ 的接触多项式同时出现在 $R$ 与 $R_m$ 中。对仅含仿射接触、标度次数小于七的极限核，可取 $m=1$，此时 $R_1=0$。对其余任意固定 $m$，将 (2) 的乘积与空乘积比较，便有 $0\leq R_m\leq R$。相应地，若 $A_{j,k}$ 在前 $m+1$ 级收敛（允许扣除任意公共仿射多项式），各级满足 (1)–(2) 的调节核有

$$
\liminf_{k\to\infty}R_k^{\mathrm{full}}\geq R_m(G)\geq0 .
$$

## 以光滑最高权球谐检验角导数

写 $u e^{i\tau}=X_1+i X_2$。以 $C(z^2;v,w)$ 记开角频率核对两个径向剖面 $v,w$ 的双线性延拓，正整数 $z=n$ 时为 $\iint v(u_x)w(u_y)e^{in(\tau_x-\tau_y)}G(x,y)$。若 $n\ge1$，$u^n e^{in\tau}$ 是光滑的 $n$ 次球谐，故

$$
C(n^2;u^n,u^n)=\frac{A_n}{n+1}.
\tag{4}
$$

假设物理角核给出的 $z\mapsto C(z^2;u^z,u^z)$ 在 $\operatorname{Re}z>0$ 全纯，且在任意 $\operatorname{Re}z\ge a>0$ 至多多项式增长。这些假设在有限个径向位置、有限 Gibbs 核及有限阶接触多项式时由谱展开直接成立，精确的球旋转不变性另需核对。式 (1) 的 $\mathcal A(z(z+2))/(z+1)$ 有同样性质，因为 $\lambda+z(z+2)$ 的两个根均在闭左半平面，且比值 $(\lambda+3)/(\lambda+z(z+2))$ 有多项式界。由[整数点唯一性](spectral.md#延拓唯一性与球谐表达)，(4) 在该半平面成立。

微分时若径向剖面导数也与同一球核相容，则在 $z=1$ 处，剖面自身的两项合计为

$$
2\langle u\log u\,e^{i\tau},G u e^{i\tau}\rangle
=2g_1 M\int_0^1 2u^3\log u\,du=-A_1/4.
$$

这里一边是一次光滑球谐，另一边只需可积。右边的导数为 $2\mathcal A'(3)-A_1/4$，从而

$$
\left.\partial_s C(s;u,u)\right|_{s=1}=\mathcal A'(3).
$$

这个检验只使用光滑的整频源，不要求 $u e^{in\tau}$ 在 $n\ge 2$ 光滑。但若轴上出现独立的项，或调节的全纯界在去正则时不一致，就不能据此断定真实导数已被唯一确定。尤其对标度次数大于等于七的核，正实 $z$ 靠近一时可能需另行解释没有轴截断的复幂插入。

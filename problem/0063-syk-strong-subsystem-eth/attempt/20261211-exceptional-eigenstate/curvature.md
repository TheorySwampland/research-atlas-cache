# 四次谱的正曲率极限

**结论**　对 [#63](../../problem.md) 的四次系综，可以算出跨谱序切口的正曲率在物理频率 $\sqrt N(\lambda_j-\lambda_i)$ 上的极限。极限没有零频原子。以下给出逐切口平均绝对误差和总测度两种形式。这使[超窄窗的四次标量性](projection.md)成立到窗宽 $O(N^2/D^2)$。尚缺 [bending.md (6)](bending.md) 的次指数估计。

## 定理

记正宇称块维数 $D=2^{N/2-1}$，$M=\binom N4$，$H=M^{-1/2}\sum_{|S|=4}J_S\Gamma_S$ 的递增本征值和单位本征向量为 $\lambda_i,\psi_i$，$\tau=D^{-1}\operatorname{Tr}$。记

$$
 T_{ij}=M^{-1}\sum_{|S|=4}|\langle\psi_i,\Gamma_S\psi_j\rangle|^2,\qquad
 \omega_{ij}=\sqrt N(\lambda_j-\lambda_i).
$$

$T$ 对称且每行和为一。$\phi,\Phi$ 分别为标准正态密度与分布函数。令 $\mu$ 为下节的单 Majorana 频率极限律，$\nu=\mu^{*4}$，$\nu_+$ 是 $\nu$ 在 $x\mapsto |x|$ 下的推前。对 $f\in C_b([0,\infty))$ 写 $\nu_+(f)=\int f\,d\nu_+$。定义每个谱序切口的量

$$
 R_m(f)=\frac1D\sum_{i\le m<j}
       \frac{T_{ij}}{\lambda_j-\lambda_i} f(\omega_{ij}).
$$

则

$$
 \boxed{\quad
 \mathbb E\frac1D\sum_{m=1}^D
 \left|R_m(f)-\tfrac12\phi(\lambda_m)\nu_+(f)\right|\longrightarrow0 .
 \quad}
\tag{1}
$$

特别地，置

$$
 \mathcal K_N=\frac1{D^2}\sum_{i<j}
   \frac{(j-i)T_{ij}}{\lambda_j-\lambda_i}\,\delta_{\omega_{ij}},
 \qquad
 \boxed{\quad\mathcal K_N(f)\longrightarrow
       \frac{1}{4\sqrt\pi}\nu_+(f)\quad\text{在 }L^1(J)\text{ 中}.\quad}
\tag{2}
$$

因为 $\mathcal K_N(f)=D^{-1}\sum_m R_m(f)$，(2) 由 (1)、全局谱律及 $\int\phi^2=1/(2\sqrt\pi)$ 直接得到。

## 转移频率的逐行极限

使用[旧单元的固定时刻动力学证明](https://github.com/TheorySwampland/syk-r-concentration/blob/411fd04ba45ef1d7f078fe6322e1879fbd144ae1/research/syk-strong-subsystem-eth/work/dynamical-limit.md)。需要的输入是对每个固定实 $t$ 和 $s=4,8$，

$$
 U_t=e^{it\sqrt N H},\qquad
 \mathbb E\tau(\Gamma_S U_t\Gamma_S U_t^\ast)\to\widehat\mu(t)^s,\quad |S|=s,
$$

其中 $\mu$ 对称无原子，特征函数用正指数。该输入来自定阶 Wick 根树的不同根不相交、每次回归的系数 $16$ 及单根 Stieltjes 方程。具体地，旧稿给出 $m_\mu(z)=-1/(z+16m_{\mu^{*3}}(z))$，约定 $m_\sigma(z)=\int (x-z)^{-1}d\sigma(x)$。若 $\mu$ 在 $a$ 有原子，$\mu^{*3}$ 在 $a=a+a-a$ 也有原子，取 $z=a+i\eta$ 的虚部就矛盾。无需旧稿中的增长时间估计。

令

$$
 G_t=M^{-1}\sum_{|S|=4}\Gamma_S U_t\Gamma_S U_t^\ast,\qquad
 \nu_i=\sum_j T_{ij}\delta_{\omega_{ij}}.
$$

$G_t$ 在能量基下的对角元为 $\widehat\nu_i(t)$。一方面 $\mathbb E\tau G_t\to\widehat\mu(t)^4$。另一方面，

$$
 \mathbb E\tau(G_tG_t^\ast)
 =M^{-2}\sum_{|S|=|S'|=4}
    \mathbb E\tau(\Gamma_{S\triangle S'} U_t\Gamma_{S\triangle S'} U_t^\ast)
 \longrightarrow\widehat\mu(t)^8 .
$$

这是迹循环和 Clifford 乘积的直接结果，两个四元组相交的比例为 $O(N^{-1})$。故 $\mathbb E\tau|G_t-\widehat\nu(t)I|^2\to0$。从而每个 $g\in C_b(\mathbb R)$ 都有

$$
 \mathbb E\,D^{-1}\sum_i|\nu_i(g)-\nu(g)|^2\longrightarrow0 .
\tag{3}
$$

事实上，先等概率取一行，再条件于该行独立抽两个频率。上面的对角二阶估计和 Cauchy–Schwarz 表明，二者的联合特征函数趋于 $\widehat\nu(t)\widehat\nu(s)$。由弱收敛分别得到 (3) 展开后的各项极限。这里没有在行上取最大值。

## 分布函数的精度

令 $\rho_N=D^{-1}\sum_i\delta_{\lambda_i}$，$F_N$ 为其分布函数。由 [window.md (1)](window.md) 的标量情形，

$$
 \left\|\sup_y|F_N(y)-\Phi(y)|\right\|_{L^2(J)}
 \le C/\sqrt N .
\tag{4}
$$

为说明所用精度，取非负、积分一、傅里叶支撑于 $[-1,1]$ 的 Schwartz 核 $k$，例如将非零带限 Schwartz 函数的模平方适当缩放、归一化。置 $k_B(x)=B k(Bx)$，$B=b\sqrt N$，其中 $b$ 用上述标量估计的常数。对 $d_N=F_N-\Phi$，傅里叶反演给

$$
 \|d_N*k_B\|_\infty\le C\int_{-B}^B
        |\widehat\rho_N(t)-e^{-t^2/2}|\,\frac{dt}{|t|}.
$$

右边的 $L^2(J)$ 范数由该标量估计和积分三角不等式控制在 $O(N^{-1})$。取 $c$ 使 $\int_{|x|>c}k(x)\,dx\le1/4$。在 $d_N$ 接近正的绝对最大值处向右挪 $c/B$ 作卷积，利用 $F_N$ 单调和 $\Phi$ 的 Lipschitz 界；负最大值时向左挪。得到 $\|d_N\|_\infty\le2\|d_N*k_B\|_\infty+C/B$，即 (4)。

## 离开零频的切口

先取实 $f\in C_c((0,\infty))$，延拓 $f(0)=0$。考虑能量切口函数

$$
 R(y)=\frac1D\sum_{i<j}
     T_{ij} f(\omega_{ij})\frac{\mathbf1_{[\lambda_i,\lambda_j)}(y)}
                                      {\lambda_j-\lambda_i}.
$$

它满足 $R(\lambda_m)=R_m(f)$。其在 $\lambda_i$ 处的跳跃为 $\sqrt N\,\nu_i(g)/D$，其中 $g(x)=f(|x|)/x$，$g(0)=0$。这是有界连续奇函数，故 (3) 给出

$$
 \mathbb E\,\operatorname{TV}(R)^2
 \le N\mathbb E\,D^{-1}\sum_i |\nu_i(g)|^2=o(N).
\tag{5}
$$

这里 $\operatorname{TV}$ 为函数的全变差。奇性使其比直接估计的 $O(\sqrt N)$ 小一个趋零因子，这正好可与 (4) 相乘。

下面证明 $R$ 在能量轴的 $L^1$ 中逼近 $R_0(y)=\phi(y)\nu_+(f)/2$，取误差的无序期望。用一个非负、积分一的光滑紧支撑核 $q$，$q_\eta(y)=\eta^{-1}q(y/\eta)$，并取 $\eta=A/\sqrt N$，$A$ 为先固定后趋于无穷的正常数。

* 由 (5)，$\mathbb E\|R-R*q_\eta\|_{L^1(dy)}\le C\eta\mathbb E\operatorname{TV}(R)=o(1)$。
* 在卷积中将每段均匀概率换为两端点各半的概率。因 $f$ 的支撑有界，每段长至多 $C_f/\sqrt N$，而 $\|q_\eta'\|_1=O(1/\eta)$，故总 $L^1$ 误差至多 $C_f/A$。换后函数恰为
$$
 \frac1{2D}\sum_i \nu_i(f\circ|\cdot|)\,q_\eta(y-\lambda_i).
$$
    用 (3) 将各行系数换为 $\nu_+(f)$，期望 $L^1$ 误差为 $o(1)$。
* 在固定紧区间上，由分部积分和 (4)，$\mathbb E\|\rho_N*q_\eta-\phi*q_\eta\|_\infty\le C/A$。又 $\mathbb E\int x^2\,d\rho_N(x)=1$，故在 $[-L,L]$ 外两概率密度的质量之和在期望中为 $O(L^{-2})$，对充分大 $N$ 成立。固定 $A,L$ 先令 $N\to\infty$，再令 $A\to\infty$，最后 $L\to\infty$，得到 $\mathbb E\|R-R_0\|_{L^1(dy)}\to0$。

回到离散能级时，用 $|R-R_0|$ 的全变差至多为两者全变差之和，并对分布函数分部积分。右连续阶梯函数的跳跃与原子重合时使用分布函数的左极限，仍有

$$
 \left|\int |R-R_0|\,d(\rho_N-\phi\,dy)\right|
 \le \|F_N-\Phi\|_\infty
        (\operatorname{TV}(R)+\operatorname{TV}(R_0)).
$$

由 (4)、(5) 和 Cauchy–Schwarz，右侧期望趋零。这证明了当前 $f$ 的 (1)。

## 正曲率的总量

对 $F_m^{\rm sum}=\sum_{i\le m}\lambda_i$ 应用 [reversal.md](reversal.md) 中的高斯分部积分。由各切口的精确正曲率公式和 $\operatorname{Tr}H=0$，

$$
 \mathbb E\mathcal K_N(1)
  =-\frac1{2D^2}\mathbb E\sum_m F_m^{\rm sum}
  =\frac1{4D^2}\mathbb E\sum_{i<j}(\lambda_j-\lambda_i)
  \longrightarrow \frac{1}{4\sqrt\pi}.
\tag{6}
$$

最后一步用 (4) 和二阶矩界截尾，两个独立标准正态之差的平均绝对值为 $2/\sqrt\pi$。取 $0\le\chi\le1$，$\chi\in C_c((0,\infty))$，令 $\nu_+(\chi)$ 任意接近一，这可行是因 $\nu$ 无原子。已证部分与 (6) 给出
$\lim_N\mathbb E\mathcal K_N(1-\chi)=(1-\nu_+(\chi))/(4\sqrt\pi)$。对任意 $f\in C_b([0,\infty))$，在各切口以 $\|f\|_\infty R_m(1-\chi)$ 控制删去的部分，即证 (1) 全文。正性在这一步排除了零频和无穷远处遗失的质量。

## 小能隙的推论

若 $\sqrt N\,\delta_N\to0$，用固定小邻域的连续上界再缩小邻域，由 (2) 及 $\nu_+(\{0\})=0$ 得

$$
 \mathbb E\sum_{\substack{i<j\\\lambda_j-\lambda_i\le\delta_N}}
       \frac{(j-i)T_{ij}}{\lambda_j-\lambda_i}=o(D^2).
\tag{7}
$$

在 [projection.md (5)](projection.md) 中用四元组置换对称性，可把对固定四次 $A$ 的右边改为 $o(\delta_N D^2)$。因此当 $\delta_N D^2=O(N^2)$ 时也能选 $h=o(N^2)$ 使长距离部分的平方和趋零。例如把改进后的左侧期望记为 $b_N=o(N^2)$，取 $h=\lceil N\sqrt{1+b_N}\rceil$。短块和对角差论证不变，得到该文 (4) 在这一尺度上的结论。

(7) 控制的是带 $j-i$ 的总和。它并未给出每个结点相对其自身平均能差的界，亦不能把 $o(D^2)$ 直接替换成 $\exp(o(N))$。因此 [bending.md (6)](bending.md) 与原题仍未解决。

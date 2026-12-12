# 从前三个矩阵平滑选出近不变方向

以下构造用于[秩比较的局部扰动](defect-noise.md)。目标是在不选取本征向量标架的情况下得到共轭协变的检测矩阵。它在典型位置的秩为 $o(n)$，对任意位置有多项式 Lipschitz 界。文中所有矩阵 $2$ 范数都指 HS 范数。以 $\operatorname{Tr}_0$ 表示在**实**无迹 Hermitian 矩阵空间上的算符迹。

## 有界坐标与大维数切口

给一组 Hermitian 矩阵 $X=(X_1,\ldots,X_d)$，写 $C_X$ 为竖排矩阵，定义
$$
 \mathscr F(X)=C_X D_X,\qquad D_X=(I+C_X^* C_X)^{-1/2}.
$$
$\mathscr F$ 的第 $i$ 个方块记作 $F_i$，其算符范数至多一。这个竖排映射在 HS 中为收缩，因对自伴膨胀 $\left(\begin{smallmatrix}0&C_X\\ C_X^*&0\end{smallmatrix}\right)$ 作用标量 $x/\sqrt{1+x^2}$ 给相应的非对角块，在两个矩阵各自本征基间逐项估计即可。它光滑且共轭协变。

分别取 $F_i$ 的 Hermitian 实部、虚部 $A_j$，形成 $\exp(\pm i A_j)$ 及恒等步，概率在恒等给一半，其余等分。以 $\Phi$ 表示平均酉共轭，$\mathcal L=I-\Phi$，并记
$$
 \mathcal E(H)=\langle H,\mathcal L H\rangle
 =\tfrac12\mathbb E\|[U,H]\|_2^2
 \asymp_d\sum_i \|[F_i,H]\|_2^2,\qquad H=H^* .
\tag{1}
$$
比较由实谱在 $[-1,1]$ 上的指数双 Lipschitz 性和实、虚部平方和得到。它们也给出 $\|d\mathcal L[\partial X]\|_{2\to2}\le C_d|\partial X|$。

以下在本节只用 $d=3$。取 $0<a<1/400$，$\epsilon=a/20$，$K=\lceil n^{1-a}\rceil$。任何满足 $\langle |X|^2\rangle\le Cn,\ \langle |p|^2\rangle\le Cn^3$ 的态（可带额外空间），在概率 $1-O(n^{-2\epsilon})$ 的集合上同时有
$$
 \mathcal E(P)\ge h\,\operatorname{rank} P
 \quad(K\le\operatorname{rank}P\le n/2),\qquad h=n^{-16a}.
\tag{2}
$$

这里详证三矩阵的变化。先要求 $|X|\le n^{1/2+\epsilon}$。在右奇异向量空间记 $H_*=\mathscr F^*\mathscr F=I-D_X^2$，以
$f(t)=\min((1-t)^{-1/2},n^a)$（$t=1$ 取 $n^a$）构造 $X'_i=F_i f(H_*)$。$X'_i$ 未必自伴，但 $X_i-X'_i$ 的秩至多 $2n^{1-2a+2\epsilon}=o(K)$，由 $C_X$ 的大奇异值数目可见，且 $|X'|\le |X|$。按标量 Lipschitz 常数有
$$
 \left(\sum_i\|[X_i',P]\|_2^2\right)^{1/2}\le C n^{3a}\sqrt{\mathcal E(P)} .
$$
确实 $[H_*,P]$ 由 $F_i,F_i^*$ 的对易子控制，$f$ 的 Lipschitz 常数至多 $n^{3a}$。若 (2) 失败，在跨块坐标中原 $X$ 离某个上述低秩修补至多 $C\sqrt k\,n^{-5a}$，$k=\operatorname{rank}P$。

沿用[偏 Fourier 估计](bulk-mixing.md)，位置容差放宽为 $C\sqrt k\,n^{-4a}$。这里跨块的实维数 $D=6k(n-k)\ge3nk$，每一固定跨块球的概率在总动量截断后至多 $(C n^{-4a+a/2+\epsilon})^D$。算符范数标架网格取 $c n^{-4a-a/2-\epsilon}$，对数基数至多 $(2(4a+a/2+\epsilon)+o(1))nk\log n$。修补矩阵在固定标架上的额外对数基数仍为 $o(nk\log n)$。因为 $3(4a-a/2-\epsilon)>2(4a+a/2+\epsilon)$，并集后仍得 (2)。总动量截断误差最后一次计入。

## 阻尼矩阵的定义

置 $\tau=n^{-72a}$，$L=1000\log(en)$，$c_0=19/20$。对 Hermitian $Y$ 定义实自伴超算符
$$
 \mathcal J_Y(H)=\operatorname{pr}_0[(YH+HY)/2],
 \qquad A_Y=\mathcal L/\tau+\mathcal J_Y
$$
作用于无迹 Hermitian 空间，其中 $\operatorname{pr}_0$ 为去迹。令 $Y(X)$ 是下式在所有 Hermitian 矩阵上的唯一极小点
$$
 \frac12\operatorname{Tr}Y^2+
    \frac1L\operatorname{Tr}_0\exp[L(c_0 I-A_Y)] .
\tag{3}
$$
严格凸、强制、Hessian 至少为单位，故有光滑且共轭协变的唯一解。记 $H_j$ 为 $A_Y$ 的实正交归一特征基，特征值 $\lambda_j$，$w_j=e^{L(c_0-\lambda_j)}$。一阶条件恰是
$$
 Y=\sum_j w_j H_j^2,\qquad M:=\operatorname{Tr}Y=\sum_j w_j .
\tag{4}
$$
特别是 $Y\ge0$。用 $Y=I$ 比较，$\operatorname{Tr}Y^2\le n+o(1)$，故 $M\le n+o(1)$ 且 $A_Y\ge(c_0-\log(n+1)/L)I\ge0.94 I$。同 (4) 将高于 $0.97$ 的特征值贡献按 $w_j,\lambda_j w_j$ 截尾，因维数小于 $n^2$，总和 $O(n^{-15})$。由 $\mathcal J_Y\ge0$ 得
$$
 \sum_j w_j\mathcal E(H_j)\le \tau(0.97M+O(n^{-15})).
\tag{5}
$$

对任意位置都有 $\|Y\|_{\rm op}\le C$。令 $v$ 为顶特征向量，$y=\|Y\|_{\rm op}$。把各特征方程右乘 $H_j$，按 $w_j$ 求和并取 $v$ 的实二次型。$\mathcal L$ 部分非负，因为
$$
 \sum_j w_j\|\Phi(H_j)v\|^2\le v^*\Phi(Y)v\le y,\qquad
 \sum_j w_j\|H_jv\|^2=y .
$$
$\mathcal J_Y$ 的左乘项给 $y^2/2$，右乘项非负，去迹误差最多
$$
 \frac1n\left(\sum_jw_j|\operatorname{Tr}(YH_j)|^2\right)^{1/2}\sqrt y
 \le \frac{\|Y\|_2}{n}\sqrt{M y}.
$$
所以
$$
 y^2/2\le0.97y+O(n^{-15})+\frac{\|Y\|_2}{n}\sqrt{M y}.
\tag{6}
$$
这先给绝对常数界。在下文证明 $M=O(K)$ 后，$\|Y\|_2^2\le y M$，由 (6) 还得 $y\le2$（充分大 $n$）。

## 为什么仅少数方向被选出

假定 (2) 成立。我们证明
$$
 M\le C K .
\tag{7}
$$
以下可设 $M>K$。对每个 $H_j$ 取本征值中位数 $m_j$，将 $H_j-m_j I$ 的正负部分平方按层集写成投影积分。以权 $w_j$ 组合，形成正测度 $\mu$，支在秩至多 $n/2$ 的非零投影上。其均值矩阵
$$
 D=\int P\,d\mu(P)=\sum_j w_j(H_j-m_j I)^2
$$
有 $M\le\operatorname{Tr}D\le3M$，且 $\|D\|_{\rm op}\le C$，因 $n m_j^2\le2$，$\operatorname{Tr}H_j=0$，并用 (4)、(6)。对单个 $H_j$，在本征基上按 $a_\ell$ 为任一正负部分的特征值，用
$|a_\ell^2-a_k^2|=|a_\ell-a_k|(a_\ell+a_k)$，对双随机边权作 Cauchy–Schwarz。得到积分的切口能至多 $C\sqrt{\mathcal E(H_j)}$。由 (5)
$$
 \int\mathcal E(P)d\mu(P)\le C M\sqrt{\tau}.
$$
故秩 $<K$ 的限制 $\mu_0$ 仍有 $M_0=\int\operatorname{rank}P\,d\mu_0\ge M/2$，因为 $\sqrt\tau/h=o(1)$。其均值矩阵 $D_0$ 满足 $0\le D_0\le D$。

若 $M_0/K$ 足够大，取强度为 $b\,d\mu_0$ 的 Poisson 样本，令 $S$ 是样本投影之和，取固定足够小的 $b>0$，$R=bM_0\le n/8$。这里的随机化仅用于解析存在证明。对 $T=\operatorname{Tr}S$，
$$
 \mathbb ET=R,\quad \operatorname{Var} T\le K R,\quad
 \mathbb E\operatorname{Tr}S^2=R+b^2\operatorname{Tr}D_0^2\le C R,\quad
 \mathbb E\sum_{P\ {\rm sampled}}\mathcal E(P)\le C R\sqrt\tau .
$$
这些等式来自按样本数条件化和 Poisson 的前两个阶乘矩。用 Chebyshev 和 Markov，存在一个样本使 $R/2\le T\le 2R$，$\operatorname{Tr}S^2\le C'R$，最后的能量和 $\le C'R\sqrt\tau$。于是 $\operatorname{rank}S\le T\le n/4$，且前 $K$ 个特征值之和至多 $\sqrt{K C' R}\le R/4$。

把采样投影横排成矩形矩阵 $W$，$WW^*=S$。将 $U$ 作用于左端，同一个 $U$ 的直和作用于右端。对矩形自伴膨胀取绝对值，标量 $|\cdot|$ 在 HS 中的 Lipschitz 常数为一，故
$$
 \mathcal E(\sqrt S)\le2\sum_{P\ {\rm sampled}}\mathcal E(P)\le C' R\sqrt\tau .
$$
对 $\sqrt S$ 作同样的层集估计，
$$
 \int_0^\infty\mathcal E(\mathbf1_{(t,\infty)}(S))\,dt
 \le C\sqrt{T\mathcal E(\sqrt S)}\le C' R\tau^{1/4}.
$$
另一方面，去掉层集秩小于 $K$ 的部分至多损失前 $K$ 个特征值的总面积，故 (2) 给左侧至少 $h R/4$。这与 $\tau^{1/4}/h=n^{-2a}\to0$ 矛盾，证明 (7)。这个步骤防止许多互相重叠的小秩弱方向合计覆盖整个色空间。

## 光滑性和检测性质

有全局界
$$
 \|dY[\partial X]\|_2\le C\sqrt L\,\tau^{-1}|\partial X| .
\tag{8}
$$
为证此式，记 $\mathcal Z=\exp[L(c_0 I-A_Y)]$。对 $\mathcal L/\tau$ 与 $\mathcal J_Y$ 所在的线性空间，指数项的 Hessian 为正双线性型
$$
 \mathcal B(R,S)=L\int_0^1\operatorname{Tr}_0(\mathcal Z^u R\mathcal Z^{1-u} S)\,du .
$$
在 $\mathcal Z$ 的本征基上用加权几何平均不超过算术平均，得
$\mathcal B(R,R)\le L\operatorname{Tr}_0\mathcal Z R^2$。微分 (3) 的驻点条件，以 $dY$ 检验，得到
$$
 \|dY\|_2^2+\mathcal B(\mathcal J_{dY},\mathcal J_{dY})
 =-\mathcal B(\mathcal J_{dY},d\mathcal L/\tau).
$$
对右侧 Cauchy–Schwarz。由 $\mathcal L=I-\Phi$ 的微分式、矩阵 $H_j$ 自伴及 (4)，
$$
 \sum_j w_j\|(d\mathcal L)H_j\|_2^2
 \le C\mathbb E\sum_j w_j\|H_j\,dU\|_2^2
 \le C\|Y\|_{\rm op}|\partial X|^2 .
$$
确实 $(dU)^*H_jU$ 与 $U^*H_j dU$ 互为伴随，$dU$ 的 HS 范数由输入控制。代入 (6) 的全局界即得 (8)，无维数乘子。

取固定光滑实函数 $f$，$0\le f\le1$，在 $(-\infty,1/10]$ 为零，在 $[1/5,\infty)$ 为一。令
$$
 B(X)=f(Y(X)).
$$
因此 $B$ 是共轭协变正收缩，导数满足 (8) 的同阶界。在 (2) 上 $\operatorname{rank} B\le C K$。为后用，可再乘以 $\operatorname{Tr}Y/K$ 的固定光滑截断（在 (7) 允许的范围为一，在两倍阈值以上为零）。该修改令秩界对一切位置成立。截断的导数用 (8) 和 $|\operatorname{Tr}dY|\le\sqrt n\,\|dY\|_2$ 估计，截断过渡区内 $\|f(Y)\|_2\le C\sqrt K$。故修改后的全局导数界为
$$
 \|dB[\partial X]\|_2\le C n^{a/2}\sqrt L\,\tau^{-1}|\partial X| .
\tag{9}
$$

由 $A_Y\ge0.94 I$，对任一非零正矩阵 $T$，若 $\operatorname{rank} T\le C K$ 且 $\mathcal E(T)\le0.01\tau\|T\|_2^2$，在 (2) 成立时有
$$
 \operatorname{Tr}(Y T^2)\ge 0.92\,\operatorname{Tr}T^2.
\tag{10}
$$
确实作用于 $T-(\operatorname{Tr}T)I/n$。去掉标量不改变能量，且标量部分的相对 HS 范数为 $O(\sqrt{K/n})$，用 $\|Y\|_{\rm op}\le 2$ 即得 (10)。该断言只对充分大 $n$ 使用。特别是 $T=P$ 为弱投影时，$P$ 在 $Y\ge1/5$ 方向至少有 $(0.92-0.2)/(2-0.2)=0.4$ 的平均重叠。

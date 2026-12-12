# 逐列约化与一致迹范数上界

**结论**　这是另一项纸面上界，直接使用非负性和随机标架的逐列条件分布。它对所有固定 $m$ 给出统一常数，并允许 $m$ 缓慢增加。在 [#63](../../problem.md) 中若 $4^{m_N}=o(N)$，则

$$
 \boxed{\quad \Delta_{N,m_N}
 \le 2\sqrt{1-2^{-1/4}}+o_{\Pr}(1).\quad}
 \tag{1}
$$

对固定 $m$ 还可将常数换为

$$
 c_m=2\sqrt{1-\left(\frac{1+2^{-1/(2(2m-1))}}{2}\right)^{2m-1}}.
 \tag{2}
$$

对 $m=1$ 使用[单项式上界](angular.md)更好。这里的常数都大于零，尚未达到原题。

## 单态的标架代价

取任意定宇称态，令 $d=2m<N$，$v_1,\ldots,v_d$ 为 $\mathbb R^N$ 中的 Haar 随机标架。以下在一个固定的 $2^m$ 维局部 Clifford 表示内用 $\beta_S$ 表示标准 Hermitian 单项式，$\tau_m=2^{-m}\operatorname{Tr}$，$F_S$ 为[纯度证明](purity.md)中的交替系数。令

$$
 A_j=\sum_{S\subseteq[j],\ |S|\ {\rm 偶}} F_S\beta_S .
$$

则 $A_1=I$，$A_d=2^m\rho$，其中 $\rho$ 是旋转后局部态。每个 $A_j$ 都半正定且 $\tau_m A_j=1$。可将已有列补全成标架，再对后续坐标的独立符号反转取平均。这些变换在局部矩阵代数上由酉共轭实现。也可直接使用偶次展开中对 $\beta_j$ 的共轭，它恰使含 $j$ 的偶次项反号。

给定前 $j-1$ 列，所有新系数 $F_{S\cup\{j\}}$ 是新列在剩余 $n_j=N-j+1$ 维空间中的实线性泛函，个数为 $2^{j-2}$。令 $t_j$ 为 $v_j$ 在它们的表示向量张成空间上的投影长度。若 $t_j>0$，用归一化后的这一投影替代 $v_j$，则所有新系数同时放大 $1/t_j$。该单位方向及其反号均允许，故

$$
 A_j=A_{j-1}+t_j B_j,\qquad
 -A_{j-1}\preceq B_j\preceq A_{j-1}.
 \tag{3}
$$

$t_j=0$ 时取 $B_j=0$。另有 $\beta_j A_{j-1}\beta_j=A_{j-1}$ 和 $\beta_j B_j\beta_j=-B_j$，其中 $\beta_j$ 指单个 Majorana。

置 $L_j=-\log(1-t_j^2)$，$L=\sum_{j=2}^d L_j$。在 $4^m=o(N)$ 下，充分大 $N$ 时所有 $t_j<1$ 几乎必然成立。固定 $0<c<1$。给定先前各列，$t_j^2$ 服从两个参数为 $r_j/2,(n_j-r_j)/2$ 的 Beta 分布，其中 $r_j\le2^{j-2}$ 是上述张成空间的维数。$r_j=0$ 时它恒为零。利用增大投影空间的单调性，将 $r_j$ 增至不小于它的最小偶数 $2l$。由 Beta 积分及 Gamma 函数递推，

$$
 \mathbb E\left[e^{cN L_j/2}\mid v_1,\ldots,v_{j-1}\right]
 \le \prod_{a=1}^{l}\frac{n_j-2a}{n_j-cN-2a}
 \le C_c^{\,2^{j-2}+1}.
$$

因为 $d+\max_j 2^{j-2}=o(N)$，分母一致有正的线性下界。逐列迭代并使用 $\sum_{j=2}^d(2^{j-2}+1)=o(N)$，得对固定 $b>0$

$$
 \limsup_N\frac1N\log\sup_\omega\Pr_U(L>b)\le-b/2.
 \tag{4}
$$

此处先对每个 $c<1$ 用 Markov 不等式，最后令 $c\uparrow1$。上述上确界涵盖所有定宇称输入态。

## 从代价到保真度

由 (3)，在 $A=A_{j-1}$ 可逆时有
$A_j=A^{1/2}(I+t_j C)A^{1/2}$，其中 $C=A^{-1/2}B_j A^{-1/2}$ 为 Hermitian 收缩且 $\beta_j C\beta_j=-C$。$A_1=I$ 和 $t_j<1$ 保证逐步可逆。令
$F(A)=\tau_m\sqrt A$，它是态 $2^{-m}A$ 相对最大混合态的根保真度。由迹范数支配迹及平方根的弦线下界，

$$
 \begin{aligned}
 F(A_j)
 &=2^{-m}\left\|\sqrt{I+t_j C}\sqrt A\right\|_1\\
 &\ge\tau_m(\sqrt{I+t_j C}\sqrt A)
 \ge \frac{\sqrt{1+t_j}+\sqrt{1-t_j}}2\,F(A).
 \end{aligned}
$$

最后一步用 $\tau_m(C\sqrt A)=0$，这由 $\beta_j$ 共轭得出。于是

$$
 F(A_d)^2\ge
 \prod_{j=2}^d \frac{1+\exp(-L_j/2)}{2}
 \ge \left(\frac{1+\exp(-L/(2(d-1)))}2\right)^{d-1}
 \ge e^{-L/4}.
 \tag{5}
$$

第二步用 $x\mapsto\log((1+e^{-x/2})/2)$ 的凸性，第三步用算术几何平均不等式。又有

$$
 \|\rho-2^{-m}I\|_1
 =\tau_m|(\sqrt{A_d}-I)(\sqrt{A_d}+I)|
 \le 2\sqrt{1-F(A_d)^2},
 \tag{6}
$$

直接在 $A_d$ 的本征基用 Cauchy–Schwarz 即可。由同一分解还得
$-\tau_m\log A_d\le L/2$，因为 $C$ 与 $-C$ 同谱，故 $\tau_m\log(I+t_jC)=\tfrac12\tau_m\log(I-t_j^2 C^2)\ge-L_j/2$，再用行列式乘法。

## 应用于全谱

对一个固定的简单谱样本，在所有 $2^{N/2-1}$ 个正宇称本征态上对 (4) 取并集。对任意 $b>\log2$，以趋一概率所有态同时满足 $L\le b$。再用[旋转不变性](angular.md)返回真实样本律。这里推回的是由 (5)、(6) 得到的局部态结论，无需将构造 $L$ 的辅助投影当作物理观测量。由 (5)、(6) 和 $b\downarrow\log2$ 得 (1)、(2)，空带概率见[独立矩估计](purity.md)。

这也给出对所有这些态一致的逆向相对熵上界
$D(2^{-m}I\Vert\rho)\le(\log2)/2+o_{\Pr}(1)$，其中用自然对数。$m$ 固定时，[纯度上界](purity.md)与这里的保真度上界可取较优者。两种方法都容许指数多个非热标签在方向上分散，故仍须利用精确的相互作用约束。

# 按列分组的高斯压缩与一次电荷代价

在[终止字](absorption.md)给出的等距 $W:\mathbb C^p\to\mathscr D$ 上有左协变性 $W(g\cdot x)=W(x)g^*$。这里 $x=(C,Z)$，按该文度量与正交分解。在选定的开集内
$$
 W^* dW[h]=0\quad (h\perp \operatorname{ran}O),\qquad
 \sum_{a} dW[h_a]^* dW[h_a]\le C_\theta p I ,
\tag{1}
$$
$a$ 为水平实正交基。本节把可分系数空间压缩到可支付熵代价的维数，并把实际梯度增量降到每个最高权 $C_\theta p j$，$j=\|\lambda\|_1/2$。这个界不含最高权二次矩。

## 一组指标

取 $M=8p$。用独立的圆复等方高斯线性泛函作随机矩阵 $L:\mathscr D\to\mathbb C^M$ 的 $M$ 行，每一行作用于任一确定 $v$ 时方差为 $\|v\|^2/M$。这是等距高斯过程的记号，在无限维不主张样本为有界线性泛函。令
$$
 A=L W,\qquad S=(A^* A)^{1/2},\qquad V=A S^{-1}.
$$
每个固定点 $A$ 是标准 $M\times p$ 高斯矩阵，几乎处处满列秩。$V$ 为等距，满足与 $W$ 相同的协变性。每个水平方向的 $B_a=L dW[h_a]$ 与 $A$ 独立，因为 (1) 给出所有交叉协方差为零，$B_a$ 之间可有相关性。正交分解为
$$
 dV[h_a]=V K_a+U_a,\qquad
 U_a=(I-VV^*) B_a S^{-1},\qquad
 S K_a+K_a S=V^*B_a-B_a^* V .
\tag{2}
$$
$K_a=V^*dV[h_a]$ 为反 Hermitian，后式将 $A=VS$ 的微分与其伴随相减即得。两者在给定 $A$ 后的均值为零。有
$$
 \mathbb E\sum_a U_a^*U_a\le C_\theta p I,\qquad
 \mathbb E\sum_a|\langle H,K_a\rangle_{\mathbb R}|^2
                    \le C_\theta\|H\|_2^2\quad(H\in\mathfrak u(p)).
\tag{3}
$$
第一式直接由 $\mathbb E\sum B_a^*B_a=\sum dW[h_a]^*dW[h_a]$ 和 $\mathbb E\|S^{-1}\|^2\le C$。第二式先给定 $A$，解 $S Q+Q S=H$，则 $\|Q\|_2\le\|S^{-1}\|\|H\|_2/2$。沿 $H$ 的配对等于 $VQ$ 与 $B_a$ 配对的两倍。对确定矩阵 $D$，由独立高斯行，
$$
 \sum_a\mathbb E|\operatorname{Tr}D^* B_a|^2
 =M^{-1}\operatorname{Tr}\left(D^*D\sum_a dW[h_a]^*dW[h_a]\right)
 \le C_\theta p\,\|D\|_2^2/M .
$$
取 $D=VQ$ 后再平均即得。

为说明小奇异值的统一性，固定单位 $v$ 有 $\Pr\{\|Av\|\le u\}\le(Cu)^{2M}$，由最大密度乘球体积得到。$\|A\|\le 1/u$ 时用网格 $u^2/2$ 的球网，基数至多 $(C/u^2)^{2p}$。补集由双球面固定网有概率 $\le e^{-c M/u^2}$（$u$ 足够小）。故对所有小 $u$，
$$
 \Pr\{\sigma_{\min}(A)<u\}\le (C u)^{12p}+e^{-c M/u^2}.
$$
负二阶矩甚至负四阶矩一致有界。

这些计算给出真实的随机 Sobolev 乘子。可先在 $\mathscr D$ 取正交基，部分和构造 $A$，对固定秩和任一紧子域在概率均方的局部任意阶 Sobolev 范数内收敛，因 $W$ 为光滑 Hilbert 值映射。故有局部光滑样本版本，协变性可由可数稠密集和连续性传递。极分解处可先将 $\sigma_{\min}(A)\le\epsilon$ 的区域截去，至 $2\epsilon$ 平滑过渡。所附梯度的平均平方至多 $C_{p,\mathrm{loc}}\epsilon^{-2}\Pr(\sigma_{\min}<2\epsilon)^{1/2}$，用导数四阶高斯矩即知它趋零。故 (2) 在弱导数意义成立，奇异集不会产生表面项。对一般输入通过紧支光滑逼近和 (3) 延拓。

## 最高权的分组

在输入表示的对偶指标上使用[第七批的恒等交织](../relative/transfer.md#交织与能量)，$\mu,\nu$ 为对偶最高权的正、负两部分配分，各有 $j$ 格。对每个配分，从左到右按每组恰好 $p$ 列分割，末组允许不足 $p$ 列，保留每列的全部格。第 $l$ 组配分为 $\mu_l$，有 $r_l$ 行、$j_l$ 格，$\mu=\sum_l\mu_l$ 逐行相加。对 $\nu$ 同样处理。取各组 Schur 模的张量积，再取其中最高权相加的 Cartan 分量，即包含所需的等距交织。具体地，各组最高向量的张量积是总最高向量。每组单独使用一个独立的上述 $L$，其内部所有格共用同一 $V$，负组使用 $\bar V$。这些映射同时作用于各组 Schur 子空间，其合成记为 $J_\lambda$。

在一组内，$\partial V$ 的像外部分按格相互正交，(3) 第一式给出梯度平方至多 $C_\theta p j_l$。像内部分是该组表示对 $K_a$ 的无穷小作用。用 (3) 第二式与包含中心的 $\mathfrak u(p)$ Casimir 比较，得同一量级，因为
$$
 \sum_i [(\mu_l)_i^2+(p+1-2i)(\mu_l)_i]
       \le 2p j_l .
$$
不同组的像内项在平方展开时取平均后为零，因相互独立且给定各 $A$ 后所有 $K_a$ 均值为零。该论证适用于任意纠缠指标向量，由张量积的其余因子均为等距。于是
$$
 \mathbb E\sum_a\|dJ_\lambda[h_a]v\|^2\le C_\theta p j\|v\|^2,\qquad
 \mathbb E\,J_\lambda^* dJ_\lambda[h_a]=0.
\tag{4}
$$
只有与轨道正交的微分需要此估计。

## 轨道导数的收支

写 $\mathscr F_p=\Lambda(\mathbb C^8\otimes\mathfrak{sl}_p)$，$dF$ 为该色表示的导数。设 $\psi$ 为 $\mathscr F_p\otimes V_\lambda^*$ 值协变函数，$\psi(g\cdot x)=(F(g)\otimes \lambda^*(g))\psi(x)$。令 $\tilde\psi=J_\lambda\psi$，则仅余 $F(g)$，共同的右标量作用也平凡，因为原有中心荷为零。对每个固定样本，输入和输出在轨道 $OK$ 处的导数分别为
$$
 (dF(K)+d\lambda^*(K))\psi,\qquad
 J_\lambda dF(K)\psi .
$$
因此竖直导数平方之差等于一个非正平方项加一个交叉项。这里不能分别将两个平方都用整个费米或外表示的 Casimir 估计。

设 $T_a$ 为全 $\mathfrak u(p)$ 的反 Hermitian 实正交基，$R=(O^*O)^{-1}=\mathcal R/2$。在轨道正交归一基 $O R^{1/2}T_a$ 求和，交叉算符（不计倍数和符号）为
$$
 \sum_a dF(T_a)\otimes d\lambda^*(R T_a).
\tag{5}
$$
其范数至多 $C_\theta p j$。证明时把第二因子嵌入 $2j$ 个基本及共轭基本指标，在每个指标分别估计。未施加 $R$ 的
$$
 \left\|\sum_a dF(T_a)\otimes T_a\right\|\le C p
$$
可直接由张量 Casimir 得出。$\mathscr F_p$ 中各 $U(p)$ 最高权 $\xi$ 的每个分量绝对值至多 $8(p-1)$，因为它是外代数中的一个权。与基本表示张量后，最高权按 Pieri 公式在允许的一行加一，故 Casimir 差为 $2\xi_i+p+2-2i=O(p)$，再减基本 Casimir $p$ 仍为 $O(p)$。共轭基本表示减一行同理。$R$ 在全复矩阵上完全正，故其任意放大在自伴输入上范数至多 $\|R(I)\|\le C_\theta$，由正序即可。共轭指标用 $T\mapsto\overline{R(\bar T)}$，仍完全正。各格求和并压回交织子空间就得 (5) 的所需界。

结合 (4)，在实际度量下有
$$
 \mathbb E|\nabla\tilde\psi|^2\le
      |\nabla\psi|^2+C_\theta p j|\psi|^2 .
\tag{6}
$$
这里保留整个轨道动能中原有的负平方，对大电荷的二次代价不再需要任何上界。这也是终止字联络选择正交投影的原因。

## 输出维数

若 $j>0$，单组的维数至多
$$
 \dim S_{\mu_l}(\mathbb C^M)
 \le \binom{M r_l+j_l-1}{j_l}.
$$
因为可在对称幂中用 $\mathbb C^{r_l}$ 作配对空间。$r_1\le p$，对 $l>1$ 有 $p r_l\le j_{l-1}$。因此 $\sum r_l\le p+j/p$。由对数二项式界和 Jensen，全部正、负组维数之积 $D_\lambda$ 满足
$$
 \log D_\lambda\le C j\log(e+p^2/j).
\tag{7}
$$
$j=0$ 取零。输入载体也有此界。对 $j$ 无上界的分布，平均代价至多 $C\bar j\log(e+p^2/\bar j)$，$\bar j=\mathbb E j$。给定 $j$ 的权数至多 $\binom{p+j-1}{j}^2$，标签 Shannon 熵至多再加 $\log(e(1+\bar j))$ 和同阶的平均代价。随机样本 $L$ 最后取概率混合，可由熵凹性直接处理，它没有变成需计维数的物理指标。

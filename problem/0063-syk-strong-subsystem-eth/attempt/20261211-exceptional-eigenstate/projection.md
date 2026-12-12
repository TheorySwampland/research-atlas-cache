# 随机标架的相干压缩与四次模型的超窄窗

**结论**　对固定 $d=2p$，任意预选的秩 $o(N^p)$ 子空间上，均匀正交标架产生的 $d$ 次 Majorana 乘积的压缩算符范数依概率趋零。允许次指数多个预选子空间同时成立。秩的幂次最优。结合四次高斯谱的正切口公式，在任意 $\delta_N D^2=o(N^2)$ 的能窗内，固定四次单项式同时在所有相干叠加上近似同一标量。这里 $D=2^{N/2-1}$。尚未证明这些标量本身在全带一致趋零。

## 从低秩收缩到四阶迹

用[题面约定](source.md)，在整个自旋空间写 $\Gamma_I$ 为有相位的 Hermitian Clifford 单项式。记 $\|\cdot\|_q$ 为未归一化 Schatten $q$ 范数。对固定 $s\ge0$ 定义

$$
 Y_s(X)=\sum_{|I|=s}\Gamma_I X\Gamma_I .
$$

对任意秩 $h$ 的正交投影 $P$，有

$$
 \|Y_s(P)\|_4\le C_s N^{s/2}\sqrt h.
\tag{1}
$$

**证明**　[通道估计](compression.md)中的向量化把 $Y_s$ 表成 $N$ 个对易对合 $U_i=\gamma_i\otimes\overline{\gamma_i}$ 的第 $s$ 个初等对称式。设 $K=\sum_i U_i$。若同时本征值的和为 $x$，该对称式为 $e_s(x)$，由生成多项式求导有

$$
 e_0=1,\quad e_1=x,\quad
 (s+1)e_{s+1}=x e_s-(N-s+1)e_{s-1}.
$$

故 $|e_s(x)|\le C_s(|x|+\sqrt N)^s$。对任意秩 $j\ge1$ 投影 $Q$，在 $|Q\rangle/\sqrt j$ 上的 $K$ 谱测度满足 $\Pr(|x|\ge y)\le 2j\exp(-y^2/(4N))$，见[通道估计 (5)](compression.md)。以 $y=2\sqrt{N\log(2j)}$ 分段积分，得到

$$
 \|Y_s(Q)\|_2\le C_s\sqrt j\,N^{s/2}(1+\log j)^{s/2}.
$$

将上式用在 $Y_s(P)$ 前 $j$ 个本征值的投影 $Q$ 上。按降序记本征值为 $\nu_j$，则

$$
 j\nu_j\le\operatorname{Tr} QY_s(P)
   =\operatorname{Tr} P Y_s(Q)\le\sqrt h\,\|Y_s(Q)\|_2 .
$$

由正性及 $\sum_{j\ge1}(1+\log j)^{2s}/j^2<\infty$ 得 (1)。这里把含对数的估计用在测试秩 $j$ 一侧，求四次幂后对数被可和级数吸收。

## 随机标架压缩

令 $U=(u_1,\ldots,u_d)$ 在实正交 $d$ 标架上均匀，$A(U)=\mathrm i^p\gamma(u_1)\cdots\gamma(u_d)$。对任意预选的秩 $h_1,h_2$ 正交投影 $P,Q$，

$$
 \boxed{\quad\mathbb E_U\|P A(U)Q\|_4^4\le C_d\,h_1 h_2/N^d.\quad}
\tag{2}
$$

**高斯展开。** 取独立标准实高斯列 $g_1,\ldots,g_d$，令

$$
 Z=\sum_{i_1,\ldots,i_d} C_{i_1\ldots i_d}\prod_{a=1}^d g_{a,i_a},
 \qquad
 C_{i_1\ldots i_d}=\mathbf1_{\text{下标互异}}\mathrm i^p
 P\gamma_{i_1}\cdots\gamma_{i_d}Q .
$$

这是乘积的交替多线性延拓。对正交列，其值就是 $P A(U)Q$，因为正交方向的 Majorana 两两反对易。对高斯列做 Gram–Schmidt，得到的标架与列体积独立，体积平方是自由度依次为 $N,N-1,\ldots,N-d+1$ 的独立卡方变量之积。因此

$$
 \mathbb E\|Z\|_4^4
 =\prod_{a=1}^d (N-a+1)(N-a+3)\cdot
    \mathbb E_U\|P A(U)Q\|_4^4.
\tag{3}
$$

**四阶矩。** 对一组同型矩形矩阵 $B_i$，以 $B_{\rm v},B_{\rm h}$ 表示将它们竖排、横排所得的矩阵。若 $\xi_i$ 独立标准实高斯，则

$$
 \mathbb E\Big\|\sum_i\xi_iB_i\Big\|_4^4
 \le \|B_{\rm v}\|_4^4+2\|B_{\rm h}\|_4^4 .
$$

Wick 配对中两项分别为 $\operatorname{Tr}(\sum B_i^\ast B_i)^2$ 和 $\operatorname{Tr}(\sum B_i B_i^\ast)^2$，余项为 $\sum_{ij}\operatorname{Tr}(B_i^\ast B_j)^2$，其绝对值由 $\sum_{ij}\|B_i^\ast B_j\|_2^2$ 控制，正是第二项。依次对每一高斯列条件化，得到

$$
 \mathbb E\|Z\|_4^4\le 3^d\max_{S\subseteq[d]}\|\mathcal C_S\|_4^4 .
$$

$\mathcal C_S$ 是以 $S$ 内下标作块行、其余下标作块列的系数矩阵，每一块为相应的 $C_{i_1\ldots i_d}$。各步竖排或横排恰将一个新下标并入块行或块列。

**估计系数矩阵。** 写 $s=|S|$。独立等概率将 $[N]$ 的每个元素放入红、蓝之一，保留块行中所有下标都红、块列中所有下标都蓝的块，其余置零。对非零块，保留概率为 $2^{-d}$，所以原矩阵是保留矩阵期望的 $2^d$ 倍。

固定着色。定义行算符 $L$，其各块为 $\gamma_{i_{a_1}}\cdots\gamma_{i_{a_s}}P$，$a_1<\cdots<a_s$ 枚举 $S$，只对全红且互异的元组取此值，其他块置零。相同地用蓝色、$S^c$ 与 $Q$ 定义 $R$。由于红蓝不交，保留矩阵恰为 $L^\ast R$ 乘一个仅依赖于 $S,d$ 的单位相位。又

$$
 0\le LL^\ast\le s!\,Y_s(P),\qquad
 0\le RR^\ast\le (d-s)!\,Y_{d-s}(Q).
$$

置 $B=LL^\ast$、$C=RR^\ast$，由迹的 Cauchy–Schwarz 及 (1)，

$$
 \|L^\ast R\|_4^4=\operatorname{Tr}(BCBC)
 \le\operatorname{Tr}(B^2 C^2)
 \le\|B\|_4^2\|C\|_4^2
 \le C_d N^d h_1 h_2 .
$$

空下标组也允许，此时使用 $Y_0(X)=X$。用范数凸性撤去着色，代入 (3)，即证 (2)。

**同时性与最优幂次。** 算符范数不超过 Schatten 四范数，所以若 $h_1h_2=o(N^d)$，则 $\mathbb E_U\|PA(U)Q\|_{\rm op}=o(1)$。此函数关于标架的 Frobenius 距离是 $\sqrt d$-Lipschitz，由逐项替换乘积因子即得。用[标架集中](multiplicity.md)及并集界，可对 $\exp(o(N))$ 个预选投影对同时取最大值，前提是上面的秩乘积条件一致成立。可以先看无序样本再选投影对，随后抽取独立标架。

特别地，$P=Q$ 时允许 $h=o(N^p)$。取宇称为 $(-1)^p$ 的任一单位向量 $\psi$，令 $P$ 投到正宇称子空间 $\operatorname{span}\{\Gamma_S\psi:|S|=p\}$，秩至多 $\binom Np$。每个标架上，最后 $p$ 个 Majorana 的乘积作用于 $\psi$ 给出一个此空间中的单位向量，$A(U)$ 把它送到前 $p$ 个因子的乘积作用于 $\psi$ 所得向量，至多差一个相位。故压缩范数恒为一。这个例子没有要求子空间与随机 Hamiltonian 有关。

## 四次谱窗内的一致标量性

回到 [#63](../../problem.md) 的正宇称空间和 $D=2^{N/2-1}$。设 $\delta=\delta_N\ge0$ 确定，$\delta D^2=o(N^2)$。对固定四次坐标 $A$，记 $a_i=\langle\psi_i,A\psi_i\rangle$。以 $P_I$ 表示连续谱序集 $I$ 的投影，$\operatorname{diam}\lambda_I$ 表示其能量直径。则

$$
 \boxed{\quad
 \max_{\substack{I\ \mathrm{连续}\\\operatorname{diam}\lambda_I\le\delta}}
 \ \max_{i\in I}\ \|P_I A P_I-a_i P_I\|_{\rm op}
 \xrightarrow{\Pr}0 .
 \quad}
\tag{4}
$$

此处即使在全谱上也成立。证明分开处理对角差与非对角部分。

**对角差。** 记 $b_i$ 为所有四次坐标期望组成的向量，$g_{ij}=\lambda_j-\lambda_i$，$j>i$，则 $\nabla g_{ij}=(b_j-b_i)/\sqrt M$，$M=\binom N4$。用 [reversal.md (5)](reversal.md) 的截断乘子，对 $g_{ij}$ 代替 $w_I$。因为它是四个前缀谱和的带符号之和，$\mathbb E|\Delta g_{ij}|\le4D$ 且 $\mathbb E g_{ij}\le4D$。故

$$
 \mathbb E\,\mathbf1_{g_{ij}\le\delta}\|b_j-b_i\|^2\le 8M\delta D.
$$

只看 $j-i$ 为二的幂的指标对。标记其中 $g_{ij}\le\delta$ 且 $\|b_j-b_i\|>N^{-2}$ 者的两个端点，数目期望至多 $16 N^4 M\delta D^2\log_2 D$。因此以趋一概率只有多项式多个标记。对这些端点使用[条件球面尾界](source.md)，其 $|a_i|$ 的最大值趋零。标记规则在 Majorana 旋转下不变，因为四次张量按正交表示变换。

任取 $g_{ij}\le\delta$ 的指标对。按 $j-i$ 的二进制展开从 $i$ 到 $j$ 作至多 $\log_2 D$ 次正向跳跃。每跳能差均至多 $\delta$。若沿途没有被标记的跳，则 $|a_j-a_i|\le N^{-2}\log_2 D$；否则只需从链首与链尾分别走到第一个遇见的标记端点。这就证明所有此类对角差同时趋零。这个步骤还适用于 $\delta D^2=\exp(o(N))$，只需把标记数上界换为次指数。

**非对角部分。** 令

$$
 T_{ij}=\frac1M\sum_{|S|=4}|\langle\psi_i,\Gamma_S\psi_j\rangle|^2 .
$$

对每个切口 $m$，由前缀谱和 $F_m=\sum_{i\le m}\lambda_i$ 的二次求导和高斯分部积分，

$$
 2\mathbb E\sum_{i\le m<j}\frac{T_{ij}}{g_{ij}}=-\mathbb E F_m\le D .
$$

可积性与单谱依据见 [bending.md](bending.md)。对所有切口求和，用四元组置换对称性得到

$$
 \mathbb E\sum_{i<j:\,g_{ij}\le\delta}(j-i)|A_{ij}|^2
 =\mathbb E\sum_{i<j:\,g_{ij}\le\delta}(j-i)T_{ij}
 \le \tfrac12\delta D^2 .
\tag{5}
$$

选整数 $h=o(N^2)$ 且 $\delta D^2/h\to0$，例如 $h=\lceil N\sqrt{1+\delta D^2}\rceil$。由 (5)，在 $g_{ij}\le\delta$、$j-i\ge h$ 处全部非对角元的平方和为 $o_{\Pr}(1)$。

对长度至多 $2h$、能量直径至多 $\delta$ 的每个连续谱序集 $B$，若 $\sum_{i<j\in B} M T_{ij}>N^{-2}$ 则将其标记。每对出现至多 $4h^2$ 次，故标记数期望至多 $2h^2N^2M\delta D^2$。依概率只需考虑多项式多个标记集。因规则旋转不变，对独立标架用 (2) 和同时性结论，再由系综不变性移回固定 $A$，得到所有标记集上的压缩范数同时趋零。去掉对角部分至多使范数翻倍。未标记集的非对角部分由 Hilbert–Schmidt 范数直接控制在 $\sqrt2/N$ 以内。

最后把任意满足 (4) 的 $I$ 分成连续长度 $h$ 的块，末块可短。非对角部分保留块主对角及相邻两条块带，每条带的算符范数都至多为前述短集上非对角部分的最大范数，因为同一带的各块具有互相正交的定义域和互相正交的值域。余项的谱序距离至少 $h$，由全局平方和控制。合并对角差，得到 (4)。

(4) 允许窗内所有相干叠加。其标量 $a_i$ 是窗内真实本征态的期望，尚未被证明一致趋零。该尺度远小于通常的平均能级间距。

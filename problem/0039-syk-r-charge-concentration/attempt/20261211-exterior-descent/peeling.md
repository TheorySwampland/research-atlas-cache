# 反例中的长乘积

下文把[子式](minor.md)和[零化子](socle.md)的限制同时用于一连串不同的分拆。$q$ 为奇数，仍用 $H_{d,r}$ 表示 $\Lambda^d\operatorname{Sym}^q U\otimes\operatorname{Sym}^r U$ 处的同调。外积与普通多项式相乘给同调的乘积。

## 从一次乘法到线性循环

以 $L_k\subset H_{k-1,1}$ 表示下式的一切值的张成空间

$$
\operatorname{Alt}_a\left(x_{a_1}\epsilon_{x_{a_2}Q_2}\cdots\epsilon_{x_{a_k}Q_k}\right)1 ,
\qquad Q_j\in\operatorname{Sym}^{q-1}U.
$$

其中 $L_1=U$。所列元素都是循环，因删去一个外槽立刻出现两个对称的 $x$。这种循环见 [Bruns–Conca–Römer 引理 3.4](https://arxiv.org/pdf/0902.2431#page=7)。以下对同调中一次乘法的结论来自本次尝试的几何分支。

**引理。** 若 $S_\lambda U\subset H_{a,s}$ 的一个副本位于一次乘法的像，令 $k=\ell(\lambda)$。则它位于

$$
L_k\cdot H_{a-k+1,s-1}.
\tag{1}
$$

若预先将一次乘法的源限制到 $U\otimes B$，其中 $B\subset H_{a,s-1}$ 为子表示，则末因子可以限制到 $B$ 的所有 $k-1$ 次槽收缩的张成空间。只需使用 $B$ 中形状为 $\lambda$ 删去一个可移角的部分。每个能在 (1) 中贡献的末因子分拆 $\nu$ 都可要求

$$
\ell(\nu)\le k,\qquad \nu_i\le\lambda_i-1\quad(1\le i\le k),
\tag{2}
$$

不存在的行长取零。

**证明。** 在 $k$ 维 $U$ 上评价。按 Pieri 规则分解一次乘法的源，先看其中一个 $U\otimes S_\rho U$，$\rho$ 是 $\lambda$ 删去第 $l$ 行的一个角。令 $C_k$ 是[正规序公式 (2)](minor.md)的主子式，$a_i=b_i=i$。它在每个 $k$ 维空间上的多项式不可约表示 $S_\eta$ 上都是标量 $c_\eta=\prod_{i=1}^k(\eta_i+k-i)$。理由是正规序下对 $a$ 交替化也使 $b$ 交替化，因为同时置换各对指标不改变不同位置的求和。故算子来自 $\det U\otimes(\det U)^*$，是等变的。标量按最高权算得。

对 $g\in S_\rho U$，在 $x_b g$ 上计算 $C_k$。若所有替换位置都在 $g$ 中，得到 $x_b C_k g$。其余项恰有一个位置落在新添的 $x_b$，给一个 $\delta_{b_j b}x_{a_j}$。这时其余 $k-1$ 个位置都须在不同外槽，落在普通多项式因子的项会因已有一个 $x_{a_j}$ 而在交替和内消失。故

$$
C_k(x_b g)-x_b C_k g
\in L_k\cdot\operatorname{span}\{\iota_{I_{k-1}}\cdots\iota_{I_1}g\}.
$$

这里把 $x_{a_j}$ 移到第一个位置，只改变交替和符号。外槽收缩与微分反对易，故等式在同调中有意义。令 $\sum_b x_b\otimes g_b$ 在源的 $\lambda$ 分量内，左侧之和是其乘积乘以

$$
c_\lambda-c_\rho=\prod_{i\ne l}(\lambda_i+k-i)>0 .
$$

由等变分裂，分开每个 $\rho$ 再求和就给出结论。由于 $L_k$ 的等变源含 $\det U$，Littlewood–Richardson 包含关系给出 (2)。在 $k$ 维证明的包含关系可回到稳定范围，因所有函子分裂且 $S_\lambda$ 在 $k$ 维未被删去。证毕。

## 必须至少有 $2q-2$ 个线性循环

**定理。** 固定奇数 $q\ge3$。若[首行界](veronese.md)存在反例，取最小的反例系数次数 $d$，取一个反例副本 $S_\lambda\subset H_{d,r}$，记 $N=\lambda_1$。则它在以下乘积像之和中

$$
L_{k_1} L_{k_2}\cdots L_{k_{2q-2}}
\cdot H_{d-\sum_i(k_i-1),\,r-2q+2},
\tag{3}
$$

其中 $k_1=\ell(\lambda)\ge k_2\ge\cdots\ge k_{2q-2}\ge1$。可要求每个中间因子的首行满足下文的限制。若只取前 $t$ 个线性循环，$1\le t\le2q-2$，还可将余因子限制在

$$
\mathfrak m^{q-1-\lfloor t/2\rfloor}H.
\tag{4}
$$

**证明。** 已知 $N=2r-q-1$ 且该副本被总收缩消去，所以按[子式定理](minor.md)必在 $\mathfrak m^{q-1}H$ 中。还可使用 $r\ge2q+1$。事实上 $p=N-r=r-q-1$，若 $p<q$，则[一般单射](incidence.md)直接使全系数多项式环上的核为零，与分拆对应矛盾。

从该副本开始，按 (1) 分解。在每一步保留能贡献的末因子类型，再对每个类型分别处理。写 $S_{\lambda^{(j)}}\subset H_{d_j,r_j}$ 为第 $j$ 次分解后的末因子，

$$
\lambda^{(0)}=\lambda,\qquad
k_j=\ell(\lambda^{(j-1)}),\quad
d_j=d_{j-1}-k_j+1,\quad r_j=r-j,\quad d_0=d.
$$

由 (2)，$N_j=\lambda^{(j)}_1\le N-j$，且 $k_j$ 不增。因 $k_1\ge2$，第一次以后均有 $d_j<d$，故 $N_j\ge2r_j-q$。特别地

$$
0\le N-j-N_j\le j-1,\qquad
G_j=2r_j+q-N_j\ge 2q+1-j.
\tag{5}
$$

按[物理零化子界 (4)](socle.md)，在系数次数严格小于 $d$ 且多项式次数为正时，若 $G_j\ge4$，则此处的整个该类型分量都在 $\mathfrak mH$。当 $j<2q-2$ 时总是如此，故可继续用 (1)。这就给出 (3)。这里每一步只需同调中的包含关系，前一乘积中的末因子可以换成像之和，不要求保留其原来的收缩代表。

进一步，对第 $t$ 步的余因子，只用普通乘一次变量的原像而暂不使用 (1)。每追溯一次，首行不增加，多项式次数少一，故 $G$ 至多减二。递归应用同一个零化子界，直至追溯 $q-1-\lfloor t/2\rfloor$ 次，得到 (4)。在最后一次追溯前 $G\ge4$ 且多项式次数为正，由 (5) 和 $r\ge2q+1$ 即得。证毕。

## 限制

定理把反例限制到长乘积的像。若在第 $2q-2$ 步余因子模 $\mathfrak m H$ 后非零，(5) 必取 $N_{2q-2}=N-2q+2$，因而每一步的首行都恰好少一。若该商为零仍可以继续用 (1)，不能先假设首行每步只减一。

[Bruns–Conca–Römer 定理 3.6](https://arxiv.org/pdf/0902.2431#page=8) 在特征零推出 $\mathfrak m^{q-1}(H_{1,1})^q=0$。这里的 $L_k$ 外次数为 $k-1$，不普遍等于一，而且 (4) 给的 $\mathfrak m$ 次数会下降。因此该文定理没有直接消去 (3)。要完成原题仍需排除这类乘积中的原始低首行副本。

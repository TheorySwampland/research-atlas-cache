# 全纯矩阵字的定量张成

本节解决一个在消去规范电荷时遇到的问题。若在同一组矩阵上让许多协变指标同时收缩，只有「一般点上线性张成」会留下一个无定量控制的最小奇异值。下面的下界对整个低振子数期望球成立，允许任意额外的向量分量。这里的复矩阵是振子 Bargmann 变量。

## 命题

置 $M=M_n(\mathbb C)$，用 Hilbert–Schmidt 范数。对 $Z=(Z_1,\ldots,Z_9)\in M^9$ 用概率测度

$$
d\gamma(Z)=(n/\pi)^{9n^2}e^{-n|Z|^2}dZ,\qquad
|Z|^2=\sum_i\operatorname{Tr}Z_i^*Z_i .
$$

以 $\mathcal W_D$ 表示至多 $D$ 个字母的所有字，包括取值为 $I_n$ 的空字。固定 $C_0>0$，允许 $-1/4\le h\le1/4$ 随 $n,b$ 变化。设 $F$ 是取值于 $(M^{\otimes b})^*\otimes K$ 的整全纯函数，$K$ 是任意有限维 Hilbert 空间，星号在张量空间上表示复线性对偶。假设

$$
\int\|F\|^2d\gamma=1,\qquad \int |Z|^2\|F\|^2d\gamma\le C_0 n .
\tag{1}
$$

令 $a=(1+h)/3,\ d=a-h=1-2a$。存在只依赖 $C_0$ 的常数 $C$，使充分大的 $n$ 对所有整数 $b\ge1$ 与
$D=\lceil C n^d\log^2 n\rceil$ 都有

$$
\sum_{w_1,\ldots,w_b\in\mathcal W_D}
\int\left\| F(Z)\big[w_1(Z)\otimes\cdots\otimes w_b(Z)\big]\right\|^2d\gamma
\ \ge\ \exp\{-C'(n^{1+2h}+b n^d\log^3 n)\}.
\tag{2}
$$

常数 $C'$ 也与 $h,b,K$ 无关。可将被积的全纯张量先沿任意等距嵌入的子空间作正交投影再收缩，只需将该投影写入 $F$ 的对偶变量，并要求所得有效张量满足 (1)。若左侧有项不在平方可积空间，按非负积分理解。实际应用中[谱带估计](spectral-band.md)保证可积。

## 全纯概率的平滑

记 $d\nu=\|F\|^2d\gamma$。以下把任意 $\nu$ 与独立的极小复高斯扰动后的 $\nu$ 比较。用单项式正交性，

$$
\sum_j\int\|\partial_j F\|^2d\gamma
=n\langle\mathcal N\rangle,\qquad
\langle\mathcal N\rangle=n\int |Z|^2\|F\|^2d\gamma-9n^2 ,
$$

其中 $\mathcal N$ 是总次数，$j$ 遍历复坐标。因此 $G=e^{-n|Z|^2/2}(n/\pi)^{9n^2/2}F$ 有 $\|\nabla_{\mathbb R}G\|_2\le C n^{3/2}$。平移 $\xi$ 对 $\|G\|^2$ 的 $L^1$ 改变至多 $2C n^{3/2}|\xi|$，由 Sobolev 平移不等式和 Cauchy–Schwarz 得到。若 $\xi$ 各分量为独立圆复高斯，$\mathbb E|\xi_j|^2=n^{-12}$，此改变的期望为 $O(n^{-7/2})$。故可以先对任意固定矩阵加该噪声证明典型性质，再把失败概率加 $o(1)$ 转回 $\nu$。

取 $R_0$ 足够大。由 (1) 及 Markov 不等式可把 $|Z|\le R_0\sqrt n$ 的失概率取在 $1/10$ 以下。接下来所说的高概率性质均指该球内的失败概率为 $o(1)$。平滑论证中的概率上界只在输出落在该球时使用算符范数界，不限制扰动前的矩阵。

## 八个矩阵对向量的作用

令 $Y=(Z_2,\ldots,Z_9)$。有绝对常数 $A$，使下列性质以高概率同时对 $Y,Y^*$ 成立。对每个 $1\le r\le n/2$，每一对子空间 $S,T\subset\mathbb C^n$，$\dim S=r,\ \dim T=s=r+\lfloor r/8\rfloor$，存在 $i$ 满足

$$
\|(I-P_T)Y_iP_S\|_{\rm op}\ge n^{-A}.
\tag{3}
$$

事实上，用列正交标架的 HS 网，网格取 $n^{-A-3}$。两个标架的网点对至多 $(C n^{A+4})^{2n(r+s)}$ 个，可由半径 $\sqrt n$ 球中的极大分离集得到。若 (3) 失败，在某个网点对所有八项均至多 $2n^{-A}$。对固定网点，扰动后的八个 $(n-s)\times r$ 矩阵块有独立方差 $n^{-12}$ 的圆复高斯坐标加确定均值。每坐标绝对值至多 $2n^{-A}$ 的概率至多 $4n^{-2A+12}$，故联合概率至多其 $8(n-s)r$ 次方。这里 $s\le9r/8$ 且 $n-s\ge7n/16$，从而 $8(n-s)r\ge 7nr/2> n(r+s)$。取例如 $A=100$，并和所有 $r$ 及取伴随两种情形作并集，得所称结论。

设 $\mathcal E(S)$ 是从 $S^{\oplus9}$ 到 $\mathbb C^n$ 的行算符 $[I,Y_1,\dots,Y_8]$ 限制。若 $r=\dim S\le n/2$，(3) 表明其第 $s+1$ 大奇异值至少 $n^{-A}$，否则前 $s$ 个左奇异向量的空间可取作 $T$。若 $r>n/2$，置 $l=n-r>0$，$j=\lceil 8l/9\rceil$。若 $\mathcal E(S)\mathcal E(S)^*$ 至少有 $j$ 个特征值小于 $n^{-2A}$，则相应的 $j$ 维空间 $U$ 满足所有 $\|P_S Y_i^*P_U\|_{\rm op}<n^{-A}$。在 (3) 的伴随版本中，把 $S^\perp$ 扩成维数 $\lfloor9j/8\rfloor\ge l$ 的空间作目标即可矛盾。这里 $j\le n/2$。故新的余维至多 $j-1<8l/9$。

从任一单位向量 $v$ 开始，令 $L_k$ 的列为长度至多 $k$ 的 $Y$ 字作用于 $v$ 的结果。$L_0L_0^*=P_{\mathbb Cv}$，且

$$
L_{k+1}L_{k+1}^*\ \ge\ \tfrac12\big(L_kL_k^*+\sum_iY_iL_kL_k^*Y_i^*\big).
$$

每一项的重数至多二。若 $L_kL_k^*\ge cP_S$，上述奇异值结论把下一下界更新为 $(c n^{-2A}/2)P_{S'}$，维数按前述规则增长。满维后无需继续增长。至多 $C\log n$ 步后，

$$
\sum_{|w|\le C\log n} w(Y)vv^*w(Y)^*
\ \ge\ e^{-C_1\log^2 n} I_n .
\tag{4}
$$

同一常数适用于 $Y^*$ 和所有 $v$。

## 第一矩阵的谱

在上述球内，还可要求 $Z_1$ 具有单谱，所有谱投影 $P_j$ 的算符范数至多 $n^{20}$，且不同特征值的间隔至少 $n^{-5}$。这些要求只删去 $o(1)$ 的 $\nu$ 概率。

对投影范数采用 [Banks、Kulkarni、Mukherjee、Srivastava 的伪谱面积方法](https://arxiv.org/abs/1906.11819)。这里给出所需粗界的推导。加独立小高斯后的矩阵 $B$ 几乎必然单谱。若 $\sigma_{\min}(B-zI)\le t$，某列到其余列的距离至多 $\sqrt n t$，取最小右奇异向量最大分量即知。条件于其余列，对单位法向投影，故

$$
\Pr\{\sigma_{\min}(B-zI)\le t\}\le n^{14}t^2 .
$$

对 $|z|<2R_0\sqrt n$ 积分并除以 $\pi t^2$。在每个单特征值附近，$(z-B)^{-1}=P_j/(z-\lambda_j)+O(1)$，故归一化面积的下极限至少是 $|\lambda_j|\le R_0\sqrt n$ 内所有 $\|P_j\|_{\rm op}^2$ 之和。Fatou 引理给该和的期望上界 $4R_0^2 n^{15}$，Markov 不等式和平滑比较即足够。

对间隔直接用复 Schur 换元 $Z_1=U(\operatorname{diag}\lambda+T)U^*$，$T$ 严格上三角。允许全部排列，归一化常数吸收排列数及对角相位。Lebesgue 测度的 Jacobian 正比于 $|\Delta(\lambda)|^2$，其中 $\Delta=\prod_{j<k}(\lambda_j-\lambda_k)$。这是因为在上三角标架中，下三角的 $(i,j)$ 微分由 $(\lambda_j-\lambda_i)(U^*dU)_{ij}$ 加上距离对角线更远的下三角微分组成，余下的上三角和对角微分有单位对角块。按下三角距离递减排序并取实 Jacobian 得到该式。严格上三角部分可连同对角相位一起积分。单谱上所有排序对应等权分支。

固定 $\lambda_j$ 外的全部 Schur 变量及 $Y$，记 $g=\Delta F$。条件测度正比于 $\|g\|^2 e^{-n|\lambda_j|^2}d^2\lambda_j$。一元 Bargmann 空间的单位范数函数满足 $\|g(z)\|^2e^{-n|z|^2}\le n/\pi$，此处单位范数相对于未归一化测度，由归一单项式与 Cauchy–Schwarz 直接得出。因而给定另一特征值，距离小于 $n^{-5}$ 的条件概率至多 $n^{-9}$。对所有对作并集即证。

## 构造近似秩一矩阵

称满足球约束、(3) 及以上谱条件的点为好点，其 $\nu$ 概率至少 $3/4$。置 $R=\max|\lambda_j|$，把一个最大模特征值记为 $\lambda_1$。本段要用一个多项式 $q$ 逼近一个秩一投影 $P$。对任意事先给定的常数 $B_0$ 可达

$$
\|q(Z_1')-P\|_{\rm HS}\le e^{-B_0\log^2 n},\quad
\deg q\le C n^d\log^2 n,\quad
\sum_l|q_l|\le e^{C n^d\log^3 n}.
\tag{5}
$$

$Z_1'$ 为下述原点或移位点的第一矩阵，$P$ 为它的一个代数谱投影，允许非正交。

* 若 $R>n^a$，取 $Z_1'=Z_1$。因 $\sum|\lambda_j|^2\le R_0^2 n$，除最大模者外，$|\lambda_j|\ge R/2$ 的指标集 $J$ 大小至多 $4R_0^2 n^{1-2a}$。取
  $$
  q(z)=(z/\lambda_1)^k \prod_{j\in J}\frac{z-\lambda_j}{\lambda_1-\lambda_j}.
  $$
  乘积系数的绝对和以及在 $|z|\le R/2$ 上的模均至多 $e^{C|J|\log n}$。$k=\lceil C'(|J|\log n+\log^2 n)\rceil$ 使其余谱值上的 $2^{-k}$ 足以支付上述代价及 $n$ 个投影的范数。该多项式在 $\lambda_1$ 取一，在 $J$ 上全零。
* 若 $R\le n^a$，在首位为 $\lambda_1$ 的 Schur 坐标中，令 $\lambda_1'=\lambda_1+t$，保持其余变量不变。取 $|t|=n^h$ 并使 $t$ 与 $\lambda_1$ 的夹角至多 $\pi/3$，若 $\lambda_1=0$ 可任选参考方向。这是整圆周的 $1/3$。于是 $|\lambda_1'|\ge R+n^h/2$。新矩阵仍是单谱，其投影范数有一致的多项式上界。为看出这点，写上三角矩阵为 $\left(\begin{smallmatrix}\lambda_1'&v\\0&C_*\end{smallmatrix}\right)$。下块各谱投影 $Q_j$ 是移位前原投影的右下角块，范数至多 $n^{20}$。新投影在 $j>1$ 时具有右下块 $Q_j$ 和右上块 $vQ_j/(\lambda_j-\lambda_1')$，其余块为零。这里 $\|v\|\le R_0\sqrt n$。余下首投影由单位减去这些投影之和得到。取 $q(z)=(z/\lambda'_1)^k$，$k=\lceil C'n^{a-h}\log^2 n\rceil$。非首谱值上的比至多 $R/(R+n^h/2)$，而系数绝对和至多 $(2n^{1/4})^k$，给出 (5)。

两种情形中常数都可统一。注意 $q$ 的系数可以因点而异，实际使用的是包含所有字的同一固定线性映射。

## 从点态估计到积分

把 $P$ 写成 $\sigma uv^*$，其中 $u,v$ 为单位向量，$\sigma\ge1$。由 (4)，以短字 $w,w'$ 取列 $w(Y)P w'(Y)$ 构成从系数空间到 $M$ 的线性映射，最小行奇异值至少 $e^{-C_1\log^2 n}$。这是两个向量系统的张量积，第二个用 $Y^*$ 的逆序字。短字数至多 $n^{C_2}$，算符范数至多 $(1+R_0\sqrt n)^{C_2\log n}$。故先取 $B_0$ 足够大，用 $q$ 替换 $P$ 的扰动范数小于上一奇异值下界的一半。每列按 (5) 展成长度至多 $D$ 的全矩阵字，系数矩阵的算符范数至多 $e^{C_3 n^d\log^3 n}$，由其 Frobenius 范数即可。由此

$$
\sum_{w\in\mathcal W_D}|w(Z')\rangle\langle w(Z')|
\ \ge\ \exp(-C_4 n^d\log^3 n)\, I_{M}.
\tag{6}
$$

记满足 (6) 的集合为 $\mathcal G$。只要证 $\nu(\mathcal G)\ge\exp(-C_5n^{1+2h})$，对 (6) 取 $b$ 次张量积并逐点作用于 $F(Z')$ 即得 (2)。

若高谱半径的好点已有概率 $1/4$，结论显然。否则低谱半径的好点至少占 $1/2$。用未排序的 Schur 坐标，首位恰好是最大模且处于后一好集的测度至少 $1/(2n)$。固定其余变量，在每个这样的起点定义整函数

$$
L(t)=e^{-n\overline{\lambda_1}t}g(\lambda_1+t).
$$

对 $\log\|L(t)\|^2$ 用次调和均值不等式，再分别在上述好弧及余弧用 Jensen 不等式。记 $f_*(z)=\|g(z)\|^2e^{-n|z|^2}$。指数因子抵消了含 $\lambda_1$ 的一次项，得到

$$
f_*(\lambda_1)\le e^{n^{1+2h}}\!
\left(3\int_{\rm good} f_*(\lambda_1+t)\frac{d\theta}{2\pi}\right)^{1/3}
\left(\tfrac32\int_{\rm rest} f_*(\lambda_1+t)\frac{d\theta}{2\pi}\right)^{2/3},
\qquad t=n^h e^{i\theta}.
$$

对上述起点及其余变量积分，用 Hölder 不等式把两个括号的积分拆开。在第一个积分中可把好弧的指标换为终点落在 $\mathcal G$ 的指标上界，第二个可直接去掉指标。固定角度，平移 $\lambda_1$ 的面积元不变，Vandermonde 已在 $g$ 内，故

$$
(2n)^{-1}\le e^{n^{1+2h}}(3\nu(\mathcal G))^{1/3}(3/2)^{2/3}.
$$

这证明所需积分下界。该步骤允许 $F$ 在位置、规范及额外分量上任意相关，避免了把底层独立复高斯矩阵的典型性质直接当成物理态的典型性质。

## 参照

[通用情形的量子 Wielandt 不等式](https://arxiv.org/abs/2301.08241)与此处的矩阵字长度有关。上面的证明需要带态权重的定量下界，未从概率一的张成直接推断该下界。

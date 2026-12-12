# 总收缩的核与 Capelli 子式

沿用[最小反例](primitive.md)的记号。在复数域上记 $A=\operatorname{Sym}^q U,\ S=\operatorname{Sym}U$，$H_{d,r}$ 为 $K_{d,r}=\Lambda^d A\otimes S_r$ 的 Koszul 同调。这里 $d$ 是原模型通用系数的次数，$r=N-p$ 是多项式因子的次数。用 $x_a$ 记 $U$ 的基，$X_I$ 记 $A$ 的单项式基。$D=\sum_I X_I\iota_I$，$\epsilon_Y$ 为 $Y\in A$ 在外因子上的左乘。所有乘积均为这个微分分次代数的乘积。对 $r$ 或 $d$ 为负的项取零。

称 $[f]\in H_{d,r}$ 为原始类，若 $\iota_I[f]=0$ 对每个 $I$ 成立。以下给出一个普遍的因子分解，推导来自本次尝试的几何分支。

**定理。** 设 $d>0$，原始类中有一个不可约副本 $S_\lambda U$。则 $\ell(\lambda)\ge2$。对每个 $2\le k\le\ell(\lambda)$，整个副本都在下列乘积的像中

$$
\boxed{\operatorname{Sym}^{q-1}U\cdot H_{k-1,1}\cdot H_{d-k+1,r-q}.}
\tag{1}
$$

特别地所有正外次数的原始类都在 $\mathfrak m^{q-1}H$ 中，被 $\mathfrak m$ 消去。无需另假设物理次数或维数的极值。最后一个因子只需取其模 $\mathfrak m H$ 的代表。定理本身不需要 $q$ 为奇数。

单行分拆已可在一维 $U$ 上检测，那里只有一个非零多项式作为 Koszul 生成元，同调在 $d>0$ 为零。这里用到多项式函子的分裂在评价下相容，与[等价证明](veronese.md)相同。余下证明 (1)。

## 子式的正规序

固定指标序列 $a_1,\ldots,a_k$ 和 $b_1,\ldots,b_k$。$\operatorname{Alt}_a$ 仅置换 $a$，带符号求和，不除以 $k!$。令 $E_{ab}$ 同时作用在所有张量位置上。取正规序乘积，即要求各 $E_{a_jb_j}$ 命中互不相同的字母位置。它对 $a$ 交替化后等于

$$
\mathcal D_{a,b}=\operatorname{Alt}_a
\prod_{j=1}^k\big(E_{a_jb_j}+(k-j)\delta_{a_j b_j}\big)
\tag{2}
$$

（因子从左到右按 $j$ 递增）。事实上对后 $k-1$ 项已作正规序，再左乘 $E_{a_1 b_1}$。若重复命中第 $j$ 项的位置，该位置的作用为 $\delta_{b_1a_j} E_{a_1 b_j}$。在交替和内交换 $a_1,a_j$，得到负的 $\delta_{b_1a_1}$ 乘后 $k-1$ 项的正规序。故重复位置的总贡献恰与 (2) 加入的第一项修正抵消，归纳即得。该计算先在张量幂上作，保持相应的对称和交替投影。特别地当 $a_j=b_j=j$ 时，(2) 在最高权向量上的值为

$$
\prod_{j=1}^k(\lambda_j+k-j).
\tag{3}
$$

因为非恒等置换最右的移动位置必给升算子。这个标量在 $k\le\ell(\lambda)$ 时非零。

在正规序里命中同一个 $X_I$ 槽的两个字母给出对相应 $a$ 对称的结果，故不贡献。命中多项式因子的两个字母也如此。记

$$
Q_j=\partial_{b_j} X_{I_j},\qquad Y_j=x_{a_j}Q_j,\qquad
e_j=\epsilon_{Y_j},\qquad i_j=\iota_{I_j}.
$$

对指标集 $B$，$e_B$ 按递增次序连乘，$i_B$ 按递减次序连乘。$\hat l=[k]\setminus\{l\}$。于是

$$
\mathcal D_{a,b} f =
\operatorname{Alt}_a\left(
\sum_{I_1,\ldots,I_k} e_{[k]} i_{[k]} f
+\sum_l\ \sum_{(I_j)_{j\ne l}}
 x_{a_l} e_{\hat l} i_{\hat l}\partial_{b_l} f
\right).
\tag{4}
$$

其中第一项全在不同外槽，第二项有一个普通多项式导数。外槽的缩并次序正是上述逆序，保证先抽出各被替换的槽再插回时符号不变。

## 原始类的恒等式

取 $f$ 的循环代表，选 $D h_I=\iota_I f$，令

$$
\Theta_{IJ}=\iota_I h_J+\iota_J h_I\in K_{d-1,r-q}.
$$

它是循环，因为 $D$ 与各 $\iota_I$ 反对易，而收缩彼此反对易。下面的等式取模边界，右侧各项本身都是循环。

$$
\boxed{\quad
\mathcal D_{a,b}f\ \equiv\
\sum_{I_1,\ldots,I_k}
 Q_1\big(\operatorname{Alt}_a x_{a_1}e_{\{2,\ldots,k\}}\big)
 i_{\{3,\ldots,k\}}\Theta_{I_1I_2}.
\quad}
\tag{5}
$$

这里带 $e$ 的括号视为作用在单位元上的外积。它的 $D$ 为零，因为每次删去一个外槽都会出现两个对称的 $x_{a_i}$。其双次数为 $(k-1,1)$。

核对 (5) 的符号。以下均在交替和内，省去各单项式基指标的求和。

* (4) 首项用 $i_1 f=D h_{I_1}$。把 $D$ 穿过其他收缩和外乘，再模掉边界，得到
  $$
  \sum_l(-1)^{l-1}Y_l e_{\hat l} i_{\{2,\ldots,k\}}h_{I_1}.
  $$
* (4) 第二项若 $l>1$，用
  $$
  i_1\partial_{b_l}f=D\partial_{b_l}h_{I_1}
  +\sum_{I_l}Q_l i_l h_{I_1}.
  $$
  $D$ 项向左穿过外乘产生的每个非边界项均有两个 $x_{a_i}$，故交替和为零。余下的 $i_l$ 向左穿过 $l-2$ 个收缩，得到 $(-1)^{l-2}Y_l e_{\hat l}i_{\{2,\ldots,k\}}h_{I_1}$，恰消去前一式中对应的项。
* $l=1$ 时改用 $i_2\partial_{b_1}f=D\partial_{b_1}h_{I_2}+\sum_{I_1}Q_1 i_1 h_{I_2}$。同理略去 $D$ 项，剩下 $Y_1 e_{\hat 1}i_{\{3,\ldots,k\}}i_1 h_{I_2}$。加上第一步留下的 $l=1$ 项即为 (5)。

由 (3)、(5) 以及乘积像的 $\operatorname{GL}(U)$ 不变性得到 (1)。最后，$D\epsilon_I+\epsilon_I D=X_I$ 给出 $\mathfrak m^q H=0$，所以原始类在零化子内且 (1) 中的末因子可模去 $\mathfrak m H$。

## 最小系数次数的限制

若[首行界](veronese.md)有反例，这次在固定 $q$ 的全部反例中先令 $d$ 最小，不要求同时达到[先前的极值](primitive.md)。设反例分拆 $\lambda$ 出现在 $H_{d,r}$，令 $N=\lambda_1$，$g=2r-q-N>0$。则

$$
d>0,\qquad 1\le g\le2,\qquad
g=2\ \Longrightarrow\ \lambda_1=\lambda_2.
\tag{6}
$$

事实上 $H_{0,r}=S_r/(\mathfrak m^q)_r$ 不会违反首行界。对最小 $d$ 的每个反例副本，总收缩必须为零。否则由 Pieri 规则在 $H_{d-1,r}$ 中已经有首行不超过 $N$ 的分拆。由定理，该副本被所有一次变量消去。

取 $\lambda$ 的任一可移角，记删去它所得的分拆为 $\mu$。[前驱公式](primitive.md)给出 $H_{d,r-1}$ 内的一个 $S_\mu U$ 副本，通过一次变量乘法非零地返回原副本。因此 $\mu$ 自己不可能再违反首行界，否则按上段已被一次变量消去。故 $N\ge\mu_1\ge2(r-1)-q$。若 $\lambda_1>\lambda_2$ 可以取第一行的角，使 $\mu_1=N-1$。这就给出 (6)。

还可直接用 (5) 约束最后一个因子。取 $k=\ell(\lambda)$，在 $k$ 维上评价，括号给一个行列式因子（来自 $a$ 的交替化）。因此存在某个 $\nu$ 出现在

$$
H_{d-k+1,r-q}/(\mathfrak m H)_{d-k+1,r-q},
\qquad
2r-3q\le\nu_1\le N-1 .
$$

下界来自 $d$ 的最小性，上界来自去掉行列式后剩下的是多项式表示，再用 Littlewood–Richardson 包含关系。这里尚未把上界加强为 $N-2q$，该加强若成立才会直接产生矛盾。以上均为必要条件，未排除全部反例。

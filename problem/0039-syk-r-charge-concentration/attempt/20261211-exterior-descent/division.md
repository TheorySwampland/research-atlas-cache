# 保持线性因子的映射与低秩误差

本次推导。以下论证来自 atlas-39 的几何分支。核心是同时计数图空间的坐标投影和交，再对次数保持的映射在两个副本之间调整内积。全篇的秩均为复数域上的普通线性秩。

## 定理

设 $\dim U=n$，$d,s\ge0$，$d+s\le n$。给定线性映射

$$
F:\Lambda^d U\longrightarrow\Lambda^{d+s} U.
$$

假设对一般 $v\in U$，从源中被 $v$ 整除的子空间到靶模 $v$ 的映射

$$
v\Lambda^{d-1} U\xrightarrow{F}\Lambda^{d+s}U
\longrightarrow\Lambda^{d+s}(U/\mathbb C v)
\tag{1}
$$

秩至多 $\delta$。则存在 $c\in\Lambda^s U$ 使

$$
\boxed{\operatorname{rank}(F-c\wedge-)
\le 2n^2\binom ns\,\delta.}
\tag{2}
$$

(1) 的秩等于 $x\mapsto vF(vx)$ 的秩，因而这个秩上界自动对所有 $v$ 成立。若 $d=0$，结论直接成立。下设 $d\ge1$。

## 同次数的情形

先设 $s=0$，写 $X=\Lambda^d U$，$a=\dim X$，$G=\{(x,Fx):x\in X\}\subset X\oplus X$。对任意选定的基令 $P_i$ 投影到含第 $i$ 个基向量的外积单项式，作用在两个副本上。置 $b=\binom{n-1}{d-1}$。由 (1) 有

$$
\dim(G\cap P_i(X\oplus X))\ge b-\delta .
$$

从两个副本的坐标泛函中选一组在 $G$ 上给出对偶基的 $a$ 个坐标，记 $a_i$ 为其中含 $i$ 的个数。坐标限制的单射性给 $a_i\ge b-\delta$，且 $\sum_i a_i=da=nb$。对指定的 $j$，可以先在含 $j$ 的坐标中取足所有独立者再补基，此时 $a_j=\dim P_j G$。因此

$$
b+\operatorname{rank}(P_j F(1-P_j))=\dim P_jG\le b+(n-1)\delta.
$$

第一项 $b$ 来自第一个副本，剩下是第一坐标为零的投影像。结合 (1)，$\operatorname{rank}[F,P_j]\le n\delta$。对角可逆矩阵 $g$ 的外幂是 $n$ 个 $I+(\lambda_j-1)P_j$ 的乘积。展开交换子，利用秩的次可加性，得

$$
\operatorname{rank}[F,\Lambda^d g]\le n^2\delta=:\epsilon .
\tag{3}
$$

基可任选，故 (3) 对可对角化的 $g$ 都成立，再由多项式子式和稠密性推广至 $\mathrm{GL}(U)$。

取一内积，以 $g$ 表示酉群的外幂表示。$X$ 上与所有此种 $g$ 对易的算子都是标量，因为对角酉群区分每个单项式，置换群在单项式间传递。记 $dg$ 为归一化 Haar 测度。对任意 $L\subset X$ 的正交投影 $P_L$，

$$
\int gP_Lg^*\,dg=\frac{\dim L}a I_X.
\tag{4}
$$

若 $F$ 有特征空间 $L$ 的维数 $b_0\ge a/2$，由 (3) 得 $\dim(L\cap gL)\ge b_0-\epsilon$。两个正交投影乘积的迹至少为交的维数。由 (4) 可得 $b_0^2/a\ge b_0-\epsilon$，即 $a-b_0\le2\epsilon$，结论成立。若 $\epsilon\ge a/2$，结论也直接成立。

余下情形满足 $\epsilon<a/2$ 且 $G\subset X\otimes\mathbb C^2$ 与任意 $X\otimes \ell$（$\ell$ 为直线）的交维数严格小于 $a/2$。取非零 $w\in\Lambda^a G$，极小化 $\|(1\otimes h)w\|$，$h\in\mathrm{SL}_2(\mathbb C)$，其中对 $w$ 使用诱导外幂。这个极小值存在。事实上，作奇异值分解，忽略左酉因子，剩下 $\operatorname{diag}(t,t^{-1})$（$t\ge1$）和右酉因子。对每个右酉因子，旋转后的 $G$ 在第一个副本的投影秩大于 $a/2$，故其行列式向量在第一个副本占据数大于 $a/2$ 的权空间上投影非零。由酉群紧性，这些正权部分的合计范数有一致正下界，故当 $t\to\infty$ 时目标趋于无穷。

记极小点的子空间为 $G'$，正交投影为 $P$。沿任意无迹 Hermitian 矩阵 $H$ 作用 $e^{tH}$，对行列式向量的对数范数求导得

$$
\operatorname{tr}(P(1\otimes H))=0.
$$

这是把 $G'$ 的正交基逐个求导相加。故 $P$ 在 $X$ 因子上的偏迹为 $(a/2) I_2$。按两个副本的矩阵块使用 (4) 的平均公式，得到 $\int(g\otimes1)P(g^*\otimes1)\,dg=I_{2a}/2$。但由 (3)，$G$ 与 $(g\otimes1)G$ 的交维数至少为 $a-\epsilon$。作用在第二因子上的可逆变换保持这个交维数。因此

$$
a-\epsilon\le\int\operatorname{tr}\!\left(P(g\otimes1)P(g^*\otimes1)\right)\,dg=a/2,
$$

矛盾。故同次数结论已证。

## 提高次数的情形

固定有序基。对指标集 $B$，$|B|=s$，记 $U_{B^c}$ 为其坐标补空间。从 $F$ 取映射 $F_B$，先限制到 $\Lambda^d U_{B^c}$，再读出形如 $e_B\wedge y$ 的分量，输出 $y\in\Lambda^d U_{B^c}$。对 $v\in U_{B^c}$，输出提取保留 $v$ 整除性，故 $F_B$ 满足 (1) 的同次数版本。取标量 $c_B$ 使 $\operatorname{rank}(F_B-c_B I)\le2(n-s)^2\delta$。令 $c=\sum c_B e_B$，$H=F-c\wedge-$，则每个 $H_B=F_B-c_B I$。

对任意次数差 $s>0$ 的映射 $H$，在其图中先选输出副本的对偶坐标再补基，必选中 $\operatorname{rank}H$ 个输出坐标。所有选中坐标中包含各基指标的次数之和为 $da+s\operatorname{rank}H$。而含 $i$ 的次数至多为 $\dim P_i\operatorname{graph}(H)=b+\operatorname{rank}H_{\{i\}}$。故

$$
s\operatorname{rank}H\le\sum_i\operatorname{rank}H_{\{i\}}.
$$

逐次应用，每个 $s$ 元集出现 $s!$ 次，次序仅影响符号。于是 $\operatorname{rank}H\le\sum_{|B|=s}\operatorname{rank}H_B$，给出 (2)。这个论证不要求不同 $B$ 的子矩阵有不交支撑。

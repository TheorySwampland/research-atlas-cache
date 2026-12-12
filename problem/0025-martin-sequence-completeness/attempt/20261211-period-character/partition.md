# 有标号的第一项决定全序列

本节证明一个有限的组合充分判据。原题删点图 $H$ 有 $2h$ 条边，生成树有 $h$ 条边。给边标号，记

$$
 \mathcal P(H)=\{A\subset E(H):A\text{ 和 }E(H)\setminus A\text{ 都是生成树}\}.
$$

由[树划分公式](source.md)，$|\mathcal P(H)|=2M_1(G)$。这里使用**集合本身**。若两个图各有一个删点图，边之间有双射使 $\mathcal P$ 相同，则全部 $M_r$ 相同，因而实周期也相同。

事实上这个结论的系数部分对任何二元拟阵成立。要求秩为 $h\ge1$，元素数 $2h$，每个非空真子集 $S$ 满足

$$
 2\operatorname{rank}(S)>|S| . \tag{1}
$$

将生成树换成基，$P_M=\sum_{A\ \text{为基}}x^A$，则整个序列

$$
 a_r(M)=[\prod x_e^r]P_M(x)^{2r}
$$

由有标号的互补基划分集合决定。对于原题图，(1) 来自删点图的严格基多面体内点条件，见[核重构](reconstruction.md)第二步。不同规模的图不会满足边双射这个前提。反向未作断言，一个实周期值也没有直接给出有标号的划分集合。

## 互补划分确实存在

还会用到这些划分的指示向量仿射张成整个 $\sum x_i=h$。以下给一个自足的拟阵交论证。记 $M^\vee$ 为对偶，考虑不等式

$$
 x\ge0,\quad x(E)=h,\qquad
 x(S)\le r_i(S)\quad(i=1,2)
$$

中 $r_1,r_2$ 分别为 $M,M^\vee$ 的秩函数。(1) 对对偶也成立，来自 $r_2(S)=|S|-h+r_1(E\setminus S)$。故全 $1/2$ 向量为严格相对内点。

在任一顶点，分别对两种秩函数取所有紧集，即达到等号的集合。同一族对交、并封闭，由秩的次模性得到。取每族的一条极大链，含空集与全集。任一紧集是该链相邻差块的并，否则先与某一级相交、再并上前一级就能在链中插入一个中间项。故链给出了所有紧约束的线性张成。零坐标另设为零即可。将链相邻作差，余下坐标的约束矩阵是两组分块指示行，每列在每组恰有一个一，常数列为整数。该矩阵的方子式只取 $0,\pm1$，有稀疏列时展开，否则上下两组的行和相同。顶点对应满列秩，故其坐标全为整数。由单元素约束又至多为一。所得恰为同时是两种拟阵的基的指示向量，也即互补划分。这证明了存在性与仿射张成。

## 化为主子式

取一个互补划分 $A,B$，用 $A$ 作基，把二元表示写成 $[I\mid U]$。因 $B$ 也是基，$U$ 可逆。构造

$$
 Q=\begin{pmatrix}
 0 & U\\
 U^{-1}&0
 \end{pmatrix}
 \quad\text{在 }\mathbb F_2\text{ 上}.
$$

对 $I\subset A,J\subset B$，$Q[I\cup J,I\cup J]$ 的行列式当 $|I|\ne |J|$ 时为零。否则等于

$$
 \det U[I,J]\;\det U^{-1}[J,I]
 =\det U[I,J]\;\det U[A\setminus I,B\setminus J].
$$

末式用互补子式公式和 $\det U=1$。这正是 $(A\setminus I)\cup J$ 属于 $\mathcal P$ 的指示数。所以只用 $\mathcal P$ 就知道 $Q$ 的全部主子式。

### 不可约性

给定非空真子集 $S$，记 $a=|S\cap A|,b=|S\cap B|$，$T=E\setminus S$。把 $U$ 的行列均按 $S,T$ 排序，写为

$$
 U=\begin{pmatrix}L&X\\Y&R\end{pmatrix}.
$$

则

$$
 \operatorname{rank}Q[S,T]=2\operatorname{rank}X+b-a
 =2r_1(T)-|T|,
 \qquad
 \operatorname{rank}Q[T,S]=2\operatorname{rank}Y+a-b
 =2r_1(S)-|S|. \tag{2}
$$

事实上 $U^{-1}[B\cap S,A\cap T]$ 的核维数等于 $X$ 的核维数，因为 $U$ 把 $T$ 列空间中使 $S$ 行为零的向量双射到相应的 $T$ 行空间中的核。故其秩为 $\operatorname{rank}X+b-a$。另 $r_1(T)=h-a+\operatorname{rank}X$。反向相同。由 (1)，这两个矩阵均非零，因此 $Q$ 的有向支撑图强连通。

## 主子式等价定理

这里使用 [Chatterjee、Ghosh、Gurjar、Raj 的定理 1.1](https://arxiv.org/pdf/2410.01961#page=3)，另有 [STOC 2025 版本](https://doi.org/10.1145/3717823.3718146)。该定理适用于任意域。两个不可约矩阵的全部对应主子式相同，当且仅当可由有限次割转置和对角相似、整体转置互达。在 $\mathbb F_2$ 上对角相似为恒等。所用的割转置要求两侧都至少有两个指标，两个非对角块的秩均为一，操作为

$$
 \begin{pmatrix}M&p q^{\mathsf T}\\ u v^{\mathsf T}&N\end{pmatrix}
 \longmapsto
 \begin{pmatrix}M&p u^{\mathsf T}\\ q v^{\mathsf T}&N^{\mathsf T}\end{pmatrix}.
$$

这里要额外证明每一步都保持所需的结构与系数。一般矩阵的主子式定理本身没有该推论。

### 单次割转置

由 (2)，若两块秩都为一，则 $\operatorname{rank}X+\operatorname{rank}Y=1$。交换两侧后可取 $X=0,Y=u v^{\mathsf T},b=a+1$。交换两侧后执行的割转置和原操作只差整体转置，整体转置把 $U$ 换成 $U^{-\mathsf T}$，即对偶拟阵的基底矩阵，显然保持 $a_r$。

现令 $|B\cap T|=t$，故 $|A\cap T|=t+1$。有

$$
 U=\begin{pmatrix}L&0\\u v^{\mathsf T}&R\end{pmatrix},
 \qquad
 L_+=\begin{pmatrix}L\\v^{\mathsf T}\end{pmatrix},\qquad
 R_+=\begin{pmatrix}u&R\end{pmatrix}.
$$

$L_+,R_+$ 分别为 $a+1,t+1$ 阶可逆阵，由 $U$ 可逆即得。写

$$
 L_+^{-1}=(W\ \ p),\qquad
 R_+^{-1}=\begin{pmatrix}q^{\mathsf T}\\ Z\end{pmatrix}.
$$

直接相乘，

$$
 U^{-1}=\begin{pmatrix}W&p q^{\mathsf T}\\0&Z\end{pmatrix}.
$$

在 $Q$ 中，$S$ 到 $T$ 的非零块仅为从 $B\cap S$ 到 $A\cap T$ 的 $p q^{\mathsf T}$，逆向仅为 $u v^{\mathsf T}$。所以割转置后的矩阵仍为同一二部型，新的两块是

$$
 U'=\begin{pmatrix}L&0\\q v^{\mathsf T}&Z^{\mathsf T}\end{pmatrix},
 \qquad
 (U')^{-1}=\begin{pmatrix}W&p u^{\mathsf T}\\0&R^{\mathsf T}\end{pmatrix}.
$$

相当于保持 $L_+$，把 $R_+$ 换成 $R_+^{-\mathsf T}$。这两个式子也验证了后续每一步仍可应用同一计算。具体地，每次割转置保留主子式，故也保留互补划分集合。若某一非空真子集的两倍秩至多等于其大小，则互补划分的两边只能各取这个子集的一半，与已证的仿射张成矛盾。故中间矩阵仍满足 (1)，由 (2) 仍不可约。

### 平衡的二和

取左右两个带一个额外元素 $*$ 的拟阵，基底形式分别为 $[I\mid L_+]$ 和 $[I\mid R_+]$。左侧的 $*$ 为最后一个基元素，右侧的 $*$ 为第一个非基元素。写它们的普通整数基多项式为

$$
 P_S=x_* C+D,\qquad P_T=x_* F+H .
$$

原拟阵的基多项式恰为 $P_M=C H+D F$。确实一个基在 $S$ 中至少取 $a$ 个元素才有满行秩，至多取 $a+1$ 个，因为通到另一块的矩阵秩一。取 $a$ 个时它们在上方 $a$ 行满秩，$T$ 中各列须构成下方整块的一组基，得到 $C H$。取 $a+1$ 个时它们要在上方 $a$ 行和下方的 $u$ 方向合起来满秩，$T$ 中各列补上 $u$ 后构成下方基，得到 $D F$。这是拟阵二和的直接表达。

由于 $|S|=2a+1, |T|=2t+1$，取 $P_M^{2r}$ 的全对角时，恰须各选 $r$ 次 $CH,DF$，所以

$$
 a_r(M)
 =\binom{2r}r [x_S^r]C^r D^r [x_T^r]F^r H^r
 =\frac{a_r(M_S)a_r(M_T)}{\binom{2r}r}. \tag{3}
$$

此处 $[x_S^r]$ 表示 $S$ 的每一坐标各 $r$ 次。割转置把右侧带 $*$ 的拟阵换成对偶，因为 $[I\mid R_+^{-\mathsf T}]$ 与 $[I\mid R_+]$ 正交。对偶把基多项式换为 $\prod x_e P(1/x)$，不改全对角系数。故 (3) 不变。整个推导对二元拟阵成立，中间对象无需有图实现。

综上，主子式等价定理的每一步都保持所有 $a_r$。回到图，$m=2h$ 固定，乘 $(r!)^m/(2r)!$ 即得原始 Martin 序列的结论。

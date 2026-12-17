# Ising IV　从临界格点自旋关联提取 CFT 数据

* **目标**　只测原格点上的自旋，求磁场标度维数 $\Delta_\sigma$、应力二点系数 $C_T$ 和分离三应力关联的结构系数 $n_B,n_F$。
* **路线**　用二自旋关联比确定维数，用四自旋关联消掉格点应力的未知倍数，用两种六自旋关联区分三点结构。所有读数使用同一个临界态和同一个正整数 $n$。
* **状态**　独立选题与手算推导。磁维数和 $C_T$ 已有本机 Lean 证明，六自旋反解仍是数学稿。[声明与依赖](scope.md) 区分现有题面和建议的分题。
* **一句话结论**　六个原格期望 $q_n,q_{2n},A_n,M_n,X_n,Y_n$ 的极限组合同时给出上述四个数，无须输入磁场或应力张量的格点定标常数。

**Ising III** 研究哪一个格点张量实现连续应力，证明 Ward 恒等式、分离混合关联及其归一化。**Ising IV** 研究如何从原格上有限个自旋的关联读出同一 CFT 的数据。$C_T$ 在 III 中由 $\langle TT\rangle$ 定义，IV 给出测量它的公式。单独提取 $\Delta_\sigma$ 只用 Ising II。

## 一组格点测量

固定三维单位最近邻、零场、$\beta_c$ 的任一无限体积自由态 $\nu$，记自旋为 $s_x$，普通期望为 $\mathbb{E}_\nu$。用坐标单位向量 $e_i$，取

$$
\begin{aligned}
P_i(x)&=\tfrac{1}{2}s_x(s_{x+e_i}+s_{x-e_i}),\\
J&=P_1-P_2,\qquad D=P_3-\tfrac{1}{2}(P_1+P_2).
\end{aligned}
$$

三个竖直排列的位置 $-ne_3,0,ne_3$ 用下标 $-,0,+$ 表示。

| 至多使用 | 期望 | 读出的数据 |
| --- | --- | --- |
| 二自旋 | $q_n=\mathbb{E}_\nu[s_0s_{ne_1}]$ 及 $q_{2n}$ | $\Delta_\sigma$ |
| 四自旋 | $A_n=\mathbb{E}_\nu[J_0J_+]$，$M_n=\mathbb{E}_\nu[J_0s_{ne_1}s_{-ne_1}]$ | $C_T$ 和单位二点规范下的 $\sigma\sigma T$ 系数 |
| 六自旋 | $X_n=\mathbb{E}_\nu[D_-D_0D_+]$，$Y_n=\mathbb{E}_\nu[J_-D_0J_+]$ | $n_B,n_F$ |

各行列出新增的测量。六自旋反解可省略 $A_n$。表中计数指每一项至多相乘几个格点自旋，不涉及重复采样的次数。

## 共同结论

取 Ising II 给出的同一归一化磁场，$\langle \sigma(x)\sigma(y)\rangle=\lvert x-y\rvert^{-2\Delta_\sigma}$。取 Ising III 单位平移荷下的同一应力张量 $T$。其二点按 [应力单位](../20261216-stress-observable/ATTEMPT.md#共同单位) 定义 $C_T$，三点按 [实标量和 Majorana 基底](../20261216-stress-observable/structure.md#自由结构的单位) 定义 $n_B,n_F$。令

$$
d_n=\frac{\log(q_n/q_{2n})}{2\log 2},\qquad
g_n=\frac{3d_n q_{2n}}{\pi M_n},\qquad S=4\pi.
$$

从充分大整数起 $q_n,q_{2n},A_n,M_n$ 都严格为正。沿全部整数 $n\to\infty$，

$$
\boxed{\begin{aligned}
d_n&\longrightarrow\Delta_\sigma,\\
\tfrac{1}{2}g_n^2 A_n&\longrightarrow C_T,\\
\frac{256S^3}{3240}g_n^3
\begin{pmatrix}16X_n-60Y_n\\75Y_n-14X_n\end{pmatrix}
&\longrightarrow \begin{pmatrix}n_B\\n_F\end{pmatrix}.
\end{aligned}}
\tag{1}
$$

[二、四自旋推导](measurement.md) 给出第一、二行。[六自旋推导](../20261216-stress-observable/three-point.md) 给出第三行，代入 $g_n$ 后常数为 $2048/15$。两种六自旋测量确定整个分离 $\langle TTT\rangle$。由 [伸缩荷关系](../20261216-stress-observable/structure.md#伸缩荷的校验)，

$$
n_B+n_F=C_T/C_T^{\mathrm{free}},\qquad C_T^{\mathrm{free}}=\frac{3}{2S^2}.
$$

所以在 $\Delta_\sigma,C_T$ 之外，三点只增加一个独立数，例如 $n_F/(n_B+n_F)$。若允许测到六自旋，还可 [只用应力的自关联确定应力单位](shear.md)，并对 $\Delta_\sigma$ 作一次不含对数的交叉测量。

## 任意分离混合关联

在上述二、四自旋测量上，[再加一种方格的四自旋关联](kernel.md)，就能用纯格点测量同时校准磁场和应力张量的五个分量。此后可从相应点的格点关联恢复任意分离的磁场与应力混合核。这个推论不依赖应力三点的结构分解。

## 分题边界

每个有限 $n$ 的测量所需数据都来自原格模型。连续场只负责识别极限代表的物理量。本文不假定 $n^{2\Delta_\sigma}q_n$ 趋于非零常数，不给出有限 $n$ 误差或数值估计。三点限于互异位置。这里的测量对象和待补的证明均见 [分题说明](scope.md)。

[有理数复算](check.py) 可在当前目录用 `uv run python check.py` 运行，检查两种定标、各项常数和交叉关系。极限证明见各页。

# 以平均绝对磁化选择全场

取[题面](../../../problem.md)的最近邻、单位耦合、精确临界、零场、三维无限格自由态。令 $\mathcal P=C_c^\infty(\mathbb R^3)_+\setminus\{0\}$，只用实窗。对全体正实格距写
$$
 M_a(f)=a^3\sum_{z\in\mathbb Z^3}\sigma_z f(az),\qquad
 A_a(f)=E|M_a(f)|,\qquad Z_a(f)=\|M_a(f)\|_2 .
$$
每个固定正窗在充分小格距下都有正读数。以下 C 指[全格距唯一性](../ATTEMPT.md)的场律及混合矩命题，正倍数允许随极限而异。

## 判据

$$
 \boxed{\quad \mathrm C\quad\Longleftrightarrow\quad
       \forall f,g\in\mathcal P,\quad
       \lim_{a\downarrow0} A_a(f)/A_a(g)\ \text{存在}.\quad}            \tag{1}
$$

右端也可以只问每对 $f,g$ 除至多一个 $c>0$ 外，$A_a(f)-A_a(cg)$ 是否最终严格定号。若上、下极限不同，其间每一个 $c$ 都会见到反复逆序。还可以只比较一个固定开球内支撑的窗，因为共同放大支撑等于换实格距。任意给定的可数稠密正窗族已够，稠密可用逐紧支撑的光滑拓扑。

当要求不带慢变因子的纯幂收敛时，精确版本为
$$
 \boxed{\quad
 a^{-\Delta}M_a\ \text{对某个实数 $\Delta$ 依律及全部混合矩收敛到非零场}
 \quad\Longleftrightarrow\quad
 \forall f\in\mathcal P,\quad A_a(f)\sim C_f a^{\Delta_f},\quad 0<C_f<\infty .
 \quad}                                                            \tag{2}
$$
右端各指数自动相同。(2) 不声明指数严格在题定区间内，也未给出共形协变。

## 格点输入与紧性

正相关、平移不变及 Wick 配对上盖给出
$$
 3^{-1/2}Z_a(f)\le A_a(f)\le Z_a(f),\qquad
 E|M_a(h)|^{2m}\le(2m-1)!!\,Z_a(|h|)^{2m}.                           \tag{3}
$$
第一式用于 $f\in\mathcal P$，由 $\|U\|_2^3\le\|U\|_1\|U\|_4^2$ 得到。第二式允许实 Schwartz 窗 $h$，$|h|$ 只用于格点和。由 FKG，若 $0\le f\le g$，取 $\operatorname{sgn}0=0$，则
$$
 A_a(g)\ge E[M_a(g)\operatorname{sgn}M_a(f)]
 \ge A_a(f).
$$
因此 $A_a$ 在正锥上保序，且是正齐次凸泛函。

固定 $p\in\mathcal P$。在 $p$ 的正平台内取一小格盒，平移铺满原格。由协方差非负，以常数乘 $Z_a(p)$ 控制每盒的 $a^3$ 倍格点和的二范数。乘上各盒测试函数的绝对上确界再求和，得到
$$
 \frac{Z_a(|h|)}{A_a(p)}\le C_p\sup_x (1+|x|)^5|h(x)|.
$$
交换正窗角色即得 $A_a(f)\asymp_{f,p} A_a(p)$。还得到 $A_a/A_a(p)$ 对测试窗的一致连续控制，证明稠密族版本。用实 Hermite 基按足够高次数的负幂加权，所得序列二范数的二次矩一致有界，因为基函数的上述半范数至多多项式增长。再降一次权，原来的有界球相对紧。该空间连续嵌入 Schwartz 强对偶。因此 $M_a/A_a(p)$ 沿任意趋零格距列可再取弱收敛子列，(3) 使固定混合矩与绝对一阶矩也收敛。可对照[同题的格点矩界与紧性证明](../../20261211-critical-magnetic-path/paper/field.tex)。极限平移不变，因为任一固定平移都可用格平移逼近，余项由测试窗半范数控制。

若 $b_jM_{a_j}/A_{a_j}(p)$ 有非零弱极限，$b_j>0$，则 $b_j$ 最终位于紧正区间。趋零的子列由紧性迫使极限为零，趋无穷的子列由 (3) 和 Paley–Zygmund 在 $p$ 处破坏紧性。于是 C 必使所有上述子列场同律，因为它们的 $p$ 窗一阶绝对矩都是一。反之，同律给全格距收敛，且抽 $b_j$ 的正有限聚点便得到任意单位下的唯一性。至此得 (1) 的必要性。用于 (2) 的纯幂场若有非零全极限，前述比较及紧性也保证各正窗的极限绝对矩严格为正。反向在 (1) 得证后由 $A_a(f)\asymp A_a(p)$ 和换单位立即得到。

## 从一个绝对矩泛函恢复场律

假设 (1) 右端成立，取任意两枚 $A_a(p)$ 单位下的子列场 $X,Y$。它们满足
$$
 E|X(f)|=E|Y(f)|=m(f),\qquad f\in\mathcal P .                     \tag{4}
$$
一般的有限维随机向量即使在所有方向都有相同的一阶绝对矩，仍可能不同律。这里需要构造许多渐近独立的平移副本。

### 只用红外界得到稀疏副本

令 $D_b f(x)=b^{-3}f(x/b)$。由 $M_a(D_bf)=M_{a/b}(f)$，有
$$
 \rho(b):=m(D_b p)=\lim_{a\downarrow0}\frac{A_{a/b}(p)}{A_a(p)},
 \qquad m(D_b f)=\rho(b)m(f).
$$
$\rho$ 正、连续、乘法，故为 $b^{-\Delta}$。对包含 $p$ 支撑的格盒用[临界盒易感率上界与下界](https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L246-L289)及正平台内盒的配对计数，得 $ca\le A_a(p)\le C a^{1/2}$。沿二幂格距取对数平均即得 $1/2\le\Delta\le1$。本步只需要 $\Delta>0$。

对固定 $f\in\mathcal P$，取 $L^3$ 个整数平移 $f_i(x)=f(x-i)$，$i\in\{1,\ldots,L\}^3$。有 $0\le\sum_i f_i\le C_f L^3D_L h$，其中 $h\in\mathcal P$ 固定，在足够大的盒上等于一。对 $T=X,Y$，(3)、(4) 给
$$
 L^{-6}\sum_{i,j} E[T(f_i)T(f_j)]
 \le 3L^{-6}m\Big(\sum_i f_i\Big)^2\le C_f L^{-2\Delta}.             \tag{5}
$$
每项非负。固定 $k$，从中不放回均匀抽取 $k$ 个位置，两场所有非对角协方差之和的期望为 $O_f(k^2 L^{-2\Delta})$。故可取同一套位置使这些协方差同时趋零。若另要求最小间距趋于无穷，随机位置有两点相距小于 $L^{1/2}$ 的概率为 $O(k^2 L^{-3/2})$，也可排除。

这里不需预设任意切线的均匀聚类。另一种足够的输入是 [Ising I 的 E4](https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L54-L58) 在一枚场上的二点聚类。在该场取任意多枚互相充分远的空间平移，其和的二阶矩为 $O(k)$。由 (3)、(4)，另一场也有同一阶上盖。再抽固定数量的窗即可。

### 由 FKG 得到独立性

对 $T=X,Y$，非负窗读数 $U_i=T(f_i)$ 继承 FKG 正关联。更直接地，假设 $F,G$ 分别是两组读数的实函数，在各坐标的 Lipschitz 常数分别为 $c_i,d_j$。在格点上 $\sum_i c_i U_i\pm F$、$\sum_j d_j U_j\pm G$ 都单调。把四次 FKG 配对按符号相加，并传到极限，得到
$$
 |\operatorname{Cov}(F,G)|\le\sum_{i,j}c_id_j\operatorname{Cov}(U_i,U_j).    \tag{6}
$$
对特征函数的实部和虚部分别应用 (6)，逐个分离最后一窗，联合特征函数与边际乘积之差趋零。因此上述固定 $k$ 个位置的读数趋向 $k$ 个独立同律副本。由 (4) 对每个有限平移和的比较及二阶矩控制，若 $U\sim X(f),V\sim Y(f)$，两边各取独立副本，则
$$
 E\left|\sum_{j=1}^k c_jU_j\right|
 =
 E\left|\sum_{j=1}^k c_jV_j\right|\qquad (c_j\ge0).                 \tag{7}
$$
先取格距极限，再选位置使平移副本独立，最后才让 $k$ 增长。

### 高斯噪声的反演

以下方法也用于[面多数稿的远窗定标](../../20261211-ising-kac-fold/plane/majority.md#用很远的正窗定标)。在 (7) 取全部系数 $k^{-1/2}$。中心极限定理和一致有界二阶矩给 $\|U\|_2=\|V\|_2=\sigma>0$。保留一枚系数一，再取 $k$ 枚系数 $s/(\sigma\sqrt k)$，得到
$$
 E|U+sG|=E|V+sG|\qquad(s>0)
$$
其中 $G$ 为独立标准高斯。对 $s$ 求导，以 $|G|$ 支配差商。条件于 $U$ 先做高斯积分，
$$
 \frac d{ds} E|U+sG|=\sqrt{2/\pi}\ E e^{-U^2/(2s^2)} .
$$
Laplace 变换唯一性确定 $U^2$ 的分布。自旋翻转对称性给出 $U,V$ 同律。用正窗的任意正系数线性组合，逐阶取矩并比较系数，得到混合矩。实光滑紧支窗可写成两个非负光滑紧支窗之差，Schwartz 窗由截断逼近。(3) 给指数可积与矩决定性，故场律相同。这就证明了 (1)。

## 所余问题

(1) 的正性只给逐点有序窗的比较。它没有说明在同一个原格上放大两枚相互交叉的窗时，哪一枚的平均绝对磁化会更大。真正足够的是排除具有固定相对余量的反复逆序，容许两枚极限并列。

# 单图的全部幂矩已经稳定

## 定理

对题面图 $G$，取 $d=2h-1$，沿用[环面记号](toric.md)。令
\[
 \Phi=\frac{\Psi_G^2}{\prod_e x_e},\qquad
 a_k=[M_G,\sigma_G,\nu/\Phi^k]^{\mathfrak m}\quad(k=1,2,\ldots).
\]
则
\[
 \boxed{\
 \mathcal A_G=\sum_{k\ge1}\mathbb Q a_k
   \quad\text{在完整实现余作用下稳定。}\
 }
 \tag{1}
\]
更强地，这些 de Rham 向量在取标架周期前已经张成 $M_G$ 的一个子实现的 de Rham 纤维。特别地，$a_1=I_G^{\mathfrak m}$ 的每个共轭都能只用这一列矩表示。与[全部收敛矩](toric.md)相比，指数 $k$ 相同时这次只用**一个**分子 $x^{k\mathbf1}$。仍未证明这些矩全都有物理表示，也未证明 $a_1$ 的轨道必须张成 (1) 全部。

一圈时图实现为单位，结论直接成立。以下 $d\ge5$。证明需要用一族移动超曲面。关键是证明由最高形式及其全部协变导数张成的微分子模真是一个子变分。任意微分子模一般没有这个性质。

## 固定空间上的移动纤维

用[零点指数](indicial.md)中的 $Z,W_z,D,M_z,v_z$。取光滑射影解消 $\pi:X\to Z$ 使 $\Phi:X\to\mathbb P^1$ 为态射，在原有理映射的基点之外不改动，并使 $B=\Phi^{-1}(\infty)_{\rm red}$ 正规交叉。原映射在 $\Psi\ne0$ 处的极除子已经是正规交叉支撑，故只需在基点处修改。记一般光滑纤维为 $Y_z$，考察
\[
 A_z=H^d(X\setminus Y_z,B),\qquad
 v=\nu/(\Phi-z).
\]
这里 $v$ 同时表示拉回与所给的相对向量。$W_z$ 避开基点，故对的包含给出 $A_z\to M_z$，送 $v$ 到 $v_z$。正单纯形的紧闭包不遇基点，故在 $z$ 避开 $[c,\infty)$ 时也给出 $A_z$ 的 Betti 泛函。

由相对最高形式公式及[零点指数式 (3)](indicial.md)，$v\in F^d A_z$。反向一个最高形式在 $X$ 上允许的极点仅为 $Y_z$ 上的一阶极点，推到 $Z$ 上在余维一处属于 $K_Z(\operatorname{div}F_z)$。后者全局截面的基为 $2\operatorname{Newt}(\Psi)$ 内部格点，恰有 $\mathbf1$，故
\[
 F^d A_z=\mathbb Q(z)v .
 \tag{2}
\]
一般开集上的等式用有理函数域纤维。$v$ 非零也可用负实 $z$ 的正积分检查。

设 $\mathcal R$ 为包含该线的最小子变分，包含用一般 de Rham 纤维检验。用 $Y_z$ 与 $B$ 不交的相对 Gysin 列
\[
 H^d(X,B)\longrightarrow A_z
  \longrightarrow H^{d-1}(Y_z)(-1)\longrightarrow H^{d+1}(X,B).
\]
得正合列
\[
 0\longrightarrow K\longrightarrow\mathcal R\longrightarrow S\longrightarrow0 .
 \tag{3}
\]
$K$ 为常值，权至多 $d$，$F^dK=0$。这来自 $B$ 的维数和 $F^dH^d(X)=0$，后一点也由双有理性得到。常值对象的子商仍为常值。$S$ 为纯权 $d+1$ 的可极化变分，Hodge 上标在 $1,\ldots,d$，且 $F^d$ 维数一。它在有理实现变分中简单。确实，几何极化的正交补给出纯变分的分裂；若有分解，只有一个因子可含这条最高线，取它在 $\mathcal R$ 中的原像即与极小性矛盾。这里用相对 ample 类和 Lefschetz 分解给出通常的有理几何极化。扭转后再取正交补仍为实现映射。

## 无穷远的最高对数

在 $z=-R$，$R\to+\infty$ 时有
\[
 \int_{x>0}\frac{\nu}{\Phi+R}
 \sim \frac{(\log R)^d}{R}\operatorname{vol}
 \{y\in\mathbb R^d:\max_{\beta\in\operatorname{supp}\Phi}\langle\beta,y\rangle\le 1\}.
 \tag{4}
\]
体积正且有限。事实上令 $x_i=R^{y_i}$ 后取极限，支撑函数 $H(y)$ 至少为 $\epsilon |y|$，所以 $H(y)>1$ 部分由常数倍 $e^{1-H(y)}$ 控制。内部趋于一、外部趋于零，边界为零测集。

在无穷远取有限覆盖使局部单值幺幂，记其对数为 $N$。正则奇点展开中，若 $N^d=0$ 则每一幂的对数次数至多 $d-1$，与 (4) 矛盾。故 $N^d\mathcal R\ne0$，而 $N K=0$，得到
\[
 N^{d-1}S\ne0.
 \tag{5}
\]
按[极限 Hodge 结构和单值过滤](https://arxiv.org/pdf/1405.3096#page=17)，$E_\infty(S)$ 的权过滤以 $d+1$ 为中心，$N$ 类型 $(-1,-1)$，Hodge 上标仍在 $1,\ldots,d$。这是因为 Deligne 格上的 Hodge 子丛秩不变，且极限结构有 Hodge 对称性。因此权在 $2$ 到 $2d$ 之间，$N^{d-1}$ 只能从权 $2d$ 送到权二。权 $2d$ 仅含 $(d,d)$，维数至多一。由 (5) 得
\[
 \operatorname{rank}N^{d-1}|_S=1 .
 \tag{6}
\]
该像在 $E_\infty(S)$ 上为实现子对象。严格说先将 $N$ 看成到 $(-1)$ 扭转的态射，再把像扭回。Betti 上是单值对数，de Rham 上由幂零留数给出（比较相差一次 $2\pi i$），实 Frobenius 的负号对应取逆。可由[零次局部 Kummer 构造](torus.md)直接读出这一态射。

## 单值绝对不可约

令 $H$ 为 $S_B$ 上的单值闭包，$G$ 为 $S$ 在实现变分中的 Betti 群。$H$ 在 $G$ 中正规，且 $G$ 的作用由 $H$ 与无穷远截面产生，见[环面判据](torus.md)。可先加上全部常数对象，所用 Betti 群在 $S$ 上映满 $G$。$S$ 为简单对象，故 $G$ 为约化群。具体地，连通幺幂根基的不变向量非零，且由正规性组成有理子表示，只能是全部；在 $S_B$ 上作用忠实。$H$ 的连通幺幂根基也因正规性而平凡。

取有理线 $\ell=\operatorname{im}N^{d-1}$。由 (6) 它在无穷远截面下稳定，故 $H\ell$ 的线性张成稳定于 $G$，由简单性是全部 $S_B$。若复化后 $H$ 的表示可约，按约化性取直和分解。$N$ 是一幺幂单值的对数，保每一项。秩一的 $N^{d-1}$ 的像只能在其中一项内，违背其单值张成是全部。故 $S_B$ 对原基单值**绝对不可约**。

## 微分张成

在 $\mathcal R$ 的一般 de Rham 空间中取 $v,\nabla_z v,\nabla_z^2v,\ldots$ 的有理函数线性张成 $C$。这是连接子模，缩小基后其水平解为复局部子系统。其在 $S$ 中的像非零，故由绝对不可约性映满 $S$。于是复局部系 $\mathcal R_\mathbb C/C_\mathbb C$ 是常值局部系 $K_\mathbb C$ 的商。若此商非零，有非零的单值不变复泛函消去 $C$。

但 $\mathcal R$ 没有非零常值商。否则由固定部分取最大的常值商 $J$。$S$ 非平凡且单值不可约，$K\to J$ 必满射，故 $F^dJ=0$，其核已含 $v$，违背 $\mathcal R$ 极小性。复不变泛函由有理不变泛函复化得到，故上段的商只能是零。因此
\[
 C=\mathcal R_{\rm dR}.
 \tag{7}
\]
将 $\mathcal R$ 映到 $M$ 后，像 $\mathcal R'$ 同样由 $v_z$ 的导数张成。证明没有要求 $\mathcal R\to M$ 单射。

## 回到原图

应用[中心管限制 (4)](indicial.md)
\[
 E_0(\mathcal R')\longrightarrow E_0(M)\xrightarrow{b}M_G .
\]
记其像为 $D_G$。对任意 $j\ge0$，在紧中心圈上
\[
 \frac{1}{j!}\nabla_z^j v_z
   =\frac{\nu}{(\Phi-z)^{j+1}}
   =\sum_{a\ge0}\binom{a+j}{j} z^a\frac{\nu}{\Phi^{a+j+1}} .
 \tag{8}
\]
左式是实际相对形式的导数，因为相对边界固定。取 $z=u^l$ 的幂零留数规范。任一上述导数的规范常数向量在 $E_0(\mathcal R')_{\rm dR}$ 内，它在 $b$ 下按 (8) 给 $\nu/\Phi^{j+1}$。即使导数在整个变分中有极点也成立，因为在所有固定中心圈的行上 $bR=0$，取比较常项正是取规范常数向量后作 $b$。

反向，$E_0(\mathcal R')_{\rm dR}$ 的任一向量都可由有理形式 Laurent 系数乘有限个导数之和提升到正则格。这由 (7) 及有理形式规范给出。对中心紧圈取常项，只涉及 (8) 的有限多个系数。由所有这些圈的比较非退化性，其像就在幂矩向量张成中。故
\[
 (D_G)_{\rm dR}
   =\sum_{k\ge1}\mathbb Q[\nu/\Phi^k]\subset (M_G)_{\rm dR}.
 \tag{9}
\]
取原正单纯形的矩阵系数即得 (1)。所以 $\sum_G\mathcal A_G$ 是原题范围内一个稳定的中间空间。这里不宣称它严格小于 Brown 的一般图周期空间。

## Martin 微分方程

还有一个可复用的推论。普通 Martin 级数 $P(z)$ 的最小齐次 Picard–Fuchs 方程在 $\mathbb C(z)$ 上不可约，阶数为 $\operatorname{rank}S$，可取有理函数域 $\mathbb Q(z)$ 上的系数。事实上 $A_z$ 限到 $T\setminus\{\Phi=z\}$，无穷远环面泛函在 $\mathcal R$ 上杀掉 $K$。因为 $H^d(X,B)$ 限制到 $H^d(T)$ 时前者权至多 $d$，后者纯权 $2d$，限制为零。故该行来自 $S_B^\vee$。它非零，首项为 $-1/z$ 乘扭转常数；其单值张成即整个 $S_B^\vee$。$v$ 在 $S$ 中的导数张成整个 de Rham 空间，恰好给出所说的标量方程。若存在更低阶的解析湮灭方程，所有延拓将同时满足它，违背上述两个张成性质。不可约性由局部系绝对不可约得到。

由此[指数下界](indicial.md)还可直接在 (3) 上使用。所需非整数幂来自这个纯商，全部纯商的解都由普通 Martin 级数的延拓张成。该方程作用于正域积分 $\int\nu/(\Phi-z)$ 则得到常值变分 $K$ 的周期与有理函数的线性组合。

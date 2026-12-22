# 原始二重有理映射的有界性

本次手稿的结论适用于全部基点情形。证明用[对称截面的点集引理](section.md)和小次数四维簇的排除。后者源自[单元一](https://github.com/TheorySwampland/calabi-yau-threefold/blob/2d73d7e869c44b84852db6edb3ad3529bead9efc/research/calabi-yau-threefold-deformation-finiteness/work/general-small-degree-hull.md)，以下给出简化论证。这里不需要此前低亏格铅笔的存在性、反不变模的收缩、带符号 Lefschetz 公式、锥猜想或数值半丰沛性论文。

## 结论

设 $X$ 是 [Atlas #56](../../../problem.md) 的对象，$\rho(X)=1$，$H$ 为 ample 线丛，其像生成 $\operatorname{Pic}(X)/\mathrm{tors}$。假设完整有理映射 $\varphi_{|H|}$ 的像闭包 $V$ 为三维，函数域次数恰为二。则
$$
 \boxed{H^3\le62436}.
$$
因此此类 $X$ 只遇到有限多个题定变形类。这里的显式数值使用下文所引的 canonical Fano 三维簇次数定理。

更一般地，对完整原始映射的三维像，设

$$
 s=h^0(X,H),\quad m=s-3,\quad r=s-4=m-1,\quad
 a=\deg V,\quad h_V(t)=\dim(\mathbf C[x_1,\ldots,x_s]/I_V)_t .
$$

有以下两个结论。

1. 若 $b\ge0$ 为整数，$L_b=9(3b+4)^2$，且 $m\ge L_b$、$a\ge 2m+L_b-1$，则 $h_V(2)>5s-10+b$。
2. 若 $V$ 的某个光滑射影解消的典范类伪有效，且 $a\le 3s+u$，其中 $u\ge0$ 为整数，则 $s<3+L_{10+u}$。特别地，在没有分歧除子的二重情形，$s\le10406$，$H^3\le62436$。

第一条只用 $q(X)=0$、光滑性、秩一和完整原始 ample 系统。第二条也是如此。原题仍包含未受这些条件控制的双有理嵌入以及更高秩的对象。两个不等式是非最优估计。

## 从点集到四维簇

反设第一条的假设下 $h_V(2)\le5s-10+b$。取三个逐次一般超平面，得到 $N=a$ 个点 $\Gamma\subset\mathbf P^r$。在最后一步用几何泛超平面，故 $\Gamma$ 有全对称单值群。前三个正维簇均整且非退化，前两次用 Bertini，非退化性由超平面限制及 $H^1(\mathcal I_T)=0$（$T$ 整且射影）得到。最后的点集同样非退化。每次截面方程乘线性形式的维数等于上一步的环境坐标数，于是

$$
 h_\Gamma(2)\le h_V(2)-s-(s-1)-(s-2)
       \le 2m-1+b .
$$

这里无需截面理想生成元逐次提升。由[点集引理](section.md)，截面点落在一条整曲线上，且原来过 $V$ 的所有二次式在此曲线上恒零。

设 $Q$ 为这些二次式在原射影空间的共同零集。若其含 $V$ 的分支只有 $V$ 本身，则其余有限个分支与 $V$ 的交至多二维，三个一般超平面避开全部这样的交。此时每个截面点在 $Q$ 的该截面中孤立，矛盾。故有整分支 $W\supset V$，维数至少四，且 $h_W(2)=h_V(2)$。维数若至少五，逐次一般线性截面给 $h_W(2)\ge6s-15$，矛盾。维数恰为四时，其三次一般线性截面是 $\mathbf P^r$ 中的非退化整曲线，次数 $e=\deg W$。同样的维数减法及[式 (6)](section.md) 给

$$
 m+\min(e,2m-3)\le 2m-1+b,\qquad
 r\le e\le r+b<a.                                           \tag{1}
$$

下面说明 (1) 与 $m\ge L_b$ 不相容。

## 小次数四维簇的排除

设 $Z\to W^\nu\to W$ 是正规化后取解消，约定在 $W$ 的光滑处同构，$P$ 是超平面类的拉回。它无基点、nef 且 big。为了将 $X$ 的有理映射提升至 $W^\nu$，先检查 $W$ 在 $V$ 泛点的正规性。

若 $W$ 沿 $V$ 的泛点不正规，则在该泛点的正规化商非零，泛长度至少为一。一般三重超平面所截的整曲线 $\overline C$ 因而有至少 $a$ 个奇点。也可直接看正则性，维数四的非正则局部环切去三个一般方程后若为正则一维环，则原嵌入维数至多四，矛盾。因 $\deg\overline C=e\le r+b<2r-1$，Castelnuovo 给 $p_a(\overline C)\le e-r\le b<a$，不可能。故 $W$ 在 $V$ 的泛点正规且光滑。将 $W^\nu\to W$ 拉回到 $|H|$ 有定义的开集，所得纤维积的主分支约化后有限双有理，故与原正规开集同构。这也给出到 $Z$ 的有理提升，像为 $V$ 的严格变换 $\widetilde V$，其中 $P^3\widetilde V=a$。

取三步一般光滑截面 $Z\supset T\supset S\supset C$，用拉回的自由线性系。它们连通，可由 Kawamata–Viehweg 消没和除子正合列逐次得到。$C$ 是 $\overline C$ 的光滑双有理模型，故 $g=g(C)\le b$，且

$$
 C_S^2=e>4b+5 .
$$

由 [Hartshorne 高自交曲线定理，见 Ciliberto–Dedieu, Theorem 2.5](https://arxiv.org/pdf/2304.01851v4#page=6)，$S$ 双有理于以 $C$ 为截面的直纹面，变换在 $C$ 附近同构。所以 $q(S)=g$，一般母线的严格变换与 $P$ 的交为一。消没和 Serre 对偶还给出 $H^1(\mathcal O_Z)\simeq H^1(\mathcal O_T)\simeq H^1(\mathcal O_S)$，这些同构来自限制。

若 $g>0$，限制 $\operatorname{Pic}^0(Z)\to\operatorname{Pic}^0(T)$ 的核为零。事实上若 $L\in\operatorname{Pic}^0(Z)$ 在 $T$ 上平凡，则由 $H^1(Z,L(-P))=0$ 得到 $L$ 有非零截面，因数值平凡而平凡。此消没用 $P-L$ 仍为 nef-big。结合维数相等和特征零，限制为同构，对 $T\to S$ 的限制也一样。对偶给出 $\operatorname{Alb}(S)\simeq\operatorname{Alb}(Z)$。由于 $C$ 是上述直纹面的截面，$C\to\operatorname{Alb}(Z)$ 在平移和同构下就是 Abel–Jacobi 嵌入。但 $X$ 支配 $\widetilde V$ 且 $q(X)=0$，所以 $\widetilde V$ 在此 Albanese 簇中的像为一点。一般 $C$ 与 $\widetilde V$ 含有 $a$ 个不同的交点，矛盾。

故 $g=0$。逐次限制 $P$ 的截面，由各层 $q=0$ 得

$$
 h^0(Z,P)=h^0(C,P|_C)+3=e+4 .
$$

$P$ 的截面下降到正规化，沿上述提升拉回，且因 $|H|$ 的基底余维至少二而延拓至 $X$。这里 $|H|$ 无固定除子，因为 $X$ 上每个非零有效素除子的数值类均为 $H$ 的正整倍数，所以 $|H|$ 的每个成员均整。截面拉回为单射，非零截面的零除子不可能含 $P^3$ 次数为 $a>e$ 的 $\widetilde V$。于是 $e+4\le s$，而 $e\ge r=s-4$，故 $W$ 是最小次数四维簇。

由最小次数簇分类，在这里的高维环境中 $W$ 只能是有理正规卷轴，允许带顶点。任一正次数为 $l$ 的坐标块给出底 $\mathbf P^1$ 的 $l$ 次齐次式。$V$ 非退化，必支配此底，故若 $l\ge2$，取具有不同一般零点的齐次式，就得到一个超平面，其在 $X$ 上的截面含至少两个不同的素除子。确实，卷轴投影在顶点外有定义，复合到 $X$ 后其一般纤维在该定义域内是非空余维一的子簇。闭包仍给不同除子。这与原始性矛盾。卷轴四个块次数均至多一，故 $s\le8$，再得矛盾。第一条证毕。

## 伪有效典范类的像

取 $Z\to V$ 光滑射影解消，这里 $Z$ 为三维。仍记超平面拉回为 $P$。它自由且 big。由 $X\dashrightarrow Z$ 支配得 $q(Z)=0$，并且 $h^0(Z,P)=s$。后者因为 $Z$ 上的截面下降到 $V$ 的正规化，在 $X$ 上无基点的开集拉回并跨余维二延拓。到 $V$ 正规化的提升来自正规源的支配态射。该拉回单射，原坐标已给 $s$ 维。

取一般光滑截面 $S$ 和二重截面 $D$。同前由消没得 $q(S)=0$，故 $h^0(S,P)=s-1$，$h^0(D,P)=s-2$。$D$ 双有理于 $\mathbf P^{s-3}$ 中的整曲线，次数 $a=P^3$。因 $K_Z$ 伪有效，

$$
 2g(D)-2=2a+K_Z P^2\ge2a.
$$

由 Castelnuovo 属界得 $a\ge3r+2=3s-10$。具体而言，若 $a\le3r+1$，写 $a-1=lr+t$，$0\le t<r$，则 $\binom l2r+lt\le a-1$，与 $g(D)\ge a+1$ 矛盾。Clifford 定理给 $h^0(D,2P)\le a+1$，若非特殊则直接用 Riemann–Roch。两次除子正合列给

$$
 h_V(2)\le h^0(Z,2P)\le s+(s-1)+(a+1)=2s+a .
$$

若 $a\le3s+u$ 且 $m\ge L_{10+u}$，则 $a\ge 3m-1\ge2m+L_{10+u}-1$，第一条给矛盾。推理只在 $m$ 大时进行，低维环境无需套用曲线属界。这证明第二条。

## 二重映射

原始生成元 $H$ 的立方记为 $d$。由 Riemann–Roch、Kodaira 消没和 $c_2(X)H\ge0$，

$$
 d=6s-c_2(X)H/2\le6s.
$$

消解 $|H|$ 的基理想后，拉回 $H$ 与自由移动部分均 nef，差为有效除子，故 $2a\le d$。二次函数域扩张给出的双有理对合是正则自同构，因极小模型间的双有理映射在余维一同构，秩一使 ample 类的严格变换仍 ample，取截面环的 Proj 即得。记有限商为 $\pi:X\to Y$，则 $Y$ 与 $V$ 双有理。

* 若无固定除子，局部线性化表明商奇点只有横截 $A_1$ 或 $\tfrac12(1,1,1)$，由年龄判据均为 canonical。$K_Y\sim_{\mathbf Q}0$，所以解消的典范类伪有效。上节取 $u=0$ 即得显式界，整个过程允许有基点和非正规像。
* 若有固定除子，分歧除子 $R$ 非零且 ample，$K_X=\pi^*K_Y+R$ 给出 $-K_Y$ ample。有限商 $\mathbf Q$-Gorenstein，且有固定除子也只多出一个负特征值的反射类型，其商光滑。故 $Y$ 仍为 canonical。由 [Jiang–Zhang–Zou, Theorem 1.1](https://arxiv.org/html/2510.06856v1) 得 $(-K_Y)^3\le72$，因此 $d\le R^3=2(-K_Y)^3\le144$。若只要非显式有界性，也可用 [Birkar 的有界性定理](https://arxiv.org/pdf/1609.05543) 或[前序分歧引理](https://github.com/TheorySwampland/calabi-yau-threefold/blob/9213213ea1839836478bf7885a956e0df1a7d723/research/calabi-yau-threefold-deformation-finiteness/work/general-primitive-map.md)。

由 [Martinelli–Schreieder–Tasin, Corollary 10](https://arxiv.org/pdf/1610.08932#page=4)，有上述整 ample 立方界的 $X$ 代数有界。将有界族作有限平坦分层，取光滑射影部分，底再细分成光滑连通拟射影簇。含题定对象的层上，纤维连通性、$\mathcal O$ 的各阶上同调维数和典范类的数值平凡性保持。每个纤维的非零典范截面的零除子若非空，与 ample 类的平方必有严格为正的交数，故典范丛处处平凡。因此每一这样的层至多贡献一个题定变形类，证毕。

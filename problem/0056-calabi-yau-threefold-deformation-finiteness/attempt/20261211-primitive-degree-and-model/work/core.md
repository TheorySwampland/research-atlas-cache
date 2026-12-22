# 双侧有理逼近与收缩终点的秩

本次推导使用 [Alexander Smith, arXiv:2512.00202v1, Theorem 1.1](https://arxiv.org/pdf/2512.00202v1#page=2) 的论文结论。只使用其陈述，不声称独立核验了该数论论文。关键是对 nef 锥边界**内外两侧**同时排除过好的有理逼近。因而不需要指定 Smith 的点来自哪一侧，也不需要先证明三次超曲面的弱逼近。

## 结论

设 $X$ 为[题定](../../../problem.md)的光滑三维簇，$\pi:X\to Z$ 为到正规射影三维簇的实际 crepant 双有理态射，允许为恒等。假定 $Z$ 的每个非零有理 nef Cartier 数值类均 ample。这是[旧单元所称可达终点](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/nef-rank-reduction.md)。不要求 $Z$ 是 $\mathbf Q$-factorial。记
$$
 V=N^1(Z)_{\mathbf R},\quad \Lambda=N^1(Z)_{\mathbf Z},\quad
 r=\dim V,\quad F(D)=(\pi^*D)^3,\quad c(D)=c_2(X)\pi^*D .
$$
$\Lambda$ 是实际 Cartier 线丛的数值像，所有有理坐标相对于此格。

**定理。** 若 $c\ne0$，则 $r\le4$。当 $r\ge3$ 时只剩以下可能：
$$
 r\in\{3,4\},\qquad F=L Q,\qquad
 \operatorname{Amp}(Z)=\text{$Q>0$ 的一个分支},                 \tag{1}
$$
其中 $Q$ 是有理非退化、在 $\mathbf Q$ 上各向异性的 Lorentz 型，$L$ 为有理线性型，在闭 nef 锥除零外严格为正。秩二时，两个边界方向在有理仿射坐标中均为坏逼近数，即各自存在常数 $\kappa>0$ 使 $|\alpha-a/q|\ge\kappa/q^2$。

若 $c=0$，按 [Oguiso–Sakurai, Theorems 3.3、3.4 与 Lemmas 4.2、4.3](https://arxiv.org/pdf/math/9909175v1#page=26) 及[前序的分类核对](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/core-chern-cone.md#zero-functional-sector)，秩大于一的此种终点只余秩三的 Klein 商。因此合并后的秩界为四。这是 $Z$ 的 Cartier 秩界，不能当作原光滑 $X$ 的秩界。

## 几何准备

下文将 $Z$ 上的数值类与其拉回等同，$C=\operatorname{Amp}(Z)$。$c$ 在 $\overline C$ 上非负。$\partial C$ 中任何非零类的立方均为零。确实，$\operatorname{Nef}(Z)$ 是 $\operatorname{Nef}(X)$ 与拉回子空间的交，且双有理拉回保持 bigness。若边界点 big，则在光滑 $X$ 的 big 区域使用 [Prendergast-Smith, Theorem 3.1](https://arxiv.org/pdf/1008.4467v1) 的局部有理多面性，再与有理子空间相交，会在此点附近的相对边界得到非零有理点，矛盾。由此 $C$ 是 $\{F>0\}$ 的一个完整连通分支。

对任一 ample Cartier 类 $D\in\Lambda$，Kawamata–Viehweg 消没及 Riemann–Roch 给
$$
 h^0(Z,D)=h^0(X,\pi^*D)=F(D)/6+c(D)/12 .
$$
由 Fujita 的 $\Delta$ 属非负性，$h^0(Z,D)\le F(D)+3$，见[原文 Corollary (2.12)](https://doi.org/10.2748/tmj/1178229197) 及[旧稿的适用范围](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/core-norm-chern.md)。也可将线性系在 $X$ 上消解，移动部为 $M$，全拉回为 $P$。若像维数 $k>0$，则 $P^3\ge M^kP^{3-k}\ge\deg(\text{像})\ge h^0- k$，其中一般纤维穿过原态射的同构开集，$P$ 的相应交数为正整数。故
$$
 c(D)\le 10 F(D)+36.                                        \tag{2}
$$

## 外侧消没

选 $B\in\partial C\setminus\{0\}$ 使
$$
 dF_B\ne0,\qquad c(B)>0,\qquad
 B\text{ 不在任何有理真线性超平面内}.                            \tag{3}
$$
暂时只讨论此点邻域。固定 ample 类 $A$ 于 $Z$，因 $dF_B$ 是非零的 nef 平方泛函，$B^2A>0$。在 $X$ 上固定一张光滑很 ample 曲面 $S$。因 $S-\delta\pi^*A$ 在 $\delta>0$ 足够小时仍 ample，故 $B^2 S>0$。于是 $B|_S$ nef-big。

在 $S$ 上作实 Kodaira 分解 $B|_S=P+E$，其中 $P$ ample，$E$ 有效。对 $V$ 中足够接近 $B$ 的 $D$，写
$$
 D|_S=(P+(D-B)|_S)+E .
$$
括号部分仍 ample。只需核验 $E$ 的有限条素分支。$B$ 在其上严格正的，缩小邻域后仍严格正。其余曲线由 $\pi$ 收缩，否则它们在 $V$ 上定义非零有理线性泛函且消掉 $B$，与 (3) 矛盾。故 $D|_S$ 在这些曲线上恒为零。这就得到 $B$ 的一个开锥形邻域，其中全部 $D|_S$ 都是 nef-big，包括 $D$ 在 $Z$ 的 nef 锥外的情形。

现在取此邻域的整 Cartier 类 $D$。对 $j\ge0$，有
$$
 H^1(S,\mathcal O_S(-D-jS))=0
$$
因为 $(D+jS)|_S$ nef-big，应用曲面上的 Serre 对偶和 Kawamata–Viehweg 消没。由限制列，
$$
 H^1(X,\mathcal O_X(-D-(j+1)S))\twoheadrightarrow
 H^1(X,\mathcal O_X(-D-jS)).
$$
从 $j\gg0$ 时的消没降阶得 $H^1(X,-D)=H^2(X,D)=0$。特别是 $\chi(X,D)>0$ 会强迫 $D$ 有效。

缩小上述邻域，利用 $B^2A>0$ 和隐函数定理，外侧点可写成 $D=B'-uA$，$u>0$，$B'$ 是同一光滑边界片上的类，允许正比例缩放。于是 $(B')^2 D=-u(B')^2 A<0$，有效性不可能。故
$$
 c(D)\le-2F(D)\qquad(D\text{ 在该邻域的外侧且整}).            \tag{4}
$$
这里没有把 $D$ 假作某个 flop 模型上的 nef 类，曲面消没也没有对任意伪有效类使用。

## 算术间隙

若 $r\ge3$ 且 $F$ 几何不可约，则满足 (3) 的 $B$ 存在。确实，真凸开锥的边界有实维数 $r-1$，约化三次超曲面的奇异集至多 $r-2$ 维。取非零光滑边界点。在它附近零集为光滑片，正侧连通且包含于 $C$，故整片位于 $\partial C$。此片任一开部均 Zariski 稠密，因而不能落在任一有理超平面内。用 Baire 去掉可数多个超平面，特别去掉 $c=0$。

选 Cartier 格基的一个坐标，以正号归一化为一，在该仿射图取一个足够小的光滑紧闭圆盘 $M$，中心为 $B$ 的代表，包含在上面的邻域。可取 $c\ge\eta>0$ 在略大的片及其附近成立。写图为 $(1,y)$。对分母为 $q$ 且充分接近 $M$ 的点 $y=a/q$，令 $D=(q,a)$。因无非零有理边界类，只须分内外两侧。由 (2)、(4) 及缩放，$q$ 充分大时
$$
 |F(1,y)|\ge\eta/(20q^2).
$$
由于 $F$ 在紧邻域的导数有界，得 $\operatorname{dist}(y,M)\ge\kappa/q^2$，$\kappa>0$。片与任何有界分母点集均有正距离，故可减小 $\kappa$ 使之对全部有理点成立。

[Smith 的 Theorem 1.1](https://arxiv.org/pdf/2512.00202v1#page=2) 适用于 $\mathbf R^{r-1}$ 中的 $C^4$ 紧连通带边界超曲面，且 $r-1\ge2$。若它不在超平面中，且没有非零整二次多项式消于其上，则对高度上限 $T$，存在片外有理点，分母 $q\le T$，到片的距离为 $o(T^{-2})$。这与刚才的双侧下界矛盾。确实，若从任一侧有这样的序列，则 $q\to\infty$，而 $o(T^{-2})$ 也是 $o(q^{-2})$。一次或二次多项式若消于片上，齐次化后会被几何不可约的三次式整除，也不可能。故排除几何不可约的情形。

## 因子与秩

以下说明所余分类的依赖。任取 ample 类 $A$，混合型 $A(-)(-)$ 在 $V$ 上有签名 $(1,r-1)$，由射影簇的几何 Hodge 指标定理，见[旧稿的来源与证明](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/core-cubic-rank.md#positive-component-and-hodge-form)。$F$ 对 $A$ 双曲。一个简证是把 $A^3$ 归一化为一，对 $A^2 y=0$ 写 $F(tA+y)=t^3-t\|y\|^2+F(y)$，其中 $\|y\|^2=-3Ay^2$。若 $F(y)>2\|y\|^3/(3\sqrt3)$，则 $F(A+uy)>0$ 对所有 $u\ge0$ 成立，故 $y$ nef，违背 $Ay^2<0$。替换 $-y$ 得判别式非负。

* 若 $F$ 在有理数上不可约而几何可约，则为三个共轭线性型之积。Hessian 非退化给 $r\le3$。秩三时它们独立，双曲性使它们在 $A$ 归一化后均为实线性型，故为全实三次域的范数乘常数。保正的整单位在取有限指数子群后保持给定 Cartier 格，且保持 $F$ 及 $C$。由 (2)，它们对 $c$ 的作用有有限轨道，因为 $c$ 在三个固定独立 ample 整类的像上均为有界非负整数。一个非平凡正单位的某次幂遂固定 $c$，但其三个共轭值均不为一，故 $c=0$。这与假设冲突。详见[单位群论证](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/core-norm-chern.md)。
* 若 $F=LQ$ 在有理数上可约，取符号使两因子在 $A$ 正。$Q$ 双曲，故正分支是 Lorentz 锥，初始允许核。$L=0$ 不得穿过该正分支，否则产生相对开片的有理边界点。因此若 $Q$ 的核非零，正分支中会有整条直线，与 nef 锥有尖性矛盾。故 $Q$ 非退化，且 $C$ 就是该正分支。$Q$ 不得有非零有理零点，否则某个符号给有理 nef 边界。由 [Meyer 定理](https://doi.org/10.1112/S0025579300001741) 得 $r\le4$。$L$ 若在非零闭锥点消失，则为有理切超平面，由 $Q$ 非退化，其切点是有理射线，亦不可能。这证明 (1)。
* 当 $r=2$，边界两射线均无理，$c$ 在每条上均正。边界根必为单根，因有理二元三次式的无理重根会连同另一个共轭重根占去至少四次。故 (3) 成立，同一双侧估计在射影直线上直接给所述坏逼近性。Smith 定理不用于此维数。没有假设三次无理数的连分数部分商必无界。

## 对原题的意义

采用 [OpenAI 数值半丰沛性论文](../source.md#外部覆盖)的结论时，任一非纤维化题定 $X$ 都可以沿非零有理 nef 边界类的半丰沛数值代表收缩。非 big 时给出纤维化，否则得到真正的 crepant 双有理态射，Cartier 秩严格下降，有限步后达到上述 $Z$。收缩的每一步由原光滑体积形式给目标的零典范除子，差异为零，故目标是 Gorenstein canonical，保持结构层消没。详见[旧收缩论证](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/nef-rank-reduction.md#canonical-core)。本节的双侧间隙与秩定理针对已经得到的终点，自身不需要调用数值半丰沛性。

若能在每个剩余终点上选一个立方一致有界的 ample Cartier 类，沿实际态射拉回即得原模型的整 nef-big 选择。上述低秩结论不提供这一界。秩一光滑对象本身就是自己的终点，因而其原始极化上界仍是原题的一项必要条件。

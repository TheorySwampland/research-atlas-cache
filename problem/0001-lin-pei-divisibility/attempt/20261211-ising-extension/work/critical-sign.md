# 临界扭模和规范提升的行列式

设 $V$ 满足[原题](../../../problem.md)，$D=\dim V_n$。本次推导。

**定理。** 对 $p=2,3$ 及任一型零的 $p$ 阶自同构 $g$，有
\[
 \boxed{\dim V(g)_n\equiv\operatorname{Tr}_{V_n} g
                       \pmod {24/(p-1)}.}\tag{1}
\]
故若 $p\nmid D$，则每个 $p$ 阶元都型零，且 $p\nmid\dim V(g)_n$。若相应非平凡扭模具有正最低权，写 $Y$ 为 $g$ 的磁性循环 orbifold，写 $m$ 为 $g$ 在 $V_n$ 上一个非平凡特征值的重数，则
\[
 D(Y)\equiv pD-(p^2-1)m\pmod {24}. \tag{2}
\]
当 $p=2$ 且 $D$ 奇时，$C_{\operatorname{Aut}V}(g)/\langle g\rangle$ 在 $V^g$ 上的作用可以作为群作用同时提升到 $Y$。三处的相应结论有一个三次根障碍，文末给出它确实非零的例子。

特别地，若 $D$ 奇，任何忠实作用的 $Q_8$ 只要非平凡扭模最低权均为正，就有[只保留真空电模的全纯扩张](quaternion-extension.md)。也就是说，由三个四阶元的规范提升检测到的乘积负号强迫 $D$ 偶。该结论不需要格实现。

## 常数项比较

此处的尖点计算沿用[既有的循环 orbifold 同余](https://github.com/TheorySwampland/lin-pei-divisibility/blob/1cc20464ae1164c80eff1633dee8b6ab90a1737b/research/lin-pei-divisibility/work/involution-route.md)，保留扭模单列用于下面的提升判据。

用[循环标号](torsion-jet.md#有限模上的模变换)写 $f=F(0,1)$。型零和反变对偶说明 $f$ 为 $\Gamma_0(p)$ 的函数，因为每个模 $p$ 单位都是正负一之一。$f|S$ 正是 $V(g)$ 的特征标。令
\[
 e=\frac{24}{p-1},\qquad x=(\eta(\tau)/\eta(p\tau))^e .
\]
由[二、三阶参数](regular.md#parameter-and-cusp)，$x$ 为该模曲线的参数，尖点为零和无穷，且 $x|S=p^{e/2}/x(\tau/p)$。故
\[
 f=a_0+\sum_{j\ge1} a_jx^j+\sum_{j\ge1} b_j p^{ej/2}x^{-j},
\]
只有有限非零项，所有 $a_j,b_j$ 均为整数。事实上先在无穷尖点逐项减去极部，再对 $S$ 变换在 $q^{1/p}$ 坐标中做相同工作，两个展开的系数均整。未扭迹的整性在三阶时用到了两个非平凡特征值等重。

每个 $j>0$ 有 $e\mid\mathrm{CT}(x^j)$，因为 $x=q^{-1}U^e$，$U=\prod_{l\ge1}(1-q^l)/(1-q^{pl})$，
\[
 [q^j]U^{ej}=e[q^j](qU'/U)U^{ej}.
\]
故 $\mathrm{CT}f,\mathrm{CT}(f|S)$ 均同余于 $a_0$ 模 $e$，得 (1)。此处没有用正性。若 $p\nmid D$，则型零由[二次矩同余](torsion-jet.md)给出，而插入迹 $D-pm$ 模 $p$ 非零。各非平凡幂的扭模也都满足 (1)。在整权部分选入全部相应分次，再加上未扭不动部分 $D-(p-1)m$，即得 (2)。

## 群作用的分裂

令 $B=V^g$。中心化子在 $B$ 上作用的核为 $\langle g\rangle$。确切地说，逐点固定 $B$ 时，在 $V$ 的各个简单流上作用为标量，非零乘积要求这些标量构成特征。中心化子在 $B$ 的简单模双曲平面上逐点固定电荷轴。保持二次型的自同构于是逐点固定另一条全奇异轴，也就逐点固定整个平面。因此中心化子商的每个元素都保持 $Y$ 的支撑，能单独提升，所有提升构成以下中心扩张
\[
 1\longrightarrow\langle\theta\rangle
 \longrightarrow\widehat C
 \longrightarrow C_{\operatorname{Aut}V}(g)/\langle g\rangle
 \longrightarrow1 .
\]
这里 $\theta$ 按磁荷 $i$ 乘 $\mathrm e(i/p)$，提升存在性用[固定支撑的简单流扩张唯一性](regular.md#extension-convention)。仍由逐个标号不变，所有提升都保持 $V(g)_n\subset Y$。若 $p\nmid D$，在这个空间上的行列式使 $\theta$ 的像成为本原 $p$ 次根。

还需说明该行列式可用来选取群截面。对二阶元，这个空间上的型非退化对称，故行列式取值为正负一，可唯一选行列式一的提升。对三阶元，$V(g)_n$ 与 $V(g^{-1})_n$ 互为对偶，单独的行列式未必只取三次根。取这一行列式或其逆为 $\delta$，使 $\delta(\theta)=\mathrm e(1/3)$。则 $\delta^3$ 下降为商群的特征 $\lambda$，而整个扩张正是
\[
 \{(h,w)\in(C_{\operatorname{Aut}V}(g)/\langle g\rangle)\times\mathbb C^\times:
              w^3=\lambda(h)\}.
\]
映射由商投影和 $\delta$ 给出，逐纤维是双射。因此分裂当且仅当 $\lambda$ 有一个特征作为三次根。

## 四元数群

现在 $D$ 奇，$Q=\langle i,j\rangle$ 作用如定理，$z=-1$。由[型同余](torsion-jet.md#直接应用)，三个四阶元和 $z$ 的型均为零。令 $Y$ 为 $z$ 的普通二阶 orbifold。量子对合 $\theta$ 在 $Y_n$ 上行列式为负一，这是 (1) 应用于 $z$ 的结论。

另一方面，$V_n^{z=-1}$ 的维数 $s$ 是四的倍数。该部分为 $Q$ 的二维不可约表示的若干份，此表示自对偶且不变型交替。$V_n$ 上的对称型限制到此部分非退化，故重数空间也必须带有非退化交替型。对 $\alpha=i,j,k$，用[下一位同余的行列式解释](kummer.md#在二阶-orbifold-后的解释)，其在 $Y$ 上的规范提升满足
\[
 \det(\bar\alpha|Y_n)=(-1)^{s/2}=1 .
\]
乘积 $\bar i\bar j\bar k$ 只能是恒等或 $\theta$，行列式排除后者。由[四元数扩张定理](quaternion-extension.md)，所需扩张存在且唯一。

## 三处的不分裂实例

取[实际的三处种子](reduction.md#把失败传到每个充分大的目标参数) $V=B_3(A)$，其中 $A$ 有 $A_{1,4}^{12}$ 权一代数。于是 $c=72$，$3\nmid D$。取一个简单因子的对角余根 $H$，有 $(H,H)=24$，各权的 $H_0$ 电荷均为整数，对角根电流有电荷二。置
\[
 h=\exp(2\pi i H_0/9),\qquad g=h^3 .
\]
两者阶分别为九、三。由 [Li 移位公式](higher-jet.md#counting-inverse-pairs)，$h$ 型为 $12\bmod9=3$，$g$ 型为零。这里所有非平凡幂的扭模最低权均为正。事实上，对任一原权 $m$、电荷 $b$，用移位 $xH$ 得权 $m+bx+12x^2$。对每个有理 $x$，由 [Möller 定理 1.4](https://arxiv.org/pdf/1803.03702#page=3) 这个数非负。这里移位给普通分次扭模，也可先用整余特征移位保持原谱推出 $m+\ell b+12\ell^2\ge0$ 对每个整数 $\ell$ 成立，从而固定 $x$ 后新权有下界且各分次有限。若在某个 $x=a/9$，$9\nmid a$，新权为零，则二次式在那里取最小值，必有 $m=12x^2$，这不可能为整数。

用 $h$ 的九阶标号 $(a,b)$，型的代表取三。$Y$ 在 $V^{\langle h\rangle}$ 上的支撑为
\[
 (3i,b),\qquad i=0,1,2,\qquad b\equiv-i\bmod3.
\]
其中未扭部分取 $g$ 不动，其余两部分由权 $ib/3+i^2/3$ 为整数确定。与标号 $(1,0)$ 的双线性配对给出一个提升，按
\[
 (3i,b)\longmapsto\mathrm e((b+2i)/9)
\]
作用，因融合标号上的特征必与乘法相容。限制在 $V^g$ 上就是 $h$，立方在第 $i$ 个扭模上却是 $\mathrm e(i/3)$。其余两个提升与它差一个量子三阶元，立方完全相同。因此商中的这个三阶元没有三阶提升。例子仍满足原题，说明即使 $\dim V(g)_n$ 是三进单位，也不能把投射作用可线性化直接加强为磁性扩张中的群扩张分裂。

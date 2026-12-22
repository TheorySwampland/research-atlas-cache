# 长程交叉的角动量消去式

**状态**　带条件的解析推导。这里对 [长程 Ising](ising.md) 的零角动量和式作一次消元。所得自由能积分允许混合通道出现维数恰为三的标量，不要求知道靠近三的偶标量能隙。缺口转移为接近守恒的自旋二谱、混合矢量和场方程输入。这个消元本身不证明 Ising 或原题。

## 输入

沿用 $1/2<x<3/4$，$s=3-2x$，$y=3-x$，$S=4\pi$，$0<R<1$，$K_0<0$ 和 $b=-\pi^4 K_0/6$。$\phi$ 是单位二点归一化的长程场，$\chi=X/\sqrt{-(1-R)K_0}$ 是单位影子。外态是 $|\phi\rangle$。需要下列假设。

* 径向量子化正定，离散正能谱，有限能量下局部有限，旋转及反射作用与标量球谐分解相容。对 $j=0,1$，采用 [ising.md](ising.md) 式 (6)–(7) 相同的带外态双场方程、接触项和两端处方。若要取球面自由能，还要该文式 (2) 的绝对匹配。
* 非恒等的 $\phi\times\phi$ 标量初级态都有 $e\ge2x$。若有场论极限的 Lebowitz 四点上界，这项从极限直接推出，见下文。非零自旋初级态按酉界 $\Delta\ge\ell+1$，且相同实标量只交换偶自旋。
* 两个球谐通道的 $\phi\times\phi$ 等时权重可求和，$\chi\times\phi$ 在两通道具有可对角化的径向能量与相遇后的局域分布延拓。先保留 $\chi\times\phi$ 中所有共振。最后只有在明确注明时才排除能量四的额外矢量。

这些是对插值分支的条件，Atlas 的局域端点本身没有给出这条分支。文献 [Behan 1810.07199](https://arxiv.org/abs/1810.07199) 的式 (3.3) 后讨论混合自旋一的重组。[2311.02742v6](https://arxiv.org/abs/2311.02742v6) 的数值 bootstrap 也单列自旋一。将这种谱图用于整条分支仍需论证。

## 双通道留数

令 $P(t,z)$ 为两内腿在圆柱时间差 $t$、角余弦 $z$ 的径向有序矩阵元，球面取单位半径。取 $L_0(z)=1$，$L_1(z)=z$，按

$$
P_j(t)=\frac12\int_{-1}^1 L_j(z)P(t,z)\,dz
=\sum_E p_{j,E}e^{-(E-x)|t|}
$$

定义非负权重，不再乘 $2j+1$。$j=1$ 的积分相当于取两个向量平均 $S^{-1}\int n_i\phi(n)\,d\Omega$ 后对 $i$ 求和。$p_{0,0}=1$。相同投影对两内腿 $\chi$ 定义权重 $p^{\chi}_{j,E}$。

若极限满足 $0\le P(t,z)\le2\cosh(xt)+[2(\cosh t-z)]^{-x}$，先平均再减去真空项 $e^{x|t|}$，则 $P_0(t)-e^{x|t|}\le (2+o(1))e^{-x|t|}$，故正谱的非真空标量能量至少 $2x$。另有

$$
\sum_E p_{j,E}\le 2+\frac{4^{-x}}{1-x}
$$

由 $t\to0$ 得到。这些仅用四点比较，不涉及长程临界点的存在性。

记 $w_j=y+j$，

$$
\begin{aligned}
H_j(w)&=\sum_E p_{j,E}\left[\frac1{E-x-w}+\frac1{E-x+w}\right],\\
k_j(w)&=\frac{\Gamma(x)}{\pi^{3/2}\Gamma(s/2)}
\frac{\Gamma((y+j-w)/2)\Gamma((y+j+w)/2)}
{\Gamma((x+j-w)/2)\Gamma((x+j+w)/2)} .
\end{aligned}
$$

第二行由球谐齐次分布的傅里叶变换得到。对 $|u|^{-2a}L_j(\hat u\cdot n)$，齐次系数为 $(-i)^j 2^{3-2a}\pi^{3/2}\Gamma((3+j-2a)/2)/\Gamma((2a+j)/2)$。分别代入 $2a=x-w,y-w$ 作比再除以高斯传播子系数。$j=0$ 如前减去 $2\cosh(xt)$，$j=1$ 无真空增长项。角积分是归一化卷积的本征投影，动能用未归一化面积积分，故两通道的场方程均给出 $R k_j^2 H_j-k_j/S$ 加接触多项式，对应未归一化的 $X$。

记 $c_0=1$，$c_1=2y/3$，则 $\operatorname{Res}_{w=w_j} k_j=-S K_0 c_j$。三阶、二阶和一阶极点分别给出

$$
p_{j,3+j}=0,\qquad H_j(w_j)=0,\qquad
H'_j(w_j)=h_*\left(\frac1{c_j}-\frac{1-R}{c_j^2}p^\chi_{j,3+j}\right),
\qquad h_*:=\frac1{-S^2 K_0 R}.
\tag{1}
$$

若 $\chi\times\phi$ 有能量三的标量态，在其为标量初级态时，一级矢量后代权重与该标量权重的比为 $(3+y-x)^2/(6\cdot3)=2y^2/9$。这是由共形生成元 $K_i$ 作用于内部 $\chi(n)$ 给出的系数 $3+y-x$、一级范数平方 $2\cdot3$ 和球面方向平均得到的。低能量标量后代若要在能量三作贡献，只可能来自标量维数一，自旋一维数二的散度在酉表示中为零。维数一的标量在 $\chi\times\phi$ 中由非共振关系及 $2x>1$ 排除，后者的动能 $k_0(1-x)$ 有限。因此

$$
u:=p^{\chi}_{1,4}-\frac{2y^2}{9}p^{\chi}_{0,3}\ge0.
$$

在普通标量宇称通道中，额外的能量四矢量只可能是矢量初级态。低层的自旋二散度与维数二的守恒矢量均不贡献，后者与不同维数标量的三点函数由守恒消失。也可直接以 $u$ 定义额外权重而不作谱分类。代入 (1) 得

$$
\boxed{
H'_1(y+1)-\tfrac12 H'_0(y)
=\frac{x}{2y}h_* -\frac{9}{4y^2}(1-R)h_*u .
}
\tag{2}
$$

即使存在共振标量，其贡献也精确抵消。$u>0$ 时若丢掉最后一项会把 $h_*$ 算得过小，不能这样证明下界。

## 偶标量消去

令

$$
A_j(E)=\frac1{E-3-j}+\frac1{E+s+j},\qquad
Q_j(E)=\frac1{(E-3-j)^2}-\frac1{(E+s+j)^2}.
$$

(2) 左侧可精确改写成

$$
\mathcal L=\sum_E p_{1,E}Q_1(E)
-\sum_E p_{0,E}\left[\tfrac12 Q_0(E)+\tfrac16 A_0(E)\right],
\tag{3}
$$

因为 $H_0(y)=0$。真空贡献是 $x/(3s^2)$。

对维数 $e$ 的标量初级态，记其在 $E=e+2n$ 的零角动量权重为 $a_n$，在 $E+1$ 的矢量权重为 $d_n$。共形代数给出

$$
\frac{d_n}{a_n}=\frac{E^2}{2(3+2n)(e+n)}\le\frac E6.
\tag{4}
$$

具体地，比较 $(P^2)^n|e\rangle$ 和 $P_i(P^2)^n|e\rangle$。前者范数平方为 $16^n n!(3/2)_n(e)_n(e-1/2)_n$。后者的范数矩阵为 $\delta_{ij}2e\,16^n n!(5/2)_n(e+1)_n(e-1/2)_n$。三点矩阵元由对 $|n_0-z|^{-e}$ 取 $n$ 次拉普拉斯，再在 $z=0$ 取梯度，相比无梯度情形多 $E(n_0)_i$。角平均使平方权重再乘 $1/3$。此推导在 $a_n=0$ 时按乘法等式理解。不等式来自 $n(2e+2n-3)\ge0$。

由于 $E\ge2x$，$Q_1(E+1)>0$，故该对态对 (3) 的贡献满足

$$
\begin{aligned}
d_n Q_1(E+1)-a_n\left[\tfrac12Q_0(E)+\tfrac16 A_0(E)\right]
&\le a_n\left[\frac{2x-E}{6(E+s)^2}-\frac{E}{6(E+s+2)^2}\right]\le0 .
\end{aligned}
\tag{5}
$$

$n=0$ 时第一步取等，两个有潜在奇点的项 $(e-3)^{-2},(e-3)^{-1}$ 都已经消失。$n\ge1$ 时 $E\ge 2x+2>3$。所以在 $x$ 与 $1/2$ 保持正距离时，整族标量对 (3) 的贡献可按总权重一致控制，无需关于 $|e-3|$ 的下界。

## 自旋二项

在相同标量的 OPE 中，自旋 $\ell\ge2$ 的标量后代至少需要 $\ell$ 个导数，故 $E\ge5$。它在 (3) 第二个和式中只给非正项。自旋 $\ell\ge4$ 的矢量后代至少需要 $\ell-1$ 个导数，故 $E\ge8$。自旋二的矢量后代在第一级之后至少为第三级，$E\ge6$。这里使用相同标量的标准三点张量结构，不会激发含单个反对称张量的另一宇称后代。

设 $\mathcal T$ 是单位归一的自旋二初级态，维数 $3+\gamma$，令

$$
\langle\mathcal T_{ij}|\phi(n)|\phi\rangle
=\lambda_{\mathcal T}(n_i n_j-\delta_{ij}/3),\qquad
\langle\mathcal T_{ij}|\mathcal T_{kl}\rangle
=\frac{\delta_{ik}\delta_{jl}+\delta_{il}\delta_{jk}}2-\frac{\delta_{ij}\delta_{kl}}3 .
$$

令 $|V_i\rangle=\sum_k P_k|\mathcal T_{ki}\rangle$。$[K_j,P_k]$ 给出范数矩阵 $(10\gamma/3)\delta_{ij}$，其中 $\sum_k\langle\mathcal T_{ki}|\mathcal T_{kj}\rangle=(5/3)\delta_{ij}$。对 $r^{3+\gamma-2x}(n_k n_i-\delta_{ki}/3)$ 施加 $2z_k(z\cdot\partial+x)-|z|^2\partial_k$，求和并取 $z=n$，得到 $(2\gamma/3)n_i$。于是 $\gamma>0$ 时

$$
p_{1,4+\gamma}^{\mathcal T}=\frac{2\gamma}{45}\lambda_{\mathcal T}^2.
\tag{6}
$$

$\gamma=0$ 是零范数散度，从和式删除。记 $M=\sum_E p_{1,E}$，由 (3)–(6) 推出

$$
\boxed{\displaystyle
\mathcal L\le
\frac{x}{3s^2}
+\frac2{45}\sum_{0<\gamma<2}\lambda_{\mathcal T}^2
\left(\frac1\gamma-\frac{\gamma}{(5+s+\gamma)^2}\right)
+\left(\frac14-\frac1{(7+s)^2}\right)
\left(M-\frac2{45}\sum_{0<\gamma<2}\gamma\lambda_{\mathcal T}^2\right).
}
\tag{7}
$$

这里 $4+\gamma+s+1=5+s+\gamma$，且 $Q_1(E)$ 在 $E>4$ 递减。最后一个括号可以再减去已知的全部标量矢量后代权重，原因是这些后代已在 (5) 一并处理。对 $u=0$，若 (7) 右侧有正上界 $U(x)$，便有

$$
b(x)R(x)=\frac{\pi^2}{96h_*}\ge
\frac{\pi^2 x}{192y\,U(x)}.
\tag{8}
$$

### 可选的更紧余项

若 $j=1$ 的 $E<4$ 权重已知，利用 $H_1(y+1)=0$，可在 (7) 中将最后一项改为

$$
\frac{y+1}{7+s}
\left[-\sum_{E<4} p_{1,E} A_1(E)
-\frac2{45}\sum_{0<\gamma<2}\gamma\lambda_{\mathcal T}^2 A_1(4+\gamma)\right].
\tag{9}
$$

因为对于 $E\ge6$ 有 $Q_1(E)/A_1(E)=2(y+1)/[(E-4)(E+s+1)]\le(y+1)/(7+s)$。所有遗漏的 $E>4$ 态在 $A_1$ 和中为正。$E<4$ 的矢量只来自 $e<3$ 的标量一级，故首项为 $-\sum_{e<3}(e/6)\lambda_{\phi\phi e}^2 A_1(e+1)$。已知的其余标量也可从括号中扣除相应 $A_1$ 贡献。

## 对短程端点的检验

若 $x\downarrow\delta>1/2$ 时满足四点上界，$u=0$，仅一个自旋二初级态的 $\gamma\to0^+$，其他自旋二维数一致远离三，则 (3) 实际给出

$$
\frac{x}{2y}h_*=\frac{2\lambda_{\mathcal T}^2}{45\gamma}+O(1).
\tag{10}
$$

理由是非奇异项可按总权重控制。特别是 (5) 在 $n=0$ 取等，在 $n\ge1$ 距离三至少 $2\delta-1$。自旋二以上的零角动量能量至少五，其余矢量的 $Q_1$ 一致有界。若此分支趋于唯一的平移应力张量，Ward 归一给出 $\lambda_{\mathcal T}^2\to9\delta^2/(64\pi^2 C_T)$，于是

$$
\lim_{x\downarrow\delta}\frac{bR}{\gamma}
=\frac{5\pi^4 C_T}{6\delta(3-\delta)} .
\tag{11}
$$

它与旧单元 [交叉曲率](https://github.com/TheorySwampland/three-dimensional-cft/blob/cf4c3355716977d5ae02b51f6b88f945d62e413c/research/three-dimensional-ct-sphere-free-energy-bound/work/crossover-curvature.md) 的短程斜率关系一致。这里用的是径向谱、正性和消去式，不要求两个函数在端点分别可导。即使端点关系成立，仍须控制全区间的 (8) 才能给出足够强的绝对下界。

## 方向性检查

不能直接将 $\gamma\le 2x-1$ 代入 (7) 得到 $U$，所需方向相反。右侧对近守恒谱敏感，尤其需要 $\sum\lambda^2/\gamma$ 的上界。$u=0$ 的条件也独立于 $p_{0,3}=0$。若只知 $u\ge0$，(2) 控制 $h_*$ 的方向与目标相反。混合标量共振消掉的事实没有消掉矢量风险。

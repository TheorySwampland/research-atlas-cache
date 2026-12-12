# 部分能量在超奇异点的消失判据

本次推导。沿用[同一套子群标号](orbifold-character.md)。设 $V$ 满足原题，有限群 $G$ 的不动代数满足该文的强有理性、正性条件，有给定的横截扩张。以下公式都使用这份扩张所选的平凡化。取 $p=2$ 或 $3$，$A\subset G$ 为阶与 $p$ 互素的阿贝尔群，$s\in N_G(A)$，记 $H=\langle A,s\rangle$。令 $x$ 是[超奇异曲线](stabilizer.md)上的全水平点，水平 $m\ge3$，$p\nmid m$，$\exp A\mid m$。

**判据。** 取 $u,v\in A$。假设在特殊纤维上，所选曲线有保持不变微分的自同构 $\delta$，在改变水平基时把 $(u,v)$ 送到 $(sus^{-1},svs^{-1})$。并假设在某个整 Weierstrass 坐标中，$\delta$ 将横坐标平移一个非零常数。若有 $e\in (V^H)_2$ 满足以下条件，则
\[
 \boxed{\ \overline{F(u,v)}(x)=0.\ }\tag{1}
\]

* $L_1 e=0$，$L_2 e=d\mathbf1$，$d\in\mathbb Z_{(p)}^\times$。
* 对每个 $a\in A$、每个简单 $V^H$ 模 $M^H_{a,\pi}$，算子 $e_1$ 在每个分次的迹都是同一数域中的 $p$ 处整元。

只要求 $e$ 在 $H$ 下不动，$s$ 可以是原作用群中某个高阶元的幂。若使用与给定约定相反的基变换，只要同时将 $\delta$ 取逆即可。具体地，取标在 $\mathbb C/(\mathbb Z\tau+\mathbb Z)$ 上的有序基 $(\tau/m,1/m)$。模矩阵 $\gamma$ 在拉回时将基换为原基右乘 $\gamma^{\mathsf t}$，行标号 $(u,v)$ 换为 $(u,v)\gamma$。若 $\delta$ 在该基上的矩阵为 $M$，就取 $\gamma\equiv M^{\mathsf t}\bmod m$。三处 $\delta:(X,Y)\mapsto(X+1,Y)$ 适用。二处四元数群的每个四阶元也适用。

## 加一个辅助挠点

在 $V^H$ 的模型中将 $F(a,b)$ 的每个普通特征标换为插入 $e_1-d/12$ 的迹，记为 $B(a,b)$。因为
\[
 e-\frac{2d}{24n}\omega
\]
是环境初级态，而 $\omega-n\mathbf1$ 具有 Zhu 权二，$e-d\mathbf1/12$ 也具有 Zhu 权二。由 [Zhu 模变换，vEMS 定理 2.1](https://arxiv.org/pdf/1507.08142#page=4)，[模矩阵计算](orbifold-character.md#模变换的符号)对该插入原样适用。因此 $B$ 按权二作同一基变换，且在 $H$ 下同时共轭不变。未插入的 $F$ 在子群和全群两套标号中一致。

对 $m$ 水平基给出的一个非零 $m$ 挠点 $P$，令
\[
 h_P=(2\pi i)^{-2}\wp(P;\tau),\qquad
 J_P(a,b)=B(a,b)+d\,h_P F(a,b).
\]
$h_P$ 是有标记挠点的权二形式，使用周期 $1,\tau$。在 Tate 曲线上
\[
 h_P=\frac1{12}+\sum_{k\in\mathbb Z}
      \frac{q^k w}{(1-q^k w)^2}-2\sum_{\ell\ge1}\frac{\ell q^\ell}{1-q^\ell},
 \qquad w=q^{i/m}\zeta_m^j,\quad (i,j)\ne(0,0)\bmod m .
\]
参见 [Kedlaya 的 Tate 曲线讲义](https://kskedlaya.org/18.727/tate-curve.pdf#page=2)。常数 $1/12$ 也可在 $w\to1$ 时由 $\wp$ 的零常数项确定。故 $h_P-1/12$ 在 $p$ 处有整展开，因遇到 $1-\zeta_m^j$ 作分母时它是单位。于是 $J_P(a,b)$ 在所有尖点展开都整。这里用到基变换仍给 $A$ 内的标签和非零挠点。用[全水平整性证明](stabilizer.md#整性与取值)，每个 $J_P$ 都能在特殊纤维上取值。

改变基后挠点变为 $\delta P$。由于 $e$ 被 $s$ 固定、微分被 $\delta$ 固定，在 $x$ 处有
\[
 \overline{J_{\delta P}(u,v)}(x)=\overline{J_P(u,v)}(x).
\]
另一方面两式的差是 $d(h_{\delta P}-h_P)F(u,v)$，这里 $\delta P$ 在特征零指变化后的水平标号。短方程取 $Y=(2\pi i)^{-3}\wp'/2$，则微分 $dX/(2Y)=2\pi i\,dz$ 与 Tate 微分 $dw/w$ 一致。相同微分下两个短 Weierstrass 横坐标的差正是任一 Weierstrass 模型中横坐标的差。事实上坐标变换只有一个共同平移，若换微分再乘一个共同的单位。非零素于 $p$ 的挠点都不约化到原点，故横坐标差可以在好约化方程中直接约化，按假设是非零常数。这证明 (1)。该论证从未分别约化带分母的 $B$ 或 $h_P$。

## 三处的格应用

设 $3\nmid n$，$V=V_L$ 为秩 $24n$ 的正定偶幺模格 VOA。设 $s$ 的阶为三，在 $A$ 上满足 $1+s+s^2=0$，$A$ 至多二生成，非平凡。此时上述 $e$ 总能取到。

事实上[三阶 Sylow 定理的证明](three-group.md#可用的-cartan-子空间)给出如下二择一。或存在 $H$ 不动的秩 $r$ 部分 Heisenberg 应力张量，$3\nmid r$，在 $V$ 和每个 $V(a)$ 的能谱在三处整。或 $s$ 的型为 $8n\bmod3$。第二种违反横截扩张限制到三阶子群给出的型零。第一种取该应力张量作 $e$，则 $d=r/2$。为核实第二项假设，对 $M^H_{a,\pi}$ 选 $\pi|_{\langle a\rangle}$ 中任一特征，由[限制公式 (5)](orbifold-character.md#同时构造子群扩张)可知该简单模出现在相应循环模的限制中。循环模型中的磁荷扇区位于某个 $V(a^k)$ 中，故所有能量迹在三处整。若 $a=1$ 直接用 $V$。特别地，若 $A$ 为格特征群且 $s$ 保持标准 Heisenberg 空间，只须在整个格中找 $s$ 稳定、三进幺模且秩为三进单位的投影。不存在这种投影时，三阶不动格和移动格的本征重数相同，位移项为零模三，振子项为 $8n$，同样矛盾。

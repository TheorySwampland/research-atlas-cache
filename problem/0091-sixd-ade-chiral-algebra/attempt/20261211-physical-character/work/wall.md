# 从单根墙得到全部 ADE 的普通上界

**代数定理。** 设能在平直张量支构造下述线性映射。此时无需援引特殊级别下的筛子核定理，也无需假定主 W 子代数已构造在物理代数内。令 $E=\mathfrak h_{\mathbb R}$ 为实 Cartan，取标准根长二，$\mathcal H(E)$ 为秩 $\dim E$ 的真空 Heisenberg 空间，按振子权分级，记正交电流为 $J^i$。

* 每个正则实室有一个保 $H$、保真空的单射 $\mu:V_{\mathfrak g}\to\mathcal H(E)$。
* 相互作用的秩一物理理论满足 $V_{A_1,1}=0$。对 $A_1$ 的映射，真空两点和应力张量对物理场的**非负 OPE 模**相容。尤其 $\mu(T)_{(n)}\mu(a)=\mu(T_{(n)}a)$ 对 $n\ge0$ 成立。这里取物理 $c=25$，另见[中心荷论证](central.md)。
* 在一个固定室的每面单根墙 $\alpha_i^\perp$，同一个像落在
$$
\mu_{A_1}(V_{A_1})\,\otimes\,\mathcal H(\alpha_i^\perp)
\tag{1}
$$
中。只要求子空间包含。不同根的秩一映射允许不同的电流定向。

则
$$
\dim V_{\mathfrak g,h}\le [q^h]\prod_i\prod_{n\ge0}(1-q^{d_i+n})^{-1}.
\tag{2}
$$
下文先证明上述代数定理。现有[最高符号比较](compare.md)将第三项再减弱为每面墙各有自己的映射，仅要求最高无导数项相同。应用时只需所有像的最高符号空间相同，(3) 仍成立。

## 秩一只用正模

令 $J(z)J(0)\sim z^{-2}$。$\mu(T)$ 的权为二，故为 $a:JJ:+b\partial J$。二阶极点必须等于 $2\mu(T)$，四阶极点非零。用 $:JJ:$ 自乘二阶极点为 $4:JJ:$，可知 $a=1/2$。于是 $T_b=:JJ:/2+b\partial J$ 为 Heisenberg 空间的共形向量，$c=1-12b^2=25$。$b$ 的号数不重要。

记 $U$ 为 $T_b$ 的 Virasoro 真空子模。以电流个数过滤，$L_{-n_1}\cdots L_{-n_k}1$，$n_i\ge2$，最高项是
$$
\prod_i\frac{\partial^{n_i-2}(J^2)}{2(n_i-2)!}.
$$
这些有序多项式线性独立，因为在 $J\ne0$ 处各阶 $J^2$ 的 jet 变元替换的对角元为 $2J$。所以
$$
\operatorname{ch}(\mathcal H(\mathbb R)/U)=q\prod_{m\ge1}(1-q^m)^{-1}.
$$
$L_1J=-2b\,1,\ L_{n\ge2}J=0$，故 $J$ 的陪集为权一最高向量。$c=25$ 的 Kac 行列式零权为 $h_{r,s}=1-(r+s)^2/4,\ r,s\ge1$，没有权一。故它生成的 Verma 模简单，按角色已占满商。这里也可用已有[秩一物理论证的行列式约定](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/work/physical-completeness.md#rank-one-consequence)。

若 $\mu(V_{A_1})$ 在该商中的像非零，取最低非零权。由于所有正 Vir 模都保持这个像，最低项必须是商中唯一的最高权线，权为一。但相互作用理论无权一谐和场。按 [BRvR 附录 C](https://arxiv.org/html/1404.1079v2#A3) 的表，权一只能来自维二半 BPS 自由张量，已排除。故 $\mu(V_{A_1})\subset U$。没有用未知的正规乘积相容性，也没有要求 $\mu(V_{A_1})$ 事先包含全部 $U$。

## 同一过滤中的所有简单根

回到 $\mathcal H(E)$。取全局电流个数过滤，分级空间为
$$
\mathbb C[J_\infty E_{\mathbb C}]=
\mathbb C[x_j^{(m)}\mid 1\le j\le\ell,\ m\ge0],\qquad
\partial x_j^{(m)}=x_j^{(m+1)} .
$$
各 $x_j^{(m)}$ 的权为 $m+1$。按秩一证明，$U_\alpha\otimes\mathcal H(\alpha^\perp)$ 的最高符号空间恰为
$$
B_\alpha=\mathbb C[J_\infty(E_{\mathbb C}/s_\alpha)] .
$$
在选择法向坐标 $x$ 与切向坐标 $y_j$ 后，右边就是 $x^2,y_j$ 的所有导数生成的多项式环。张量基的最高符号线性独立，所以线性组合不会给出其它符号。$b$ 的变化不影响这个结论。由 (1)，给物理像取**诱导**过滤，有
$$
\operatorname{gr}\mu(V)\ \subseteq\
\bigcap_{\alpha\ {\rm simple}} B_\alpha .
\tag{3}
$$
这个过滤无须与物理 R 过滤一致。

## 交集引理

用 $W$ 表示 Weyl 群。对任意有限 jet 阶 $m$，记 $X=J_m E_{\mathbb C}$，$Y=J_m(E_{\mathbb C}/W)$。则在 $\mathbb C[X]$ 中
$$
\bigcap_{\alpha\ {\rm simple}}\mathbb C[J_m(E_{\mathbb C}/s_\alpha)]
=\mathbb C[Y].
\tag{4}
$$

一边显然。取交集中的 $f$。它被每个简单反射固定，故为 $W$ 不变量。用共轭得它也在每个根反射的子环中。在基点为正则点的开集上，$E_{\mathbb C}\to E_{\mathbb C}/W$ 是有限 étale 的 $W$ 主丛。形式 étale 提升给 $X_{\rm reg}=E_{\rm reg}\times_{E_{\rm reg}/W}Y_{\rm reg}$，故 $f$ 在此来自 $Y_{\rm reg}$ 的正则函数 $g$。视 $g$ 为 $Y$ 上的有理函数，它的极点只能落在基点判别式的逆像。

关于复点的稳定子，写 $x=a+ib$。取一般实数 $\lambda$，使 $a+\lambda b$ 只落在包含 $x$ 的那些根墙上。固定 $x$ 的任一 Weyl 元也固定这个实点。由实室的作用，正则点稳定子平凡，只有一面墙时稳定子恰为相应二元群。

对判别式任一不可约分量，取支配它的反射超平面 $\alpha^\perp$。避开其它反射超平面，稳定子恰为 $\{1,s_\alpha\}$，故
$$
E_{\mathbb C}/s_\alpha\longrightarrow E_{\mathbb C}/W
$$
在该分量的一般点 étale。可直接看完成局部环，两边均为同一形式幂级数环对同一二元群取不变。其 $m$ 阶 jet 映射在该处也 étale，且支配相应的基点除子，因任意 jet 都能由选定的基点提升。$g$ 拉回该 jet 空间恰等于由 $f\in B_\alpha$ 给出的正则函数。两者在 $X$ 上作为有理函数相同，而 $X\to J_m(E_{\mathbb C}/s_\alpha)$ 在正则开集上支配。极点若有，在这个 étale 拉回后仍为极点，矛盾。故 $g$ 无余维一极点。Chevalley 定理给 $Y$ 为仿射空间，因而 $g$ 为多项式。证毕。

各固定权只需有限阶，秩一 jet 子环里若有更高阶变量，可按权齐次分解后截断。故 (3)、(4) 给出的上界是基本不变量 $f_i$ 的导数环。其自由性由 Chevalley Jacobian 在正则点逐阶的三角替换给出，权正是 $d_i+n$。这证明 (2)，同时排除半整数非整数权。

仅知道一般 $W$ 不变性会给过大的环，旧稿[秩一例子](https://github.com/TheorySwampland/sixd-chiral-algebra/blob/30f74d70bb92d40f7f9296cb1ec7b5b86b5c208d/research/sixd-ade-chiral-algebra/work/jet-symbol.md#failure-of-the-naive-invariant-jet-replacement)已说明这一点。此处真正排除判别式分母的是每面墙上更强的秩一符号条件。(2) 与旧稿的物理 PBW 下界、全量子 OPE 证明搭配即可完成目标。

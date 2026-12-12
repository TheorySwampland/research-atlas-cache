# 可动整类的统一有效倍数

本次推导，atlas-56。已作同端独立纸面核对，未外部审定。需要下列已有的纤维化有界性及三维极小模型结论。这里只讨论[题定](../../../problem.md)的光滑 $X$，且基本群有限。

**引理。** 存在绝对整数 $m_0>0$，使每个这类 $X$ 的每个非零整数值类 $P$，若有某个正倍数由无固定除子的非空线性系表示，则有整数 $1\le j\le m_0$，使 $jP$ 有非零有效整除子代表。也可以统一用 $m_0!$。只要求数值代表，不指定模挠提升。

## 移到半丰沛模型

选上述倍数系的一般成员，乘充分小正有理数得 klt 边界，按该方向做三维极小模型程序。不会有除子收缩，因为线性系无固定除子，这一性质在小变换后保持。由[三维好极小模型](https://arxiv.org/abs/2406.07307)和[三维光滑 flop](https://doi.org/10.1017/S0027763000001240)，有限次 flop 后得到光滑射影 $X'$，$P$ 的严格变换 $P'$ 仍为整类，nef，且有正倍数给实际纤维连通的态射。这里已给可动的有效倍数，不需要对任意 nef 类作数值半丰沛性假设。$X'$ 仍有平凡典范丛及两项结构层消没，基本群也不变，因为去掉复余维至少二的闭集不改变光滑簇的基本群。

若 $P'$ big，Kawamata–Viehweg 消没和 Riemann–Roch 即给 $h^0(P')\ge (P')^3/6>0$，第二 Chern 数配对由 Ricci-flat 半稳定性及极限非负。否则写 $f:X'\to B$ 为半丰沛映射，$P'\equiv f^*L$，其中 $L$ 是正规射影底上的 ample 有理 Cartier 类，$\dim B=1,2$。

## 所用的多截面界

这里只需一般纤维有次数一致有界的多截面，亦即有整子簇对 $B$ 占优且泛有限次数 $j\le m_0$。为明确版本与范围，可如下取得。

* $\dim B=2$ 时一般纤维为 genus one 曲线。用 [Filipazzi–Hacon–Svaldi, 2112.01352v2, Propositions 6.5、6.13 合 Theorem 6.18 及 Theorem 1.1 的证明](https://arxiv.org/pdf/2112.01352v2#page=49)，其结果对三元组 $(X',B,f)$ 适用。$X'$ 光滑，terminal 且 $\mathbf Q$-factorial，$K_{X'}\sim0$，两项消没也成立。
* $\dim B=1$ 时底为 $\mathbf P^1$，一般纤维为 K3 或阿贝尔曲面。用 [Engel–Filipazzi–Greer–Mauri–Svaldi, 2507.00973v1，Definition 2.27 及 Theorem A](https://arxiv.org/pdf/2507.00973v1#page=3) 的纤维化双有理有界性，参照 [Proposition 3.15](https://arxiv.org/pdf/2507.00973v1#page=25)、[K3 情形的 Theorem 4.18](https://arxiv.org/pdf/2507.00973v1#page=52)、[阿贝尔曲面的 Theorem 7.4](https://arxiv.org/pdf/2507.00973v1#page=100) 及 [Corollary 8.3 的证明](https://arxiv.org/pdf/2507.00973v1#page=110)。这里 $H^2(\mathcal O)=0$ 保证 Picard type，K3 只有一种解析变形类，曲线底为有理连通。基本群有限保证 ICY 假设。任一连通准 étale 覆盖因光滑底上的纯性均 étale，仍有有限基本群，故没有全纯一形式，由三维平凡典范类和 Serre 对偶也没有全纯二形式。
* 在以上有限型模型中取相对很 ample 类，按一般纤维的 Hilbert 多项式分层后，可用固定次数的完全交在一般纤维上取有界正次数的零循环。分层所需有限性也可由对总空间至底的射影态射作扁平分层得到。只用双有理有界性时，先在基底函数域的同构开集内取该零循环，因函数域无限，一般切割可避开真闭子集。取任一分支闭包给所求多截面。这一步依赖的是带映射的有界性，仅有总空间的有界性不直接给出这个结论。

## 由多截面消去分母

取 $\mu:\widetilde B\to B$ 光滑射影解消，令 $A=\mu^*L$。消解多截面到 $\widetilde B$ 的有理映射，得到光滑 $S$、$\sigma:S\to X'$、以及次数 $j$ 的泛有限 $g:S\to\widetilde B$。由投影公式
$$
                   g_*\sigma^*P'\equiv jA .
$$
故 $jA$ 有整 Cartier 代表 $M$，是 nef-big。曲线底时显然有效。

在曲面底时 $q(\widetilde B)=p_g(\widetilde B)=0$，因底的全纯形式经有理映射拉回并延拓后在 $X'$ 上消失。还需要 $A K_{\widetilde B}\le0$。取映射解消 $u:Y\to X'$、$v:Y\to\widetilde B$，记 $P_K=u_*v^*K_{\widetilde B}$。二次外微分给出 $\mathcal O_{X'}(P_K)\to\Omega^2_{X'}\simeq T_{X'}$ 的非零映射，先在 $u$ 的同构开集计算再延拓。由半稳定性，对 ample 整 $J$ 和任意 $\epsilon>0$，
$$
             (P'+\epsilon J)^2P_K\le0 .
$$
常数项为零，一次项除以二等于 $(\deg J|_{F})A K_{\widetilde B}$，其中 $F$ 为一般纤维。这是用 $u^*P'\equiv v^*A$ 后的投影公式。于是 $MK_{\widetilde B}\le0$，曲面 Riemann–Roch 和 $H^0(K_{\widetilde B}-M)=0$ 给
$$
              h^0(M)\ge1+(M^2-MK_{\widetilde B})/2>0 .
$$
将有效代表在 $Y$ 上拉回再推到 $X'$，给出 $jP'$ 的有效整代表。推前也保持所需等价，因为用的是有理线性关系或数值上例外方向的商。具体地，$\operatorname{Pic}^0(\widetilde B)=0$ 使 $M\sim_{\mathbf Q}jA$，且 $\operatorname{Pic}^0(X')=0$，故可以全部用有理线性等价。

最后把有效整代表严格变换回 $X$。小变换保持有理线性等价，所得数值类为 $jP$。这证明引理。

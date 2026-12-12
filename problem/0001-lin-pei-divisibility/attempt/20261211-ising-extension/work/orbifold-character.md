# 全纯扩张与子群的 orbifold 特征标

设 $V$ 是中心荷 $c=24n$ 的强有理全纯复 VOA，$G\leq\operatorname{Aut}V$ 有限。假设 $A=V^G$ 强有理，且除真空模外每个简单 $A$ 模的最低权都为正。给定 $A$ 的全纯共形扩张 $Z$。这里扩张取单纯、CFT 型且共形向量相同，特征标 $\operatorname{ch}M$ 总带平移 $-c/24$。若给定的有限群作用不忠实，先换成作用的像。

对 $B\subset V$，称 $V$ 中出现的简单 $B$ 模为电模。称 $B$ 的扩张与 $V$ 横截，若扩张中出现的电模只有一份 $B$。这是关于简单模同构类的条件。

**定理。** 存在子群 $D\leq G$ 和在 $A$ 上恒等的嵌入 $V^D\hookrightarrow Z$，使 $Z$ 作为 $V^D$ 的扩张与 $V$ 横截。可同时选取带范畴等价
\[
 \operatorname{Rep}(V^P)\simeq \mathcal Z(\mathrm{Vec}_P)
 \qquad (P\leq D),
\]
其中 $V$ 对应单位元次的函数代数 $\mathbb C^P$。在 $P=D$ 的等价中，$Z$ 对应按群元素分次、带共轭作用的群代数 $\mathbb C[D]$。在每个 $P$ 的等价中，$\mathbb C[P]$ 给出 $V^P$ 的一个实际的强有理全纯共形扩张 $Z_P$，与 $V$ 横截，且可取 $Z_D=Z$、$Z_{\{1\}}=V$。

以 $M^D_{g,\pi}$ 记模型中由 $g\in D$ 和 $\pi\in\operatorname{Irr}C_D(g)$ 指定的简单 $V^D$ 模。标签按同时共轭识别。写 $\chi_\pi(h)=\operatorname{Tr}\pi(h)$。对交换对定义
\[
 F(g,h;\tau)=\sum_{\pi\in\operatorname{Irr}C_D(g)}
        \chi_\pi(h)\operatorname{ch}M^D_{g,\pi}(\tau). \tag{1}
\]
则有
\[
 \boxed{\displaystyle
 \operatorname{ch}Z_P(\tau)
   =\frac1{|P|}\sum_{\substack{g,h\in P\\ gh=hg}}F(g,h;\tau)}
 \qquad(P\leq D). \tag{2}
\]
同一族 $F$ 满足
\[
 \begin{aligned}
 F(xgx^{-1},xhx^{-1};\tau)&=F(g,h;\tau) &&(x\in D),\\
 F(g,h;-1/\tau)&=F(h,g^{-1};\tau),\\
 F(g,h;\tau+1)&=F(g,gh;\tau).
 \end{aligned} \tag{3}
\]
固定 $g$，逐个 $q$ 次幂的系数作为 $h$ 的函数都是 $C_D(g)$ 的有限维复表示的特征标。整个构造不需要预先指定 $V(g)$ 上的中心化子算子。

## 扩张与代数对象

这里说明将使用的对应及其正性条件。记 $\mathcal C=\operatorname{Rep}(A)$。由 [Dong–Ng–Ren，§5 及定理 6.1 的证明](https://arxiv.org/pdf/2108.05225#page=16)（下称 DNR），在题设正性下，$\mathcal C$ 中非零对象的范畴维数为正且等于 Frobenius–Perron 维数。下文用 $\operatorname{FPdim}$ 记后者。

由 [Huang–Kirillov–Lepowsky 定理 3.2、3.4](https://arxiv.org/pdf/1406.3420#page=14) 和 [Creutzig–Kanade–McRae 定理 3.65](https://arxiv.org/pdf/1705.05017#page=85)，扩张对应于连通、交换、扭转为恒等的代数对象，扩张的模范畴对应于局部模范畴，且此对应保持编织张量结构。这里连通指单位对象的重数为一。代数态射保持单位和乘法，按上述对应就是保持真空和顶点算子的态射。对扩张塔，忘掉局部模结构即限制到较小的 VOA，较大扩张的乘法经相对张量积的商映射拉回就是原乘法。

有两点可保证下文用此对应得到要求的 VOA。

* 单纯扩张的代数对象 $L$ 可分。的确，投影到单位对象得到的乘积配对 $L\otimes L\to L\to\mathbf1$ 的核是理想。理想给出正则模的子模，故由单纯性和配对非零知核为零。由 [Davydov–Müger–Nikshych–Ostrik 例 3.3(ii)](https://arxiv.org/pdf/1009.2117#page=7) 及 $\dim L>0$ 得可分性。反过来，连通可分交换代数的正则模半单，且自同态空间同构于 $\operatorname{Hom}(\mathbf1,L)$，故为简单模。若扭转为恒等，上述对应给出单纯扩张。正性和连通性保证它是 CFT 型。由 [McRae 定理 1.2(1)](https://arxiv.org/pdf/2103.07657#page=3) 及非零范畴维数，这些单纯扩张强有理。
* 对连通可分交换代数，局部模范畴的 Frobenius–Perron 维数为 $\operatorname{FPdim}(\mathcal C)/\operatorname{FPdim}(L)^2$，见 [Davydov–Müger–Nikshych–Ostrik 推论 3.32](https://arxiv.org/pdf/1009.2117#page=15)。所以全纯性恰对应于这个比值为一，称这样的代数为拉格朗日代数。

特别地，$V^K$ 对每个 $K\leq G$ 都是强有理的。下节的函数代数识别直接给出其连通性和可分性。其非真空简单模也有正最低权，因为限制到 $A$ 后权非负，若含权零态则含 $A$ 真空模，由自由模与忘却函子的伴随关系，它接收来自 $V^K$ 正则模的非零同态，故本身就是 $V^K$ 真空模。故以上正性结论可在塔中重复使用。所有这类限制都是有限直和，因为共形向量相同、分次有限维且基代数只有有限种简单模。

## 取电模部分并消去三余圈

由 [DNR §3](https://arxiv.org/pdf/2108.05225#page=9)、[定理 6.1、6.2、6.3](https://arxiv.org/pdf/2108.05225#page=16) 及[定理 7.1](https://arxiv.org/pdf/2108.05225#page=24)，有某个规范化三余圈 $\alpha$ 和带指定 $\operatorname{Rep}(G)$ 嵌入的编织等价
\[
 \mathcal C\simeq\mathcal Z(\mathrm{Vec}_G^\alpha).
\]
电模对应单位元次的表示。在这个识别下，$V$ 是左平移作用下的 $\mathbb C^G$，每个 $V^K\subset V$ 就是右 $K$ 不变的函数子代数 $\mathbb C^{G/K}$。这里用到 DNR 定理 6.3 证明中的同一代数同构，因而同时保持子群之间的包含关系。

用 [Davydov–Simmons 定理 2.11](https://arxiv.org/pdf/1603.04650#page=11) 及[推论 2.21、注 2.22](https://arxiv.org/pdf/1603.04650#page=20)（下称 DS）描述 $Z$ 对应的拉格朗日代数 $L$。有 $D\leq G$ 及 $D$ 上二上链 $\gamma$ 使
\[
 L_1\simeq\mathbb C^{G/D},\qquad
 p_D L\simeq\mathbb C[D,\gamma],\qquad
 d\gamma=\alpha|_D. \tag{4}
\]
这里下标 $1$ 表示群单位元次，即所有电模成分的直和。按分次取此直和后，乘法在其上封闭。选定第一式的代数同构，子代数的包含 $L_1\hookrightarrow L$ 就给出所求 $V^D\hookrightarrow Z$。第二式中的 $p_D$ 是陪集 $D\in G/D$ 的指示函数。在 $\mathbb C^{G/D}$ 的局部模上取这一纤维，是到 $\mathcal Z(\mathrm{Vec}_D^{\alpha|_D})$ 的编织等价。它将 $V$ 送到 $\mathbb C^D$，将每个 $V^P$（$P\le D$）送到 $\mathbb C^{D/P}$，因为纤维就是投影 $G/P\to G/D$ 在 $D$ 上的原像。

现在用给定扩张在 (4) 中的 $\gamma$ 选定一次平凡化。按 [DS 式 (4)、(10)](https://arxiv.org/pdf/1603.04650#page=7) 和[式 (22)](https://arxiv.org/pdf/1603.04650#page=19) 的约定，取齐次基 $u_g$ 使 $u_g u_h=\gamma(g,h)u_{gh}$，并令 $u_1$ 为单位。结合律是
\[
 \gamma(h,k)\gamma(g,hk)=\alpha(g,h,k)\gamma(g,h)\gamma(gh,k).
\]
因此从 $\mathrm{Vec}_D^{\alpha|_D}$ 到 $\mathrm{Vec}_D$ 的恒等分次函子 $F_0$，配上从 $F_0(X)\otimes F_0(Y)$ 到 $F_0(X\otimes Y)$ 在次数 $(g,h)$ 乘 $\gamma(g,h)^{-1}$ 的张量同构，就成为张量等价。它诱导中心的编织等价，且在单位元次的表示上恒等，因为二上链已规范化。乘法变为 $u_g u_h=u_{gh}$。编织交换律 $u_g u_h=(g\cdot u_h)u_g$ 又迫使 $g\cdot u_h=u_{ghg^{-1}}$。这就使 $Z$ 对应于通常的 $\mathbb C[D]$，其电模部分只有单位。这里若把 $\gamma$ 换成任意另一平凡化，给定扩张的乘法可能还带有二余圈。

等价到无扭中心后使用其标准带结构。确实，源端的正范畴维数和目标端通常向量空间维数都是 Frobenius–Perron 维数。两个带结构的扭转之比是恒等函子的张量自同构，在简单对象上按标量改变相应的枢轴维数。于是此比值处处为一。这里及以下取 VOA 扭转为 $\exp(2\pi iL_0)$，编织约定见 [DNR §4](https://arxiv.org/pdf/2108.05225#page=11)。

## 同时构造子群扩张

现在只在 $\mathcal Z(\mathrm{Vec}_D)$ 中工作。对象是按 $D$ 分次的空间，带把次数 $g$ 送到 $xgx^{-1}$ 的 $x\in D$ 作用。编织将 $u_g\otimes v$ 送到 $g\cdot v\otimes u_g$，扭转在次数 $g$ 上就是 $g$ 的作用。简单对象由一个共轭类和在代表元处的中心化子不可约表示给出，见 [DS §2.1](https://arxiv.org/pdf/1603.04650#page=8)。

对于 $P\le D$，在 $\mathbb C^{D/P}$ 的局部模上再取 $P\in D/P$ 处的纤维。这就指定了定理中的 $P$ 模型。$V$ 对应 $\mathbb C^P$，故其简单成分正是全部单位元次对象中的简单对象。取群代数 $\mathbb C[P]$，用群元素分次，$P$ 作共轭作用。这是连通的编织交换代数，扭转恒等。乘法的双模分裂为
\[
 u_g\longmapsto |P|^{-1}\sum_{a\in P} u_a\otimes u_{a^{-1}g},
\]
它保持分次及共轭作用，故代数可分。其维数为 $|P|$，中心的维数为 $|P|^2$，因而是拉格朗日代数。由前述扩张对应，得到实际的 $Z_P$。单位元次恰有一个平凡表示，故扩张横截。$P=D$ 时代数已是给定的 $Z$，$P=\{1\}$ 时取 $V$ 即可。

用 $M^P_{g,\rho}$ 表示相应的 $V^P$ 模。取 $g\in P$，$\rho\in\operatorname{Irr}C_P(g)$。从 $V^P$ 限制到 $V^D$ 的公式是
\[
 M^P_{g,\rho}\big|_{V^D}
 \simeq\bigoplus_{\pi\in\operatorname{Irr}C_D(g)}
  [\,\pi|_{C_P(g)}:\rho\,]\,M^D_{g,\pi}. \tag{5}
\]
事实上，取纤维的逆函子把 $P$ 分次空间 $U$ 送到 $D$ 等变丛 $D\times_P U$ 的各纤维直和，在 $xP$ 处把 $U_a$ 放在次数 $xax^{-1}$，忘掉函数代数作用即得上述限制。其分次只在 $[g]_D$ 上。一个从 $M^D_{g,\pi}$ 对应的分次空间到这直和的等变分次映射，由投影到 $P$ 处的纤维唯一决定。这里须给一个 $P$ 等变分次映射到 $U$，在 $[g]_P$ 外为零，在 $g$ 处可任取 $\operatorname{Hom}_{C_P(g)}(\pi|_{C_P(g)},\rho)$ 的元素。沿 $P$ 轨道延拓，再沿 $D$ 平移至全部纤维，就得到唯一的原映射。此论证不要求 $P$ 正规。

由 (5)，把 (1) 中的 $D$ 全部换成 $P$ 所得的函数，在 $g,h\in P$ 上恰等于原来的 $F(g,h)$，因为限制表示的特征标就是原特征标的限制。另一方面，$\mathbb C[P]$ 在每个共轭类上对应中心化子的平凡表示。故
\[
 \operatorname{ch}Z_P
  =\sum_{[g]_P}\operatorname{ch}M^P_{g,\mathbf1}
  =\sum_{[g]_P}\frac1{|C_P(g)|}\sum_{h\in C_P(g)}F(g,h).
\]
由同时共轭不变性，这正是 (2)。此不变性直接来自简单对象的标签。在 (1) 中，每个 $q$ 系数是以各模相应分次维数为重数的普通特征标之和，因而是实际表示的特征标。特别地 $F(1,1)=\operatorname{ch}V$。

还可核对单位元行。按 [DNR 定理 6.1 证明中的函子](https://arxiv.org/pdf/2108.05225#page=16)，$G$ 表示 $U$ 对应 $\operatorname{Hom}_G(U^\vee,V)$。在单位元次，从 $D$ 纤维回到 $G$ 的等变丛直和给出 $\operatorname{Ind}_D^G\pi$。故由 Frobenius 互反，$M^D_{1,\pi}$ 的分次维数就是 $\operatorname{Hom}_D(\pi^\vee,V)$ 的分次维数。于是 $F(1,h)$ 为 $V$ 上插入 $h^{-1}$ 的迹，也等于插入 $h$ 的迹，因为 $V$ 每个分次的非退化不变型都由 $D$ 保持。

## 模变换的符号

写 $\theta_X=\mathrm e(\rho_X)$，其中 $\rho_X$ 是简单模最低权，$\mathrm e(x)=\exp(2\pi i x)$。对 $X=M^D_{g,\pi}$，$\pi(g)=\theta_X I$，故 $\mathrm e(\rho_X)\chi_\pi(h)=\chi_\pi(gh)$。这给出 (3) 的 $T$ 变换，也说明 $F(g,h)$ 的指数属于 $|g|^{-1}\mathbb Z$。若允许一般的全纯中心荷，$T$ 变换的右端还要乘 $\mathrm e(-c/24)$。

为确定 $S$ 的逆元位置，从 Zhu 矩阵出发。由[模表示和 Verlinde 公式，van Ekeren–Möller–Scheithauer 定理 2.1、2.2](https://arxiv.org/pdf/1507.08142#page=4)，$S_{X0}\ne0$。它是 $\operatorname{ch}X(it)$ 在 $t\downarrow0$ 经模变换得到的真空首项系数，因唯一最低权零和特征标正性而为正。故 $S_{X0}/S_{00}$ 是正的融合维数，即对象的通常维数。由 $S^2$ 为取对偶和 $\sum_X(\dim X)^2=|D|^2$，有 $S_{00}=1/|D|$。

由 $TSTST=S$ 和 $S_{XU}S_{YU}=\sum_R N_{XY}^R S_{RU}S_{0U}$ 得
\[
 S_{XY}=\theta_X\theta_Y\sum_R N_{XY}^R\theta_R^{-1}S_{R0}
 =\frac1{|D|}\operatorname{Tr}_{X\otimes Y}
       \big((c_{Y,X}c_{X,Y})^{-1}\big). \tag{6}
\]
第一步是先在 $S_{XY}$ 的 $TSTST$ 展开中代入融合式，再对 $S_{R0}$ 用同一展开，公共的中心荷因子抵消。第二步使用扭转的平衡公式，$c_{X,Y}$ 表示编织。因而这里取逆双编织的迹。

设 $X=M^D_{g,\pi}$，$Y_b$ 表示 $Y$ 对应的分次空间在 $b$ 处的纤维。只有两个次数交换时才对 (6) 的迹有贡献。在交换的次数 $(a,b)$ 上，逆双编织分别按 $b^{-1}$ 和 $a^{-1}$ 作用。对 $a$ 的整个共轭类求和，得到
\[
 S_{XY}=\frac1{|C_D(g)|}\sum_{b\in C_D(g)}
           \chi_\pi(b^{-1})\operatorname{Tr}_{Y_b}(g^{-1}).
\]
乘 $\chi_\pi(h)$ 并对 $\pi$ 求和。由 $C_D(g)$ 的特征标列正交，只有 $b$ 在 $C_D(g)$ 内与 $h$ 共轭时有贡献，求和后恰为 $\operatorname{Tr}_{Y_h}(g^{-1})$。这就是 $F(h,g^{-1})$ 中 $\operatorname{ch}Y$ 的系数，证明了 (3) 的 $S$ 变换。全程只用了简单模的模变换，没有假设普通特征标线性无关。

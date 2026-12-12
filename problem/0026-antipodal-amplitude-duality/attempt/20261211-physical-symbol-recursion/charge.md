# 两个胶子对在固定总荷的降长

## 结论

采用 [OPE 稿式 (12)](ope.md) 的全阶胶子谱核、同片共轭支撑及无小费米子附着条件。记 $Q=e^{-2\tau}$，$A=e^{2\sigma}$。固定总荷 $M\ge2$，对 $a,b\ge1,\ a+b=M$ 的所有有序分拆求和并除 $2!$。两对胶子在三点 $\mathcal W_3$ 中的该项满足

$$
\boxed{\displaystyle
 \operatorname{length}_A
 [g^{2L}Q^M\tau^k]\mathcal W_{3,\mathrm{two\ gluon\ pairs}}
 \ \le\ 2L-3-k,\qquad L\ge4,\quad 0\le k\le L-4 .
} \tag{1}
$$

$L<4$ 或 $k>L-4$ 时系数为零。长度按变量计，有理或代数前因子单独保留。结合 [OPE 稿式 (23)](ope.md)，在相同条件下，任意固定 $M$ 的所有至少两对的无附着纯胶子态都不能影响正幂的长度 $2L-1$ 和 $2L-2$。此处须将 $\tau^k$ 也计入总长度。

[扭度四](four.md) 只用 $a=b=1$。总荷三也逐个分拆成立。总荷四开始，不能把 (1) 用于单个分拆。下文给出 $a=b=2$ 在 $g^8$ 的非零长度六分量。本证明还给出更小的字母表。完整固定总荷系数只需 $U=A^2$ 上的 $0,1$ 调和多对数乘有理前因子，可能的公共 $A^{-M}$ 单项式在外。式 (6) 给出每个 $M$ 的起始阶长度五，并证明上界可达。这里没有交换无穷扭度和与取长度。

## 谱核

取
$$
p=a/2+ir,\quad q=b/2+is,\quad t_1=a-p,\quad t_2=b-q,\quad
D=p+t_2=b+p-q .
$$

定义
$$
\mathcal T(p,q)=\pi^6\frac{\sin^2\pi(p-q)}{\sin^4(\pi p)\sin^4(\pi q)},
\qquad
P_a(p)=(1-p)_{a-1}^4,\qquad
R_{ab}(D)=\frac{(D-b)(a-D)}{D(M-D)(1-D)_{M-1}^2},
$$
其中 $(x)_n$ 为升阶乘。令 $U=A^2$。除去公共因子 $g^8 Q^M$ 及统计因子，每一有序分拆的完整系数积分为

$$
\frac{(-1)^M A^{-M}}{ab\,\Gamma(a)^2\Gamma(b)^2}
\int\frac{dp\,dq}{(2\pi i)^2}
 U^{p+q}\mathcal T(p,q)\,
 P_a(p)P_b(q)R_{ab}(D)\,\mathcal Z(p,q;t_1,t_2).
\tag{2}
$$

两条竖线向上。式 (2) 直接来自 [OPE 稿的 Cauchy 行列式](ope.md)。异号 Gamma 比的方向采用 [1407.1736v1 附录 A.3](https://arxiv.org/abs/1407.1736v1) 与 [1508.02987v2 附录 A.1](https://arxiv.org/abs/1508.02987v2) 的一致约定。行列式为 $1/(ab)-1/[D(M-D)]$。对两个单腿 Gamma 对和一个交叉 Gamma 对使用
$\Gamma(z)\Gamma(n-z)=\pi(1-z)_{n-1}/\sin(\pi z)$，即得上式。$\mathcal Z=1+O(g^2)$ 包括测度、产生五边形及传播修正。

关键是 $\mathcal Z$ 在 $p,q$ 及 $t_1,t_2$ 内**分别对称**，且每阶是下述单变量幂和的多项式。由 [1407.1736v1 附录 A](https://arxiv.org/abs/1407.1736v1)、[1508.02987v2 附录 A](https://arxiv.org/abs/1508.02987v2) 与 [OPE 稿式 (12)](ope.md)，去掉首项后测度与全部二体因子相乘，Zhukowski 因子只剩各单腿裸变量除以其 Zhukowski 像的幂。BES 修正是总源的二次式，传播指数只含总能量和总动量。单腿源逐阶是 $z^{-j}$、$h_j(z)$ 与常数的线性组合，其中

$$
h_j(z)=\sum_{l\ge1}(l^{-j}-(l+z)^{-j}),\qquad j\ge1.
$$

因此在 $g^{2(L-4)}\tau^k$ 阶去除外部 $\sigma$ 对数和常数后，只需研究有限个乘积

$$
X(p,q)\,Y(t_1,t_2). \tag{3}
$$

$X$ 由 $p^{-j}+q^{-j},h_j(p)+h_j(q)$ 生成，$Y$ 用 $t_1,t_2$ 同样定义。给各生成元权 $j$，两边权之和加外部 $\sigma$ 的次数至多 $d=2(L-4)-k$。zeta 常数不增加迭代长度。这里独立对称性用的是完整谱核，不适用于任意分离乘子的任意线性组合。

[扭度四稿式 (2)](four.md) 给 $\mathcal T$ 的两顶点总长度上界四。多项式不升长，简单差极点加一。于是 $R_{ab}$ 的所有简单部分分式已经满足 $4+1+d=2L-3-k$。问题仅在其二阶部分分式。

## 配对二阶极点

$D=j,\ 1\le j<M$ 的二阶系数为

$$
r_{ab,j}=\frac{(j-b)(a-j)}
 {j(M-j)\Gamma(j)^2\Gamma(M-j)^2}.
$$

设 $\lambda=j-b$。$\lambda=0$ 或 $j=a$ 时系数为零。由交换两条腿，$\lambda<0$ 可归到 $\lambda>0$。以下令

$$
a=h+\lambda,\qquad b=l,\qquad j=l+\lambda,\qquad
h,l,\lambda\in\mathbb Z_{>0},\qquad h+l+\lambda=M.
$$

交换 $h,l$ 后，$r_{ab,j}/[ab\,\Gamma(a)^2\Gamma(b)^2]$ 变号，因为分母对称，分子为 $\lambda(h-l)$。这给出了有序总荷和中的配对，$h=l$ 的不动项本来为零。

取
$$
p=u+\lambda,\qquad q=v,\qquad \Re u=\Re v=c,\quad 0<c<1.
$$
可选 $c$ 为有理数。两项都允许这样移动竖线，因为 $0<\Re p<a,\ 0<\Re q<b$。拆分后的单顶点 $\sin^{-4}$ 的内部整数极点由 $P_a,P_b$ 的四重零点消掉。差极点在拆分的每一项中仍由 $\sin^2\pi(p-q)$ 抵消。相对阶的所有 $h_j$ 及逆幂在所过开条带内正则。保留组合再移线，整移条带上的指数衰减可由三角函数或 Stirling 估计给出。故不需附加平移留数。

在新线上 $\mathcal T(p,q)=\mathcal T(u,v)$，$U^{p+q}=U^\lambda U^{u+v}$。写

$$
F(u,v)=(u)_\lambda^4 X(u+\lambda,v),\qquad
G(u,v)=P_h(u)P_l(v)Y(h-u,l-v).
$$

因为 $P_{h+\lambda}(u+\lambda)=(u)_\lambda^4 P_h(u)$，两配对项的差在共同因子外为

$$
\frac{F(u,v)\,[G(u,v)-G(v,u)]}{(u-v)^2}.
$$

此处已用 $Y$ 对称。两条新线相同，交换 $u,v$ 取平均，得到

$$
\boxed{\displaystyle
\frac12\,\frac{F(u,v)-F(v,u)}{u-v}\,
         \frac{G(u,v)-G(v,u)}{u-v}.}
\tag{4}
$$

单纯说分子在 $u=v$ 上消失还不够，因为取差商可能增加谱乘子的权。下一步控制两个差商同时升权的情形。

## 分离极点的两个差商

由
$$
h_j(u+\lambda)=h_j(u)+\sum_{r=1}^{\lambda}(u+r)^{-j},
\qquad
h_j(h-u)=h_j(1-u)+\sum_{r=2}^{h}(r-u)^{-j}
$$
及 $v$ 的同类公式，$F$ 可以写成关于 $u,v$ 的对称幂和 $h_j(u)+h_j(v)$ 乘有理函数之和。这个有理函数的极点全在非正整数。$G$ 同样用 $h_j(1-u)+h_j(1-v)$，其有理极点全在正整数。一阶差值的定义避免引入 Euler 常数。两侧的对称幂和可以直接提出对应差商。

对一个有理项，以分母中的总逆幂次数为代价，多项式免费。若分别在两变量部分分式，可化为 $P(u,v)A(u)B(v)$，其中 $A,B$ 各为常数或一个移位的负整数幂。此操作不增代价。对其作反对称差商，$P$ 的差商仍是多项式，另两项用

$$
\frac{A(u)B(v)-A(v)B(u)}{u-v}
=\frac{A(u)-A(v)}{u-v}B(v)
 + A(v)\frac{B(v)-B(u)}{u-v}.
$$

若 $A(u)=(u-\alpha)^{-r}$，则

$$
\frac{A(u)-A(v)}{u-v}
=-\sum_{j=1}^r (u-\alpha)^{-j}(v-\alpha)^{-(r+1-j)} .
$$

所以每个差商最多增一。凡是增一的项，都在两个变量中各有一个来自该侧的极点因子。若两个差商同时增一，乘积在 $u$ 中同时有非正和正整数两种互异极点，$v$ 中亦然。各自再作部分分式，两个变量的总逆幂次数至少各降一。如果只一个差商增一，总增量原本就至多一。故 (4) 展开后的总代价加提出的幂和权及 $\sigma$ 次数至多 $d+1$。

在选定竖线上，$u+r$ 的非负整数平移与 $r-u$ 的正整数平移都有正实部，均可用带整数尺度幂的逆 Mellin 核，$v$ 同理。每个 $r$ 阶逆幂最多增加 $r$ 个积分长度。结合顶点界四，(4) 至多长 $4+d+1$，证明 (1)。在 $X=Y=1$ 的首项，两个差商本来都是多项式，故配对的二阶部分本身至多长四。相对阶一般只由这里的论证得到 $4+d+1$，已足够推出 (1)。

## 更小的字母表

式 (4) 的二阶部分在作完差商后只有相互独立的两条腿。一次极点也能处理成同样形式。这样可以把 (1) 的答案限制到 $U,1-U$ 的对数字母，而不必引入 $1+U$。

### 内部的一次极点

先考虑 $D=j$，$1\le j<M$，$\lambda=j-b\ge0$。负值交换两组。与上文相同地取 $p=u+\lambda,q=v$，两线均在 $c$。这次即使单个分拆也可交换 $u,v$ 取平均，得到

$$
\frac{F(u,v)G(u,v)-F(v,u)G(v,u)}{2(u-v)} .
$$

对一个有理乘积只取一次差商，最多增加一个逆幂，余下完全分离。$\lambda=0$ 时也适用，$\mathcal T$ 的零点使原来的匹配线正则。上述交换要求两个顶点外参相同，即取物理的 $U^{p+q}$。

### 端点的一次极点

$D=M$ 时 $\lambda=a$。仍取 $p=u+a,q=v$。此时直接保留多项式 $P_a(u+a)=(1+u)_{a-1}^4$，不使用下标零的升阶乘公式。固定 $0<\Re v=c<1$，把 $u$ 的线从零左侧移到 $c$，只越过 $u=0$。$P_a$ 已消去 $p=1,\dots,a-1$ 的三角极点，$1/(u-v)$ 的表观极点仍由正弦分子消去。$h_j(-u)$ 的第一处右侧极点在 $u=1$。新线上用 $h_j(-u)=h_j(1-u)-(1-u)^{-j}$ 以及 $(-u)^{-j}=(-1)^j u^{-j}$，即可按同一个差商法分离。

需要保留的 $u=0$ 留数也只有单腿积分。把三角核展开为 $F_{d_1,2}(u)F_{d_2,2}(v)$ 的和，$d_1+d_2=6$。把谱修正展开成单腿项，设两腿权 $w_1,w_2$，外部 $\sigma$ 次数 $e$，$w_1+w_2+e\le d$。$u=0$ 处第一腿的极点阶至多 $d_1+w_1$。用

$$
\frac1{u-v}=-\sum_{j\ge0}\frac{u^j}{v^{j+1}},
$$

每个留数项从 $U^u$ 取到的 $\log U$ 次数至多 $d_1+w_1-1-j$。第二腿长度至多 $d_2-1+w_2+j+1$。加上 $e$ 仍至多 $5+d$。端点 $D=0$ 只需交换粒子。所以所有相对分母都可消掉或化成单变量留数。

### 单腿闭包

在线 $0<\Re u=c<1$ 上，$F_{d,2}(u)$ 的变换是 $U/(U-1)$ 乘 $\log U$ 的多项式。单腿剩余乘子只需 $u$ 的多项式、$h_j(u),h_j(1-u)$ 以及 $(u+r)^{-j},(r+1-u)^{-j}$，$r$ 为非负整数。多项式用 Euler 求导。其他算子对应正反两种缩放 $U\mapsto Uz$ 与 $U\mapsto U/z$，核仅有 $0,1$ 两个固定点以及整数次幂因子。若输入是 $0,1$ 的调和多对数乘只在 $0,1,\infty$ 取极点的有理函数，换成缩放后的变量 $x$，积分的标记点只需 $0,1,U,\infty$。两两差、端点值和首项系数仍只依赖 $U,1-U$。参数微分与共同切向极限逐次给出相同函数类。跨过 $x=1$ 时先以略带虚部的 $U$ 选择解析支，最后取原来正则的组合。故得到两个同一字母表的函数乘积，用 shuffle 即可。这个更小的覆盖依赖总荷分拆的配对，不能由两个任意不相关的谱乘子直接推出。

## 单个分拆的反例

取 $a=b=2$，只考察 $g^8 Q^4$，包括 $1/2!$ 统计因子。此时 $R_{22}(D)$ 在 $D=1,3$ 的二阶系数均为 $-1/12$。两项的积分经交换变量相等，加上式 (2) 的 $\Gamma$ 归一化与统计因子后，取 $D=3$ 的代表，前因子为 $-A^{-4}/48$。其他简单部分不可能贡献长度六。

记 $r(x)=x/(x-1)$，先将外参 $U^{p+q}$ 分成 $X^pY^q$，两线取 $0<\Re p=\Re q<1$。以 $x=e^{\xi_1},y=e^{\xi_2}$ 作热核变换参数。按 [扭度四稿](four.md) 的单顶点递推，
$\mathcal T=F_{4,2}F_{2,2}+F_{2,2}F_{4,2}-2F_{3,2}F_{3,2}$。
其裸变换的最高长度四为
$$
r(x)r(y)\,\frac{\xi_1\xi_2}{6}
  (\xi_1^2+\xi_2^2-3\xi_1\xi_2).
$$

用
$$
\frac1{(p-q-1)^2}=\int_0^1 z^{q-p}(-\log z)\,dz
$$
得 $x=X/z,y=Yz$。有理部分
$$
r(X/z)r(Yz)=-\frac{Xr(XY)}{z-X}+\frac{Y^{-1}r(XY)}{z-1/Y}.
$$
将 $P_2(p)P_2(q)$ 化为 $(1-\theta_X)^4(1-\theta_Y)^4$，$\theta_X=X\partial_X$。在长度六只须对上述两个留数求导，因为纯 MPL 的导数降长度。先在独立外参上求导，再取 $X=Y=U$，两个结果分别为 $-U H(U^2)$ 与 $U H(U^2)$，其中
$$
H(V)=\theta_V^4(1-\theta_V)^4 r(V).
$$
第二个结果用到 $(1-\theta_V)^4(2-\theta_V)^4 r(V)=V H(V)$，可从零点几何级数逐系数读出。

置 $\ell=\log U$，剩下的两个简单积分均形如
$$
\begin{aligned}
J(w)
 &=\int_0^1\frac{dz}{6(z-w)}
   \left(\ell^4\log z-6\ell^2\log^3 z+5\log^5 z\right)\\
 &=\tfrac16\left[
 \ell^4\operatorname{Li}_2(1/w)
 -36\ell^2\operatorname{Li}_4(1/w)
 +600\operatorname{Li}_6(1/w)\right].
\end{aligned}
$$
$w=U$ 或 $1/U$，若位于路径中，组合分子在该点为零。可先在非实参数处作上述微分与分解，再取共同极限。于是单个 $2+2$ 分拆的长度六为

$$
\boxed{\displaystyle
-\frac{A^{-4}U H(U^2)}{48}\,
\mathcal S_6\!\left(J(1/U)-J(U)\right).
} \tag{5}
$$

这里 $H(V)=-16V^2+O(V^3)$。若用 $[U],[1-U]$ 作字母，词 $[U]\otimes[1-U]\otimes[U]^{\otimes4}$ 在 $J(1/U)$ 的符号里系数为 $(-96+288)/6=32$，在 $J(U)$ 里为 $-32$。因此 (5) 不为零。固定 $M=4$ 加回 $1+3$ 与 $3+1$ 时，式 (4) 正好消掉它。

## 所有总荷在起始阶都达到长度五

定义
$$
\mathcal K(U)=\tfrac16\left[
 \ell^4\operatorname{Li}_1(U)-12\ell^2\operatorname{Li}_3(U)
   +120\operatorname{Li}_5(U)\right],\qquad \ell=\log U.
$$
对任意 $M\ge2$，固定总荷的物理统计因子取有序和除 $2!$。在 (2) 的核约定下，$g^8 Q^M$ 的长度五精确为
$$
\boxed{\displaystyle
 \frac{(-1)^M}{M\Gamma(M)^2}
 \sum_{a=1}^{M-1}\Gamma(a)^2\Gamma(M-a)^2 A^{2a-M}
 \ \mathcal S_5\mathcal K(U).
} \tag{6}
$$

事实上，上述内部简单差商在首项是多项式，配对二阶差商也是多项式，二者长度至多四。只余 $D=0,M$ 的简单部分。由 (2) 可读出
$$
R_{ab}(D)\big|_{\rm end}
 =-\frac{ab}{M\Gamma(M)^2}
    \left(\frac{1}{D}+\frac{1}{M-D}\right).
$$
在完整总和内两项由交换粒子而相等，正好吸收 $1/2!$。取 $M-D=a-p+q$ 的代表，和上一节一样，先用独立外参 $X,Y$。这次引入 $z$ 的权为 $z^{a-1}dz$，没有附加 $-\log z$。有理核
$$
z^{a-1}r(X/z)r(Yz)
$$
在 $z=X,1/Y$ 的留数分别为 $-X^ar(XY),Y^{-a}r(XY)$。其余多项式部分没有长度五。令 $X=Y=U$ 后，两个简单积分的纯部分依次是
$$
\int_0^1\frac{-\ell^4+6\ell^2\log^2 z-5\log^4 z}{6(z-w)}\,dz
=\mathcal K(1/w),\qquad w=U,1/U,
$$
其中 $\ell$ 的偶次幂在取倒数时不变。两者在长度五相等。由奇权倒数式，$\operatorname{Li}_{2j+1}(U)-\operatorname{Li}_{2j+1}(1/U)$ 在最高长度是 $-\ell^{2j+1}/(2j+1)!$，代入系数为 $(-1+2-1)/6=0$。该倒数式也可从首项 $\operatorname{Li}_1$ 的字母恒等式逐次积分得到。

因此 $P_a(\theta_X)P_b(\theta_Y)$ 在这一层只须作用于两留数之和，
$$
(-X^a+Y^{-a})r(XY)=-\sum_{j=1}^a X^jY^{j-a}.
$$
$P_a(j)$ 在 $j=1,\ldots,a-1$ 为零。只剩 $j=a$，值 $-\Gamma(a)^4\Gamma(b)^4 U^a$。与端点系数及式 (2) 合并即得 (6)。

$\mathcal S_5\mathcal K$ 中 $[U]\otimes[1-U]\otimes[U]^{\otimes3}$ 的系数为 $(-24+72)/6=8$。对给定 $M$，式 (6) 的有理前因子各项同号且非零。因此 (1) 在所有 $M$ 的起始阶均取到等号。扭度四即 $M=2$，这一批态给出 $\tfrac12\mathcal S_5\mathcal K(U)$，可用于下一层的独立比较。

## 起始阶长度五的总荷求和

式 (6) 对 $Q$ 的生成函数为 $\mathcal F(X,Y)\,\mathcal S_5\mathcal K(U)$，其中 $X=QA,\ Y=Q/A$，这里的 $X,Y$ 取代上文临时使用的独立 Fourier 外参。记
$$
\mathcal F(X,Y)=\sum_{a,b\ge1}
 \frac{(-X)^a(-Y)^b}{a+b} B(a,b)^2,
 \qquad B(a,b)=\frac{\Gamma(a)\Gamma(b)}{\Gamma(a+b)}.
$$
它是纯权三 MPL，可在 [单个胶子对的式 (5)](ope.md) 的同一平方根上写成一重二对数积分。取
$$
\rho+\rho^{-1}=Q+A+A^{-1},\qquad
\rho>1,\quad \rho_0=\max(A,A^{-1}),\qquad A,Q>0 .
$$
则
$$
\begin{aligned}
\mathcal D(z)&=
 \operatorname{Li}_2(1-1/(Az))
 -\operatorname{Li}_2((Az-1)/z^2)
 +\operatorname{Li}_2(z/A-z^2)
 -\operatorname{Li}_2(1-Az),\\
\mathcal F(X,Y)&=
 \int_{\rho_0}^{\rho}\frac{dz}{z}
 \left[\mathcal D(1/z)-\mathcal D(z)\right].
\end{aligned}\tag{7}
$$

证明时先取 $0<X,Y<1$。固定 $A$ 求径向导数，用两份 Euler beta 积分，绝对收敛允许交换求和与积分。对第二个 Euler 变量 $t$ 作部分分式后，
$$
\begin{aligned}
\partial_{\log Q}\mathcal F
 &=XY\int_0^1\!\int_0^1
 \frac{ds\,dt}{(1+Xst)(1+Y(1-s)(1-t))}\\
 &=XY\int_0^1
 \frac{\log[(1+Xs)(1+Y(1-s))]}{Xs+Y(1-s)+XYs(1-s)}\,ds .
\end{aligned}
$$
分母为 $-XY(s-r_+)(s-r_-)$，其中
$$
r_+=\frac{\rho}{\rho-A}>1,\qquad
r_-=-\frac1{A\rho-1}<0,\qquad
XY(r_+-r_-)=Q(\rho-\rho^{-1}).
$$
所以
$$
d\mathcal F=d\log\rho
 \int_0^1 d_s\log\frac{s-r_-}{r_+-s}\,
      \log[(1+Xs)(1+Y(1-s))]
$$
中的 $d$ 仍固定 $A$，用了 $dQ=(\rho-\rho^{-1})d\log\rho$。对 $r=r_+,r_-$ 分别取 $z=\rho,1/\rho$，由 $X=(z-A)(Az-1)/z$ 和 $r=z/(z-A)$ 得到
$1+Xr=Az$，$1+Y(1-r)=1/(Az)$。将两个对数各自在 $s=r$ 的常数项去掉，两项被去掉的常数之和为零。其余各用
$$
\int_0^1\frac{\log(1+c(s-r))}{s-r}\,ds
 =\operatorname{Li}_2(cr)-\operatorname{Li}_2(c(r-1)),
$$
分别代 $c=X/(1+Xr),-Y/(1+Y(1-r))$，即得 $\mathcal D(z)$。由 $Q=0$ 时 $\mathcal F=0$ 得到 (7)。

对于正实参数，两个对数的归一化真数在整条路径上为正，所以 (7) 可沿实区延拓。$A=1$ 处取相同连续极限。二对数参数及其补量在 $z$ 上为有理函数，其有限零点和极点只需 $0,A,A^{-1}$ 以及 $z^2-Az+1,\ z^2-z/A+1$ 的根。上、下端点为代数函数，故 (7) 确为纯权三 MPL。首项校验由双积分直接给出 $\mathcal F=Q^2/2+O(Q^3)$，与扭度四归一化一致。

式 (7) 仅求和逐个 $M$ 已经提取出的长度五前因子。未取的较低长度项也可能在求和后增长，故此式不能单独给出完整 $g^8$ 子和的最大符号。

## 适用范围

所用的是特定的两对胶子核与同一总荷内的全部分拆。移线、两个独立对称的总源以及整数平移都是证明所需的输入。大费米子对的谱参数与裸扭度关系不同，不能直接当成荷为零的胶子加入这次求和。小片附着还有额外的测度和联合围道。故 (1) 没有直接覆盖任意扭度的全部混合态，也没有证明两端全局符号的反序。

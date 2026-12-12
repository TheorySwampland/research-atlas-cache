# 两种重叠场的交替读数检出整个去热空间

采用实际磁切线 $X$，单位轴距二点为一。沿用 t13s 的[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)、[二次读数](../../20261211-tangent-uniqueness/rigidity/square.md)、分离区域的相对密度上盖及格上 GKS、Lebowitz、Wick 界。下述稠密性不需要切线有尺度律。与 C 的关系见[传递稿](transfer.md)。上游未独立全链核验。

## 稠密性

令 $D\subset\mathbb R^3$ 为连通开集，$\mathcal E$ 为只读 $D$ 的实中心化、翻号偶的 $L^2$ 空间。给定 $L\in\mathcal E$，假设
$$
 G(x-y)=E[X(x)X(y)],\qquad
 \lambda(x,y)=\frac{E[L X(x)X(y)]}{G(x-y)}
                                                               \tag{1}
$$
在 $D$ 的离对角上满足以下条件。

* $\lambda$ 严格正且实解析。
* 靠近对角时 $\lambda(x,y)\to0$，在每个紧子集上一致。

这里以及后文的分离点插入先用核来解释。取 $X_1,X_2,X_3$ 为独立同律副本，定义重叠场
$$
                     Q_{ij}(f)=\int f(z)X_i(z)X_j(z)\,dz ,
                              \qquad i\ne j.
$$
定义 $\operatorname{Alt}=\sum_{\pi\in S_3}\operatorname{sgn}(\pi)\pi$，$\pi$ 置换三个副本。只取如下读数，
$$
 W=\operatorname{Alt}\!\left[
      Q_{12}(f_1) Q_{12}(f_2)
                 \prod_{\nu=1}^{2m} Q_{13}(g_\nu)\right],
                           \qquad m\ge1 .                           \tag{2}
$$
所有窗取 $D$ 内非负紧支光滑窗，同一读数中全部支撑两两分离。对 $W$ 在第一副本取期望，在第二副本与 $L$ 配对，所得第三副本读数记为 $C_L W$。则
$$
       \boxed{\quad
       \overline{\operatorname{span}}\{ C_L W: W\text{ 如 (2)}\}
                          =\mathcal E\cap L^\perp .
       \quad}                                                      \tag{3}
$$
所有闭包按真实二次范数。若 $D,L$ 对立方群不变，对 (2) 再作三份副本的共同立方平均，(3) 右边相应限制到立方不变子空间。只需对 (3) 两边作正交投影，因为投影与 $C_L$ 交换。

## 磁点核与对角估计

记 $G(r)=G(re_1)$。使用的幂界为 $1/2<\alpha\le\beta<3/4$ 及
$$
       c(r/R)^{2\beta}\le G(R)/G(r)\le C(r/R)^{2\alpha}
                       \qquad(0<r\le R).
$$
特别是 $G$ 在局部平方可积。对固定有限阶 $k$、紧集 $K\subset D$，映射
$$
       w\longmapsto X^{(k)}(w)=
                     \int_{K^k}w(x)\prod_{a=1}^k X(x_a)\,dx
$$
从 $L^2(K^k)$ 到随机变量的 $L^2$ 有界。先取光滑张量积展开平方，每个 Wick 配对的核在 $K^{2k}$ 平方可积，按 Cauchy 即得。故对任意 $F\in L^2$，$E[F\prod_{a=1}^k X(x_a)]$ 有局部平方可积核，记为 $F(A)$，其中 $A$ 是所用点组。用 $N$ 表真空，即 $F=1$。对每个偶数个点的 $A$，$N(A)$ 由 GKS 以任一固定配对二点乘积下盖，故离对角严格正，记
$$
         h(A)=F(A)/N(A),\qquad \lambda(A)=L(A)/N(A).
$$
对两点也写 $h(x,y),\lambda(x,y)$。

若 $EF=0$，则对几乎所有充分小的 $t\in\mathbb R^3$，
$$
                \|h(x,x+t)\|_{L^2_x(K)}
                        \le C_K\|F\|_2/G(t).                       \tag{4}
$$
为此取测试 $w$ 支在 $K$，对 $z$ 亦取测试 $b(z)$，支在零点小邻域。以两点积的中心化核积分 $w(x)b(z)$，两点为 $x,x+z$。平方展开中，GKS 与 Lebowitz 把协方差夹在零及
$$
       G(x-y)G(x-y+z-z')+G(x-y-z')G(x-y+z)
$$
之间。对固定 $z,z'$，该上盖在 $x$ 或 $y$ 上积分一致有界，由 $G$ 的局部平方可积即得。因此积分读数的二次范数至多 $C_K\|w\|_2\|b\|_1$。与 $F$ 配对后对 $b$ 作对偶，再对 $w$ 取可数稠密表，得到 (4)。这一论证不对 $F$ 施加任何分离性或光滑性。

## 两色碰近得到第三色

重叠场可用两个独立副本的分块平均乘积取二次极限，因 $G$ 局部平方可积，详见[主稿对固定读数的处理](../comparison.md)。任意固定阶矩有界。分离窗积用相同逼近即可。以下给出一项只用幂界的融合式。

取非负光滑概率窗 $\rho$ 支在 $1<|t|<2$，$\rho_e(t)=e^{-3}\rho(t/e)$。对紧支光滑 $\phi$ 定义
$$
       J_e=\iint\phi(z)\frac{\rho_e(t)}{G(t)}
                     Q_{12}(dz)Q_{13}(d(z+t)).
$$
这里的记号指两个分布的张量积与核 $(z,z')\mapsto\phi(z)\rho_e(z'-z)/G(z'-z)$ 配对。对固定 $e>0$，支撑离对角，可用支撑互离的光滑张量积和逼近。则
$$
       J_e\ \longrightarrow\ Q_{23}(\phi)\quad\text{于 }L^2 .
                                                                    \tag{5}
$$
先对第一份副本求平均，所得为
$$
             \int\phi(z)X_2(z)\int\rho_e(t)X_3(z+t)\,dt\,dz .
$$
其二次极限为右端，展开三个内积后用 $G$ 的局部 $L^2$ 平移连续性即可。

剩下的中心化部分用 (4) 证明中的协方差上盖。令 $s=z-w$，以 $t,t'$ 表示两次积分的位移。按独立性，平方误差至多
$$
 C_\phi \int_{|s|\le C_\phi}\!\! ds\iint
 \frac{\rho_e(t)\rho_e(t')}{G(t)G(t')}
    A(A+B)\,dt\,dt',\quad
 \begin{cases}
 A=G(s)G(s+t-t'),\\
 B=G(s-t')G(s+t).
 \end{cases}
$$
这些计算可先在每个固定 $e$ 对分离变量作分块逼近。逼近核 $G$ 的局部平方误差趋零，在 $(s,t,t')$ 的有界区上，$A,B$ 各自是两个独立线性坐标的局部平方可积函数之积，故都在 $L^2$ 中收敛。原式中两端因子若采用略不同的局部平均，同样按 Cauchy 处理。

当 $|s|\le8e$，用 $A(A+B)\le2(A^2+B^2)$，将全部变量除以 $e$。由 $4\beta<3$，各独立坐标的 $|\cdot|^{-4\beta}$ 可积，这一部分至多 $C_\phi e^3G(e)^2$。当 $|s|>8e$，每个 $G$ 的自变量模长与 $|s|$ 可比，故余下至多
$$
        \frac{C_\phi}{G(e)^2}\sum_{j\ge3}(2^je)^3 G(2^je)^4
                     \le C'_\phi e^3G(e)^2 ,
$$
因 $8\alpha>3$。由 $4\beta<3$ 此界趋零。(5) 得证。还可在两边同乘支撑互离且与 $\phi$ 保持正距的固定有限个重叠读数，应用分离区域对乘积律的有界密度即可。

在 (2) 取 $m=1$，留下各一枚 $Q_{12}(f),Q_{13}(g)$，另两枚按 (5) 的方式积分。于是 (2) 的闭线性张成还含有
$$
          \operatorname{Alt}\,[Q_{12}(f)Q_{13}(g)Q_{23}(\phi)]
                                                                    \tag{6}
$$
所有三窗仍两两分离。这里对每个固定 $e$ 的核可先分割成小矩形，每个矩形内两坐标的支持分开。光滑核的张量积逼近传到二次范数可用各小块分离密度和重叠的二点核 $G^2$ 局部可积。允许有号窗时按线性组合拆开即可。

## 三角形上的共线性

(2) 每一份副本均为翻号偶，交替性给 $C_LW$ 与常数和 $L$ 都正交。反过来取 $F\in\mathcal E$，假定 $E[F C_L W]=0$ 对所有 (2) 成立。也就对 (6) 成立，因为张量 $1\otimes L\otimes F$ 平方可积。

给定三枚不同位置 $x,y,z$，(6) 的配对是三个副本各取两点积，所用点对恰为三条边。展开交替和再除以三条边各自的 $N$，得
$$
       \det\begin{pmatrix}
          1&1&1\\
          \lambda(x,y)&\lambda(z,y)&\lambda(x,z)\\
          h(x,y)&h(z,y)&h(x,z)
       \end{pmatrix}=0                                             \tag{7}
$$
对几乎所有三角形成立。核计算可先将每个重叠窗分块。各副本的两点核在局部平方可积，三条边的乘积积分由三个 Hilbert–Schmidt 范数的乘积上盖，所以逐变量分块平均可传至极限。于是用任意分离三窗测试确实得到核恒等式。

写 $u=h/\lambda$，固定远离对角且相对紧的两点区。置 $z=x+t$，由 (7) 得
$$
 u(z,y)-u(x,y)=
       \frac{\lambda(z,y)-\lambda(x,y)}
             {\lambda(z,y)(\lambda(x,y)-\lambda(x,z))}
           \big(\lambda(x,z)u(x,y)-h(x,z)\big).                    \tag{8}
$$
分母一致远离零，分式为 $O(|t|)$。末括号的局部二次范数趋零，由 (4) 与 (1) 的对角假设。故任意趋零的允许位移列上，$u$ 的一阶差商在局部二次范数中趋零。选方向趋于任一坐标轴的满测度允许位移中的序列，对测试分部差分得 $\partial_x u=0$，交换 $x,y$ 同理。$D$ 是三维的连通开集，去掉对角的 $D^2$ 仍连通，可先后在避开有限个固定点的 $D$ 内移动两点。因此 $u$ 几乎处处为同一常数 $c$。以 $F-cL$ 代替 $F$，两点核全部为零。

## 从两点恢复高阶

设 $B$ 为两点，$C$ 为 $2m$ 点，彼此分离且无重合，$A=B\cup C$。将 (2) 与 $1\otimes L\otimes F$ 配对，按各副本分开得
$$
     \det\begin{pmatrix}
          1&1&1\\
          \lambda(A)&\lambda(B)&\lambda(C)\\
          h(A)&h(B)&h(C)
       \end{pmatrix}=0.                                            \tag{9}
$$
同样是几乎处处的式子，所用乘积核为 $A$ 的局部二次核乘上 $B,C$ 两个不交变量组的局部二次核，按 Cauchy 收敛。若阶数至 $2m$ 均为零，则 $h(B)=h(C)=0$。而 $\lambda(B)$ 为非恒定实解析函数，由正性和对角极限可知非恒定。每个等值集均为零测，故 $\lambda(B)\ne\lambda(C)$ 几乎处处。于是 $h(A)=0$。归纳到所有阶。零阶与奇数阶本来就是零，有限磁矩生成的多项式按 Wick 指数尾在局部二次空间稠密，穷尽 $D$ 得 $F-cL=0$，完成 (3)。

## 切线中的两种 $L$

* $D=B_2$ 时取 [t13s 热外响应](../../20261211-tangent-uniqueness/thermal/charge.md) 的二次代表。正性与对角消失见该稿 (5)，解析性可用 [t13w 无穷远稿](../../20261211-scale-rigidity/mirror/infinity.md)，大半径代表有多项式上盖见[标量稿 (3)](../../20261211-scale-rigidity/mirror/scalar.md)。
* $D=\{|x|>1/2\}$ 时取原点的 [t13s 热插入](../../20261211-tangent-uniqueness/thermal/insertion.md) 在 $D$ 上的二次代表。其有界性由[热秩一 (2)](../../20261211-tangent-uniqueness/thermal/rank.md) 乘热单位得到。分离两磁点的严格正性由[分离稿 (1)](../../20261211-tangent-uniqueness/thermal/separation.md)，将近端取为原点短键。解析性用可缩小热插入的壳代表和[分离核](../../20261211-conformal-locality/stress/kernel.md)。在任一固定远离零点的紧集上，若两点格距为 $k$，原点距它们量级为 $s$，$k\ll s$，由[两端乘积稿 (1)–(2)](../../20261211-tangent-uniqueness/thermal/product.md) 有 $\operatorname{Cov}(\varepsilon_0,\sigma_i\sigma_j)\le C P(1,s)G(i,j)P(k,s)$。乘热单位并除以磁二点后，余下界为 $C P(k,s)$，由热上幂得到紧集上的一致对角消失。

第二种应用只需一个固定正倍数，(3) 的结论与该倍数无关。若不用这两项上游，两点核满足 (1) 的抽象稠密性仍独立成立。

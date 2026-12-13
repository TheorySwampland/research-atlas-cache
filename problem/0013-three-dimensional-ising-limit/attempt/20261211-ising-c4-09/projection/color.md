# 给定标记总数后，所有标记位置和原区域插槽的逐整数均值

Lacia，ising-max-09。候选。接[整数读数 (1)–(4)](integer.md)和[中央体标 (1)–(4)](palm.md)、04 [二元底表表示](../../20261211-scale-information/contact/pencil.md)（227ae59a）及[方差 (1)–(5)](../../20261211-scale-information/contact/variance.md)（2a6f0934）。不需要支撑分成相隔的两片，也不要求标记区域的直径趋零。

## 整数条件概率

沿整数稿，用 $\Omega_{\rm out}$，只计访问小面外区域的实际负对数配分正项。$N$ 是标记总数。给每个位置实权 $g$，$|g|\le1$，$N(g)$ 是所有**标记**插槽的权之和，$L(g)$ 是所有原插槽的权之和。记
$$
             \nu_b(g)=D_{g b}F(f)/d,\qquad d=D_bF(f).
$$
对所有充分大的整数 $n$，以 $\Omega_{\rm out}$ 在 $N=n$ 的限制归一作概率。则
$$
 \boxed{\begin{aligned}
    E[N(g)\mid N=n]&=n\nu_b(g)+O(e^{-c n}),\\
    \operatorname{Var}(N(g)\mid N=n)
           &=n\left[\operatorname{Var}_{\nu_b}(g)
                 +\frac{D^2_{(g-\nu_b(g)) b} F(f)}{d}\right]
                                +O(e^{-c n}),\\
    E[L(g b/f)\mid N=n]&=n\nu_b(g)+O(e^{-c n}) .
 \end{aligned}}                                                     \tag{1}
$$
误差为一致**绝对**误差，$c>0$ 固定可在三式中共用。特别在原方向 $b=t f|_B$ 上，若 $g$ 支于 $B$，有
$$
        \boxed{\quad
        \frac d n E[L(g)\mid N=n]
                              =\pi(g)+O(e^{-c n}) .
             \quad}                                                 \tag{2}
$$
这里 $\pi(g)=D_{gf}F(f)$。整格 $b$ 时两场在每个整格权读同样的 $\nu_b$，方差二阶项由真格最优性给小侧不超过大侧。真实计数中都不需要先取 $t\to0$。从 (2) 恢复 $L(g)$ 本身会放大绝对误差，若 $\pi(g)$ 无下界也不自动得到相对精度。

## 在一条实参数段分色

记 $w=f-b,\ u=v-b$，取 $c_z=e^{z g} b$，先只取充分小的实 $z$。$P_n(z)$ 表 $\Omega_{\rm out}[e^{zN(g)}\mathbf1_{\{N=n\}}]$，是整函数。按整数稿，$P_n(z)$ 也是 $w,u$ 上方向 $c_z$ 的相对负对数配分 $n$ 次系数。记 $\lambda(z)$ 为整表在该方向的首倒根。则
$$
                   n P_n(z)=\lambda(z)^n+O(e^{-c n})              \tag{3}
$$
在固定小实段上一致。确实 $e^{-|z|} b\le c_z\le e^{|z|} b$，两表各正倒根的变动由此两倍夹住。整表第二根、内表第一根和两表负端模在 $z=0$ 都有固定间隙。总位移按方向线性不超过在 $b$ 处的 $e^{|z|}$ 倍。若用 $\lambda(z)$ 到零的 Lebesgue 区间表示主项，真实谱移扣去它后总变差有上盖，且支在距两端 $\pm1$ 固定正距的段内。这只要求 $\lambda(z)$ 仍高于该段正端，不要求它小于一。

下一步只需 $\lambda(z)$ 在小实段的任意固定阶导数上盖。对有限个导数也可改用
$$
                           c_z=(1+z g)b                           \tag{4}
$$
的多项式分色，即每枚标记槽乘 $1+z g(i)$。本页下面**用 (4) 推导前两阶**，避免对一般 $g$ 的指数权另取多变量行列式。设对应读数为 $\widehat P_n,\widehat\lambda$，(3) 保持。把 $b$ 分成两份 $(1\pm g)b/2$，在 $w$ 作二元逼近。沿 (4) 的倒根矩阵为
$$
             (I+z D)^{1/2} T (I+z D)^{1/2},\qquad
                     D=\operatorname{diag}(I,-I).
$$
$\|T\|$ 有共同上盖，首枚孤立。由固定小圆周的预解式展开，$\widehat\lambda$ 在统一小邻域解析且导数有上盖，逐行按简单根传回。对 $|z|\le1/n$，$|n\widehat P_n(z)|$ 由 $(1+1/n)^n nP_n(0)$ 上盖，而 $|\widehat\lambda(z)^n|$ 有同样类型的常数上盖。故三阶导数在 $|z|\le1/(2n)$ 至多 $C n^3$。对 (3) 的多项式版本取步长 $e^{-c n/4}$ 的一阶、二阶中心差分，余项仍指数小，适当减小指数即可。未对只在实段小的误差直接作复微分。

## 读取两个导数

用 $F(w+c_z/\widehat\lambda(z))=1$ 于 (4) 得
$$
              \widehat\lambda'(0)=\nu_b(g),\qquad
              \widehat\lambda''(0)
                    = D^2_{(g-\nu_b(g)) b}F(f)/d .
$$
多项式分色的一阶计 $N(g)$，二阶计 $N(g)^2-N(g^2)$。用 (3) 的两个导数，再以 $g^2$ 补同一插槽，除以 $P_n(0)$，便得 (1) 的前两行。特别二阶项非负且一致有上盖。

最后令 $a=(b/f)g$，在密度为零处作零。逐项有
$$
 \Omega_{\rm out}[L(a)\mathbf1_{\{N=n\}}]
     =\Omega_{\rm out}[N(a)\mathbf1_{\{N=n\}}]
       +\Omega_{\rm out}[N(g-a)\mathbf1_{\{N=n+1\}}].
$$
首项计本来已标记者，次项把原来未标记的一枚改为标记，$\frac bf g(1-\frac bf)=(g-a)\frac bf$ 给准确权。标记不改变外访条件。由第一行和 $P_n(0)=(1+O(e^{-cn}))/n$ 即得第三行。$d/t=\pi(B)\le1$ 给 (2)。

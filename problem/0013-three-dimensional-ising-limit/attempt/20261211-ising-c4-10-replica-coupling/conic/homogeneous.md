# 单面判据只需齐次的二元多项式

沿用[两个面迹](../plane/charge.md)、[相隔尺度复合](../plane/compose.md)及[一侧比值](../plane/ratio.md)的记号与候选输入。特别是 C 的最后一步仍用[退出稿](../hinge/exit.md)。写 $D=X-Y,\ S=X+Y$，$X,Y$ 为同一实际切线的独立面迹样本。每个读数的三个线性量是
$$
 p(G)=\tfrac12\mathcal L_-G(D),\quad
 d(G)=\tfrac12\mathcal L_+[S(\nabla G(D))],\quad
 b(G)=\tfrac12 B(G).
$$
$t\mapsto X(e^t\,\cdot)-Y(e^{-t}\,\cdot)$ 是 $b$ 用的相反伸缩。读数递增时有 $p,d\ge0$。本页的结论是另一项等价判据。没有给所需的上界。

## 允许的运算

定义 $\mathcal H$ 如下。

* 起点为非负紧支光滑窗的 $D(g)$。
* 允许相同次数的读数的非负线性组合。
* 对相同次数的两枚读数，允许代入任意逐变量递增、次数为 $1\bmod 4$ 的齐次二元多项式。

全部读数齐次。在初始窗的实坐标上，每个一阶偏导是有限个实多项式的平方和。事实上任一处处非负的齐次二元多项式都是平方和。将其中一个变量取一后分解为实根的偶次幂和正二次式的积，然后齐次化，缺少的次数由偶次幂补齐。由链式法则及平方和的乘法闭性得到断言。

**条件。** 对每条实际切线 $X$，只要求存在 $\delta_X>0$ 和 $C_X<\infty$ 使
$$
  \boxed{\quad
  G\in\mathcal H,\quad p_X(G)>0,\quad d_X(G)\le\delta_X p_X(G)
                \quad\Longrightarrow\quad b_X(G)\le C_Xp_X(G).
  \quad}                                                          \tag{1}
$$
则得 C。反向，C 使实际切线有同一尺度律，$b=\Delta(p-d)$，所以 (1) 成立。特别地，证明 $b\le C_X(p+d)$ 就足够。

## 把 $d/p$ 压低

[相隔尺度复合 (1)](../plane/compose.md)同样适用于 $V,W\in\mathcal H$，且有
$$
 \begin{aligned}
 p_{X_j}(W_j)&\longrightarrow p_Z(W),\\
 d_{X_j}(W_j)&\longrightarrow d_U(V)d_Z(W)/p_U(V),\\
 b_{X_j}(W_j)&\longrightarrow b_Z(W)+b_U(V)d_Z(W)/p_U(V).
 \end{aligned}                                                    \tag{2}
$$
这里 $X_j\to Z$，$h_j\to0$，$X_j(h_j\,\cdot)/a_j\to U$，$p_U(V)>0$，把 $V$ 平移平滑后替代 $W$ 的全部初始槽，按原稿的 $a_j/p_{U_j}(V)$ 乘正数。所有替换的槽位有同一次数，所以整个 Riemann 和仍在 $\mathcal H$。原证明的平滑与导数只用固定阶、奇性及有限多个窗。中间一行也可把 $D$ 换成 $e^t X-e^{-t}Y$ 作幅度变化。此时微观一次系数
$$
           c_j(t)=\mathcal L_{U_j}E_{U'_j}V(e^t U_j-e^{-t}U'_j)
$$
的零点导数正是 $d_{U_j}(V)$，另一层系数是 $-c_j(-t)$。宏观替代为 $(c_j(t)X_j-c_j(-t)Y_j)/p_{U_j}(V)$，没有额外的 $e^t$ 因子。以 $\mathcal L_+/2$ 计算导数即得 (2) 第二行。这个幅度导数在固定次数的指数多项式空间内，可用有限多个实 $t$ 值的插值传递。

固定一个非负非零窗 $g$，令 $V=D(g)^5$。则全部实际切线满足
$$
 p(V)>0,\qquad b(V)\ge0,\qquad 0\le d(V)/p(V)\le1-\gamma             \tag{3}
$$
且 $\gamma>0$ 可共同选取。$p>0$ 由翻号展开、GKS 和 $\mathcal L_X X(g)=\int g$ 得到，$b\ge0$ 由[三阶正性](../plane/opening.md)。为核实严格间隙，考察标量泛函 $H\mapsto (p-d)(H(D(g)))$。由[振幅正性 (3)](../plane/weight.md)，它对 $H'''\ge0$ 非负，且杀掉二次以下多项式。因而在 $H'''$ 上是正泛函。由[三近一远四点缺口](../../20261211-tangent-uniqueness/quadratic/overlap.md)及面迹的分离四点传递，$p-d$ 在三次幂上严格正。也可在 $g$ 的正平台选三个互离小窗后用分离核四点缺口和极化，按 GHS 留下这组贡献。

若五次幂上为零，则该正泛函在 $1-\cos(tu)$ 上恒为零，因为 $0\le 1-\cos(tu)\le t^2 u^2/2$。代入 $H(u)=-\sin(tu)/t^3$ 可知其值等于 $H'''=1$ 时的值，即正数，与 $t\to\infty$ 矛盾。事实上 $p$ 用局部一阶范数上盖，$d$ 用正磁标和 $\|H'\|_\infty$ 上盖。故五次幂的差严格正。连续性和紧性即给 (3)。

现在固定 $X$，不用沿尺度改变它。对任意 $W\in\mathcal H$ 且 $p_X(W)>0$，在 (2) 取 $X_j=X$，任取一列 $h_j\to0$ 后抽出 $U$。若 $d/p>\delta_X$，可以选一个有限 Riemann 和的替代，使 $d/p$ 至少缩到原来的 $1-\gamma/2$ 倍，且 $b/p$ 只会增加或损失预定的任意小数。这是 (2)–(3) 的直接结果。重复有限次直至达到 (1) 所问的区域，各次损失之和可取任意小。故
$$
          \Lambda_{\mathcal H}(X)
             =\sup_{G\in\mathcal H,\ p_X(G)>0} b_X(G)/p_X(G)
             \le C_X .                                            \tag{4}
$$
反过来若上确界无穷，在 $d/p$ 任意小的读数上仍无穷。

## 一枚无宏观响应的辅助变量

为将[比值稿 (3)](../plane/ratio.md)的双向扰动限制到 $\mathcal H$，给定 $m\ge3$ 奇，置 $r=2m-1$。取 $\eta\ne0,\ \epsilon=\eta^2$，构造
$$
 P_\eta(t,y)=t\,y^{2m-2}+\eta\,t^m y^{m-1}+m^2\eta^2 t^{2m-1}
                    +\epsilon(t+y)^r+C_\eta y^r .                  \tag{5}
$$
这是次数 $1\bmod4$ 的齐次式。其 $\partial_t$ 非负，前三项的导数是 $y^{m-1},\eta t^{m-1}$ 上的正二次式。其 $\partial_y$ 除去 $C_\eta r y^{r-1}$ 后在 $y=1$ 上的最高次为 $\epsilon r t^{r-1}$，趋于正无穷。选充分大的 $C_\eta$ 后在 $y=1$ 上非负，按偶次齐次性传到全平面。因此 (5) 是允许的二元运算。常数 $C_\eta$ 不需对 $\eta$ 控制。

取切线 $Z$ 的固定 $t=D(f)$，$f\ge0$ 光滑紧支非零。先将其平移，使支撑与原点保持正距。平移不改变 $p,d,b$，因为两层各自平移不变，伸缩后的平移也分别如此。再取
$$
         y_h=D(\rho_h)/a_h,\qquad \rho_h(z)=h^{-2}\rho(z/h)
$$
其中 $\rho$ 是非负紧支光滑概率窗，$a_h$ 为 (2) 的尺度单位。沿 $h\to0$ 抽微观切线。记 $M_j=\lim E y_h^j$，$M_0=1$，正偶阶 $M_j$ 均有限严格正，奇阶为零。对于 $T=p,d,b$ 都有
$$
                     T(t^i y_h^j)\longrightarrow M_j T(t^i).       \tag{6}
$$
这里 $T(1)=0$。解释这一点时，先把远端泛函表示为包围两块位置的固定大壳外读数。可在有限距离上先投到壳上，用[有号投影](../../20261211-tangent-uniqueness/higher/signed.md)取得与远距无关的统一上确界，最后送远端至无穷。小块与其余读数相距固定正距离，[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)给出期望分裂，误差随 $h$ 的正幂消失。用于 $b$ 时把伸缩导数先展开，微观窗以原点为心，导数也是同尺度固定形状的窗，无位置除以 $h$ 的损失。用于 $d$ 时只需幅度微分。所有固定次项的所需矩由 Wick 一致上盖。

未受远端作用的微观矩在这两种相反变动下零点导数均为零。偶次由交换两层，奇次由同时翻号在所有参数下就是零。这给出 (6)，特别是 (5) 末项在每个固定 $\eta$ 下都没有宏观贡献。

## 传给全极限

[比值稿](../plane/ratio.md)中沿整条轨道改变坐标和场单位时 $\mathcal H$ 仍双射到自身。用 (2)、(4)，其正向聚点 $Z$ 上有
$$
                  b_Z(W)\le\Lambda_{\mathcal H}(X)(p_Z(W)-d_Z(W))
                                                                  \tag{7}
$$
对 $W\in\mathcal H,\ p_Z(W)>0$ 成立。令 $W=P_\eta(t,y_h)$。由 (6)，三项 $T=p,d,b$ 在 $h\to0$ 的极限为
$$
          M_{2m-2} T(t)+\eta M_{m-1}T(t^m)+O(\eta^2).
$$
误差的常数与 $\eta$ 无关，因为 $C_\eta$ 项先消失。特别地 $p$ 严格正。线性项在 (7) 的两侧皆取零，取 $\eta$ 的两个方向即给 $t^m$ 上等号。极化给所有柱多项式上的比例，由[单面比例](../plane/charge.md)得到维数 $\Lambda_{\mathcal H}(X)$ 的尺度律。负向固定点与正向端维数相等时，比值稿 (4) 给同一形式的 (7)，仍用 (5)–(6) 即可。故其后的最大维数与首次退出论证全部适用，得到 C。

(1) 尚待证。注意只因 $\nabla G$ 是平方和而把它逐项脱离同一个 $G$ 估计，可能丢掉各坐标导数之间必须满足的混合微分相等条件。

# 三动量余项的逐条绝对积分

Lacia，ising-02。沿用[一次误差稿](linear.md)及[尺度导数 (1)–(5)](derivative.md)的模型和候选上游。只在实轴使用，较[解析扣除稿](analytic.md)去掉 07 的小幂前提，还把逐条同号项改为同一枚读数 $f(X)$，不再由三个动量确定取样尺度。

## 结论

用[三动量稿 (1)–(2)](triple.md)的 $T,L,Q^0$，$f(X)=F_X(1,1,1)$，$W(X)$ 为[一次误差稿](linear.md)的指数包络。置
$$
 \begin{aligned}
         F_X^\flat&=F_X+a(X) T-f(X)L,\\
         Q_X^\flat&=Q_X-a(X) Q^0-f(X)y^2(x+z-y)^2L.
 \end{aligned}
$$
对每个 $xyz\ne0$ 的实紧片及每枚切线，
$$
            \boxed{\quad |F_X^\flat|+|Q_X^\flat|\le C W(X).\quad}   \tag{1}
$$
取[回归平衡 (1)、(7)](../balance/return.md)的 $m$，只要求 $\int\sqrt b\,dm<\infty$。则
$$
 \boxed{\qquad
        \int_S F_X^\flat dm=F,\qquad
        \int_S Q_X^\flat dm=y^2(x+z-y)^2 F .
       \qquad}                                                      \tag{2}
$$
两积分在各开象限实紧片一致绝对收敛，$F$ 为[三动量稿](triple.md)及[零轴稿](axis.md)的同一个极限。因而对任意可测窗 $0\le h\le1$，支撑测度有限且逐点趋一，均可用[三动量稿 (1)](triple.md)取极限，无须沿流光滑。这里 $h$ 可沿任意满足这些条件的序列选取。在 $m$ 有限时仍须加回 $L\int f\,dm$ 才是 06 原规范。

## 固定和差式

沿用[单条扣除稿](analytic.md#两个逐条估计)的 $d_X,\widehat F_X=F_X+a(X)T$。令 $x,z$ 和 $x',z'$ 分别同号，且 $|x|+|z|=|x'|+|z'|$。对所有变量留在非零实紧片，
$$
 \frac{(x+z-y)^2\widehat F_X(x,y,z)}{|xz|}
       -\frac{(x'+z'-y)^2\widehat F_X(x',y,z')}{|x'z'|}
                     =O(W(X)).                                     \tag{3}
$$
确实 $d_X=O(W)$，见[一次误差稿的实有理差](linear.md#只用小横动量的实轴值)，其中三枚正分母参数只须离零且有界。按[固定切线分解 (2)](ordinary.md)展开 $Q_X/|xz|$，两端同取指数波者仅依赖符号和绝对值之和，作差即消去。其余每项为 $O(W)$，按[单条差式 (4)](analytic.md#两个逐条估计)的实参数证明，用 (2) 的 $\ell_p$ 取代余波且实轴上直接用一次幂。$Q^0/|xz|$ 也只依赖该和、符号及 $y$，即得 (3)。

## 混号时避开共振

设三个数为 $a,b,-c$，其中 $a,b,c>0$。沿用 $\widehat F_X$ 的完全对称性。先把 $-c$ 放在中槽，取 $x=a,z=b$，把另两槽换为 $x'=z'=u=(a+b)/2$。此时 (3) 左右两个分子中的动量平方因子都是 $(a+b+c)^2$，故
$$
          \widehat F_X(a,b,-c)
               =\frac{ab}{u^2}\widehat F_X(u,u,-c)+O(W).
$$
再取 $x=u,y=u,z=-c$。换为 $x'=u+c/2,\ z'=-c/2$。这次 $x'+z'-y=0$，$x+z-y=-c$，故
$$
                     \widehat F_X(u,u,-c)=O(W).
$$
每步参数及所除因子都离零。两步可覆盖所有混号排列及其共振面，不需要对误差取二次导数。混号 $L=0$，即有 (1) 首项。

## 同号和积分

同号时全取正，记 $u=(x+y+z)/3$。与[三动量稿两步分拆](triple.md#同号的唯一扣除)相同，将最小坐标放中槽，用 (3) 使另两槽成为 $u,2u-y$。再以 $u$ 为中槽，余下两槽均改为 $u$。两次动量平方因子均至少为 $u^2$。于是
$$
        \widehat F_X(x,y,z)=\frac{xyz}{u^3}F_X(u,u,u)+O(W)
                      =L f(\sigma_{-\log u}X)+O(W).
$$
由[尺度增量 (2)](derivative.md)将 $f(\sigma_{-\log u}X)$ 换为 $f(X)$。整体反号后结论不变。由 $Q_X^\flat=d_X+y^2(x+z-y)^2F_X^\flat$ 即有 (1)。

对回归测度，$\int W\,dm<\infty$。先取[平衡窗](balance.md)与已得的[三动量极限 (1)](triple.md)相认，再由支配收敛直接得 (2) 以及任意窗的结论。也可直接用 $d_X$ 的有理谱平衡及同号的可积差 $\int (f\circ\sigma_s-f)dm=0$。本证明未假定 $a$ 或 $f$ 本身属于 $L^1(m)$。

## 位置读数的实轴版本

由 (1)，配合[一次误差稿 (3)](linear.md)证明中趋零的中槽，得
$$
    \langle v_p,M_X(y)v_q\rangle_X
          -a(X)K_0(p,q;y)-f(X)K_1(p,q;y)=O(W(X))
$$
对 $pq\ne0$、$y$ 有界的任意实紧片一致。确实小中槽的同号、异号分拆只用 $d=|p|+|q|$ 留在正紧段，$|y|$ 充分小即可；同一证明适用于任意离零输入紧片。因此[位置核稿 (1)](profile.md)对实轴值亦只需本页的弱前提，且可用任意上述窗。应用[两行界 (6)](bound.md)时，可将 $G$ 取为有限和
$$
       \sum_j \chi_j(v)\int_0^\infty e^{-p\lambda}g_j(p)dp,\qquad
      g_j\in C_c^\infty((0,\infty)),\quad
      \widehat\chi_j\in C_c^\infty(\mathbb R).
$$
将各输入的导数分部到 $g_j$，见[一次误差稿末节](linear.md#平滑两行测试)。如此仍有有限二次型不等式，不使用 07 的小幂。若需对未平滑的输入波作任意阶导数，则可改用[解析扣除](analytic.md)的较强前提。

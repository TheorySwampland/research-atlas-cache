# 实磁荷与虚磁荷的严格曲率

采用 [实际切线与局部方差界 (2)](tangent.md) 的假设。固定实际切线 $X$，全篇实窗为光滑紧支。$Z(z)=E e^{X(z)}$。对非负非零磁窗 $g$ 和 [t13s 远端泛函 (3)](../../20261211-tangent-uniqueness/transport/charge.md)，下列两种磁响应都记为 $Q$，
$$
        Q_g(z)=\frac{E[X(g)e^{X(z)}]}{Z(z)},\qquad
        Q_\infty(z)=\frac{\mathcal L_X(e^{X(z)})}{Z(z)}.
$$
写 $J(v)=Q(\mathrm i v)/\mathrm i$，此处 $v$ 在非负首根前区域。则对任意非负非零 $h$ 及 $v$，
$$
 \begin{aligned}
          -D^2 Q(h)[u,u]&>0
                   &&(0\ne u,\ |u|\le C h),\\
           D^2 J(v)[u,u]&>0
                   &&(0\ne u,\ |u|\le C v).
 \end{aligned}                                                     \tag{1}
$$
故 $Q$ 在非负锥中严格凹，$J$ 在非负首根前区域严格凸。两条结论分别指每两不同窗间的严格弦不等式。

## 复方向

对实窗 $w$，由 [磁化实部下界 (1)](minimum.md) 与 [虚部上界 (2)](../tube.md) 得
$$
        \Re Q(h+\mathrm i w)\ge Q(h),\qquad
        \Re J(v+\mathrm i w)=\Im Q(-w+\mathrm i v)\le J(v).        \tag{2}
$$
前式只在分母非零处断言。$Q_g$ 用有限图逐站正组合。$Q_\infty$ 取远站除以正二点再送远，继而取格距极限，由 [远端泛函 (3)](../../20261211-tangent-uniqueness/transport/charge.md) 转移。或者先在实际切线上用远移正窗的版本，再以该式送到无穷远。复参数的分母非零处可按实虚部分别传递。

因此 $P=-Q$ 或 $P=J$ 在相应的点 $y=h$ 或 $y=v$ 附近满足
$$
                 \Re P(y+zu)\le P(y+(\Re z)u).
$$
对 $u$ 受 $y$ 支配，左右两边在小圆盘内都有定义。先取纯虚 $z$，$D^2P(y)[u,u]\ge0$。若等号成立，则 $P$ 在该直线上仿射。证明同 [零曲率的角检验](tangent.md#零曲率迫使整条复直线都是零点)，消去常数和线性项后，首个 $m\ge3$ 次实系数乘 $\cos(m\alpha)-(\cos\alpha)^m$ 不可能定号。

## 排除仿射

沿 $y+s u$ 的小实线段取任一非负非零 $f$，满足 $f\le |u|$，支撑在 $u$ 严格同号的小球内。可在该线段的每一点作 $u,f$ 张成的二维小扰动。$D^2P$ 在此平面上半正定。若沿 $u$ 仿射，则 $D^2P[u,f]=0$，所以
$$
                        DP(y+s u)[f]=DP(y)[f].                     \tag{3}
$$
乘分母平方后为整函数恒等式。实响应一侧可让 $s$ 取所有实值，虚响应一侧取 $s=\mathrm i t$ 且 $t\in\mathbb R$，由无零域两边都未遇分母零。

原点 $s=0$ 的右边不为零。写 $G_g(f)=E[X(g)X(f)]>0$，$G_\infty(f)=\int f>0$，则
$$
                 DQ(h)[f]\ge G(f)/Z(h)^2,\qquad
                   DJ(v)[f]\ge G(f).                             \tag{4}
$$
第一式来自 [有限图双流删根公式](../../20261211-tangent-uniqueness/field/simple-zero.md) 中每个余图的实场配分至少为一。第二式来自 [全虚部比较 (7)](minimum.md#全虚部的-rayleigh-下界)，在首根前也可由非负级数得到。远端函子保留这两个界。

另一方面，对实场 $a$ 及虚部 $w$，若 $|M_a(w)|\ge c>0$，则有
$$
               |D Q(a+\mathrm i w)[f]|
                  \le C_{c,g,D}\sqrt{\operatorname{Var}_a X(f)}     \tag{5}
$$
其中各输入支撑限于固定盒 $D$。对局部 $Q_g$，商求导时可在 $X(f),X(g)$ 两个因子中分别减去实场 $a$ 下的均值。两项用 Cauchy–Schwarz 得 $(c^{-1}+c^{-2})\sqrt{\operatorname{Var}_a X(f)\operatorname{Var}_a X(g)}$。后一个方差用实场协方差比较上盖。远端 $Q_\infty$ 则只需在 $X(f)$ 中减均值，对分子和导数用 $|\mathcal L_X(V)|\le C_D E|V|$。

实响应在 (5) 取 $a=h+s u,w=0$，虚响应取 $a=-t u,w=v$。后者 $|M_a(v)|\ge M(v)>0$。在所选小球内相应实场趋于同号无穷，由 [局部方差界 (2)](tangent.md#局部实场趋强) 使 (5) 趋零。这与 (3)–(4) 矛盾，证明 (1)。

若两个端窗非负且不同，它们的差在连线的每个内点都受该内点的正常数倍支配，故严格性沿整条弦成立。有限图上对每站严格正的 $y$ 和连通图，可把局部方差衰减换成大实场下该站钉定，同样得 $Q_g$ 的版本。

## 适用范围

(1) 对所有受支配实方向同时成立，但没有关于所有方向的共同正下界。每一枚实际切线分别满足上述结论。它们在某一窗上的值及梯度仍可不同。

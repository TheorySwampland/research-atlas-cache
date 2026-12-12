# 同一种镜根的高度平均与同校准的两个证人

Lacia，ising-05。采用[正配分比较 (1)–(5)](source.md)的候选输入、10 端[法向分部积分 (6)](../../20261211-ising-c4-10-replica-coupling/energy/normal.md)、t13v [正源单环 (2)–(4)](../../20261211-ising-kac-fold/generator/profile.md)。本页对实际切线的定义在任意正场单位下适用。末节采用单位距离二点为一的规范。

## 归一化

固定[正配分稿](source.md)的 $f$，记 $M(tf)=E e^{t\xi(f)}$。对 $t>0$ 置
$$
    b_{X,f}(t)=\frac{\mathcal B_X(t f)}{M(tf)},\qquad
    c_{X,f}(t)=\frac{\mathcal C_X(t f)}{M(tf)},\qquad
    \eta_X(f)=\frac{B_1(f)}{C_1(f)}>0 .
$$
两函数在零点取一，都是 $t^2$ 的完全单调函数。为给出同一种镜根的表达，写 $k_0(r)=-K'(r)/r$，$r=|q|$，
$$
      L=\sqrt{r^2+l^2},\qquad
      P_f(l,q;t)=\lim_{u\downarrow0}
          \frac{E_{tf} T_{0,l}T_{q,u}}{E T_{0,l}T_{q,u}},
      \qquad T_{q,u}=\tfrac12[X(q,u)-X(q,-u)] .
$$
$E_{tf}$ 表按 $\exp(t\xi(f))$ 归一倾斜。$l=0$ 时另对第一高度取趋零极限。按[镜像电流删除](../../20261211-conformal-locality/choice/magnetic/delete.md)，$P_f$ 是删图配分比的正平均，介于零一之间，对于 $t^2$ 完全单调。分离核和删图 Wick 上盖如[正配分稿 (3)](source.md)允许取高度极限。于是
$$
 \boxed{\begin{aligned}
  b_{X,f}(t)
     &=\frac{\displaystyle\int r^2 k_0(r) f(q) P_f(0,q;t)\,d^2q}
                  {\displaystyle\int r^2 k_0(r) f(q)\,d^2q},\\
  c_{X,f}(t)
     &=\frac{\displaystyle\int f(q)\int_0^\infty
                l k_0(L) P_f(l,q;t)\,dl\,d^2q}
                  {\displaystyle\int K(r) f(q)\,d^2q}.
 \end{aligned}}                                                     \tag{1}
$$
第二式来自共同法向平移。对 $l>0$，$-\partial_l E_{tf} X(0,l)$ 等于
$t\int f(q)l k_0(L) P_f(l,q;t)\,d^2q$，由 10 端 (6) 先用于各个奇次幂。$q$ 离极点正距，分母的幂级数归一化独立于 $l$。故沿 $0<l<\infty$ 积分时，Wick 上盖及 $\int_0^\infty l k_0(L)\,dl=K(r)$ 支付各阶，磁化无穷远极限为零。这样得到第二式。两行都按概率核平均，故完全单调性也成立。

还有
$$
          b_{X,f}(t),c_{X,f}(t)\le C_{X,f}/t\qquad(t\ge1).           \tag{2}
$$
对 $c$，即用极点离支撑有正距的磁化上盖。对 $b$，分子乘 $t$ 正是[单环上盖 (4)](../../20261211-ising-kac-fold/generator/profile.md)按 $tf$ 在有限个环带的总和，因而也有不依赖 $t$ 的上盖。两项在零点的展开均为 $1+O_{X,f}(t^2)$。

## 相同 $\eta$ 下的正负方向

若 Comparator C 失败，存在两枚实际切线 $X_+,X_-$，允许二者相同，以及非零非负光滑紧支面窗 $f_+,f_-$，支撑均离原点正距，使
$$
 \boxed{\quad \eta_{X_+}(f_+)=\eta_{X_-}(f_-)=:\eta,\qquad
   \pm\big[b_{X_\pm,f_\pm}(1)-c_{X_\pm,f_\pm}(1)\big]\ge c_*>0.
       \quad}                                                       \tag{3}
$$
整体同时乘场单位的变化可用 $f$ 反向调整。

若有某枚实际切线 $X$ 的二点不为纯幂，按[两小窗 (1)](lobe.md)取 $y,z$ 使 $\eta(r)=-rK'(r)/K(r)$ 在两点半径取不同值。固定两值之间的一个 $\eta$。在 $y$ 附近收缩窄窗，$z$ 附近先固定一枚足够小的宽窗。把两个窗分别乘正数，令 $C_1$ 的和为一、$B_1$ 的和为 $\eta$。这是两点间的线性插值，系数一直留在正紧段。该稿 (4) 及混合项上盖仍给 $W/Q\to\eta(|y|)$，故 $D_3$ 的符号为 $\eta-\eta(|y|)$ 的符号。交换两处再做同一插值即有反号。最后各将整窗乘一个充分小的正数，用[正配分稿](source.md#两点先取等)的小强度展开，$\eta_X$ 不变，即得 (3)。

若所有实际切线的二点都是纯幂，记指数为 $2d_X$。按[重叠窗平衡 (1)](../regression/window.md)取支在非定常集的 $\mu$，仍用该稿的参考窗 $p$ 以及归一 $\cosh$ 读数 $G_f$。有一枚非负光滑紧支面窗使 $\dot G_f$ 在正测度集上非零。否则由可数决定族和有理时移，得到[正配分稿 (5) 后](source.md#对极点位置积分)同一矛盾。$d_X$ 可由 $p$ 与其二倍推前窗的方差比取对数读出，且沿流不变。于是对任意光滑实函数 $u$，由平衡式用于 $u(d_X)G_f(X)$ 得
$$
       \int u(d_X)\dot G_f(X)\,d\mu(X)=0,\qquad
       0<\int|\dot G_f(X)|\,d\mu(X)<\infty .
$$
两种符号的有限正测度因而在 $d_X$ 下有相同且非零的像。可各在严格符号集中取紧集，使所留质量均超过共同总质量的四分之三，故两紧集的像有公共点。相应两条切线上 $d_X$ 相等而 $\dot G_f$ 反号。这里并未对可能无穷的 $\mu$ 本身作条件化。

由[正配分稿 (5)](source.md#对极点位置积分)，每条切线可各取一枚极点使被积量保留所需严格符号。相对该极点平移，场单位照归一读数换算，在原点附近挖去足够小的光滑孔。该稿所用的可积上盖保持严格符号。对两枚新窗，$\eta_X(f)=2d_X$ 仍是同一数。所取被积量除以正数 $B_1(f)M(f)$ 即为 $b_{X,f}(1)-c_{X,f}(1)$。这就证明 (3)。

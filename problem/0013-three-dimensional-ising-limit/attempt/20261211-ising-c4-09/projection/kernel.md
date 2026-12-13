# 首根前任意两点的协方差，由从间距起的局部响应之和给出

Lacia，ising-max-09。候选。接[两枚内标 (1)](inside.md)、[有限段 (1)–(3)](flow.md)、[最低半径 (1)](trough.md)（23f75239）、[带末项 (3)](endpoint.md)（855311ed）、[内外积分 (4)](integral.md)（177f976e）。另用 04 [共同外标 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）、[同盒两点 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）、[磁分子 (3)](../../20261211-scale-information/contact/numerator.md)及[径向不等式 (3)](../../20261211-scale-information/contact/extend.md)（cd70f268）。不预设局部或整体角余量。

## 两点核

题定实际磁切线任一正单位，非负有界紧支体窗 $v$，$F(v)<1$。$x,y$ 互异，$d=|x-y|_\infty$。以 $x$ 为心记
$$
 \begin{gathered}
     v_s=v|_{Q_s(x)},\qquad J_s=J(v_s),\quad T_s=g_s J_s,\quad
       H_s=h_x(v_s), \qquad h_i(v)=D_iJ(v),\\
    Y_s=\frac{g_s H_s}{1+T_s^2},\qquad
    E_s=\frac{g_s H_s}{1+T_s},\qquad
    \mathcal R_x(d;v)=\sum_{j\ge0} Y_{2^j d}.
 \end{gathered}
$$
那么
$$
 \boxed{\qquad
       p_{xy}(v)=\sqrt{\frac{\Gamma_{xy}(v)}{h_x(v)h_y(v)}}
                    \asymp \frac{\mathcal R_x(d;v)}{h_x(v)} .
     \qquad}                                                       \tag{1}
$$
若 $R\ge2d$ 且 $v$ 支在 $Q_R(x)$，则等价地
$$
 \boxed{\qquad
     \sqrt{\Gamma_{xy}(v)}
      \asymp \sqrt{\frac{h_y(v)}{h_x(v)}}\,
                    \left[E_R+\sum_{d\le s\le R}^{\rm dyad}Y_s\right].
      \qquad}                                                      \tag{2}
$$
二幂和可取从 $d$ 起的任一固定倍层列。常数不读谱隙、荷或支撑直径。$Y$ 在固定倍尺度可比，$E$ 未必如此。$s\ge R$ 有 $Y_s=g_s H_R/(1+g_s^2 J_R^2)$，若 $T_R\ge1$，在 $g_s J_R\asymp1$ 前后各按几何级数求和，若 $T_R<1$ 只需下降上盖。故 $s\ge R$ 的尾和恰与 $E_R$ 可比，(1)、(2) 等价。特别允许将 $R$ 选得任意大。

## 上盖

取 $s_0=8d$。对 $s\ge s_0$ 令
$$
       A_s=\sqrt{\Gamma_{xy}(v_s)}\sqrt{h_x(v_s)/h_y(v_s)}
                      =H_s p_{xy}(v_s).
$$
比值 $h_x(v_s)/h_y(v_s)$ 在全部这些 $s$ 上双向可比。确实由 04 共同外标 (3)，只看两点各自的 $d$ 倍小盒，里面原表不变。故 $A_s$ 准单增，即 $s\le r$ 时 $A_s\lesssim A_r$，因为 $\Gamma$ 随非负输入单增。起点 $A_{s_0}\asymp E_{s_0}$ 由 04 同盒两点 (1)。

沿半径添加。04 径向式 (3) 的证明在新增位置 $z$ 用 $D_z\sqrt{\Gamma_{xy}}\le\sqrt{\Gamma_{xz}\Gamma_{yz}}$。由同盒两点 (1)，两枚新对的距离均为半径的固定比例，故
$$
          A_R\lesssim E_{s_0}
               +\int_{s_0}^R \frac{H_s g_s^2}{(1+T_s)^2}\,dJ_s
          \lesssim E_{s_0}+\int_{s_0}^R Y_s g_s\,dJ_s .            \tag{3}
$$
用前述比值可比性将一个共同因子移入积分即可。不存在半径原子。

为给出所有项的共同上盖，将 $g$ 换成一致可比、$\log g$ 在 $\log s$ 上分段仿射且负斜率绝对值有固定正上下界的 $\gamma$，如逐层积分稿。此段用 $T,Y,E$ 表相同替换，$\xi=\log(1/\gamma)$。有
$$
 dE=-\frac{\gamma H}{(1+T)^2}\,d\xi+
               \frac{\gamma}{1+T}\,dH-
               \frac{\gamma^2 H}{(1+T)^2}\,dJ .
$$
由同盒两点的高荷式，$T\ge K$ 时 $d\log H\ge(3/2)d\log J$，$K$ 充分大。故该处后两项的和至少为 $cY\gamma\,dJ$。其余处该和至少为 $-C Y\gamma\,dJ$，在每个二幂档的 $T<K$ 部分有 $\int\gamma\,dJ\lesssim K$，因 $J$ 单增，$\gamma$ 比值有界。积分得
$$
       E_{s_0}+\int_{s_0}^R Y\gamma\,dJ
                \lesssim E_R+\sum_{s_0\le s\le R}^{\rm dyad}Y_s .
$$
配 (3) 即得。以下回到原 $g$。

## 取一处适中内荷来读整个外段

把 $R$ 增大到包含整份支撑且 $T_R\le1$，允许再增大。对任一 $s\ge s_0$ 满足
$$
                  T_s\ge\tau,\qquad T_{2s}\le B                    \tag{4}
$$
其中 $0<\tau<1<B$ 为固定常数，可取 $R\ge C_0 s$。在 $Q_{2R}(x)$ 外加一份正体窗至合表恰达首根，记合表 $f$。不改变 $R$ 及以下的任何读数。这样可以在 $s$ 上用有限段稿 (1)，按该稿选好面 $l\in[5s/4,7s/4]$。用两枚内标稿的 $S,V,N$，$h=v_l,\ k=v-v_l$，$I=J(v)-J(k)$。令
$$
                         B_s^+=\sum_{j\ge0} Y_{2^j s}.
$$
由有限段 (2)、该稿证明中有界面 (2) 的两式及 [04 反向 (2)](../../20261211-scale-information/contact/reverse.md)（1821504f）有
$$
     \boxed{\qquad
                S\asymp \frac{\Delta_R}{g_s}
                    \asymp \frac{Y_s}{B_s^+},\qquad
                I\asymp \frac{H_R}{B_s^+}.
           \qquad}                                                \tag{5}
$$
这里 $\Delta_R=q_x(f-f_l)-q_x(k)$。首个比较在共同孔 (5) 的同一段上积分，从 $S=0$ 起到小常数前有两面式，离开此段后用 $\Delta_R/g_s$ 的统一上盖。第二个量 $g_s I\asymp(H_R/H_l)(\Delta_R/g_s)$ 与[小球访问 (3)](cover.md) 的单位相同，用 $H_l\asymp Y_s/g_s$。有限段稿中 $E_R$ 一项恰是这里补入的无限尾和。

当 $B_s^+/Y_s$ 足够大，(5) 使 $S$ 充分小。按两枚内标 (1)，不论两点在内表上的 $p$ 有多大，
$$
                            A_R\gtrsim B_s^+ .                     \tag{6}
$$
该式适用于 $d/s$ 任意小，常数只读 (4) 的两个门槛。

## 前段和第一处适中内荷

下面只在 $s_j=2^j s_0$ 上求和。选 $K$ 充分大。对任一 $T_s\ge K$，由 04 磁分子 (3) 及准单增，
$$
                   Y_s\lesssim E_s\lesssim A_s\lesssim A_\infty ,
                       \qquad A_\infty=h_x(v)p_{xy}(v).
$$
而在 $T\ge K$ 的连续半径段上，$Y$ 按最低半径 (1) 以固定正幂向外增加，该证明只需严格根前。故整段之和由末端支付。取 $B$ 充分大，使 $T_s>B$ 时在 $[s,2s]$ 均有 $T\ge K$，由单调性及滑动幂即可。

若连续若干档 $T_{s_j}<\tau$，则整段 $Y$ 和由首项的固定倍支付。确实以末端 $T_{s_{j+1}}<\tau$，同盒两点 (1) 沿本层给 $\log(H_{s_{j+1}}/H_{s_j})\lesssim\tau^2$，取足够小 $\tau$，按二点根的滑动下幂求和。首项 $Y_{s_0}\lesssim E_{s_0}\lesssim A_\infty$。

若从无 $T_{s_j}\ge\tau$，证明即已完成。否则从首次 $T_{s_i}\ge\tau$ 起，取第一个 $j\ge i$ 有 $T_{2s_j}\le B$，它必存在。则 $s=s_j$ 满足 (4)。$i$ 以前用低荷段，$Y_{s_i}$ 由同倍比较（$i=0$ 用起点）。若 $j>i$，则 $i+1$ 至 $j$ 各档的 $T$ 都超过 $B$，故其 $Y$ 和由高荷段估计支付。于是
$$
                       \sum_{k=0}^j Y_{s_k}\lesssim A_\infty .
$$
若 $B_s^+\lesssim Y_s$，上式直接结清尾部，否则由 (6) 结清。$d$ 至 $s_0$ 只有固定档数。由此证 (1) 下盖。

## 一个三点后果

对任意第三点 $z$，取三点中最短的一对为 $x,y$。则
$$
                   p_{xy}\gtrsim p_{xz}\asymp p_{yz} .           \tag{7}
$$
第一项在同一个 $x$ 上按求和起点比较。中间和最右两项用共同点 $z$ 的式子，两段距离至多差两倍，$Y$ 在同倍数内可比。即使短边远小于长边也不需要局部首根余量。

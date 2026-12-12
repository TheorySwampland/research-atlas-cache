# 小磁荷背景上的任意正增量与外点响应

ising-01，Lacia。候选。本页在 05 端[清环屏障 (1)–(9)][barrier]和[复鞅差 (1)–(7)][sector]之后使用[正钉覆盖 (1)][cover]、[相对投影 (3)][relative]。与[第二根余量法](shell.md)的条件不同。背景与探测增量无需同向。末节可把原格一站的剂量推到首根，不约束推动后的磁荷，也不用第二根余量。

## 非径向导数

三维临界最近邻零场无限自由格。$v,w\ge0$ 为有限站表，二者支撑都在 $Q_{s/4}(o)$。$s$ 为正整数，$v$ 在首根前。以 $D_w$ 表在 $v$ 处沿 $w$ 的角导数，$q_x(v)=E[\sigma_x\sin\sigma(v)]/M(v)$，$J(v)=\ell(\sin\sigma(v))/M(v)$，$M(v)=E\cos\sigma(v)$。取
$$
           g_s J(v)\le c_0,\qquad R=|x-o|_\infty\ge C_0s ,
           \qquad S=\partial Q_s(o).
$$
存在模型常数 $c_0,\gamma>0$ 和 $C,C_0<\infty$，使
$$
 \boxed{\begin{aligned}
    0\le D_w\Phi_S(v)&\le C g_s D_wJ(v),\\
    |D_w q_x(v)-G(o,x)D_wJ(v)|
             &\le C(s/R)^\gamma G(o,x)D_wJ(v).
 \end{aligned}}                                                  \tag{1}
$$
$\Phi_S$ 是全正钉住 $S$ 时配分的相位。第二式左边第一项正是虚源下的截断二点 $\Gamma_{x,w}(\mathrm i v)$。两窗可相交，也可完全分离，允许在原来无角的一站取增量。

### 固定背景的全正钉扎

由[清环屏障 (1)][barrier]，已有
$$
   \Phi_T(v)\le C g_sJ(v)\le\epsilon
       \qquad\big(T\subseteq
       \{3s/4\le |z-o|_\infty\le5s/4\}\big) .                     \tag{2}
$$
先选本页所需的足够小固定 $\epsilon$，再相应选 $c_0$。这一点只用径向版的相位值。核对时 05 端已给出[任意增量 (1)–(3)][direction]，直接用该稿而保留原核验状态。对于 $S$ 上每个中心，以半径 $\lfloor s/8\rfloor$ 取盒，盒内相位由 (2) 控制，$w$ 支在盒外。故半盒方向导数至多 $C g_sD_w J$。用固定枚此类半盒覆盖 $S$，[正钉覆盖 (1)][cover]的方向版给 (1) 第一行。$s$ 低于固定常数时直接覆盖到单站。记下后面所用的扇形读数，
$$
      X_S+\mathrm i Y_S
       =\frac{E[\sigma(w)e^{\mathrm i\sigma(v)}\mid\sigma_S]}
                     {E[e^{\mathrm i\sigma(v)}\mid\sigma_S]},
            \qquad X_S(+)=D_w\Phi_S(v).                          \tag{3}
$$
此时 $w$ 与记录分离，[复鞅差 (1)][sector] 对任意正方向 $w$ 成立，见[方向稿有限图段][direction]。

### 外点

以 $S$ 为条件记录，记 $U=E[\sin\sigma(v)\mid \sigma_S]/M(v)$，$V=D_wU$，$B=Cg_sJ(v)$ 取 (2) 的上盖。[复鞅差 (1)][sector]及上面的替换给两枚递增中心化读数
$$
                       U,\qquad H=V+K B(D_w\Phi_S)U .
$$
若 $B=0$ 可先用任意小的正上盖。最近邻分隔给
$$
       E[U\sigma_x]=q_x(v),\quad E[V\sigma_x]=D_w q_x(v),\quad
                   \ell(U)=J(v),\quad \ell(V)=D_wJ(v).
$$
对 $H,U$ 分别用[相对投影 (3) 后的外协方差式][relative]，再相减。以 $G(o,x)$ 为单位，误差至多
$$
        C(s/R)^\gamma\,[D_wJ+2K B(D_w\Phi_S)J]
                         \le C'(s/R)^\gamma D_wJ ,
$$
末步用 (1) 首行及小磁荷门槛。即得 (1) 次行。

## 一站可任意激增

仍取上述 $v$ 和 $a\in Q_{s/4}(o)$。对任意 $u\ge0$ 使 $v+u\delta_a$ 在首根前，
$$
 \boxed{\quad
 \frac{q_x(v+u\delta_a)}{G(o,x)}
       =J(v+u\delta_a)\big(1+O((s/R)^\gamma)\big).
 \quad}                                                           \tag{4}
$$
只要非零，就可读作统一相对误差。两侧同时减掉各自在 $u=0$ 的值，或在 $u$ 处同时对 $u$ 求任意正阶导数，仍有同一相对误差。到第一根时可取首极点质量之比。

事实上单站恒等式给
$$
 \begin{aligned}
    q_x(v+u\delta_a)-q_x(v)
       &= D_a q_x(v)\frac{\tan u}{1-q_a(v)\tan u},\\
    J(v+u\delta_a)-J(v)
       &= D_a J(v)\frac{\tan u}{1-q_a(v)\tan u}.
 \end{aligned}                                                     \tag{5}
$$
前式直接提取 $\cos u$，后式将观察站送远。两份都是同一标量分式乘不同的非负常数，由 (1) 立得增量版。背景量由[截停稿 (4)](shell.md)比较，相加得 (4)。若 $q_a(v)=0$，分式就是 $\tan u$。此处 $D_a$ 指 $D_{\delta_a}$。

## 对任意正子窗的两次导数检验

在 (1) 的 $v,w$ 上，$w\ne0$。设 $l>0$，$v-lw\ge0$，目标 $v+w$ 在首根前。令 $a_1,a_2$ 为 $z\mapsto M(v+z w)$ 的头两枚**不同**正根的倒数，缺项取零。记
$$
     T=(1+l a_2)^2\frac{D_wJ(v-l w)}{D_wJ(v)},\qquad
              \epsilon=C(s/R)^\gamma .
$$
则
$$
 \boxed{\qquad
   1-\epsilon-(1+\epsilon)T
      \ \le\ \frac{D_w q_x(v+t w)}{G(o,x)D_wJ(v+t w)}
      \ \le\ \frac{1+\epsilon}{1-T}
         \qquad (0\le t\le1).
 \qquad}                                                         \tag{6}
$$
上盖只在 $T<1$ 时使用。分母中的导数均在写出的背景处取。对 $t$ 积分，并用 (4) 的 $u=0$ 情形控制起点值，故该界也适用于以 $q_x(v+tw),J(v+tw)$ 代替导数的比值。若目标恰在首根，则按 $t<1$ 使用并可取有正留数的端点极限。

证明记 $L_x=q_x/G(o,x),L_\infty=J$。按[实移单腿 Pick 性][local]，沿这条有底窗的直线有
$$
       D_w L_b(v+t w)=\int\frac{d\nu_b(u)}{(1-tu)^2},
                      \qquad b=x,\infty .
$$
正测度支撑于实移根的倒数及零，总质量是 $D_w L_b(v)$。这是 Herglotz 表示求导，实轴亚纯且在 $[-l,1]$ 无极点。远端先取单站正倍再送远，由[磁荷传递][charge]即可。此处允许**负根**。所有 $u$ 满足 $1+lu>0$，故除去 $a_1$ 后的质量至多
$$
                 (1+l a_2)^2 D_w L_b(v-l w).
$$
若无正根则整个质量均满足该上盖，$T\ge1$，下盖平凡。否则对所有 $0\le t\le1$ 的新权 $(1-tu)^{-2}$，上限在 $a_1$ 取得。只取首项下盖，保留总质量上盖，再对 $v,v-l w$ 同用 (1)，证明 (6)。

检验可以只改变一组子窗。具体取任意目标 $f$，在支撑内选任意 $0\le b\le f$，使 $g_s J(b)<c_0<g_sJ(f)$。令 $u\in(0,1)$ 满足 $v=b+u(f-b)$、$g_sJ(v)=c_0$，取 $w=f-v,\ l=u/(1-u)$。若 $s=o(R)$ 且 $q_x(f)/(G(o,x)J(f))\to0$，(6) 迫使每一种这样的选择均有
$$
             D_wJ(v)\le(1+o(1))(1+l a_2)^2D_wJ(b).
$$
这里的 $o(1)$ 由最终比和 $s/R$ 控制，对 $b$ 一致。所测是沿选定方向的实移次根，可以与全窗的第二根不同。未证明任意给定的 $f$ 都能找到 $T$ 一致小于一的切法。

## 传递范围

(1) 第二行可先按固定外探针加权，再按[磁荷传递 (2)–(3)][charge]和分离核极限，在实际切线上对任意两枚固定非负有界紧支体窗、正距的外部非负光滑探针使用。按物理半径留出取整和门槛余量。若两枚输入窗为 $v,w$，外探针为 $f$，相应读数为 $D_w m_f(v)$ 和 $G(o,f)D_wJ(v)$。全正壁只在逼近原格上使用。

(4)–(5) 是原格二值站特有的延拓。不能将正切分式直接用于有许多站的增量。即使每一个单站都允许，该证明也只在原始背景小磁荷时启动一次，不允许在已超门槛的背景上重复。(6) 在切线上直接对固定体窗、固定外探针使用实移 Pick 表示，不需把格上所有实移根一起传递。

[barrier]: ../../20261211-ising-c4-05/zero/barrier.md
[sector]: ../../20261211-ising-c4-05/zero/martingale.md
[cover]: ../../20261211-ising-c4-05/zero/cover.md
[relative]: ../terminal/monotone.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md
[direction]: ../../20261211-ising-c4-05/zero/direction.md
[local]: ../rank/local.md

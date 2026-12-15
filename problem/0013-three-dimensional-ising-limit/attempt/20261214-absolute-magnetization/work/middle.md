# 取等时平直边中段的根增量消失

采用同题另一份[形状 Hessian](../../20261214-fixed-point-subtraction/work/shape.md)、[修正盘余项 (1)–(5)](../../20261214-fixed-point-subtraction/work/correct.md)和[变长表 (1)–(6)](../../20261214-fixed-point-subtraction/work/vary.md)的候选前提。下面保留长度偏导中的正项。先给一条只用单调性的数值估计，再说明如何接入这几份公式。

## 在近侧和远侧两种距离中积分

半径 $r$ 固定。在水平圆头条的上边取根，距左右接点分别为 $v,w>0$，记其平均熵增为 $G(v,w)$。由凸体一侧支撑和纯性，$G\ge0$。它对称，且分别非增，因为固定根与上边高度，向任一端延长都只增加条件。写
$$
 \begin{split}
      g_l(v)&=G(v,l-v),\quad m(v)=G(v,v),\quad
                 P(v,w)=-\partial_w G(v,w)\ge0,\\
      M(l)&=\int_0^{l/2}v g_l(v)\,dv,\quad
                T(l)=l\int_0^{l/2}(l/2-v)P(v,l-v)\,dv.
 \end{split}
$$
可按[二根扰动约定](../../20261214-fixed-point-subtraction/work/pivot.md)先对各格站位置作光滑扰动。以下只须单调性及 $M$ 的一阶公式，不用二根密度在扰动消失时收敛。对 $0<\delta\le1$、$U>0$，令
$$
       \langle f\rangle=\delta U^{-\delta}\int_0^U l^{\delta-1}f(l)\,dl,
             \qquad X=\langle l^2 m(l/2)\rangle .
$$
则
$$
   \boxed{\qquad
       \frac18 X\le\langle l M'(l)\rangle+32\langle T(l)\rangle .
          \qquad}                                                  \tag{1}
$$

事实上 $lM'=l^2m(l/2)/4-l\int_0^{l/2}vP(v,l-v)dv$。取 $\eta=1/16$，对 $w=l-v\ge (1+\eta)v$，有 $v\le 2(l/2-v)/\eta$。对其余部分改用 $v,w$ 作积分变量。由分别非增，
$$
 \int_v^{(1+\eta)v}P(v,w)\,dw
           \le m(v)-m((1+\eta)v).
$$
因而其对负项平均的贡献至多
$$
 \begin{split}
    &\delta U^{-\delta}(2+\eta)^\delta
          \int_0^{U/2} v^{1+\delta}[m(v)-m((1+\eta)v)]\,dv\\
    &\qquad\le
      (1+\eta/2)^\delta[1-(1+\eta)^{-2-\delta}]\, X/4\le X/8.
 \end{split}
$$
上端无额外损失，因第二份积分放大后多出来的尾段带负号。这里允许 $P$ 靠近两端等距处集中。

又记 $f(r,l)$ 为该圆头条的平均熵，$H(r,l)$ 为两枚半圆帽上根增量的弧长积分。由[修正项 (2)](../../20261214-fixed-point-subtraction/work/correct.md)，
$$
      l M'=\tfrac18 l^2 f_{rl}+T(l)-\tfrac18 l^2 H_l ,
                      \qquad H_l\le0 .                             \tag{2}
$$
设 $P_0(l)=l M'(l)-l^2 f_{rl}/8$。这是非负量。由 (1)–(2) 得
$$
      X\le264\langle P_0\rangle+\langle l^2 f_{rl}\rangle .          \tag{3}
$$
因而不用把 $P$ 在等距处另作正则性假设。

## 长度表可以从零开始

沿用变长表稿的 $k_\alpha,k_\gamma,Z,\delta,\lambda,\Lambda,v,x,y$ 和 $r=e^t$，再要求 $\delta\le1$。取
$$
        u(t,z)=\Lambda(t) z^{1/\delta},\qquad l=r u(t,z),\qquad
        \Lambda(t)=\lambda/Z(t),\qquad 0<z\le1 .
$$
即去掉原表的下端平移，$U=r\Lambda$。$z$ 取均匀测度时恰是 (1) 的平均。$\kappa(t)=\dot l/l=1-Z'/Z$ 不依赖 $z$，且 $1-\gamma\le\kappa\le1+\gamma$。在有限紧支测试段内先将 $z$ 下截到 $\epsilon>0$，再送至零。原格 $0\le M(l)\le l^2\log(2)/8$，直扫率在固定 $t$ 紧段上有界。长度分部在下端最多损失常数倍的 $\epsilon y$，故消失。受扰时先用有根导数的局部一致有界性，在下截以后送位置扰动至零。这里也可在紧段上先用固定扰动把 $z$ 放回到零再送扰动至零。

以 $\mathcal A_\lambda=k_\alpha*\langle b(r)+2\pi M(l)\rangle$ 记新的修正势。按[变长表稿 (4)–(6)](../../20261214-fixed-point-subtraction/work/vary.md)，有同样的结论，且表上端现在为 $\Lambda$。为保留正项，设
$$
             f_*(t,u)=r\partial_l F_r(ru),\qquad
             D(t)=\langle f_*(t,u)\rangle-f_*(t,\Lambda)\ge0 .
$$
在原稿使用负的 $v_u$ 时保留边界项，得到
$$
  \int_0^1(\pi v+A u v_u)\,dz
       =\pi[f_*(t,\Lambda)-x(t)]+(\pi-A\delta)D(t).                \tag{4}
$$
$A\delta<\pi/2$。从[修正项 (4)](../../20261214-fixed-point-subtraction/work/correct.md)到其 (5) 的过程中，将原来丢下的 $2\pi\kappa(t)\langle P_0\rangle$ 也保留。其系数因沿路径有 $\dot l=\kappa l$。

为使用 (3)，对每一份平滑非负测试 $\psi$，有
$$
 \left|\int \psi\langle l^2 f_{rl}\rangle dt\right|
            \le C\int(\psi+|\psi'|)\Lambda^2(1+y)\,dt .             \tag{5}
$$
确实 $l^2 f_{rl}=u^2[\dot v-v-(u+\dot u)v_u]$。第一项沿 $t$ 分部，$|\dot u|\le\gamma u$。最后一项按 $u$ 分部，用
$$
           0\le\langle -u v_u\rangle=\delta D(t)\le\delta y(t) .
$$
对受扰版本，可用 $v=r(f_l-a/\pi)$ 直接分部，极限后再用 $|v|\le C+y$。含 $\kappa$ 的测试同理，因 $|\dot\kappa|\le C$。

综上，在正卷积核上有绝对常数 $c>0$，使
$$
\boxed{\begin{split}
     \mathcal A_\lambda'(t)
        &\ge\pi\int k_\alpha(t-s)[f_*(s,\Lambda(s))-x(s)]\,ds\\
        &\quad+c\int k_\alpha(t-s)\{D(s)+X(s)\}\,ds-C\lambda .
\end{split}}                                                       \tag{6}
$$
这里 $X(s)$ 是半径 $\exp s$ 和相应上端 $U$ 的 (1) 左侧读数，未乘 $1/8$。事实上可用正项的一半控制 (3)，另一半留作 $\langle P_0\rangle$ 的积分。送光滑紧截断到正卷积时，用[半盘粗界](../../20261214-fixed-point-subtraction/work/half.md)控制 $M$。对 (5) 右边，大段平均仅花 $C\lambda^2$，因 $Z\ge1$ 且每单位段 $1+y$ 的积分至多常数乘该段 $Z$ 的最小值。其余测试的费用仍为 $C\lambda$。原格不需为同时发生的两根事件指定极限密度。


## 等号列的后果

令 $\lambda_j\to0,\ t_j\to+\infty$，在一条 $\mathcal A'_{\lambda_j}(t_j)\to0$、$Y_{t_j}\to Q$ 的列上工作。以下 $\mathsf E_j$ 表 $s$ 按 $k_\alpha(t_j-s)$ 取平均，所有 $l$ 的表平均都在相应 $s$ 上进行。保留[变长表 (5)–(6)](../../20261214-fixed-point-subtraction/work/vary.md)的几乎处处及局部一范数量词。由原稿的下盖及 (6)，
$$
   Q\ \text{伸缩固定},\qquad
     \mathsf E_j\{X+D+\langle P_0\rangle\}\longrightarrow0,\qquad
     \mathsf E_j\langle |f_*(s,u)-i_Q(2)|\rangle\longrightarrow0 .   \tag{7}
$$
对含 $P_0$ 的说法可先保留表积分与 $s$ 上的光滑测试，再取格位置扰动的下极限。原格的 $T$ 和 $-H_l$ 两个正项也可直接按正分布导数取极限，在正开段内作穷尽。最后一式用 $f_*$ 随 $u$ 非增及 (4)。

以下各读数不再需要位置扰动。对每个固定 $a>0$，
$$
                  \mathsf E_j\, U^2 G(aU,aU)\longrightarrow0 .      \tag{8}
$$
只须在 $X$ 中取 $l/U$ 比 $\min(1,2a)$ 小而与它可比的一个小区间，利用单调性。特别对固定 $0<b<B$ 和 $0<\epsilon<1/2$，有
$$
    \mathsf E_j\sup_{bU\le l\le BU}
            l\int_{\epsilon l}^{(1-\epsilon)l} g_l(v)\,dv\to0 .     \tag{9}
$$
可将 $U$ 换成固定倍数的上端。若将 $s$ 换成 $s+\sigma$，$|\sigma|$ 有固定上盖，核的比值有界，$Z$ 也只变固定倍数。因此 (8)–(9) 仍可用在尺度按固定倍数放大后的直边上。

还有保留右圆帽、只把左端推远的无权比较。固定 $0<b<B<1$，令 $v$ 从保留端算起。则
$$
    \mathsf E_j\, U\int_0^{bU/2}
                    [g_{bU}(v)-g_{BU}(v)]\,dv\to0 .                \tag{10}
$$
在 $bU/4\le v\le bU/2$ 用 (8)。对 $0<v<bU/4$，把差写成 $l$ 从 $bU$ 到 $BU$ 对 $P(v,l-v)$ 的积分。此时 $l(l/2-v)\ge b^2U^2/4$，表密度至少 $\delta/U$。故乘 $U$ 后上盖为 $C_{b,\delta}\langle T\rangle$，由 (7) 即得。此处可在受扰位置先作正积分，用 $T\le P_0$，然后用局部紧段上的有根收敛。端点若不取一般值也可将 $b$ 稍减、$B$ 稍增再上盖。若用普通无扰格，给定长度和直边根以后，其中一根格矢恰在其余边界上的事件在转角积分下为零，故根函数在正参数处连续。

长度从零出发的表并未丢掉首矩。相反，任意一枚固定内点长度都给出同一个端值。对 $0<b<1$，
$$
 \mathsf E_j\left\langle\big|M(l)-M(bU)\big|\right\rangle\to0.        \tag{11}
$$
为证此式，先由 $lM'=l^2m(l/2)/4-l\int_0^{l/2}vP(v,l-v)\,dv$ 和 (1) 的证明得到
$$
       \langle l|M'|\rangle\le C\big(X+\langle P_0\rangle\big).
$$
从较小的 $l$ 积到 $bU$ 以后，按表换序，导数在 $s'$ 处所带权是 $(s'/U)^\delta$。从 $bU$ 向上时权是 $1-(s'/U)^\delta$，在这一区间至多 $b^{-\delta}(s'/U)^\delta$。故由 (7) 得结论。

特别可用同一个 $l$ 比较[双直边闭环 (9)](loop.md)的两种半径。两种 $U$ 之比有固定界时，选 $l$ 落在各自 $U$ 的固定内部区间内。(11) 在这种端点变化下也一致，证明中的 $\max(1,b^{-\delta})$ 有界即可。**尚未推出** $M(bU)$ 自身趋零。以 $v$ 为权的积分可在任意小的 $v/U$ 处积累，(8)–(11) 只控制中段及远端位置的替换。

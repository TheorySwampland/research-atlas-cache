# 平面复源的临界角全强度速度

承接[有界首根稿](planar.md)，去掉该稿 (2) 中 $F(\Re z)\le M$ 的限制。本稿使用 10 端新写的[三标权 (1)–(3)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)与[三标投影 (2)、(5)](../../../20261211-ising-c4-10-replica-coupling/tilt/probe.md)，另用该端的[实速度 (3)–(6)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)、[端点上盖 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/marginal.md)、[双包 (1)–(4)](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md)及本文明示的候选输入。与该端[强弱切割](../../../20261211-ising-c4-10-replica-coupling/tilt/cutoff.md)同时推进，下文给所需切割及第三标记的证明。同一结论亦见该端[闭临界角 (1)–(2)](../../../20261211-ising-c4-10-replica-coupling/tilt/critical.md)，两稿共用三标权等候选输入。

## 结论

在任意实际切线及其任意正单位下，记 $Q$ 为非负面源的远端磁荷及其复延拓，$H(z)=Q(z)-DQ(z)[z]$。光滑面流 $T_s$ 从恒等开始，初速度为 $v$。则有统一模型常数 $C$ 使任意光滑紧支面窗 $z$ 在逐点 $|\Im z|\le(\Re z)/\sqrt3$ 时满足
$$
 \boxed{\qquad
      \left|\left.\partial_s\right|_0\Re Q((T_s)_\#z)\right|
                    \le C\operatorname{Lip}(v)\,\Re H(z).
       \qquad}                                                      \tag{1}
$$
支撑、强度及两色分解任意。若沿程 Lipschitz 常数的时间积分为 $l$，终点推前源为 $\widetilde z$，则
$$
    e^{-Cl}\Re Q(e^{Cl}z)
      \le \Re Q(\widetilde z)
      \le e^{Cl}\Re Q(e^{-Cl}z).                                   \tag{2}
$$
两侧适用于有界紧支面密度。这里控制几何速度的实部。若改用绝对值模，单色小源在临界角处的三次项不再消失。

令
$$
 z=e^{\mathrm i\pi/6}\sqrt2 f_+ + e^{-\mathrm i\pi/6}\sqrt2 f_-,
              \qquad f=f_++f_-,\quad f_\pm\ge0 .
$$
按[角度速度 (1)](../sector/speed.md)的面窗版，见[有界首根稿 (3)](planar.md)，
$$
      \Re H(z)\asymp H_5(f)-D^2Q(f)[f_+,f_-],\qquad
           H_5(f)=T(f)-DT(f)[f],\quad T=Q+H/2 .                   \tag{3}
$$
以下各步骤中 $f$ 是实参考场，并非复场的实部。两色可重合。

## 一阶响应给出的切割

记 $s_f(x)$ 为 $DQ(f)$ 的面积密度，$0\le s_f\le1$。把 $f$ 限制在 $\{s_f\ge1/2\}$ 得到 $A$，余下为 $B$。两种颜色按同样方法限制。对非负窗 $a$ 记 $|a|=\int a$，$K(r)$ 为径向二点，
$$
 \begin{aligned}
       U_f(x)&=\sum_{j\in\mathbb Z}K(2^j)
                      Q(f\mathbf1_{B(x,2^j)})^2,\\
       V_a(x)&=\iint K(\operatorname{diam}(x,y,u))a(y)a(u)\,dy\,du,
            \qquad E_5(a)=\int a V_a^2 .
 \end{aligned}
$$
$E_3$ 是 $K(\operatorname{diam})$ 的三线性型，允许三个不同的非负输入。下文用
$$
 \boxed{\begin{aligned}
    Q(B)+E_5(A)+\int A(1-s_f)^2&\le C H_5(f),\\
    V_A(x)\le C U_f(x)&\le C'(1-s_f(x))
                                   &&(A\text{ 几乎处处}),\\
    E_3(A_+,A_-,A)&\le C\big[H_5(f)-D^2 Q(f)[f_+,f_-]\big].
 \end{aligned}}                                                      \tag{4}
$$

先证第二行。对任意 $a\le A$，$Q(a)\ge DQ(f)[a]\ge |a|/2$ 由 GHS。按真实直径分二幂层给 $V_A\lesssim U_f$。反向所需的
$$
                      s_f(x)\le \exp(-c U_f(x))                    \tag{5}
$$
来自[同盒导数损失 (2)](../cube/curvature.md)。具体地，在原格从内向外按同心二幂盒逐层加源，每步用该式，得 $-\log s_f(x)$ 至少为各层 $K(2^j)$ 乘该步前后磁荷平方增加量之和的固定倍。零初始磁荷及滑动幂 $\sum_{k\ge j}K(2^k)\le C K(2^j)$ 给出 (5)。送切线时可只用有限个固定物理层，最小层整盒一次加入，最外层以外的场按 GHS 撤去。固定层的磁荷用格胞逼近，圆盘及格方盒互含于固定倍径，边界零面积。对观测站中心的变动，磁荷差至多为源差的一次范数，故这些有限层在固定中心紧集上可随中心传递。原格远端导数只需在任意非负面测试上积分，左边即收敛到实际 $s_f$ 的积分。再对可数层数送极限即得几乎处处版本。取 $s_f\ge1/2$ 后 (5) 给所求上盖。

由[去掉三次项后的 GHS (5)](endpoint.md#去掉三次项后的-ghs)，对 $0\le a\le f$ 有
$$
                H_5(f)\ge T(a)-DT(f)[a].
                                                                    \tag{6}
$$
沿 $a$ 到 $f$ 的有序线段积分即可，不要求任意有号方向下的联合凹性。还需逐点不等式
$$
                 1-DT(f)(x)\ge\tfrac12(1-s_f(x))^2.              \tag{7}
$$
在有限图上取远端站和第 $i$ 站的截断二点，除以它们的零场二点，沿 $\sqrt u f$ 为 $E e^{-u\xi}$，由[完全单调性](../../../20261211-conformal-locality/choice/magnetic/delete.md#正实强度的完全单调性)。相应 $DT(f)$ 的归一坐标为 $E(1+\xi)e^{-\xi}$。用 $1-(1+t)e^{-t}\ge(1-e^{-t})^2/2$ 和 Jensen 得 (7)。按自由耗尽、远端极限、格胞积分传递，平方项也可在每个非负小窗上先用 Jensen，再取 Lebesgue 点。

在 (6) 中取 $a=\epsilon A$，用[五次式 (3)–(4)](endpoint.md)及 (7)，
$$
        H_5(f)\ge \frac{\epsilon}2\int A(1-s_f)^2-C\epsilon^5 E_5(A).
$$
第二行已经证明，故固定小 $\epsilon$ 可吸收末项。对强部，按[实源容量](../../../20261211-ising-c4-10-replica-coupling/tilt/envelope.md)的面窗输入，取 $\nu\le B$ 使 $|\nu|\ge c Q(B)$、$E_3(\nu,\nu,\nu)\le|\nu|$。在 (6) 改取 $\epsilon\nu$，由 $T\ge Q$、实轴三次下盖和 (7)，
$$
       H_5(f)\ge\epsilon|\nu|/8-C\epsilon^3|\nu|.
$$
至此得第一行。实轴三次及五次估计在面内使用时，碰撞只需 $2b_*<2$，理由同[有界首根稿](planar.md)。

最后令 $w=A+\xi A_++\eta A_-$，$|\xi|,|\eta|\le1/3$。沿 $w+t B$，双曲线实参考场逐点至少为 $t B$，故[双曲线 (1)](hyperbola.md)结合 GHS 给
$$
         |Q(w+B)-Q(w)|\le\int_0^1 DQ(t B)[B]\,dt=Q(B).
$$
由双圆盘 Cauchy 估计，
$$
         |(D^2Q(f)-D^2 Q(A))[A_+,A_-]|\le9 Q(B).
$$
用 (6) 上游的零点五次余项，或[有界首根稿末节](planar.md#受控首根)中不带首根的第二式，对实源 $A$ 有
$$
    E_3(A_+,A_-,A)
         \le C\big[-D^2Q(A)[A_+,A_-]+E_5(A)\big].
$$
把二次导数换到 $f$ 并按 GHS 扩大两个探针得 (4) 末式。

## 两枚弱端点见到的强源

按[实速度 (3)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#两点正测度和填回其它内场)，$J_B(x,y)$ 表在强源 $B$ 下，带远端磁腿的两条反号法向腿的正核。令 $r=|x-y|$。需要的估计是
$$
     \boxed{\qquad
        \iint A(x)A(y)r^2 J_B(x,y)\,dx\,dy\le C Q(B).
          \qquad}                                                    \tag{8}
$$
普通端点估计只处理反号两腿中的一枚落在强部的情形。这里强部还可单独提供第三枚普通磁标。

分配一份总质量恰为 $Q(B)$ 的测度
$$
                  d\mu(u)=B(u)\int_0^1 s_{tB}(u)\,dt\,du .
$$
严格说，先对各 $t$ 的导数测度取弱积分，其密度由一上盖。对任意可测 $E$，GHS 给 $\mu(E)\le Q(B_E)$，故
$$
                  Q(B)-Q(B_{E^c})\le\mu(E).
$$
若 $x$ 为一枚弱点，则对全部 $l>0$，
$$
        Q(B\mathbf1_{B(x,l)})\le C\mu(B(x,Ll))                     \tag{9}
$$
对某个统一充分大的 $L$ 成立。事实上取足够远的外部背景 $C'=B\mathbf1_{B(x,Ll)^c}$，则 $s_{C'}(x)\ge s_f(x)\ge1/2$。由[双包稿 (3)–(4)](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md#分子分母的估计)的单包增量，
$$
    Q(C'+B\mathbf1_{B(x,l)})-Q(C')
          \ge c s_{C'}(x) Q(B\mathbf1_{B(x,l)}).
$$
左边至多 $Q(B)-Q(C')$，得 (9)。这里只需二幂半径，实际操作可用一套固定的可数圆盘和扩大圆盘。具体地，每个二幂 $l$ 取步长 $l/100$ 的网格中心 $c_x$ 使 $|c_x-x|\le l/50$，先给 $B(x,l)$ 换成 $B(c_x,2l)$，$C'$ 取 $B(c_x,Ll/2)$ 外的源。单包估计的中心仍可用 $x$，因为内包和外场在以 $x$ 为心的 $3l$ 与 $Ll/3$ 半径之间有充分缓冲。只用可数个外场的 $s_{C'}\ge s_f$，在其空球内取连续代表。调整 $L$ 即得所有半径的 (9)，对 $A$ 几乎处处同时成立。

现固定两枚弱点 $x,y$，在 $x$ 周围撤去半径充分大固定倍 $r$ 内的强场，外层记为 $C$，可用上述可数网格取略大的圆盘。按[实速度 (4)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#两点正测度和填回其它内场)，
$$
     r^2J_B(x,y)\le r^2 J_C(x,y)+C_1 K(r)\mu(B(x,C_2 r)).
$$
由[双包 (1)–(2)](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md#结论)，
$$
                    r^2J_C(x,y)\le C_3 s_C(x)m_C(x)
                                     \le C_3 m_C(x).               \tag{10}
$$
具体在 $x,y$ 放两份半径趋零的非负面概率窗，先各乘 $\epsilon$，以实速度稿 (6) 读出 $J$。双包上盖除以 $\epsilon^2$，用两枚小包的磁荷均为 $\epsilon+o(\epsilon)$，先送 $\epsilon$ 至零，再缩窗。$C$ 与两标有正距，按分离标记的局部平移或取 Lebesgue 点即得 (10)。所用 $C$ 仍可只取可数个外场。

由[带标环带 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/marked.md#环带中实际磁荷的和)及 (9)，
$$
 \begin{aligned}
        r^2 J_B(x,y)
          &\le C\sum_{2^j\ge r} K(2^j)\mu(B(x,C_4 2^j))\\
          &\le C'\int K(\operatorname{diam}(x,y,u))\,d\mu(u).
 \end{aligned}                                                       \tag{11}
$$
末步用滑动幂几何求和。对 $A(x)A(y)$ 积分得 $C'\int V_A\,d\mu$。由 (4) 第二行，$V_A$ 在 $A$ 几乎处处有统一常数上盖，这足以将其上盖推广到每个 $u$。若 $A=0$ 无须再证。否则当 $u$ 在 $A$ 的测度支撑内，取趋向 $u$ 的好点由 Fatou 得到；在支撑外任选一枚距离至多支撑距离两倍的好点，把三点中心由 $u$ 移到该点，任一原直径至多放大三倍，故按二点可比仍有统一上盖。于是 $\int V_A\,d\mu\le C Q(B)$，证明 (8)。

## 三枚标记的合并

按 10 端[三标权 (1)–(3)](../../../20261211-ising-c4-10-replica-coupling/tilt/triple.md)，对这批固定窗使用同一删图分解
$$
     r^2 J_z(x,y)=\int z(u)P_{xyu}(z)\,du,\qquad
      0\le P_{xyu}(f)\le P_{xyu}(B)\le P_{xyu}(0)\le C K(D),
$$
其中 $D=\operatorname{diam}(x,y,u)$。令 $A_z$、$B_z$ 为 $z$ 对应的两种强弱限制。所用比较可以用测度表示，核记号只为简化。因为 $|z|\le\sqrt2 f$ 且 $(\Re z)^2-(\Im z)^2\ge f^2$，
$$
 \begin{aligned}
             |P_{xyu}(z)|&\le P_{xyu}(f),\\
    |P_{xyu}(z)-P_{xyu}(0)|
           &\le C K(D)\big[U_f(x)+U_f(y)+U_f(u)\big].
 \end{aligned}                                                       \tag{12}
$$
末式把该稿的两次差值相加。几何速度是
$$
    \frac12\iiint
      \frac{(v(x)-v(y))\cdot(x-y)}{r^2}
                 z(x) z(y) z(u)\,P_{xyu}(z)\,dx\,dy\,du .
$$
先令 $\operatorname{Lip}(v)\le1$。按三标落在哪一区划分。

* 若 $x,y$ 中至少一个在强部，用 (12) 首式，第三标全积分，再用[端点上盖 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/marginal.md)，至多 $C Q(B)$。
* 若 $x,y$ 都在弱部而 $u$ 在强部，先用 $P_{xyu}(f)\le P_{xyu}(B)$，再按 (8) 付 $C Q(B)$。
* 三标都在弱部时，将 $P_{xyu}(z)$ 换成 $P_{xyu}(0)$。由 (12) 及三点直径对称，代价至多
$$
          C\int A V_A U_f\le C'\int A(1-s_f)^2 .
$$
    剩下的零场核为实数。展开 $A_z$ 两种标签，纯色三次项的实部为零，故取实部后至多为 $C E_3(A_+,A_-,A)$。

上述三项由 (3)–(4) 合计即得 (1)。沿流同时调整单位，使用
$\partial_\lambda(e^{-\lambda}Q(e^\lambda z))=-e^{-\lambda}H(e^\lambda z)$
的实部得到 (2)。有界紧支密度按同一两色非负分解光滑逼近，固定推前前后的读数均由固定面窗指数矩传递。

## 对最佳单位的后果

取 $v(x)=x$，令 $X_\tau=X(e^\tau\cdot)$。把[最佳单位 (1)](../sector/metric.md)中的源限在同一平面，由 (2) 两个方向有
$$
              \left|\log d_{*,\rm plane}(X,X_\tau)\right|
                              \le C|\tau| .
$$
同一平面上的对数分位速度在全部形状和强度下一致有界，故该稿 (4) 的平面版成立。在这些候选输入下，若每枚切线的平面速度振荡为零，则按隐函数定理有共同磁荷伸缩律，再由[单面磁荷恢复](../../../20261211-ising-c4-10-replica-coupling/plane/charge.md#比例与尺度律)给整场伸缩律，后续可接 07 端的消漂候选。这里未将一致有界提高为振荡为零，也未给体窗的同样估计。

# 磁二点的归一化微分可在复距离上估计

ising-02（t17d），Lacia。固定[小壳预测 (1)–(4)](shell.md)的三维临界 Ising 模型及单条实际切线 $X$。采用该稿前提、07 [归一化微分 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/orbit/trace.md)、08 [欧氏正间隙 (3)–(4)](../../20261211-ising-c4-08-even-spectrum/operator.md)、t16w [磁质量 (1)](../../20261211-conformal-locality/light/scalar.md)及零场 Wick 上盖。所读 Git blob 依次为 534eab4f、81debadc、f0ebc07f、5064b929。上游均按候选使用。

## 结论

单位距二点为一。对 $\Re r>0$ 取
$$
       K_X(r)=\frac{2\pi}r\int e^{-rm}\,d\rho_X(m),\qquad
              \Omega_X=\sup_{u\in\mathbb R}
                          e^{-\rho|u|} A(\sigma_u X)
$$
其中 $A$ 同小壳预测稿。对右半平面任一紧集及任意固定 $\epsilon>0$，取 $\rho>0$ 充分小，有
$$
       \boxed{\qquad
         \left|rK_X'(r)-K_X'(1)K_X(r)\right|
                             \le C_\epsilon\,\Omega_X^{1-\epsilon}.
         \qquad}                                                    \tag{1}
$$
紧集稍扩大后 Cauchy 给出任意固定阶导数的同类上盖。这里没有假定 $K_X$ 在复右半平面无零点。重要的是 $\Omega_X$ 的幂可任意接近一，即便所测紧集不贴近实轴。

取包含目标紧集及 $1$ 的有界开矩形 $\mathcal R$，闭包仍在右半平面内。以下 $c>0$ 足够小使 $\Re r>6c$。欧氏时间沿单位向量 $e_0$，写
$$
    C_X(r;s,y)=\langle\Theta^E(s,y)X(0)X(r e_0)\rangle_X ,
                         \qquad y\in\mathbb R^2 .
$$
$\Theta^E$ 用 07 归一化微分稿的欧氏迹号。先只在正实 $r$ 及分离点使用。由该稿 (4)，(1) 左边的有号量是两个截断积分之差。第一项对 $C_X(r;s,y)$ 积 $ds\,d^2y$，第二项对 $K_X(r) C_X(1;s,y)$ 积同样变量。各自先用同半径的小球在两个磁点挖孔及大球截断，最后取极限。这里小球可按原稿取径向光滑窗。点式可将原稿分离磁窗收至点，或采用[有限表稿 (3) 后](../glide/average.md#有限表控制)的逐环带论证。小球处的有号差及远尾的可积性也由下面同一估计给出。

## 两端保留实时间坐标

在实正长度 $r$，利用欧氏时间反射 $s\mapsto r-s$，把积分分成两份相同的 $s\le c$ 部分，及 $s=c+v(r-2c),\ 0\le v\le1$ 的中段。对 $r=1$ 的参照也作此分割。先在大端以绝对收敛去掉远球，再在两端的同一局部坐标中相减。所得表达式为
$$
 \begin{split}
  &2\int_{s\le c}\int
       \big(C_X(r;s,y)-K_X(r)C_X(1;s,y)\big)\,d^2y\,ds\\
  &\qquad+I(r)-K_X(r)I(1),\\
    I(r)&=(r-2c)\int_0^1\int
             C_X(r;c+v(r-2c),y)\,d^2y\,dv .                         \tag{2}
 \end{split}
$$
去掉大端的证明在下一节。这一写法使需要贴近磁点的迹都保留真实欧氏相对坐标。

第一项在 $s\le c$ 的有界小区间和 $y$ 的有界集内，以读取面 $s=2c$ 把 $\Theta^E(s,y)X(0)$ 与 $X(r e_0)$ 分开。后者成为 $e^{-(r-2c)D}X(0)\Omega$，按内积的线性槽读取，在 $\mathcal R$ 内为全纯且一致有界的波。前者按小壳预测稿 (4) 的点读数 $F(s,y)$，将读取面从 $-1$ 换成 $2c$ 只改变常数。若以 $X_0$ 表单磁点的对应读数，则它与右侧的配对为 $K_X(r)$。故两项相减时，$l_X(F)X_0$ 的部分精确抵消。在 $a=(s^2+|y|^2)^{1/2}$ 小时被积差至多
$$
                    C_\epsilon a^{-3+\zeta-\epsilon-\rho}
                                       \Omega_X^{1-\epsilon},
$$
其中 $\zeta>0$ 为小壳预测稿的指数。先取 $\epsilon,\rho$ 足够小即可，稍大的 $\epsilon$ 由 $\Omega_X$ 有界得到。这个上盖也控制原稿的径向小孔，故极限为 (2) 第一行在原点附近的普通积分。对其余固定有界分离集可用同一小壳稿的证明，把两点距离和距读取面的余量统一取正下界。具体先以固定小壳作光滑迹窗，再以两端反射范数和有限消矩体窗去磨光，费用为 $C_\epsilon\Omega_X^{1-\epsilon}$。

中段在 $y$ 有界时直接用两枚正间隙。两个相邻复时间差的实部至少为 $c$，普通能量带上对迹点用小壳稿 (1)，磁点用磁场能量上盖。分带后两个方向都有指数衰减，得到在 $\mathcal R$ 内全纯且模至多 $C\Omega_X$ 的核。此处 $s$ 的路径是随 $r$ 移动的直线段。只需对实 $r$ 核验积分原式，随后以全纯唯一性继续。

## 远尾只向磁对借一个小正幂

记 $L$ 为第一行中的 $(s^2+|y|^2)^{1/2}$，或中段的 $|y|$。取 $L$ 大于一个固定常数。选择略微倾斜的欧氏时间轴
$$
                 e=a e_0-b\,\widehat y,\qquad
        a^2+b^2=1,\quad b>0,\quad
            a\Re r-b|\Im r|\ge 3c_1>0\quad(r\in\overline{\mathcal R}).
$$
这里 $\widehat y$ 是 $y$ 的单位向量，$y=0$ 时任选同一平面内的方向。可先把 $\mathcal R$ 稍微扩大再选 $b$。在此轴上，迹点在两个磁点之前，且与最近磁点的实时间投影之差至少 $c_2 L$。第一行因为 $s\le c$，中段因为 $s$ 一致有界。中段的复空间平移在新坐标中也只有一致有界的虚部。

在投影时间 $-c_1$ 切开，磁对读为
$$
        Y(r)=e^{-c_1 D}X(0)
                       e^{-a r D+i b r P_\perp} X(0)\Omega ,
$$
其中 $P_\perp$ 为适当选择符号的单位空间动量。$|P_\perp|\le D$ 及所留正间隙给 $Y$ 在 $\mathcal R$ 上的一致全纯上盖。距迹点的长间隙可拆为两份。把固定比例的 $L$ 再分给磁对，把所有空间平移放在迹端。迹端离真空正交，故只取 $Y^\circ(r)=Y(r)-\langle\Omega,Y(r)\rangle\Omega$。为简便记 $c_3>0$ 充分小。迹端的范数上盖为
$$
       C\|e^{-c_3 L D}\Theta(0)\Omega\|
                         \le C L^{-3+\rho}\Omega_X .                \tag{3}
$$
空间平移的虚部由留下的其余固定比例 $L$ 支付。末步由小壳稿 (1) 对通常能量二幂带求和，能量 $E$ 的带费用为 $C E^3\max(E,E^{-1})^\rho\Omega_X$。迹在 Euclidean 和实时间下的整体号不改范数。上述分解在实 $r$ 与原式相同，若在第一槽使用复参数则先共轭参数以保证配对全纯。对复 $r$ 由唯一性与上一节的全纯核相认。

对任一内含的实正紧段，
$$
              \|e^{-c_3 L D}Y^\circ(r)\|\le C L^{-2\alpha}.
$$
这是相隔 $2c_3 L$ 的两份反射磁对的中心化四点平方范数。Wick 上盖中同侧配对恰为被扣的真空，余下两项都为 $O(L^{-4\alpha})$。在稍大的复矩形有统一常数界。对每个单位向量作配对，在大矩形挖去一个实内紧段，用两常数定理。目标矩形上该线段的调和测度有共同正下界，故对某个 $\eta>0$，
$$
              \|e^{-c_3 L D}Y^\circ(r)\|\le C L^{-\eta}
                               \qquad(r\in\mathcal R).
$$
这里两常数定理仅损失空间衰减幂，不改变 (3) 的 $\Omega_X$ 次数。取 $\rho<\eta$ 即得 $C L^{-3-\eta+\rho}\Omega_X$ 的远尾上盖，足以在三维积分，中段实际只需二维。因而 (2) 的各部分在 $\mathcal R$ 上局部一致绝对收敛，给出 (1)。

## 转到复预解式

记
$$
    G_X(t)=tK_X(t)/(2\pi),\qquad c_0(X)=-\tfrac12(1+K_X'(1)),
               \qquad \partial_t^*=t\partial_t.
$$
对任意固定 $\varphi_0<\pi/2$ 及 $\epsilon,\lambda>0$，取 $\rho$ 足够小。在 $|\arg t|\le\varphi_0$，
$$
 \left|(\partial_t^*+2c_0(X))G_X(t)\right|
     \le C_{\epsilon,\lambda}\Omega_X^{1-\epsilon}
                (|t|^\lambda+|t|^{-\lambda})
                \sum_{\delta=\delta_\pm}|t|^{-2\delta}.             \tag{4}
$$
对左边再作任意固定次 $\partial_t^*$ 仍成立。事实上在单位圆弧上就是 (1)。对 $s\in\mathbb R$，$\Omega_{\sigma_s X}\le e^{\rho |s|}\Omega_X$。在 (1) 的左边于 $r=1$ 求一次导数，给出 $s\mapsto c_0(\sigma_s X)$ 在零处的导数上盖 $C\Omega_X^{1-\epsilon}$。积分后有
$$
      |c_0(\sigma_s X)-c_0(X)|
                    \le C_{\epsilon,\lambda}e^{\lambda |s|}
                                      \Omega_X^{1-\epsilon}.
$$
于是用 $G_X(e^s t)=G_X(e^s)G_{\sigma_sX}(t)/G_{\sigma_sX}(1)$，并套滑动幂，得到 (4)。高导数在稍宽闭扇区内用 Cauchy。

设 $w\in\mathbb C\setminus(-\infty,0]$，$J_0(w)=\int (m^2+w)^{-1}d\rho_X(m)$。任取 $\theta_0<\pi$，在 $|\arg w|\le\theta_0$，有
$$
 \boxed{\quad
      \left|(w\partial_w+1-c_0(X))^j J_0(w)\right|
        \le C_{j,\epsilon,\lambda}\Omega_X^{1-\epsilon}
               (|w|^\lambda+|w|^{-\lambda})
                           \sum_{\delta=\delta_\pm}|w|^{-1+\delta}
                      \qquad(j\ge1).
      \quad}                                                        \tag{5}
$$
选 $\theta_0/2<\varphi<\pi/2$，主支平方根下
$$
   J_0(w)=\frac1{2i\sqrt w}
       \left(\int_{0}^{e^{i\varphi}\infty}
                    e^{it\sqrt w}G_X(t)\,dt
             -\int_{0}^{e^{-i\varphi}\infty}
                    e^{-it\sqrt w}G_X(t)\,dt\right).
$$
两条射线上均有一致指数衰减。在实正 $w$ 可先对 $m$ 的 Laplace 表示绝对换序，各自得 $(m\mp i\sqrt w)^{-1}$，相减给所写恒等式。一般 $w$ 由全纯唯一性。对 $t$ 分部，$w\partial_w+1-c_0$ 正好把被积的 $G_X$ 换成 $-(\partial_t^*+2c_0)G_X/2$。端点因 $2\delta_+<1$ 及射线快降消失。重复使用 (4)，必要时先减小其中的 $\lambda$，即得 (5)。

最后以 $z=r e^{i\theta}$，用[复预解参数稿](complex.md)中的 $N$ 及 $S=\partial+3-c_0,\ \partial=r\partial_r$。对 $j\ge1$，
$$
   |S^j N|
       \le C_{j,\epsilon,\lambda}\Omega_X^{1-\epsilon}
                (r^\lambda+r^{-\lambda})
                              \sum_{\delta=\delta_\pm}r^{-3+\delta}
                         \qquad (|\theta|\le\theta_0<\pi).          \tag{6}
$$
确实 $N$ 是 $J_0$ 的二阶差商的平均，节点分别为 $(z,z,\bar z)$ 与 $(z,\bar z,\bar z)$。在两节点分开的角域，直接用 (5) 和导数即可。在小角域，对差商用二阶导数在节点凸包上的积分，凸包仍在统一闭扇区且模与 $r$ 可比。对尺度作一次 $S$ 等价于在 $J_0$ 上先作一次 $w\partial_w+1-c_0$ 再取差商。这也允许再作任意固定阶角导数。式 (6) 未对 $N$ 取对数，不要求左半平面上的有号 $N$ 非零。

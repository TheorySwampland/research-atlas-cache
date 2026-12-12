# 在最坏的外层点只多加一枚小角

Lacia，ising-max-09。候选。接[逆荷选面 (1)–(7)](regular.md)（2bcbbc13）、[套盒 (1)–(7)](edge.md)（407ca0dc）、[单站加角 (2)、(5)](lift.md)（e999ae0a）、[乘积 (5)](../arbor/product.md)（35993015）、01 [删根 (4)](../../20261211-c4-01-dilation-order/covariance/incidence.md)（545845c2）、05 [点传递 (2)](../../20261211-ising-c4-05/zero/trace.md)（e366ac3b）及 04 [有界磁荷 (1)–(3)](../../20261211-scale-information/contact/inside.md)（56995737）。在任意磁荷下给一个有额外假设的逐层估计。新表也要使用同一层的两点上盖，为此必须先在原表上选择最坏点，不能直接假设新表满足同样的空间条件。

## 结论

题定三维最近邻单位耦合精确临界零场无限自由态的一条实际磁切线，允许任意正单位。取非负有界紧支体窗 $v$。用长度 $R$ 和场的二点根 $g_R$ 归一，以下 $R=g(1)=1$。固定中心 $x$，令
$$
 \begin{aligned}
  u_s&=v\mathbf1_{Q_s(x)},\qquad Q_s=1+J(u_s),\\
  q_z&=-D_z\log M,\qquad \Gamma_{zy}=D_y q_z,\qquad
                 h_z=D_zJ,\qquad J_{zy}=D_zD_yJ .
 \end{aligned}
$$
单点只读导数密度，两点总互异。假定 $F(u_2)<1$，且有 $B<\infty$ 和 $\beta<\gamma\le1$，$\beta$ 是滑动上幂，使
$$
       0\le 1/Q_t-1/Q_s\le B (s-t)^\gamma
                             \quad(1/2\le t\le s\le 2).            \tag{1}
$$
对 $1\le s\le2,\ y\in\partial Q_s(x)$，在 $u_s$ 处置
$$
         P_s(y)=\frac{Q_s^2\Gamma_{xy}}{h_x h_y},\qquad
         L_s(y)=\frac{Q_s J_{xy}}{h_x h_y}.
$$
有 $C,\eta>0$ 只依赖模型、$B,\gamma$，使
$$
 \boxed{\quad
       |P_s(y)-1|+|L_s(y)-2|\le C Q_s^{-\eta}.
 \quad}                                                             \tag{2}
$$
特别，
$$
 \boxed{\quad
  \left|\log\frac{h_x(u_b)/Q_b^2}{h_x(u_a)/Q_a^2}\right|
     \le C\int_{Q_a}^{Q_b} Q^{-1-\eta}\,dQ
                         \qquad(1\le a\le b\le2).
 \quad}                                                             \tag{3}
$$
(3) 由 (2) 沿新加入的面作余面积积分。因为 $d\log h_x$ 的密度为 $J_{xy}/h_x$ 乘新剂量，$dQ$ 的密度为 $h_y$ 乘同一剂量。原单位时 (1) 取 $Q_s=1+g_R J(v|_{Q_{sR}(x)})$，(2) 两个分数分别再除以 $g_R^2$ 和 $g_R$。

## 先只在旧表上估计

以下也允许 $3/4\le s\le2$。缩短半宽至 $s-d$，$0<d\le1/8$。记 $g_d=g(d)$。由逆荷选面稿的方法有
$$
 \begin{gathered}
      c Q_s^2\le h_y(u_s)\le C Q_s^2,\qquad
      q_y(u_{s-d})\le C(Q_s+g_d),\\
      \Gamma_{xy}(u_{s-d})\,h_y(u_{s-d})
                \le C [g_d^2+q_y(u_{s-d})^2] h_x(u_{s-d}).         \tag{4}
 \end{gathered}
$$
末行直接用单站加角 (5)，以 $x$ 和远标为两个外方向。$y$ 在棱或角时仍有同样的空盒。

说明前两项对 $\gamma$ 的改动。在逆荷选面 (3)–(6) 中每步 $d\tau=dJ/(1+J)^2$ 总长改为 $B d^\gamma$，恰用 $\sum_d d^\gamma g_d<\infty$。若 $Q_s\to\infty$，在该稿 $d_Q$ 以前得 $q_y\le C Q_s$，之后 $d_Q^\gamma Q_s\to0$，以 $d^\gamma q_y$ 代替 $d q_y$ 作相同的首次增长估计。故对任意预定小的 $\epsilon_1$，在 $d\le d_Q$ 的小尺度有
$$
    q_y(u_{s-d/2})\le (1+C_B\epsilon_1) q_y(u_{s-d})
                                       +C_B d^\gamma g_d^2 .
$$
取 $1+C_B\epsilon_1<2^{\alpha/2}$，滑动下幂 $\alpha>0$ 给第二项结论。具体地除以末层 $g$，从任一较早尺度 $r$ 传来的因子至多 $C(d/r)^{\alpha/2}$，该层增量除以 $g_r$ 后至多 $C_B r^\gamma g_r$，首项 $Q_s/g(d_Q)$ 有界。由此 $\sum_{d\le d_Q} d^\gamma q_y(u_{s-d/2})$ 有界，给 $h_y$ 上盖。$Q_s$ 沿子列有界时直接用套盒 (3) 和 $d\tau$ 积分。非二幂用单调性及固定倍比较。下盖见乘积 (5)。

## 固定终点后加一站

选 $s>3/4$。在 $x$ 单独加角，使新表在 $s$ 处的 $J$ 增量为 $\lambda Q_s$，$0<\lambda\le1$。较早的 $u_t$ 用同一角。用波浪号表示新读数，置
$$
 \begin{aligned}
 b_s&=\lambda Q_s/h_x(u_s),\qquad
 b_t=\frac{b_s}{1+b_s[q_x(u_s)-q_x(u_t)]},\\
 \lambda_t&=b_t h_x(u_t)/Q_t,\qquad
                \widetilde Q_t=(1+\lambda_t)Q_t .
 \end{aligned}
$$
此处 $\lambda_s=\lambda$。乘积 (5) 给
$$
            0\le\lambda_t\le C\lambda Q_t/Q_s\le C\lambda .        \tag{5}
$$
在 $u_t$ 处给任意 $z\ne x$ 定义 $P_t(z),L_t(z)$，沿用前式的分数，即使 $z$ 不在该壁上也可。单站平移后有
$$
 \begin{aligned}
   \widetilde q_z &= q_z+b_t\Gamma_{xz},\\
   \frac{\widetilde h_z}{h_z}
         &=1+\lambda_t L_t(z)+\lambda_t^2 P_t(z),\\
   \boxed{\quad
     \frac{\widetilde h_z/\widetilde Q_t^2}{h_z/Q_t^2}
           =\frac{1+\lambda_t L_t(z)+\lambda_t^2 P_t(z)}
                        {(1+\lambda_t)^2}.
         \quad}
 \end{aligned}                                                       \tag{6}
$$
确实第一步 $\widetilde J=J+b_t h_x$，对第 $z$ 个角求导时 $D_z b_t=b_t^2\Gamma_{xz}$。这是保持原格实际所加角固定的求导。由删根 (4) 有
$$
                       0\le L_t(z)\le 2\sqrt{P_t(z)}.              \tag{7}
$$
更精确地，该式用于密度时可先在格上比较 $\partial_\infty\Gamma_{xz}$ 与 $\Gamma_{xz},h_x,h_z$，再传距离分离的两点。

说明为什么可在新表上使用原格的无源估计。对固定试验在每个实现格把 $x$ 对应格站的正角增加至单站加角 (2) 的平移量为 $U_N b_{s,N}$，其中 $U_N$ 为格胞磁单位，$b_{s,N}$ 用该行的格读数按上式选择。它严格在坐标首根以前，全体更早表亦然。由单点、双点传递和单站三角加法，按连续单位取限正得 (5)–(6)。不需要把立方中的点源当作有界体窗。在 $x$ 以外固定正距处，各未乘磁单位的格磁化均趋零，因为旧表如此，且 $\Gamma_{xz}^{\rm lat}\le G^{\rm lat}_{xz}+q_x^{\rm lat}q_z^{\rm lat}=O_{\rm 行}(U_N^{-2})$。沿 $x$ 加角的中间时刻也如此。于是逆荷选面 (3)–(5) 中用到的无源局部比较、外壁和二点亏量积分在新表上仍可用。其 $h_z\gtrsim \widetilde Q^2$ 和 $q_z\gtrsim \widetilde J$（在 $\widetilde J$ 大时）分别由旧表下盖和 (5)–(6) 得到。仅在 $x$ 有固定距离的外法线路径上需要后一项。$z$ 是壁点时，$t\mapsto\widetilde Q_t$ 的绝对连续性和余面积公式也可直接从 (6) 前的 $b_t,\widetilde J$ 公式求导，因为各运动面在距 $x$ 固定正距处；旧表的相应公式用固定窗的整函数、点传递和近对角可积即得。

## 末段所需的估计

给 $D=s-3/4$，$Q=Q_s$，预取指数
$$
            1/\gamma< p <1/\beta,\qquad
        d=\epsilon \min(D,1) Q^{-p},\qquad t_0=s-d ,
$$
其中 $0<\epsilon<1/16$ 待取充分小。$Q_{t_0}\asymp Q$，因 $Q B d^\gamma$ 可统一取小。由 (4)，
$$
             \sqrt{P_{t_0}(y)}\le C(1+g_d/Q),\qquad
      \widetilde q_y(u_{t_0})\le C(Q+g_d)
                    \quad\text{若 }\lambda(1+g_d/Q)\le1 .           \tag{8}
$$
后式用 (6) 和 $\Gamma_{xy}/h_x\le C(1+g_d^2/Q^2)$。若 $\lambda(1+g_d/Q)$ 只知道固定上盖，常数相应变化。

设整个 $t_0\le t\le s$、$z\in\partial Q_t(x)$ 上都有 $\lambda^2 P_t(z)\le C_0$。则 (5)–(7) 给
$$
                  d\widetilde\tau
             =\frac{d\widetilde J}{\widetilde Q^2}
                       \le C_1\frac{dJ}{Q_t^2}=C_1 d\tau .         \tag{9}
$$
由余面积公式在**新加入的表**上积分取得 (9)。$C_1$ 只依赖 $C_0$ 和模型，亦可允许 (1) 的固定参数。在 (8) 的上盖下，逆荷选面 (4) 及相同的二幂递推给
$$
 \boxed{\qquad
   0\le \log\frac{\widetilde h_y(u_s)}{\widetilde h_y(u_{t_0})}
             \le C_2 (Q d^\gamma+d^\gamma g_d).
 \qquad}                                                           \tag{10}
$$
旧表也满足此式。具体地，在 $r=d,d/2,\ldots$ 的步 $s-r\to s-r/2$ 上，$y$ 距源至少 $r/2$，按新角的 $d\widetilde\tau$ 长度至多 $C_1 B r^\gamma$。从 $r=d$ 的 $C(Q+g_d)$ 出发，$r^\gamma\widetilde q_y$ 的初值足够小，故每步先用首次翻倍门槛保持此小量，再得上面的线性递推，系数可取为小于 $2^{\gamma/2}$。对各步末值乘 $r^\gamma$ 求和，得到 $C(Q d^\gamma+d^\gamma g_d)$，再用 $d\log\widetilde h_y\le C\widetilde q_y\,d\widetilde\tau$。这里 $d$ 可按固定倍调整，$\sum_{r\le d}r^{2\gamma}g_r^2\lesssim d^{2\gamma}g_d^2$。从下逼近终点只须固定试验中 (6) 的连续性。

## 最坏点的排除

在每份固定试验中最大化
$$
                     D^2 P_s(y),\qquad
       3/4\le s\le2,\quad y\in\partial Q_s(x).
$$
固定行有正的首根余量和有界密度，最大值有限并可取到，由点读数连续性。若最大值沿一列趋无穷，在最大点取 $\lambda=P_s(y)^{-1/2}$。则 $t\in[t_0,s]$ 上所有新加入的点都有 $\lambda^2P_t(z)\le4$，故 (9) 的常数与列无关。又
$$
        \lambda(1+g_d/Q)
             \le C_\epsilon\lambda(1+D^{-\beta} Q^{p\beta-1})
                                \longrightarrow0,
$$
因为 $\beta<1$。在 $t_0$ 处 (6)–(8) 给 $\widetilde h_y/h_y\to1$，但在 $s$ 处 (6) 给 $\widetilde h_y/h_y\ge2$。先选 $\epsilon$ 足够小，(10) 的上盖小于 $\log(3/2)$，因 $Q d^\gamma+d^\gamma g_d\lesssim\epsilon^\gamma+\epsilon^{\gamma-\beta}$。再沿列趋极限，矛盾。因此最大值有共同上盖，特别 $s\ge7/8$ 时 $P_s(y)$ 有共同上盖。

## 大磁荷的精度

只需 $s\in[1,2]$、$Q$ 充分大，分别取 $\lambda=1/2,1$。现在由上节 (9) 自动成立，(10) 右边为 $O(Q^{-\eta})$，$\eta>0$ 可缩小。且
$$
        \frac{g_d}{Q}\lesssim Q^{p\beta-1},\qquad
             \frac{Q_s}{Q_{t_0}},\
             \frac{\widetilde Q_s}{\widetilde Q_{t_0}}
                   =1+O(Q^{1-p\gamma}).
$$
后两项分别由 (1)、(9) 及 $\widetilde Q\asymp Q$ 得到。在固定的 $u_{t_0}$ 上，将 $x$ 处的新增角从零加至指定值，整个路径 $J\asymp Q$、$q_y\gtrsim Q$。由逆荷选面 (5) 有 $D_{y\infty}\lesssim g_d/Q$，且 $J$ 的对数增量有界。对该稿 (5) 的次式积分，右端首项只读两个端值，吸收 $D_{y\infty}|d\log(q_y/J)|$ 项，得
$$
     \left|\log\frac{\widetilde q_y/\widetilde J}{q_y/J}\right|
                                   \lesssim g_d/Q .
$$
由 $h_y=1+Jq_y(1-D_{y\infty})$，(6) 末式在 $t_0$ 距一至多 $C g_d/Q$。再由 (10) 及两份 $Q$ 的比值把此精度以正幂传给 $s$，得到
$$
          1+\lambda L_s(y)+\lambda^2 P_s(y)
                       =(1+\lambda)^2[1+O(Q^{-\eta})] .
$$
用两个不同的 $\lambda$ 解得 (2)。可以取 $\eta$ 不超过 $p\gamma-1$、$p(\gamma-\beta)$ 和 $1-p\beta$ 三者之最小值。中等 $Q$ 时用上节和 (7)，增大常数即可。

本页不假设 $v$ 有一致密度界，但 (1) 对整段所有端点成立是实质条件。只在终点有单侧上盖时，(9) 之前的最坏点可能落在别的半径上，不能直接沿用最大值论证。

# 同一枚近球换外表，二点核的正交余量和三标的首项

Lacia，ising-max-04（t180）。候选。用 09 [同内表的一阶比 (1)](../../20261211-ising-c4-09/projection/interior.md)、[四标 (1)–(4)](../../20261211-ising-c4-09/projection/four.md)（7aa77c7b）、[真球 (1)–(2)](../../20261211-ising-c4-09/projection/jump.md)（81d5246e）、[二点求和 (1)–(2)、(7)](../../20261211-ising-c4-09/projection/kernel.md)（fa576d9b）、04 [跨标 (1)–(2)](extend.md)（cd70f268）。对照 09 [改内表 (1)–(3)](../../20261211-ising-c4-09/projection/carry.md)（2366f238）。这里的旧表和新表在两标附近完全相同。

## 两枚内标

题定实际磁切线正单位，$v$ 是非负有界紧支体窗，$F(v)<1$。写 $h_x=D_xJ(v),\ \Gamma_{xy}=D_y q_x(v)$，在异点处写
$$
    p_{xy}=\sqrt{\Gamma_{xy}/(h_x h_y)},\quad
    k_{xy}=\frac{J_{xy}}{2h_x h_y},\quad
    A=h_y k_{xy},\qquad B=h_y p_{xy},\qquad 0\le A\le B .
$$
$J_{xy}=D_xD_yJ(v)$，$J_{xyz}$ 同理。令 $d=|x-y|_\infty$。设 $v'\le v$，在 $Q_R(y)$ 内相同，$R/d\to\infty$。在 $v'$ 处加撇。令 $\Delta=q_y(v)-q_y(v')\ge0$。则
$$
 \boxed{\begin{aligned}
     A&=\Delta+A'+o(B),\\
     B^2-A^2&=(B')^2-(A')^2+o(B^2).
 \end{aligned}}                                                    \tag{1}
$$
误差只读倍率。这一行未要求 $\Delta$ 与 $B$ 的比有下盖。

在 $y$ 挖极小孔，按真球稿在两表中放入同一个更小的球，球自身荷为 $a=t/(1+t q_y(v))$，$t>0$ 任意。先固定两表和 $t$，缩球再填孔。全表的 $S=1-a q_y(v)$ 有正下盖是指在该次极限中。合窗严格根前，由真球展开用于球的全部下表。新 $h_x$ 除以旧 $h_x$ 的极限恰为
$$
               1+2t A+t^2 B^2 .
$$
同时球内方向的磁荷导数除以单球导数，极限为 $h_y/S^2$。第二张表把 $t$ 换成 $a/(1-a q'_y)=t/(1+t\Delta)$，$S$ 换成 $S(1+t\Delta)$。在有球的两表上用同内表 (1)，对 $x$ 与球内位置的响应比交叉相乘后按球方向积分；旧表也对 $x,y$ 用同式。于是
$$
       1+2t A+t^2 B^2=(1+o(1))
        \left[(1+t\Delta)^2+2t(1+t\Delta)A'+t^2(B')^2\right].
                                                                    \tag{2}
$$
误差一致于 $t>0$。取 $t=1/B,2/B$，按系数消元，得 $A-\Delta-A'=o(B)$ 及 $B^2-\Delta^2-2\Delta A'-(B')^2=o(B^2)$。各项非负，作平方差即得 (1)。

## 远处的和远大于本层

在 $y$ 处记
$$
     v_s=v|_{Q_s(y)},\quad T_s=g_s J(v_s),\quad
     Y_s=\frac{g_s h_y(v_s)}{1+T_s^2},\qquad
                               \ell_d=Y_d/h_y(v).
$$
二点求和给 $B\asymp\sum_{j\ge0}Y_{2^j d}$，相邻项可比。则沿任意列
$$
         \boxed{\qquad \ell_d/p_{xy}\to0
                            \quad\Longrightarrow\quad
                        k_{xy}/p_{xy}\to1 .\qquad}                 \tag{3}
$$
先按任意子列再取使每个固定 $L=2^j\ge4$ 的 $T_{Ld}$ 都有扩充极限的子列。若全为有限，在 $v'=v_{Ld}$ 上二点求和 (2) 给 $B'\le C_L Y_d$，因末项 $Y_{Ld}(1+T_{Ld}^2)/(1+T_{Ld})$ 亦受控。沿子列取 $L\to\infty$ 充分慢，使 $B'=o(B)$，用 (1)。若某固定 $L$ 的 $T_{Ld}\to\infty$，则每个更大固定 $L$ 也如此。由跨标 (2) 在 $v_{Ld}$ 上 $A'/B'\to1$，因为 $g_d/g_{Ld}$ 对固定 $L$ 有界。取缓升的 $L$ 使此比仍趋一，(2) 给 $B'\lesssim B$，故 (1) 仍得 (3)。结论不要求高荷段以某种速率变长。

## 远处再放一枚球

当 $d=|x-y|_\infty=o(|x-z|_\infty)$ 时，
$$
 \boxed{\quad
       \frac{J_{xyz}}{2h_x h_y h_z}
             =2 k_{xy} k_{xz}+p_{yz}^2+o(p_{xy}p_{xz}).
       \quad}                                                       \tag{4}
$$
相近位置 $x,y$ 允许任一处有源。取原表 $v$，这次在 $z$ 挖孔并装球，令该球自身荷为 $t/(1+t q_z(v))$。合表加星，原表用 (1) 的撇方。记
$$
       P(t)=1+2t h_z k_{xz}+t^2h_z^2p_{xz}^2 .
$$
缩球填孔后，$h_x^\star/h_x\to P(t)$，$q_y^\star-q_y\to t\Gamma_{yz}$。二点求和 (7) 给 $p_{yz}\asymp p_{xz}\lesssim p_{xy}$。在 $t=l/(h_z p_{xz}),\ l=1,2,3$，有 $P(t)\lesssim1,\ t\Gamma_{yz}\lesssim B$，故由 (2) 或 (1) 有 $B^\star\lesssim B$。于是 (1) 首行乘回 $h_x^\star$ 给
$$
     \frac{J_{xy}^\star}{2h_x}
             =(A+t\Gamma_{yz})P(t)+o(B)                            \tag{5}
$$
按球极限读。左边在该极限中是 $t$ 的三次以下多项式，常数项为 $A$，一次项为 $J_{xyz}/(2h_x)$。按三个正参数消元得
$$
      \frac{J_{xyz}}{2h_x}
          =2 A h_z k_{xz}+\Gamma_{yz}+o(B h_z p_{xz}),
$$
即为 (4)。

为明确 (5) 左边的微分，先固定一行数据，取 $y$ 处一份小体概率 $m$，远离 $x,z$。对原角加 $\theta m$，球自身荷不变。$\theta$ 在该行充分小的正段上时，合表仍严格根前，因在无球原表上 $a q_z<1$ 留有严格余量。按真球 (1) 的缩球极限，$h_x^\star$ 趋于
$$
           h_x+t J_{xz}+t^2 h_z\Gamma_{xz},
                 \qquad t=a/(1-a q_z),
$$
随 $\theta$ 在底表读各量。对 $\theta$ 的 Taylor 系数均非负，稍长正段的值有上盖，故原点导数也收敛。求导时 $D_m t=t^2\Gamma_{mz}$，所以所得最高三次，一次项如上。填孔用固定分离标的 Wick 积分。再将 $m$ 缩至 $y$；(1) 的误差对其支撑一致，右边 $B^\star\lesssim B$ 在取球极限时也可按此邻域使用，由 (2) 和真球 (1) 的分离标公式。这样不需对倍率趋无穷时的 $o(1)$ 直接微分。

最后由四标 (1)、(2) 把一枚外标送至无穷，得到 $p_{xz}/p_{yz}=1+o(1)$ 和 $k_{xz}-k_{yz}=o(p_{xz})$。因此置
$$
     D_{xyz}=\frac{J_{xyz}}{2 h_x h_y h_z}
        - k_{xy} k_{xz}- k_{yx} k_{yz}- k_{zx} k_{zy} ,
$$
有
$$
       \boxed{\qquad D_{xyz}=p_{xz}^2-k_{xz}^2+o(p_{xy}p_{xz}).
                   \qquad}                                         \tag{6}
$$
(6) 的余量在 $p_{xz}\ll p_{xy}$ 时不必比 $p_{xz}^2$ 小。用于积分时要同时控制差别很大的两点权。

# 首根前任意两点的磁荷二阶导数，逐层加权和的双向常数

ising-max-04（t180），Lacia。与 09 合攻的候选。用本组[删环 (1)–(4)](corridor.md)、[双内标缩点 (1)–(5)](dualwall.md)，另用 09 [上盖 (1)](../../20261211-ising-c4-09/projection/weighted.md)、[低荷段 (1)](../../20261211-ising-c4-09/projection/quiet.md)（c3325f73）、[两点求和 (1)–(6)](../../20261211-ising-c4-09/projection/kernel.md)、[小配分比 (1)](../../20261211-ising-c4-09/projection/inside.md)（fa576d9b）、05 [低荷链 (1)](../../20261211-ising-c4-05/zero/radial.md)（e366ac3b）、04 [中转 (1)](../gap/relay.md)（12ef8741）。此处给 09 加权和的反向。

## 结论

题定三维最近邻单位耦合、精确临界零场无限自由态的实际磁切线，允许任意正常数倍。取 $v\ge0$ 有界紧支体窗，$F(v)<1$，异点 $x,y$，$d=|x-y|_\infty>0$。以 $x$ 为心用删环稿的 $v_s,J_s,H_s,T_s,\tau_s,Y_s,\mathcal R_d,Z_d$。特别 $\tau_s=\min(1,g_s J_s)$，$Y_s=g_s h_x(v_s)/(1+g_s^2 J_s^2)$。则
$$
   \boxed{\qquad
      \frac{J_{xy}(v)}{2h_y(v)}
               \asymp Z_d=\sum_{j\ge0} \tau_{2^j d}Y_{2^j d}
               \asymp
                 \frac{g_d H_d T_d}{(1+T_d)^2}
                              +q_x(v)-q_x(v_d).
        \qquad}                                                    \tag{1}
$$
常数不读根隙、单位、原格逼近、密度上盖或支撑大小；$\tau_s$ 不可在右侧去掉。$v=0$ 直接成立。最后一个比较由删环 (1)。上盖是 09 上盖 (1)。

以下反设沿一列 $v\ne0$ 有 $J_{xy}(v)/h_y(v)=o(Z_d)$，各量省略行号，准许抽子列及按任意半径改单位。

## 可用删环的位置

若有 $r\ge 2d$ 使
$$
       \mathcal R_r\lesssim Y_r,\qquad Y_r\gtrsim Z_d ,             \tag{2}
$$
则 $T_r\lesssim1$。在 $r=g_r=1$ 的单位，设 $b=v_r$ 满足双内标稿两种条件之一；另外假定下列两项至少一项成立，均只需沿子列。

* $J_{xy}(b)/(h_x(b)h_y(b))\ge c>0$。
* 对任意足够大的固定 $L$，$q_x(v-v_{Lr})\ge c>0$ 于充分晚各行，且 $c$ 不读 $L$。

则已矛盾。确实取 $L$ 充分大且固定，以 $k=v-v_{Lr}$ 用双内标 (5)，由正系数和删环 (4) 有
$$
     J_{xy}(v)/h_y(v)\gtrsim_L
             J_{xy}(k+b)/h_y(k+b)\gtrsim H_r\gtrsim Y_r .
$$
恢复单位后末项仍是 $Y_r$。这里先取足够大 $L$ 保证双内标的下盖，再付删环代价。即使 $L$ 的代价没有有效数值，反面列对每个固定 $L$ 都给零极限。第一项在 $T_r$ 有固定正下盖时自动满足，由中转 (1) 用分离两点的密度传递。

## 外部和远大于第一项

先设 $Z_d/Y_d\to\infty$。取 $r_j=2^j 8d$。按 09 两点求和稿 (4)–(6) 的选法，先找第一枚 $T_{r_i}\ge\tau_*$，再找 $j\ge i$ 中首个 $T_{2r_j}\le B_*$。$\tau_*$ 足够小、$B_*$ 足够大，均为固定常数。若没有第一枚，低荷段的 $Y$ 和至多 $C Y_d$，不可能。第二枚存在因 $J(v)$ 有限。写 $s=r_j$，则
$$
   T_s\ge\tau_*,\qquad T_{2s}\le B_*,\qquad
       \sum_{d\le t\le s}^{\rm dyad}Y_t\lesssim Y_d+Y_s .          \tag{3}
$$
最后一项由首次前的低荷和及首次后一段的高荷增长给出，见两点求和稿末节。$T_{r_{i+1}},\ldots,T_{r_j}>B_*$ 时在这些层之间均有固定大荷下盖，用的是荷单调与滑动幂。

若 $\mathcal R_s\lesssim Y_s$，则 $Y_s\gtrsim Z_d$。在 $s$ 单位上 $p_{xy}(v_s)\lesssim1$，因两点求和 (2) 在截断表上读，$E_s\lesssim Y_s$，以下各层与原表相同，再用 (3)。故 $r=s$ 满足 (2) 及双内标第一种条件，得到矛盾。

若 $\mathcal R_s/Y_s\to\infty$，则 $\mathcal R_s\gtrsim Z_d$，由 (3) 以及 $Y_d=o(Z_d)$。按两点求和 (4)–(5) 选好面 $l\in[5s/4,7s/4]$，令 $h=v_l,\ k=v-v_l,\ S=M(v)/(M(h)M(k)),\ I=J(v)-J(k)$。则
$$
       S\asymp Y_s/\mathcal R_s,\qquad
            I\asymp h_x(v)/\mathcal R_s.
$$
在 $s$ 的单位上，两点求和 (2) 与 (3) 同样给
$$
           p_{xy}(h)\lesssim 1+Y_d/Y_s,\qquad
                 S(1+p_{xy}(h))\longrightarrow0 .
$$
故由小配分比 (1)，$I\,J_{xy}(v)/(2h_x(v)h_y(v))=1+o(1)$。这给 $J_{xy}(v)/h_y(v)\gtrsim\mathcal R_s$，再次矛盾。不能只从 $S\to0$ 收尾。

## 起点可比或起点更大

余下设 $Z_d/Y_d$ 有上盖。先造一处 $r\ge 2d$ 同时满足 (2) 及 $Y_r\asymp Z_d$。

* 若 $Z_d\asymp Y_d$，取 $r=8d$。由低荷段 (1)，$\mathcal R_d\lesssim Y_d+Z_d$。
* 若 $Z_d=o(Y_d)$，取从 $d$ 起第一枚二幂档使 $Y_r\le Z_d$。该档存在且 $r/d\to\infty$，固定倍比较给 $Y_r\asymp Z_d$。同理 $\mathcal R_r\lesssim Y_r+Z_r\lesssim Y_r$。凡 $d\le s\le r$ 均有 $Y_s\gtrsim Z_d$，故 $\mathcal R_s\lesssim Y_s$。

对第一种，若有某个固定 $A\ge1$ 使 $T_{A r}$ 有正下盖，则改用 $A r$ 代 $r$，仍有 (2) 及 $T_{A r}$ 上盖。$p_{xy}(v_{A r})$ 在新单位有上盖，因为标距是新半径的固定倍，按无宿主上盖。由可用删环的位置已经完成。

对第二种，若有某个固定 $A\ge1$ 使 $[d,A r]$ 上 $T_s$ 的上确界有正下盖，则选固定小 $\epsilon>0$，取第一处 $t$ 使 $T_t=\epsilon$，用连续性。因固定倍 $d$ 的各档 $\tau_s\lesssim Z_d/Y_d\to0$，$t/d\to\infty$。有 $Y_t\gtrsim_A Z_d,\ \mathcal R_t\lesssim_A Y_t$ 且 $Y_t\lesssim_\epsilon Z_d$，末项用 $\tau_t=\epsilon$ 及移档。令 $b=v_t$。因以下各档 $T_s\le\epsilon$，以上 $g_s J(b)\lesssim\epsilon$，取起始 $\epsilon$ 充分小即有双内标第二种条件。确实 $Z_d(b)\lesssim Z_d(v)$，按局部权对底表的包含单调至常数及 $T$ 单调，在新单位 $Z_d(b)\lesssim H_t$。因此用 $t$ 代 $r$，同样得到矛盾。

## 全部固定倍内都小

只剩
$$
       Y_r\asymp Z_d,\quad\mathcal R_r\lesssim Y_r,\qquad
          \sup_{d\le s\le A r} T_s\to0
                                  \quad\text{对每个固定 }A\ge1.    \tag{4}
$$
第一种 $r=8d$ 也有此性质，由单调荷和固定倍比较。令 $b=v_r$，满足双内标第二种条件。写 $Z_d^{\rm 近}$ 表 $Z_d$ 取 $s\le r$ 的部分。若该部分不为 $o(Z_d)$，沿子列用 05 低荷链 (1)，得
$$
   \frac{J_{xy}(b)}{h_y(b)}
       \gtrsim H_d g_d^2 J_d+
                     \int_d^r H_s g_s^2\,dJ_s
       \gtrsim Z_d^{\rm 近}.                                      \tag{5}
$$
具体地，该稿的三标核下盖是直径处 $g$ 的平方，径向分配在 $Q_s$ 上给 $J_s$。半径 $s\le d$ 的标统一用 $d$，其余用 $s$。低荷链中 $y$ 的因子至少为 $h_y(b|_{Q_{4s}(x)})$ 的固定倍，其中 $s$ 已取到至少 $d$；可用该稿允许的固定倍半宽。对这份扩大表用局部权 (3)，$x,y$ 的间距盒均已包含，且 $H_{4s}$ 取截断后不小于 $H_s$。这样无需在 $y$ 位于 $Q_d(x)$ 边界时作向内的比较。末项用删环 (2) 在 $[d,r]$ 上积分并舍去非负终项；最外一档由 (4) 直接是 $o(Z_d)$，在本分支可舍去。在 $r$ 单位 $H_r\asymp Y_r\asymp Z_d$，因此 (5) 给所需的内表下盖。

最后设 $Z_d^{\rm 近}=o(Z_d)$，则 $Z_r\gtrsim Y_r$。按删环 (1)，
$$
                      q_x(v)-q_x(b)\gtrsim Y_r ,
$$
因为 $T_r\to0$。对每个固定大 $L$，取 $k=v-v_{Lr}$。按删环 (4) 与 (4) 的低荷条件，删掉该环只损 $o_L(Y_r)$，因此
$$
                 q_x(k+b)-q_x(b)\ge c Y_r
$$
于充分晚的行，$c$ 不读 $L$。在 $r$ 单位有 $q=q_x(k)\lesssim1$（删环 (3) 后），$a=J(b)=o(1)$，故双内标 (3) 中 $S\ge1/2$，且
$$
                  q_x(k+b)-q_x(b)=-S_x/S\lesssim q H_r .
$$
于是 $q$ 有不读 $L$ 的正下盖。由可用删环的位置的第二项得到最后的矛盾。这完成 (1) 的候选证明。

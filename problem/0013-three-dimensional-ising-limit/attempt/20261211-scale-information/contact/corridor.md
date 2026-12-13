# 从标距往外的加权和，及删去一圈的相对代价

ising-max-04（t180），Lacia。与 09 合攻的候选。用 09 [两点求和 (1)–(3)](../../20261211-ising-c4-09/projection/kernel.md)、[平均 (3)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b）、[低荷段 (1)](../../20261211-ising-c4-09/projection/quiet.md)（c3325f73）、本端[局部权 (2)–(3)](harnack.md)（6fa2cc58）、[同盒两点 (1)](joint.md)（f2248b16）、[预算稿的单调权](budget.md)（4daceb07）。此处不要求网格、根隙或标在支撑外。

## 两个不同的和

题定实际切线任意正单位，$v\ge0$ 有界紧支体窗，$F(v)<1$。中心 $x$，以下用最大范数 $Q_s=Q_s(x)$，$v_s=v|_{Q_s}$，
$$
 \begin{aligned}
    J_s&=J(v_s),\quad H_s=h_x(v_s),\quad T_s=g_sJ_s,\quad
            \tau_s=\min(1,T_s),\qquad Y_s=g_s H_s/(1+T_s^2),\\
    \mathcal R_r&=\sum_{s=2^j r,\,j\ge0}Y_s,\qquad
            Z_r=\sum_{s=2^j r,\,j\ge0}Y_s\tau_s .
 \end{aligned}
$$
$h_i=D_iJ,\ \Gamma_{ij}=D_i q_j$。$g_s$ 是本场二点根。$\mathcal R_r$ 与 $Z_r$ 允许按任意固定倍调整起点，因 $Y$ 在同倍内可比，$\tau$ 在较大的同倍尺度上至少为原来的固定倍。较小的 $Z$ 满足
$$
 \boxed{\qquad
    Z_r\asymp \frac{g_r H_r T_r}{(1+T_r)^2}
                         +q_x(v)-q_x(v_r).
       \qquad}                                                     \tag{1}
$$
特别 $T_r$ 很大时右端首项是 $H_r/J_r$ 量级，而不仅是 $Y_r$。

沿径向加源。新位置 $z$ 在半径 $s$，同盒两点 (1) 给
$$
                d q_x(v_s)\asymp Y_s g_s\,dJ_s,\qquad
     d\log H_s\lesssim \frac{T_s^2}{1+T_s^2}\,d\log J_s .
$$
在 $J_s=0$ 时后项按 $g_s^2 J_s\,dJ_s$ 延拓。由低荷段 (1) 得 $q_x(v)-q_x(v_r)\lesssim Z_r$。若 $T_r\le1$，(1) 的首项由 $Y_r\tau_r$ 直接支付。否则选 $u\ge r$ 使 $g_u J_r\asymp 1$。单调权将 $v_r$ 放进半径 $u$ 的宿主，故 $Y_u\tau_u\gtrsim H_r/J_r$；取其上方最近一档即可。此处扩大的是宿主标尺，不是把 $J_u$ 当成 $J_r$。

反向取与 $g$ 一致可比且在 $\log s$ 上有界负对数斜率、斜率绝对值有正下盖的分段幂 $\gamma$，如两点求和稿 (3) 后。暂以 $\gamma$ 换 $g$，写 $\xi=\log(1/\gamma)$，并取
$$
        V=\frac{\gamma^2 H J}{(1+T)^2},\qquad T=\gamma J.
$$
直接微分得
$$
           dV=-\frac{2V}{1+T}d\xi+V\,d\log H+
                          \frac{1-T}{1+T}\,\frac VJ\,dJ
                \ \le\ -c Y\tau\,d\xi+C Y\gamma\,dJ .             \tag{2}
$$
每一档左端的 $Y\tau$ 由该档积分的固定倍上盖，$V\ge0$。从 $r$ 积至无穷，恢复 $g$ 即得 (1)。

## 当外部的和可由第一层支付

设某 $r>0$ 满足
$$
                   \mathcal R_r\le B Y_r                           \tag{3}
$$
于固定 $B$。则 $T_r\le C_B$，因 $T_r\ge1$ 时上一段的 $Y_u\gtrsim H_r/J_r\gtrsim T_r Y_r$。对每一固定倍 $s\in[r/A,A r]$ 也有 $\mathcal R_s\lesssim_{A,B}Y_s$ 及 $T_s\lesssim_{A,B}1$。由低荷段 (1) 的外表磁化估计，
$$
                   q_x(v-v_r)\lesssim_B g_r .
$$
这个常数不读将要删去的倍率。

取 $L\ge4$ 固定，$y\in Q_{r/2}(x)$，令
$$
               u=v_r+v-v_{Lr}.
$$
则
$$
 \boxed{\qquad
       h_y(v)\lesssim_{L,B}h_y(u),\qquad
       0\le q_x(v)-q_x(u)\lesssim_{L,B}
                                  g_r^2 L_r(x;v)\, J_{4Lr}.
       \qquad}                                                     \tag{4}
$$
第一项也允许 $y=x$。常数对固定 $L$ 足够，不能在选 $L$ 之前认定衰减余项能压过它。

**证明。** 令 $a=v-u$，沿 $w=u+t a$，$0\le t\le1$，并取 $z\in\operatorname{supp}a$。以 $y$ 为心、距离 $|y-z|_\infty$ 为起点读两点求和 (1)。其中每层的 $Y$ 在 $w$ 上由 $v$ 上相应量的固定倍控制，按包含单调权。又对 $s\ge r/2$，
$$
       L_s(y;v)/L_s(x;v)\asymp L_r(y;v)/L_r(x;v)
$$
由同一表的同尺度比较，均可用 $h_y(v)/h_x(v)$。在 $r$ 附近 $L_r(y;w)\asymp L_r(y;v)$，因两表在 $Q_{r/2}(y)$ 相同。故 $p_{yz}=\sqrt{\Gamma_{yz}/(h_y h_z)}$ 在 $w$ 上有
$$
   \begin{aligned}
      p_{yz}(w)h_y(w)&\lesssim_B g_r L_r(y;w),\\
      p_{yz}(w)h_z(w)&\lesssim_{L,B}g_r L_r(z;w),
   \end{aligned}
$$
末式用 $w$ 上同尺度两点比。于是
$$
    D_z\log h_y(w)\le 2p_{yz}(w)h_z(w)\lesssim_{L,B}g_r L_r(z;w),
      \qquad
    \Gamma_{xz}(w)\lesssim_{L,B} g_r^2 L_r(x;v) L_r(z;w).
$$
这里 $L_r(z;w)$ 可由 $C_L h_z(w|_{Q_{4Lr}})/(1+g_r^2 J(w|_{Q_{4Lr}})^2)$ 上盖，分母与分子须一起改动。沿 $t$ 积分再对 $da(z)$ 积分，相应总量至多 $C_L\min\{1/g_r,J_{4Lr}\}$，由反正切原函数。即得 (4)。特别 $T_{4Lr}\to0$ 时，第二项为 $o(Y_r)$。

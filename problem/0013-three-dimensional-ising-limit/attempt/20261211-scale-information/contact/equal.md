# 真极值网格两场的局部权在每点每个半径双向可比

ising-max-04（t180），Lacia。与 09 合攻的候选。用 09 [任意删量的可加方向 (1)、(3)–(6)](../../20261211-ising-c4-09/projection/delete.md)（ab175b3d）、[原格法向 (1)](../../20261211-ising-c4-09/projection/grid.md)（ce6d9a5b），本端[全部磁荷 (1)](host.md)、[跨场 (1)–(6)](crossing.md)（899dec65）、[同盒两点 (1)](joint.md)（f2248b16）及[局部权 (1)–(3)](harnack.md)（6fa2cc58）。删量稿须用允许整格常值方向的一行。以下不以同窗三次严格差、第二根余量或最低半径的选择为前提。

## 结论

沿用全部磁荷稿的真格极值列。题定实际切线对 $Z,W$，$g=g_W\asymp g_Z$ 全尺度一致。$w,z=w/\rho$ 分别为同一有限立方网格首根比真极值窗的两种归一，$F_W(w)=F_Z(z)=1,\ \rho\to1$。每个逐行共同伸缩重取极限对的全体窗首根比上确界至少为一。$f_W=w,\ f_Z=z$，网宽 $l$，边长 $H$ 的宿主外延零。

对 $U=Z,W$ 记
$$
      L^U_r(x)=
         \frac{h_x^U(f_U|_{Q_r(x)})}{1+g_U(r)^2 J_U(f_U|_{Q_r(x)})^2},
           \quad \alpha^U_x=D_xF_U(f_U),\quad
         p_U=\lim_{t\uparrow1}(1-t)J_U(t f_U) .
$$
含全源时 $L_r^U(x)=\alpha^U_x/(g_U(r)^2p_U)$。充分晚各行均有
$$
       \boxed{\quad
             L^Z_r(x)\asymp L^W_r(x)\qquad
                          (x\in\mathbb R^3,\ 0<r<\infty),
             \qquad p_Z\asymp p_W,\quad
                       \alpha^Z_x\asymp\alpha^W_x .
              \quad}                                               \tag{1}
$$
首项包括空格和宿主外部，不要求 $x$ 有任何原质量。后两项都在恰根单位上读。单边 $L^W\lesssim L^Z$ 在有源格是原格法向 (1)。下面解决相反方向。

## 在磁荷未大幅增加处

先取 $x$ 在有源格内部。写 $Q_s=Q_s(x)$，$J_U(s)=J_U(f_U|_{Q_s})$，
$$
                   j(s)=J_W(s)+J_Z(s),\qquad c_s(x)=L_s^Z(x)/L_s^W(x).
$$
$j(s)>0$，可取无穷。两侧同一半径同时取无穷，因为支撑相同，真子表在根前。取 $A>100 L$ 固定，$L$ 为全部磁荷 (1) 的扩大常数，$K>1$ 固定，稍后再加大。若 $s\ge 8l$ 且
$$
             j(A s)\le K j(s/A)<\infty ,
$$
则
$$
                   c_s(x)\lesssim_{A,K}1.                         \tag{2}
$$
令 $P$ 为格心在 $Q_{4s}$ 内的格并，$I$ 为格心在 $Q_s$ 内的格并。$u=f_W|_P,\ v=f_Z|_P$。由全部磁荷 (1)，两侧在 $I,P$ 内的四份磁荷都与 $j(s)$ 同阶，因 $Q_{s/2}\subset I$，而 $L s/A<s/2$。故 $\mathcal D_Z=1+g_s^2J_Z(v)^2$ 与 $\mathcal D_W=1+g_s^2J_W(u)^2$ 可比。

对 $y\in I$，$h_y^Z(v)/\mathcal D_Z\asymp L_s^Z(y)$，$W$ 亦同，因 $P$ 在以 $y$ 为心的两个固定倍盒之间。若 $y$ 在有源格，则
$$
             L_s^Z(y)/L_s^W(y)\asymp c_s(x).                       \tag{3}
$$
这一步与跨场 (6) 的证明相同。用局部权 (3) 在全表上将单场的两点比换成 $\alpha_y/\alpha_x$，再用原格法向 (1) 对两场比较；这里不需要两侧真空支撑碰每一格。

用 09 删量 (1) 对 $u$ 和 $b=w|_I$，可选同一宿主上的整格方向 $0\le a\le b$ 使 $F_W(u+a)\le1$ 且
$$
                 D_a J_W(u)\gtrsim J_W(u)-J_W(u-b)
                                  \ge J_W(b)\gtrsim j(s).
$$
最后用正系数。格上序得 $F_Z(v+a/\rho)\le1$ 且 $a/\rho\le v$。删量 (1) 的易向（或负向分式）给 $D_{a/\rho}J_Z(v)\le 2J_Z(v)\lesssim j(s)$。而 (3) 及两份 $\mathcal D$ 可比给
$$
                 D_{a/\rho}J_Z(v)\gtrsim c_s(x)\, D_a J_W(u).
$$
合并得 (2)。整格方向不能任意换成一张逐点方向后直接用格上序。

## 连续大幅增加的区间

取 $s_i=8l A^i$，$i\ge0$，$j_i=j(s_i),\ g_i=g(s_i),\ b_i=g_i j_i$。原格法向稿的格内估计及固定倍比较给 $c_{s_0}(x)\asymp1$，所有 $s\le s_0$ 亦然。各侧 $L$ 在相邻两档的比有固定两面界。若 $j_i=\infty$，从这档起两侧都含全源，$c_{s_k}/c_{s_i}\asymp1$ 对所有 $k\ge i$ 直接由根上式。因此只需在有限 $j_i$ 的档间证明。

定 $n\ge1$ 且 $j_n<\infty$。取 $m$ 为 $1,\ldots,n-1$ 中最后满足 $j_{m+1}\le K j_{m-1}$ 的一档；空时取零。由 (2)，$c_{s_m}(x)\lesssim1$。在 $m\le i\le n-2$ 均有 $j_{i+2}>K j_i$。选 $K$ 足够大，使
$$
       b_{i+2}\ge 8 b_i,\qquad b_{i+1}\ge c_A b_i\quad(m\le i\le n-2),
       \qquad
       c_A b_{i-1}\le T_i^U:=g_U(s_i)J_U(s_i)\le C b_i
                                      \quad(m<i\le n).
                                                                    \tag{4}
$$
按滑动幂及荷单调，邻档下盖亦适用于最后一步。末行用全部磁荷 (1)，将另一场在 $s_{i-1}$ 的荷纳入本场在 $s_i$ 的荷。由 (4)，到 $b$ 首次超过固定大 $B$ 以前，各档 $b_i^2$ 的和有统一上盖，故两侧 $L_{s_i}^U(x)$ 各自只变化固定倍。具体地，在相邻档沿径向用同盒两点 (1)，
$$
          0\le d\log h_x^U((f_U)_s)
               \le C\frac{T^2}{1+T^2}\,d\log J_U(s),
                      \qquad T=g_U(s)J_U(s),
$$
在 $[s_{i-1},s_i]$ 上积分至多 $C_A b_i^2$。两端的 $1+T^2$ 也有固定上盖。若 $b_m>B$，则该段为空。

从首次超过 $B$ 起舍去至多两个相邻步，只付固定倍。在余下各段 $[s_i,s_{i+1}]$ 中，两侧的 $T$ 均至少为高荷公式的门槛，因 (4) 和同倍内 $g_U(s)\gtrsim_A g_U(s_i)$，只须事先选 $B$ 足够大。并有 $\sum_i (T_i^U)^{-1/3}\lesssim1$，按两步增长分别求和。此时同盒两点的精确系数给
$$
           \left|d\log
              \frac{h_x^U((f_U)_s)}{J_U(s)^2}\right|
                               \le C T^{-1/3}\,d\log J_U(s).
$$
每段积分至多 $C_A(T_i^U)^{-1/3}$，因为可下盖 $T$ 为 $c_A g_U(s_i) J_U(s)$，直接对 $J_U(s)$ 积分，即使该段末值远大于初值也成立。所以这整个高荷区间内，$g_U(s)^2 L_s^U(x)$ 各自只变化固定倍。两场的 $g_U$ 在两端可比，遂有 $c_{s_n}(x)\lesssim c_{s_m}(x)$。这样对任意 $n$ 都有共同上盖。第一处达到无穷时从前一档用固定倍比较，若首档已经无穷则直接用首档。连续半径仍由固定倍比较得到。

## 空格和外部

在有源格内部已经有 (1) 首项，反向对 $r\le C H$ 用 09 原格法向 (1)，对更大半径则从已经包含全源的一档传递。设 $y$ 不在有源格的闭包内，取 $d$ 为至其距离，取有源格内部 $x$ 满足 $d\le |x-y|_\infty<2d$。$L_d^U(y)=1$，故在 $r\le 2d$ 已有结论。在 $r\ge2d$，同尺度局部比给
$$
      \frac{L_r^U(y)}{L_r^U(x)}
                 \asymp\frac{\alpha_y^U}{\alpha_x^U}
                 \asymp\frac{L_{2d}^U(y)}{L_{2d}^U(x)} .
$$
对两场相除，右边及 $x$ 处已知双向界，传到 $y$。边界点用连续性，或在固定 $r$ 上取内部点逼近。最后在有源格一点把 $r$ 放到包含全表，原格法向的两面界与 $L_r$ 两面界给 $p_Z\asymp p_W$。任意点再取充分大的 $r$，即得其余法向的两面界。

# 贴近首根时有一处截顶磁荷的有限退步至少为平方根量级

ising-max-04（t180），Lacia。候选。接[一阶响应比 (1)–(6)](square.md)、[相对退步 (1)](expense.md)及[最大导数 (1)–(3)](maximum.md)（后两篇 22cbbbed）。从无跨场前提的长方体版本到真极值格上可直接选立方的版本。对 09 的低荷加权输入见 c3325f73。

## 固定的一处位形

设 $v$ 为题定模型实际切线正单位上的非负有界紧支体表，$1-\delta=F(v)\le1$，$0<t\le1/4$，$\delta\le1/4$。则有轴平行长方体 $P$，令 $u=v|_P$，使
$$
    \boxed{\qquad
       b(e^{-t}u)\gtrsim(\delta+t)^{-1/2},\qquad
       \frac{J(u)-J(e^{-t}u)}{J(u)}
                                  \gtrsim\frac{t}{\sqrt{\delta+t}} .
       \qquad}                                                     \tag{1}
$$
恰根时后一比值读一。确实将一阶响应比 (1) 用在 $e^{-t}v$，有一枚 $P$ 使首项成立；然后从 $-t$ 到零积分 $\log J(e^a u)$，其导数为非减的 $b(e^a u)$。最后 $t/\sqrt{\delta+t}\le1$。由单腿正分式，所选的 $P$ 还满足 $1-F(u)\lesssim\sqrt{\delta+t}$。这里两种读数在同一个位置，但该位置可以依赖 $t$。

## 只看达到固定门槛的立方

再取相对退步的全部前提，包括低荷总和，$0\le v\le f$，$f$ 是所用场在真极值格上的恰根输入，允许任意下表。充分晚各行、$\delta+t$ 小于适当的固定常数时，有边长 $s$ 的立方 $Q$ 满足
$$
 \boxed{\begin{aligned}
         g_s J(e^{-t}v_Q)&\ge\tau,\\
         g_s E_Q(e^{-t}v_Q;0)&\gtrsim(\delta+t)^{-1/2},\\
       \arctan(g_s J(v_Q))-\arctan(g_s J(e^{-t}v_Q))
                                &\gtrsim t/\sqrt{\delta+t}.
 \end{aligned}}                                                    \tag{2}
$$
先以 (1) 下盖 $\mathcal B(e^{-t}v)$，再用最大导数 (1) 上盖它并舍掉常数一，即有前两行。由超模性 $E_Q(e^{-a}v_Q;0)$ 在 $a$ 增大时非增，积分给末行，因为 $W$ 与反正切导数可比。尤其 $\delta\le t$ 时右侧至少为 $c\sqrt t$。这里的 $\tau$ 及常数可以同时固定，不读各行和 $t$。

若 $v$ 支于边长 $r$ 的立方，$g_r J(v)\le A$，则可以要求 $s\le C_A r$。事实上 $1/g_s\le J(v_Q)/\tau\le A/(\tau g_r)$，用滑动幂即可。此时还可以把 (2) 同时传给 $f_Q$，用 $v_Q\le f_Q$ 及超模性；上盖条件只需在 $v$ 上成立。没有上盖时，(2) 中的 $Q$ 可能远大于实际宿主。

## 原格差

真格大侧原窗 $w$ 用在小侧场 $Z$，$v=w\le z$，$\delta=1-\rho$。若 $\delta>0$，取 $t=\delta$，上式给同一盒
$$
           g_s E_Q(e^{-\delta}w_Q;0)\gtrsim\delta^{-1/2},
        \qquad
           \arctan(g_s J_Z(z_Q))-\arctan(g_s J_Z(w_Q))
                                            \gtrsim\sqrt\delta .   \tag{3}
$$
末式从 $z_Q$ 到 $w_Q$ 的对数长度至少为 $\delta$，该段读数不小于上一段。这里只用了 $F_Z(w)=\rho$，没有把 $F_W(w)=1$ 误作 $F_Z(w)=1$。在任意满足 $g_r J_Z(w|_P)\lesssim1$ 且 $1-F_Z(w|_P)\le C\delta$ 的边长 $r$ 长方体 $P$ 上，也可先用 $v=w|_P$，再由包含将结论推给 $w,z$，保留 $s\lesssim_C r$（也读取原先磁荷上盖）。此时若 $P$ 在[最低半径 (1)–(3)](earliest.md)的几何内，不可把其对 $r$ 尺度的上盖直接改为对 $s$ 尺度相同。

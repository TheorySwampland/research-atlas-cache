# 在低荷段可以同时控制内荷、外点和两份贴壁费用

Lacia，ising-max-09。候选。接[两点求和 (1)、(3)](kernel.md)、[平均 (3)](average.md)（fa576d9b）、04 [共同外标 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）和[同盒两点 (1)](../../20261211-scale-information/contact/joint.md)（f2248b16）。

## 从两点距离起

取题定切线一份严格根前表 $v$，点 $x,y$，$d=|x-y|_\infty>0$，$s$ 表 $2^j d,\ j\ge0$。记
$$
  v_s=v|_{Q_s(x)},\quad H_s=h_x(v_s),\quad J_s=J(v_s),
  \quad T_s=g_s J_s,\quad \tau_s=\min(1,T_s),\quad
  Y_s=g_s L_s(x;v)=g_s H_s/(1+T_s^2).
$$
同一记号也用于连续半径。置
$$
       Z_d=\sum_{s\ge d}^{\rm dyad} Y_s\tau_s,\qquad
       \mathcal R_d=\sum_{s\ge d}^{\rm dyad}Y_s .
$$
这页的 $Z_d$ 为单场数值。对任一 $r\ge d$ 有
$$
 \boxed{\qquad
   \mathcal R_d\lesssim Y_d+Z_d,\qquad
   \int_d^\infty Y_s g_s\,dJ_s\lesssim Z_d,\qquad
   q_x(v-v_r)\lesssim \frac{Z_d}{L_r(x;v)} .
 \qquad}                                                          \tag{1}
$$
各值在 $v=0$ 时按定义读。

首项沿用两点求和稿的低荷段求和。对连续若干二幂档 $T_s<a$，$a$ 固定充分小，$Y$ 和由首项支付。若该段不从 $d$ 开始，上一档的 $Y\tau$ 即可支付，因 $Y$ 同倍可比。其余各项直接由 $Z_d$ 控制。

## 径向积分的额外一份小量

用两点求和 (3) 以后的 $\gamma$、$\xi=\log(1/\gamma)$ 和 $E=\gamma H/(1+\gamma J)$，此段暂时以 $\gamma$ 代 $g$。在 $T\ge K$ 时 $dE\ge cY\gamma\,dJ-C Y\,d\xi$，且 $dE\ge-CY\,d\xi$。在其余半径对 $Y\gamma\,dJ$ 直接估计。在 $[s,2s]$ 中 $T<K$ 的部分，
$$
              \int_{\{T<K\}} Y\gamma\,dJ
                     \lesssim Y_{2s}\min\{K,T_{2s}\}.
$$
用单调 $J$ 与同倍数比较。高荷部分的 $Y\,d\xi$ 和终点费用还须按高荷档支付。开集 $\{s>d:T_s>K\}$ 可能有任意多极短的分量，下面把同一档内的分量合并计费。

按二幂档选出所有其中出现过 $T>K$ 的档。在每个连续块上对原 $dE$ 积分，保留 $T\ge K$ 时第一项，$T<K$ 时只减去 $C Y\,d\xi+C Y\gamma\,dJ$。整块的 $Y\,d\xi$ 积分受该块各档右端 $Y_{2s}\tau_{2s}$ 之和控制，因为 $T$ 在该档一处大于 $K$，单调荷给右端 $\tau_{2s}\gtrsim1$。$T<K$ 的部分已有上述估计。块首 $E$ 非负可舍，块尾恰是下一未选档的左端，故 $T\le K$ 且 $E\lesssim_K Y$，由本块最后一项支付。无无限块，因 $v$ 有限总荷。未选各档用 $T\le K$ 的积分界即可。由此得 (1) 次项，恢复 $g$ 只需可比性。

## 去掉内表后的点磁化

设 $k=v-v_r$。对 $s\ge r$ 有
$$
              L_s(x;k)\lesssim L_s(x;v)/L_r(x;v).                \tag{2}
$$
$s\le4r$ 时由 $L_r(x;k)=1$ 即得。否则在 $Q_{r/2}(x)$ 内取距 $x$ 至少 $r/4$ 且 $L_r(z;v)\le C$ 的一点 $z$，用平均 (3) 的体积矩证明。对 $u=k,v$ 各有
$$
             \frac{L_s(x;u)}{L_s(z;u)}
                      \asymp\frac{L_r(x;u)}{L_r(z;u)} .
$$
在 $Q_{3s}(x)$ 的同一张表上分别按两种半径读 04 共同外标即可。再用 $L_r(z;k)\asymp1$ 及 $L_s(z;k)\lesssim L_s(z;v)$，给 (2)。

沿 $k_s$ 逐层添加，$q_x$ 的增量为 $\Gamma_{xy}(k_s)$ 按新增位置积分。04 同盒两点 (1) 给其至多 $C g_s^2 L_s(x;k)\, dJ(k_s)$。由正系数，$dJ(k_s)\le dJ_s$。结合 (2) 及 (1) 次项即得末项。

## 两点和远大于加权和时

若 $Z_d=0$ 则 $v=0$。否则给定充分大的固定 $A$，当 $\mathcal R_d/Z_d$ 充分大时，可取 $r\ge 100d$ 使
$$
  \boxed{\qquad
    Y_r\asymp A Z_d,\qquad
    \sup_{d\le s\le 8r}T_s\lesssim A^{-1},\qquad
    q_x(v-v_r)\lesssim g_r/A .
     \qquad}                                                       \tag{3}
$$
确实取从 $d$ 起第一个 $Y_r\le A Z_d$ 的档，存在因 $Y_s\to0$。由 (1) 首项及 $Y$ 同倍数可比，$r/d$ 可要求超过任意预定门槛，且以前各档及再向后四档 $Y_s\gtrsim A Z_d$。于是其中 $\tau_s\lesssim A^{-1}$，任意中间半径的 $T$ 由右端点控制。末项由 (1) 第三项。

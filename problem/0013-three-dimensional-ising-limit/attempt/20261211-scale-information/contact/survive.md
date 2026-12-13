# 退步后点标响应仍有固定比例的全部位置，可以同时反向加回固定比例

Lacia，ising-max-04（t180）。候选。接[任意点检测 (5)–(6)](detect.md)（d3bebe0f）的分带方法、[增量 (1)–(2)](load.md)（f2c24132）、[方向算子 (1)](operator.md)（899dec65）及 09 [对数损失 (1)](../../20261211-ising-c4-09/projection/path.md)（ab175b3d）、[单调权 (5)](../../20261211-ising-c4-09/arbor/product.md)（35993015）、[外标 (1)](../../20261211-ising-c4-09/projection/outward.md)（a4314b34）。这里的比例不必趋一。

## 同时加量

任一题定实际切线及正单位，$F(v)<1$，$0\le a\le v$ 非负有界紧支体表，任意点 $o$。记 $u=v-a$，$H_i(y)=D_iJ(y)$。取 $0<\eta\le1$，在位置上设
$$
   E_H=\{i:H_i(u)\ge\eta H_i(v)\},\qquad
   E_o=\{i:\Gamma_{oi}(u)\ge\eta\Gamma_{oi}(v)\}.
$$
则
$$
    \boxed{\quad
      R_v(a|_{E_H})^{-1}+R_v(a|_{E_o})^{-1}
                   \le C\,\frac{1+\log(1/\eta)}{\eta}.
       \quad}                                                      \tag{1}
$$
空方向的项为零。把 $o$ 换成支撑在固定小盒中的任一非零正体标 $b$，若待保留位置与该盒距离至少其直径的固定正倍，亦成立，常数另读该倍数。对给定位置子集即可，不要求整个 $a$ 避开 $b$。下证先只按点标读。

## 先用远标

取 $c=a|_{E_H}$，$w=v-c\ge u$。对 $w\le y\le v$，各档
$$
   A_s(x;y,c)=g_s\int_{Q_s(x)}L_s(i;y)\,dc(i)
       \asymp g_s\sup_{Q_s(x)}\frac1{H_i(y)}
                              \int_{Q_s(x)} H_i(y)\,dc(i)
                       \gtrsim\eta A_s(x;v,c)
$$
由局部增量 (1) 和 $H_i(y)\ge\eta H_i(v)$ 在 $c$ 上成立。沿 $y$ 从 $w$ 至 $v$，由 09 对数损失 (1) 后的角导数，$2s$ 的反正切增量至少 $c_0\eta A_s(x;v,c)$。故对 $c$ 几乎每个 $x$，
$$
     \eta\sum_s \tau_s(x;v)A_s(x;v,c)
         \lesssim \log\frac{H_x(v)}{H_x(w)}
         \le\log(1/\eta).
$$
由局部增量 (1)，这给 $k_{ij}(v)$ 在 $L^2(H(v)\,dc)$ 上的行和上盖。再用方向算子 (1) 及 $F(c)\le1$ 得 (1) 首项。

## 点标同带的总量

为任意根前表 $y$ 及 $0\le c\le v$ 定义
$$
     B_r(y)=\sum_{s\ge r}\ell_s(o;y),\qquad
          P_r(y)=H_o(y)B_r(y)\asymp\sum_{s\ge r}g_s L_s(o;y).
$$
半径在同一二幂列，$A_r=Q_r(o)\setminus Q_{r/2}(o)$。最后一式来自局部增量 (1) 使用的同尺度比，故 $P_r(u)\lesssim P_r(v)$。记
$$
      E_l(y)=\bigcup_{2^l\le P_r(y)<2^{l+1}} A_r,\qquad
      W_l(y;c)=2^{-l}\int_{E_l(y)}\Gamma_{oi}(y)\,dc(i).
$$
在一条带上 $p_{oi}(y)\asymp B_r(y)$，所以
$$
      W_l(y;c)\asymp 2^l H_o(y)^{-1}
                                \int_{E_l(y)} H_i(y)\,dc(i).
$$
有对每张表统一的
$$
 \boxed{\quad
    \sup_l W_l(y;c)\lesssim R_y(c)^{-1}
       \lesssim F(c)+\sup_r R_y(c|_{A_r})^{-1}+\sup_l W_l(y;c).
      \quad}                                                       \tag{2}
$$
右侧正是任意点检测证明中的分块上盖，相邻环用次可加和带宽，余项用 $p$ 上盖及带间几何级数。左侧可直接在整带用[方向容量 (1)](capacity.md)（f2c24132）的两种量。为明确起见，用该稿 (1) 的 $K_2$ 或局部增量 (2) 得
$\ell_r\int_{A_r}H_i\,dc\lesssim R_y(c)^{-1}$。带上 $\ell_r\ge\delta B_r$ 的环至多 $2/\delta$ 枚。余下的环上 $K_r=\sum_{s\ge r}\tau_s\ell_s\gtrsim B_r$，由 09 低荷 (1) 取固定小 $\delta$。其中任意两点的 $k_{ij}$ 至少为 $c_1 2^l/H_o(y)$，以较大半径为起始在加权和中向外移固定倍。方向算子对这一整份的常数测试即给左侧。

## 点标保留区

令 $c=a|_{E_o}$。由 $P_r(u)\lesssim P_r(v)$，任一旧带 $E_l(v)$ 在 $u$ 上落入 $j\le l+C$ 各带。故
$$
    W_l(v;c)
       \le\eta^{-1}\!\!\sum_{j\le l+C}2^{j-l}W_j(u;c)
                   \lesssim\eta^{-1},
$$
因为 $R_u(c)\ge1$。这一步使用的是 $H_o B_r$，仅用 $B_r$ 未知会否在退步后增长。

每一环固定分成小片 $Q$，片径小于到点标距离的充分小固定倍。$c_Q=c|_Q$，有 $v-c_Q\ge u$。09 同外表 (1) 对 $i\in Q$ 给
$$
       \frac{H_i(v-c_Q)}{H_i(v)}
           \ge \frac12\,\frac{\Gamma_{oi}(v-c_Q)}{\Gamma_{oi}(v)}
           \ge\eta/2
                     \quad(c_Q\text{ 几乎处处}).
$$
远标结论用于 $c_Q$ 本身，再用次可加，给每一环在 (2) 右侧所需的上盖。得 (1) 次项。

最后若参考为体标，记 $\gamma_i=\Gamma_{bi}(u)/\Gamma_{bi}(v)$。若 $\gamma_i\ge\eta$ 的待保留集有量，取其中一点 $i_0$，再在 $b$ 上选 $o$ 使 $\Gamma_{o i_0}(u)/\Gamma_{o i_0}(v)\ge\eta/2$。对 $u,v$ 分别用[共同外标 (3)](harnack.md)（6fa2cc58），位置 $i$ 在待保留集时，$\Gamma_{oi}/\Gamma_{bi}$ 与在 $i_0$ 处的同一比只差固定倍。于是该整集都满足点标比至少 $c\eta^2$，再精确一点，在参照点可按 $\Gamma_{\cdot i_0}(v)$ 加权取点使该比至少 $\gamma_{i_0}/2$，故整个集合的点标比至少 $c\eta$。取 (1) 即给声称的同阶上盖。

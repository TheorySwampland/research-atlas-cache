# 一阶临界响应扣除后，短距磁对趋向真实能量均值

取[宽热标 (1)–(5)](wide.md)的 $F,T$。仍先在格上，$a/R=\rho\ll1$。记 $E_*$ 为整个齐次真实参数 $(\kappa,s)$ 下的期望，零场可取正相。$E_0$ 为临界零场，$\operatorname{Cov}_0$ 同理。中心取原点，$e$ 从原点出发，定义
$$
          \mathcal B_R(H)=
            \frac{\lambda_R^2}{3R^3}
                   \sum_{|i(f)|_\infty\le R}
                                  \operatorname{Cov}_0(H,A_f)
$$
对 $H=F$ 或 $T$。其中 $\mathcal B_R(T)=c_R$，临界三方向等价。则有某个 $\eta>0$，
$$
 \boxed{\quad
    \left|\lambda_R E_*(F-T)
          -\kappa\big(\mathcal B_R(F)-\mathcal B_R(T)\big)\right|
                      \le C \rho^\eta .
                 \quad}
 \tag{1}
$$
对 $\kappa,s$ 的实紧集一致，含升温、降温、外场及零场。此页不需共形性或精确幂。目标是读出真实一阶热均值的**有限部分**，并非仅将两份趋零的二点误差除以相同小量。

## 先撤去一单位内部的磁场

从 $E_*$ 只在半宽 $R$ 的盒内撤场，用原态有限支撑指数倾斜。对 $\lambda_R E(F-T)$ 影响至多 $C\rho^\eta$。为证，沿此段积分 $\operatorname{Cov}(F-T,\sigma_x)$。距中心 $r\gg a$ 时，按[宽标 (1)](wide.md)在尺度 $c r$ 投影，亦投影磁标，代价至多
$$
                         C(a/r)^\zeta p_r g_r .
$$
在 $C a$ 内，$F$ 一项至多 $C g_u^2 g_a/\ell$，$u$ 为活动点至两磁点最近距离，$T$ 一项用 $C p_u g_u$，此时 $u$ 取到热键的距离。两量都从一格起计。近部求和至多 $C a^3 p_a g_a$。乘 $\lambda_R u_R/R^3$，用 $3-\beta-d>0$，近部及远部二幂求和均有严格正幂，可先缩小 $\zeta$。

## 无场盒里热键与宽标的协方差差值

以下 $\mu$ 为半宽 $R$ 内无场的任一有界温度窗模型，外部仍可有场。$C a\le hR\le c R$。则
$$
   \frac1{R^3p_R^2}
       \sum_{|i(f)|_\infty\le hR}
        \big|\operatorname{Cov}_\mu(F,A_f)
                         -\operatorname{Cov}_0(F,A_f)\big|
                        \le C' h^\delta ,
                 \qquad\delta>0 .
 \tag{2}
$$
把盒内半宽 $R/2$ 的键插回临界，最后改成纯临界外图。后一步逐 $f$ 在 $r=|i(f)|_\infty\gg a$ 时按[双标 (2)](wide.md)至多 $C p_r p_R$，近部按该页 (3) 至多 $C(g_ag_u p_u/\ell)p_R/p_a$。相应均值误差的乘积至多 $C p_R^2$。合计给 $C h^{3-d}$。

插值的第三标记为 $A_g$，要估计 $\langle F;A_f;A_g\rangle$。分类说明如下，所有尺度取二幂。

* $r\gg a$，$f$ 距中心 $\asymp r$。$g$ 远到 $l\gg r$ 时，由 (2) 型双标投影及第三标上盖，三阶至多 $C p_r p_l^2$。$g$ 接近 $f$ 到 $u\ll r$ 时，$f,g$ 近对先投影，付 $C p_u p_r^2$。$g$ 接近中心、距离为 $C a\ll u\ll r$ 时由宽标与键的双标投影，也付 $C p_u p_r^2$。所有三距离与 $r$ 可比时付 $C p_r^3$。若 $g$ 距中心至多大固定倍的 $a$，在半径 $c r$ 先对 $F,A_g$ 用[近端 (3)](wide.md)，再对 $A_f$ 用单标，求和 $g$ 得 $C a^3 p_a p_r^2$。故每枚这样的 $f$ 对 $g$ 积分并乘热剂量后，恰有[有限比热 (3)](excess.md)的上盖。
* $f$ 在 $C a$ 内。若 $g$ 远至 $l\gg a$，同样用近端 (3) 投影，合计所有近 $f$ 的费用为 $C a^3 p_a p_l^2$。$g$ 也在固定大倍的 $a$ 以内时，直接用[同尺度两键 (5)](wide.md)得 $C a^6 p_a^3$。合起来等于上一项在 $r=a$ 的整壳费用。各个固定倍的选择只须在所用两点投影前多留固定一层，未分开的有界倍数均入同尺度项。

乘热剂量后再乘 (2) 的系数，按[有限比热 (2)](excess.md)同样求和，即得 (2)，例如可取 $\delta=\min(3-d,6-3d)$。对 $T$ 亦有同式。即使盒外有任意场，在这里未改动的无场内盒里各次小盒投影及两次偶传递仍然成立。

## 回到均值

在已撤场模型中把半宽 $R$ 的内部温度改回临界，按起点分键。最后两标临界均值均零，在同一个临界大盒内由[热首项](../20261211-tangent-uniqueness/thermal/rank.md)向外投影，故 $\lambda_R E(F-T)$ 至多 $C\rho^{\zeta_0}$，允许任意外图。

沿这段从临界内盒回到实际温度的导数正是全盒的协方差和乘 $\kappa\lambda_R^2/(3R^3)$。对距中心小于 $hR$ 的键，由 (2) 可换为真实临界全格，两标合计误差 $C h^\delta$。余下各壳 $r\ge hR$ 上，实际插值态和临界全格分别对 $F-T$ 用[有场替换 (1)](wide.md)，对 $A_f$ 在其自身固定比例小盒投影。这一步不要求 $f$ 的盒中无场。两份余项相加至多
$$
                C\sum_{r\ge hR}^{R}
                  (a/r)^\zeta(r/R)^{3-2d}
                     \le C' \rho^\zeta h^{3-2d-\zeta}.
$$
取 $h=\rho^\theta$，$0<\theta<\zeta/(\zeta+2d-3)$，全部余项都有正幂，得 (1)。这里恰好保留了两个临界一次项之差。若先对每一标作无补偿的绝对值估计，近壳的 $3-2d$ 一般不足。

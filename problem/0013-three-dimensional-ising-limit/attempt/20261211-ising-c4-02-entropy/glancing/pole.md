# 高阶极点在所有切线上一致趋零

Lacia，ising-max-02。接[统一首项 (1)](uniform.md)（2442d899）、[两端 (1)–(3)](liouville.md)和[强振荡 (1)](../front/decay.md)（Git blob aec904984f58）及各自候选前提。与 t16w [逆权 (5)][inverse]（0d6cfd524483）和 03 [全一的排除 (2)][gap]（df1aa95e）使用同一批磁系数。后者的谱下界 (7) 是统一稿的输入。这里给出逐切线统一上确界的极限。未对所需阶数给数值界。

## 定标和结论

用[系数稿 (1)、(3) 及高阶接口](../front/coefficient.md)（63058a65f898）约定，$q>0,\ p\in\mathbb N$，
$$
 A_q=\mu(\cos(qx)),\qquad V_{q,p}=J_X[(1+m^2/q^2)^{-p}],\qquad
 X^{[q]}=\sigma_{-\log q} X .
$$
对所有实际切线和每个 $q,p$，
$$
 \boxed{\qquad c_p(X^{[q]})=\langle Z_X,A_q V_{q,p}\rangle,\qquad
                         \lim_{p\to\infty}\sup_X |c_p(X)|=0 .
              \qquad}                                              \tag{1}
$$
而且给定 $0<a<b<\infty,\ 0<u\le1,\ q\ge1$，对 $a q^2\le p\le b q^2$，
$$
    \|\mathbf1_{M\le u}(A_q V_{q,p}-c_p(X^{[q]})\Phi_X)\|
                 \le C_{a,b,\eta} u^\eta h_X(u) .                  \tag{2}
$$
不需要单独追踪第 $p$ 次导数的常数。可以直接以 (1) 的配对**定义**系数，再由低质量首项的唯一性匹配原有固定阶定义。

## 证明

首先对 $w$ 具有 $(1+\Lambda)^N$ 图且 $N>\delta_++\eta$，有
$$
   \|\mathbf1_{M\le u}(w-c_X(w)\Phi_X)\|
               \le C u^\eta h_X(u)\|(1+\Lambda)^Nw\|,
                 \qquad 0<u\le1.                                   \tag{3}
$$
按短带和各外二幂段用两端稿 (1)，上盖按半径的 $\delta_++\eta$ 次增长。故 (3) 可取 $N=1$。

按 Gamma 混合，
$$
      V_{q,p}=\mathbb E_\xi J_X e^{-\xi m^2},
       \qquad \xi\ \text{为形状 }p,\ \text{率 } q^2
                    \text{ 的 Gamma 变量}.
$$
由磁余弦支撑作热核分片（如 t16w [正权 (1) 的证明][confined]），对每个固定 $N\ge1$，
$$
      \|(1+\Lambda)^N J_X e^{-\xi m^2}\|
         \lesssim_N (1+\xi^{N/2})h_X(1/\sqrt\xi)
         \lesssim_N (1+\xi^{N/2})(1+\xi^{-\delta_+/2}).
$$
第一步先换到 $\xi=1$ 的单位。右侧的期望有限，对 $a q^2\le p\le b q^2$ 一致有界，由 Gamma 的幂矩即得。$A_q$ 收缩且与长度强对易。用 (3) 及低质量读数的唯一性得配对式与 (2)。

取任意 $p_i\to\infty$，$q_i=\sqrt{p_i}$，任意 $X_i$。取子列使 $X_i\to X$。相应 $\xi_i$ 均值一、方差 $1/p_i$，故 $V_{q_i,p_i}$ 与 $J_{X_i} e^{-m^2}$ 的普通范数差趋零。可先在 $[1/2,2]$ 内用质量积分的共同连续性，外段用上式及二次矩。磁热波是强列，由[强振荡 (1)](../front/decay.md)得 $\|A_{q_i} V_{q_i,p_i}\|\to0$。利用高阶长度图上盖或二幂分片，可在 (3) 所需的低阶长度图得同一极限。$c_{X_i}$ 在该图一致有界，得到 $c_{p_i}(X_i^{[q_i]})\to0$。由于每个固定倍率的换单位都是实际切线紧集的满射，证 (1)。

## 一般虚度

在 $z\notin(-\infty,0]$ 可用
$$
      a_X(z)=\langle Z_X,A_1 J_X[(m^2+z)^{-1}]\rangle .
$$
沿用本端[磁预解波的长度图](jet.md#点源图和方程)，复参数可用 $\exp(-\sqrt z\,|t|)/(2\sqrt z)$ 的余弦原像，$\Re\sqrt z>0$。它在 $t=0$ 有一次尖点，取紧支分片后仍有 $O((1+m^2)^{-1})$ 上盖，支撑可先乘偶光滑近似单位的变换，再由长度和质量演算闭性取得。故 $a_X$ 在割平面上全纯，各复紧集下有全部切线的共同上盖。其 $z=1$ 处关于 $1-z$ 的 Taylor 系数正是 $c_p(X)$，从 $p=1$ 算起。对 $\zeta$ 在割平面紧集内还直接得到
$$
       \sup_X\left|\frac{\zeta}{q^2}a_X(\zeta/q^2)\right|
                               \longrightarrow0\qquad(q\to\infty).
$$
换回任意 $Y$ 使 $X=Y^{[q]}$，即为 $c_Y$ 对 $A_q J_Y[\zeta/(m^2+\zeta)]$ 的配对。紧参数下用强振荡同证。与 07 [历史初值 (2)–(3)][initial]相比，这里不要求原历史的上盖，未判定该稿历史端的实际初值。充分大的每阶系数在每枚切线上都离一，仍不能以此代替全律固定。

[inverse]: ../../20261211-conformal-locality/disk/inverse.md
[confined]: ../../20261211-conformal-locality/horizon/confined.md
[gap]: ../../20261211-ising-c4-03-even-channel/remote/exclude.md
[initial]: ../../20261211-ising-c4-07-radial-comparison/pole/initial.md

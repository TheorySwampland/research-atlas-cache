# 将单层增长中未控制的部分局限到短半径区间

ising-max-04（t180），Lacia。候选。接[单终点 (1)–(3)](endpoint.md)，沿用 09 [单站扰动 (3)、(6)–(7)](../../20261211-ising-c4-09/projection/perturb.md)（2eb9c356）和[高荷中转 (1)](../../20261211-ising-c4-09/arbor/relay.md)（35993015）。采用同一单位下的 $\beta<3/4$，$g_r\le C r^{-\beta}$ 于 $0<r\le1$。本页不要求任何逆荷的连续模。

## 一档内的估计

沿半径 $1\le s\le2$ 增加 $u_s$，在任一闭区间 $I=[a,b]$ 设 $H\le Q_s\le2H$，$H$ 大。可取整档或任意小段。记
$$
  \delta=H^{-\epsilon},\qquad D=H^{-(1-\epsilon)/\beta},
       \qquad 0<\epsilon<1/8,\qquad \beta<\gamma<1.
$$
以 $d\tau=dJ/Q^2$ 定义以下**只看原表磁荷**的集合
$$
  E=\{s\in I:s-a\le D\}\ \cup\
     \left\{s\in I:
           \int_{I\cap\{|t-s|\le D\}} |t-s|^{-\beta}d\tau(t)
                                                  >\delta^2\right\}.
$$
令 $G=I\setminus E$，以[上篇 (1)](endpoint.md)的 $P,L,\sigma,\nu$ 计，定义
$$
              \mathcal R(A)=
            \int_{\{r_y\in A\}}\big(|P_{r_y}(y)-1|
                               +|L_{r_y}(y)-2|\big)\,d\nu(y).
$$
则
$$
 \boxed{\begin{aligned}
    &E\ \text{可用有限或可数区间 } I_j\subset I\text{ 覆盖},
            \quad |I_j|\le C D,\quad
                      \sum_j |I_j|^\gamma\le C H^{-1+2\epsilon},\\
    &H\mathcal R(G)\le C\delta\{1+H\sigma(E)\}.
 \end{aligned}}                                                     \tag{1}
$$
$H$ 的门槛、常数只依赖 $\epsilon,\gamma$ 和模型。特别 $I$ 上其余半径中的主项增长由集中区的**一份**额外费用 $H\sigma(E)$ 控制。这里 $H$ 是档位，不是正弦磁分子。

先证覆盖。首个区间 $D^\gamma\le H^{-1+\epsilon}$。对其它坏点取半径 $l=2^{-j}D$ 的同心区间。若每个 $j\ge0$ 都有
$\tau(I\cap[s-l,s+l])<c\delta^2 l^\gamma$，对二幂环求和后势至多 $C c\delta^2$，故可选一段使相反不等式成立。用不交子族的五倍放大覆盖，再与 $I$ 取交。由 $\tau(I)\le1/H$ 得首行。

对 $s\in G$，取上篇 $d=D$。$g_D/Q_s\le C\delta$，在 $0<r\le D$ 有 $Q_s+g_r\le C\delta^{-1}r^{-\beta}$。故 $I_\tau\le C\delta$，由 (3)
$$
  |P_s(y)-1|+|L_s(y)-2|
       \le C\delta+C\delta^{-1}\int_{[s-D,s]}(s-t)^{-\beta}
                                                    d\sigma(t).    \tag{2}
$$
还有
$$
          \sup_{t\in I}
            \int_{G\cap[t,t+D]} (s-t)^{-\beta}\,d\tau(s)
                                      \le\delta^2 .               \tag{3}
$$
确实 $t$ 未必在 $G$，但可把中心移到 $G\cap[t,t+D]$ 中最靠左的一点，或从右逼近其下确界。对剩余右段距离只会变小，$\tau$ 无原子。故先在 (2) 对 $\nu$ 积分再换序，得
$$
         \mathcal R(G)\le C\delta(\tau(I)+\sigma(I)).
$$
$\sigma(G)\le\tau(I)+\mathcal R(G)$，取 $H$ 大吸收即得 (1)。没有用 $\sigma$ 的先验总量上盖。

## 对数增长与归一变化

沿径向路径有
$$
             d\log(h_x/Q^2)
                          =(r_\cdot)_*\big[Q_{r_y}
                                      (L_{r_y}(y)-2)\,d\nu(y)\big].
$$
由 09 高荷中转 (1)，对任意 $A\subset I$，该有号测度的负部总量至多 $C H^{-\zeta}$，$\zeta>0$ 可减小。正部在 $E$ 上用 $L\le2\sqrt P$ 即得
$$
 \boxed{\quad
     \int_I |d\log(h_x/Q^2)|
        \le C\{\delta[1+H\sigma(E)]+ H^{-\zeta}
                                  + H\sqrt{\tau(E)\sigma(E)}\}.
 \quad}                                                           \tag{4}
$$
另有一个只用总量差的读法，
$$
 \boxed{\quad
       \int_I |d\log(h_x/Q^2)|
          \le C\{H^{-\zeta}+\delta+
                    H[\sigma(E)-\tau(E)]_+\}.
 \quad}                                                           \tag{5}
$$
因为 $L-2\le P-1$，且高荷下盖同时给 $P\ge1-C H^{-\zeta}$。故在 $E$ 上 $P-1$ 的正部积分至多 $\sigma(E)-\tau(E)+C H^{-1-\zeta}$。即使将 $E$ 换为任意较大的可测 $E'\subset I$，(1) 次行和 (4)–(5) 对应上盖仍成立。可在 (5) 最后一项取覆盖并集，不按区间数付常数。

因此若每个大档都能找到包含该 $E$ 的 $E'$，使 $\sigma(E')\le\tau(E')+C H^{-1-\rho}$，任一固定 $\rho>0$ 即够，则求和所有二幂档给所需的整层上盖。低档从[穿源 (1)](inside.md)得出。未证明所需的集中部分总量差。

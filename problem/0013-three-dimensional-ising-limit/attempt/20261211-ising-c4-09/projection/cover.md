# 在响应最低半径附近，小球被整项命中的质量一致趋零

Lacia，ising-max-09。候选。接[最低半径 (1)–(5)](trough.md)、[有限段 (1)–(3)](flow.md)（23f75239）、[有界面 (2)](rough.md)（855311ed）、04 [共同外标 (2)–(3)](../../20261211-scale-information/contact/harnack.md)（6fa2cc58）及[无宿主两标 (1)](../../20261211-scale-information/contact/extend.md)（cd70f268）。以下以最大范数为距离，不需两场。

## 任意删除

对任意有界紧支非负体窗 $f$，$F(f)=1$。取最低半径稿的中心和半径为 $o,1$，归一 $g_1=1$。给定 $A<\infty$，令 $0\le v\le f$ 满足 $J(v)\le A$，$F(v)<1$。则
$$
    \boxed{\quad
        \sup_{|x-o|\le A}
            \left[J(v)-J(v|_{Q_\epsilon(x)^c})\right]
                  \le \frac{C_A}{1+\log(1/\epsilon)}
                         \qquad(0<\epsilon\le1).
         \quad}                                                   \tag{1}
$$
这控制了整项中至少一处进入小球的质量。仅知小球单独的磁荷趋零由此变为可在任意有界底表上删去。

记 $f_s=f|_{Q_s(x)}$。用最低半径稿的 $H_s=h_x(f_s)$、$T_s=g_s J(f_s)$、$Y_s=g_s H_s/(1+T_s^2)$，根上按原稿延拓。对所有这些 $x$ 有
$$
              Y_s\gtrsim_A Y_1 \quad(s>0),\qquad
              J(f_{2R})\lesssim_A 1                              \tag{2}
$$
于某个固定小 $R=R(A)$。第二项是最低半径 (2)。第一项在 $s\ge1/2$ 是该稿 (2) 和同倍数比较，而任一中心的最低点均在 $1/2$ 以上。尤其 $Y_s\gtrsim_A Y_R$ 于全部 $s$。

只须估计
$$
       I(t)=J(f_R)-J(f_R-f_t),\qquad 0<t<R/8 .
$$
确实沿 $v|_{Q_t}$ 积分，在距 $Q_t$ 正距的 $Q_R^c$ 上增加外表，04 无宿主两标 (1) 给 $D_y\log h_z\le C g_R h_y$，$z\in Q_t,\ y\notin Q_R$。故删除损失至多局部损失的 $\exp(Cg_R A)$ 倍。局部损失由正系数至多 $I(t)$。下文常数可读 $A,R$。

## 有适中内荷的半径

固定 $0<a<B$。若 $s\le R/C_0$ 且 $T_s\ge a,\ T_{2s}\le B$，由有限段 (1) 选同一好面 $l\in[5s/4,7s/4]$。则
$$
 \boxed{\qquad
       I(s)\le I(l)\asymp
        \frac{H_R/g_s}{H_l}\,
            \frac{Y_s}{\displaystyle\sum_{s\le u\le R}^{\rm dyad}Y_u}
         \asymp
        \frac{Y_R}{\displaystyle\sum_{s\le u\le R}^{\rm dyad}Y_u} .
          \qquad}                                                 \tag{3}
$$
和在 $u=2^j s$ 取，$C_0$ 充分大。确实对 $k=f_R-f_l$ 使用有界面 (2)，以半宽 $s$ 为单位得 $g_s I(l)\asymp (H_R/H_l)\Delta_R/g_s$，$\Delta_R=q_x(f-f_l)-q_x(k)$。由有限段 (2) 得 $\Delta_R\asymp g_s Y_s/\sum Y_u$，因末端 $T_R$ 有上盖，最后一档可吸收末项。代入并用 $H_l\asymp Y_s/g_s$。这里 $I(l)$ 的磁单位为长度一处的单位，以 $s$ 为长度单位时原磁荷乘 $g_s$、原点磁化除以 $g_s$，而 $H$ 不变。常数可读固定 $a,B$。若 $R/C_0<s\le R/2$，只用 $I(s)\lesssim1\lesssim_{C_0}Y_R/Y_s$。

## 任意小球上方的半径

先给一个未使用外尾的界。$2t<R/4$，$T_{4t}\le B$ 时，
$$
                  I(t)\lesssim_B T_{4t}\,\frac{Y_R}{Y_{4t}}.       \tag{4}
$$
沿 $u=f_R-(1-\theta) f_t$ 加回内表。对 $z\in Q_t$ 和距中心 $2t$ 的一枚 $y$，由共同外标 (2)–(3) 得
$$
       \frac{h_z(u)}{h_z(u|_{Q_{4t}})}
                   \asymp \frac{h_y(u)}{h_y(u|_{Q_{4t}})}
                   \lesssim_B\frac{h_y(f_R)}{h_y(f_{4t})}
                   \asymp_B \frac{H_R}{H_{4t}} .
$$
两次用固定比例的局部盒，取到离截断边界有正距即可。中间不等式的分子用单调性，分母用无宿主两标 (1)，因 $y$ 与改动处有距离 $t$，$\log h_y$ 在内表上至多变化 $C g_t J(f_{4t})$。积分得 (4)。

取 $K$ 为最低半径 (1) 的充分大门槛，并使 $T_s<K$ 于 $R/4\le s\le R$。取 $\tau>0$ 充分小。考察 $4t\le u\le t^{3/4}$ 上的 $T_u$，只考虑充分小的 $t$。

* 若该段处处 $T_u\le\tau$，由 04 一阶势 (3) 证明的单层上盖，$H_{t^{3/4}}/H_{4t}\le C(t^{3/4}/(4t))^{C\tau^2}$。取 $C\tau^2<\alpha/2$，由滑动下幂得 $Y_{4t}/Y_{t^{3/4}}\gtrsim t^{-\alpha/8}$。用 (2)、(4) 即得严格幂上盖。
* 否则取其中 $u$ 有 $T_u>\tau$。从 $u$ 逐倍向上，取第一个 $s=2^j u$ 使 $T_{2s}\le B$。可取 $B$ 比 $K$ 大固定倍，使 $T_{2v}>B$ 时 $T\ge K$ 于 $[2v,4v]$，由荷单调和滑动幂。于是 $T_s\ge\tau$，且 $s<R/2$。若 $s\le\sqrt t$，(3) 的每项 $Y$ 都由 (2) 给出下盖，得所需对数估计。若 $s>\sqrt t$，则 $T\ge K$ 在 $[2u,s]$，故 $Y_s\gtrsim (s/(2u))^\xi Y_{2u}\gtrsim t^{-\xi/4} Y_R$。用 (3) 或其后固定倍版本得严格幂上盖。

$I(t)$ 随 $t$ 非减。两案共同证明 (1)。

# 整面线性响应的两次翻转

Lacia，`ising-trace`。沿用[面密度](density.md)与 05 的[真实壁振幅 (1)–(2)][wall]、[两段相乘 (7)–(9)][second]、[全记录影响 (1)][osc]（前三项取 `4c6016cd` 的同题版本）、[两站差 (3)][hess]、[真实底面矩 (3)–(4)][bal]（`fd6358a4`）及其候选前提。下文是对**所有锚点与高度的和**，区分逐图样和真实测度下的一、二次范数。选择 C 只出现在末节。

## 面内条件相互作用

$\xi$ 表零层，$\mu$ 为真面律。对平面位置 $i$ 记 $\partial_i$ 为正值减负值的半差。对 $i\ne j$，给定这两站外的完整图样，记四项条件概率为 $p_{ab}$，定义
$$
          J_{ij}(\xi)=\tfrac14\log
                  \frac{p_{++}p_{--}}{p_{+-}p_{-+}} .
$$
$J_{ij}$ 不读 $i,j$，严格正。令 $u_i=(i,1)$，$\Gamma_\xi$ 表给定底面后上半空间的协方差，$r=|i-j|_\infty\ge1$。写 $\alpha_i(d)$ 为 $u_i$ 到半宽 $c d$ 侧顶壁的真实磁化振幅，小尺度取至少一格。$c$ 可按几何取充分小的固定值，改变常数倍只付固定常数。有
$$
 \boxed{\begin{aligned}
   J_{ij}&\asymp \Gamma_\xi(\sigma_{u_i},\sigma_{u_j})
                   \asymp\alpha_i(r)\alpha_j(r),\\
   J_{ij}&\le C r^{-2p},\qquad
   E_\mu J_{ij}\asymp q_r/r^2,\qquad \|J_{ij}\|_{2,\mu}\asymp r^{-3}.
 \end{aligned}}                                                       \tag{1}
$$
$p>1$ 是[自由壁严格臂][arm]的幂，可减小。$q_r=g_r^2=E\sigma_0\sigma_{r e_1}$。事实上给上半空间第一层场 $\beta_c\xi$，把 $i,j$ 两项分别改为 $v,w$，有
$$
     J_{ij}=\beta_c\mathbf1_{\{|i-j|_1=1\}}
       +\frac12\int_{[-\beta_c,\beta_c]^2}
                  \Gamma_{v,w}(\sigma_{u_i},\sigma_{u_j})\,dv\,dw .   \tag{2}
$$
这是上下两份配分数的对数交叉比。先在有限图作差，再用[平面熵率 (2) 前](rate.md)的连续核或半空间唯一性。改变两处有界场使截断二点和所有所用振幅保持固定倍比较，见[05 两站差的两端改场][hess]。再用[贴壁 (2)][wall]。两根的振幅只读两枚互离方片，故一、二阶积的均值按[相对密度][mix]与边际积可比。[真实底面矩 (4)][bal]给 $E\alpha_i(r)\asymp g_r/r$、$E\alpha_i(r)^2\asymp r^{-3}$。这证明 (1)。

## 结论

令 $F_{x,t}=E[D(x,t)\mid\xi]$，$t\ge2$，$f=\sum_{t\ge2} t F_{0,t}$。有逐图样一致的绝对上盖
$$
 \boxed{\begin{aligned}
   \sum_{|x-i|_\infty+t\ge L} t\,|\partial_i F_{x,t}|
                      &\le C\sum_{d\gtrsim L} d\,\alpha_i(d)
                         \le C L^{1-p},\\
   \sum_{x,t} t\,|\partial_i\partial_j F_{x,t}|
                      &\le C r J_{ij} .
 \end{aligned}}                                                       \tag{3}
$$
第一行 $d$ 按二幂求和，$L\ge1$。令 $A_i=\sum_x\partial_i\tau_x f$，$A_{ij}=\partial_j A_i$，二者是连续函数。$A_i$ 在第一行的尾项，一次范数至多 $C g_L$，二次范数至多 $C L^{-1/2}$。第二行特别给
$$
   \sum_{|i-j|_\infty\ge L} E_\mu
          \sum_{x,t} t\,|\partial_i\partial_j F_{x,t}|
      \le C\sum_{d\gtrsim L}d q_d
      \le C L q_L \ \longrightarrow0,\qquad
                       \|A_{ij}\|_{2,\mu}\le C r^{-2}.              \tag{4}
$$
这里用了 $q_d/q_L\le C(L/d)^{2\alpha}$，$\alpha>1/2$，最后一个 $d$ 和也是二幂和。故整个一次绝对行和在实际面律下有限。**没有**得到上确界行和可和。以下证明 (3)。

## 一根与一枚标记

以距 $z=(x,t)$ 为 $c_0 t$ 的小壳预测代换 $D(z)$，所得 $U$ 上确界至多 $C t^{-3}$，且不读底面。$c_0$ 固定小，低高度可用原标记。此代换可在有任意底面时使用，因为壳内未改动。置 $d\asymp|x-i|_\infty+t$。在给定底面上，将 $u_i$ 处的场从 $-\beta_c$ 积到 $\beta_c$，一次差的被积项是
$\Gamma_h(\sigma_{u_i},U)/2$。

$u_i$ 及 $z$ 分别取半径为小常数乘 $d$ 的互离邻域，在半空间内截成盒。给定它们的外部，两个中心化读数独立。前者条件均值至多 $C\alpha_i(d)$。后者至多
$$
                      C t^{-3}(t/d)^p .
$$
$t\asymp d$ 时只用上确界，若 $t\ll d$，则标记放在宽 $O(t)$ 的贴底盒，与所给远壁的相对影响至多 $C(t/d)^p$，由[实背景赔率][mix]与[严格壁臂][arm]。可将小壳取得更小使各次替换有空隙。因而 $|\partial_i F_{x,t}|\le C\alpha_i(d)t^{-3}(t/d)^p$。固定 $d$ 档，乘 $t$ 后的空间、高度和用
$$
           C d^2\sum_{2\le t\le C d}t^{-2}(t/d)^p\le C' d .
                                                                    \tag{5}
$$
这给 (3) 第一行。所述平均尾式由 (1) 前的单根矩及 Minkowski 得。

## 两根与一枚标记

二次差对应 (2) 的同一场矩形，系数 $1/4$，被积项为
$$
           E_h[X_i X_j U^\circ],\qquad
    X_i=\sigma_{u_i}-E_h\sigma_{u_i},\qquad U^\circ=U-E_h U.
$$
以下 $\alpha$ 均可用当前场，最后换回原图样。按对称性只计 $z$ 更靠近 $i$ 的部分，$d$ 仍是上一节的尺度。分三种位置。

1. $d\asymp r$。三组标记分开，各自取小半径的邻域。外部给定后按前节三处一起代换，得
   $C\alpha_i(r)\alpha_j(r)t^{-3}(t/d)^p$。用 (5) 得所需上盖。
2. $d\ll r$。先把 $X_i,U^\circ$ 各自换成半径为小常数乘 $d$ 的条件均值，$X_j$ 换为半径为小常数乘 $r$ 的条件均值。它们的乘积期望不变。前两项乘积至多 $C\alpha_i(d)t^{-3}(t/d)^p$。末项中心化且上盖 $C\alpha_j(r)$。两组相距 $r$，对前两项合成的近端施用[全记录影响 (1)][osc]，再用[两段相乘 (7)–(9)][second]和[贴壁 (1)][wall]，
   $$
             \alpha_i(d) b_h(Cd,c' r)\le C\alpha_i(r).
   $$
   $b_h$ 为这两尺度的清洁点截断二点除以两份磁单位，以 $i$ 正上方为轴。故逐项仍有第一种位置的上盖。由 (5) 每档只付 $C d\alpha_i(r)\alpha_j(r)$，从小到大可和。
3. $d\gg r$。两根先分别用半径为小常数乘 $r$ 的邻域，$U^\circ$ 用半径为小常数乘 $d$ 的邻域。末项的条件均值仍中心化，前两项合在直径 $O(r)$ 的贴底盒中。此时用严格壁臂再给 $C(r/d)^p$。逐档求和需要
   $\sum_{d\gg r}d(r/d)^p\le C r$，恰在 $p>1$ 成立。

有界小尺度若不能分壳，可在相应一组用原读数和有限能，下一个分离尺度的比较保留。三种情形相加即得 (3)。特别对 $L\ge C r$，只留 $d\ge L$ 的二翻转上盖为 $C r J_{ij}(r/L)^{p-1}$。只计任一根的 $d\le l\ll r$ 部分则至多 $C l J_{ij}$。成对求导后，两个端部的比例都可单独取得小量。

## 可与真迹小量比较的有号部分

把 $F_{x,t}$ 换为[去平移差 (1)](potential.md)的 $\tfrac12 l_D\tau_x L_t$，$t$ 从二起，求和后 $A_i,A_{ij}$ **不变**。具体先固定外层高度 $s$，按[去平移差 (2)](potential.md)对 $x$ 求和。水平平移差在 $x$ 与内层高度 $s+1+2j$ 上的一次翻转绝对可和，由 (3) 第一行用于相同三次上盖的 $B_{i3}$，所以这部分为零。再加权求 $s$ 和，用 $W$ 和 $D$ 两侧的绝对收敛。不在 $s$ 求和后才对水平原函数作绝对值估计。$W$ 在高度 $t$ 时的壳上盖为 $a_t t^{-4}$，$a_t$ 一致有界，若原格真迹 $o(r^{-6})$ 则 $a_t\to0$，由[去平移差 (4) 后](potential.md)的同一论证。乘上在 (1) 展开后每一高度至多 $C t^2$ 的系数，(5) 中仍是同一份 $t^{-2}$ 权。

因此用 $W$ 重作 (3)，在 $r$ 可比或更大的 $d$ 档中，将 $t\le\delta d$ 计入 $C\delta^{p-1}$，其余付 $\sup_{t\ge\delta d}a_t$。两端高度整体从三起，$t$ 为三、四等有限例外可用裸标记。小 $d$ 部分另用刚给的 $C l J_{ij}$。先送 $r$ 再送各比例，即得
$$
 \boxed{\quad
   \text{原格真迹 }o(r^{-6})\quad\Longrightarrow\quad
       \sup_{|i-j|_\infty\ge L,\ \xi}
                 \frac{|A_{ij}(\xi)|}{r J_{ij}(\xi)}
                         \xrightarrow[L\to\infty]{}0 .
 \quad}                                                             \tag{6}
$$
上式分子是有号的平移总和，原 $D$ 读数逐项取绝对值没有这份推论。若采用 07 等选择候选，(6) 也给完整 C 的一个必要条件。反向推论见[矩形分解](rectangle.md)。尚未由 (3)–(4) 推出 (6) 的右端。

把 $D$ 换为水平剪切 $P_1-P_2$，(1)–(5) 全部成立，仍由[水平剪切对照](normal.md)有对数超额。特别地，每站总响应对单站翻转一致有界、二翻转在实际律下一次绝对可和，这两条合取仍不足以控制平面改权的二次压强。

[wall]: ../20261211-ising-c4-05/wall.md
[second]: ../20261211-ising-c4-05/second.md
[osc]: ../20261211-ising-c4-05/oscillation.md
[hess]: ../20261211-ising-c4-05/evolution/hessian.md
[bal]: ../20261211-ising-c4-05/evolution/balance.md
[arm]: ../20261211-conformal-locality/surface/arm.md
[mix]: ../20261211-tangent-uniqueness/box/posterior.md

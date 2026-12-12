# 单点首态的远环能量改进

沿用 07 [扇区 (1)–(8)][sector]、[磁单位远环 (1)–(6)][weight]、[位置恢复][mass]、[首态各阶矩 (1)][moment]及本端[仿射权 (4)–(7)][affine]的候选输入。本页改动的是 07 熵平滑中对 $E[Wq]$ 的估计。选一组小磁窗，每个窗都配一条通过原点的有号速度，所有速度的负侧最后一并支付。

## 结论

保留[磁单位远环][weight]的记号。$v$ 是单位半径的正取向单位首态，$w_y=1+|y|^2$，$B=D^* wD$，$Bv=\lambda v$，$G=Dv\ge0$。$J_R=\{R\le1+|y|<2R\}$，$R\ge1$ 为二幂。$g(R)$ 为磁二点平方根，$1/2<\alpha\le\beta<3/4$ 是滑动幂。则对任意 $a<1$，
$$
 \boxed{\qquad
      R^2\int_{J_R} G^2\,d\mu
                    +R^3\|\delta(\chi G)\|_2^2\le C_a g(R)^a .\qquad} \tag{1}
$$
$\chi$ 支在固定倍加宽的该环上，满足 $\|\chi\|_\infty+R\|\nabla\chi\|_\infty\le C$。常数对实际切线一致。于是按[该稿的换元][weight]，$h_r^x=g_X(r)v_{r,x}/\ell(X_{[r]})$ 的固定外部满足
$$
      \int_{|y-x|>b}(1+|y-x|^2)|D_y h_r^x|^2d\mu
                 +\|\delta(\chi D h_r^x)\|_2^2
             \le C_{b,\chi,\epsilon}\,r\,g_X(r)^{1+\epsilon}
                     \qquad(b>0,\ 0<r\le1),                        \tag{2}
$$
这里 $\chi$ 为支在 $|y-x|>b$ 的固定光滑紧支速度。取 $0<\epsilon<\beta^{-1}-1$ 时，右边在除以 $r$ 以前趋零，尚不足以给[一阶入口 (1)](factor.md)中的弱二次有界性。

## 递推输入

设 $0\le a<1$ 已有 $\mathcal I_S=S^2\int_{J_S} G^2d\mu\le C e_S$，$e_S=g(S)^a$。先核对[扇区稿][sector]的参数范围。该稿在开头约定 $a\le2/3$，但逐处估计在 $a\le1$ 仍有统一正余量。

* 在其 (4) 中 $e_R^{-1}\lesssim R^{a\beta}$ 仍是固定幂，故轻微重权只需缩小插值参数。
* 在 (5) 的双环求和中，内侧指数 $p+1/2-a\beta/2$ 仍严格正，外侧为 $p-1/2-\epsilon$。在 (8) 的交项中，内侧指数 $p-a\beta/2$ 仍严格正。这里 $p>1$ 为严格贴壁幂。
* $\omega_R$ 与 $R^2(1+|y/R|^2)$ 的上盖仍成立，因为 $e_R/e_S\le C$ 于 $S<R$。其余求和及分部均只用原假设和这些正余量。

因此该稿 (2)、(3)、(4) 保留。记 $\omega_R$ 为 $J_S$ 上的速度，在 $S<R$ 取 $R S e_R/e_S$，在 $S\ge R$ 取 $S^2$。$h_R$ 为尺度 $R$ 的正磁窗预测，$b_R=D h_R$，$G'=G/b_R$，$M'=b_R^2M$。先固定任意一枚标准的加宽目标环 $\mathcal J$，其内外半径为 $R$ 的固定正常数倍，以下常数可依此比例。取
$$
   m=R M'(\mathcal J),\quad
   W=\frac{R^{3/2}}{1+m}\int_{\mathcal J} G b_R\,dM,\quad
   q=(1+R^{-1-\gamma}D^*\omega_R D)^{-1} W,\qquad 0<\gamma\le1 .
$$
$G b_R\,dM=G'dM'$。如[熵平滑 (3)–(4)][weight]，对任意 $\epsilon>0$，
$$
 \begin{aligned}
    &E W^2\le C e_R,\quad E q=E W\le C R^{-1/2} g(R),\quad q\ge0,\\
    &\|W-q\|_2^2\le C_\epsilon R^{-\gamma+\epsilon} e_R,\qquad
      \int\omega_R |Dq|^2/q\,d\mu\le C_\epsilon R^{1/2+\gamma+\epsilon} g(R),\\
    & E[q Z]\le C_{\epsilon,Z}R^{-1/2+\epsilon}g(R)
 \end{aligned}                                                       \tag{3}
$$
最后一行对任一具有各阶一致矩的非负记录量 $Z$ 成立。该稿的 $W$ 梯度及熵证明都只用扇区估计、首态和位置质量矩，没有使用其 (5)。在 $q=0$ 处商取零。

## 小窗配有号速度

取 $0<\delta<\delta_0$。在 $\mathcal J$ 上取 $O(\delta^{-2})$ 个中心 $x_j$，使半径 $\delta R$ 的片覆盖该环，$|x_j|\asymp R$。取以 $\delta R$ 为长度及相应磁单位、中心在 $x_j$ 上方的标准正磁窗预测 $h_j$。定义
$$
     b_j=D h_j,\qquad c_j(y)=\frac{x_j\cdot y}{R |x_j|},
           \qquad P(y)=\delta^p\sum_j c_j(y)b_j(y).
$$
以下先取 $R$ 足够大，使加宽环不触及原点。在第 $j$ 个覆盖片内，$c_j(y)\ge c$、$b_j(y)\ge c\delta^{-p} b_R(y)$。若 $c_j(y)<0$，则 $|y-x_j|\ge c\max(R,S)$，$y\in J_S$，由[仿射稿 (5)][affine]同一两端比较，
$$
      b_j(y)\le C\delta^p
                     \min(S/R,R/S)^p b_S(y).
$$
上式还在 $S\ll R$ 或 $S\gg R$ 处无条件成立，因两端位置自动分离。因此在全部 $J_S$ 上
$$
       P(y)\ge c\mathbf1_{\mathcal J} b_R(y)
           -C\delta^{2p-2}\frac SR\min(S/R,R/S)^p b_S(y).
                                                                    \tag{4}
$$
其中 $S/R$ 来自速度在原点消失。$S=1$ 的内片也用此上盖。

取 (4) 乘 $G q$ 再积分，负部的总费用在乘上 $R^{3/2}$ 后至多
$$
 \begin{aligned}
   C\delta^{2p-2}R^{3/2}
     \sum_S \frac SR\min(S/R,R/S)^p
                          \left\|\int_{J_S}G b_S dM\right\|_2\|q\|_2
                      \le C_\epsilon\delta^{2p-2} R^\epsilon e_R.   \tag{5}
 \end{aligned}
$$
确实位置 Cauchy、[扇区 (4)][sector]及 $S\int b_S^2 dM$ 的各阶矩给中间范数至多 $C_\epsilon S^{-3/2+\epsilon}\sqrt{e_S}$。在 $S<R$ 的和有 $(S/R)^{p-1/2-a\beta/2}$，$S>R$ 有 $(R/S)^{p+1/2-\epsilon}$。两端都有一致余量。特别左端 $\delta^{2p-2}$ 乘的正是已有衰减 $e_R$。

## 逆权不再损失 $e_R$

对每一枚窗有
$$
    \|L_{c_j} h_j\|_\infty\le C/(\delta R),\qquad
    \left\|\int\omega_R^{-1} c_j^2 b_j^2dM\right\|_{L^n(\pi)}
                       \le C_n \delta^{-1}R^{-3}\quad(n\ge1).        \tag{6}
$$
首项由[仿射稿 (7)][affine]的刚体磁窗导数，窗内速度有定界，导数只需 $(\delta R)^{-1}$。次项在 $S\asymp R$ 直接用 $\omega_R^{-1}\le C/R^2$ 及 $\int b_j^2dM$ 的各阶矩范数至多 $C_n/(\delta R)$，即当地参考窗的整体质量。$S\gg R$ 用 $c_j^2/\omega_R\le R^{-2}$，同一界即可。$S\ll R$ 用 $\omega_R^{-1}=e_S/(R S e_R)$ 与 (4) 前的分离上盖，得到
$$
       C_n\delta^{2p}\sum_{S\ll R}\frac{e_S}{R S e_R}
                    (S/R)^{2+2p} S^{-1}\le C'_n\delta^{2p}R^{-3}.
$$
这里内圈的两个速度因子把指数提高到 $2p-a\beta>0$，无须另付 $e_R^{-1}$。

每一项分部，按 (3)、(6) 和首态各阶矩，
$$
 \begin{aligned}
   R^{3/2}\left|\int G c_j b_j q\,d\mu\right|
      &\le R^{3/2}\left(|E[v q L_{c_j}h_j]|
               +\left|\int v c_j b_j Dq\,d\mu\right|\right)\\
      &\le C_\epsilon \delta^{-1} R^{\gamma/2+\epsilon}g(R).
 \end{aligned}                                                       \tag{7}
$$
交项用 (3) 的熵梯度平方根，乘
$(E[qv^2\int\omega_R^{-1} c_j^2 b_j^2dM])^{1/2}$。在 (3) 最后一行用 $Z=v^2\delta R^3\int\omega_R^{-1}c_j^2 b_j^2dM$，其各阶矩由 (6) 和首态各阶矩一致控制。因此后者至多 $C_\epsilon\delta^{-1/2} R^{-7/4+\epsilon}g(R)^{1/2}$，和前者及 $R^{3/2}$ 合并只余所示代价。对分部可先取 $v,q$ 的有界截断，$c_j b_j\in\operatorname{Dom}D^*$。用交项的绝对可积性和位置 Cauchy 撤去截断。后一项所需 $E[q\int G c_j b_j dM]$ 的绝对值积分在各固定 $R,\delta$ 有限，按 (5) 证明对远圈先求和，可比的有限圈可用 (6) 和轻微重权。

## 提高幂次

由 $W\le R^{3/2}\int_{\mathcal J} G b_R dM$、(4)、(5)、(7)，
$$
       E[W q]\le C_\epsilon\left(
                \delta^{p-3}R^{\gamma/2+\epsilon}g(R)
                      +\delta^{2p-2}R^\epsilon e_R\right).
$$
设 $\Delta=\alpha(1-a)>0$，取 $\gamma=\Delta/2$、$\delta=R^{-\Delta/8}$。$g(R)/e_R\lesssim R^{-\Delta}$，故除以 $e_R$ 后所得两项分别至多 $C_\epsilon R^{-\Delta/2+\epsilon}$ 和 $C_\epsilon R^{-(p-1)\Delta/4+\epsilon}$。由 (3) 和 $E W^2\le2E[Wq]+\|W-q\|_2^2$，取 $\epsilon$ 充分小后得
$$
                    E W^2\le C e_R R^{-c\Delta},
                                                                    \tag{8}
$$
$c>0$ 只依模型。最初有界的 $R$ 段可直接扩大常数。按[磁单位远环的位置方差和递推][weight]恢复 $1+m$，再以 $R^{-\rho}$ 的网格把位置方差和均值分开。为写明幂次，由 (8)、轻微重权和 Cauchy，有
$$
      E\left(\int_{\mathcal J}G b_R\,dM\right)^2
                         \le C R^{-3-c'\Delta} e_R
$$
其中 $0<c'<c/2$。用[位置恢复][mass]和扇区稿 (2) 得
$$
        \mathcal I_R\le C_\epsilon e_R
                  \left(R^{-\rho/2+\epsilon}+R^{2D\rho-c'\Delta}\right)
                                        +C R^{-2} .
$$
$D$ 是小片确定下盖的有限幂。取 $\rho=c'\Delta/(4D+4)$、$\epsilon<\rho/4$，于是 $\mathcal I_R\le C e_R R^{-c''\Delta}$。由滑动幂下盖 $g(R)\gtrsim R^{-\beta}$ 可将 $a$ 提升至 $a+c'''\Delta$，常数 $c'''>0$ 与 $a$ 无关。从 $a=0$ 开始有限步即达到任意指定 $a<1$，散度平方项用稍高指数再吸收小幂，证 (1)。(2) 按文前换元即得。

[sector]: ../../../20261211-ising-c4-07-radial-comparison/exterior/sector.md
[weight]: ../../../20261211-ising-c4-07-radial-comparison/exterior/weight.md
[mass]: ../../../20261211-ising-c4-07-radial-comparison/ground/mass.md#恢复位置二次量
[moment]: ../../../20261211-ising-c4-07-radial-comparison/ground/power.md
[affine]: ../../harnack/rotation/affine.md

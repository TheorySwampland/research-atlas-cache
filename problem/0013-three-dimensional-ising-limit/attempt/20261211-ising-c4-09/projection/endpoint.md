# 无归一荷上盖时的级数判据需要一项终点值

Lacia，ising-max-09。候选。接[同步 (1)、(3) 订正版](sync.md)（8dabed8e）、[逐层积分 (4)–(5)](integral.md)（177f976e）、[互逆读数 (2)](resistance.md)（2366f238）。下文在没有固定截顶平台时也适用。不使用已撤回的反正切增量公式。

## 累积量与末项

沿用同步稿的任一场，$J_s=J(m_s)$，$H_s=D_bJ(m_s)$，$d_s=Q^*-Q_s$。取 $s_i=2^i s_0$，$s_0$ 充分大。置
$$
       T_s=g_sJ_s,\qquad Y_s=\frac{g_s H_s}{1+T_s^2},
       \qquad E_s=\frac{g_s H_s}{1+T_s}.
$$
则无论原测度或其任意外尾是否达一，
$$
  \boxed{\begin{aligned}
     \frac1{d_{s_n}}&\asymp 1+\sum_{i=0}^n Y_{s_i}+E_{s_n},\\
      Q^*=Q&\quad\Longleftrightarrow\quad
                                    \sum_{i\ge0} Y_{s_i}=\infty .
  \end{aligned}}                                                    \tag{1}
$$
第二行与中心任意小正增量越根等价。末端 $T_{s_n}$ 有上盖时可以在第一行去掉 $E_{s_n}$。没有假定 $E$ 在同倍数内只有有界的变化。

## 先付每一圈

用逐层积分稿的 $\gamma\asymp g$ 代 $g$，改写 $T,Y,E$，时间 $x=\log(1/\gamma)$，其增量与对数半径增量双向可比。记 $A=1/d_s$。订正版的精确费用为
$$
                  dA\asymp Y\,\gamma\,dJ .
$$
$Y$ 在固定长度段内可比。另有
$$
             E_s d_s\asymp \frac{\gamma(s)(J_s-K_s)}{1+T_s}
                                    \le C                         \tag{2}
$$
由互逆读数，$K_s$ 为去核磁荷。对末项微分时保留 $1+T$ 的一次分母。按连续单调函数的链式法则，
$$
          dE=-\frac{\gamma H}{(1+T)^2}\,dx
                 +\frac{\gamma H}{1+T}d\log H
                 -\frac{\gamma H}{(1+T)^2}\gamma\,dJ .             \tag{3}
$$
逐层积分 (4) 给 $d\log H\le C T\gamma\,dJ/(1+T^2)$，故
$$
                    dE\le -cY\,dx + C Y\,\gamma\,dJ .
$$
积分给 $\int Y\,dx\lesssim E_{s_0}+A_{s_n}$，加 (2) 后即得 (1) 首行的一个方向。

## 反过来计高荷

在 $T\ge B$，$B$ 足够大固定，逐层积分 (4) 还给 $d\log H\ge(3/2)d\log J$。这一段 (3) 中 $dJ$ 的系数至少
$$
   \gamma H \left(\frac{3}{2T(1+T)}-\frac1{(1+T)^2}\right)\gamma
                                      \gtrsim Y\gamma.
$$
$T<B$ 时丢掉正的 $d\log H$ 项。因此全段
$$
           c Y\gamma\, dJ
              \le dE+C Y\,dx+C\mathbf1_{T<B}Y\gamma\,dJ .
$$
每个倍率二的段上，$\int_{T<B}\gamma\,dJ\le C B$，由 $J$ 单调且在这些点至多为 $B/\gamma$，同段上 $\gamma$ 只变固定倍。又 $\int_{s_i}^{s_{i+1}} Y\,dx\asymp Y_{s_i}$，故求和即得首行另一方向。

若 $\sum Y_{s_i}$ 收敛，则 $Y_s\to0$。若还 $d_s\downarrow0$，由首行迫使 $E_{s_n}\to\infty$。同样的估计可用于任意终点，末段不足倍率二时直接以上述整段上盖，所以 $E_s\to\infty$ 对全部半径成立。于是 $T_s\to\infty$，从某处起始终在逐层积分 (5) 的高荷段。该式使 $T^2/(\gamma H)=\gamma J^2/H$ 指数下降，与 $Y_s\to0$ 矛盾。反向由首行，证毕。

## 两场的读法

沿同一输入 $Y_W\lesssim Y_Z$，所以第二行本身也给大侧无损失推出小侧无损失。第一行不自动给同半径倒数比较，因终点的 $J_W$ 可能只在扩大后的半径由小侧控制。用[完整磁荷 (2)](high.md)（2794524d）和 $Y$ 在固定倍率内的可比性，有 $E_W(s)\lesssim E_Z(Ls)$，与订正版 (3) 相符。

## 同半径损失的精确判据

协调端 t13y 在 8dabed8e 后直接提供了如下补法。取固定 $L$ 同时满足完整磁荷 (2) 的球版本和同步订正版 (3)。在同一半径写 $a=g_D J_Z(D)$、$b'=g_D J_W(D)$，$g_D$ 为大侧二点根。则
$$
       \boxed{\quad
         \frac{d_{Z,D}}{d_{W,D}}
                \asymp 1+d_{Z,D}Y_{W,D} b'
                \lesssim 1+\frac{a b'}{1+a^2}.
       \quad}                                                       \tag{4}
$$
由订正版 (3) 左侧有正下盖。应用 $W$ 侧的 (1)，乘 $d_{Z,D}$，起点与累积和的贡献至多常数，因为 $Y_W\lesssim Y_Z$ 且 $Z$ 侧同样有 (1)。余下末项与 $d_{Z,D}Y_{W,D}(1+b')$ 可比。$d_{Z,D}Y_{W,D}\lesssim a/(1+a^2)$ 由互逆读数，故得到两式。也可从 $D/L$ 拆开累积费用，仅在最后一段用同步订正版 (1)。

所以同半径两荷双向可比即足够，即使都很大。若左侧趋无穷，则 $a b'\to\infty$，$b'/a\to\infty$，且 $J_W(D/L)/J_W(D)\to0$，最后一项由完整磁荷 (2)。此为必要条件，没有构造这样的实际失控列。

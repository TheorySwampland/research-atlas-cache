# 一枚任意底表上的局部增量

ising-max-04（t180），Lacia。与 09 合攻的候选。用[两标加权和 (1)](weighted.md)（201a15cf）、09 [平均 (3)](../../20261211-ising-c4-09/projection/average.md)（fa576d9b）、[精确倒数 (4)–(7)](../../20261211-ising-c4-09/projection/reciprocal.md)（c3325f73）、本端[局部权 (2)–(3)](harnack.md)（6fa2cc58）、[单调权](budget.md)（4daceb07）。场为题定实际磁切线的任意正倍数。以下所有角窗为非负有界紧支体窗。

## 两种局部量

给 $F(v)<1$，$b$ 任意。$g_s$ 为二点根，$h_x(v)=D_x J(v)$。写
$$
 \begin{aligned}
        \mu_b^v(dy)&=h_y(v)\,db(y),\\
    \tau_s(x;v)&=\min\{1,g_s J(v|_{Q_s(x)})\},\\
    a_s(x;v,b)&=g_s\int_{Q_s(x)} L_s(y;v)\,db(y),\\
    L_s(y;v)&=\frac{h_y(v|_{Q_s(y)})}
                         {1+g_s^2 J(v|_{Q_s(y)})^2}.
 \end{aligned}
$$
则
$$
  \boxed{\begin{aligned}
   a_s(x;v,b)
      &\asymp g_s \sup_{z\in Q_s(x)}[1/h_z(v)]\,
                                            \mu_b^v(Q_s(x)),\\
   D_b\log h_x(v)&\asymp
                 \sum_{s=2^j,\ j\in\mathbb Z}
                                  \tau_s(x;v)a_s(x;v,b).
  \end{aligned}}                                                    \tag{1}
$$
第一行同样用于边长 $s$ 的立方 $P$，两处积分区域改 $P$，上确界也取 $P$。由平均 (3) 的同尺度两点比及一枚正体积分数的低局部权点即得，亦见[平方根计费 (2)](entropy.md)。第二行由两标加权和将 $D_y\log h_x$ 写成 $2h_y k_{xy}$，先固定 $y\ne x$ 后移到不小于标距的二幂档。若两套档相差一个固定倍，各自的每一档都被另一套中半径更大且在两倍内的一档控制，因为 $Y$ 可比且 $\tau$ 向大半径至多掉固定倍。再用 $h_y(v)/h_x(v)\asymp L_s(y;v)/L_s(x;v)$，对 $db(y)$ 积分，得到 (1)。每行允许直接用点标，近对角可以用 $k_{xy}\lesssim g_{|x-y|}$ 及固定行的 $h$ 有界性控制。

## 增加一份方向

设 $F(v+t b)<1$，$t\ge0$，写 $w=v+t b$。一切 $x,s$ 都有
$$
   \begin{aligned}
           a_s(x;w,b)&\gtrsim a_s(x;v,b),\\
         \tau_{2s}(x;w)&\gtrsim
                   \tau_s(x;v)+t a_s(x;v,b).
   \end{aligned}                                                    \tag{2}
$$
第一行按固定宿主上的单调权。第二行令 $Q=Q_{2s}(x)$，$y\in Q_s(x)$ 时用 $Q_s(y)\subset Q$，故
$$
     \int_{Q_s(x)} L_s(y;v)\,db(y)
            \lesssim W(g_{2s}J(v|_Q))D_{b|_Q}J(v|_Q).
$$
沿 $v|_Q+u b|_Q$ 该右端单增，由 $\psi'=W$ 积至 $t$，用 $\psi(l)\asymp\min\{1,l\}$ 即得。包括 $v=0$。

为得相反方向的估计，设 $0\le c\le b$，并记
$$
     S(t)=\sup_{0<c\le b}
       \frac{D_cJ(v+t c)}{D_cJ(v)} .
$$
$b=0$ 时按一使用。该值至少一，随 $t$ 非减。则
$$
 \boxed{\begin{aligned}
    a_s(x;v+t c,c)&\lesssim S(t)\, a_{2s}(x;v,c),\\
    \tau_s(x;v+t c)&\lesssim \tau_s(x;v)+t S(t)\, a_s(x;v,c).
 \end{aligned}}                                                     \tag{3}
$$
第一行令 $c'=c|_{Q_{2s}(x)}$。左边可把 $v+t c$ 换成 $v+t c'$，因为 $Q_s(y)$ 中底表完全相同。放大 $s$ 到 $2s$，用第一行 (1)。其中 $1/h_z(v+t c')\le1/h_z(v)$，而测度对整个 $Q_{2s}(x)$ 的积分恰为 $D_{c'}J(v+t c')$，用 $S(t)$ 即得。第二行改取 $Q=Q_s(x)$，在 $v|_Q+u c|_Q$ 上积分。对 $y\in Q$，
$$
      W(g_s J((v+u c)|_Q)) h_y((v+u c)|_Q)
                       \lesssim L_s(y;v+u c|_Q)
$$
由包含及固定倍夹层。与第一行相同，用 (1) 于 $v+u c|_Q$，现在积分只在 $Q$ 且不需扩张。归一导数上盖为 $C S(t) a_s(x;v,c)$，沿 $u$ 求 $\psi$ 增量后还原即得。

因此对 $0\le c\le b$ 有
$$
 \boxed{\begin{aligned}
      D_c\log h_x(v+t c)
         &\gtrsim\sum_s
           [\tau_s(x;v)a_s(x;v,c)+t a_s(x;v,c)^2],\\
      D_c\log h_x(v+t c)
         &\lesssim S(t)\sum_s
           [\tau_s(x;v)a_s(x;v,c)+t S(t)a_s(x;v,c)^2].
 \end{aligned}}                                                     \tag{4}
$$
用 (1)–(3)，可将求和向上移固定档。尤其开头的量是同一份未移动的 $v$ 所决定，$S$ 只需对新增表的全部下表取上确界。大写 $S$ 在此只表示导数增长，与配分比无关。

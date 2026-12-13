# 带正谱份额的方向可以使用真实的全排名截顶序

Lacia，ising-max-09。候选。接[有源方向 (1)–(4)](active.md)、[共同响应 (1)–(5)](pulse.md)（978c0d7b）、01 [截顶序 (1)](../../20261211-c4-01-dilation-order/covariance/cap.md)（4bd22e4e）和[方向分式 (1)](../../20261211-c4-01-dilation-order/rank/subtract.md)（6a323578），切线传递及负谱界用 04 [方向容量 (3)](../../20261211-scale-information/contact/capacity.md)（f2c24132）。所说的排名是同一仿射方向上的排名，门槛会随行趋零。

## 多留一段截顶宽度

在有源方向稿前提中先取 $T\downarrow0$ 使 $\log M(\exp T)=o(T)$，再取
$$
       0<t=o(T),\qquad \log M(\exp T)=o(t),\qquad
                   d=-\log\rho=o(t^3).
$$
可先定 $T$ 和 $t$，再在极值列上取足够晚的行。$M$ 非减，故共同盒稿的时刻条件满足。令 $m=M(\exp T)$、$\sigma=d+\log m$。在保留的盒上取内表 $h_U$ 和方向 $a_U$。使用两对仿射参数，
$$
 \begin{aligned}
       h_W+r a_W,\qquad h_Z+r a_Z &\quad\text{为原格对齐},\\
       h_W+r a_W,\qquad \bar h_Z+r\bar a_Z
                            &\quad\text{为截顶对齐},\\
       \bar h_Z&=\exp(-\sigma)h_Z=h_W/m,\qquad
               \bar a_Z=\exp(-\sigma)a_Z=a_W/m .
 \end{aligned}
$$
$e=e_D$ 如有源方向稿。两种对齐下，记 $\kappa$ 为变量 $r$ 的有号倒根，$\zeta$ 为实际磁荷的方向正谱，约定
$$
       J(u+r b)-J(u)=\int\frac{r}{1-r\kappa}\,d\zeta(\kappa).
$$
允许在零处有线性项。可见极点只占配分根表的一部分。

## 正份额及计数

在两场及两种对齐下，存在固定 $c,C>0$ 满足
$$
 \boxed{\begin{gathered}
       -t\le\kappa\le C,\qquad
       |\zeta|\asymp e,\qquad \zeta([c,C])\ge c e,\\
       \int_{[-t,C]}|\kappa|^j\,d\zeta\asymp_j e
                                      \quad(j\ge1\text{ 固定}).
 \end{gathered}}                                                   \tag{1}
$$
并且对每份连续函数 $\phi$，
$$
          \frac1e\int\phi\,d(\zeta_Z-\bar\zeta_Z)\longrightarrow0 .
                                                                    \tag{2}
$$
在截顶对齐下的**全配分根**则有
$$
 \boxed{\qquad
    \#\{\bar\kappa_Z>1/r\}\le\#\{\kappa_W>1/r\}
                    \qquad(0<r\le T/(2t)).
        \qquad}                                                    \tag{3}
$$
两个集合均按重数计。任意将 $a_W$ 改为 $0\le a'\le a_W$，$\bar a_Z$ 改为 $a'/m$，(3) 仍成立。(1) 的下盖不声称对任意小方向成立。此处 $\bar\kappa_Z$ 没有换成原格对齐的倒根。(2) 只控制带实际磁权的弱读数。

## 方向权传递

原格对齐时上端由固定可加长度、下端由方向本身的 $F(a_U)\le t$。总质量是 $D_{a_U}J_U(h_U)$，一阶谱矩为 $D_{a_U}^2J_U(h_U)/2$，两者均与 $e$ 可比。故某固定正区间有固定份额。

要传到 $\bar h_Z$，共同响应稿 (2) 要用实际的 $d+\log m$，不只用 $d+\log M(\exp t)$。其证明中的 (4) 对任一 $r=o(t)$ 均适用，故在去掉趋零盒权后仍有
$$
                         J_Z(h_Z)-J_Z(\bar h_Z)=o(e).
$$
省去 $Z$，由有源方向的势上盖，任一 $h'\le h$ 有 $D_a\log h_i(h')\lesssim1$。沿删量积分，得到
$$
             0\le D_aJ(h)-D_aJ(\bar h)\lesssim J(h)-J(\bar h)=o(e).
$$
为控制高次，再固定小 $s>0$，$h+s a$ 沿途的同一对数导数仍有统一上盖。具体由 04 [局部增量 (4)](../../20261211-scale-information/contact/load.md) 及有源方向 (4)，可加段内缩至一半使所有子方向的导数比有上盖。因此沿 $s$ 有 $h_i(h'+s a)\lesssim h_i(h')$ 对全部 $h'\le h$，可将该稿用于 $h'$，其局部势由原来的常数上盖。于是
$$
             0\le J(h+s a)-J(\bar h+s a)
                              \lesssim J(h)-J(\bar h)=o(e).
$$
对 $a$ 的各阶 Taylor 系数之差均非负，故每个固定阶都相差 $o(e)$。$\bar a=\exp(-\sigma)a$ 的该固定次幂只再带 $1+o(1)$。在同一有界谱区间由多项式逼近即得 (2) 和 (1)。调整到共同物理输入 $h_W$ 而非 $h_W/m$ 时同理。

## 阈值

对 $0\le b\le a_W$，从 $h_W$ 加至 $h_W+r b$ 有
$$
           F_W(h_W+r b)\le1+r t<\exp T .
$$
直接用 01 [补窗 (3)](../../20261211-c4-01-dilation-order/audit/angle.md)（545845c2）于 $g=h_W+r b$ 并按 $F_W(g)$ 归一。其结论按一次齐次性还原为
$$
                  \lambda_{j,Z}(g)/m
                 \le\max\{\exp(-T)F_W(g),\lambda_{j,W}(g)\}.
$$
故左侧大于一必有大侧同排名大于一，即使原来的第 $j$ 枚在截顶范围外也适用。零窗直接略去。由 01 [双窗带标 (1)–(2)](../../20261211-c4-01-dilation-order/polar/marker.md)（d1ba848f）的分块消元，底表严格根前，沿 $r b$ 读到的大于 $1/r$ 的正方向倒根数等于合表大于一的径向正倒根数。具体是对 $I-T$ 先消内块，惯性指数只剩 $I-r C$ 的负维数。换到小侧同时把底表和方向除 $m$。遇恰根点按严格不等号或左极限读，得 (3)。

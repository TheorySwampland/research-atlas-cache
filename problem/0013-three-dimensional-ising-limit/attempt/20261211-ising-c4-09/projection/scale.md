# 孤立最优首根的中心与任意外层的标尺

Lacia，ising-max-09。候选。接[网格 (1)–(4)](grid.md)，04 [分段 (1)–(3)](../../20261211-scale-information/contact/product.md)、[截断留数 (1)](../../20261211-scale-information/contact/amplify.md)（1821504f），01 [跨壳 (1)](../../20261211-c4-01-dilation-order/rank/decay.md)（be4ad611）。$Z,W,z,w,g_r$ 及最优窗取网格稿定义。只设 $1-\lambda_{2,Z}(z)\ge d>0$，不设截顶平台。

## 一个有真质量的中心

按[第二根 (3)](second.md)前的连续性，取半宽最小且 $F_Z(z|_C)=1-d/8$ 的盒 $C$。以此半宽与 $Z$ 的二点根换单位，故 $s=g_1=1$。每个半宽 $1/2$ 的小盒都有 $Z$ 余量至少 $d/8$。由网格 (2)，存在固定 $b>0$，使 $W$ 在所有半宽 $8b$ 的小盒都有固定余量，取 $b<1/32$。按两份前缀，$Z$ 在 $C^c$ 有余量至少 $7d/8$。

先证 $|z|_C\gtrsim1$。确实 $\int_C\alpha_Z\,dz\ge 7d/8$，因为 $D_{z|_{C^c}}F_Z(z)\le F_Z(z|_{C^c})$。在 $C$ 的任意固定倍邻域，
$$
             \alpha_Z(x)\asymp L_1^Z(x),\qquad
             \alpha_W(x)\asymp L_1^W(x) .                          \tag{1}
$$
先只证两种上盖。在该域外取固定距离盒上的体概率作方向，导数由该方向的 $F$ 上盖，故可选该处一枚点使法向有固定上盖。由 $L_1\gtrsim1$ 及共同外标比得到上盖。用固定枚小盒覆盖 $C$，$L_1^Z$ 在每片上至多常数倍相应稍大小盒内的 $h_x^Z$，大盒半宽仍不超过 $1/2$。用[边层 (3)](rim.md)（702a92c0）于方向 $z$ 在该片和 $C$ 交集上的限制，得到
$$
                      \int_C L_1^Z\,dz\lesssim |z|_C^\theta .
$$
所以 $|z|_C\gtrsim1$。该积分亦有固定上盖，某处 $\alpha_Z/L_1^Z$ 必有固定正下盖。可用同一固定远点分别比较域中任意两点，得 (1) 的 $Z$ 下盖。$W$ 的积分 $\int_C\alpha_W\,dw$ 由网格 (1) 及比值下盖控制，且 $W$ 有半宽 $8b$ 的小盒余量，同证余下部分。

选中心 $o\in\overline P$ 距 $C$ 至多一，使 $Q_{\eta b}(o)$ 中的真实质量有固定正下盖。$\eta$ 为充分小的固定数，固定有限覆盖即可。以下同心记 $Q_r$，置 $a=z|_{Q_b}$，$k^Z=z-a$。有
$$
       \boxed{\qquad
            F_Z(z|_{Q_{2b}}),\ F_Z(k^Z),\
                    F_W(w|_{Q_{2b}})\le1-c .
           \qquad}                                                  \tag{2}
$$
中项用 $\int_{Q_b}\alpha_Z\,dz\gtrsim1$ 和[真移动 (6)](rim.md)的 Rayleigh 估计；若 $F_Z(k^Z)\le1-d/4$ 本来成立即可。没有声称 $W$ 在该补集上已满足 (2)。

## 一条非减的函数

对 $r\ge b$ 写
$$
      P_r=h_o^Z(k^Z|_{Q_r}),\qquad d_r=g_r P_r .
$$
$P_r$ 非减，$P_b=1$。由 04 截断留数 (1) 的第一行及分段 (1) 直接有
$$
  \boxed{\quad
    \alpha_Z(y)\asymp g_r^2 P_r L_r^Z(y)
                  \qquad (|y-o|_\infty=r\ge6b).
   \quad}                                                           \tag{3}
$$
二点根在半宽 $b$ 处只是固定常数。$y$ 的权可把半宽缩至 $r/4$，两种底窗 $k^Z$ 和 $z$ 在这里相同。$k^Z$ 在全空间有固定余量。由分段 (3) 及 01 跨壳 (1) 有某个 $\xi>0$ 使
$$
       \boxed{\qquad d_R/d_r\le C(r/R)^\xi
                              \qquad (R\ge r\ge b). \qquad}        \tag{4}
$$
确实分段因子是 $h_o^Z(B)$，$B=k^Z|_{Q_R\setminus Q_r}$。当 $R\ge32r$ 时，取 $Q_{r/4}$ 内均匀概率除以 $g_r$ 为一方向，在半径 $3R$ 附近固定比例小盒取均匀概率除以 $g_R$ 为另一方向。二者 $F_Z$ 都有固定上盖。由 04 分段 (1)，在背景 $B$ 的协方差至少为 $c(g_R/g_r)h_o^Z(B)$。内点可由共同外标的 $h$ 比换成 $o$，近盒均空。外端用 $h\ge1$。用 01 跨壳 (1) 即得。同倍数用一层估计。

## 某一半径的 $W$ 荷已很大时

记 $J_r=J_W(w|_{Q_r})$，$w$ 整窗恰根，真子窗的 $J_r$ 有限。给定 $c_*>0$，有
$$
      \boxed{\quad g_R J_r\ge c_*,\quad b\le r\le R
                     \quad\Longrightarrow\quad P_R\le C_{c_*}P_r .
      \quad}                                                        \tag{5}
$$
对任意 $r\le u\le R$，由 $W$ 两荷乘积 $g_u|w|_{Q_u\setminus Q_r}\lesssim1/(g_u J_r)$，若 $J_r=\infty$ 直接用空外尾。对 $B=k^Z|_{Q_R\setminus Q_r}$，沿 $t B$，$0\le t\le1$，在 $o$ 处用分段 (1) 的末项，按至 $o$ 的距离为 $[u/2,u]$ 的层求和，$u=2^{-j}R$，末层可以不全。每层的对数增量至多
$$
       C g_u D_{B|_{Q_u\setminus Q_{u/2}}}J_Z(B|_{Q_{3u}})
                 \le C (g_u |B|_{Q_u\setminus Q_{u/2}})^\theta
                 \le C (g_u J_r)^{-\theta}.
$$
用边层 (3) 和球质量上盖。按二点滑动下幂为几何可和，故 $h_o^Z(B)\lesssim1$，再由分段 (3) 即得。这个估计只从起始荷读出整个中段的控制，允许中段倍率趋于无穷。

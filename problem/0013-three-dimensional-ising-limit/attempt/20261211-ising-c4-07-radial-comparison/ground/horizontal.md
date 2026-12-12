# 推进方向的二次时钟一次谱矩

本端 ising-c4-07，Lacia。采用[远环额外正幂 (1)](mass.md)、[半阶以上 (1)–(6)](half.md)、[一次差消去 (1)–(4)](linear.md)、t16v [推进配对 (2)](../../20261211-tangent-uniqueness/shell/ground/boost.md)及各自候选前提。给出与物理时间方向共同的正幂余量。符号仍为 $w_y=1+|y|^2$，$B=D^*wD$，$G=Dv\ge0$，$v$ 是首态。

## 结论

对任意实际切线，有一致的 $\delta>0$ 使 $i=1,2$ 满足

$$
   \boxed{\qquad
      \|\mathbf1_{[E,2E]}(B)J_i v\|\le C E^{-1/2-\delta}
                     \quad(E\ge2),\qquad
      \|(1+B)^{1/2+\delta/2}J_i v\|\le C .
         \qquad}                                                    \tag{1}
$$

对 $f$ 为任意有界谱段的实向量，写 $F=D f$。则

$$
 \boxed{\quad
    \langle (B-\lambda)f,J_i v\rangle
       =\int k(y,z)\,(w_z y_i-w_y z_i)
                    (F_y G_z-F_z G_y)\,d\nu .
              \quad}                                                \tag{2}
$$

右边在合并后绝对可积。左边用型配对时还可取 $f=J_j v$ 或 $A v$。这允许同时检测球面三个方向的谱一次矩。

## 解除两种截断

先取 $j_L(y)=y_i\chi_L(y)$，其中 $\chi_L$ 是[半阶稿](half.md)的径向截断。仍按[交换子 (2)–(3)](frequency.md)令 $c=1+(|y|\wedge N)^2$、$f_N=(1+B_c)^{-1}(1+B)f$、$v_N=(1+B_c)^{-1}(1+\lambda)v$。在[联合型 (2)](../shell/form.md)用 $c D f_N$、$j_L D v_N$ 配对，再交换 $c,j_L$ 相减。两份反对称微分项的差为零，因为系数都是 $(c_y-c_z)(j_L(y)-j_L(z))$ 乘两份对称三点核。故

$$
 \begin{split}
 &\langle B_c f_N,L_{j_L} v_N\rangle
                       -\langle L_{j_L}f_N,B_c v_N\rangle \\
 &\quad=\int k(y,z)[c_z j_L(y)-c_y j_L(z)]
            [D_y f_N D_z v_N-D_zf_N D_yv_N]d\nu ,
                \qquad L_a=D^*a D .
 \end{split}
$$

对固定 $L$，$L_{j_L}$ 在 $A$ 图上有界，$f_N,v_N$ 在 $A$ 图中弱收敛，$B_c f_N,B_c v_N$ 二次强收敛。截断后的位置配对按[半阶 (2)](half.md)的证明传 $N\to\infty$。说明需要的上盖。取 $N>4L$，提出两端 $\sqrt c$ 后的位置系数绝对值至多 $C|y-z|$。当两半径可比，直接由 $j_L$ 的上确界、斜率与 $c$ 的增长得到；两半径相差大倍，则分开两项用 $|j_L|\le\sqrt c$。因此对角按[交换子近距离](frequency.md#距离小于逆能量的部分)统一消失。远端至少一位置在固定片上，在该稿 (6) 的证明中只多付较小半径，即至多 $C L$，仍可求和。分离紧片的传递与该半阶稿相同。

接着送 $L\to\infty$。左端用 $J_i v=\delta(y_iG)$、$\sqrt w F,\sqrt w G$ 二次可积及型配对，得 (2) 的左边。对右端现可用[远环正幂 (1)](mass.md)。具体，任意有统一各阶矩的记录量 $Y$ 均有

$$
   E_\pi\left[Y^2\int_{J_R} w |G|^2dM\right]\le C R^{-2\gamma}
                                                                  \tag{3}
$$

对统一 $\gamma>0$。确实用该稿的纯二次上盖和[交换子 (4)](frequency.md)将 $Y$ 换成 $Y^2$ 后的任意小幂上盖作 Cauchy 即可。若 $\|f\|=1$ 落在 $[E,2E]$，$E\ge2$，所用上盖如下，有界低段把 $E$ 放大为固定常数即可。

* 在 $d=|y-z|<h\le1$ 部分，仍只用 $\sqrt w F,\sqrt w G$ 的无权标记型范数和系数 $\le C d$，费用至多 $C E\sqrt h$。
* 当 $d\ge h$、两半径可比于 $R$、$d\asymp \ell R$ 时，按[交换子 (5)](frequency.md)用 $d k$ 的逐面行和及 (3)。一档至多 $C\sqrt E R^{-\gamma}(1+|\log\ell|)^{\beta_*}$。
* 两半径为 $s\ll T$ 时，按[交换子 (6)](frequency.md)的推导，将该式的上盖乘上 $s$，即得 $d k$ 乘两端质量平方根至多 $C\sqrt{Y_sY_T}(s/T)^{p-1/2}$。故一档至多 $C\sqrt E\,s^{-\gamma}(s/T)^{p-1/2}$。

以上上盖均独立于 $L$，证 (2)。取 $h=1/E$，右边的绝对积分至多 $C\sqrt E (1+\log E)^{1+\beta_*}$，和[交换子稿](frequency.md)相同。

## 展开一次差

以下把 $f$ 限于上述高段。在 (2) 插入 $\chi_L(y)\chi_L(z)$。对 $d\ge h$，由上段求和，误差至多

$$
           C\sqrt E L^{-\gamma_1}
                      (1+\log(2/h))^{1+\beta_*},\quad 0<h<1/L ,
                                                                    \tag{4}
$$

其中 $\gamma_1>0$ 可适当缩小。$d<h$ 的两份绝对积分仍各为 $O(E\sqrt h)$。

令 $P_{ij}(z)=2 z_i z_j-w_z\delta_{ij}$。有

$$
           w_z y_i-w_y z_i
                =\sum_j P_{ij}(z)(z_j-y_j)-z_i d^2 .
$$

采用[一次差记法](linear.md)，插入截断后的积分恰为

$$
 \sum_{j=1}^2 T_j(F,\chi_L^2 P_{ij}G)
                 +2\int k(y,z)\, Q(y,z)\,F_y G_z\,d\nu ,
                                                                    \tag{5}
$$

其中

$$
 Q(y,z)=\chi_L(z)(\chi_L(y)-\chi_L(z))
                    \sum_j P_{ij}(z)(z_j-y_j)
                       -\chi_L(y)\chi_L(z)z_i d^2 .
$$

此式先在 $d\ge h$ 且两半径有界处交换两位置，再按下列可积上盖传递。不能把原系数在全平面不加截断直接拆为这两种差，因为 $|z|\gg |y|$ 时两项都可多出一个半径因子。

对第一项，$\chi_L^2 P_{ij}G$ 在无权标记型中范数至多 $C L^C$，因系数及斜率有这个上盖。将[半阶稿一次差 (4)–(6)](half.md)中的 $\chi_L(z)z_i$ 全部换成 $\chi_L(z)^2 P_{ij}(z)$，正时间近似的所需精度及次数仍为固定幂。取该稿 (5) 的 $K=4$，用同一展开、[线性消去 (1)](linear.md)和近端 $C E\sqrt h$ 型估计，得上盖
$C L^C(1+E\sqrt h)+ C\sqrt E L^{-2}(1+\log(2/h))^{1+\beta_*}$。

在第二项先对 $Q$ 乘一枚 $\chi_{4L}(y)$。删去的部分满足 $|y|\ge4L$、$|z|\le2L$，故 $|Q|/\sqrt{w_yw_z}\le C d$，按可比半径和远端的上盖得 (4)。在 $d\le2/L$ 则有
$|Q|/\sqrt{w_yw_z}\le C d^2/R$，$R\asymp1+|y|\asymp1+|z|$。确实截断差多出 $d/L$，其非零时 $R\asymp L$。按可比半径的上盖多乘 $\ell$，该段全和为 $O(\sqrt E L^{-1}(1+\log L)^{\beta_*})$。因此可再乘[半阶稿](half.md)的开关 $\theta_L(d)$。所余系数是支在半径 $8L$ 内、距离至少 $1/L$、上确界和位置 Lipschitz 常数均按 $C L^C$ 支付的函数。该稿二次差展开只用这三条性质，仍可在 $L^2(\mu)$ 以误差 $L^{-1}$ 用记录乘子乘磁梯度的有限和展开。因此这项至多 $C L^C+C\sqrt E/L$。

合并上述估计，按[半阶稿收尾](half.md#收尾)取 $L=2E^\tau$，$\tau>0$ 足够小，$h=E^{-4}/L$，得到 (1)。将 (2) 右侧的绝对上盖与 (1) 或[物理导数谱尾 (1)](half.md)的二幂谱段范数相乘可和，正如[速度读数 (1)](current.md)。因此 (2) 可对 $J_j v,A v$ 作型配对。

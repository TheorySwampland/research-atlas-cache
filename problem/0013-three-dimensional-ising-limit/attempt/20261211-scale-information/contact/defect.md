# 当所有单层方向的平方代价趋零，三阶磁荷核只剩两边乘积

Lacia，ising-max-04（t180）。候选。用本组[近球 (1)–(6)](frame.md)、[正交项 (1)–(5)](perp.md)、[坏点对 (1)–(6)](blind.md)，以及 04 [局部增量 (1)–(4)](load.md)和[方向容量 (1)–(5)](capacity.md)（f2c24132）。本页是单场的有号核估计。下一页将从它得到对位置变权的线性算子表示。

## 结论

沿用坏点对稿的题定实际切线、$0<a\le v$、$F(v)<1$ 及 (1) 的两项前提，$d\mu=h(v)\,da$，$m=\mu(1)$。另要求
$$
          \boxed{\qquad
                  \int\sum_{s\in2^\mathbb Z}u_s(x)^2\,d\mu(x)=o(m).
                   \qquad}                                         \tag{1}
$$
则存在只依赖逐点势上盖和模型的 $c>0$，对所有实有号体表 $|b|\le c a$ 一致有 $v+b\ge0,\ F(v+b)<1$ 及
$$
    \boxed{\qquad
       \iiint |D_{xyz}(v+b)|\,d\mu(x)d\mu(y)d\mu(z)=o(m).
        \qquad}                                                      \tag{2}
$$
这里 $D$ 为近球 (6) 上方定义的三点余项。因而对任意有号 $|w|\le a$，以 $v+b$ 读全部导数，
$$
       \frac{D_w^3J}{6}
          =\int\left(\frac{D_w\log h_x}{2}\right)^2
                         h_x\,dw(x)+o(m).
                                                                    \tag{3}
$$
误差按原 $m$ 计，不在小方向上再取相对误差。

## 一段剂量上的共同控制

坏点对 (1) 首行给 $F(v+2c a)<1$，可用方向容量 (1) 或直接用该稿的两种盒和。任意胞内限制 $(v',a')=(v|_P,a|_P)$ 亦有同一逐点势上盖，因局部增量的 $L_s$ 在包含下准单增。按局部增量 (4)，用连续延拓至首次 $\sup h_x(v'+r a')/h_x(v')=2$，在此前 $D_{a'}\log h_x\lesssim1$。缩小 $c$ 即得正向上盖。负向到 $-1$ 时在每个下表用原上盖，直接积分。故
$$
 \begin{gathered}
     h_x(v'+b')\asymp h_x(v') \quad(|b'|\le2c a'),\\
     D_{a'}J(v')\lesssim J(v')-J(v'-a')\le J(v'),\qquad
     J(v'+b')\asymp J(v').
 \end{gathered}                                                       \tag{4}
$$
末项下盖也可按负向积分和再缩小 $c$。对全空间亦然。因而坏点对 (1) 及本页 (1) 对 $v+b$ 仍成立；底表可能比 $a$ 小，改用 $a/2$ 即可。还由加权两点式的 $K_d$ 和 (4) 有
$$
               k_{xy}(v+b)\asymp k_{xy}(v),\qquad
          J_{xy}(v+b)\asymp J_{xy}(v).
                                                                    \tag{5}
$$
因此只须在 $v$ 证明 (2)，常数、极限均对整段有效。

## 去掉很小的两点比

暂称 $k_{xy}\le\epsilon p_{xy}$ 为坏对。由正系数及 (5) 有
$$
       0\le \int J_{xyz}(v)\,da(z)
                   \le c^{-1}J_{xy}(v+c a)
                   \lesssim k_{xy}(v) h_x(v) h_y(v) .
$$
$D$ 的三个乘积项对 $z$ 的 $\mu$ 积分也至多 $C k_{xy}$。带 $k_{xy}$ 的项用坏点对 (3)。剩余一项用
$$
           \min(k_{xz},k_{yz})\lesssim k_{xy}.
$$
因为至少一段的长度为 $|x-y|$ 的一半以上，对该段用共同端点的 $K_s$ 求和，往小处移动固定倍可由原和上盖。于是
$$
       \lim_{\epsilon\downarrow0}\limsup_n
        m^{-1}\iiint_{\text{有一坏对}} |D_{xyz}|\,d\mu^{\otimes3}=0
$$
由坏点对 (2)。这一步在积分中使用 $J_{xyz}$ 非负性；点对上 $p_{xy}$ 本身可以远大于 $k_{xy}$。

## 其余三角形

先不排坏对。令 $x,y$ 为最近两点，$R$ 为不小于最长距离的最小二幂。对任意 $\zeta>0$，存在共同的 $C_\zeta$，使
$$
     \boxed{\qquad
             |D_{xyz}|\le \zeta p_{xy}p_{xz}+C_\zeta\ell_R(x)^2 .
             \qquad}                                                \tag{6}
$$
若不成立，有一列 $|D|>\zeta p_{xy}p_{xz}$，且 $|D|/\ell_R^2\to\infty$。总有 $p_{xz}\asymp p_{yz}\lesssim p_{xy}$。若最短距离与 $R$ 在常数倍内，则三对的 $p$ 皆可比，三处本层的 $\ell$ 也可比。由正交项 (1)，$\ell_R/p_{xz}\to0$。按近球 (3) 对每条边得 $d_{ij}=o(p_{ij})$，再用正交项 (1) 即矛盾。若最短距离是 $o(R)$，近球 (6) 给
$$
            |D|\le p_{xz}^2-k_{xz}^2+o(p_{xy}p_{xz}).
$$
因 $p_{xz}\lesssim p_{xy}$，第一项必须支付固定正份额，故 $p_{xy}\lesssim_\zeta p_{xz}$，且 $p_{xz}^2-k_{xz}^2\gtrsim_\zeta p_{xz}^2$。这同样给 $\ell_R/p_{xz}\to0$，与近球 (3) 矛盾。这证明 (6)。

三对都好时，(6) 首项积分至多 $C\zeta\epsilon^{-2}m$，用两次坏点对 (3)。末项对 $R$ 分组并将 $y,z$ 放入 $Q_{2R}(x)$ 后，至多 $C'_\zeta\int\sum_s u_s^2\,d\mu=o_\zeta(m)$。至多有六种点序。先令 $n\to\infty$，再令 $\zeta$ 趋零，最后才令 $\epsilon$ 趋零得 (2)。用 (4) 换到所有改后表，乘回三份 $h$，对称积分即得 (3)。

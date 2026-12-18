# 直线上所有低密度排名的零点

沿用[稀疏压强 (1)–(6)](digit-pressure.md)的记号和候选输入。写
$$
       c=2\Gamma_m A^2,\qquad d=\frac{\log m}{c},
              \qquad A=\lim_{R\to\infty}R^\Delta\sqrt{G(Re_1)}.
$$
$c,d$ 可取扩充值。$m^n$ 个指定站按[临界数字](digit.md)选取，支撑增长极快，观测只在一条坐标线上。$\tau_{n,l}$ 表磁矩母函数第 $l$ 个正虚零点的高度。

**结论。** 任意 $1\le l_n=o(m^n)$，包括固定排名，在扩充非负轴上均有
$$
   \boxed{\displaystyle
           \frac{\tau_{n,l_n}^{-2}}{\log(m^n/l_n)}
                        \longrightarrow\frac{2\Gamma_m A^2}{\log m}.}   \tag{1}
$$
因此有限非零振幅时，在对数相对排名上，每档的倒根平方消耗同样多。这里不要求隐含的子层数与 $n$ 成固定比例。选站需要 $\Delta$，排名不需要其它未知输入。

## 有限表的尾

令 $x\to\infty$，$\mu_n=m^{-n}\sum_l\lambda_{l,n}\delta_{\lambda_{l,n}}$，$\lambda_{l,n}=\tau_{n,l}^{-2}$。对 $n=\infty$ 用[压强稿末节](digit-pressure.md)的弱极限。只要 $x/n$ 有界，且 $0<c<\infty$ 时另有 $\limsup x/n<c$，就有
$$
        \boxed{\displaystyle
         \frac1x\log\mu_n([x,\infty))\longrightarrow-d.}            \tag{2}
$$
空集质量取对数负无穷。对所有有限表，上盖部分无需 $x/n$ 的约束。确实，各阶矩均不超过极限矩，故任何 $u<d$、$u\ge0$ 有统一的 $e^{u x}$ 积分上盖。当 $c=0$ 时已足够。当 $d=0$ 时用总质量有界。

若 $0<c<\infty$，沿[压强稿 (7)](digit-pressure.md)的同一证明作矩倾斜。取固定充分小的 $\eta>0$ 和 $k=\lceil d x/(1-\eta)\rceil$，则 $k/(\log m)<n$ 且比例有固定余量。因此用到的三个整数阶 $p$ 均可在 $p/(\log m)$ 附近取到完整最大值，其中 $p$ 为 $k+1$ 或 $\lfloor(1\pm\epsilon)k\rfloor+1$，$\epsilon$ 再取小。由[该稿 (5)](digit-pressure.md)，
$$
                  \log M_{p,n}=p\log(p/(ed))+o(p).
$$
所以同一倾斜下 $y d/k$ 一致趋于一，由该稿的区间下盖即得 (2)。

## 振幅趋无穷时

此时 $B_j/j\to\infty$。需要控制大的 $B_j$ 会不会仅来自极少数极端零点。记 $F_j=\log(B_j/j)$。存在 $0<\zeta<1$ 和 $C<\infty$，使所有 $i\ge j$ 充分大时
$$
         0<F_j=o(j),\qquad
                       F_i\le C(i/j)^{1-\zeta} F_j .                \tag{3}
$$
为证，令 $a(t)=\log(e^{\Delta t}g(e^t))$。由[截距稿 (4) 之后](intercept.md)，在此支 $a$ 最终严格递增至无穷并且 $t a'(t)/a(t)\to1-\rho$，某个 $\rho>0$。因此 $a(u)/a(t)\le(u/t)^{1-\zeta}$，$u\ge t$ 充分大，取 $\zeta<\min(\rho,1)$。由 $a_j=\exp(a(j\log b)+o(1))$，在 $H_j$ 中用全体的上盖与最后一半的下盖，得 $F_j\asymp a(j\log b)$。于是有 (3)。这里仅用粗的单侧上幂；可能的慢对数因子仍保留。

给定足够小的常数 $\varepsilon>0$，令 $j=\lfloor\varepsilon x\rfloor\le n$。设 $K>4(1+\log m)$，取
$$
                       p=\left\lceil K j/F_j\right\rceil .
$$
$p\to\infty$ 且 $p=o(j)$。按[压强稿 (4)](digit-pressure.md)和[首个零点](edge-zero.md)，
$$
  \log\int(y/x)^p d\mu_n(y)
    \ \ge\ -j\log m+(p+1)\log\lambda_{1,j}-p\log x
    \ \ge\ j
$$
对 $x$ 充分大成立。确实 $\log(\lambda_{1,j}/x)=F_j+\log\varepsilon+o(1)$，按每个固定 $\varepsilon$ 送 $x$ 至无穷。反面有常数 $C_1$ 与 $\varepsilon$ 无关使
$$
                       \log\int(y/x)^{2p}d\mu_n(y)\le C_1j .         \tag{4}
$$
用压强稿 (4) 的上盖，固定其中的膨胀比为二。$i\le j$ 部分以 $B_j$ 上盖，取 $\varepsilon<1$，其对数至多 $C j$。对 $i\ge j$，置 $r=i/j$。因
$$
        \log((K_0+2B_i)/x)
                 \le C_2+\log r+C_2 r^{1-\zeta} F_j ,
$$
将 $m^{-i}$ 和指数 $2p+1$ 一并计算后，每项对数至多
$$
       \log x+C_3 j(1+\log r+r^{1-\zeta})-i\log m
                                \le C_4 j-\tfrac12 i\log m .
$$
固定倍数及前因子 $p$ 可吸收，故 (4) 成立。首个积分在 $y<x$ 处至多为总质量，余下部分用 Cauchy 得 $\mu_n([x,\infty))\ge e^{-C_5j}$。先对每个固定 $\varepsilon$，再令其趋零，得 (2) 中 $d=0$ 的情形。这里也补出无限表的全尾极限，不只是一列上的下盖。

## 从带权测度到排名

对有限 $n$ 令 $D_n(x)=m^{-n}\#\{l:\lambda_{l,n}\ge x\}$。对任一固定整数 $p>1$，
$$
          x D_n(x)\le\mu_n([x,\infty))
                            \le M_p^{1/p} D_n(x)^{1-1/p}.
$$
因而 (2) 的结论对 $D_n(x)$ 也成立，先固定 $p$ 再送 $p\to\infty$。上盖仍可不受 $x/n$ 约束。令 $u_n=\log(m^n/l_n)\to\infty$。对 $0<c<\infty$，取 $x=(1\pm\eta)u_n/d$。较小阈值满足所要求的上限 $x/n\le(1-\eta)c$，较大的只用上盖。于是两处的个数分别大于和小于 $l_n$，得 (1)。若 $c=0$，任意 $x=\eta u_n$ 都给上盖；若 $c=\infty$，任意 $x=K u_n$ 都给下盖。故扩充两端也成立。

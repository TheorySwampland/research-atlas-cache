# 零质量射线上的各阶角行

固定一枚实际切线，保留[最高角稿 (1)–(4)](ladder.md)的逐门槛有限时间轴宽，特别二点 $K(t)=t^{-a}$，$a=2d$，$\delta=d-1/2\in(0,1/4)$。仍用 02 [全角 Hankel (3)][hankel]与[反演角矩 (5)–(7)][turn]。令 $j\ge0$ 为总次数，$|m|\le j$ 为普通角频率，$p_j=2(a+2j)$。正质量仍记 $M$。

## 一致估计

<!-- dag
id: mirror-angular-mode
claim: 在逐门槛时间轴有限宽下，单磁投影在速度圆边界的 E 的 j 次系数有绝对角频率至多 j。其第 m 行在 Z 不超过 r 的共同带上，平方范数除以 r 的 2(a+2j) 次幂、(j+1) 的负 1−3δ 次幂和两枚 (j±m) 阶乘的逆平方后，有全角一致正下界，上界至多为正紧段常数乘 (j+1) 的 3δ 次幂。仍未证明实际时间宽。
use: [mirror-angular-charge, ../../20261211-ising-c4-02-entropy/front/hankel.md, ../traceprobe/turn.md#相邻角阶的两个酉]
-->

对于共同有限带内 $v$，用[最高角稿](ladder.md)的整展开取
$$
    [E^j](\Pi_\sigma v)(E,\cos\theta,\sin\theta)
                   =\sum_{m=-j}^j c_{j,m}(v)e^{im\theta}.
$$
括号中的后两坐标为速度。这里是先取 Taylor 系数再到速度单位圆读数，**没有**在物理质量零壳取投影。令 $C_{j,m}(r)$ 表 $c_{j,m}$ 在 $Z\le r$ 上的 Riesz 向量。最高一行 $C_{j,j}(r)$ 正是[最高角稿](ladder.md)的 $C_j(r)$。写
$$
   B_{j,m}=\frac{(j+1)^{-1-3\delta}}
                    {((j-m)!(j+m)!)^2},\qquad
   N_{j,m}(r)=\|C_{j,m}(r)\|^2 .
$$
在任一正紧段 $I$ 上有
$$
     \boxed{\qquad
      c_a B_{j,m} r^{p_j} \le N_{j,m}(r)
             \le C_I (j+1)^{3\delta} B_{j,m} r^{p_j} .
           \qquad}                                                   \tag{1}
$$
两个常数不依赖 $m,j$，$C_I$ 可依赖切线。

### 从质量对角到全条射线

记 $l=|m|$。如[最高角稿](ladder.md#对角质量的读法)，取稍大门槛的轴宽 $R$，在第 $m$ 行写
$$
  \Pi_\sigma v=e^{im\phi}(E^2-M^2)^{l/2} F(M,E)
$$
只读这一行。$F$ 二元整，增长型由 $R$ 控制。置
$$
     G(M,x)=x^l F(M,M+x),\qquad x\ge0 .
$$
02 的最高 Hankel 行给几乎处处 $M>0$ 上，$G(M,\cdot)$ 关于 $x$ 是阶 $2l$、支在 $[0,r^2]$ 的 Hankel 带函数，且
$$
     \int_0^\infty\|G(M,\cdot)\|_{L^2(dx)}^2 M^{a-2} dM
                                                 \le C_a\|v\|^2 .
$$
另一方面 $G(s^2,x)$ 关于 $s$ 是型至多 $C_a\sqrt R$ 的整函数。对固定 $x$ 只需控制型，前置常数可依赖 $x,l$。照[最高角稿 (4)](ladder.md)乘 $\operatorname{sinc}(\sqrt R s)$ 再作二次 Paley–Wiener，零点评价在此带上有同一有界积分核。因此
$$
   G(0,\cdot)\ \text{仍在第 }2l\text{ 阶同一 Hankel 带内},\qquad
    \|G(0,\cdot)\|_{L^2(dx)}^2\le C_a R^{a-1}\|v\|^2 .               \tag{2}
$$
具体可用 Fourier 侧在 $[-C'_a\sqrt R,C'_a\sqrt R]$ 上恒一的一枚光滑紧支窗，逆变换与乘过正弦窗的函数配对。核与 $M^{a-2}dM$ 的对偶二次界由该稿 (4) 同一 Cauchy 给出。积分在 $L^2(dx)$ 中取，Hankel 带闭，Fubini 与逐 $x$ 评价识别该积分。

于是按 $J_{2l}(2\sqrt{h x})$ 的幂级数取 $x^j$ 项，
$$
   |c_{j,m}(v)|\le
     C_a R^{(a-1)/2}
       \frac{r^{2j+1}}{(j-l)!(j+l)!\sqrt{2j+1}}\|v\| .
$$
这给 (1) 上盖。

### 比较 Kelvin 的正交层

写 $\mu=\sqrt{1-|\omega|^2}$，$x=\mu^2$，角测度为
$\delta x^{\delta-1}dx\,d\phi/(2\pi)$。在第 $m$ 行取正交归一角多项式
$$
       Y_{b,m}=(1-x)^{l/2}e^{im\phi}c_{b,m}
                         P_b^{(\delta-1,l)}(1-2x),\qquad b\ge0 .
$$
这是总角多项式第 $h=l+2b$ 层，$P_b$ 用通常 Jacobi 归一。由 Jacobi 正交范数与端点值，
$$
 \begin{aligned}
  Q_{b,m}:=|Y_{b,m}(x=0)|^2
      &=\frac{2b+l+\delta}{\delta\,\Gamma(\delta)^2}
                \frac{\Gamma(b+\delta)\Gamma(b+l+\delta)}
                            {b!\,\Gamma(b+l+1)}\\
      &\asymp (b+1)^{\delta-1}(b+l+1)^\delta .
 \end{aligned}                                                       \tag{3}
$$
也可用 $b! x^{\delta-1}(1-x)^l P_b^{(\delta-1,l)}(1-2x)
=\partial_x^b[x^{b+\delta-1}(1-x)^{b+l}]$，取最低次得端点，分部 $b$ 次再用最高项得平方范数。

对 $h\le j$，在该角层取 $\mathsf I[Y_{b,m}g(E)]$，$g$ 支于 $E\le r^2$。这些波属于所需共同带，见[最高角稿的比较下盖](ladder.md#比较带的下盖)。由[角矩 (5)][turn]的 Laplace 公式比较 $j-h$ 阶余项，$c_{j,m}$ 在此子空间上的取值是模为 $\sqrt{Q_{b,m}}$ 的固定因子乘
$$
           \int_0^{r^2}
             \frac{E^{a+j-1} g(E)}
                              {(j-h)!\,\Gamma(a+j+h)}\,dE .
$$
将彼此正交的角层加起来，
$$
     N_{j,m}(r)\ \ge\
      \frac{\Gamma(a)r^{p_j}}{a+2j}
       \sum_{l+2b\le j}
        \frac{Q_{b,m}}{(j-l-2b)!^2\,\Gamma(a+j+l+2b)^2} .           \tag{4}
$$

当 $l>j/2$ 时只取 $b=0$，$Q_{0,m}\gtrsim(j+1)^\delta$。当 $l\le j/2$ 且 $j\ge1$ 时，取
$0\le b\le B=\lfloor j/(16(l+\sqrt j))\rfloor$。在此段
$$
     \frac{(j-l-2b)!(j+l+2b)!}{(j-l)!(j+l)!}\le C ,
$$
因为取对数后至多 $C b(l+b)/j$。又由 (3)
$\sum_{b=0}^B Q_{b,m}\gtrsim ((B+1)(l+B+1))^\delta\gtrsim j^\delta$，可只加上半段。每一行的 $\Gamma(a+j+h)/(j+h)!$ 至多 $C_a(j+1)^{2\delta}$。代入 (4)，再纳入 $j=0$，得 (1) 下盖。

[hankel]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[turn]: ../traceprobe/turn.md

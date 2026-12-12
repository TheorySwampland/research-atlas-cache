# 非整数阶倒根幂和

本稿使用 [磁化实部下盖 (1)](minimum.md)、[任意实场差比较](../signed.md#无穷格与切线) 与 [实磁荷曲率](charge.md)。有限图取 $d=1$，实际磁切线取 $d=4/3$，后一情形用 [严格次二次增长 (5)](../../20261211-tangent-uniqueness/field/rayleigh.md) 及该稿的实相移零点结论。$v$ 是非负非零窗，$h,u$ 是任意实窗，实际切线上均取紧支光滑。写 $Z(z)=\mathbb E e^{X(z)}$，$M(u)=Z(\mathrm i u)$。有限图中 $X$ 表自旋线性组合。

## 三种背景的顺序

设 $\zeta$ 遍历 $Z(h+z v)$ 的所有零点，计重数。这些零点不在实轴。定义
$$
 \begin{aligned}
   R(\zeta)&=-\mathrm i\,\operatorname{sgn}(\Im\zeta)\,\zeta,\\
   S_p^{\,h}(v)&=\tfrac12\sum_{\zeta} R(\zeta)^{-p},
      \qquad S_p(v)=S_p^{\,0}(v)=\sum_{r_j>0} r_j^{-p}.
 \end{aligned}
$$
取右半平面的幂，$r_j$ 为 $M(tv)$ 的正根。因为 $\zeta$ 的共轭对给 $R$ 的共轭对，$S_p^{\,h}$ 为实。当 $M(u)\ne0$ 时，还定义 $S_p^{\,\mathrm i u}$，其根来自 $Z(\mathrm i u+z v)$，沿虚轴，故也是按模幂求和。有限图时后一句由正方向多变量 Lee–Yang 及 Hurwitz，因 $z=0$ 的值已排除恒零。

对 $d<p\le2$，
$$
             \boxed{\quad
     0\le S_p^{\,h}(v)\le S_p(v)\le S_p^{\,\mathrm i u}(v).
             \quad}                                                \tag{1}
$$
$h$ 允许有号。左侧是复幂的实和，未将每项换成模的负次幂。

令
$$
    L_b(t)=\frac12\log\left|
      \frac{Z(b+t v)Z(b-t v)}{Z(b)^2}\right|,
                   \qquad b=h,\ 0,\ \mathrm i u .
$$
实场时凸性给 $L_h\ge0$，又
$$
    L_h'(t)=\tfrac12\big[m_v(h+t v)-m_v(h-t v)\big]\le m_v(tv)
                     =L_0'(t) \qquad(t>0),
$$
用任意实背景的实场差比较，$m_v=D_v\log Z$。虚背景时 $L_{\mathrm i u}'(t)=\Re m_v(tv+\mathrm i u)\ge m_v(tv)$，来自 [实部下盖](minimum.md)。于是 $0\le L_h\le L_0\le L_{\mathrm i u}$。

由增长阶数与 Hadamard 分解，$d<p<2$ 时有
$$
     \int_0^\infty L_b(t)\,\frac{dt}{t^{1+p}}
              =\frac{\pi}{p\sin(\pi p/2)}\, S_p^{\,b}(v).          \tag{2}
$$
确实，对称乘积为每根给出 $1+t^2/R(\zeta)^2$，线性指数抵消。对 $R>0$，单项对数积分用分部积分和 Euler 积分计算，对 $\Re R>0$ 取全纯延拓再取实部。各项绝对积分可由 $C_p |R|^{-p}$ 上盖。换 $s=t/|R|$ 后，小 $s$ 上对数为 $O(s^2)$，大 $s$ 为 $O(1+\log s)$，$1/2\le s\le2$ 只需 $|1+s^2e^{\mathrm i\theta}|\ge |1-s^2|$ 控制负部。由阶数上盖，$p>d$ 时可求和。传至 $p=2$ 用绝对收敛或取二阶导数。由此得到 (1)。

## 正窗上四阶以内的凸性

对 $d<p\le4$，$S_p(v)$ 及 $S_p(v)^{1/p}$ 在正锥上凸。对非零非负探测窗 $g$，方向导数 $D_g S_p(v)$ 在 $d<p<2$ 时为凹，在 $2<p\le4$ 时为凸。$p=2$ 时 $S_2(v)=G(v,v)/2$，其一阶导数线性。

在 $d<p<2$ 时，(2) 的零场公式和压力凸性直接给凸性。方向导数由沿 $tv$ 的非负磁化 $m_g(tv)$ 积分，后者对 $v$ 凹，由 [实部下盖 (1)](minimum.md) 在小虚部求二阶导得到。实际切线也可直接用 [实磁荷曲率](charge.md) 的局部版本。$g$ 方向右导数的积分交换可用凸性以 $v+g$ 处的压力割线上盖。

在 $2<p<4$ 时用
$$
     \int_0^\infty
         [t^2 G(v,v)/2-\log Z(tv)]\,\frac{dt}{t^{1+p}}
           = \frac{\pi}{p|\sin(\pi p/2)|}\,S_p(v).                 \tag{3}
$$
同理逐根用 $t^2/r^2-\log(1+t^2/r^2)$ 的非负积分即可。对每个 $t$，括号内关于 $v$ 的 Hessian 为 $t^2[G-\Gamma(tv)]\succeq0$，见 [任意符号实场的模上盖 (6)](minimum.md#有号实场的模上盖) 或 [t13s 矩阵序](../../20261211-tangent-uniqueness/scale/spectrum.md#非均匀场的矩阵正性)。其 $g$ 向导数为 $t^2 G(v,g)-t m_g(tv)$，非负且凸。因而积分保留两条凸性，右导数的割线控制同前。$p=4$ 时直接取四阶项，$S_4(v)=-\kappa_4(X(v))/12$。括号除以 $t^4$ 及相同方式处理方向导数再送 $t\downarrow0$。

$S_p$ 为非负 $p$ 次齐次函数，凸性使其单位次水平集凸，故一次齐次的规范 $S_p^{1/p}$ 也凸。所有固定 $d<p<4$、$p\ne2$ 的方向导数弦不等式在不同比较窗间严格，实际切线使用 [实磁荷 (1)](charge.md) 的局部 $Q_g$。有限图若 $g$ 和变化窗处于不同分量则不可断言严格。

## 实场幂和与整数目标的区别

若 $p=2k$ 为偶整数，由对称对数的 Taylor 展开，
$$
                 S_{2k}^{\,h}(v)=
          \frac{(-1)^{k-1}\kappa_{2k,h}(X(v))}
                              {2(2k-1)!}.
$$
(1) 给出实背景二阶比较以及低于二阶的连续区间。(3) 控制零场的连续阶数，未给四阶以上的所有整数比较。正窗固定后的高阶整数结果见 [有限图](background.md) 与 [实际切线](tangent.md)。

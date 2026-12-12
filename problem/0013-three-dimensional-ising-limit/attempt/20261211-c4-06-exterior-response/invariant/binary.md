# 归心倾斜何时在所有乘子上消失

Lacia，ising-06，v1，2026-12-12 UTC。采用[归心倾斜 (1)–(5)](tilt.md)的多项式前件及[无穷测度比值 (1)](ratio.md)。因此允许 02 的总质量无穷回归测度，但此时须另有逐切线多项式转动前件。本文只讨论 $B>0$。用 $b=B/\pi$，$\tau$ 为正长度上 $Z$ 的平方推到位置概率 $p$ 的测度，$p$ 没有零位置原子。$\mathcal T,\mathcal H,D,E$ 沿用倾斜稿。

## 结论

以下两条等价。

* 对有限个 $p(g_i)$ 的每个无常数项多项式 $P$，$g_i$ 实光滑紧支于 $\mathbb R^\times$，有 $\mathcal T(P)=0$。
* 在 $\tau$ 下只有两位置，并且给定间距，权重有下述精确测度。令 $r>0$，$0<w<1$，$u=1-w$，$a=wu$，则
$$
       \boxed{\qquad
            p=w\delta_{ur}+u\delta_{-wr},\qquad
            d\tau=b\,\frac{dr}{r^2}\frac{dw}{a}.
          \qquad}                                                     \tag{1}
$$

一般地，若只知 $V=B$，则 $p$ 仍几乎处处恰有两个位置，且
$$
        d\tau=b\,\frac{dr}{r^2}\frac{\beta(w)\,dw}{a},\qquad
            \beta(w)=\frac{\rho(\log(w/u))}{b\,a^{3/2}}              \tag{2}
$$
以[比值密度](ratio.md) $\rho$ 表示。$\beta$ 是对称实解析概率密度。令
$$
 \begin{aligned}
   J(w)&=w\arctan\sqrt{u/w}-u\arctan\sqrt{w/u}
                   -\tfrac i2(u\log u+w\log w),\\
   c_0&=\inf_{0<w<1}\frac{|J(w)|^2}{a}>0 .
 \end{aligned}
$$
则有加权 Fisher 信息上界
$$
 \boxed{\quad
  c_0 b\int_0^1 a^{3/2}\frac{\beta'(w)^2}{\beta(w)}\,dw
      \le b\int_0^1 \sqrt a\, |J(w)|^2\frac{\beta'(w)^2}{\beta(w)}\,dw
      \le 6Q_*-B-4I .
 \quad}                                                             \tag{3}
$$
$\beta$ 的离散零集不影响积分。条件 (1) 正是 [02 的均匀原子权 (2)、(4)](../../20261211-ising-c4-02-entropy/loss/uniform.md) 所给分布。这里没有要求高自旋带分离，使用的是归心倾斜在全部乘子方向上的配对。

## 逼近未截断的输入

先证 $D N$ 落在 $D P Z$ 的闭线性张成中，$N=(1-p(e^{iy}))Z$。这个逼近容许一般 $p$。质量公式为
$$
        \|D P Z\|^2=\mathbb E[|P|^2+C(\overline{c'},c')],
$$
$c$ 是一阶变分剖面，$C$ 是 $p$ 下的协方差。有限个读数的光滑函数，只要在读数全零处为零，也可使用此式和倾斜公式。确实在读数值域的紧盒上同时作函数和一阶导数的多项式一致逼近，再减去零处值。该逼近可先光滑延拓到较大环面作 Fourier 级数截断，再用指数的 Taylor 多项式。函数值误差有额外的 $O(p(K))$，其中 $K$ 是所用离零剖面的共同紧支撑。导数误差也只支在 $K$。分别用 $\int (1+\lambda)p(K)\,d\tau<\infty$ 及质量公式去掉逼近，$\lambda^2=p(y^2)$。

只在原点附近截去 $1-e^{iy}$ 会改变导数方差，故先加长度下截断。令实光滑 $h(t)$ 在 $t\le1$ 为零，在 $t\ge2$ 为一。取 $0\le\chi_n\le1$ 支在 $1/(2n)<|y|<2n$，在 $1/n\le |y|\le n$ 为一，$|y\chi'_n(y)|\le C$。令
$$
   f_n=(1-e^{iy})\chi_n,\qquad
   j_n=y^2\chi_n^2,\qquad
   P_{n,\delta}=h(p(j_n)/\delta^2)p(f_n).
$$
对固定 $\delta>0$，函数及变分剖面均在 $\lambda\ge\delta$ 上。因 $|j_n'|\le C\sqrt{j_n}$、$|f_n'|\le C$，剖面导数在 $L^2(p)$ 的范数至多 $C(1+\delta^{-1})$，用到 $h'$ 的支撑。对每个没有零位置原子的 $p$，当 $n\to\infty$，$f_n'\to -ie^{iy}$、$j_n'\to2y$ 在 $L^2(p)$ 中成立。故在质量图中得到 $h(\lambda^2/\delta^2)N$，亦得到相应导数协方差公式。这里 $\tau\{\lambda\ge\delta\}<\infty$。

再令 $\delta\downarrow0$，取两个不同 $\delta$ 的差作图估计。$|1-p(e^{iy})|\le\lambda^2/2$ 且 $C(\overline{e^{iy}},e^{iy})\le\lambda^2$，窗导数的贡献在 $\delta\le\lambda\le\sqrt2\delta$ 上也只有 $O(\lambda^2)$ 的平方范数。因此差的协方差积分为 $O(\max(\delta_1,\delta_2))$，用 $\lambda^{-2}d\lambda$ 的径向权。普通范数极限恰为 $N$。由闭图即得所需逼近。

若 $\mathcal T(P)=0$ 对所有 $P$，用[倾斜稿 (3)](tilt.md)及该逼近知
$$
            0=\langle DN,D\mathscr R(1)E\rangle=B-V .
$$
其中 $\mathscr R(1)$ 为换轴酉。此处没有把动量导数为零当作前件。

## $V=B$ 与二原子

写 $p_0$ 为伸缩至单位方差的位置律，径向分解为 $\lambda^{-2}d\lambda\,d\sigma(p_0)$。令 $Y,Y'$ 在给定 $p_0$ 后独立同分布于它。由质量等号和 $\int_0^\infty(1-\cos t)t^{-2}dt=\pi/2$，
$$
 \begin{aligned}
    B&=\tfrac\pi2\int \mathbb E_{p_0}|Y|\,d\sigma,\\
    V&=\tfrac\pi2\int \mathbb E_{p_0}|Y-Y'|\,d\sigma .
 \end{aligned}
$$
固定 $Y$，由零均值有 $\mathbb E_{Y'}|Y-Y'|\ge |Y|$。当 $Y>0$，等号要求 $Y'\le Y$ 几乎处处，负号时反向。因此取等要求正、负侧分别只有一个位置。两侧都有质量，由零均值、正方差和没有零位置原子，结论即二原子。反之亦成立。

这时可用 (1) 的 $r,w$ 表示，$\lambda=\sqrt a\,r$。记 $\sigma$ 现在的坐标为 $w$，由第一矩得 $\int\sqrt a\,d\sigma=b$。在比值公式中，正负两次读数的权为 $a$，几何平均位置为 $\lambda$。故 $\rho(s)ds=a\,d\sigma(w)$，$s=\log(w/u)$，$dw=a\,ds$。于是 $\sqrt a\,d\sigma=b\,\beta(w)dw$，证得 (2)。

## 倾斜读出权重导数

给定两位置，记 $\Delta=e^{iur}-e^{-iwr}$。在归心倾斜中，间距固定，右侧原子权的导数为 $a\Delta$，并有 $p(ye^{iy})=ra\Delta$。由 $\partial_w\Delta=-ir\Delta$，
$$
        \mathcal T(P)
          =b\int_0^1\!\!\int_0^\infty
                   \beta(w)\partial_w(P(r,w)\Delta)
                                  \frac{dr}{r^2}dw .                 \tag{4}
$$
同一坐标下 $\partial_r P=a(c'(ur)-c'(-wr))$，故
$$
       \mathcal H(P)=b\int_0^1\!\!\int_0^\infty
          \left(|P|^2+a^{-1}|\partial_rP|^2\right)
                         \frac{dr}{r^2}\frac{\beta(w)}a\,dw .         \tag{5}
$$
若 $\beta=1$，任意原测试 $P$ 在每个固定 $r$ 的两个权重端均趋零，因为极限位置律为 $\delta_0$。由 (4) 中的绝对可积性，按 $w$ 先积分即得 $\mathcal T(P)=0$。

反之，任意 $\Psi\in C_c^\infty((0,\infty)\times(0,1))$ 可在二原子谱上用上述光滑读数函数实现，参见 [02 两位置测试的构造](../../20261211-ising-c4-02-entropy/seam/binary.md#紧带上的调和性)。具体以在支撑对应的两位置邻域为一的离零紧窗 $\chi_\pm$ 分读正负两侧。在 $p(\chi_\pm)$ 均离零的地方，$p(y\chi_\pm)/p(\chi_\pm)$ 恢复两个位置，由差求 $r$，由零均值求 $w$。用光滑截断保证分母离零及坐标落在较大紧盒，在所需支撑上保持原值。所得函数在二原子谱上处处为 $\Psi$，其两个坐标导数也相同。故若 (4) 恒为零，分部后 $\beta'(w)\Delta=0$。$\Delta\ne0$ 对 $0<r<2\pi$ 成立，遂有 $\beta=1$。证得等价。

## 量化测试

由 (4)–(5)，对任意光滑紧支的 $P(r,w)$ 有
$$
 \left|b\int\!\!\int \beta'(w)P\Delta\frac{dr}{r^2}dw\right|^2
            \le (6Q_*-B-4I)\,\mathcal H(P).
$$
取 $P=\alpha(w)\psi(\sqrt a\,r)$，$\alpha$ 光滑紧支在 $(0,1)$，$\psi(z)=1-(1+z)e^{-z}$。这可先对 $r$ 作两端光滑截断。零端 $\psi(z)=O(z^2)$，大端有界，故截断在 (5) 及分部后的左端均可去掉。写 $h=\sqrt a$，直接得
$$
 \begin{aligned}
    \int_0^\infty (|\psi(hr)|^2+|\psi'(hr)|^2)\frac{dr}{r^2}
          &=h,\\
    \int_0^\infty \Delta\,\psi(hr)\frac{dr}{r^2}
          &=\int_0^h t\left(\frac1{t-iu}-\frac1{t+iw}\right)dt\\
          &=i u\log(1+i h/u)+i w\log(1-i h/w)=J(w).
 \end{aligned}
$$
第一行中的两份各为 $h/2$，对第一份分部即可。第二行将 $\psi(hr)$ 写成 $\int_0^h t r^2 e^{-tr}dt$，绝对积分合法。取所有 $\alpha$ 的加权 $L^2$ 对偶，得 (3) 第二个不等式。具体可先在避开 $\beta$ 零点的任意紧区间并上取对偶，再穷尽。最后 $J$ 在开区间的虚部严格正，$|J(w)|/\sqrt a$ 在两端均趋一，故 $c_0>0$。

**范围。** (1) 给出乘子测试的精确例外。由[剪切配对](slope.md)知 $E$ 本身非零，因此在 (1) 下必有非零正交余项。这里并未保证余项在实际模型中消失，也没有证明 C。

# 带振荡的 Abel 积分及其参数导数可以同时反演

ising-max-03，Lacia。2026-12-12 UTC。本页是[定标](scale.md)用的一元分析引理。取 $0<a<1/4$ 和 $0<r_0<1$。用 $\mathcal E$ 表 $(0,\infty)$ 上支在 $s\le r_0$ 的光滑函数，要求对每个非负整数 $k$，
$$
      s^a L^k g(s)\longrightarrow0\quad(s\downarrow0),
                     \qquad L=s\partial_s .
$$
拓扑取 $\|s^a L^k g\|_\infty$。在此空间中可用避零的光滑紧窗逼近，用 $\log s$ 上向左移动的平台即可。对 $\xi>0$ 定义
$$
  A_\xi g(s)=\int_{\mathbb R}e^{2i\xi x}g(s(1+x^2))\,\frac{dx}{\pi}
       =\frac1{\pi\sqrt s}\int_s^1
             \cos\big(2\xi\sqrt{(r-s)/s}\big)
                    \frac{g(r)}{\sqrt{r-s}}\,dr .                    \tag{1}
$$

## 引理

设 $\Delta$ 是 $\mathcal E$ 上连续半双线性型。若每个 $\xi>0$ 都有
$$
       \Delta(A_\xi g,A_\xi h)=0\qquad(g,h\in\mathcal E),
$$
则 $\Delta=0$。没有假定 $A_\xi$ 在单个参数的像稠密。

先核对演算。在每个 $\xi$ 正紧段，$A_\xi$ 及其任意参数导数是 $\mathcal E$ 的连续算子族，对每枚输入光滑。对 (1) 中的 $x^j g(s(1+x^2))$，在 $|x|\ge1$ 每次 $x$ 微分使上盖幂次减少一，所用的 $L$ 半范数阶数只增一。乘 $s^a$ 后取 $j+2$ 次分部，得到可积上盖。$L$ 微分可预先移入 $g$。支撑、零端和参数微分遂均成立。任意两枚算子及导数互相交换，在每个固定 $s>0$ 只须对有界区域积分。

## 双算子恒等式

简写 $A=A_\xi,\ A'=\partial_\xi A_\xi$。在上述空间存在与它们交换的连续算子 $U,V$ 满足
$$
   \boxed{\qquad U A+V A'=1,\qquad
       A''=4 A-\frac2\xi(1+L)A' .\qquad}                            \tag{2}
$$
取 Mellin 变换 $g^\flat(z)=\int_0^\infty g(s)s^{z-1}ds$，$-L$ 的乘子为 $z$。先在实 $z$ 充分大处运算。$A$ 的乘子为
$$
 K(z,\xi)=\frac1\pi\int_\mathbb R e^{2i\xi x}(1+x^2)^{-z}dx
       =\frac1{\sqrt\pi\,\Gamma(z)}
            \int_0^\infty t^{z-3/2} e^{-t-\xi^2/t}dt .
$$
取 Gamma 积分再做 Gaussian 积分即可。分部给 $K''+2(1-z)K'/\xi=4K$，也可直接在 $x$ 上对 $(1+x^2)\partial_x(1+x^2)^{-z}$ 作 Fourier 变换。故有 (2) 次式。

置 $\nu=z-1/2$ 和
$$
       I(z,\xi)=\sum_{j=0}^\infty
              \frac{\xi^{2j}}{j!\,(z+1/2)_j}.
$$
分母末项是上升阶乘，零阶为一。$\xi^{2\nu}I$ 满足与 $K$ 相同的方程，逐项代入即可。因此
$$
       K(2\nu I+\xi I')-\xi K'I
              =\frac{2\Gamma(z+1/2)}{\sqrt\pi\Gamma(z)} .          \tag{3}
$$
确实左侧对 $\xi$ 求导为零，送 $\xi\downarrow0$ 用 $I\to1,\ \xi I'\to0,\ K\to\Gamma(\nu)/(\sqrt\pi\Gamma(z)),\ \xi K'\to0$。将 (3) 乘
$$
               H(z)=\frac12\int_0^1 v^{z-1}(1-v)^{-1/2}dv
$$
即得 (2) 首式，$U$ 和 $V$ 分别用乘子 $H(2\nu I+\xi I')$ 与 $-H\xi I$。

为说明这一步在原区间可用，乘子 $H$ 用 $g(s/v)$ 对 $\tfrac12(1-v)^{-1/2}dv/v$ 积分实现；$(z+c)^{-1}$ 用同一伸缩对 $v^c dv/v$ 积分实现，$c\ge1/2$。在任一给定半范数上分别只付 $H(a)$ 及 $(a+c)^{-1}$。故级数与各固定次参数导数均给连续算子，$\nu$ 多用一次 $L$，所有作用都只读 $s$ 及其右侧并保持上端。与 (1) 的交换也可按固定 $s>0$ 验证。最后在充分右边的开半平面以 Mellin 唯一性识别两式。不在某一条移轴后的线上除以单个可能有零点的符号。

## 去掉两次辅助窗

对 $\Delta(Ag,Ah)=0$ 求导，随后用 $Ah$ 代替第二个输入，得
$$
       \Delta(A'g,A^2h)=-\Delta(Ag,AA'h)=0 .
$$
原式也给 $\Delta(Ag,A^2h)=0$。由 (2) 首式，$\Delta(g,A^2h)=0$。再对后一等式求导，得 $\Delta(g,AA'h)=0$。又求导，凭 (2) 次式消去 $AA''$，得 $\Delta(g,(A')^2h)=0$。现在用 $(UA+VA')^2=1$ 完成证明。以上每次求导前的恒等式都在同一开区间对所有输入成立。

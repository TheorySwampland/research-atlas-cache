# 逐纤维余项随热参数的严格耗散

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限自由态的任一实际磁切线 $X$，$K_X(1)=1$，在增广网上采用[逐纤维压力](fiber.md)及其候选前提。以下给出该稿 (1) 中严格余项 $R=R_X=j-l-q$ 在任意两个实参数上的关系。$s$ 是光向动量与几何长度之比，$s$ 越大，质量高斯窗越宽。

## 一条微分等式

置

$$
      A(s)=\exp\int_{\mathbb R}\log g(s(1+t^2))
                                 \frac{dt}{\pi(1+t^2)},\qquad
      B(s)=\frac{g(s)R(s)}{s A(s)^2}.
$$

有 $A(s)=o_s(-i)^2\asymp g(s)$，$2s(\log A)'=j(s)$。取下半面的 Fourier 约定

$$
     H_s(t)=\frac{F_s(t)-F_s(0)}{-it}
        =\int_0^\infty e^{-itr}h_s(r)\,dr,\qquad
     R(s)=2\int_0^\infty\|h_s(r)\|^2dr .
$$

沿用 $\kappa=\Lambda^2$，则

$$
 \boxed{\begin{aligned}
 -\frac{s^2 A(s)^2}{g(s)}B'(s)
   &=(1+j(s)-l(s))R(s)-sR'(s)\\
   &=2\|F_s'(0)\|^2
     +4\int_0^\infty\bigl(r\|h_s(r)\|^2+s\|\Lambda h_s(r)\|^2\bigr)dr .
 \end{aligned}}                                                     \tag{1}
$$

各量有限。若 $X$ 非固定，则每个 $s>0$ 处 $B'(s)<0$，因为 $\|h_s\|_2>0$。对所有 $a\ge1$，

$$
       R(as)\le a\frac{A(as)^2 g(s)}{A(s)^2 g(as)}R(s)
                      \le C a^{1+\delta_+}R(s).                    \tag{2}
$$

第一个上盖在 $a>1$ 且非固定时严格，第二个常数对全部切线一致。因此

$$
 \boxed{\quad \liminf_{s\downarrow0}\frac{R_X(s)}{s g_X(s)}=0
        \quad\Longleftrightarrow\quad
                  X\text{ 的整场律是伸缩固定点}. \quad}              \tag{3}
$$

确实 $B(s)\asymp R_X(s)/(s g_X(s))$，从小 $s$ 传到任意预定的正 $s$ 即可。一般没有证得 $R_X$ 自身的单调性，(1) 的权随单位而变。

## 两条平行线

固定 $s>0$。写 $a=1+b$，$b\ge0$。令

$$
   W(t)=e^{-sb\kappa}F_s(at-ib),\qquad
   D_b(t)=\|W(t)\|^2=\frac{g(as(1+t^2))}{|o_s(at-ib)|^2}
                                         \qquad(t\in\mathbb R).
$$

最后一式来自实轴上的精确消去。下半面有

$$
     F_{as}(t)=\frac{o_s(at-ib)}{o_{as}(t)} W(t).
$$

比值的对数模平方恰是 $-\log D_b$ 的 Poisson 延拓，因为平行线间的 Poisson 平均可复合。边值增长仅为对数，换序绝对收敛。故以 $\Psi(x)=x-1-\log x$ 可得

$$
 \begin{aligned}
   D_b(0)R(as)&=a E(b)-D_b(0)J(b),\\
   E(b)&=\frac1\pi\int_{\mathbb R}
         \frac{\|e^{-sb\kappa}(F_s(t-ib)-F_s(-ib))\|^2}{t^2}\,dt,\\
   J(b)&=\frac1\pi\int_{\mathbb R}\Psi(D_b(t)/D_b(0))\frac{dt}{t^2}.
 \end{aligned}                                                       \tag{4}
$$

核对系数。先在 $-iy$ 的 $y=0+$ 对 $\log\|F_{as}(-iy)\|^2$ 取负导数。比值给 $\int\log(D_b(t)/D_b(0))\,dt/(\pi t^2)$，$W$ 给 $-2\Re\langle W(0),\partial_y W(-iy)|_0\rangle/D_b(0)$。用有界 $W$ 的 Poisson 积分代入，前项把 $\log x$ 写作 $x-1-\Psi(x)$，合并成平方差，换元 $t\mapsto at$ 即得 (4)。

这里 $D_0(0)=1$，$\partial_b D_b(0)|_0=l(s)-j(s)$，且 $J(b)=O(b^2)$ 于 $b\downarrow0$。为证最后一条，记 $f(t)=\log g(s(1+t^2))$，$P_b$ 为高度 $b$ 的 Poisson 平均。则
$\log D_b(t)=\log g(as(1+t^2))-(P_b f)(at)$。由[质量界](fiber.md#固定一个动量的收缩)，$f$ 的一至三阶导数有界，$t f'(t)$ 有界。$\partial_b P_b f(x)$ 对 $0<b\le1$ 一致有界，因核导数对常数积分为零，近处取对称二阶差，远处用 $|f(x+u)-f(x)|\le C\log(2+|u|)$。同理 $\partial_b P_b f'$ 一致有界。又 $x\partial_x P_b f=P_b(t f')-b\partial_b P_b f$，故 $\partial_b\log D_b(t)$ 全局有界，在 $|t|\le1$ 的一阶 $t$ 导数也有界。于是 $|\log(D_b(t)/D_b(0))|\le C b\min(1,|t|)$，足证。

## 差商的能量

$F_s$ 收缩且在零点解析越过边界，故 $H_s$ 在闭下半面为 $O_s((1+|t|)^{-1})$。对横向 Fourier 变换用 Cauchy–Riemann 方程，内线系数等于边界系数乘 $e^{-br}$，由各水平线二次范数一致有界，系数在 $r<0$ 消失。这给 (1) 前的 Fourier 表示和 Plancherel 等式。令

$$
     k_b(r)=e^{-sb\kappa}
         \left(e^{-br}h_s(r)-b\int_r^\infty e^{-bu}h_s(u)\,du\right).
$$

$b>0$ 时这是
$e^{-sb\kappa}(F_s(t-ib)-F_s(-ib))/(-it)$ 的同一表示系数，由 $F_s(t)-F_s(0)=-itH_s(t)$ 直接展开。故 $E(b)=2\|k_b\|_2^2$。在 $b>0$ 的紧段上可强微分，得到

$$
 \begin{aligned}
     \partial_b k_b(r)&=-(s\kappa+r) k_b(r)-\int_r^\infty k_b(u)\,du,\\
          -E'(b)&=4\int_0^\infty
                    \bigl(r\|k_b(r)\|^2+s\|\Lambda k_b(r)\|^2\bigr)\,dr
                    +2\left\|\int_0^\infty k_b(r)\,dr\right\|^2 .
 \end{aligned}                                                       \tag{5}
$$

第二行将三角区的实配对补为全正方形。末项中的向量等于 $i e^{-sb\kappa}F'_s(-ib)$，在 $b\downarrow0$ 时有强极限。

详核其余两项的极限。算子 $h\mapsto b\int_r^\infty e^{-bu}h(u)du$ 在 $L^2(dr)$ 及 $L^2(r\,dr)$ 上一致有界，标量核转为无权后平方积分分别为 $1/4$ 及 $1/8$。在紧支向量上强趋零，故两个空间上均成立。先用无权结论知 $k_b\to h_s$，$E(0)=R(s)$。由 (4) 及 $J(b)=O(b^2)$，$E'(0+)$ 有限，其中 $R$ 的可微性由 $j,l$ 的积分及 $u_s$ 的长度指数域得到。用中值定理取 $b_n\downarrow0$ 使 $-E'(b_n)$ 有界。由 (5) 和闭二次型半连续性，$h_s\in L^2(r\,dr)$ 且 $\Lambda h_s\in L^2(dr)$。再用两个空间上的强收敛及积分算子与 $\Lambda$ 的谱投影对易，得 (5) 右侧逐项收敛到 $b=0$ 的对应值。此即 $-E'(0+)$。最后微分 (4) 即得 (1)。

## 自核范围

手核了外函数平行线换元、四个导数符号、尾积分算子的两个平方范数及零端闭图步骤。03 [Bessel 尾传播 (6)](../../20261211-ising-c4-03-even-channel/support/bessel.md#从一个实预解传到每个高斯)从实预解的给定幂权损失传到高斯，本页直接传播按实际二点外函数归一的同族 $R_X$。这里未给 (3) 左侧的实格证据，不能从尺度代换本身推出 C。

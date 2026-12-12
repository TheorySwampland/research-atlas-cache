# 互补热时间的有限内线

Lacia。题定实际切线 $X$，一次取一枚，增广网正质量磁奇部分。用[单磁谱和长度 (1)–(3)](scalar.md)、02 [热圆盘 (1)–(3)][disk]、[热角 (1)–(2)][angle]及所列候选输入。前两节无需短带秩一或伸缩平均。与 02 讨论得到的互补内线。**没有获得反向不等式。**

写 $H=M^2,\ Q=\Lambda^2,\ u(z)=J_X[\exp(-m^2/(4z))]$，$n(t)=\int e^{-tm^2}d\rho_X(m)$。实 $a>0$，设
$$
        G_a(z)=e^{(z-a)Q}u(z),\qquad
        v_a(z)=\log\|G_a(z)\|^2,\qquad \Re z>0 .
$$
固定 $0<x<a$，令 $h=a-x$。记
$$
 \begin{aligned}
    b_a(y)&=\log n(a/(2(a^2+y^2))),\qquad
    p_h(y)=\frac{h}{\pi(h^2+y^2)},\\
    m_h(y)&=\frac1{2h}\operatorname{sech}\frac{\pi y}{2h},\qquad
    l_h(y)=\frac1\pi\log\coth\frac{\pi |y|}{4h}.
 \end{aligned}
$$
$p_h,m_h$ 均为概率密度，$l_h\ge0$ 的积分为 $h$。

## 结论

令 $\partial_x$ 是固定 $a,y$ 的导数。对每个 $a,x$ 有
$$
 \boxed{\begin{aligned}
    \int_{\mathbb R}l_h(y)\partial_x v_a(x+iy)\,dy
       &\le \int_{\mathbb R}(m_h+p_h)(y)b_a(y)\,dy
                  -2\log n\left(\frac{a}{2x(2a-x)}\right),\\
    \text{等号}&\quad\Longleftrightarrow\quad
                      X\text{ 的整场律伸缩协变}.
 \end{aligned}}                                                     \tag{1}
$$
右边只用二点，左边的波只有负长度权。明确地，$z=x+iy$，内积右线性，
$$
  \partial_x v_a(z)=
   \frac{2\Re\langle e^{-hQ}u(z),
                e^{-hQ}(Q u(z)+H u(z)/(4z^2))\rangle}
        {\|e^{-hQ}u(z)\|^2}.                                       \tag{2}
$$
可以固定 $a=1,x=1/2$。若能在全部实际切线上证明 (1) 左边不低于右边，就由 02 [全格距步骤][family]及其上游得到完整 C。为避免左右方向混淆，下面将 **右边减左边** 写成三份非负量。

## 三个误差

中线 $z=a+iy$ 的 $v_a$ 正是 $b_a$。在其右方，令 $\mathcal P_a$ 是 $b_a$ 的右半平面 Poisson 延拓。则
$$
                  v_a\le\mathcal P_a\qquad(\Re z>a).
$$
这是 02 热圆盘用 $t=1/(8a)$，$z=2a/(1-w)$ 换元。复热波的 Gaussian 片上盖给 $G_a$ 在整个右半平面全纯，处处非零。在 $\Re z>a$ 的任意一点等号使除以外函数后的向量收缩恒定，于是有该稿中心的等号并固定整场。

两边实点的交叉值不含长度，
$$
 \langle G_a(x),G_a(2a-x)\rangle
     = n\left(\frac{a}{2x(2a-x)}\right).
$$
所以右边减左边为
$$
 \begin{aligned}
  &\left[\int m_h b_a-v_a(x)
                -\int l_h(y)\partial_x v_a(x+iy)\,dy\right]\\
  &\quad +\left[v_a(x)+v_a(2a-x)
                      -2\log n\left(\frac{a}{2x(2a-x)}\right)\right]\\
  &\quad +\left[\mathcal P_a(2a-x)-v_a(2a-x)\right].                \tag{3}
 \end{aligned}
$$
依次是左条带曲率、两实点 Cauchy 差与右半平面外函数差。后两项非负。若已固定，$n(t)=C t^{-\delta}$，真长度侧的 $u(z)$ 为常向量方向乘径向的 $C' z^\delta e^{-zQ}$，故 $v_a(z)=b_a(0)+2\delta\log|z/a|$，三项皆零。

首项的符号可由混合边值直接读。对实函数 $v$，在 $[x,a]\times\mathbb R$ 用 $\Delta v\ge0$。令左端 $x$ 的法向数据为 $\partial_x v$，右端给 Dirichlet 值 $v(a,\cdot)$。同资料调和解在 $(x,0)$ 取值
$$
    \int m_h(y)v(a,y)\,dy-\int l_h(y)\partial_x v(x,y)\,dy .
$$
确实对 $y$ Fourier 变换解 $f''=\xi^2 f$，两份乘子为 $\operatorname{sech}(h\xi)$ 和 $-\tanh(h\xi)/\xi$。前一逆变换由留数，后一对 $h$ 微分或将 $\log\coth$ 展成奇次指数级数即可核对。该值减 $v(x,0)$ 非负，因为差在左边法向导数为零，反射后用最小原理。仅需多项式增长，可加任意小倍数的 $\cos(\alpha(\Re z-x))\cosh(\alpha\Im z)$ 再穷尽，$0<\alpha<\pi/(2h)$。调和解的增长也可由 Fourier 解在每一内线的乘子得到，两份乘子及有限阶导数在闭条带一致多项式有界，作用于多项式增长的光滑数据时可先将数据除以 $1-\partial_y^2$ 的足够多次对应的频率权，再将导数放到数据上。

对 $v=v_a$，$\Delta v_a=4\|(1-P_{G_a})G_a'\|^2/\|G_a\|^2\ge0$，$P_{G_a}$ 是逐点正交投影。闭条带内 $G_a$ 及其各阶导数由热波分片至多按 $1+|y|$ 多项式增长。另有 $\|G_a\|$ 的正下盖。取固定 $d>a$，则
$$
   |\langle e^{(a-\bar z)Q}u(d),G_a(z)\rangle|
            =|n(1/(4d)+1/(4z))|
$$
在 $|y|\to\infty$ 一致趋于 $n(1/(4d))>0$，第一槽有界，余下为紧集。全部左条带操作遂合法。由第三项的严格性可得 (1)。

## 靠近端点时

现在用 02 无自旋上限的短带。以 $t=1/(8a)$，令 $O_X(t),\mathcal C_X(t)$ 取该端热角稿单位。由 (3) 中间一行的两实点及边值，
$$
 \boxed{\quad
 \lim_{x\downarrow0}\left[
    v_a(x)-2\log n(1/(4x))+\mathcal P_a(2a)\right]
                       =\log\mathcal C_X(t)\ge0 .
             \quad}                                                 \tag{4}
$$
确实 $e^{-(a-x)Q}u(x)/n(1/(4x))$ 在普通范数趋于 $e^{-aQ}Z$，$Z$ 为磁首项相容向量。用[热角 (2)][angle]时可令 $a-x$ 变动于正紧段。$\mathcal P_a(2a)=O_X(t)$ 由上述换元。非固定时 (4) 严格正。

注意 (1) 的有限内线不要求 $e^{-aQ}e^{iyH}\Phi$ 为普通向量。即使能取到某种边值，按 $y$ 的非负权积分也没有从谱正性得到所需下盖。上文没有令法向导数和 $x\downarrow0$ 交换。

[disk]: ../../20261211-ising-c4-02-entropy/glancing/disk.md
[angle]: ../../20261211-ising-c4-02-entropy/glancing/angle.md
[family]: ../../20261211-ising-c4-02-entropy/glancing/family.md

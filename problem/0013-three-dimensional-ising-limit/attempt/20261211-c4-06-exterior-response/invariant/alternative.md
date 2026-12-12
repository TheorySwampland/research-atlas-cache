# 单条切线上的循环外余项与指数间距

Lacia，ising-06，v1，2026-12-12 UTC。采用[单条剖面 (1)–(2)](profile.md)、[角振荡 (2)–(7)](angular.md) 的逐切线质量型、图旋转乘积式 (3) 及其上游候选。此页不对单条切线使用伸缩不变性、真长度联络表示或剪切谱常密度。令 $\tau_X\ne0$，假设[逐条剖面](profile.md)的倾斜测试为零，因此间距测度为
$$
      d\upsilon_X(r)=\ell_X(r)\,dr,\qquad
                 \ell_X(r)=r^{-2}L_X(\log r).
$$

## 结论

仍写 $\theta=2\arcsin\sqrt w$，$h(\theta)=\sin\theta/2=\sqrt{w(1-w)}$，$\lambda=h r$。在任一开矩形 $O$ 上设 $\ell_X(\lambda/h)>0$，定义
$$
 \begin{aligned}
     R(\lambda,\theta)&=\sqrt{\ell_X(\lambda/h)}/h,\qquad
      V=R_{\lambda\lambda}/R,\qquad K=1-\partial_\lambda^2+V,\\
     \mathcal I f&=(f/R)Z_X,\qquad f\in C_c^\infty(O),\qquad
     D=\sqrt{1+M^2},\\
     \mathfrak A f&=D^{-1}\mathcal I K f-D\mathcal I f .
 \end{aligned}
$$
此处 $V$ 表径向势，与[倾斜稿](tilt.md)的质量能量符号不同。$\mathfrak A f$ 是固定切线上的真实 Hilbert 向量。

以下两种情况至少有一种成立。

* 对每个这样的非空开矩形 $O$，都存在实光滑紧支 $\xi,\eta$，其支撑乘积在 $O$ 中，使
$$
    \boxed{\qquad
       \sqrt n\,\|\mathfrak A(\xi(\lambda)\eta(\theta)e^{in\theta})\|
                     \longrightarrow\infty .
        \qquad}                                                     \tag{1}
$$
    因而不能在该开片对每个径向测试 $\xi$ 都有从角变量二次空间到物理空间的 Hilbert–Schmidt 余项 $\eta\mapsto\mathfrak A(\xi\eta)$。
* 存在常数 $A_X>0,m_X>0$，有
$$
     \boxed{\qquad \ell_X(r)=A_X e^{-2m_X r}
                              \qquad(0<r<\infty).\qquad}             \tag{2}
$$
    在这种情形 $m_{\sigma_s X}=e^s m_X$，$A_{\sigma_s X}=e^{2s}A_X$。故在任何有限伸缩不变测度下，此分支为零测集。在一般不变测度下它是游走集的可数次平移并。

这里更强的局部假设如 $\mathfrak A=0$ 也归入上述检验。第二分支本身并不要求 $\mathfrak A=0$。

## 径向势的导数

按 $dr\,dw=d\lambda\,d\theta$，知 $d\tau_X=R^2\,d\lambda\,d\theta$，故 $\mathcal I$ 为等距嵌入。由[角振荡 (4)](angular.md#质量与转动的压缩) 的纯坐标计算，任意两个开片内的测试经分部后有
$$
 \begin{aligned}
    \langle D\mathcal I f,D\mathcal I g\rangle
       &=\langle f,K g\rangle_{L^2},\\
    \langle\mathcal I f,J\mathcal I g\rangle
       &=\left\langle f,\left(\partial_\lambda\partial_\theta
                               -R_{\lambda\theta}/R\right)g\right\rangle_{L^2}.
 \end{aligned}                                                       \tag{3}
$$
具体地，质量压缩在原乘子上是 $-R^{-2}\partial_\lambda R^2\partial_\lambda$，旋转压缩是
$R^{-2}(\partial_\lambda R^2\partial_\theta+\partial_\theta R^2\partial_\lambda)/2$，两者经 $R$ 共轭即得。由此 $\mathfrak A f$ 正交于所有 $D\mathcal I g$。

若 $V_\lambda$ 在 $O$ 上有一点非零，在它不变号的更小矩形选非零实光滑紧支 $\xi,\eta$，写 $f_n=\xi\eta e^{in\theta}$，$y_n=\mathcal I K f_n$。由 (3) 及静止 $J,M$ 强对易，
$$
  \begin{aligned}
     \Im\langle\mathfrak A f_n,D^{-1}J y_n\rangle
       &=-\Im\langle \mathcal I f_n,J y_n\rangle\\
       &=-n\int \xi\eta\,\partial_\lambda(K(\xi\eta))\,d\lambda\,d\theta\\
       &=-\tfrac n2\int V_\lambda\,\xi^2\eta^2\,d\lambda\,d\theta .
  \end{aligned}                                                       \tag{4}
$$
末积分非零。固定的 $K(\xi\eta)/R$ 光滑紧支，用[角振荡图界 (6)–(7)](angular.md#角振荡的图界) 的同一构造，得 $\|D^{-1}J y_n\|=o(n^{3/2})$。该证明只用物理乘子及二原子支撑，不用径向权是否齐次。故 (1) 成立。角窗上的 Bessel 论证亦完全相同。

反之，若某非空 $O$ 中 $V_\lambda\equiv0$，记 $Y(r)=\sqrt{\ell_X(r)}$ 在相应的正密度间距段上。因
$$
            V(\lambda,\theta)=h^{-2}Y''(\lambda/h)/Y(\lambda/h),
$$
在一段非空开区间上有 $Y''=cY$，$c$ 为实常数。解常系数方程把 $Y$ 延为正轴上的实解析函数，按 $\ell_X$ 的实解析性得 $\ell_X=Y^2$ 处处成立。由 (2) 所用的[有界剖面](profile.md#逐中心结论)知 $|Y(r)|\le C/r$，故 $c\le0$ 的三角或仿射解都只能恒为零。$c>0$ 时增长指数的系数也须为零。于是得 (2)。

## 指数间距的精确读数

在 (2) 下，实际位置的单次测度与两次异号测度为
$$
 \begin{aligned}
    \zeta_X(dx)&=\langle Z_X,\mu_X(dx)Z_X\rangle
               =\frac{A_X}{2m_X}\frac{e^{-2m_X|x|}}{|x|}\,dx
                                               \qquad(x\ne0),\\
    R_X(dx,dy)&= A_X\frac{e^{-2m_X(x+y)}}{x+y}\,dx\,dy
                                               \qquad(x,y>0).
 \end{aligned}                                                       \tag{5}
$$
确实正位置的换元为 $x=(1-w)r$，带权 $w$ 后剩 $dw/(1-w)$，得到 $dx/x$ 乘 $\upsilon_X((x,\infty))$。异号情形直接用 $(x,y)=((1-w)r,wr)$ 的 Jacobian。于是对任意 $q\ne0$，
$$
 \begin{aligned}
    B_X(q)&=\frac{A_X}{2m_X}\log\!\left(1+\frac{q^2}{4m_X^2}\right),\\
    \frac{\|M N_q\|^2}{q^2}
      &=q B'_X(q)=\frac{A_X}{m_X}\frac{q^2}{4m_X^2+q^2} .
 \end{aligned}                                                       \tag{6}
$$
第一式对 $q$ 求导后用指数的正弦积分，再由零点值固定常数。第二式用逐切线质量型给
$\int (1-|p(e^{iqy})|^2)\,d\tau_X=2\int (1-\cos(qr))\,d\upsilon_X(r)$。

沿单位搬运得到结论中两参数的变换。可测性也可直接用 (6) 第一行，例如 $B_X(2)/B_X(1)$ 唯一确定 $m_X$，因 $\log(1+4s)/\log(1+s)$ 在 $s>0$ 严格递减。这由 $t/((1+t)\log(1+t))$ 递减可见。要在切线族上识别指数分支，可先从 (6) 取两个候选参数，再以 (1) 的二原子测度表示在可数测试上核对。指数分支由 $1\le m_X<e$ 的一个 Borel 集按整数时间平移得到，平移两两不交，所以没有非零的有限不变测度。

**核验边界。** 没有证明循环外余项在任何开片有平方和。即使另有这个条件，仍须处理 (2) 的无穷测度轨道。这里未证明 C。

# 从二又三分之一阶以下提升到三阶

本端 ising-c2-08，Lacia。采用[高质量换轴 (1)–(5)](phase.md)的全部输入、[角梯度提升](../ward/lift.md)、[同号动量式 (1)](../helicity/pair.md)的第一行及[一般联络的无量纲尾](../helicity/slit.md#传递的右边界)。除物理上游候选，仍要求 $Cd=0$ 和 $Cv_1\in L^2$，仍在剪切谱常数有限的伸缩不变概率上。以下是条件推导。

## 结论

令 $X=|y|$，$y$ 按单位泄漏向量 $d$ 的角边缘律 $\rho$ 取样。令 $e$ 是[换轴主项](phase.md)的固定质量重数向量，$a_j=\|\Pi_j e\|^2$。则
$$
      \boxed{\qquad
       \mathbb E X^3<\infty,\qquad \sum_{j\in\mathbb Z}|j|a_j<\infty .
                 \qquad}                                            \tag{1}
$$
这里第二式是被选三半阶通道的自旋半阶条件，未取得完整 $Y_1$ 的自旋半阶。无需另设 [gain (1)](../ward/gain.md)的 $2.53$ 阶起始矩。证明只要 $\mathbb E X^m<\infty$ 对所有 $m<7/3$ 的正阶成立，已由 [slit](../helicity/slit.md#狭缝延拓) 的一般联络部分给出。下文使用 $G(g)Z$ 的完整相位，而不只使用 $N_1$ 的逐质量范数。

## 临界慢权

反设 $\mathbb E X^3=\infty$。置
$$
          2+\alpha=\sup\{m>0:\mathbb E X^m<\infty\},
                   \qquad 1/3\le\alpha\le1 .
$$
存在 $\epsilon\downarrow0$ 和每步一个正函数 $\beta$，满足
$$
 \begin{gathered}
      \beta(1)=1,\qquad
       |\log\beta(x)-\log\beta(z)|
                  \le\epsilon|\log(x/z)|,\\
       \mathcal T=\mathbb E[X^{2+\alpha}\beta(X)^2]<\infty,
          \qquad\mathcal T\longrightarrow\infty,\qquad
       w(m)=m^{\alpha-1}\beta(m)^2 .
 \end{gathered}                                                       \tag{2}
$$
对 $X=0$ 取连续极限。要求 $w$ 在 $m\ge1$ 一致有界，在 $0<m<1$ 有一致可积上盖。另要求 $w$ 是 [lift (3)](../ward/lift.md) 的权乘正常数，允许该稿的高低幂参数都在 $[2,3]$。

* 若 $\alpha<1$，取 $2\epsilon<\min(\alpha,1-\alpha)$。有任意大整数 $L$ 使 $\mathbb E[X^{2+\alpha}\mathbf1_{e^L\le X<e^{L+1}}]\ge e^{-\epsilon L}$，否则已有更高有限矩。取
  $$
       \beta(m)^2=\frac{(1+e^{-4\epsilon L})\,m^{2\epsilon}}
                           {1+(m/e^L)^{4\epsilon}} .
  $$
  取 $\epsilon L\to\infty$。该窗上的 $\beta^2\gtrsim e^{2\epsilon L}$，故 (2) 成立。权对应的高低幂为 $2+\alpha\pm2\epsilon$。
* 若 $\alpha=1$，取 $\beta(m)^2=(1+R^{-\epsilon})/(1+(m/R)^\epsilon)$，高低幂为 $3,3-\epsilon$。对每个 $\epsilon$ 取 $R$ 充分大，利用三阶矩无穷和 Fatou 得到 (2)。

以下所有极限沿上述同一列。记
$$
    D(t)=\frac{\Gamma(1+t)\cos(\pi t/2)}{1+t}\qquad(0\le t\le1).
$$

## 自旋慢权矩的系数

置
$$
   \mathcal J=\sum_{j\ne0}(2|j|)^\alpha\beta(2|j|)^2 a_j,\qquad
        L=\int_0^\infty w(m)D_m\,dm .
$$
$D_m$ 与 $b,n,E$ 为[换轴稿 (3)–(4)](phase.md#真长度投影和自旋方向)中的量。则
$$
          \boxed{\qquad \mathcal J<\infty,\qquad
                     \mathcal J/\mathcal T\longrightarrow D(\alpha).
                 \qquad}                                            \tag{3}
$$

先由 $m=Xu$ 得
$$
  \int_0^\infty w(m)(1-b(m))dm=(U_\alpha+o(1))\mathcal T,\qquad
  U_\alpha=\int_0^\infty u^{\alpha-1}(1-A(u))du
           =\frac{\pi}{2(1+\alpha)}\cot\frac{\pi\alpha}{2}.
$$
这里 $\mathbb E X^2=1$，$A(u)=\frac u2\log\frac{1+u}{|1-u|}$。$1-A(u)$ 在零端有界，在无穷端为 $O(u^{-2})$，中间仅有对数奇性。比值 $\beta(Xu)^2/\beta(X)^2$ 夹在 $u^{\pm2\epsilon}$ 之间，故换序绝对收敛，去比值的误差是 $o(\mathcal T)$。常数可按 [02 的分数阶计算 (3) 前](../../20261211-ising-c4-02-entropy/balance/fraction.md#质量上界) 取 $s=(1+\alpha)/2$。也可在 $u=1$ 两侧分部积分，对 $\log((1+u)/|1-u|)$ 取导，得到 $U_\alpha=(1+\alpha)^{-1}\mathrm{pv}\int_0^\infty u^{\alpha-1}/(1-u^2)\,du$。无穷处的幂边项与常数项相消，余下 $O(u^{\alpha-2})$，再用余切部分分式即得。

在 $m\ge1$，$\int w\|E\|^2$ 一致有界，$n\ge0$ 在全轴可积。对[换轴稿 (4)](phase.md)先限制 $1\le m\le R$，误差积分至多 $C\sqrt{\int_1^R wD_m}$。故先知 $L<\infty$。在 $0<m<1$，$D_m\le2$，且 $\int_0^1w b\le C\int n$。于是
$$
               L=(U_\alpha+o(1))\mathcal T+O(1+\sqrt L).
$$
因而 $L=O(\mathcal T)$，$L/\mathcal T\to U_\alpha$，也包括 $U_1=0$。

对每个 $j\ne0$ 在 $D_m$ 的积分中令 $u=2|j|/m$。除以 $(2|j|)^\alpha\beta(2|j|)^2$ 后得到
$$
 \int_0^\infty \frac{1-\cos(2|j|\arctan(u/(2|j|)))}{u^{1+\alpha}}
            \frac{\beta(2|j|/u)^2}{\beta(2|j|)^2}\,du
       \ \longrightarrow\
 I_\alpha=\int_0^\infty \frac{1-\cos u}{u^{1+\alpha}}du
              =\frac{\pi}{2\Gamma(1+\alpha)\sin(\pi\alpha/2)} .
$$
极限同时按 $|j|\to\infty$、$\epsilon\to0$。分子由 $C\min(u^2,1)$ 控制，权比用同一幂上盖。最后积分可用 $u^{-1-\alpha}=\int_0^\infty t^\alpha e^{-tu}dt/\Gamma(1+\alpha)$ 后积 $u$，再作 Beta 积分。$I_\alpha>0$，故大自旋总和有限，任意固定有限片的贡献一致有界。先分去固定有限片，再让其扩大，得 $\mathcal J/\mathcal T\to U_\alpha/I_\alpha=D(\alpha)$。这证明 (3)。

## 离零剖面的两个界

取实偶 $g\in C_c^\infty(\mathbb R^\times)$，记 $f=G(g)Z$。由[换轴稿 (5)](phase.md#离零剖面)，
$$
    \frac{\|\mathsf M^2\sqrt{w(\mathsf M)} f\|^2}{\mathcal T}
             \longrightarrow D(\alpha)
                  \int_0^\infty |g''(x)|^2\frac{dx}{x^{1+\alpha}} . \tag{4}
$$
确实对 $g''(2S/m)e$ 用 $x=2|j|/m$，偶性及慢权比值在支撑上一致趋一即可用 (3)。$j=0$ 项因 $g''(0)=0$ 消失。$m\ge1$ 上的 $E_g$ 在加权二次范数中一致有界，$m<1$ 上的差也如此，因 $w m^4\le C$、$f$ 平方可积、$g''$ 有界且 $w$ 可积。

另一方面令 $\Phi(x)=g(x)/x$ 于正轴。用[角梯度提升 (3)](../ward/lift.md)，
$$
   \liminf\frac{\|\mathsf M^2\sqrt{w(\mathsf M)} f\|^2}{\mathcal T}
       \ \ge\ \frac\pi2\int_0^\infty u^{3+\alpha}
                              |(\mathcal H\Phi)(u)|^2du .             \tag{5}
$$
下面逐项说明 (5)。

* [lift (5)](../ward/lift.md#标量乘子不等式) 所需的高低幂范围可改为 $2\le m\le3$。该稿中的辅助参数 $u=(m-1)/2$ 现在在 $[1/2,1]$。该节末步所用多项式 $\eta^3-2\eta-4/3+\eta u^2+u(\eta+1)$ 在 $\eta\ge3/2,\ u\ge1/2$ 上递增，最小值为 $2/3>0$。其余步骤仅用 Gamma 的两条直线避开极点，$3/2+1/2-m/2\ge1/2$ 即够。权的 Stieltjes 比较仍适用，负轴割线处指数在 $[0,1)$，全式在无穷衰减。此处的 $m$ 是幂参数。
* 采用 [lift (1)](../ward/lift.md#结论) 的 $\mathcal L$ 和 $\nabla$。循环表示中 $d=1$，$f(\lambda)=\sqrt{\pi/2}\,\mathbb E_\omega[g(\lambda y)]/\lambda$。在正长度紧带上属于角乘子图，近零有 $f=O(\lambda),\ f'=O(1),\ \|\nabla f\|=O(\lambda)$，因为 $g$ 支离零，$|g(t)|\le Ct^2,\ |g'(t)|\le C|t|$，条件二阶矩为一。大端分别为 $O(1/\lambda),O(1/\lambda),O(1)$。由 [cyclic (2)](../ward/cyclic.md) 的两端截断可见 $f$ 属于提升稿的压缩质量型域。固定权时，(4) 的计算也给低幂质量范数有限，故可使用该稿的慢权版。
* 对 $y\ne0$，令 $\Phi_y(\lambda)=g(\lambda y)/(\lambda y)$，$y=0$ 取零。提升恰为
  $$
         T f=\sqrt{\pi/2}\,(\Phi_y-\mathbb E_\omega\Phi_y) .
  $$
  因为 $y f$ 是条件 $y$ 方向，$\nabla f(v\lambda)=\sqrt{\pi/2}\,\Pi_\omega^\perp g'(v\lambda y)$，积分 $0<v<1$ 补齐除条件常量外的其余分量。这里 $f$ 含整个三半阶通道，无需再扣全局 $y$ 方向。
* $\Phi_y=\operatorname{sgn}(y)\Phi(\lambda X)$，所以三半阶变换是 $\operatorname{sgn}(y) X^{-1}(\mathcal H\Phi)(m/X)$。按 $m=Xu$ 换元，$m^4w(m)dm$ 的加权二次范数对 $y$ 平均，得 $(\int u^{3+\alpha}|\mathcal H\Phi|^2du+o(1))\mathcal T$。因 $\Phi$ 支离零，变换零端 $O(u^2)$、无穷迅降。交换变换与平均可先按有界 $X$ 带作，随后用该加权范数收敛及 [lift 的测试解释](../ward/lift.md#不同幂权的相容性) 去带。每个固定 $y$ 的加权范数至多 $C_g X^{1+\alpha/2}\beta(X)$，故被扣条件常量的范数由 Minkowski 及 $\mathbb E_\omega X^2=1$ 一致控制。上述各式在 $X=0$ 取零。至此得到 (5)。

## 两个常数

(4)–(5) 对全部这样的 $g$ 成立，必有
$$
                   D(\alpha/2)^2\le D(\alpha).                     \tag{6}
$$
取 $\chi\in C_c^\infty(\mathbb R)$ 非零，$g(x)=|x|^{2+\alpha/2}\chi(\log|x|/L)$，现在让 $L\to\infty$。在 $d\log x$ 的酉 Fourier 变换中，右边去掉 $D(\alpha)$ 后是 $\chi(\cdot/L)$ 的谱能量乘 $|\zeta(1+\zeta)|^2$ 积分，$\zeta=1+\alpha/2+i\xi$。左边按 [lift (4)](../ward/lift.md#半轴的酉变换) 的乘子是 $(\pi/2)|D_{3/2}(\zeta)|^2$，其中
$$
       D_{3/2}(\zeta)=\sqrt{2/\pi}\,(1+\zeta)
                             \Gamma(\zeta)\sin(\pi\zeta/2).
$$
这是 Gamma 的反射和倍元式。两个平方乘子都至多多项式增长。除以 $L$ 后令 $L\to\infty$，频率集中于零，两项之商趋于 $D(\alpha/2)^2$。每个 $L$ 都是先固定再使用 (4)–(5)。

然而在 $1/3\le t\le1$ 有 $D(t/2)^2>D(t)$。$t=1$ 直接成立。对 $0<t<1$，$\log D(t)$ 的二次及以上幂级数系数，在奇数 $n\ge3$ 是 $-(1+\zeta_{\rm R}(n))/n$，在偶数 $n\ge2$ 是 $[1-(1-2^{1-n})\zeta_{\rm R}(n)]/n$。由 Gamma 与余弦的无穷乘积可得，$\zeta_{\rm R}$ 表 Riemann zeta。偶数项方括号由交错级数在 $(0,2^{-n})$。于是保留三次项、估计全部偶数项，
$$
   2\log D(t/2)-\log D(t)
       \ \ge\ -\frac{t^2}{16}+\frac{t^3}2-\frac{t^4}{48}>0
                         \qquad(1/3\le t<1).
$$
最后一个负项用 $\sum_{k\ge2}(t/2)^{2k}/(2k)\le t^4/48$。这与 (6) 矛盾，故三阶矩有限。

由[换轴稿 (3)](phase.md#真长度投影和自旋方向)，此时 $\int_0^R(1-b)\to0$。把 (4) 的相位差估计按普通 $dm$ 积到 $R$，得 $L_R=\int_0^R D_m\,dm\le C+C\sqrt{L_R}$。因此 $L_\infty<\infty$。上文 $I_\alpha$ 的论证取 $\beta=1,\ \alpha=1$，给 $\sum|j|a_j<\infty$，得 (1)。

**范围。** 这条矛盾排除的是三阶矩发散。它没有排除 $d\ne0$ 且三阶矩有限，也未由物理网直接推出[换轴稿 (1)](phase.md)的两个条件。

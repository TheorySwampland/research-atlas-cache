# 有限 Laurent 三点给出的两份质量微分型

本端 ising-c4-07，Lacia。以下为独立的条件步骤，沿用[截锥三类质量波](../../20261211-ising-c4-08-even-spectrum/parabola.md)、[全光线通量](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)、[二阶矩识别](../../20261211-ising-c4-08-even-spectrum/ward/equality.md)的候选输入。在一份伸缩不变概率的表示中取实应力 $T'$，允许它由原来应力投影而来。下面列明实际用到的假设。

* 在质量表示中有两个标签 $J_2,J_1$，分别是 $t',w'$，范数平方都为 $D$ 倍恒等，反射下分别偶、奇。总测度为 $db\,dk\,dM/b$ 乘共同常数。按 $p=a_0 n+b\bar n+k e$，$a_0=(M^2+k^2)/(2b)$，$2du\,dv-dx^2$。在时空作常系数微分及固定指标收缩可得到真空质量波
    $$
       b^2 M^2 J_2 = M^2 T'_{nn}+b^2\Theta'/2,\qquad
       b^2 M J_1 = T'(n,b e+k n).
                                                                    \tag{1}
    $$
    此处 $\Theta'=\operatorname{tr}T'$，右边表示各自作用于真空的分量，容许固定相位。
* 对[三半阶和正弦](../../20261211-ising-c4-08-even-spectrum/radial.md)分别有截锥谱支撑。因而对 $j=2,1$、$h_j=-\partial_M^2+j(j-1)/M^2$ 有
    $$
           \|\Lambda J_j f\|^2\le D\langle f,h_j f\rangle ,
                      \qquad \|\kappa J_j f\|\le\sqrt D\|h_j f\| .
                                                                    \tag{2}
    $$
    正长度上的伸缩与 $J_j$ 按所引稿交织。光线算子是 $b\int g(Y+x)\,\mu(dx)$，$Y=i\partial_k$，$\Lambda^2=\kappa$ 为内部位置二阶矩。在两份 $T'$ 波之间，横频离零时可用全光线积分 $T'_{nn}$ 读取。对零频只用总量及上述二阶矩。
* $T'$ 的真空三点在相异欧氏位置上为有限和。每项是各坐标差的多项式乘
    $$
             U^{p} V^{q} W^{l},\qquad
                     p,q,l\in\mathbb Z+1/2 ,
                                                                    \tag{3}
    $$
    其中 $U,V,W$ 是三条边的欧氏长度平方。由内部管延拓使用其 Wick 公式。外两点允许 (1) 的微分，仍是同一类有限和。
* 整未来锥图的第一块在 $J_j$ 波上按通常的几何伸缩模作用。实际只要求对每个 $F\in C_c^\infty(\{b>0,k\in\mathbb R,M>0\})$，
    $$
         \limsup_{s\to\infty}
             \langle J_j F,K(V_+\cap\{u<s\}) J_j F\rangle<\infty .  \tag{4}
    $$
    若由几何伸缩模作用得到，则 (4) 直接来自[递增图的预解积分](../../20261211-ising-c4-02-entropy/charge.md#域与极限)。紧支测试在伸缩生成元域内，也在每个固定截锥的模生成元域内，后者由 (2) 和[平移公式 (5)](standard.md#切面趋向无穷)。

## 结论

在正质量开半轴的光滑紧支测试上，有实数 $\rho$ 使
$$
       \boxed{\quad J_1^*\kappa J_1=-D\partial_M^2,\qquad
                 J_2^*\kappa J_2=-D\partial_M^2+\rho M^{-2} .
                   \quad}                                         \tag{5}
$$
结论为二次型，按 (2) 延至两个相应参考型的定义域。计算中 $J_1$ 的参考型为 Dirichlet。无需把真实 $\kappa$ 与质量谱同时对角化。全零的 $D$ 无须证明，以下取 $D>0$。

## 虚时点波与二阶位置矩

固定 $j$，用 (1) 的微分波作两端。以 $\alpha,\gamma,t>0$ 置
$$
       y=(-i\alpha,-it/2,0),\quad z=(i\gamma,it/2,0),\quad
       x=(0,v,X),\quad L=\alpha+\gamma,\quad
                        \theta=\alpha\gamma/L^2 .
$$
在 $x$ 放光线槽。$U=X^2+\alpha t-2i\alpha v$，$V=X^2+\gamma t+2i\gamma v$，$W=2Lt$。记 $d\mathcal I(X)$ 为光线读数的有限复测度。由 $b$ 界及各真空波的指数衰减存在。以 $f_a(M)=M^j e^{-aM^2}$，定义
$$
   K(a,d)=\langle\Lambda J_j f_a,\Lambda J_j f_d\rangle .
$$
由 (2) 及显式高斯，$\|h_j^{1/2}f_a\|^2$ 为常数乘 $a^{-(j-1/2)}$，因此
$$
 |K(a,d)|\le C(ad)^{-(j-1/2)/2},\qquad
 K(ra,rd)=r^{-(j-1/2)}K(a,d).                                      \tag{6}
$$
第二式为伸缩。$K$ 为实对称，由实结构和两枚标签同相位。令 $m_2=\int X^2d\mathcal I$，则
$$
   m_2=C_0\int_0^\infty b^4 e^{-tb}\sqrt{2\pi b/L}
        \left[K(\alpha/(2b),\gamma/(2b))
           +\frac{\alpha\gamma}{bL}D
                  \langle f_{\alpha/(2b)}, f_{\gamma/(2b)}\rangle
        \right]db .                                                 \tag{7}
$$
这里 $C_0>0$ 只含共同的测度常数。实际位置二阶矩为 $Y^2+\kappa$，$Y$ 的贡献是外部两高斯微分的内积，得到第二项。也可由 $X$ 的高斯卷积方差得出。绝对二阶矩可先对两端相同的正读数用 (2) 积分，再对交叉测度用 Cauchy 不等式。特别 $m_2$ 存在。$b^4$ 来自两枚 $b^2$，测度的 $1/b$ 与通量的 $b$ 抵消。

## 横频离零的有限和

由 (3)，在上述位置每个微分后的项是
$$
          C\, v^i X^k\, U^{-p} V^{-q},
             \qquad p,q\in\mathbb Z+1/2 ,
$$
其中 $C$ 是 $\alpha,\gamma,t$ 的多项式乘 $W$ 的半奇数幂。将 $v=(X^2+\alpha t-U)/(2i\alpha)$ 代入。故只需考虑没有 $v^i$ 的项，代价是系数多出 $\alpha$ 的负整数幂。对横向 Schwartz 测试 $g$，其 Fourier 变换光滑紧支且支撑避开零，则
$$
 \begin{split}
   &\int_{\mathbb R}dv\int_{\mathbb R}dX\
               g(X) X^k U^{-p}V^{-q}\\
   &=\frac{\pi\,\gamma^{p-1}\alpha^{q-1}}
             {\Gamma(p)\Gamma(q)}
       \left.\left[\Gamma(p+q-1)
             \int_{\mathbb R}g(X)X^k
               (L X^2+2\alpha\gamma t)^{1-p-q}dX\right]\right|_{\rm cont}.
 \end{split}                                                        \tag{8}
$$
注意 $L(X^2+\theta W)=L X^2+2\alpha\gamma t$。先在大正 $p,q$ 用[光向积分 (3)](kernel.md#积去光向坐标)。左边指定先对 $X$ 积分后是 $p,q$ 的整函数。确实 $|v|$ 大时在 $|X|\le |v|^{1/4}$ 上按 $1/v$ 展开到任意固定阶，每个系数为 $X$ 的多项式，余项由 $C(1+|X|)^N |v|^{-K}$ 上盖，$K$ 可任取，$N$ 随之增大。各项对 $g$ 在全轴的积分为零。剩余尾部用 $g$ 的迅降和两个分母实部严格正，按紧参数一致估计。对右边所有 Gamma 的非正整数极点，横向积分在同一点为零。因此 (8) 由唯一延拓成立。

此式所用的光线限制只要[全光线通量的角平均版本](../../20261211-ising-c4-08-even-spectrum/ward/causal.md#从局域通量到全光线)。取两枚外点先入管时可将它们写成实测试的 Fourier 谱乘子。因两虚位移严格类时，乘子在相应的谱锥上任意导数均快降，故可用 Schwartz 延伸。保留角和法向的平滑测试取线长极限。上面的多项式矩消去对小范围角和法向平移一致，因为沿同一零线的分母对线参数仍是一次式，最高系数离零，各阶展开系数仍是横向多项式。故对实际解析核能直接去掉纵截断，再用连续性去角与法向平均。外点若由压缩应力给出，只需原光线的角平均 Schwartz 收敛可对其余两端的温和核使用，插在两端之间的中间槽取原始 $T_{nn}$ 即可。

## 由有限测度排除多项式歧义

在 $p+q\le1$ 的项，(8) 的解析延拓只会多出
$$
            X^k (X^2+\theta W)^{1-p-q}
                                   \log(X^2+\theta W)
$$
乘系数，忽略关于 $X$ 的多项式。因为这里 $1-p-q$ 为非负整数，Gamma 极点留数只取幂函数的一次参数微分中不属多项式的部分。其余项为多项式除以 $(X^2+\theta W)$ 的正整数幂。两份外波同反射奇偶，取全部项的 $X$ 偶部即可。按多项式除法，读出的测度必等于
$$
         P(X^2)\log(X^2+\theta W)+Q(X^2)
                       +\sum_{\ell\ge1}\frac{d_\ell}{(X^2+\theta W)^\ell}
                                                                    \tag{9}
$$
作为 Lebesgue 密度，和有限。这里包括一份未定的多项式，因为差的 Fourier 支撑在零点。有限测度强制 $P=Q=0$，绝对二阶矩有限再强制 $d_1=0$。

特别在 $L=1,\ t=1$ 固定、$\gamma=1-\alpha$ 时，(8) 的系数表明每个 $d_\ell$ 为 $\sqrt{\alpha\gamma}$ 乘 $\alpha,\gamma$ 的 Laurent 多项式。事实上 $p-1,q-1$ 都是半奇数，除法只多取 $\theta W$ 的整数幂。积分 $X^2$ 后再乘 $(\theta W)^{3/2-\ell}$ 和常数。因此 $m_2$ 是 $\alpha,\gamma$ 的 Laurent 多项式。交换两端取平均，得到只含 $\theta$ 的 Laurent 多项式，因为对称多项式由 $\alpha+\gamma=1,\alpha\gamma=\theta$ 生成，可以先乘充分高次的 $\theta$ 清分母。

在 (7) 的右侧用 (6) 提出 $K(\alpha,\gamma)$，系数为有限正常数，第二项为 $\theta$ 乘常数。故 $K(\alpha,\gamma)$ 也是 $\theta$ 的 Laurent 多项式。由 (6) 的上盖，其极点阶至多 $(j-1/2)/2<1$，于是没有负幂。恢复共同尺度，令 $\nu=j-1/2$，得
$$
       K(a,d)=\sum_{k=0}^N c_k\frac{(ad)^k}{(a+d)^{\nu+2k}} .
                                                                    \tag{10}
$$
这里没有假定任意分离核都满足 (3)。

## 正性和阶数

每个 $k$ 项等于常数乘
$$
         \int_0^\infty M^{-2}
              \overline{P_k(E_M) f_a}\,P_k(E_M) f_d\,dM,\qquad
    P_k(E_M)=2^{-k}\prod_{l=0}^{k-1}(j+2l-E_M),\quad E_M=M\partial_M .
$$
因为 $P_k(E_M) f_a=(aM^2)^k f_a$，积分常数为 $\Gamma(\nu+2k)/2$。将 (10) 极化到有限热波和，可以在任意 $C_c^\infty(0,\infty)$ 上使用该式。具体对 $a,d$ 先作右半平面的全纯延拓，左槽采用共轭参数。两边均由各自图界给出强解析波。在 $\Re a=\Re d=1$ 上两端各作 Fourier 反演，因 $M^j e^{-M^2}$ 乘 $M^2$ 的光滑紧支函数已含全部正质量紧支测试，其 Fourier 系数能支付任何固定的图多项式增长。

对测试 $F=M^{1/2}v(\log M)$，左边因 (2) 被 $D(\|v'\|^2+\nu^2\|v\|^2)$ 上盖。右边为 $L^2(dx)$ 上 $v$ 的实偶多项式乘子，若最高项 $c_N\ne0$ 则次数为 $2N$。以固定紧支 $v$ 乘高频相位，用两边界 $0\le K\le D h_j$ 即得 $N\le1$。所以现已知道
$$
                  J_j^*\kappa J_j=-D_j\partial_M^2+\rho_j M^{-2},
                     \qquad 0\le D_j\le D .                       \tag{11}
$$
两个型均在 $h_j$ 的型域连续，因一维 Hardy 不等式，故延拓不成问题。

## 首项及正弦列

按[切面平移 (5)](standard.md#切面趋向无穷)，对 (4) 的测试，$K(V_+\cap\{u<s\})$ 的期望等于
$$
          (D-D_j)s
               \int\frac{M^2}{2b}|F(b,k,M)|^2\,\frac{db\,dk\,dM}{b}
                                  +O_F(1) .
$$
这是在 $e^{-is a_0}F$ 上使用 (11)，外 $k$ 微分的首项照常抵消，$M^{-2}$ 项与相位无关。由 (4) 有 $D_j=D$。

最后取 $j=1$。对 $J_1$ 的正弦长度传递写 $u_1(z)$。由[径向传递 (1)、(3)](../../20261211-ising-c4-08-even-spectrum/radial.md)，它在 $\Re z>1/2$ 上为有界 Hilbert 向量值全纯函数，且在 $z=3/2+i\xi$ 时
$$
       (\xi^2+1/4)\|u_1(z)\|^2=D(\xi^2+1/4)+\rho_1 .
$$
两边是对数质量中 $M J_1^*\kappa J_1 M$ 的同一频率读数，精确定义为对 $F=M f$ 取 $\langle J_1 F,\kappa J_1 F\rangle$，在 $f\mapsto e^{x/2} f(e^x)$ 的酉坐标中取乘子。于是由解析唯一性，在 $1/2<\Re z<5/2$，
$$
      (z-1)(2-z)\big(\langle u_1(3-\bar z),u_1(z)\rangle-D\big)
                                     =\rho_1 .
$$
代入 $z=1$ 得 $\rho_1=0$。这一步若改用三半阶，前面的多项式将换为 $z(3-z)$，根不在条带内，不能消去 $\rho_2$。至此得 (5)。

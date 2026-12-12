# 由时间轴控制全部方向的径向变换

固定实际磁切线，以增广网为准，假定 $K(r)=r^{-2d}$，$1/2<d<3/4$。采用[单磁反演](inversion.md)、[一枚缩盘](test.md)、12 [谱上端三角不等式 (1)–(4)][triangle]的候选前提。$P_\lambda$ 投到全方向抛物线荷谱上端不超过 $\lambda$ 的交 $\mathcal B_\lambda$。$\Pi_\sigma$ 投到完整单磁空间，$\Pi_t$ 投到其中的时间轴子空间。$\mathsf I$ 是只用二点幂律构造的单磁 Kelvin 酉。$\mathsf I$ 与实 Lorentz 变换对易，因为 $j,D$ 分别协变、不变。

## 时间轴与角变量

写 $a=2d$，$E$ 为物理能量，$\omega=\mathbf p/E$ 为两维开单位盘中的速度，$\mu=m/E=\sqrt{1-|\omega|^2}$。单磁测度由[质量表示](radon.md)成为
$$
       \frac{E^{a-1}\,dE}{\Gamma(a)}\,d\nu(\omega),
       \qquad d\nu=\frac{a-1}{2\pi}
                            (1-|\omega|^2)^{(a-3)/2}\,d^2\omega .
$$
$\nu$ 是概率，$\Pi_t$ 即取角平均。以 $I_0$ 表 $\mathsf I$ 限于时间轴子空间，再沿每个 $\omega$ 分量作同一作用，记为 $\mathcal U=I_0\otimes1$。这两个酉 $\mathcal U,\mathsf I$ 一般不同。

给定 $0<\lambda<\lambda'$ 和有限 $R>0$。若
$$
           \mathbf1_{E>R}\mathsf I\Pi_t P_{\lambda'}=0,            \tag{1}
$$
则
$$
         \boxed{\qquad
             \mathbf1_{E>R}\mathcal U\Pi_\sigma P_\lambda=0 .
               \qquad}                                             \tag{2}
$$
只有输入门槛减小，输出上端仍是同一个 $R$。由[一枚缩盘](test.md)中对时间轴图的识别，(1) 等价于 $(1-E_R^S)\Pi_t P_{\lambda'}=0$。也可只在某个门槛 $\lambda''>2\lambda'$ 对一枚真实缩盘弱极限给同样上盖，因为 12 的小盘下盖使 $R_{\lambda''}$ 在 $\mathcal B_{\lambda'}$ 上恒等。此处用开盘版，内取非例外半径时门槛留严格余量，见 12 [双频稿 (2)][double]。

## 反演后的角矩

令 $v\in\mathcal B_\lambda$，$f=\Pi_\sigma v$，$g=\mathsf I f$。任一充分近恒等的实 Lorentz 变换把 $v$ 送进 $\mathcal B_{\lambda'}$，由 12 [谱上端稿][triangle]的协变公式。对 $h\in C_c^\infty((R,\infty))$，取任意充分小的 $y\in\mathbb R^2$，在 (1) 中把相应的推进移到时间轴测试，得到
$$
        \int_0^\infty E^{a-1}dE\int
          h\big(E\sqrt{1+|y|^2}+E y\cdot\omega\big)
                               g(E,\omega)\,d\nu=0.                \tag{3}
$$
对每个固定 $h$，缩小 $y$ 邻域，可把 $h(s)$ 换为 $h(s/\sqrt{1+|y|^2})$，因为支撑仍严格在带外。置 $x=y/\sqrt{1+|y|^2}$，被积测试便是 $h(E+E x\cdot\omega)$。在 $x=0$ 作任意 $n$ 阶导数，此处能量在固定紧段，得
$$
         \partial_E^n\big(E^{a+n-1}g_Y(E)\big)=0
                                               \quad(E>R)
$$
对任意 $n$ 次齐次角多项式 $Y$ 成立，$g_Y=\int\overline Y g\,d\nu$。用各低次的相同结论线性组合，便有
$$
        \boxed{\qquad
            g_Y(E)=\sum_{k=0}^{n-1}c_{Y,k}E^{-a-k}
                    \quad(E>R),\qquad\deg Y\le n .
              \qquad}                                              \tag{4}
$$
空和为零。只在类时方向的一小开片上作了积分。不能直接把 (4) 换成 $g$ 支在 $E\le R$。

## 相邻角阶的两个酉

以 $\mathscr Y_n$ 表次数至多 $n$ 的角多项式在 $L^2(\nu)$ 中去掉所有低次后的正交层。$\mathsf I$ 在这一层上是 $I_n\otimes1$，其中
$$
       I_n[E^n e^{-tE}]
               =t^{-a-2n} E^n e^{-E/t},\qquad t>0 .                \tag{5}
$$
事实上对 $\psi_{t,x}$ 的反演公式在 $x=0$ 取 $n$ 阶空间导数。右边的最高角次仅来自反演后实空间坐标的一阶导数，给 $t^{-2n}$，其余项都在低次层。先由次数归纳得低次层约化，再取正交补。要在 $E^n$ 乘齐次多项式后减去低次，乘有任意径向二次函数的低次层都已约化，故相同。每一层的 $E^n e^{-tE}$ 由 Laplace 唯一性稠密，这同时证明 (5) 及上述识别。

令
$$
 \begin{aligned}
       T_n h(E)&=E^{-a-n}\int_0^E x^{a+n-1}h(x)\,dx,\\
       V_n&=-1+(a+2n)T_n .
 \end{aligned}
$$
在 $E=e^s$、酉权 $e^{as/2}$ 下，$T_n$ 是与 $\mathbf1_{s>0}e^{-(n+a/2)s}$ 卷积，因此有界。由 (5) 对 $t$ 微分后直接积分，有
$$
        I_{n+1}=V_n I_n,\qquad
        V_n^* h(E)=-h(E)+(a+2n)E^n
                          \int_E^\infty x^{-n-1}h(x)\,dx .         \tag{6}
$$
具体在 $E^{n+1}e^{-tE}$ 上，$I_n$ 给
$t^{-a-2n-1}E^n(a+2n-E/t)e^{-E/t}$；$T_n$ 消去括号，故 $V_n$ 给 (5) 的 $n+1$ 阶。于是 $V_n$ 为酉。对 $Y\in\mathscr Y_n$ 有 $g_Y=V_{n-1}\cdots V_0 I_0 f_Y$。在 $E>R$ 上，$V_j^*$ 对 (4) 中每个幂只乘常数，对 $k=j$ 那一项乘零。因此逐次作用 $V_0^*\cdots V_{n-1}^*$ 后整份带外角矩为零。角多项式在 $L^2(\nu)$ 稠密，故得 (2)。

## 实能量零点处的整展开

在 (2) 下，$f(E,\cdot)$ 作为 $L^2(\nu)$ 值函数有整代表，写
$$
      f(E,\omega)=\sum_{k\ge0} E^k A_k(\omega),
       \qquad \|A_k\|_{L^2(\nu)}
             \le\frac{\sqrt{\Gamma(a)}\,R^{d+k}\|v\|}
                       {k!\,\Gamma(a+k)\sqrt{a+2k}}.                \tag{7}
$$
确实设 $h=\mathcal U f$，支在 $[0,R]$。对正 $t$ 用 (5) 的 $n=0$ 得
$$
   \int E^{a-1}e^{-tE}f(E)\,dE
           =t^{-a}\int_0^R x^{a-1}e^{-x/t} h(x)\,dx .
$$
右边展开 $1/t$，得 $A_k=(-1)^k\int_0^R x^{a+k-1} h(x)dx/(k!\Gamma(a+k))$。由 Cauchy 即有 (7)，据此可在正实轴乘任意正热时再求和。Laplace 唯一性得等式。

对于 $Y\in\mathscr Y_n$，带外系数和这些 Taylor 系数的关系为
$$
             \langle Y,A_k\rangle
                    =\frac{\Gamma(n-k)}{\Gamma(a+n+k)}\,c_{Y,k}
                                         \quad(0\le k<n).           \tag{8}
$$
在 (5) 上与 $f_Y$ 配对，左侧为 $\int E^{a+n-1}e^{-tE}f_Y(E)dE$，右侧为 $t^{-a-2n}\int E^{a+n-1}e^{-E/t}g_Y(E)dE$。把 (4) 的幂延伸至 $E>0$，在该权下全部零端可积。减去它们后的紧支余项在 $t\to\infty$ 只给 $O(t^{-a-2n})$。逐项比较前 $n$ 个系数得 (8)。

因而在 (1) 下，对这枚 $v$，$\mathbf1_{E>R}\mathsf I\Pi_\sigma v=0$ 等价于每个 $A_k$ 都是次数不超过 $k$ 的角多项式。此处的角多项式只用 $\omega_1,\omega_2$，不含平方根 $\mu$。下一步可用物理横坐标的实际谱带约束再缩小余量。

[triangle]: ../../20261212-ising-12-scale-flow/cone/triangle.md
[double]: ../../20261212-ising-12-scale-flow/cone/twovariable.md

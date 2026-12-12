# 从真长度角能量到三半阶变换的收缩

本页使用[循环压缩 (1)–(2)](cyclic.md)，不要求 $Cd=0$。固定非零 $d$，在 $\mathcal N_0=\overline{\mathcal P d_0}$ 的交换循环表示中写 $\mathcal N_0=L^2(\Omega,d\sigma)$，$d_0=1$，$\nu(g)$ 是 $\rho_\omega(g)$ 的乘法。$\sigma$ 与所有条件测度均为概率，后者有均值零、方差一。取
$$
 \mathcal L=L^2(d\sigma(\omega)\rho_\omega(dy)),\qquad
              \Pi_\omega^\perp=I-P_{\operatorname{span}\{1,y\}} .
$$
对 $\mathcal P$ 的乘子多项式，定义
$$
         \nabla F=\Pi_\omega^\perp h_F,\qquad
        h_F(y)=\sum_j\partial_j F\,g_j'(y),\qquad F=F(\nu(g_1),\ldots).
$$
由[循环压缩 (1)](cyclic.md)，$\|\nabla F\|^2=\mathcal E(Fd_0)$，故定义不依赖表示。并且 $\mathcal E$ 在 $\mathcal N_0$ 上可闭，因 $\mathcal E+\frac94 I$ 是闭型 $A$ 的限制。令 $L\ge0$ 为闭包对应算子，$\nabla$ 亦取闭包，则 $\|\nabla F\|=\|\sqrt L F\|$。

## 结论

在 $\mathcal N_0$ 值的正长度波上，用紧支光滑张量的闭型定义
$$
       H=-\partial_\lambda^2+(2+L)/\lambda^2,\qquad
       (Tf)(\omega,y,\lambda)
          = y f(\omega,\lambda)+\nabla\int_0^1 f(\,\cdot\,,v\lambda)\,dv .
                                                                    \tag{1}
$$
$T$ 先在紧支光滑的 $\operatorname{Dom}\sqrt L$ 值函数上使用。$\mathcal H$ 表示[三半阶变换](../tail.md)。对 $5/2\le m\le3$，
$$
      \boxed{\quad
       \int_0^\infty M^{m+1}\|(\mathcal H T f)(M)\|_{\mathcal L}^2\,dM
                         \le \|H^{(m+1)/4} f\|^2.\quad}              \tag{2}
$$
这里右侧按 $H$ 的谱演算，收缩按下文的延拓解释。若 $f\in\operatorname{Dom}\sqrt H$，则
$$
 \int_0^1 \nabla f(v\lambda)\,dv
     =\lambda^{-1}\int_0^\lambda \nabla f(r)\,dr
$$
在任意有限区间有意义，但大端未必平方可积，因为 $\sqrt H$ 只控制 $\lambda^{-1}\nabla f$。因此在一般 $f$ 上 (1) 只按局部函数和后文的齐次范数解释。实际应用的特定 $f$ 在[矩提升](gain.md)另作核验。

更一般地，取 $5/2\le m-\epsilon<m\le3,\ R>0$，记
$$
           w(M)=\frac{M^{m-3}}{1+(M/R)^\epsilon}.
$$
在所需两侧有意义时有
$$
 \boxed{\quad
    \int M^4 w(M)\|(\mathcal H T f)(M)\|^2\,dM
            \le\|H\sqrt{w(\sqrt H)} f\|^2
            \le\|\mathsf M^2\sqrt{w(\mathsf M)} f\|^2 .
       \quad}                                                       \tag{3}
$$
末端 $f$ 按循环嵌入在物理空间中，零长度上取零。这里只把 $H$ 与 $\mathsf M^2$ 的型在所用子空间上等同，不要求子空间约化 $\mathsf M$。

## 半轴的酉变换

在 $L=\beta\ge0$ 的谱分解中，$H$ 是 $\eta=\sqrt{9/4+\beta}$ 阶的 Bessel 算子 $H_\eta=-\partial_\lambda^2+(\eta^2-1/4)/\lambda^2$。以实 $z>0$ 的 Gaussian 波 $g_z(\lambda)=\lambda^{\eta+1/2} e^{-z\lambda^2}$ 定义
$$
          \mathcal B_\eta g_z=(2z)^{-1-\eta}g_{1/(4z)} .
$$
约去内积中的 Gamma 积分即得等距，两个方向作两次为恒等。此族张成在普通二次范数及任意非负幂的加权二次范数加普通范数中均稠密，对正交补作 Laplace 唯一性即可。因此 $\mathcal B_\eta$ 是酉对合。对 $\eta=3/2$ 它就是 $\mathcal H$，由正弦余弦的 Gaussian 积分直接求导可见。Gaussian 在 $H_\eta$ 算子域中，由紧支截断并将微分式在零端的 $O(\lambda^{\eta+1/2})$ 首项消去。直接微分 Gaussian 及其参数可见 $\mathcal B_\eta H_\eta g_z=M^2\mathcal B_\eta g_z$。右侧的 Gaussian 张成是乘 $M^2$ 的图核，故由自伴性得到整个谱表示。谱分解时此变换可测，例如取有理 $z$ 的可测稠密表。

取 $a=m/2$，$\zeta=a+i\xi$。在 $\log\lambda$ 作 Fourier 变换，采用酉规范。对 $h=\mathcal B_\eta f$，
$$
 \frac{1}{\sqrt{2\pi}}\int_0^\infty M^\zeta h(M)\,dM
    =D_\eta(\zeta)\frac{1}{\sqrt{2\pi}}
                   \int_0^\infty \lambda^{-\zeta}f(\lambda)
                                              \frac{d\lambda}{\lambda},
 \qquad
  D_\eta(\zeta)=2^{\zeta+1/2}
          \frac{\Gamma((\eta+3/2+\zeta)/2)}
               {\Gamma((\eta+1/2-\zeta)/2)} .                       \tag{4}
$$
对 Gaussian 这是两个 Gamma 积分的商。对一般 $h\in L^2((1+M^{m+1})dM)$，以 Gaussian 逼近，左侧在 $L^2(d\xi)$ 收敛。右侧除去 $D_\eta$ 后同样收敛，因为下文证明 $|D_\eta|\ge|D_{3/2}|$，且后者由 Gamma 比值的 Stirling 估计及无零点有严格正下界。所得逆 Fourier 变换确为 $\lambda^{-a}f(\lambda)$，由普通范数在各紧带上恢复。若只取加权二次空间，上式定义 $\lambda^{-a}f$，无须预先要求普通范数。两种 $m$ 所得的解释对普通范数有限且同时有两种权的波相容，再由谱带逼近延拓。

## 标量乘子不等式

写 $p=a+1/2$，$u=p-1$，则 $3/4\le u\le1$。对 $\eta\ge3/2$ 有
$$
    \boxed{\quad
      |D_\eta(\zeta)|^2\ \ge\
         |D_{3/2}(\zeta)|^2
           \left(1+\frac{\eta^2-9/4}{|\zeta+1|^2}\right).\quad}      \tag{5}
$$
令 $\psi$ 为 Gamma 的对数导数。对 $x>1/2$ 有
$$
   \Re\psi'(x+it)
          \ge\frac{x-1/2}{(x-1/2)^2+t^2+1/12}.
$$
事实上边界实部由 Gamma 反射公式为 $\pi^2/(2\cosh^2(\pi t))$。半平面内的实部有界，由 $\psi'$ 的级数 $\sum_{n\ge0}(n+x+it)^{-2}$ 即得，故为边值的 Poisson 积分。将边值除以 $\pi$ 得偶概率密度，二阶矩为 $1/12$，可用 $e^{2\pi t}$ 换元在 Beta 积分中求两次导数。对 Poisson 核分母取 Jensen 即得。

在 $D_\eta$ 的分母 Gamma 上用一次递推，分出模方因子 $((\eta-u)^2+\xi^2)/4$。剩下的两个 Gamma 实部相差 $u$，从 $(\eta+2-u)/2$ 至 $(\eta+2+u)/2$。对 $\eta$ 求对数导数，在该区间积分上式，分母用最大值，得
$$
 \partial_\eta\log |D_\eta|^2
       \ge \frac{2(\eta-u)}{(\eta-u)^2+\xi^2}
               +\frac{2u(\eta+1)}{(\eta+1+u)^2+\xi^2+1/3}
       \ge \frac{2\eta}{\eta^2+u^2+3u+\xi^2}.
$$
末步第一项分母不超过末式分母。第二项分母除以 $\eta+1$ 后也有同一上界，因为
$$
   (\eta+1)(\eta^2+u^2+3u)-(\eta+1+u)^2-1/3
       =\eta^3-2\eta-4/3+\eta u^2+u(\eta+1)>0
$$
在 $\eta\ge3/2,\ u\ge3/4$ 成立。积分即得 (5)，因 $|\zeta+1|^2-9/4=u^2+3u$。

## 角梯度的提升

在 (4) 的右端，$\int_0^1 f(v\lambda)dv$ 贡献乘子 $1/(\zeta+1)$。这是 $d\log\lambda$ 上可积的单侧指数卷积。两个角向输出正交，因前者为 $y$ 的倍数，后者正交于每个条件下的 $1,y$。所以在该 Fourier 变量中，(1) 给出的模方正是
$$
     \int \left(1+\frac{\beta}{|\zeta+1|^2}\right)
                                  d\|E_L(\beta)\widehat f_a(\xi)\|^2 ,
$$
其中 $\widehat f_a$ 为 $\lambda^{-a} f$ 的对数 Fourier 变换。由 (4)、(5) 及 Plancherel 即得 (2)。具体先定义由 $\mathcal B_\eta f$ 到 $\mathcal H T f$ 的有界加权变换。对两种幂权均有限的普通平方可积输入，$\lambda^{-a}T f$ 用 (1) 逐式恢复，因为梯度在 $\mathcal E$ 图闭，且 (5) 同时控制右边所需的积分。若 $Tf$ 亦为普通平方可积函数，(4) 必给普通的三半阶变换。为验证后一说法，可与质量正轴紧支光滑波配对，详见下节。

## 不同幂权的相容性

若 $F$ 在 $L^2(\lambda^{-2a}d\lambda/\lambda)$ 中，按 (4) 取 $\eta=3/2$ 所得的质量分布，在 $M>0$ 与测试 $\chi\in C_c^\infty((0,\infty))$ 的配对恰为 $\int F(\lambda)(\mathcal H\chi)(\lambda)d\lambda$。确实 $\mathcal H\chi=O(\lambda^2)$ 于零点，在大端迅降，因而该配对连续。先对正长度紧支光滑 $F$ 用 (4)，其三半阶变换有同样两端界，随后用稠密性。乘子 $D_{3/2}$ 至多多项式增长，故左端对固定测试连续。这也给出上节两种输出幂权的相容性。下文的 $T f$ 即使只满足 $\lambda^{-a}T f$ 的二次范数条件，也用此定义。

对压缩空间的质量谱输入 $h$，权 $M^4 w(M)$ 的平方范数恰是
$$
     \inf_{h=h_1+h_2}
       \left(\int M^{m+1}\|h_1\|^2dM+
                   R^\epsilon\int M^{m+1-\epsilon}\|h_2\|^2dM\right).
$$
按每一点分配二次最小值得到，两个最小分量都是 $h$ 乘以 $[0,1]$ 中的函数。若 $h$ 在普通二次空间且较低幂有限，两分量均在普通二次空间，并在较低幂下有限，第一分量另有较高幂。用 (2) 于两分量，再用输出的同一最小值公式，即得 (3) 第一式。

## 压缩的方向

$\operatorname{Dom}\sqrt H$ 嵌入物理质量型域，且型相等，先对紧支张量用[循环压缩 (2)](cyclic.md)，再用闭性。对 $s>0$ 有
$$
   \langle f,(H+s)^{-1}f\rangle
            \le\langle f,(\mathsf M^2+s)^{-1}f\rangle .
$$
这由正型预解的变分公式把所取上确界限于压缩子空间即得。因两侧一次项及零次项相同，比较函数也可换为 $x^2/(x+s)=x-s+s^2/(x+s)$。函数
$$
             w(\sqrt x)=\frac{x^{-(3-m)/2}}{1+R^{-\epsilon}x^{\epsilon/2}}
$$
是正测度对 $1/(x+s)$ 的积分。具体用负轴割面的主支，负轴上边的虚部非正，故密度为该虚部乘 $-1/\pi$，由 Cauchy 公式即可。零点阶小于一，无穷处以严格正幂衰减，两端圆弧消失。对正测度积分即得 (3) 第二式。只用单一幂 $m<3$ 时同理。以上证明中凡 $M=0$ 的乘积按 $M^4w(M)$ 的连续极限取零。

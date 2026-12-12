# 谱长度本身作径向坐标时的刚性

这一条件与[角能量稿](variance.md)的径向分离不同。这里用真正的 $\lambda=\sqrt\kappa$ 作坐标。给出一条不依赖角方向自旋正则性的充分条件。没有证明一般的内部质量具有本页要求的分离形式。

## 条件和结论

沿用[径向表示](../radial.md)。设 $\sqrt\kappa$ 没有零谱向量，内部空间为 $L^2(\mathbb R_+,d\lambda;\mathcal N)$，伸缩为 $f\mapsto a^{-1/2} f(\lambda/a)$。设内部质量 $\mathsf M$ 与输入质量 $M$ 通过 $J_t,J_w$ 交织，另有 $\mathcal N$ 上的自伴算子 $A\ge-1/4$，使 $\mathsf M^2$ 在 $C_c^\infty(0,\infty)\otimes\operatorname{Dom}A$ 上取微分式
$$
                  -\partial_\lambda^2+\lambda^{-2}A .               \tag{1}
$$

这里不要求 $A$ 的谱投影约化整个 $\mathsf M$，只需要开半轴内部的微分式。再取[截锥 (7)](../parabola.md)的支撑比较和 [02 和式 (1)](../../20261211-ising-c4-02-entropy/sum.md)的
$\|\sqrt\kappa Z_1\|^2=\pi D/4$。则 $q_\kappa=0$。证明只需两个无迹标签。要点是带支撑约束的等距传递对 (1) 的角谱只允许 $0,2$ 两个值。

## 长度平面波

取 $j=1,2$，输入变换 $\mathcal H_1=\mathcal S,\mathcal H_2=\mathcal H$，标签 $J=J_w$ 或 $J_t$，$V=J\mathcal H_j$。$V^*V=DI$。对 $A$ 的有界谱窗，记 $E$ 为该谱投影。由[径向表示 (1)](../radial.md)，当 $\Re s>1/2$，
$$
     V[\mathbf1_{r>\epsilon}r^{-s}](\lambda)
                  =\lambda^{-s}u(s)\quad(\lambda>\epsilon)
$$
且 $u_E=Eu$ 全纯，$\|u_E(s)\|\le\sqrt D$。设 $p(s)=s(s+1)$，$\alpha_j=j(j-1)$。则
$$
        \boxed{\qquad
              (p(s)-A)u_E(s)=(p(s)-\alpha_j)u_E(s+2).
              \qquad}                                              \tag{2}
$$
确实，将截断幂在 $\epsilon$ 以下光滑地切到零，不改变指定输出带上的值。光滑截断幂及其两次微分都在平方空间中，属于输入的长度平方质量算子域，在 $\epsilon$ 以上的作用是 $(\alpha_j-p(s))r^{-s-2}$。可用大端光滑截断在图范数中逼近。输出与 (1) 中角系数落在 $E$ 的紧支张量测试配对，即得 (2)。

还要用边界范数
$$
         \left\|\lim_{\delta\downarrow0}
                 u(1/2+\delta+i\xi)\right\|^2=D
                             \qquad\text{几乎处处 }\xi .          \tag{3}
$$
把长度作对数，并把波乘长度的平方根，则 $V$ 是平移不变的有界算子。Fourier 乘子是向量 $m(\xi)$，范数平方几乎处处为 $D$，平面波取 $e^{-i\xi x}$。用 $e^{-\delta|x|}e^{-i\xi x}$ 作输入，在 $x=0$ 的输出是 $m$ 的 Poisson 平均，因输入的 Fourier 变换绝对可积且乘子有界，输出可选连续版本。由支撑比较，$x>0$ 一侧输出恰是 $e^{-(\delta+i\xi)x}u(1/2+\delta+i\xi)$。取 $x\downarrow0$ 识别这两个值，再用向量值 Lebesgue 微分得 (3)。

## 递推的谱限制

对有界角谱窗，固定 $\Re s$ 充分大。由 (2) 及 $u_E$ 一致有界，$u_E(s+2n)$ 的相邻差为 $O_E((n+1)^{-2})$。极限 $b_E$ 不依赖 $s$，因为全纯有界给 $u_E'(s+2n)=O_E((n+1)^{-1})$，可以沿任何固定紧线段积分。由一致上盖，它们是同一枚范数至多 $\sqrt D$ 的向量 $b$ 的投影。于是有算子谱乘积公式
$$
 \begin{aligned}
  u_E(s)&=g_j(s) F_A(s)b_E,\\
  g_1(s)&=1,\qquad g_2(s)=(s-1)/s,\qquad
  F_\alpha(s)=\prod_{n=0}^\infty\frac{p(s+2n)}{p(s+2n)-\alpha}.
 \end{aligned}                                                      \tag{4}
$$
这是 (2) 的反向连乘，$\prod(p-2)/p=(s-1)/s$ 由望远镜乘积给出。对任意子谱窗，$b_E$ 相容。乘积在远离分母零点的紧片上一致收敛。

首先排除 $\alpha>3/4$ 的谱，唯一可能例外为 $j=2$ 时的 $\alpha=2$。对任一其余这样的 $\alpha$，取一个很小的闭谱窗 $E$ 邻域，使 $p(s)=\alpha'$ 对该窗内 $\alpha'$ 的大实根都在一个实开区间 $I$ 内，$\bar I\subset(1/2,\infty)$，$g_j$ 在 $\bar I$ 非零，且 $p(\inf I+2)>\sup E$。这里 $\sup E$ 指窗的上端。在 (4) 消去 $n=0$ 的分母，所得
$$
       (p(s)-A)u_E(s)=
           g_j(s)p(s)\prod_{n\ge1}\frac{p(s+2n)}{p(s+2n)-A}b_E
$$
由全纯延拓在整个 $I$ 成立。右边的谱乘子模在 $\bar I$ 和所选谱窗上有严格正下界。因此
$$
    \int_I\|u_E(s)\|^2ds
        \ \ge c\int d\|E_A(\alpha') b_E\|^2
                      \int_{I,\,p(s)\ne\alpha'}\frac{ds}{|p(s)-\alpha'|^2}.
$$
每个内积分均发散，故 $b_E=0$，从 (4) 和 (3) 得 $EV=0$。可数覆盖即排除相应的全部谱。这个论证同样处理连续谱。

余下 $[-1/4,3/4]$ 和可能的 $\{2\}$。在边界 $\xi\ne0$ 用 (3)、(4)。写 $\eta=\sqrt{\alpha+1/4}$，由 Gamma 函数的乘积及反射式，
$$
  F_\alpha(s)=\frac{\Gamma((s+1/2-\eta)/2)\Gamma((s+1/2+\eta)/2)}
                           {\Gamma(s/2)\Gamma((s+1)/2)},\qquad
  |F_\alpha(1/2+i\xi)|^2=
        \frac{\cosh(\pi\xi)}{\cosh(\pi\xi)+\cos(\pi\eta)} .
$$
第一式也可截断 (4) 的乘积后用 Gamma 比值的无穷极限。第二式在 $\alpha=2$ 时也成立。$|g_j(1/2+i\xi)|=1$，且所有未排除谱在有界区间内，故以 $z=1/\cosh(\pi\xi)$ 得
$$
        D=\int\frac{1}{1+z\cos(\pi\sqrt{\alpha+1/4})}\,
                              d\|E_A(\alpha)b\|^2,\qquad 0<z<1 .
$$
先在几乎处处频率成立，再用连续性。取 $z=0$ 附近的二次系数，得 $\cos^2(\pi\sqrt{\alpha+1/4})$ 的平均为零。只余 $\alpha=0,2$。这一做法只用整个 $V$ 的等距性，不在边界分别要求每个角谱窗是等距的。

在 $\{0\}$ 上 $F_0=1$，在 $\{2\}$ 上 $g_2 F_2=1$，后者先在实部充分大处约去。由 (3)、(4)，使用 $\mathcal C\mathcal H=P^*-I$，其中 $P^* f(r)=\int_r^\infty f(t)dt/t$，得到
$$
                J_t=d\mathcal H-v\mathcal C,\qquad
                              J_w=i w\mathcal S                     \tag{5}
$$
且 $Ad=2d,\ Av=Aw=0$。相位可吸收到 $w$。$d,v$ 正交，$v,w$ 由标签正交得正交。这里 $F_\alpha$ 是乘积函数，不是横轴曲线。

## 最后的二阶矩

用 [02 接触项 (1)–(3)](../../20261211-ising-c4-02-entropy/contact.md) 的 $Z_1$，由 (5)
$$
       Z_1(\lambda)=\sqrt{\pi/2}\,e^{-\lambda}
                     \big((\lambda^{-1}+1)d+v+iw\big).
$$
因 $\|v\|^2=D-\|d\|^2,\ \|w\|^2=D$，直接计算
$$
      \|\sqrt\kappa Z_1\|^2
          =\frac\pi2\left(\frac54\|d\|^2+
                                  \frac14(2D-\|d\|^2)\right)
          =\frac{\pi D}4+\frac\pi2\|d\|^2 .
$$
与输入等式比较得 $d=0$，即 $q_\kappa=0$。

**关键区别。** 在[三点例](exact.md)中，辅助长度 $\lambda$ 的确使质量具有分离式，但 $\sqrt\kappa$ 在缩放块上是 $\lambda\sin\zeta$。若改用这个谱长度，质量微分式不再具有 (1) 的无混合形式。因而不能先用辅助长度实现 (1)，又在最后的积分中换成真实谱长度。

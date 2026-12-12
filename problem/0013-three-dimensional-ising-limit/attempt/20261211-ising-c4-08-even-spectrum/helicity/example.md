# 横轴两项假设的反例

**结论。** [横轴稿](../detector.md)的测度假设、两条光线的交换假设和[截锥谱支撑 (7)](../parabola.md)合在一起，即使再加 $h=\kappa$ 和 $\mu(\{0\})=0$，也不足以推出 $F_2+G_2=0$。本例满足这些假设，并有
$$
            \boxed{\quad \tfrac12\|F_2+G_2\|^2=4,\qquad q_\kappa=4.\quad}       \tag{1}
$$
这是内部 Hilbert 空间和交换正算子值测度的模型。没有构造局域量子场论或 Ising 磁切线，也没有假设对楔间通量等同于真实应力的全光线积分。因而这里排除的是从指定方程和正性单独求解的路线。

## 角变量

固定 $C=100$。先造一个实 Hilbert 空间 $\mathcal N$，其中有四个向量 $d,e,v,w$、反射 $\mathcal R$ 和一份交换正算子值概率测度 $\nu$。反射只反转 $w$，并把 $\nu(E)$ 换为 $\nu(-E)$。用 $r>0$ 记正位置，写
$$
   \theta=\arctan r,\quad u=\cos(2\theta),\quad c=\cos(4\theta),
       \quad s=\sin(4\theta),\qquad \rho(r)=\frac4{\pi(1+r^2)^2}.
$$
在顺序 $(d,e,v,w)$ 下，要求这四向量的测度矩阵在正半轴为
$$
    \frac12\rho(r) G(\theta)\,dr,\qquad
    G=\begin{pmatrix}
       1&0&3c&3s\\
       0&1&2&0\\
       3c&2&C-1+2u-6c&-3s\\
       3s&0&-3s&C+2u
    \end{pmatrix}.                                                   \tag{2}
$$
负半轴由反射决定。下列实现确保各测度取值互相交换，并且每个标量分量都已经零均值。

* 令 $G^\circ=G-\operatorname{diag}(0,0,4+2u,4+2u)$。消去前两坐标后的 Schur 补为
$$
 \begin{pmatrix}
        C-9-6c-9c^2&-3s-9cs\\
        -3s-9cs&C-4-9s^2
 \end{pmatrix}.
$$
  对角元至少为 $76,87$，非对角元绝对值至多 $12$，故 $G^\circ>0$。第一份空间取 $L^2((0,\pi/2),2d\theta/\pi;\mathbb R^4)$，四向量的此处分量取 $(G^\circ)^{1/2}$ 的四列。$\nu$ 为按点乘法，每个 $\theta$ 上用概率
$$
             \cos^2\theta\,\delta_{\tan\theta}
                      +\sin^2\theta\,\delta_{-\cot\theta}.
$$
  均值零，方差一。正半轴的读数是 $\rho G^\circ/2$。令 $I_-=\operatorname{diag}(1,1,1,-1)$，反射为 $\theta\mapsto\pi/2-\theta$ 后乘 $I_-$。因为 $G^\circ(\pi/2-\theta)=I_-G^\circ(\theta)I_-$，对正平方根同样成立，所以四列有规定的反射性。

* 第二份空间取 $\mathbb R^2$，$d,e$ 在这里为零，$v,w$ 取 $\sqrt5$ 乘两个标准基向量。反射保持前者，反转后者。$\nu$ 在两坐标上均取同一偶概率，正半轴密度为 $\rho(r)(4+2u)/10$。确实
$$
   \int_0^\infty\rho(r)dr=\int_0^\infty r^2\rho(r)dr=1,\qquad
   \int_0^\infty u\rho(r)dr=-\int_0^\infty r^2u\rho(r)dr=1/2 .
$$
  所以第二份的方差为 $3/5$。

取直和即得 (2)。记 $K=\nu(r^2)$，这里和以下对偶次幂默认在全实轴积分。$K$ 在两份上分别为 $I$ 和 $(3/5)I$。向量之间有
$$
 \begin{gathered}
    \|d\|^2=\|e\|^2=1,\quad \|v\|^2=C,\quad \|w\|^2=C+1,\quad
    \langle e,v\rangle=2,\\
    \langle d,e\rangle=\langle d,v\rangle=0,\qquad w\perp d,e,v .
 \end{gathered}                                                       \tag{3}
$$
这也可由 (2) 和 $\int\rho c=0$ 直接验证。第二份空间很重要。若在整个模型中强制辅助长度 $\lambda$ 就是 $\sqrt h$，会漏掉这一份方差。

## 内部空间

取 $\mathcal K=L^2((0,\infty),d\lambda;\mathcal N_{\mathbb C})$，$U_a$ 为长度方向的酉伸缩 $a^{-1/2}f(\lambda/a)$。令
$$
  \mu(E)(\lambda)=\nu(\{r:\lambda r\in E\}),\qquad
                             h=\kappa=\lambda^2 K.
$$
则 $\mu$ 总质量为一、无零点原子、一阶矩为零、二阶矩为 $\kappa$，所有交换、反射和伸缩条件均成立。此处 $\lambda$ 是辅助长度，在第二份空间 $\sqrt h=\sqrt{3/5}\lambda$。

用[尾项](../tail.md)的三个酉变换，由质量到辅助长度，定义
$$
 \boxed{\qquad
     J_t=d\mathcal H-v\mathcal C,\qquad
     J_\ell=-2d\mathcal H-e\mathcal C,\qquad
     J_w=i w\mathcal S .
 \qquad}                                                             \tag{4}
$$
(3) 给 $J_t^*J_t=J_w^*J_w=(C+1)I$，$J_\ell^*J_\ell=5I$，三者正交。特别 $J_\ell^*J_t=(-2+2)I=0$。伸缩交织及反射性直接成立。$J_c=J_t+J_\ell/2=-(v+e/2)\mathcal C$，$J_w\mathcal S=i w$，$J_t\mathcal H,J_\ell\mathcal H$ 只涉及恒等和
$$
      \mathcal C\mathcal H f(\lambda)
            =\int_\lambda^\infty f(a)\frac{da}{a}-f(\lambda) .
$$
这些算子均保持支在 $[0,R]$ 的输入的辅助长度上界。因 $\sqrt h\le\lambda$ 在当前共同乘法表示中逐点成立，得到[截锥 (7)](../parabola.md)。若 $\int f\ne0$ 且 $\operatorname{supp}f\subset[0,R]$，则
$$
       \mathbf1_{\sqrt h>R}J_\ell\mathcal C f
                 =-2d\,\mathbf1_{\lambda>R}\lambda^{-1}\int f .
$$
所以 $q_\kappa=4$。此例 $hJ_c\ne J_c h_0^{\rm N}$，因为第二份空间上 $v$ 不为零，故[原函数判据 (7)](../primitive.md)中的两条精确交织没有同时出现。

## 位置曲线

对 $\psi_y(M)=M^3e^{-yM}$ 写
$$
 \begin{aligned}
   H(y)&=\sqrt{2/\pi}\,\frac{8(5y^2-1)}{(1+y^2)^4},\\
   V(y)&=-\sqrt{2/\pi}\,\frac{6(y^4-6y^2+1)}{(1+y^2)^4},\\
   W(y)&=\sqrt{2/\pi}\,\frac{24y(y^2-1)}{(1+y^2)^4}.
 \end{aligned}
$$
这是 $\mathcal H\psi_y,-\mathcal C\psi_y,\mathcal S\psi_y$ 在长度 $1$ 的值，直接作 Laplace 积分即得。取
$$
        f_\sigma=H d+V v+\sigma W w,\qquad
                     f_\ell=-2H d+V e,\qquad \sigma\in\{+1,-1\}.
$$
下标 $\sigma$ 对应 $J_{A_\sigma}=J_t-\sigma i J_w$。以 $x$ 表正探测器位置，对 $a,b\in\{+1,-1,\ell\}$ 定义位置核 $K_x^{ab}(y,z)$ 为两波对 $\mu(dx)$ 的配对密度。由 $x=\lambda r$，
$$
       K_x^{ab}(y,z)=x^{-8}\int_0^\infty
             \frac{\rho(r)r^7}2\, f_a(ry/x)^{\mathsf T}
                        G(\theta)f_b(rz/x)\,dr .                    \tag{5}
$$
这里 $f$ 表示在四个标签中按定义取出的系数列。于是可取横轴稿的 $F,G,L$ 分别为 $f_+,f_-,f_\ell$ 在自变量 $ry$ 的列，配以矩阵权 $\rho(r) r^7 G(\theta)dr/2$。矩阵和曲线的 $G$ 在 (5) 由是否带 $\theta$ 区分。所有曲线为实，故以下核等式也给完整的复内积等式。$y^2$ 权下 $H,V$ 的积分分别为 $\sqrt{2\pi},0$，见下一节。故两偏振相加后，
$$
   \|F_2+G_2\|^2=
      4\pi\int_0^\infty r\rho(r)\,dr=8.
$$
这证明 (1)。剩下的主要检验是交换假设，见[完整核验](identity.md)。

**范围。** (4) 中 $J_\ell$ 的 $d$ 分量有完整的 $\mathcal H$ 交织，$e$ 分量有余弦交织。若将上述两份辅助长度误作同一份谱长度，$v,w$ 的常数将与二阶矩冲突。选择 $h=\kappa$ 只要求在第二份空间将谱长度缩短固定倍数，所有支撑上界仍成立。

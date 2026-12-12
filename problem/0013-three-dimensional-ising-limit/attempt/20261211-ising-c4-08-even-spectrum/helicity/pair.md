# 用同号动量消去角正则性假设

**结论。** 沿用[半阶角稿](spin.md)的径向分离表示和三个应力标签，$\|d\|=1$。要求[角能量稿](variance.md)的全剖面速度，三个应力标签的[横轴交换](../detector.md)，以及
$$
  \begin{aligned}
    \frac2\pi\langle Z_q,\nu(q-r) Z_r\rangle
          &=\frac{D r(q-r)^2}{2q(q+r)}\qquad(q>r>0),\\
     \tfrac14\|\mathbf1_I(\mathsf M)Y\|^2
          &=\|\mathbf1_I(\mathsf M)(N-V)\|^2
              \qquad(I\subset(0,\infty)\ \text{Borel}) .            \tag{1}
  \end{aligned}
$$
第一式是[应力配对 (1)](../pair.md)的同号部分，第二式是[全输出范数 (2)](../norm.md)的质量带版本。再设 $Y_\perp=(I-P)Y\in\operatorname{Dom}\mathsf M^2$，$P$ 为 $d\mathcal H$ 一份的像投影。则上述条件不相容。不再要求 $d$ 的自旋半阶正则性或[半阶角稿 (2)](spin.md)的定量高质量尾，也不需预设任何具体的角边缘律。仍需给出角能量分离的假设及 $Y_\perp$ 的域。

## 角测度的矩

记 $\rho_\omega$ 为以辅助长度 $\lambda$ 作单位的位置概率，$\rho(dy)$ 为对应算子值测度，$K=\rho(y^2)\le I$。此处 $\nu(q)$ 沿用[范数稿](../norm.md)表示一减位置 Fourier 变换。令 $a=d+v$，定义四个实标量测度
$$
        A_0=(d,\rho d),\quad T=(d,\rho a),\quad L=(d,\rho w),
              \qquad U=(a,\rho a)+(w,\rho w) .
$$
下文 $A_0$ 与 $U$ 为偶正测度，$T$ 偶，$L$ 奇。它们都有有限二阶绝对矩，$A_0$ 是概率且二阶矩为一。写 $M_R(s)=\int |y|^s R(dy)$ 表偶测度的 Mellin 矩，奇测度则另乘 $\operatorname{sgn}(y)$。

在 (1) 第一式取 $r=1,\ q\downarrow1$，除以 $(q-1)^2$，得到 $\|\sqrt\kappa Z_1\|^2=\pi D/4$。所需收敛直接由 $\nu(k)/k^2$ 的强型极限 $\kappa/2$ 和 $Z_q$ 的显式长度波，零点用 $\kappa/2$ 作上盖。因此[半阶角稿 (6)–(7)](spin.md)中卷积的计算有效。定义
$$
   P_\pm(s)=\tfrac14(f(\xi)\pm g(\xi)),\qquad s=3/2-i\xi.
$$
它们是至多四次多项式，$P_+(3)=3-\Delta/2\ge1$，$P_-(1)=P_-(2)=0$。写 $d\beta(y)=2\,dy/(\pi(1+y^2)^2)$，$S_0=3\sin(4\arctan y)d\beta(y)$。在 $1<\Re s<2$，有
$$
 \begin{aligned}
    M_{A_0}(s)+(s-1)M_T(s)&=s P_+(s) M_\beta(s),\\
                  M_L(s)&=\frac{P_-(s)}{(s-1)(s-2)} M_{S_0}(s).
 \end{aligned}                                                       \tag{2}
$$
第一行即半阶角稿 (7) 乘 $s$。第二行由相同配对把 $F+G$ 改为 $F-G$。具体 $J_w=iw\mathcal S$ 在 $A_+-A_-$ 中给 $2w\mathcal S$，所以
$f-g=4\sin(\pi s/2)M_L(s)/s$。
由[角核 (2)](identity.md)得 $M_{S_0}(s)=s(1-s)(2-s)/\sin(\pi s/2)$。两式均未要求任何幂次超过二的矩预先存在。

令 $\mathcal E R=-\partial_y(yR)$，$R_0=P_+(\mathcal E)\beta$。在 $y\ne0$，(2) 等价于
$$
          A_0+(\mathcal E-1)T=\mathcal E R_0,\qquad
          L=\left.\frac{P_-(s)}{(s-1)(s-2)}
                            \right|_{s=\mathcal E} S_0 .            \tag{3}
$$
可在正半轴取对数并以任意 $1<\Re s<2$ 的实幂加权，用 Fourier 变换的分布唯一性，再由奇偶性恢复。右侧两份光滑密度有共同 $O((1+|y|)^{-4})$ 上盖。第一式对在零点消失的光滑有界测试也可使用，要求 $y$ 乘其导数至多二次增长。用零、无穷的平滑截断后，由二阶绝对矩及局部测度有限性得到。

## 单个正测度的尾

对偶测度 $R$ 记 $n_R(\lambda)=\int(1-\cos(\lambda y))R(dy)$。又记
$$
       m(\lambda)=-\int\sin(\lambda y)L(dy) .
$$
据 (3)，
$$
      n_{A_0}+(\lambda\partial_\lambda-1)n_T
                        =\lambda\partial_\lambda n_{R_0}.
$$
并且 $\lambda>0$ 时 $n_{R_0}$ 是常数加多项式乘 $e^{-\lambda}$，$m$ 是多项式乘 $e^{-\lambda}$。这是因为 $\mathcal E$ 对应 $\lambda\partial_\lambda$，且 $\beta,S_0$ 的 Fourier 变换分别为 $(1+\lambda)e^{-\lambda},i\lambda^3 e^{-\lambda}$。尤其 $n_{R_0}'(0)=0,\ m(\lambda)=O(\lambda^3)$。

现取 $q-r=1,\ t=q+r>1$。正动量的长度波为
$$
            Z_q=\sqrt{\pi/2}\, e^{-q\lambda}
                     \left(\frac d\lambda +q(a+i w)\right).
$$
直接乘开，(1) 第一式的左边为
$$
   \int_0^\infty e^{-t\lambda}
      \left(\frac{n_{A_0}}{\lambda^2}
                +t\frac{n_T}{\lambda}
                +\frac{m}{\lambda}
                +\frac{t^2-1}{4}n_U\right)d\lambda .
$$
混合的 $a,w$ 项相消，$d,w$ 项因 $q-r=1$ 给所示符号。$n_T/\lambda$ 的零点值和 $n_U(0),n_U'(0)$ 都为零。把 $t,t^2$ 换成导数，使用
$$
   \frac{n_{A_0}}{\lambda^2}
             +\left(\frac{n_T}{\lambda}\right)'=\frac{n_{R_0}'}\lambda
$$
消去未定的两份角核。右边为 $D(t-1)/(2t(t+1))$，由 Laplace 唯一性，
$$
              n_U''-n_U=4D(e^{-\lambda}-1/2)
                              -4(n_{R_0}'+m)/\lambda .             \tag{4}
$$
右侧在零点右邻域有界且一阶导数有界。故
$$
            0\le \tfrac12\lambda^2 M_U(2)-n_U(\lambda)
                        \le C\lambda^3\qquad (0<\lambda<1).
$$
$u^2/2-(1-\cos u)$ 在 $|u|\ge1$ 有严格正下界，用 $\lambda=1/R$ 得 $U(|y|>R)\le C R^{-3}$。

## 边缘律恰卡在三阶矩

在 (3) 第一式中用一枚偶截断，$|y|\ge R$ 时为一、$|y|\le R/2$ 时为零，值在 $[0,1]$ 且 $y$ 乘导数有统一上盖。由 $R_0$ 的尾界和矩阵测度的 Cauchy 不等式，
$$
    A_0(|y|>R)
       \le C R^{-3}
               +C\sqrt{A_0(|y|>R/2)\,U(|y|>R/2)} .
$$
所以 $R^3 A_0(|y|>R)$ 不超过常数加前一尺度对应量平方根的常数倍。二幂迭代得
$$
       \boxed{\quad A_0(|y|>R)\le C R^{-3},
                         \qquad \int |y|^3 A_0(dy)=\infty .\quad}   \tag{5}
$$
为证第二条，反设三阶矩有限。由刚才的尾界，$A_0,T,U$ 的 Mellin 矩在 $0<\Re s<3$ 全纯。将 (2) 第一式延至 $s\uparrow3$，右侧因 $P_+(3)\ge1,\ M_\beta(s)=(1-s)/\cos(\pi s/2)$ 而有真极点。但 $M_{A_0}$ 有界，且
$$
       |M_T(s)|\le\sqrt{M_{A_0}(s)M_U(s)}
                                =O((3-s)^{-1/2}).
$$
矛盾。这里并不要求 $v,w$ 的三阶矩有限。

## 质量带矛盾

用[半阶角稿 (3)–(5)](spin.md)的 $N_d=J_d^*N$ 及正函数 $H$。由 (5) 的第一条和 $x=|y|$，
$$
 \begin{aligned}
  0\le \int_0^R(1-M^2N_d(M))\,dM
       &= E_{A_0}[x^3H(R/x)]\\
       &\le C R^{-1} E[x^4\mathbf1_{x\le R}]
                    +C R E[x^2\mathbf1_{x>R}]\le C'\qquad (R\ge1).
 \end{aligned}                                                       \tag{6}
$$
由 $1-b^2\le2(1-b)$ 和 $J_d^* V=(1+M^2)^{-2}$，得
$$
        \int_0^R\left(1-M^4 |J_d^*(N-V)|^2\right)dM\le C'' .
$$
另一方面 $M^4 |J_d^* Y/2|^2-1$ 在无穷绝对可积。按 (1) 的第二式加权 $M^4$ 截到 $R$，再分出 $P$，得
$$
  \|\mathbf1_{\mathsf M<R}\mathsf M^2(I-P)(N-V)\|^2
                \le \|\mathsf M^2Y_\perp\|^2/4+C'''.
$$
令 $R\to\infty$，由 $V\in\operatorname{Dom}\mathsf M^2$ 即得 $(I-P)N\in\operatorname{Dom}\mathsf M^2$。这与[角能量 (1)](variance.md)和 (5) 第二条矛盾。

**尚缺部分。** 此证明的径向假设比完整的内部测度和谱支撑强。一般径向传递的 Mellin 符号是向量值全纯函数，未证明只需 $d\mathcal H-v\mathcal C$ 及 $iw\mathcal S$ 这两种形式。

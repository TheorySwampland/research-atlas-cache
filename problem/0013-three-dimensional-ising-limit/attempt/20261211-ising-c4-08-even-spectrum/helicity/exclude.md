# 联合谱情形排除非零泄漏

**命题。** 在[联合谱稿](joint.md)的假设下，再采用本端[径向公式 (6)](../radial.md)、06 的[三变量式 (2)](../../20261211-c4-06-exterior-response/scalar/triple.md)和[两次差式 (2)](../../20261211-c4-06-exterior-response/scalar/variance.md)，则
$$
               \boxed{\quad d=0,\qquad q_\kappa=0 .\quad}           \tag{1}
$$
这是上游色散、全输出及质量型各项候选输入下的条件结论。主要额外条件是 [ward 的角算子 $A$ 与联络 $C$](../ward/connection.md) 强对易。没有要求 $C$ 的谱也约化质量、$C$ 有谱隙或边缘律有额外矩。以下的 $A_0$ 是长度能量，避免与角算子 $A$ 混淆。

## 范数和式

取 $\Lambda=\sqrt\kappa$，写
$$
     A_0=\|\Lambda Z_1\|^2=\pi D/4,\qquad
     P=\|\Lambda v'_1\|^2,\qquad Y_2=\|\kappa Z_1\|^2,\qquad
                 J_0=2B-\|\nu(1)Z\|^2 .
$$
这里 $\nu(1)=I-\mu(e^{ix})$ 如[全范数稿](../norm.md)，$B=\Re\langle Z,\nu(1) Z\rangle$。联合谱稿中 $d=u_t(1)$，其谱只在 $(\eta,c)=(3/2,0)$，该谱上 $u_t(s)=d$。所以 $(d,u_t(2))=\|d\|^2$。由本端[径向公式 (6)](../radial.md)及[全范数 (4)](../norm.md)，用 $V(1)$ 表无量纲位置的一次绝对矩，
$$
             B=\frac{\pi^2}{4}(d,V(1)d)=\frac{\pi}{2}\|d\|^2 .       \tag{2}
$$

06 的三变量式在 $p,r>0$ 给
$$
    \langle \Lambda Z_p,\Lambda Z_r\rangle
        =\frac{2\pi D pr}{(p+r)^3}+2(p-r)^2 F(p,0,-r).
$$
其在 $p=r=1$ 的混合导数等于 $P$，因为 $Z'_p=-v'_p$，导数在长度一次权下强存在，见 [02 和式](../../20261211-ising-c4-02-entropy/sum.md)。第一项给 $A_0$，第二项给 $-4F(1,0,-1)$。这里只需连续性，取四点混合差商的两个增量相同即可。代入 06 的两次差式 $Y_2/4=3A_0/4+2F(1,0,-1)-J_0$，得
$$
      \boxed{\qquad B\le J_0=\frac54 A_0-\frac12 P-\frac14Y_2 .\qquad}  \tag{3}
$$
下界来自同一标量概率上两个独立位置的平均绝对差不小于一个位置的平均绝对值。特别 (3) 用到了全输出式。

## 联合谱上的径向积分

采用[联合谱 (1)、(3)、(6)](joint.md)。$Z_1$ 的两个反射奇偶部分在计算 $A_0,P,Y_2$ 时可分别取平方范数相加，因为长度和伸缩保持横反射。每份上，在谱点 $(\eta,c)$，忽略与 $\lambda$ 无关的向量因子，径向波是
$$
      z(\lambda)=\lambda^{-ic} f_\eta(\lambda),\qquad
      f_\eta(\lambda)=\lambda^{1/2}K_\eta(\lambda),\qquad
       f_\eta''=\left(1+\frac{\eta^2-1/4}{\lambda^2}\right)f_\eta .
                                                                    \tag{4}
$$
这里 $K_\eta(\lambda)=\int_0^\infty e^{-\lambda\cosh t}\cosh(\eta t)\,dt$。直接对 $t$ 分部积分即得微分式。验证波形时，对 [02 接触 (3)](../../20261211-ising-c4-02-entropy/contact.md) 在 $\Re s=3/2$ 作长度 Mellin 变换。两项依次给
$\sqrt{\pi/2}\,\Gamma(s-1)s u_t(s)$ 和
$\sqrt{\pi/2}\,\Gamma(s-1)(s-1) u_w(s)$。
按联合谱 (3) 两者的标量因子均为 $\sqrt{\pi/2}\,\Gamma(s)F_{\eta,c}(s)$。由 Gamma 倍元式，这等于 $2^{ic}$ 乘 $z$ 的 Mellin 变换。后者可直接代 (4) 的积分表示，先积 $\lambda$ 得 Gamma 因子，再对 $(\cosh t)^{-(s+1/2-ic)}\cosh(\eta t)$ 以 $e^{2t}$ 换元作 Beta 积分。$2^{ic}$ 为单位相位。以上可先在联合谱紧片上作二次可积变换，再穷尽。例外点 $\eta=3/2,c=0$ 上波为 $\sqrt{\pi/2}(\lambda^{-1}+1)e^{-\lambda}$，直接用接触稿也相同。

对各谱点，以相同符号 $A_0,P,Y_2$ 暂记该点贡献。由 $Z_p(\lambda)=pZ_1(p\lambda)$ 于 $p>0$，
$$
    A_0=\int\lambda^2 f_\eta^2,\qquad Y_2=\int\lambda^4 f_\eta^2,
    \qquad P=\int\lambda^2 |(1+\lambda\partial_\lambda)z|^2 .
$$
对 $\eta<1$ 及例外点，积分可逐点分部，零点用 (4) 得 $f_\eta=O(\lambda^{1/2-\eta}(1+|\log\lambda|))$，$\lambda f_\eta'$ 同阶，远端指数衰减。设 $T=\int\lambda^4(f_\eta')^2$。分别将微分式乘 $\lambda^4 f_\eta$ 及 $\lambda^5 f_\eta'$，得
$$
       T=(25/4-\eta^2)A_0-Y_2,\qquad
       5T=5Y_2+3(\eta^2-1/4)A_0 .
$$
因此
$$
    \boxed{\quad
       Y_2=\frac45(4-\eta^2)A_0,\qquad
       P=(17/4-\eta^2+c^2)A_0-Y_2 .\quad}                           \tag{5}
$$
第二式展开平方即 $P=T+(c^2-2)A_0$。没有将不同谱点的相位混成同一标量系数。

## 矛盾

由 (5)，(3) 右端在每点等于
$$
     \left[\frac3{10}(\eta^2-1/4)-\frac12 c^2\right] A_0 .
$$
用 $\pi/2$ 作共同单位。例外点的 $A_0$ 为 $(5/4)\|d\|^2$，故对 $J_0$ 贡献 $(3/4)\|d\|^2$。其余点用两份 $\tau_j$ 的和 $\tau$。按联合谱式 (6) 后的积分，每点 $A_0$ 对 $d\tau$ 的密度是
$$
                    \frac{1-\eta^2}{3}=\frac14-\frac x3,\qquad
                                      x=\eta^2-\frac14 .
$$
因此由[联合谱 (1)](joint.md)，
$$
 \begin{aligned}
  \frac{2J_0}\pi
     &=\frac34\|d\|^2+
             \int\left(\frac3{10}x-\frac12c^2\right)
                       \left(\frac14-\frac x3\right)d\tau\\
     &=\frac34\|d\|^2+\int
                   \left(\frac1{10}c^2-\frac1{10}x^2+\frac{x c^2}6\right)d\tau\\
     &\le \frac34\|d\|^2+
                \left(\frac1{10}+\frac18\right)\int c^2d\tau
       =\frac{39}{40}\|d\|^2 .
 \end{aligned}
$$
用到了 $\int x\,d\tau=3\int c^2d\tau$，$\int c^2d\tau=\|d\|^2$ 以及 $x\le3/4$。与 (2)–(3) 合用即得 $\|d\|=0$。由[径向稿 (2)](../radial.md)得 (1)。

**剩余问题。** 此处排除所有满足强对易角分解的实现，不用先走[三阶矩提升](../ward/gain.md)。当联络与角能量不强对易时，(4) 的单角径向积分及[联合谱 (1)](joint.md)都不能直接使用。

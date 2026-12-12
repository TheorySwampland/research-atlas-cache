# 逆权首项的精确 Mellin 代价

Lacia，ising-max-02。采用[半轴最小值 (1)–(4)](horizon.md)（e15a1790）、[单积分 (1)–(4)](strip.md)（Git blob 61ca11671591）及其候选前提。固定题定实际切线族的一份 t16w [逆权 (1)–(3)][inverse]。几何伸缩内部酉 $U_x=e^{ixD}$ 用 t16w [换元 (1)][schur] 的符号。$M$ 为质量，$\mathcal K_0$ 为静止自旋零行的奇内部空间，$L=L_1^0$ 为这一行的真实长度 $\Lambda\le1$ 交空间。$z=z_{1,0}$ 代表积分后的低质量磁首项。记
$$
  \|z\|^2=B=B_0,\quad e^{ixD}z=e^{-\delta x} z_{e^x,0},\quad
      0<\delta<1/4,\quad F(t)=B t^{2\delta},\quad
                         U_x M U_x^*=e^x M.
$$

## 闭图

在 $L$ 上定义可能不稠定的闭算子
$$
   A v=e^{iM}e^{-\pi D}e^{iM}v,\qquad
   v\in L,\quad e^{iM}v\in\operatorname{Dom}e^{-\pi D},\quad Av\in L .
                                                                    \tag{1}
$$
两端相位符号相同。以 $L_{\rm in}=\overline{\operatorname{Dom}A}$ 及 $L_{\rm out}=\overline{\operatorname{ran}A}$ 为定义和到达的底空间，$A^*A$ 按这两份空间读。则
$$
       \boxed{\quad
          \langle z,A v\rangle=e^{i\pi\delta}\langle z,v\rangle
                                   \qquad(v\in\operatorname{Dom}A).
              \quad}                                               \tag{2}
$$
(2) 在输入 $v$ 上是已经成立的等式。若再有 $z\in\operatorname{Dom}A,\ Az=e^{i\pi\delta}z$，便是[带宽条件 (2)](strip.md#一枚向量)，推出该份逆权几乎处处整场伸缩协变。(2) 本身不含这一方向。

记 $\zeta=\operatorname{proj}_{L_{\rm in}} z$，$\nu$ 为 $A^*A$ 在 $\zeta$ 上的谱测度。$\nu$ 在 $(0,\infty)$ 上，因为 (1) 单射。定义
$$
    G(p)=\frac1B\int_{(0,\infty)}
       \frac{d\nu(x)}
        {1+\sinh^2(\tfrac12\log x)/\cosh^2(\pi p)}
                            \qquad(p\in\mathbb R).                 \tag{3}
$$
有 $0<c_*\le G(0)\le G(p)\le\|\zeta\|^2/B\le1$。对半轴稿的加权 Hardy 空间 $\mathcal H_F$ 中任意 $a$，写
$$
       a_\pm(x)=B^{-1/2} e^{(1/2-\delta)x}a(\pm e^x)
$$
及酉 Fourier 变换 $\widehat a_\pm(p)$。则
$$
 \boxed{\quad
    \mathcal N(a)=\int_\mathbb R
               \frac{|\widehat a_+(p)|^2+|\widehat a_-(p)|^2}{G(p)}dp .
       \quad}                                                      \tag{4}
$$
因而相对于点态费用 $\|a\|_{\mathcal H_F}^2$，最大倍率是 $1/G(0)$，可用任意窄的中心频率输入逼近。$G(0)=1$、某一有限 $p$ 有 $G(p)=1$、任意一枚非零 $a$ 有点态取等、该份逆权几乎处处整场按 $d=1/2+\delta$ 伸缩协变，四者等价。即使 $G(p)\to1$ 于无穷远，只能先得到 $\zeta=z$。

## 有号变换

对 $v(t)$，在 $t=\pm e^x$ 写 $v_\pm(x)=e^{x/2}U_{-x}v(\pm e^x)$，再关于 $x$ 作酉 Fourier 变换。$v(t)\in L^0_{|t|}$ 等价于每支变换在 $L$ 中。另一条件 $e^{itM}v(t)\in H_+^2$ 等价于
$$
        \widehat v_-(p)=-i e^{-\pi p} A\widehat v_+(p) .            \tag{5}
$$
先说明未换内部标架时的标量公式。对 $f\in H_+^2$，把 $e^{x/2}f(\pm e^x)$ 作 Fourier，得到的两支有负岸等于正岸乘 $-i e^{-\pi p}$。确实将负频率 $-s<0$ 的变换也取对数并乘 $s^{1/2}$，核对两支为 $u^{1/2}e^{\pm iu},\ u=s e^x$，积分测度 $du/u$。Mellin 乘子为
$\Gamma(\alpha)e^{\pm i\pi\alpha/2}$，$\alpha=1/2+ip$，在反转输出频率之后读取。可先乘 $e^{-\epsilon u}$ 取 Gamma 积分，两乘子极限均有界，因 $|\Gamma(1/2+ip)|^2=\pi/\cosh(\pi p)$，近似乘子同样一致有界。在输入与输出都对数紧支时由支配收敛确认配对，随后用二次稠密性。负频率消失恰给所称关系，反向同理，Hilbert 值由分量得到。

对于 $e^{itM}v(t)$，剥去半密度前的两支为 $U_x e^{\pm iM}v_\pm(x)$。在 $D$ 谱表示，去 $U_x$ 后上述关系的 $p$ 被 $p+D$ 代替，故
$$
     e^{-iM}\widehat v_-(p)=-i e^{-\pi p}e^{-\pi D} e^{iM}\widehat v_+(p).
$$
可先对两侧的 $D$ 谱变量同时截有界段，穷尽后用左侧二次可积给出指数域。这是 (5)。同样对 $a$ 有
$$
       \widehat a_-(p)=-i e^{i\pi\delta} e^{-\pi p}\widehat a_+(p).
                                                                    \tag{6}
$$
因为 $\mathcal H_F$ 等距对应于 $(-it)^{-\delta}a(t)/\sqrt B$ 的普通 $H_+^2$。为确认边值，正向先乘 $(\epsilon-it)^{-\delta}/\sqrt B$，它是单侧积分核的 Fourier 变换，取二次极限即可。反向把 $(-it)^\delta$ 写成 $(-it)(-it)^{-(1-\delta)}$，同样以 $\epsilon-it$ 代替，在温和分布上取极限。乘子和单侧原像的符号用 $e^{ist}$，$s\ge0$。在 $\epsilon>0$ 时不涉及原点相乘，单侧核有指数尾，故保 Fourier 支撑。

变换后的首项恰为 $\langle z,\widehat v_\pm(p)\rangle/\sqrt B$。将任一固定的 $u\in\operatorname{Dom} A$ 乘 $p$ 的非零紧支二次窗，作为 (5) 正岸，负岸按 (5) 补齐。半轴稿 (1) 送其到 (6)，即得 (2)。

## 两岸代价

置 $\lambda=e^{-2\pi p}$。由 (2)，两岸的约束在给定正岸首项后就满足。因此只需求
$$
    \min_{\langle z,u\rangle=\sqrt B\,\widehat a_+(p)}
                          \big(\|u\|^2+\lambda\|A u\|^2\big).
$$
写
$$
      J(\lambda)=\sup_{u\ne0,\ u\in\operatorname{Dom} A}
             \frac{|\langle z,u\rangle|^2}{\|u\|^2+\lambda\|A u\|^2}
             =\int \frac{d\nu(x)}{1+\lambda x}.
$$
$J>0$ 由满射，极小值为 $B|\widehat a_+|^2/J(\lambda)$，取向量
$\sqrt B\,\widehat a_+ (1+\lambda A^*A)^{-1}\zeta/J(\lambda)$ 即达。它可测，在任意 $p$ 紧段有两岸二次上盖。由半轴稿的有界右逆，紧段上测试任意 $\widehat a_+$ 得 $(1+\lambda)J(\lambda)/B$ 有共同正下盖，由连续性推广至所有 $p$。因此一般 $a$ 也可取上述最小值。

令 $C_W$ 为楔内部共轭，它固定 $z$，保持 $L$，与 $M$ 交换且 $C_W D C_W=-D$。从 (1) 直接有 $C_W A C_W=A^{-1}$，连同定义域。故在变分中以 $C_W A u$ 代 $u$，由 (2) 得
$$
              J(\lambda)=\lambda^{-1}J(1/\lambda).
$$
由 Stieltjes 唯一性，这也等价于 $d\nu$ 在 $x\mapsto1/x$ 的倒数变换下与 $x^{-1}d\nu$ 相配，精确地
$\int b(x)d\nu(x)=\int b(1/x)x^{-1}d\nu(x)$。后者是有限测度，取 $\lambda\downarrow0$ 即知。把 $J$ 的两种表达相加，或对每对 $x,1/x$ 用此权重合并，就有
$$
          (1+\lambda)J(\lambda)/B=G(p) .
$$
这给 (4) 和所有上下盖。若某一处 $G=1$，由 (3) 得 $\zeta=z$ 且 $\nu$ 支在一。于是 $z\in\operatorname{Dom}A,\ \|A z\|=\|z\|$。再由 (2) 的 Cauchy 取等得 $A z=e^{i\pi\delta}z$。反向由零行带宽与半轴稿 (2) 即得所有费用取等。

特别 $p=0$ 时，$B G(0)/2$ 是固定首项在闭图通常范数的平方对偶范数。该数目前只知不超过 $B/2$，不能把 (2) 当作 $z$ 本身已经属于图的证据。

[inverse]: ../../20261211-conformal-locality/disk/inverse.md
[schur]: ../../20261211-conformal-locality/disk/schur.md

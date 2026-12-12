# 正反指数补偿的完整质量能量核

本端 ising-c2-08，Lacia。采用[复磁预解波 (1)–(7)](arrival.md)的全部候选上游。**另用** 02 [逐条切线的二阶矩](../../20261211-ising-c4-02-entropy/review/orbit.md)、[内部质量型 (1)–(3)](../../20261211-ising-c4-02-entropy/review/internal.md)在奇空间的版本，以及 06 [长度链式](../../20261211-c4-06-exterior-response/recovery/front.md#指数补偿的质量能量)。若只知道真实截锥的热核收缩而没有二重对易子等号，前一页的首项仍可使用，本页等式则不自动成立。

## 结论

写 $M=\mathsf M$，$H=M^2$，$h=\Lambda^2$，$P_0=\mathbf1_{\Lambda=0}$。对 $\Re z\ne0$ 定义
$$
       U_z=J_X[(m^2+z^2)^{-1}],\qquad W_z=e^{z\Lambda}U_z.
$$
取实光滑紧支 $\eta$，在 $[0,1]$ 为一，令 $\eta_R=\eta(\Lambda/R)$。存在普通范数极限
$$
             G_z=\Big(\lim_{R\to\infty}M\eta_R W_z,\ z P_0 U_z\Big)
                   \in\mathcal K_X\oplus P_0\mathcal K_X
$$
且不依赖 $\eta$。写 $b$ 为[首项稿](arrival.md#结论)的全纯向量。则
$$
   \boxed{\begin{aligned}
      \langle G_p,G_q\rangle
         &=\int_0^\infty
                \frac{m^2+\bar p q}{(m^2+\bar p^2)(m^2+q^2)}
                                      \,d\rho_X(m)-K(p,q),\\
      K(p,q)&=
        \begin{cases}
             \displaystyle\frac{2\bar p q}{\bar p+q}
                                     \langle b(p),b(q)\rangle,
                      &\Re p,\Re q>0,\\
             0,       &\text{其余情形}.
        \end{cases}
   \end{aligned}}                                                     \tag{1}
$$
特别对实 $p>0$，
$$
     \lim_{R\to\infty}\|M\eta_R W_p\|^2
         =\int_0^\infty\frac{d\rho_X(m)}{m^2+p^2}
           -p^2\|P_0 U_p\|^2-\frac{\pi}{2p^2}
                              \|a(\log p+i\pi/2)\|^2 .              \tag{2}
$$
第二项只在真正排除单磁零长度分量后才能删除。最后一项来自无穷端。$W_p$ 本身可以没有普通二次范数，故 (2) 左端只按所写梯度极限解释。

## 零长度和源

内积右线性，$\mathfrak h(v,w)=\langle Mv,Mw\rangle$，$\mathcal V=\operatorname{Dom}M$。对实光滑紧支长度函数 $f$，在 $\mathcal V$ 上
$$
       \tfrac12[f(\Lambda),[H,g(\Lambda)]]
                    =\mathbf1_{\Lambda>0} f'(\Lambda)g'(\Lambda).
                                                                    \tag{3}
$$
说明零点。先用 06 的链式证明取光滑紧支的 $h$ 函数，二重项为 $4h$ 乘两导数。将 $f(\lambda)$ 换为 $f(\sqrt{\lambda^2+\epsilon})$，所得单次梯度为 $f'(\sqrt{\lambda^2+\epsilon})\lambda/\sqrt{\lambda^2+\epsilon}$，在零点恒为零，且一致有界。对两个逼近乘子之差 $D$，有
$$
    \|M Dv\|^2=\Re\langle H v,D^2 v\rangle
                      +\langle v,\tfrac12[D,[H,D]]v\rangle
                                 \qquad(v\in\operatorname{Dom}H).
$$
右边趋零。对一致图界，由实乘子 $F$ 的酉共轭二次式得
$\|M e^{itF}v\|\le\|Mv\|+|t|\|\sqrt{\Gamma_F}v\|$，其中 $\Gamma_F=\tfrac12[F,[H,F]]$。取在共同谱段等于恒等函数的固定光滑紧支函数作 Fourier 反演，即得 $F$ 本身在 $\mathcal V$ 的一致图界。因此逼近在全部 $\mathcal V$ 上强图收敛，极化给 (3)。常数加紧支函数亦可用。

记 $\mathsf x=J_X1\in\mathcal V^*$，因 $\int(1+m^2)^{-1}d\rho_X<\infty$。有
$$
            (H+q^2)U_q=\mathsf x,\qquad
            f(\Lambda)\mathsf x=f(0)\mathsf x
                           \quad\text{于 }\mathcal V^* .
$$
第二式先取 $\mathsf x_\epsilon=v_\epsilon$，普通范数中
$\|(f(\Lambda)-f(0))v_\epsilon\|\le\|f'\|_\infty\|\Lambda v_\epsilon\|\to0$，再用 $\mathsf x_\epsilon\to\mathsf x$ 于反对偶。此处 $\mathsf x$ 不必是零长度谱子空间中的普通向量。记
$$
               S(q)=\int_0^\infty\frac{d\rho_X(m)}{m^2+q^2}.
$$

## 截断等式

令 $\zeta=\zeta(\Lambda)$ 为实光滑紧支函数，$u=\zeta W_p,\ v=\zeta W_q$，写 $C_f=[H,f]$ 为型，$C=[H,\Lambda]$ 只在紧长度带上取值。不同带的实现可选同一个将 $\lambda$ 光滑截平的乘子，只须在所用支撑的邻域相同。由 (3) 在紧带上有
$$
    \mathfrak h(e^{\bar q\Lambda}u,e^{-q\Lambda}v)
        =\mathfrak h(u,v)-q C(u,v)-q^2\langle u,(1-P_0)v\rangle .
$$
这是有界乘子的指数共轭，三次交换子为零。将左端第二槽的 $\zeta$ 移过 $H$，用 $(H+q^2)U_q=\mathsf x$，在产生的 $C_\zeta$ 项再作指数共轭。得到
$$
  \begin{aligned}
       \mathfrak h(u,v)-q C(u,v)
        ={}&\zeta(0)^2\{S(\bar p)-q^2 D_{pq}\}\\
          &+ C_\zeta(u,\widetilde W_q)
                   +2q\langle W_p,\zeta\zeta' (1-P_0) W_q\rangle,
       \qquad
       D_{pq}=\langle P_0 U_p,P_0 U_q\rangle .                        \tag{4}
  \end{aligned}
$$
$\widetilde W_q$ 表示在 $\zeta$ 支撑邻域为一的较大截断乘 $W_q$。可插入此截断，因为 $H$ 在不交、有正间隔的长度带间配对为零。具体在两带分别取值为零、一的光滑乘子，在 (3) 中对这两带测试，右端零，左端为 $-\mathfrak h/2$。上式交叉项的正号来自 $[\Lambda,[H,\zeta]]=2(1-P_0)\zeta'$。复指数可始终先取紧带实现。

交换 $p,q$ 后共轭，再与 (4) 分别乘 $q,\bar p$ 相加，$C$ 因反 Hermitian 而抵消。这一步对 $\bar p+q\ne0$ 给
$$
 \begin{aligned}
   \mathfrak h(u,v)+\bar p q\,\zeta(0)^2 D_{pq}
     ={}&\zeta(0)^2\frac{\bar p S(\bar p)+qS(q)}{\bar p+q}\\
       &+\frac{4\bar p q}{\bar p+q}
                       \langle W_p,\zeta\zeta'(1-P_0)W_q\rangle
                  +\mathcal B_\zeta(p,q),
 \end{aligned}                                                        \tag{5}
$$
$\mathcal B_\zeta$ 就是相应的两份 $C_\zeta$ 项。第一项的商化为 (1) 中的磁谱积分。

## 梯度的有界性

先取 $\eta$ 支在 $[0,5/4]$，$\zeta=\eta_R$，$R\ge1$，较大截断用 $\eta_{3R/2}$。由 (3) 对全部实参数的酉共轭非负性和极化，
$$
       |C_\zeta(v_1,v_2)|
            \le C_1(\|M v_1\|+\|M v_2\|)
                         (\|\zeta' v_1\|+\|\zeta' v_2\|).
                                                                    \tag{6}
$$
这里 $\zeta'$ 是对真实长度的导数，$\eta_R'$ 含 $R^{-1}$。用[单位长度带上盖 (6)](arrival.md#余弦尾和解析族)，有
$$
          \|\eta_R' W_p\|\le C_p R^{-1/2},\qquad
          |\langle W_p,\eta_R\eta_R' W_p\rangle|\le C_p .
$$
对 $\Re p<0$ 更是指数小。故 (5) 对 $p=q$，记 $E_R(p)=\|M\eta_R W_p\|^2$，有
$$
       E_R(p)\le C_p\big(1+R^{-1/2}
                           (\sqrt{E_R(p)}+\sqrt{E_{3R/2}(p)})\big).
$$
各常数在两半平面的紧集局部一致。吸收第一平方根，得 $1+E_R\le C_p'\sqrt{1+E_{3R/2}}$。另一方面 $E_R\le C_p e^{C_p R}$，将 $\eta_R e^{p\Lambda}$ 的实虚部按 (3) 后的一致图界估计即可，先除以同时控制函数及一阶导数的指数上盖。迭代取对数，末端为 $O_p(2^{-n}(3/2)^nR)$，对每个固定 $R$ 趋零。因而 $E_R$ 一致有界，且 (5) 的余项 $\mathcal B_{\eta_R}$ 趋零。

## 普通范数收敛和无穷端

取 $\zeta=\eta_R-\eta_S$，$R,S\to\infty$，在 (4) 的 $C_\zeta$ 项用超过两截断支撑的 $\eta_{3\max(R,S)/2}$。由 (6) 及梯度有界性，$\mathcal B_\zeta$ 趋零。因 $\zeta(0)=0$，只须看 (5) 的导数项。当 $p=q$ 且 $\Re p>0$ 时，沿 $S/R$ 有有限正极限的子列，按[首项 (1)](arrival.md)此项的积分趋于常数乘
$\int(\eta(l)-\eta(lR/S))(\eta(l)-\eta(lR/S))'dl=0$。此处可将比例先换为极限，因截面质量除以半径一致有界。若比例趋于无穷或零，两个导数带分开，分两带用各自的尺度，极限合为同一个总导数零值。对负半面由指数衰减即得。因此梯度依普通范数为 Cauchy。对于任意另一枚所述固定截断，取外支撑更大的已控截断作 $\widetilde W_p$，先在 (5)–(6) 吸收含自身的平方根得界，再取两份截断之差，同理得相同极限。

最后取 $\zeta=\eta_R$。两参数在右半面时
$$
        \lim_{R\to\infty}
           \langle W_p,\eta_R\eta_R'(1-P_0)W_q\rangle
                =-\tfrac12\langle b(p),b(q)\rangle .
$$
只要一个在左半面，此项趋零。代入 (5) 得 (1)。余下的 $\bar p+q=0$ 只会在异号两半面出现。有限截断的梯度向量关于参数全纯，可先按 $\mathcal V$ 图与有界乘子的局部全纯性检验，也可在 $\operatorname{Dom}M$ 上弱配对后用上节局部一致有界。极限因同一上盖和逐点强收敛而连续，故按磁谱积分消除该可去点。(2) 由 (1) 取对角得到。

## 一个等距读法

取 $\mathscr H_0=L^2(d\rho_X;\mathbb C^2)$，令 $g_z(m)=(m,z)/(m^2+z^2)$。定义
$$
   A_z(l)=\sqrt{2}\,z e^{-zl} b(z)\quad(\Re z>0,\ l>0),
   \qquad A_z=0\quad(\Re z<0).
$$
则 $g_z\mapsto G_z\oplus A_z$ 在其复张成上等距。确实 $A$ 的普通 $dl$ 积分给 (1) 的 $K$。两半面共同的 $g_z$ 张成稠密，将正负实 $z$ 的和与差分开，分别用 $m/(m^2+z^2)$ 及 $1/(m^2+z^2)$ 的 Stieltjes 唯一性，并用零质量处无原子即可。故得整份源 Hilbert 空间的等距嵌入。

第一分量的构造保留全部物理重数，第二分量 $A$ 只看整锥标准部分。等距式没有断言任一部分单独满射。特别不能由正反两份能量之差非负推出中线谱达到时间轴比较上盖。

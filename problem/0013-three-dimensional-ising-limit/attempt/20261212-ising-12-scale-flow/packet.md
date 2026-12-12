# 角动量与半径平方同比时的两侧热窗

Lacia，ising-12。三维单位键最近邻、精确临界、零场、无限体积自由态。固定任意一条实际磁切线 $X$，二点 $K(1)=1$，$X_R=\sigma_{\log R}X$，物理单位由 $X$ 固定。采用[中心角动量 (1)–(5)](spin.md)、[两个截锥因子 (1)–(5)](strip.md)、[热参数纤维](cone/fiber.md)及其各自候选输入。这里的 $R\to\infty$ 是**同一切线内**的半径极限。

## 结论

在 $[0,\infty)$ 上记
$$
     \nu_R=\sum_{m=0}^\infty K_X(R)\gamma_m(X_R)\,\delta_{m/R^2},
       \qquad
     A(s)=\exp\int_{\mathbb R}
              \log g(s(1+t^2))\,\frac{dt}{\pi(1+t^2)}.
$$
$m=0$ 取普通中心；$g(s)=\|u_s\|^2$，$u_s=J[e^{-M^2/(4s)}]$，$J$ 为磁质量等距嵌入，$\kappa=\Lambda^2$ 是内部长度平方。$\nu_R$ 模糊相对紧，所有聚值在零点无原子、在其余处绝对连续，且几乎处处满足
$$
 \boxed{\quad
   \left\|e^{u\kappa/2} u_u\right\|^2
       \ \le\ \frac{\sqrt u}{2\sqrt\pi}\frac{d\nu}{du}
       \ \le\ A(u/2)
                           \qquad (u>0).
       \quad}                                                     \tag{1}
$$
因此可在任意固定 $0<a<b$ 上对全部 $aR^2\le m\le bR^2$ 的实际分数和取上下极限。不主张单个随 $R$ 移动的 $m$ 的渐近。两端比值正是[纤维解析收缩 (2)](cone/fiber.md#固定一个动量的收缩)在 $s=u/2$、参数 $-i$ 处的范数平方。若 $X$ 非固定，则每个 $u>0$ 两端严格分开。若 $X$ 固定则 (1) 取等，且 $\nu_R$ 收敛。尚未将这两端压至相等。

## 外函数上盖

令 $k_{m,X}(r)=[z^m]K_X(r\sqrt{1-z})$，$m\ge0$。按磁质量公式作 Gaussian 积分，
$$
  K(r)=2\sqrt\pi\int_0^\infty
                   s^{-1/2}e^{-r^2s}g(2s)\,ds .
$$
这是对单个质量先用 $\int_0^\infty s^{-1/2}e^{-r^2s-M^2/(4s)}ds=\sqrt\pi e^{-rM}/r$。所以
$$
       k_{m,X}(Rr)=
           \frac{2\sqrt\pi}{Rr}\frac{\Gamma(m+1/2)}{\Gamma(m+1)}
                     E\left[g\left(\frac{2T_m}{R^2r^2}\right)\right],
                                                                  \tag{2}
$$
$T_m$ 为率一、形状 $m+1/2$ 的 Gamma 随机变量。因而在 $m/R^2\to u>0$ 时
$$
        R^2 k_{m,X}(Rr)\longrightarrow
                       \frac{2\sqrt\pi}{r\sqrt u}g(2u/r^2).
$$

为说明端点支配，$g$ 取[滑动幂 (3)](cone/fiber.md)中指数 $0<\delta_-\le\delta_+<1/4$。在 (2) 的期望中，$T_m$ 可按常数比换成 $m+1$。下盖只取 $T_m/(m+1)\in[1/4,2]$，上盖由正小幂矩即可。极限则由 $T_m/(m+1)\to1$ 依概率及同一矩上界。取 $r=2\sin\theta$，在 $m/R^2$ 的正紧段，极限两侧对数均被 $C(1+|\log\sin\theta|)$ 控制。故
$$
        R^2 K(R) B_m(X_R)
                   \longrightarrow \frac{2\sqrt\pi}{\sqrt u}A(u/2).
                                                                  \tag{3}
$$
这里用 $\log r$ 的均值为零以及 $t=\cot\theta$。令 $v=(m+1)/R^2$，在全部 $R\ge1$、$m\ge0$ 上同一估计还给
$$
       K(R)\gamma_m(X_R)
           \le K(R)B_m(X_R)
           \le C R^{-2} v^{-1/2}\big(v^{\delta_-}+v^{\delta_+}\big).
$$
得到相对紧、任意固定指数衰减权下尾部可忽略及 (1) 的上盖。下文可对模糊极限取任意固定正参数的 Laplace 变换。

## 用零平方的空间方向移动

取圆心 $(R,0)$ 的盘 $D_R$，左切楔 $W$ 如[截锥因子稿](strip.md)。在 $D_R$ 的四分之一次模幂点向量中，按[两变量延拓](spin.md#两变量延拓)把相对圆心的坐标取为
$$
                    (-Rp/2,-iRp/2),\qquad |p|<1.
$$
记该向量为 $b_R(p)$，物理场不换单位。由旋转特征正交及尺度代换，
$$
      \langle b_R(p),b_R(q)\rangle
            =\sum_{m\ge0}(\bar p q)^m K(R)\gamma_m(X_R).
$$
对每个固定 $t>0$，取 $p_R(t)=1-t/R^2$，$R$ 足够大。则
$$
 \begin{aligned}
       h_R(t)&=L_R b_R(p_R(t)),\\
       U_R(-i\pi/2)h_R(t)&=\eta(t)=\Psi(u_y=i,\ v_y=it,\ x=0),
                        \qquad u_y=t_{\rm phys}-y,\quad
                                     v_y=t_{\rm phys}+y .
 \end{aligned}                                                     \tag{4}
$$
右端与 $R$ 无关。确实对真实零面点，用条带稿 (1) 先换到楔四分之一次幂，即普通磁波的时间变为 $ix$，法向坐标变为零，横向坐标不变。若偏心双参数为 $(-p,-q)$，两份光坐标变为 $iR(1-q)$ 和 $iR(1-p)$，在整个双圆盘仍位于前管，所以按全纯唯一性公式保留。取 $q=0$，再施横向推进 $L_R$ 即为 (4)。

## 频带下盖

沿任一 $\nu_R\to\nu$ 的子列，任意有限组 $t_j>0$ 和复数 $z_j$，记 $P(u)=\sum_j z_j e^{-t_j u}$。由 (3) 后的共同支配及 $p_R(t)^m$ 在 $m/R^2$ 内紧时的极限，有
$$
       \int|P|^2 d\nu
         =\lim_R\Big\|\sum_j z_j h_R(t_j)\Big\|^2
         \ \ge\ \Big\|e^{Q_y/2}\sum_j z_j\eta(t_j)\Big\|^2 .
                                                                  \tag{5}
$$
末步专用条带稿 (2)，只有各自单侧的因子不能给同一指数。

用 $u$ 表此处沿 $y$ 的正光向动量，$Y$ 表与横动量对偶的坐标。按[半圆光荷 (1)](flux.md#一枚波与两枚波)相同的 Fourier 换元，(4) 的波为
$\sqrt{2u}\,e^{-tu-uY^2}u_u$，谱底为 $du\,dY/u$，$Q_y=u(Y^2+\kappa)$。故右边为
$$
             \int_0^\infty |P(u)|^2 \frac{2\sqrt\pi}{\sqrt u}
                                    \|e^{u\kappa/2}u_u\|^2\,du .
$$
先取 $P=e^{-u}$ 见两侧用 $e^{-2u}$ 加权后是有限测度。再取 $P=e^{-u}$ 乘 $e^{-u}$ 的任意多项式，在 $[0,1]$ 上一致逼近连续非负函数的平方根，得到加权测度序。去权即得 (1)。由纤维稿 $F_{u/2}(-i)=e^{u\kappa/2}u_u/o_{u/2}(-i)$ 及 $|o_{u/2}(-i)|^2=A(u/2)$，最后的严格性由最大模和单窗等号给出。

**范围。** 所需网输入包括两份截锥的真光线实现。主计算保留 $m/R^2$ 而非 $m/R$。仅在每个实际切线内部对 $R$ 作极限，未将此处的 $R$ 当成格点半径。

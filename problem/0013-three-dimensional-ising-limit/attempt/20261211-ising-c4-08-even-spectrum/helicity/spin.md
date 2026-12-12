# 半阶角正则性下排除一类径向传递

**范围。** 此页放宽[二阶域稿](domain.md)中的角测度和边缘律。仍用[连续剖面页](continuous.md)的径向闭型，要求[角能量稿](variance.md)的所有剖面速度等号、$A d=2d,\ Kd=d,\ \|d\|=1$ 和实结构。标签为
$$
     J_t=d\mathcal H-v\mathcal C,\qquad
     J_\ell=-2d\mathcal H-e\mathcal C,\qquad J_w=i w\mathcal S ,
$$
其中 $v,e,w$ 是角能量零模，$d,e,v$ 反射偶，$w$ 反射奇。沿用[反例 (3)](example.md)，$J_t^*J_t=J_w^*J_w=DI$，$\|v\|^2=D-1$。$D$ 可任意。取 $\mathsf M$ 为内部质量，$M$ 表质量谱变量。其余记号按[全范数稿](../norm.md)，特别 $Y=\kappa Z_1$，$N=\nu(1)Z$，$V$ 为该稿的已知有理波。

假定三个应力标签的[横轴交换式](../detector.md)，以及 [02 的和式 (1)](../../20261211-ising-c4-02-entropy/sum.md) 中 $\|\sqrt\kappa Z_1\|^2=\pi D/4$。再要求以下输入。

* 有[全范数稿](../norm.md)中消去其它余项后的逐行等式。写成质量谱中
$$
                    N(M)-V(M)=U(M)Y(M)/2 .                          \tag{1}
$$
  $U(M)$ 为正交角谱和上的酉变换，各行是横反射再乘 $((1-iM)/(1+iM))^j$，$j\in\mathbb Z$。径向等距 $J_d=d\mathcal H$ 在该质量平凡化中对应常向量 $d_*$。这是质量与伸缩同时交织的结果。设 $\sum_j |j|\,\|(d_*)_j\|^2<\infty$。
* 写 $P=J_d J_d^*$，$Y_\perp=(I-P)Y$。假设 $Y_\perp\in\operatorname{Dom}\mathsf M^2$ 且
$$
              \int_R^\infty M^4\|Y_\perp(M)\|^2 dM\le C/R
                                      \qquad(R>1).                  \tag{2}
$$

**结论。** 上述条件不相容。最后两项的半阶角上盖和 (2) 尚未在一般物理表示中证明。对于[角能量稿](variance.md)的结论，下面第一步也允许直接假设 $(I-P)N\in\operatorname{Dom}\mathsf M^2$ 代替半阶角上盖。

## 质量上端和第三矩

令 $\rho$ 为[角能量稿](variance.md)的 $d$ 方向一次边缘律，$X$ 服从 $\rho$，记 $x=|X|$。有 $E x^2=1$，$\rho$ 偶对称。设 $N_d=J_d^*N$，则
$$
               N_d(M)=E\left[\frac{x}{2M}
                     \log\frac{M+x}{|M-x|}\right] .                  \tag{3}
$$
为核验，对固定 $x$ 用核
$\sin(M\lambda)/(M\lambda)-\cos(M\lambda)
       =-\lambda\partial_\lambda(\sin(M\lambda)/(M\lambda))$。
作用在 $(1-\cos(\lambda x))/\lambda$ 上分部积分，得到
$(x/M)\int_0^\infty\sin(M\lambda)\sin(x\lambda)d\lambda/\lambda$，乘回两个互逆归一系数后即 (3)。可先在有限大截断积分，边项趋零，余弦差除 $\lambda$ 的积分由指数阻尼求值。固定 $x$ 时原波的平方范数等于定值乘 $x$，故可在 $L^2(dM)$ 内对 $x$ 取期望。非负表达式也可用单调极限解释。

取
$$
  H(t)=\frac t2-\frac{t^2-1}{4}\log\frac{t+1}{|t-1|},
   \quad H(1)=1/2,\qquad
        \int_0^R(1-M^2N_d(M))dM= E[x^3 H(R/x)].                  \tag{4}
$$
第二式是 (3) 的直接积分，$x=0$ 项为零。$H(t)$ 在 $t>0$ 与 $\min(t,1/t)$ 相互有正常数上盖。对 $0<t<1$ 由公式可见其正性，$H(t)/t\to1$ 于零点。在 $t>1$ 展开对数得
$H(t)=\sum_{m\ge1} t^{1-2m}/((2m-1)(2m+1))$。
由 $Ex^2=1$ 按支配收敛，(4) 除以 $R$ 趋零。

$V\in\operatorname{Dom}\mathsf M^2$，而 $J_d^*V=(1+M^2)^{-2}$，
$$
                J_d^*Y/2=M^2(M^2+5)/(1+M^2)^3=:y_d(M)              \tag{5}
$$
仍由[二阶域 (1)](domain.md)给出，因为 $Kd=d$。令 $U_\infty$ 是各行相位换为 $(-1)^j$ 后的酉变换，$U(M)\to U_\infty$ 强收敛。对 (1) 乘 $M^2$ 后配 $d_*$，在 $(1,R)$ 积分并除以 $R$。两项已知二阶域的向量由 Cauchy 消失，$M^2 y_d(M)\to1$，由 (4) 得 $\langle d_*,U_\infty d_*\rangle=1$，即 $U_\infty d_*=d_*$。再由
$$
     \int_1^\infty\|(U(M)-U_\infty)d_*\|^2dM
        \le C\sum_j \|(d_*)_j\|^2
                 \int_1^\infty \min(1,j^2/M^2)\,dM<\infty
$$
及 (1)、(5)，得 $(I-P)N\in\operatorname{Dom}\mathsf M^2$。反射只对调 $j,-j$，不影响此上盖。由[角能量 (1)](variance.md)，$E x^3<\infty$。

## 由第三矩升至第四矩

由第三矩有限，(4) 的右侧本身趋零。又对实 $s$ 有 $s-1\le(s^2-1)/2$。在 (1) 中取 $d_*$ 行后使用全向量的范数上盖，得到
$$
 \begin{aligned}
     M^2N_d-1
        &\le M^2 (1+M^2)^{-2}
                    +\tfrac12\left(M^4\|Y(M)\|^2/4-1\right).
 \end{aligned}
$$
其中 $M^4|y_d|^2-1=O(M^{-2})$ 于无穷。按 (2)、(4) 积分，
$$
        cR^{-1} E[x^4\mathbf1_{x\le R}]
           \le E[x^3 H(R/x)]
           =\lim_{T\to\infty}\int_R^T(M^2N_d-1)dM
           \le C/R .
$$
故 $Ex^4<\infty$。

## 卷积迫出的相反条件

沿用[卷积式](convolution.md)的 $p,q,f,g$，$m=\xi^2+1/4$。令
$$
   \delta_v=(v,(1-K)v),\qquad
   \delta_w=(w,(1-K)w),\qquad \Delta=\delta_w-\delta_v .
$$
$\kappa=\lambda^2 K$，$0\le K\le1$，$Kd=d$。按[径向公式 (3)](../radial.md)的同一余弦、正弦和三半阶变换，或直接代参考质量二次型，得
$$
               2p=2+(D-\delta_v)m,\qquad
               2q=(D-\delta_w)m .
$$
[二阶域 (1)](domain.md)给
$\|\sqrt\kappa Z_1\|^2=(\pi/2)(5/4+(2D-1-\delta_v-\delta_w)/4)$。
故 $\delta_v+\delta_w=4,\ |\Delta|\le4$。由[卷积式 (1)–(2)](convolution.md)，
$$
      \boxed{\quad g=2,\qquad
          f=1-4\xi^2+\Delta\left(-\xi^4/3+\xi^2/6+1/16\right).\quad}   \tag{6}
$$
确实 $2(p-q)=2+\Delta m$，$g$ 是常数，由 $\xi=i/2$ 处取值确定。$k$ 的二阶、四阶矩为 $1/2,1$，所以所写 $f$ 解方程并在 $i/2$ 取值 $2$。

为说明唯一性，令 $h$ 是 $f$ 与所写多项式之差。$h=k*h$，由[迹核延拓 (2)](analytic.md)和归一分母，它在实轴上至多为 $C_\epsilon e^{\epsilon|\xi|}$，任意 $\epsilon>0$。$k$ 的 Fourier 变换为 $\operatorname{sech}^2(t/2)$，从 $k(\xi)=4|\Gamma(1+i\xi)|^2/(2\pi)$ 用 Beta 积分和 Fourier 反演即可得。取 $L$ 的 Fourier 变换为 $-t^2/\sinh^2(t/2)$，零点取连续值。它在 $|\Im t|<2\pi$ 全纯且在更小闭带按实部指数衰减，故 $L$ 指数衰减。由 $k''=L-L*k$，所有卷积可绝对换序，$h''=L*(h-k*h)=0$。偶性及 $h(i/2)=0$ 给 $h=0$。

最后令 $s=3/2-i\xi$，取径向 $\nu$ 的矩 $V(s)=\nu(|r|^s)$，并记
$$
        A_0(s)=(d,V(s)d),\qquad B_0(s)=(d,V(s)v).
$$
按[径向表示 (5)](../radial.md)或[角核 (1)](identity.md)逐项，当前辅助长度表示中
$$
   \frac{(1-s)(f+g)}{4\cos(\pi s/2)}
                  = A_0(s)+\frac{s-1}s B_0(s) .                     \tag{7}
$$
直接验证时，$F_2+G_2$ 只含 $d$，$\mathcal H$ 和 $-\mathcal C$ 对 $M^{s-1}$ 的变换系数之比为 $1:(s-1)/s$。与 $d$ 配对后正半轴为全轴偶次读数的一半。因此式子只用 $K d=d$ 和原来的辅助长度，不要求 $K=1$ 在整个重数空间成立。右侧先在 $1<\Re s<2$ 与左侧相等。$Ex^4<\infty$ 以及 $V(2)\le I$ 由 Cauchy 给 $\int |r|^3 |(d,\nu(dr)v)|<\infty$。故 (7) 右侧可全纯延拓至 $1<\Re s<3$ 并在 $s=3$ 保持有限。可是按 (6)，此点 $(f+g)|_{s=3}=12-2\Delta\ge4$，所以左侧在 $s=3$ 有真极点。矛盾。

**所余输入。** 本页使用的径向分离、$d$ 的半阶角正则性和 $Y_\perp$ 的高质量上盖都需要实质证明。在这些前提外不能用本页断言一般模型的泄漏消失。

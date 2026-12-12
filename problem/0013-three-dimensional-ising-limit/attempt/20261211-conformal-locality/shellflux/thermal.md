# 磁权下的异侧热配对与通量剖面

本页用 02 的[加权概率](../../20261211-ising-c4-02-entropy/weight.md)、[标量波 (1)–(6)](../../20261211-ising-c4-02-entropy/scalar.md)、[二阶矩的 Mellin 式 (2)](../../20261211-ising-c4-02-entropy/mellin.md)、[逐切线剖面](../../20261211-ising-c4-02-entropy/balance/ward.md)及[二阶矩识别](../../20261211-ising-c4-02-entropy/review/orbit.md)。取与[线段中点稿](../light/magnet.md)相同的增广网和磁权概率。均为同题候选前提。本页不对每枚切线分别假设尺度律。

## 结论

物理坐标为 $2\,du\,dv-dy^2$，$2ab=M^2+k^2$，相位 $au+bv-ky$，内积对第二槽线性。取两磁点 $A=(-s,\epsilon,y)$，$C=(t,-\epsilon,z)$，$s,t,\epsilon>0$。切口在 $u=0$，沿 $v$ 移动。写
$$
 \begin{gathered}
     L=s+t,\quad w=s/L,\quad \theta=w(1-w),\\
     r^2=(y-z)^2+4\epsilon L,\qquad Y_0=(1-w)y+wz,\\
     \mathcal K_\epsilon^F(s,t;y,z)
           =\frac1i\langle\phi(C)\Omega,H_F\phi(A)\Omega\rangle .
 \end{gathered}
$$
最后一行在加权直积分中取边界值。对任意有界实光滑剖面 $F$，有
$$
 \boxed{\qquad
       \mathcal K_\epsilon^F(s,t;y,z)
              = 2d L r^{-2d-2}
                   \int_{\mathbb R} F(Y_0+r x)\,\nu_w(dx).
       \qquad}                                                      \tag{1}
$$
这里 $d=1/2+\delta\in(1/2,3/4)$，$\nu_w$ 为偶的实有限符号测度，$\nu_{1-w}=\nu_w$，且 $\nu_{1/2}$ 是正概率。写 $P$ 为[线段中点式 (1)](../light/magnet.md)的函数。则
$$
 \boxed{\quad
     \int d\nu_w=1,\qquad
     \int x\,d\nu_w=0,\qquad
     \int x^2\,d\nu_w=\theta-P(w)/d .
        \quad}                                                      \tag{2}
$$
这些绝对矩局部一致有界。式 (1) 对至多二次增长的剖面按光滑截断也成立。$y\ne z$ 时可直接在上述两式中取 $\epsilon=0$，此时不把未磨光点波当作 $H_F$ 的型域向量。$s+t=1$ 对 $s$ 取二阶导，式 (2) 在 $F(X)=X^2$ 给 $-2|y-z|^{-2d}P''(s)$，与[异侧通量式 (2)](flux.md)及线段中点稿的符号相同。

## 从实点到热波

用 02 的 $db\,dk/b$ 及标量波规范，$u,v$ 同时除以 $\sqrt2$，$a,b$ 同时乘以 $\sqrt2$，$db/b$ 与 $c_d^2=2^{-2\delta}/(\sqrt\pi\,\Gamma(\delta)\Gamma(d))$ 不变。记
$$
       H_F=bG_F,\qquad G_F=\int F(Y+x)\,\mu(dx),\qquad Y=i\partial_k .
$$
$\mu$ 在本页只表示内部位置概率，与选取切线的加权概率区别。它尊重内部的楔反酉，横反射使 $x$ 变号，$V_R$ 把位置分布放大 $R$ 倍。确实光面位移由相应区域的模差给出，横反射和几何伸缩先作用于有界光滑剖面，再由横向 Weyl 对和概率表示消去共同的 $Y$。加权换元的正中心因子不改变实局域空间。这也给任意有界 Borel 剖面的同一变换律。

两腿都加正虚时间，记 $u,v$ 的虚部同为 $h>0$。在第一槽共轭以后两腿相位的 $b$ 部分合成 $e^{-2(h-i\epsilon)b}$，另有两份因子 $e^{-(h+i t)(M^2+k^2)/(2b)}$ 和 $e^{-(h+i s)(M^2+k^2)/(2b)}$。将 $b$ 从正实轴转到正虚轴。转动时第一槽须先用共轭参数，令内积作为 $b$ 的函数全纯。对 $b=R e^{i\gamma}$、$0\le\gamma\le\pi/2$，这两份质量和动量因子的实部衰减分别由 $h\cos\gamma+t\sin\gamma$ 和 $h\cos\gamma+s\sin\gamma$ 支付。固定 $h>0$ 时，按 $G_F$ 上盖及 Gaussian 积分，弧上被积式至多
$$
       C_h \|F\|_\infty R^d
               \exp[-2R(h\cos\gamma+\epsilon\sin\gamma)] .
$$
故内外弧均可去掉。$db=i\,dR$ 正抵消 $1/i$。转过后令 $h\downarrow0$，正的 $s,t,\epsilon$ 给共同支配，重写 $R=b$，得到
$$
 \mathcal K_\epsilon^F
       =c_d^2\int_0^\infty e^{-2\epsilon b}
          \big\langle e^{-ikz}e^{-t k^2/(2b)}f_{t/(2b)},\
              G_F e^{-iky}e^{-s k^2/(2b)} f_{s/(2b)}
          \big\rangle\,db,\qquad
 f_\rho=J[M^{d-1}e^{-\rho M^2}] .                                  \tag{3}
$$
这里 $J$ 是标量质量嵌入。对 $F\ge0$，(3) 是关于 $(s,y)$、$(t,z)$ 的正定核。对于 $F=1$，由 $iH_1=\partial_{v_A}$ 作用于右腿，也直接有 $\mathcal K_\epsilon^1=-\partial_{v_A}r^{-2d}=2dL r^{-2d-2}$。

小的实点变动仍在相反楔中时，上述旋转同样成立，$2\epsilon$ 换成相对 $v$ 距。因而该连续边界值也等于先用时空测试再取近似单位的结果。具体地，固定时空测试后标量波有任意阶能量，$|H_F|\le\|F\|_\infty b$ 允许去虚时阻尼。对各自点波先旋转积分则在紧含的异侧构形上有连续一致极限，故两种测试一致。

## 一维概率的表达式

令
$$
        \sigma_w(dx)=\frac2{\Gamma(\delta)}
                       \langle f_{1-w},\mu(dx)f_w\rangle .
$$
$\sigma_w$ 有总质量一，由楔反酉为实，由横反射为偶，交换两腿得 $\sigma_{1-w}=\sigma_w$。有界性及二次绝对矩由 Cauchy 不等式和 $J^*hJ\le h_0$ 给出，这里的 $h=\mu(x^2)$ 为内部长度平方。中点显然取正。用独立的 $B,N$，$B$ 有密度 $e^{-B}B^d/\Gamma(d+1)$ 于 $B>0$，$N$ 为标准实 Gaussian。则
$$
     \int F_0\,d\nu_w
       =\int\sigma_w(dx)\,
              E\left[F_0\left(\frac{x+\sqrt{2\theta}\,N}{2\sqrt B}
                       \right)\right] .                             \tag{4}
$$
这也可读成一份有光滑密度的实符号测度。事实上固定 $B>0$ 后为 Gaussian 卷积，任意阶空间导数的上盖为 $B$ 的固定正幂乘局部一致常数。

核对 (4)。在 $Y$ 侧用酉 Fourier 规范，动量因子变成 $\sqrt{b/s}\,e^{-b(Y-y)^2/(2s)}$ 及左腿的相应式。乘积给均值 $Y_0$、方差 $st/(Lb)$ 的 Gaussian，积分为 $\sqrt{2\pi b/L}\,e^{-b(y-z)^2/(2L)}$。内部两波的配对总质量是 $\Gamma(\delta)(2b/L)^\delta/2$。除去它以后，位置概率按 $V_{\sqrt{L/(2b)}}$ 换元，成为 $\sigma_w$ 在放大 $\sqrt{L/(2b)}$ 后的像。这由 $V_R f_w=R^\delta f_{R^2w}$ 可见。代回 (3)，剩余标量权为
$$
        \frac{2^{-d}}{\Gamma(d)}\, L^{-d} b^d
                         \exp[-br^2/(2L)]\,db .
$$
作 $B=br^2/(2L)$ 的换元，正给 (1)、(4)。

按 02 的标量参考长度平方，$h_0$ 作用在 $J$ 之前的质量波 $M^{d-1}e^{-wM^2}$ 上，等于该波乘 $4\delta w-4w^2M^2$。与另腿配对后除去总质量，得 $4\delta\theta$。由 02 的 Mellin 公式 (2) 极化，参考减实际的未归一配对为
$$
       [w(1-w)]^{(1-\delta)/2}
       \int e^{(i\xi/2)\log(w/(1-w))}
          \left|\Gamma\!\left(\frac{1+\delta-i\xi}{2}\right)\right|^2
                        D(\xi)\,\frac{d\xi}{2\pi}.
$$
交换 $w,1-w$ 不改变值。乘 $2/\Gamma(\delta)$ 得 $4P(w)$。因此 $\sigma_w$ 的二次矩为 $4\delta\theta-4P(w)$。再由 $E[B^{-1}]=1/d$，(4) 给出 (2)。特别 $0\le P(1/2)\le\delta/4$，其中上盖只用了中点时 $\sigma_w$ 非负。

对至多二次增长的连续 $F$，(4) 的支配也允许对 $y\ne z$ 先在 (1) 里取 $\epsilon\downarrow0$ 后去掉截断，或取相反次序。若对分离的横点用紧支联合测试，对切口取开段内测试，上述收敛可按该测试积分。对 $F(X)=X^2$ 有
$$
 \mathcal K_\epsilon^{X^2}
     =2d r^{-2d-2}\left(ty^2+sz^2+4\epsilon st\right)
                                  -2L r^{-2d}P(w) .                 \tag{5}
$$
本页没有从一般剖面的正定性推得 (2) 中方差的下界 $\theta$。下界若只在 $w=1/2$ 成立，便足以消去该加权概率的全部 $D$，由[线段中点式 (3)](../light/magnet.md)得到支撑上每枚切线的尺度律。

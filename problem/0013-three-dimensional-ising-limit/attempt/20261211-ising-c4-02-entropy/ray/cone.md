# 有限整锥期望的质量乘子余项

ising-02，Lacia。使用[原始磁质量相对熵 (1)–(3)](entropy.md)、[全未来锥图](../axis.md)、[预解积分](../charge.md#域与极限)和[有限损失的标准性](../loss/residual.md#有限损失蕴含标准性)的三维最近邻单位耦合、精确临界、零场无限体积自由态及其上游候选输入。本页固定一枚单位轴距二点为一的实际磁切线 $X$。取磁场网，$k_X(r)$ 为虚时 $r$ 的点波在整未来锥的模期望极限。以下条件推导，待独立复核。

## 结论

额外假设 $k_X(1/2)<\infty$。则存在一个非负可测函数 $a_X(m)$，对 $e^{-m}d\rho_X(m)$ 可积，使每个 $T\ge1$ 均有
$$
  \boxed{\quad
   2 k_X(T/2)
      = K_X(T)\left[\dot\Phi(Y)+\mathcal D_{\rm mass}(Y)\right]
                  +\frac{4\pi}{T}\int e^{-Tm}a_X(m)\,d\rho_X(m),
        \qquad Y=\sigma_{\log T}X .
     \quad}                                                        \tag{1}
$$
这里的右端各项有限。特别把左端扣掉方括号项乘二点后，再乘 $T$，所得函数在 $T>1$ 完全单调，在 $T\downarrow1$ 连续。$a_X$ 按 $\rho_X$ 几乎处处唯一。若在 $T_0<1$ 也有 $k_X(T_0/2)<\infty$，则 (1) 对全部 $T\ge T_0$ 仍成立，用同一乘子。

若余项在某个 $T$ 为零，整锥模群在单磁空间恰有下文 (4) 的质量外函数作用。这个作用对一般谱不能直接当作磁场的几何伸缩。本文未证明乘子为零，亦未证明 $k_X(1/2)$ 总是有限。

## 单磁图

以下略去 $X$。写 $R$ 为整锥第一图块，$\psi_r=X(ir e_0)\Omega$。有限性使 $R$ 的特征值一投影消灭 $\psi_{1/2}$，见有限损失稿 (1) 的预解积分，负部可直接用固定有限截锥作上盖。按轴图稿中真空支撑的证明，已可由这一枚点波得到真空分离。确实若 $e$ 是真空支撑，$e\psi_{1/2}=\psi_{1/2}$，由未来平移下的支撑序，$e$ 还固定它的过去平移。因点波带正虚时间，平移解析延拓到所有实平移，闭张成即整个单磁空间 $\mathcal H_1$。再按该稿的光滑局域乘积归纳即得分离性。故可用 $D=-\log\Delta/(2\pi)$ 和 Borchers 平移关系，
$$
       R=(1+e^{-2\pi D})^{-1},\qquad
       e^{itD}U(y)e^{-itD}=U(e^t y).
                                                                    \tag{2}
$$

由原始相对熵稿 (2)，$d\rho(m)=b(m)dm$，密度正且有限于几乎处处。取 $z=m/E\in(0,1)$ 和动量角 $\vartheta$。单磁空间测度为
$$
       z^{-2}dz\,d\vartheta\ W(m)dm,\qquad W(m)=m b(m).
$$
在各个 $(z,\vartheta)$ 上取同一份质量轴图，即 $L^2(W(m)dm)$ 中 $(F(m),F(-m))$ 的闭张成，$F$ 是正时间内光滑紧窗的正号 Fourier 变换。共轭槽按原始相对熵稿 (3) 的坐标读。这份图的直积分 $\mathcal G_1$ 包含于真实整锥图。确实要读 $F(m)=F(zE)$，先限在 $z$ 离零的紧段，把 $z$ 逐格以常数近似，按原始相对熵稿 (3) 可保留格指标，每一格的时间只作正伸缩。因 $F$ 快降可去逼近，最后用可数张成和单变量简单截面取直积分闭包。

## 质量轴的外函数

将 $W$ 偶延到整线，则
$$
      \int_{\mathbb R}\frac{W(m)+|\log W(m)|}{1+m^2}dm<\infty .
                                                                    \tag{3}
$$
首项由正质量上盖 $\rho([0,L])\le C(L^{2\delta_-}+L^{2\delta_+})$ 及 $\delta_+<1/4$ 得到，也控制对数正部。记 $x=\log m,\ w(x)=W(e^x),\ l=\log w$。原始相对熵稿中的 $P_h$ 在 $x$ 上有密度 $e^{-e^x}w(x+h)/N_h$。取有界正测度集 $I$，使 $w$ 在 $I$ 有正上下界。对数似然比的负部按 $P_0$ 积分至多 $1/e$，因为 $-t\log t\le1/e$ 于 $0<t\le1$。故
$$
          \int_I l(x+h)_-\,dx\le C_I(1+|h|+H(h)).
$$
这里 $|\log N_h|\le C(1+|h|)$ 用严格滑动幂。按 $e^{-|h|}dh$ 积分，(1) 所用的有限耗散及 $e^{-|h|}\le C\nu(|h|)$ 给 $\int e^{-|x|}l_-(x)dx<\infty$，即 (3)。

在上半平面取全纯无零的 $O$，$\log|O|$ 是 $\log W/2$ 的 Poisson 积分，且 $O(i)>0$。于是 $O(-\bar z)=\overline{O(z)}$，边值 $|O(m)|^2=W(m)$。给出所需的图等距细节。Jensen 使 $|O|^2$ 不超过 $W$ 的 Poisson 积分。写半平面核 $p_y(t)=y/(\pi(t^2+y^2))$。因
$$
  \int \frac{p_y(x-t)}{|x+i(y+1)|^2}\,dx
          =\frac{\pi}{1+y}p_{1+2y}(t)\le C(1+t^2)^{-1},
$$
$O(\zeta)/(\zeta+i)$ 在上半平面有一致水平二次界。故有 $L^2$ 边值，且在上半平面为这份边值的 Poisson 积分。此处可在水平变量作 Fourier 变换，Cauchy–Riemann 方程给高度 $y$ 的因子 $e^{-y\xi}$，一致二次界先排除负频，再取 $y\downarrow0$ 即得。Poisson 积分在 Lebesgue 点的非切向极限给 $O$ 的边值，模平方由对 $\log W$ 的 Poisson 积分得出。

两槽分别乘 $O(m),O(-m)$，质量轴图就成为无权正时间图。正向包含因为 $OF$ 仍为上半平面 Hardy 二次函数，可用上一段及 $(\zeta+i)F(\zeta)$ 一致有界。反向取任一正时间内光滑紧窗的变换 $F$，以 $W_\epsilon=\max(W,\epsilon)$ 构造同样的 $O_\epsilon$。则 $1/O_\epsilon$ 有界，$|O/O_\epsilon|\le1$，且 $O(i)/O_\epsilon(i)\to1$。故 $O/O_\epsilon\to1$ 于 $L^2(p_1(t)dt)$，由对 $|1-O/O_\epsilon|^2$ 作 Poisson 平均，用 $|O/O_\epsilon|\le1$ 即可。于是 $O F/O_\epsilon\to F$ 于无权二次范数。固定 $\epsilon$ 时，$F/O_\epsilon$ 可按权 $W$ 的二次范数由正时间内光滑紧窗变换逼近。先取高度 $y>0$ 的值，它在实变量为 Schwartz，因 $1/O_\epsilon$ 的各阶导数在该高度有界，且逆变换支在与原点有正距的正半轴，因为 $F$ 本身含 $e^{ic\zeta},c>0$。将逆变换截去大时间，Schwartz 收敛和 (3) 足够。最后 $y\downarrow0$ 用迅降和 $|1/O_\epsilon|\le\epsilon^{-1/2}$ 支配。这就得到反向包含。

以 $R_1$ 记比较图第一块。按无权时间轴的模群公式，$R_1=(1+e^{-2\pi D_1})^{-1}$ 于 $\mathcal H_1$，其中
$$
       \boxed{\quad
         (e^{itD_1}f)(m,z,\vartheta)
               =e^{t/2}\frac{O(e^t m)}{O(m)} f(e^t m,z,\vartheta).
          \quad}                                                   \tag{4}
$$
这同样满足 (2) 的平移关系，并与保向保时 Lorentz 作用对易。事实上 Lorentz 只改变单位双曲面变量 $(z,\vartheta)$，(4) 中只对 $m$ 作伸缩。下文把 $R_1$ 在 $\mathcal H_1^\perp$ 补零，所以 $0\le R_1\le R$。

## 期望正好给原始相对熵

写 $T\ge1$。令
$$
 \begin{aligned}
      A_T(x)&=e^{-T e^x},\qquad N_{T,h}=\int A_T(x) w(x+h)dx,
                              \qquad N_T=N_{T,0},\\
      B(u,v)&=u\log(u/v)-u+v\qquad(u,v>0).
 \end{aligned}
$$
有 $N_{T,h}=(T e^{-h}/(2\pi)) K_X(T e^{-h})$。记 $H_T(h)$ 为 $A_T(x)w(x)/N_T$ 对 $A_T(x)w(x+h)/N_{T,h}$ 的相对熵，按 $x\mapsto x+\log T$ 换元，它正好是 $Y=\sigma_{\log T}X$ 的 $H(h)$。有
$$
  \int A_T(x) B(w(x),w(x+h))dx
        =N_T\left[H_T(h)+\log(N_T/N_{T,h})\right]-N_T+N_{T,h}.
                                                                    \tag{5}
$$
左端按 $\nu(|h|)dh$ 可积。确实 $T=1$ 时，$H_1$ 按该权可积，另三项在 $h=0$ 合并后有二阶零点，在大端至多 $C(1+|h|+e^{2\delta_+|h|})$。$T\ge1$ 时直接用 $A_T\le A_1$ 和 $B\ge0$。反用 (5) 即得 $H_T$ 同样可积。

在 $x$ 坐标取质量外函数的对数条带，$0<\theta\le\pi/4$，令
$$
 \begin{aligned}
    P_\theta(h)&=\frac{\sin\theta}{2\pi}
        \left(\frac1{\cosh h-\cos\theta}+\frac1{\cosh h+\cos\theta}\right),\\
      l_\theta(x)&=2\log|O(e^{x+i\theta})|
                    =\int P_\theta(h)l(x+h)dh .
 \end{aligned}
$$
这直接由上半平面的 Poisson 积分在正负实轴上换元，$P_\theta$ 为偶概率密度，$P_\theta(h)/\theta\to\nu(|h|)$ 且在零外由 $C\nu(|h|)$ 支配。将 (4) 酉搬到 $x$ 上的无权平移后，$\psi_{T/2}$ 的向量和它的上移为
$$
     g_\theta(x,z,\vartheta)
        =e^{(x+i\theta)/2} O(e^{x+i\theta})
                                \exp[-T e^{x+i\theta}/(2z)]
                   \qquad(0\le\theta\le\pi/4).
$$
在 $z,\vartheta$ 上积分得
$$
        \|g_\theta\|^2
              =\frac{2\pi}{T\cos\theta}
                         \int A_{T\cos\theta}(x)e^{l_\theta(x)}dx .
$$
这些范数一致有界，因为 $e^{l_\theta}\le P_\theta*w$，且 $N_{T\cos\theta,h}\le C_T(1+e^{2\delta_+|h|})$。按上节的 Fourier 高度论证在有限条带上有 $\widehat g_\theta=e^{-\theta\xi}\widehat g_0$，此处也可逐个 $(z,\vartheta)$ 用标量论证再积分。具体用一致二次界及边值的几乎处处收敛先得弱边值，负频的指数矩由固定内高度给出。因此
$$
 \begin{aligned}
  2\langle\psi_{T/2},D_1\psi_{T/2}\rangle
      &=\lim_{\theta\downarrow0}\frac{\|g_0\|^2-\|g_\theta\|^2}{\theta}\\
      &=\frac{2\pi}{T}\lim_{\theta\downarrow0}
                 \int A_T(x)\frac{w(x)-e^{l_\theta(x)}}{\theta}dx .
 \end{aligned}                                                       \tag{6}
$$
内积按型，第一步暂允许正无穷，由负频指数矩和正频单调收敛。第二步中 $\cos\theta$ 改成一的代价为 $O_T(\theta^2)$，以 $A_{T/2}$ 替代权即可。

说明为何 (6) 可取精确极限。恒等式为
$$
 \begin{aligned}
    w-e^{l_\theta}
       = w-P_\theta*w
        +\int P_\theta(h)B(w(x),w(x+h))dh
        - B(w(x),e^{l_\theta(x)}).
 \end{aligned}                                                       \tag{7}
$$
第一项对 $A_T$ 积分后以 $h$ 的正负合并，$N_{T,h}$ 在零附近有有界二次导数，故除以 $\theta$ 后按支配收敛取极限。第二项按 (5) 支配。最后一项除以 $\theta$ 后的积分趋零。为证明，取固定 $x$ 使 $0<w(x)<\infty$ 且
$$
             \int\nu(|h|)B(w(x),w(x+h))dh<\infty ,
$$
由 (5) 几乎处处如此。置 $u(h)=l(x+h)-l(x)$，$V(u)=e^u-1-u$。则 $B(w(x),w(x+h))=w(x)V(u(h))$。写 $b_\epsilon=\int_{|h|<\epsilon}\nu(|h|)V(u(h))dh$，有 $b_\epsilon\to0$。用 $|u|\le C(\sqrt{V(u)}+V(u))$ 和 Cauchy–Schwarz，
$$
     \left|\int P_\theta(h)u(h)dh\right|
      \le C\big(\sqrt{\theta b_\epsilon}+\theta b_\epsilon\big)
                     +O_{x,\epsilon}(\theta) .
$$
末项只用 $\nu$ 在 $|h|\ge\epsilon$ 可积。故 $l_\theta(x)-l(x)=o_x(\sqrt\theta)$。于是 $B(w(x),e^{l_\theta(x)})=o_x(\theta)$。按 $V$ 的凸性，这项不超过 (7) 的第二项，除以 $\theta$ 后仍有 (5) 的可积支配。

现在代入 (5)–(7)。第一项中 $N_T-N_{T,h}$ 被第二项最后两项抵消。余下
$$
 \begin{aligned}
    2\langle\psi_{T/2},D_1\psi_{T/2}\rangle
      &= K_X(T)\int_0^\infty \nu(h)
              \left(\log\frac{N_T^2}{N_{T,h}N_{T,-h}}
                              +H_T(h)+H_T(-h)\right)dh\\
      &= K_X(T)\left[\dot\Phi(Y)+\mathcal D_{\rm mass}(Y)\right].
 \end{aligned}                                                       \tag{8}
$$
这也核实了点波在 $|D_1|^{1/2}$ 的域内。该等式保留了可能仅有可测密度的情形。

## 真实图超出单磁图的部分

取 $f_\lambda(u)=u/(1+(\lambda-1)u)$。在 $\mathcal H_1$ 上取
$$
      \mathfrak a(\xi)
        =\frac1{2\pi}\int_0^\infty
           \langle \xi,(f_\lambda(R)-f_\lambda(R_1))\xi\rangle d\lambda.
                                                                    \tag{9}
$$
由图包含及算子单调，(9) 非负，允许无穷。有限域上的型闭，因为它是紧参数积分的递增极限，也可由 Fatou 直接验证图 Cauchy 列。若 $\xi\in\operatorname{Dom}|D_1|^{1/2}$，则 $\mathfrak a(\xi)<\infty$ 等价于 $\xi\in\operatorname{Dom}|D|^{1/2}$，此时
$$
       \mathfrak a(\xi)=\langle\xi,D\xi\rangle
                              -\langle\xi,D_1\xi\rangle .
$$
充分性由两份预解的绝对积分。必要性先以 $R_1$ 控制负向预解差的标量期望，再用有限损失稿 (1) 的绝对值论证。具体地，谱上 $f_\lambda(u)-(1+\lambda)^{-1}$ 的正部在 $\lambda\ge1$ 至多 $1/\lambda-1/(1+\lambda)$，负部在 $\lambda\le1$ 至多一。扣掉这两份可积误差后，同号积分即分别控制模生成元的两端绝对一阶矩。

在 $\psi_{1/2}$ 的全部 Poincaré 搬运及其有限复张成上，(9) 有限且不变。确实 $\psi_{1/2}$ 在时空动量的全部固定幂域内，并已在两份模生成元的半阶域内。对 $D_*=D$ 或 $D_1$，从 (2)、(4) 得
$$
 \|(e^{itD_*}-1)U(y)\xi\|\le \|(e^{itD_*}-1)\xi\|+
                                  C_y|t|\|E\xi\|,\quad |t|\le1 .
$$
按 $dt/t^2$ 积分平方，谱上此积分在大谱值可比于一次绝对值，故平移保留所用半阶域。取 $\langle U(y)\xi,e^{itD_*}U(y)\xi\rangle$ 在 $t=0$ 的导数，平移增加的生成元期望是 $\langle\xi,(P\cdot y)\xi\rangle$，$P$ 为时空动量。可把 $U((e^t-1)y)-1$ 移到第一槽后作强微分，另一槽只用酉群强连续。两份新增项相同。Lorentz 群与两份模群对易，且保持能量域。由此得不变性。

将该张成在 (9) 的图中取闭包，得稠密定义的闭正型，仍在 Poincaré 群下不变。稠密性只需点波的所有平移，因 $e^{-E/2}$ 不消失，有限复测度的 Fourier 唯一性给出稠密。闭正型的自伴代表与平移和 Lorentz 强对易。在单磁空间上，时空平移的联合谱重数为一，所以它是非负乘子。再由 Lorentz 不变性，每份质量壳上是常数，记为 $a_X(m)$。例如先对有界预解用可数稠密群，再以壳上的局部一次收敛延到整个群，由传递作用即可。这里只在上述闭包上用乘子的型域，不须断言它是 (9) 的最大有限域。

因为 $\psi_{1/2}$ 在该闭包中，所有 $\psi_{T/2}=e^{-(T-1)E/2}\psi_{1/2}$，$T\ge1$，仍在该闭包中，由乘子型域即可。故
$$
   \mathfrak a(\psi_{T/2})=\int e^{-TE}a_X(m)\,d\rho_X(m)d\omega_m
            =\frac{2\pi}{T}\int e^{-Tm} a_X(m)d\rho_X(m) .
$$
结合 (8) 即得 (1)。其中 $d\omega_m=d^2\mathbf p/E$。若 $T_0<1$ 也有限，则在 $\sigma_{\log T_0}X$ 上应用整个论证并换回单位。两个余项在 $T\ge1$ 一致，按 Laplace 唯一性得同一乘子。

若余项在一处为零，则 $a_X=0$ 几乎处处。因而 (9) 在整个 $\mathcal H_1$ 为零。正性及内点连续性给 $(R-R_1)\mathcal H_1=0$，故 $\mathcal H_1$ 约化 $R$。按 Borel 函数演算得真实模群在此空间就是 (4)。

## 版本与边界

所用 Git blob 短号为原始相对熵 e18f3cba0548、轴图 9d6f5617c608、截锥预解 5a152aba3cf0、有限损失 7a7214ba0358。这里只在某个 $T_0$ 的有限分支上工作。若二点纯幂，(4) 的比值为实正常数，余项为零即由轴图稿的还原得到整场尺度律。非纯幂时还缺把该质量外函数作用还原为几何伸缩的论证。

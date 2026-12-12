# 有限复热窗的截锥压力

采用[热窗极限 (1)–(2)](window.md)、03 [复 Bessel 尾 (2)–(4)](../../../20261211-ising-c4-03-even-channel/support/bessel.md)、12 [逐光动量 (1)–(3)](../../../20261212-ising-12-scale-flow/cone/fiber.md)、[复热窗压力 (1)](../../../20261212-ising-12-scale-flow/cone/shift.md)及各自候选上游。首节适用于任意实际切线，短距结论再取 $w(r)=O_X(r^a)$，$a>1$ 的固定端。

## 幂参考与外函数参考的精确差

沿 12 的记号，$g(S)=\int e^{-m^2/(2S)}d\rho_X(m)$，$S>0$，$T\in\mathbb R$，
$$
     s=\frac{S}{1+T^2},\qquad z=\frac{1-iT}{4S},\qquad
     \Psi(x)=x-1-\log x.
$$
由 $F_s$ 表 12 的下半面解析收缩，$o_s$ 为其实边模平方 $g(s(1+t^2))$ 的外函数分母。以 $Z_X(S,T)$ 表 12 [复热窗压力](../../../20261212-ising-12-scale-flow/cone/shift.md#在任意实点取边导数)，$Z_X(S,0)=R_X(S)$。任取 $0<\delta<1/4$，以 $W(z)$ 表这一幂参数的复热窗，采用 03 稿的 $r_z$，其范数平方为 $E_{\delta,z}$，包括对长度截断量的积分。则
$$
 \boxed{\begin{aligned}
    \frac{2S}{g(S)}\|W(z)\|^2
      &= Z_X(S,T)+\frac{1+T^2}{\pi}
             \int_{\mathbb R}\Psi\!\left(\frac{G_s(t)}{G_s(T)}\right)
                                    \frac{dt}{(t-T)^2},\\
       G_s(t)&=\frac{g(s(1+t^2))}{(1+t^2)^\delta}.
 \end{aligned}}                                                      \tag{1}
$$
特别，后项只需磁二点偏离纯幂的二次误差。以下证明不预设任何质量密度。

用 03 稿 (2)–(3) 的截断 Bessel 尾在截断量上作 Fourier 变换，得到
$$
 \|W(z)\|^2
    =\int_{\mathbb R}
       \left\|J B_z(p,\cdot)-e^{ip\kappa}Je^{-z m^2}\right\|^2
                                      \frac{dp}{2\pi p^2},
     \quad
 B_z(p,m)=(1-4izp)^{-\delta}
                     \exp[-zm^2/(1-4izp)] .
$$
这里 $\kappa=\Lambda^2$，被减项来自真实尾 $\mathbf1_{\kappa>L}Je^{-zm^2}$ 对 $L>0$ 的变换。令 $p=s(T-t)$，乘共同酉 $e^{ist\kappa}$ 并除 $o_s(T)$，括号内即
$$
     \theta(t)F_s(t)-F_s(T),\qquad
     \theta(t)=\frac{o_s(t)}{o_s(T)}
                       \left(\frac{1+iT}{1+it}\right)^\delta .
$$
故 (1) 左边是以 $(1+T^2)dt/(\pi(t-T)^2)$ 对该差平方积分。扣掉 $Z_X(S,T)$ 后，由实边单位范数，余下被积式为
$$
       |\theta(t)|^2-1
              -2\Re[(\theta(t)-1)\langle F_s(T),F_s(t)\rangle].
$$
其积分不变地可把末项换成 $-\log|\theta(t)|^2$。确实
$$
      (\theta-1)\langle F_s(T),F_s\rangle-\log\theta
$$
按 $\log\theta(T)=0$ 取支，在 $T$ 有二阶零。其实部是边值的 Poisson 积分。对 $\log\theta$ 由外函数定义，对第一项用 $F_s$ 收缩及 $|\theta(t)|\le C_{s,T}(1+|t|)^{\delta_+}$ 在下半面成立，后者由实边同一上盖及外函数给出。次一次增长的调和函数可用半圆上的 Poisson 公式去远圆弧，或用衰减因子 $(1+i\epsilon t)^{-1}$ 后再去因子。边值在 $T$ 的光滑性由 12 逐光动量稿的指数域和 $g$ 实解析给出。因此在 $T-iy$ 取 Poisson 公式，除 $y$ 送零，积分为零。这证明 (1)。

## 实热谱的余量

现有短距尺度固定点 $Q$，$K_X(r)\sim A^2r^{-2\Delta}$，$w(r)=O_X(r^a)$，$a>1$。取 $\delta=\Delta-1/2$，则对某个 $\xi>1/4$，
$$
        g(S)=A^2 S^\delta\big[g_Q(1)+O_X(S^{-\xi})\big]
                                     \qquad(S\to\infty).             \tag{2}
$$
括号内余项可取任意固定次 Euler 导数。这里的幂不足以直接消去一次误差，故 (1) 的平方差必要。

证明如下。写 $G_X(u)=uK_X(u)/(2\pi)$ 为磁谱的质量 Laplace 变换，$H(u)=u^{2\delta}(G_X(u)-A^2G_Q(u))$。沿正实轴有 $H(u)=O_X(u^\nu)$，某个 $\nu>1$，由[二点速率 (4)](pressure.md#在真实空间取得幂余量)。在 $|\arg u|\le\theta_0<\pi/2$ 且 $|u|\le1$，$H$ 有界，由正谱的实部上盖。在 $0\le y\le\theta_0$，$x\le0$，令 $w=x+iy$。取
$$
      H(e^w)\exp\left[-\nu w-\frac{i\nu}{2\theta_0}w^2\right].
$$
其模为 $|H(e^w)| e^{-\nu x(1-y/\theta_0)}$，三面边界有界，内部增长至多 $C e^{-\nu x}$。乘 $e^{-\epsilon w^2}$ 再用最大模原理去掉左端和 $\epsilon$，得
$|H(u)|\le C|u|^{\nu(1-|\arg u|/\theta_0)}$，下侧按共轭。取 $\theta_0$ 充分近 $\pi/2$，再取 $\theta>\pi/4$ 充分近 $\pi/4$，使 $\nu(1-\theta/\theta_0)>1/2$。略缩指数后可保留固定阶 Euler 导数，由 Cauchy 即可。

由 Gaussian 反演
$$
    g(S)=\frac1{i\sqrt{2\pi}}\int_{\mathcal C}
                         e^{v^2/2}G_X(v/\sqrt S)\,dv ,
$$
其中 $\mathcal C$ 由 $1+\mathbb R_+ e^{\pm i\theta}$ 两射线从下往上组成。确实先在每个 $m$ 的竖线 $1+i\mathbb R$ 取 Fourier 积分，再在 $\Re v\ge1$ 转动两端，指数在大端有共同 Gaussian 衰减。磁谱积分可按 $G_X(1/\sqrt S)$ 支配换序。扣掉参考谱后用上述扇形界，$|v|>\sqrt S$ 的尾部指数小，得 (2) 和各阶导数，$\xi$ 可取严格处于 $1/4$ 与 $\nu(1-\theta/\theta_0)/2$ 之间。

## 截锥主项

记 $C=4B h_Q(1)$，$\tau=7/2-\delta$。在上述快速支上，
$$
 \boxed{\quad
    \sqrt S\, Z_X(S,T)\ \longrightarrow\ c_{\rm cone}(1+T^2)^{3/2},
        \qquad
    c_{\rm cone}
      =\frac{2^{\delta-7/2} C}
             {g_Q(1)\,\mathrm B(5/2,5/2)\Gamma(\tau)} .
       \quad}                                                       \tag{3}
$$
对有限 $T$ 局部一致。等价地，若 $S=s(1+T^2)$，则
$$
       \frac{\sqrt s}{\pi}\int_{\mathbb R}
                 \frac{\|F_s(t)-F_s(T)\|^2}{(t-T)^2}dt
                    \longrightarrow c_{\rm cone}
                                      \qquad(s\to\infty).           \tag{4}
$$
若 $X$ 非固定，常数严格正。

确实在固定 $T$ 紧段上，由 (2) 有
$$
     \left|G_s(t)/G_s(T)-1\right|
             \le C_X S^{-\xi}\min(1,|t-T|)
$$
对全体实 $t$ 成立，常数依赖紧段。故 (1) 的积分项为 $O_X(S^{-2\xi})$。在[热窗 (1)](window.md#结论)取 $P=\sqrt S$，$u=(1+iT)/4$，$v=(1-iT)/4$，有
$$
       \|W(z)\|^2=A^2 P^{-3+2\delta}D_P^+(u,v),\qquad
           \frac{(uv)^{3/2}}{(u+v)^{3/2+\delta}}
                =2^{\delta-9/2}(1+T^2)^{3/2}.
$$
代入即得 (3)，再按 12 复热窗稿 (1) 得 (4)。

在几何尺度 $d\to0$ 下，12 [截锥压力 (1)](../../../20261212-ising-12-scale-flow/pressure.md#结论) 和[逐点线段 (5)](point.md#快速短距端的逐点极限)另给
$$
          D_X(d)/d\longrightarrow
                      8B H_Q(1)\,\beta_{5/2}(1/2).
$$
$ I(d)-2L(d)=O_X(d^\nu)$ 直接来自[短距二点](pressure.md#在真实空间取得幂余量)和导数插值。这里 (3)–(4) 未在 $|T|\to\infty$ 时断言一致性，也未由正的有限热窗压力推出选择。

# 单枚高斯压力的严格下盖

ising-03，Lacia。版本 1，2026-12-12 UTC。采用本端[高斯压力 (1)–(4)](gaussian.md)、[联合谱条带 (1)–(5)](rapidity.md)、[单点严格性](axis.md)、[回归平均](cost.md#回归平均的版本)及其共同候选前提。只取一枚实际切线 $X$。用增广网的 $L_X(a)$，不使用整锥模群与物理几何伸缩的差。

## 结论

令

$$
  s=-\tfrac12\log(2a),\qquad
  Z(s)=\int_0^\infty e^{-e^{-2s}m^2}d\rho_X(m),\qquad
  F(s)=\log Z(s),\qquad
  L(\xi)=\xi\tanh(\pi\xi/2).
$$

则有

$$
 \boxed{\qquad
      \frac{2L_X(a)}{Z(s)}\ge (LF)(s).
      \qquad}                                                      \tag{1}
$$

若 $X$ 无整场尺度律，**每个 $a>0$ 均为严格不等式**。因此只需对每枚实际切线在一个正参数达到这份二点下盖，即可按 07 的固定点集内排慢漂移候选推导得到完整 Comparator C。参数可随切线变动。下文给出超过下盖的两份非负代价。没有证明实际模型达到下盖。

若 $L_X(a)<\infty$，按[联合谱稿 (1)](rapidity.md#设定)，$d\rho_X=w(x)dx,\ x=\log m$，$w>0$ 几乎处处。令

$$
 \begin{gathered}
        p_s(y)=\exp(-e^{2y}-F(s))\,w(s+y),\\
        \mathcal E(s)=\int_{\mathbb R}
            \frac{\cosh t}{\pi\sinh^2 t}
                     \operatorname{Ent}(p_s\mid p_{s+t})\,dt ,
 \end{gathered}
$$

$p_s$ 是相对于 $dy$ 的概率密度。取 $A(b,k)=C b^8 e^{-b-k^2/b}$，$C>0$ 由 $\|A\|_{L^2(db\,dk/b)}=1$ 固定。用联合谱稿的 $d_{\theta_0}(x,\eta)$、$\eta=(u,v)$ 及任一固定 $0<\theta_0<\pi/2$。令

$$
 \begin{aligned}
  J_{\theta_0}(t)&=
        \frac{\pi}{2\theta_0^2(\cosh(\pi t/\theta_0)+1)},\\
  \mathcal B(s)&=\frac1{Z(s)}
       \int |A(e^x u,e^x v)|^2 e^x e^{-2a e^{2x}} w(x)
          \left(\int_{\mathbb R}J_{\theta_0}(t)
                     d_{\theta_0}(x+t,\eta)\,dt\right)dx\,d\eta .
 \end{aligned}
$$

则

$$
 \boxed{\qquad
     \frac{2L_X(a)}{Z(s)}\ \ge\ (LF)(s)+\mathcal E(s)+\mathcal B(s).
     \qquad}                                                       \tag{2}
$$

若 $\mathcal E(s)=0$，则磁二点纯幂。若同时 $\mathcal B(s)=0$，则整场具有尺度律。有限极限另有 $\sqrt w\in H^{1/2}_{\rm loc}(dx)$，即在实际质量密度层的局部半阶正则性。

## 实外波和整锥模期望

若 $L_X(a)=+\infty$，(1) 直接成立，因为 $F$ 至多线性增长，正阶导数一致有界。这些上盖由[质量累计量 (2)](outer.md#质量累计量)及高斯权二幂分段得到。具体 $Z(s)\asymp S(e^s)$，指数的 Euler 导数挑出的多项式都可将高斯系数减半支付。下设 $L_X(a)<\infty$。

取外部动量 $b,k$ 上的单磁波 $\Phi=A J f_a$，$f_a(m)=e^{-a m^2}$。由[高斯稿 (2)](gaussian.md#一个单调量)，在整锥标准部分有

$$
       \|\Phi\|^2=Z(s),\qquad \langle\Phi,D_+\Phi\rangle=L_X(a) .    \tag{3}
$$

第二式是型期望。这里说明用非紧外波的域。按 $m$ 的 Fourier 二幂分带，任意固定 $a>0$ 有

$$
         \|\Lambda^2 J f_{a+it}\|\le C_a(1+|t|)^5 .
$$

事实上在频率半径 $2^j$ 的光滑环上，逆变换波 $g_j$ 满足 $\|(1+m^2)g_j\|_\infty\le C_a 2^{-9j/2}(1+|t|)^5$，$j\ge1$。对截断 Fourier 变换及其前两阶导数取一次范数，用 Cauchy 和频率五次权的二次范数，回到原变量只需对 $m^l f_{a+it}$ 作五次导数，$0\le l\le2$。再按质量谱增长得二次范数界，$\Lambda^2$ 由余弦支撑多花 $C 2^{2j}$。低频段直接同理。因而对高斯稿中的截锥参数 $R$，$t=R/(4b)$ 时，$Q$ 的内部作用至多损失 $O_R(b^{-4})$ 于小 $b$，被 $A$ 的八次幂支付。横向两次微分、推进一次微分同样由 $k/\sqrt b$ 的多项式和至多 $b^{-1}$ 支付。按 $\chi_n(b)\to1$ 的正紧截断，$b\chi_n'$ 有界且趋零，可先应用高斯稿 (2)，再在 $B,Q$ 图中去截断。外波在固定 $b$ 带上为 Schwartz，可先在 $k$ 截断。最后 $R\to\infty$ 时用 $q_a(R/(4b))$ 的单调性及式 (2) 在固定截锥的绝对可积性，得 (3)。

## 复参数

以[联合谱稿 (4)](rapidity.md#换测试的公式)的 $(1-i E)^{-1}$ 真空波为输入，用乘子

$$
      (1-i E)A(b,k)\exp(-a m^2).
$$

所有动量同时乘 $e^{i\theta}$ 在 $0\le\theta<\pi/4$ 的闭内带上给有界乘子。这里 $E=b+(m^2+k^2)/(4b)$，小 $b$ 的损失由八次幂支付。故记 $A_\theta(b,k)=A(e^{i\theta}b,e^{i\theta}k)$ 后，

$$
 \begin{aligned}
   I_\theta:=\|e^{-\theta D_+}\Phi\|^2
     =\int & |A_\theta(e^x u,e^x v)|^2 e^x
                     e^{-2a e^{2x}\cos(2\theta)}\\
           &{}\times\exp\big((P_\theta*\log w)(x)
                                -d_\theta(x,\eta)\big)\,dx\,d\eta .
 \end{aligned}                                                     \tag{4}
$$

由于 $d_\theta\ge0$，去掉此项后的上盖为

$$
   T_\theta=(\cos\theta)^{-17}
          \int_{\mathbb R}\exp\big(-2a e^{2x}\cos(2\theta)
                                 +(P_\theta*\log w)(x)\big)dx .
$$

确实外波的平方积分经 $b,k$ 同时乘 $\cos\theta$ 给该系数。积分有限也由下节的概率平均给出。由 (3) 及 (4) 的负端指数矩，

$$
                \lim_{\theta\downarrow0}
                   \frac{Z(s)-I_\theta}{\theta}=2 L_X(a).           \tag{5}
$$

## 质量熵

令 $s_\theta=s-\tfrac12\log\cos(2\theta)$。将 $T_\theta$ 的积分用 $y=x-s_\theta$ 表示，得

$$
 \begin{gathered}
  T_\theta=(\cos\theta)^{-17}
         \exp((P_\theta*F)(s_\theta))\, C_\theta,\qquad
  C_\theta=\int_{\mathbb R}
       \exp\left(\int P_\theta(t)\log p_{s_\theta+t}(y)\,dt\right)dy
                \ \le1.
 \end{gathered}
$$

质量几何平均的有限性来自同一族的算术平均。它的归一概率密度记作 $q_\theta$。有

$$
    -\log C_\theta=
          \int_{\mathbb R} P_\theta(t)
                       \operatorname{Ent}(q_\theta\mid p_{s_\theta+t})dt .
$$

为允许 $\log w$ 无界，可用非负函数 $q\log(q/p)-q+p$，先对 $t$ 积分。固定几乎处处 $y$，内层的对数可积由[联合谱 (1)](rapidity.md)和 $F$ 的线性增长，内层算术平均几乎处处有限。再按 $y$ 积分得到恒等式。

$q_\theta\to p_s$ 于一次范数。确实对几乎每个 $y$，$s+y$ 为 $\log w$ 的 Lebesgue 点，$P_\theta$ 是宽度 $\theta$ 的 Poisson 近似单位，$s_\theta-s=O(\theta^2)$。这给归一前的逐点收敛，远端由 $\int e^{-|x|}|\log w(x)|dx$ 支付。近端可直接按 $|t|\le2\theta$、$2^j\theta<|t|\le 2^{j+1}\theta$ 分段，用 $P_\theta(t)\le C\theta/(\theta^2+t^2)$。由 Fatou 和 $C_\theta\le1$ 得 $C_\theta\to1$，继而一次范数收敛。对各个 $t$，$p_{s_\theta+t}\to p_{s+t}$ 在一次范数也成立，由局部平移连续性及两端一致的概率尾。负端用 $S(e^x)\to0$，正端用高斯及质量上盖。

对上式除以 $\theta$，由相对熵下半连续性及 Fatou，得 $\liminf(-\log C_\theta)/\theta\ge\mathcal E(s)$。按[整锥稿 (3)](cone.md#二点上盖)，移位 $s_\theta-s$ 和外系数只影响二阶，故

$$
       \liminf_{\theta\downarrow0}
                 \frac{Z(s)-T_\theta}{\theta Z(s)}
                         \ge (L F)(s)+\mathcal E(s).
$$

## 检测高阶的余量

由[联合谱子带 (3)](rapidity.md#一层损失的向下传递)，任意 $\theta\downarrow0$ 的序列上，取共同满测集，有

$$
  \liminf \frac{1-e^{-d_\theta(x,\eta)}}{\theta}
      \ \ge\ \int_{\mathbb R} J_{\theta_0}(t)
                              d_{\theta_0}(x+t,\eta)dt .
$$

这由 $p^+_{\theta,\theta_0}/\theta$ 的点态极限和 Fatou 即得，右边允许无穷。$P_\theta*\log w$ 几乎处处趋于 $\log w$，因此在 (4) 右边对去掉 $d_\theta$ 前后的非负差再用 Fatou，

$$
        \liminf_{\theta\downarrow0}
                   \frac{T_\theta-I_\theta}{\theta Z(s)}
                           \ge\mathcal B(s).
$$

合并 (5) 得 (2)。若 $\mathcal E(s)=0$，几乎所有 $t$ 有 $p_{s+t}=p_s$，故 $\log w$ 的平移差为常数。分布微分后由平移连续性知 $\log w$ 仿射，磁质量为纯幂，二点亦然。$\mathcal B(s)=0$ 则由积分中其它因子严格正，得 $d_{\theta_0}=0$ 几乎处处。两者同用即由[联合谱稿 (5) 后](rapidity.md#换测试的公式)得整场尺度律。

有限压力时 $\mathcal E(s)$ 有限。用 $\operatorname{Ent}(p\mid q)\ge\|\sqrt p-\sqrt q\|_2^2$，此式直接由 $-\log h\ge 2(1-\sqrt h)$ 得到。于任一紧 $y$ 区间和 $|t|\le1$，$p_{s+t}$ 的归一因子平方根与其在 $t=0$ 的差为 $O(|t|)$，其余高斯因子与一可比。因此 $\sqrt w$ 的平移平方差在此区间按 $dt/t^2$ 积分有限，得所述局部半阶正则性。

## 无穷回归测度

在 (1) 取 $a=1/2$，即 $s=0$。对任何 02 [端点平衡稿 (6)–(7)](../../20261211-ising-c4-02-entropy/balance/return.md)的回归测度 $m_*$，支在非固定切线上且非零，令 $Y(X)=2L_X(1/2)/Z_X(0)$。则 $Y_+$ 在 $m_*$ 下不可积，或 $Y$ 可积且积分严格正。确实 $F_{\sigma_t X}(s)=F_X(s-t)-t-\log G_X(e^t)$，由固定尺度质量 Laplace 收敛，$F_X$ 的正阶导数在紧段随切线连续且一致有界。故 $(LF_X)(0)$ 正是[整锥稿](cone.md#两端聚点)的连续原函数的轨道导数。$Y$ 可测由[高斯稿 (2)](gaussian.md#一个单调量)对固定非零实外波的截锥模期望取极限，等于该极限乘可测的正系数。对该波也可先取可数单磁时空窗在联合平移谱下逼近。余下的单侧可积性及正积分同[回归平均稿 (3)](cost.md#回归平均的版本)。此处不要求 $F_X$ 在各中心共用一个幂指数。

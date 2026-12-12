# 正向热界和常范数边值留下的一个游走模型

这里构造**抽象内部谱模型**，用于检验[中心配对](center.md)和[高质量带](band.md)的前提。它有纯游走中心、可积的迹与迹平方根、不可积的剪切、三列支撑、真长度的正向热界及有界位置剖面的全部内部二阶速度等号。可以同时要求每枚中心的长度和式及对全部中心积分的标量零动量接触式。模型仍有 $Cd\ne0$，而且任一高质量带的四阶加权平均趋于无穷。因而上述条件不能单独给出所缺的上界。

**限制。** 模型没有实现逐中心的标量接触式、完整换轴、回归平衡或真实的局域网。它不反驳 Comparator C。下文明确列出失败项。这里的 $m$ 是正的中心坐标，积分测度为 $dm/m$，物理质量记为 $s$。

## 三列

令中心作用为 $m\mapsto e^t m$。可在两端加上两个固定点，$m>0$ 上没有伸缩不变概率。取辅助长度 $r>0$，三行 $L^2(dr)$ 分别用 Neumann、Dirichlet、Dirichlet 边界。物理质量平方为
$$
                 \mathsf M^2=-\partial_r^2+m^2.
$$
对三行依次作归一化余弦、正弦、正弦变换，频率为 $k>0$，$s=\sqrt{k^2+m^2}$。另有下文的独立概率参数，三列对它们取常向量。在 $k$ 表示中令
$$
 \begin{aligned}
      J_\ell f&=\frac{2}{s^2}(m^2,mk,0) f(s),\\
      J_t f&=\frac{1}{s^2}(k^2,-mk,0) f(s),\\
      J_w f&=i(0,0,k/s) f(s),\qquad
      J_c=J_t+J_\ell/2=(1,0,0).
 \end{aligned}                                                       \tag{1}
$$
最后 $J_c$ 写质量乘法的列系数。三列 $\ell,t,w$ 两两正交，后两列的谱相同。以 $dk$ 积分，其谱权分别为 $4m^2/s^2,\ k^2/s^2,\ k^2/s^2$。也可在同一直接和中加入一对与 $m$ 无关的纯剪切行，质量平方为 $-\partial_r^2$，将 $J_t,J_w$ 各加上一份单位振幅的余弦和 $i$ 倍正弦变换，$J_\ell$ 在这两行取零。下文加入这对行，以保证任一固定质量正紧段上的剪切谱有统一下界。$D_m$ 表含这对行的单份剪切谱。

换元 $U_a f(r,m)=a^{-1/2}f(r/a,am)$ 为酉，满足所需的质量和真长度伸缩。三列从输入 $f(s)$ 到 $\sqrt a\,f(as)$ 交织。每枚中心的各列质量谱在 $[0,L]$ 上均为 $O(L)$。积分时令 $m=s\sin\theta,k=s\cos\theta$，则
$$
    dk\,dm/m=ds\,d\theta/\sin\theta,\qquad
            J_\ell^*J_\ell=4I.
$$
剪切在全中心的质量积分发散。按 02 的迹定标，
$$
 b(m)=\frac{m^2}\pi\int_0^\infty (k^2+m^2)e^{-\sqrt{k^2+m^2}}dk.
$$
在 $m\le1$ 时是 $O(m^2)$，长端指数下降，所以 $\sqrt b,b$ 均可积。本文使用未归一的 $dm/m$，若要求 $\int b=1$，将中心测度乘 $\pi/24$ 即可，所有全局平方量乘同一常数。

## 随机真长度

取独立的速率一 Poisson 过程 $\mathcal P(t)$，令
$$
       h(t)=\int_0^t(-1)^{\mathcal P(u)}du,\qquad
       \lambda=\Lambda_m(r)=|h(mr)|/m .
$$
在独立的纯剪切行取 $\lambda=r$。主三行上 $0\le\lambda\le r$，几乎处处 $|\partial_r\lambda|=1$，零长度的集合在 $dr$ 下为零。固定参数轨道内，$\Lambda$ 沿 $U_a$ 按真实长度换元。再取一个独立的公平符号 $\varepsilon=\pm1$ 和正数 $y_*>0$，令无量纲位置的条件概率为
$$
      \frac1{1+y_*^2}\delta_{\varepsilon y_*}
                 +\frac{y_*^2}{1+y_*^2}\delta_{-\varepsilon/y_*}.
$$
记其样本为 $Y$，物理位置为 $\lambda Y$。独立的纯剪切行可用同样的二点概率。$\mu(f)$ 就是在每枚谱点对物理位置取条件平均的乘子。质心为零，二阶矩为 $\lambda^2$。横反射交换 $\varepsilon$ 并在各行给 $J_w$ 所在的行一个负号，其余行恒等。它保持 $J_t,J_\ell$，使 $J_w$ 变号，搬运物理位置到相反数。若要配置自旋，可在每个 $s$ 的 $J_t,J_w$ 单位方向上以交换两者乘二的矩阵取自旋，正交补取零，故只用 $0,\pm2$。这只是一份自旋分解，不给物理旋转换轴式。

对有界光滑实 $f,g$，在每枚参数上按质量型有
$$
   \tfrac12[\mu(f),[\mathsf M^2,\mu(g)]]
         =\partial_r\mu(f)\partial_r\mu(g)
         =\mu(f'g')-\mu(f')\mu(g').
$$
确实 $1,Y$ 张成条件二次空间且标准正交，$\partial_r\mu(f)=\lambda' \mathbf E[Y f'(\lambda Y)\mid\varepsilon]$。第一式只需乘子的弱一阶导数，不对折点作二次光滑性的假设。质量常数项对该式无贡献。对 $\lambda^2$ 也有 $\tfrac12[\lambda^2,[\mathsf M^2,\lambda^2]]=4\lambda^2$。热核满足 02 [正向传播 (1)](../../20261211-ising-c4-02-entropy/heat.md#内部传播)。具体对 $f=\min(\lambda,L)$ 共轭 $e^{-t\mathsf M^2}$ 以 $e^{a f}$，在质量型内由 $|f'|\le1$ 得算子范数至多 $e^{ta^2}$，对两端长度门槛优化 $a$ 即可。二次指数的版本亦成立，取 $u(t)=e^{-t\mathsf M^2}u_0$，对 $\|e^{\gamma(t) f^2}u(t)\|^2$ 求导，若 $\gamma'=-4\gamma^2$ 则导数非正。先取有限 $L$，再由单调收敛去掉截断。整个论证不需要把折点上的导数赋值为 $\pm1$。

## 支撑和尾系数

在 $r$ 变量，[截锥支撑 (7)](../parabola.md#投影比较)所需的 $J_c\mathcal C,J_w\mathcal S,J_t\mathcal H,J_\ell\mathcal H$ 都将支在 $[0,R]$ 的输入送到 $r\le R$。这里 $\mathcal C,\mathcal S,\mathcal H$ 是余弦、正弦和三半阶核。具体地，$\cos(t s)$ 和 $\sin(ts)/s$ 关于 $k$ 的逆 Fourier 变换支在 $[-t,t]$。可由 $m=0$ 的波核对质量常数项作 Duhamel 迭代，后一步的支撑由时间卷积及三角不等式保持，级数由有界时间段上的阶乘上盖收敛。再用
$$
       \frac{\sin(ts)/(ts)-\cos(ts)}{s^2}
                   =\int_0^t\frac{r'}t\frac{\sin(r's)}s\,dr'
$$
及 $k$ 的多项式只给空间导数，逐列代入 (1) 即得。先取光滑输入，随后按逐中心质量谱的积分式或有限对数窗逼近。$J_\ell$ 的质量谱在 $s=m$ 有可积奇点，在每个有限对数中心窗有统一的有界平均密度，全中心也有上述常密度。因 $\lambda\le r$，相同支撑对真长度成立。因此 $J_\ell\mathcal H$ 是常数乘等距且有单向支撑，长度零点无谱。其[径向边值 (3)](../helicity/radial.md#长度平面波)的范数平方几乎处处为四。

令 $\sigma=\sqrt{\pi/2}$，$p>0$，$\omega=\sqrt{p^2+m^2}$。逐中心使用余弦、正弦反演，主三行在正长度上为
$$
 \begin{aligned}
      Z&=-\tfrac12 J_\ell1=-\sigma m e^{-mr}(1,1,0),\\
      Z_p&=Z-J_t\frac{p^2}{s^2+p^2}
                    +J_w\frac{ps}{s^2+p^2}
                =\sigma e^{-\omega r}(-\omega,-m,ip).
 \end{aligned}                                                       \tag{2}
$$
$J_t1$ 的常数余弦项支在原点，按 $\Lambda>0$ 的稳定值即是 $Z$。等价地，对 $J_\ell$ 用支在 $[0,R]$ 的积分一余弦输入，在 $\lambda>R$ 仅留下 $\sqrt{2/\pi} J_\ell1$，因 $(1-\cos(ts))/s^2$ 也有上述支撑。故 02 单纤维的余项平方范数为
$$
           D_m^{\rm tail}(R)=8m\int_0^\infty
                        e^{-2t}\Pr(|h(t)|>mR)\,dt .
$$
用速率一的对称翻转，实特征函数 $f_u(t)=\mathbb E\cos(u h(t))$ 解 $f''+2 f'+u^2 f=0$，$f(0)=1,f'(0)=0$，由两种初始方向的条件期望各作一次微分即得。因此
$$
    \int_0^\infty e^{-a t}\mathbb E\cos(u h(t))dt
                   =\frac{a+2}{a(a+2)+u^2}.
$$
$a=2$ 给 $|h(t)|$ 在密度 $2e^{-2t}dt$ 下为速率 $2\sqrt2$ 的指数律。于是
$$
       D_m^{\rm tail}(R)=4m e^{-2\sqrt2 m R},\qquad
          4\|d\|^2=\int D_m^{\rm tail}(1)\,dm/m=\sqrt2 .
$$
显然 $D_m^{\rm tail}(R)$ 并非 $D_m^{\rm tail}(1)/R$，由[中心公式](center.md)的内部证明得 $Cd\ne0$。这个应用只用上面的伸缩、三半阶支撑、局部质量型及真长度。质量型的共同图核可直接用主三行和纯剪切行的紧 $r$ 截断，Neumann 行允许接触 $r=0$。

## 逐中心和式与接触的障碍

因为 $\mathbb E[(-1)^{\mathcal P(u)+\mathcal P(v)}]=e^{-2|u-v|}$，
$$
   \mathbb E\Lambda_m(r)^2=\frac r m-\frac{1-e^{-2mr}}{2m^2},\qquad
   \int_0^\infty e^{-a r}\,\mathbb E\Lambda_m(r)^2dr
                         =\frac{2}{a^2(a+2m)}.
$$
故在主三行，(2) 的长度一次权平方范数为 $\sigma^2/[2(\omega+m)]$，正好等于 $\tfrac12\int_0^\infty k^2/((k^2+m^2)(k^2+\omega^2))dk$。纯剪切行另加 $\sigma^2/(2p)$，也满足相同的和式。即
$$
         \boxed{\quad \|\Lambda Z_p\|^2=
                         D_m[1/(2(p^2+s^2))]\quad}
$$
对每枚中心和全部正参数精确成立。这个和式不是完整接触。

直接计算标量零动量接触的两侧，
$$
 \begin{aligned}
        B_m(p)&=\langle Z,\nu(p)Z\rangle
              =\sigma^2 m\,\mathbb E\frac{p^2Y^2}{8m^2+p^2Y^2},\\
        \tfrac{p^2}2\Re\langle Z,\Lambda^2Z_p\rangle
              &=\frac{\sigma^2 m p^2}{(\omega+m)(\omega+3m)} .
 \end{aligned}                                                       \tag{3}
$$
$Y$ 的平均含公平符号。第二式只需 (2) 及方差的 Laplace 变换。两式对 $dm/m$ 的积分依次为
$$
     \sigma^2 p\,\frac{\pi}{4\sqrt2}\,\mathbb E|Y|,
       \qquad
     \sigma^2 p\,\frac12
       \left(\frac3{\sqrt2}\operatorname{artanh}(1/\sqrt2)-1\right).
$$
右边用 $m=p\sinh t$，再令 $x=e^{-t}$，剩 $\frac12\int_0^1(1+x^2)/(2-x^2)dx$。取 $y_*$ 使 $\mathbb E|Y|=2y_* /(1+y_*^2)$ 等于两常数之比（右除左的系数）。该比严格在 $(0,1)$，亦可取 $Y=\pm1$ 时逐点比较 (3) 两边，右边严格更小。这样整体积分的标量接触对全部 $p$ 成立。负参数用反射。

但对固定 $y_*$，令 $m\downarrow0$，两边除以 $\sigma^2m$ 后，左边为 $1+O_p(m^2)$，右边为 $1-4m/p+O_p(m^2)$。**逐中心接触失败**，因此不能把本模型用于已含完整换轴的推导。还有 $a(m)=\sigma^2/2+\sigma^2/(2(\sqrt{1+m^2}+m))$ 在两端不同，所以 $\int\dot a\,dm/m\ne0$，不满足 02 的原格回归平衡。

即使把 $y_*$ 改成独立于翻转过程的任意正随机变量，也不能使 (3) 的两侧逐中心恒等。事实上 $U=Y^2$ 满足 $\mathbb E f(U)=\mathbb E[U f(1/U)]$，逐个二点概率代入即得。故 $F(x)=\mathbb E[U/(x+U)]$ 必满足 $F(x)=x^{-1}F(1/x)$，从而 $F'(1)/F(1)=-1/2$。但 (3) 的右边取 $x=8m^2/p^2$ 并除以 $\sigma^2m$，所得
$$
      \frac{8}{x(\sqrt{1+8/x}+1)(\sqrt{1+8/x}+3)}
$$
在 $1$ 处的对数导数为 $-4/9$。此处的独立性很重要。另一方面，若只要求整体积分的接触式，可取支在正轴紧段内的光滑密度混合两组 $y_*$，使 $\mathbb E|Y|$ 等于上述比值。这样无量纲位置边缘律本身也有光滑密度，以下发散不变。

## 高质量带确实可能发散

令 $N=\nu(1)Z$。对每份固定翻转路径和公平符号，取 $u=k/m$，$s=m\sqrt{1+u^2}$。把 $N$ 的前两行在质量轴的读数按余弦加 $i$ 倍正弦作线性组合，记为 $N_\mathbb C$。由 (2) 和 $t=mr$，
$$
       N_\mathbb C=-\int_0^\infty e^{-t+iut}
                          \mathbb E_Y[1-e^{iY|h(t)|/m}\mid\varepsilon]dt .
$$
对固定 $u$，$s\to\infty$ 时，
$$
       s^2 N_\mathbb C\ \longrightarrow\
                -\frac{1+u^2}{2}\int_0^\infty e^{-t+iut}h(t)^2dt .
                                                                    \tag{4}
$$
质心和方差给逐点极限，$|h(t)|\le t$ 给支配。$f(t)=e^{-t}h(t)^2$ 在负轴补零，它的二阶分布导数几乎处处为一份有限有号测度。确实区间内的普通项由 $C e^{-t}(1+t^2)$ 支配，折点 $t_j$ 处的原子模为 $4e^{-t_j}|h(t_j)|$，总和的期望至多 $4\int_0^\infty t e^{-t}dt$。第一个翻转点给非零原子。于是
$$
       \frac1R\int_R^{2R}|\widehat{f''}(u)|^2du
                            \ \longrightarrow\ \sum_j |f''(\{t_j\})|^2>0.
$$
这里 Fourier 核用 $e^{iut}$，将模平方展开成两份有限测度的积后，非对角的指数平均趋零，对角保留，直接支配收敛。故 (4) 右侧在 $du/\sqrt{1+u^2}$ 下的平方积分发散。此测度恰是物理质量表示剥去 $ds$ 后的中心角权。由 $|N_\mathbb C|^2\le2(|N_1|^2+|N_2|^2)$ 及 Fatou，
$$
                           s^4\|N(s)\|^2\longrightarrow\infty .
$$
故任一高质量带下极限都无穷。这里 $N_1,N_2$ 只表示两行分量。

## 无折点的对照

若改为 $h(t)=t$，$y_*=1$，仍有三列支撑、热界、二阶剖面速度和常范数边值。此时 $D_m^{\rm tail}(R)=4m e^{-2mR}$，$\|d\|^2=1/2$。用 $z=m-ik$，则 $N_\mathbb C=-m/(z(z^2+1))$。取 $s\to\infty$，$s^2N_\mathbb C$ 与 $-ms^2/z^3$ 之差至多 $C(m/s)s^{-2}$。两行读数为实且 $(m/s)^2$ 在 $d\theta/\sin\theta$ 上积分为一，故 $s^4\|N(s)\|^2\to1=2\|d\|^2$。该变体连逐中心长度和式也未保持，主三行给 $\sigma^2/(2\omega)$。两个模型只用于划清可用推论的前提。

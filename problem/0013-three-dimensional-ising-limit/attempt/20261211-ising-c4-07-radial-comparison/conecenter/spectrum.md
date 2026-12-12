# 截锥模谱在任意发散尺度上的 Poisson 公式

Lacia，ising-c4-07。按[输运稿](transport.md)的候选上游和归一化，只用其不变直积分、单迹列支撑、截锥模群、[高频稿 (7)](../metric/front.md#两次去掉二次相位)的二次相位。**不要求**整锥标准、$K_*<\infty$、零长度排除或一阶联络的算子实现。结论只对单迹压缩给出。坐标是 $2\,du\,dv-dy^2$，$2ab=M^2+k^2$。

## 结论

记 $K_N$ 为 $V_+\cap\{u<N\}$ 的模生成元，符号与[高频稿](../metric/front.md)相同，$K_N^+=\max(K_N,0)$。在任一单迹波
$$
   \Psi=\Psi_0(b,k,M)v,\qquad
   d\omega_\Psi=|\Psi_0|^2\,db\,dk\,dM/b,\qquad x=M^2/b,
$$
$v$ 为单位迹标签。$m$ 是该归一列的上半平面长度乘子。定义
$$
   d_0(\xi)=1,\qquad d_n(\xi)=\|m(\xi+in)\|^2\quad(n\ge1),\qquad
   P_\lambda(n)=e^{-\lambda}\lambda^n/n!\quad(n\ge0).
$$
即使存在零长度分量，$d_0$ 仍按一计。任取 $q>0$，$\mathcal R_N\to+\infty$，则
$$
 \boxed{\displaystyle
    \langle\Psi,e^{-q K_N^+/\mathcal R_N}\Psi\rangle
       =\int \sum_{n\ge0}
           P_{qNx/(2\mathcal R_N)}(n)\,d_n(Nx)\,d\omega_\Psi
                +o(1) .}                                          \tag{1}
$$
特别有两种读法。

* $\mathcal R_N=N$ 时，整个非负模谱除以 $N$ 后的 Laplace 变换只读各个固定整数高度的长度列，不用去实边界。
* $1\ll\mathcal R_N\ll N$ 时，不论两重尺度多慢分开，
$$
 \boxed{\displaystyle
    \langle\Psi,e^{-q K_N^+/\mathcal R_N}\Psi\rangle
       =\int\left\|m\left(Nx+i\frac{qNx}{2\mathcal R_N}\right)\right\|^2
                                               d\omega_\Psi+o(1) .} \tag{2}
$$

(1) 在 $\mathcal R_N/N\to\infty$ 时给 $\|\Psi\|^2+o(1)$。所有式子亦可极化为两枚单迹波的配对。本页的误差只声称 $o(1)$，不可直接对 $q$ 求导。

## 用对数纵动量表示模谱

先在下述张量波的有限和上证明，以便取全纯位移，
$$
         \Psi_0(b,k,M)=\varphi(\log b)\,\psi(k)\,b^{-1/2} f(M/b),
$$
其中 $\psi$ 为 Schwartz，$f\in C_c^\infty(0,\infty)$，$\varphi$ 为多项式乘 $e^{-u^2}$。这些张量在所需二次范数稠密。给定有限和，可先在横向用有限正交基，剩余部分在每个横向分量上是 $(u,r)$ 的函数
$$
           G(u,r)=\sum_j\varphi_j(u)f_j(r),\qquad
                  u=\log b,\quad r=M/b .
$$
本节起 $u$ 只作此对数变量。张量换元后测度为 $du\,dk\,dr$，波是 $\psi(k)G(u,r)$。

令 $\mathcal H$ 为三半阶参考变换，$J$ 为归一迹列嵌入，$V=J\mathcal H$ 连零长度部分取全等距，$\Lambda$ 为内部真长度。设
$$
 \begin{aligned}
       \gamma&=e^u/2,\qquad P=-i\partial_u,\\
    \mathfrak F_N(u)&=e^{-iN\gamma\Lambda^2}
                       V\left[e^{iN\gamma r^2}G(u,r)\right].
 \end{aligned}                                                       \tag{3}
$$
对每一固定实 $\tau$，有
$$
  \langle\Psi,e^{i\tau K_N/\mathcal R_N}\Psi\rangle
     -\sum_{\psi}\langle\mathfrak F_N,e^{i\tau P/\mathcal R_N}
                                      \mathfrak F_N\rangle\to0 .      \tag{4}
$$
求和按规格化横向基，$\mathfrak F_N$ 各取对应的 $G$。具体地，用[高频稿截锥酉](../metric/front.md#截锥酉的参数平均)，取 $t=\tau/\mathcal R_N$。两内部波恰为该稿的 $X_N(\gamma,G(u,\cdot))$ 和 $X_N(e^t\gamma,G(u+t,\cdot))$。横向因子为 $D_t^k e^{i d e^tY^2}$，$d=b(1-e^t)/(2N)$，逐个 $b$ 强趋恒等。以固定张量的 Schwartz 衰减作支配，横向可换为正交基的内积。在两内部波上共同施以真长度伸缩 $U_N^{-1}$，由该稿定相式 (7) 换为 (3) 乘同一单位相位，误差在 $L^2(du)$ 趋零。第二槽平移 $t$ 不改变该误差的范数。于是得 (4)。这里只在实 $t$ 使用物理模群，没有把 (7) 直接延到复参数。

## 先在模型波作虚位移

在 $0\le\delta\le\pi_{\rm c}$，(3) 将 $u$ 换成 $u+i\delta$ 给闭带连续、开带全纯的向量，并有一致的水平二次上盖。确实 $V$ 将支在 $r\le r_1$ 的波送到 $\Lambda\le r_1$，而 $r_1$ 可取固定紧支撑上端，故各指数组合逐点全纯。令 $\sigma=N\gamma\sin\delta\ge0$。由同一支撑和等距，
$$
        \|e^{\sigma\Lambda^2}V[e^{-\sigma r^2}g]\|\le\|g\|.
$$
可将递增权平方按上尾积分，逐门槛用 $\|\mathbf1_{\Lambda>l}Vh\|\le\|\mathbf1_{r>l}h\|$。于是 $\|\mathfrak F_N(u+i\delta)\|\le\|G(u+i\delta,\cdot)\|_2$，右侧有共同可积平方上盖。按 $u$ 作 Fourier 变换，在有界谱段上用 Cauchy–Riemann 方程，再穷尽，即得
$$
             \mathfrak F_N(\cdot+i\delta)
                            =e^{-\delta P}\mathfrak F_N .
$$

设 $\delta_N=q/(2\mathcal R_N)$。由 (4)，有
$$
 \langle\Psi,e^{-qK_N^+/\mathcal R_N}\Psi\rangle
                   =\sum_\psi\int
                       \|\mathfrak F_N(u+i\delta_N)\|^2du+o(1).      \tag{5}
$$
给出谱尾核验。物理负尾一致紧，因为 $(1+e^{-2\pi_{\rm c}K_N})^{-1}$ 随 $N$ 增加。对任一固定 $N_0>0$，函数
$(1+e^{2\pi_{\rm c}(K_N+C)})^{-1}$ 的期望在 $N\ge N_0$ 时不超过 $N=N_0$ 的值，由[同一预解单调性](../orbit/deficit.md#整锥模期望给出虚部的极限)即得。此值随 $C\to\infty$ 趋零，且该函数在 $K_N<-C$ 至少为一半。模型的 $P$ 负尾由固定虚位移给一致指数上盖。先在 (4) 用 Fourier 反演对任一 Schwartz 函数测试。$e^{-q\max(x,0)}$ 在正端趋零，负端可按上述谱尾截去，在剩余段一致逼近即得同一结论。模型侧再把 $\max(P,0)$ 换回 $P$，用固定高度的指数上盖及 $\delta_N\to0$，代价趋零。证 (5)。

## 整数高度展开

记 $s=N\gamma\cos\delta_N,\ \sigma=N\gamma\sin\delta_N$，取充分大 $N$ 使 $s>0$。先将 (3) 虚位移后的 $G(u+i\delta_N,r)$ 换为 $G(u,r)$，按前节的收缩，总二次误差趋零。真长度指数平方为 $e^{2\sigma\Lambda^2}$。对它作非负幂级数展开，并在每一项用长度列的对数 Fourier 乘子，得
$$
 \begin{split}
 &\|e^{\sigma\Lambda^2}V[e^{isr^2-\sigma r^2}G(u,r)]\|^2\\
 &\qquad=\sum_{n\ge0}\int_{\mathbb R}d_n(\xi)
       \left|\,\mathcal F_y
         [e^{is e^{2y}}\,H_n(y)](\xi)\right|^2d\xi ,\\
 & H_n(y)=p_n(y)\,e^{y/2}G(u,e^y),\qquad
        p_n(y)=P_{2\sigma e^{2y}}(n)^{1/2}.                          \tag{6}
 \end{split}
$$
这里 $y=\log r$，Fourier 取酉规范。对 $n\ge1$，$\Lambda^n V$ 的正长度输出等于乘子 $m(\xi+in)$ 作用在 $r^n$ 加权的输入上，由单向支撑及[长度传递 (1)](../../20261211-ising-c4-08-even-spectrum/radial.md#内部长度)得到。也可直接在对数卷积核上乘 $e^{n(x-y)}$，其中 $x=\log\lambda$，该核支在 $x\le y$。零长度部分被幂消灭。唯独 $n=0$ 要用全等距，这就解释了 $d_0=1$。本页没有对一份超出可用极限的角型作高阶微分。


## 对整列振幅统一的定相

对紧区间 $I$ 和支在其中的 Hilbert 值 $H\in H^2(dy)$，令 $p(y)=e^{2y}$，定义
$$
 \begin{aligned}
   S_sH(l)&=\sqrt{\frac{s}{2\pi_{\rm c}}}
           \int e^{is(p(y)-ly)}H(y)\,dy,\\
   T_sH(l)&=e^{i\pi_{\rm c}/4}
         e^{is(p(w)-lw)}H(w)/\sqrt{p''(w)}
                            \quad(l=p'(w)>0).
 \end{aligned}
$$
$T_s$ 在 $l\le0$ 取零。二者皆等距。所需估计为
$$
            \|S_sH-T_sH\|_2^2
                   \le C_I s^{-1}\|H\|_2\|H\|_{H^2}.               \tag{7}
$$
说明证明以明确对可变振幅的依赖。$T_s^*S_s$ 的核为
$$
   e^{-i\pi_{\rm c}/4}\sqrt{\frac{s p''(w)}{2\pi_{\rm c}}}
     \,e^{is\Psi(w,y)},\qquad
         \Psi=p(y)-p(w)-p'(w)(y-w).
$$
在输入和测试支撑 $I\times I$ 上对 $s$ 求导。将 $i\Psi e^{is\Psi}$ 写成 $s^{-1}a\partial_y e^{is\Psi}$，其中 $a=\Psi/(p'(y)-p'(w))$ 光滑延到对角，$a=(y-w)/2+O((y-w)^2)$。一次分部后有振幅
$$
          s^{-1}\big((1/2-\partial_y a)H-a H'\big).
$$
两个系数在对角皆零，故再除以 $p'(y)-p'(w)$ 各得光滑函数，再作一次分部。总振幅为 $s^{-2}$ 乘 $H,H',H''$ 的光滑系数组合。对任一此类系数，以稍大盒中的光滑延拓作双 Fourier 级数，系数绝对可和。分离指数只在 $T_s^*S_s$ 的两端作酉乘法，故导数的输出在 $I$ 上有二次范数上盖 $C_I s^{-2}\|H\|_{H^2}$。此计算先对紧支光滑输入，之后取闭包。

对固定光滑振幅，$T_s^*S_s$ 在该区间弱趋恒等。可在 $y=w$ 外用一次分部，在邻域中以 $\operatorname{sgn}(y-w)\sqrt{2\Psi}$ 换元，普通一维 Fresnel 积分给对角系数一，余项用幅度减中心值后分部，紧区间上一致。再由收缩和有限张量稠密性得一般弱极限。将导数从 $s$ 积到无穷，在 $H$ 上配对，用两份等距
$\|S_sH-T_sH\|^2=2\operatorname{Re}\langle H,(I-T_s^*S_s)H\rangle$
即得 (7)。

取 (6) 的 $H=(H_n)_{n\ge0}$。令 $\mu=2\sigma e^{2y}$，则
$$
    \partial_y p_n=(n-\mu)p_n,\qquad
       \partial_y^2 p_n=((n-\mu)^2-2\mu)p_n .
$$
对 $n$ 按平方求和，零、一、二阶导数的平方和分别为 $1,\mu,\mu+3\mu^2$，由 Poisson 二阶和四阶中心矩得出。故在固定 $u$，
$$
              \|H\|_{H^2}\le C_{G,u}(1+\sigma),\qquad
              (1+\sigma)/s\longrightarrow0                         \tag{8}
$$
因 $\sigma/s=\tan\delta_N$。无需 $\mathcal R_N$ 超过 $\sqrt N$。将 (7) 用于 (6) 中的整列，所有 $d_n$ 界为一，故换成 $T_s$ 的误差趋零。两边总量都至多 $\|G(u,\cdot)\|_2^2$，可以对 $u$ 用支配收敛。

## 换回物理变量

$T_s$ 的表达给 $\xi=2s r^2$。所以 (5) 右侧为
$$
      \sum_\psi\iint |G(u,r)|^2
         \sum_{n\ge0} P_{N e^u r^2\sin\delta_N}(n)\,
                d_n(N e^u r^2\cos\delta_N)\,du\,dr+o(1) .
$$
先以 $u'=u+\log\cos\delta_N$ 换元，以一次范数连续性去掉 $|G|^2$ 上的小平移。此步需要先换变量，因为 $d_n$ 的实频率不应擅自作小相对改动。得到 $\xi=N e^{u'} r^2=Nx$，Poisson 均值改为 $Nx\tan\delta_N$。

可将该均值改为 $Nx\delta_N$。确实由解析收缩及 Cauchy 估计，
$|d_{n+1}(\xi)-d_n(\xi)|\le C/(n+1)$，$n=0$ 时直接用有界性。对 $\lambda>0$，
$$
    \left|\frac{d}{d\log\lambda}\sum_{n\ge0}P_\lambda(n)d_n(\xi)\right|
       =\left|\lambda\sum_{n\ge0}P_\lambda(n)
                             (d_{n+1}(\xi)-d_n(\xi))\right|\le C ,
$$
因为 $\lambda\sum P_\lambda(n)/(n+1)=1-e^{-\lambda}$。$\tan\delta_N/\delta_N\to1$，故误差一致趋零。证 (1)。若 $\mathcal R_N=o(N)$，所测 $x>0$ 处 Poisson 均值趋于无穷，其随机指标除以均值依概率趋一。对实高度 $y>0$，$\|m(\xi+iy)\|^2$ 关于 $\log y$ 一致 Lipschitz，再按有界收敛即证 (2)。

最后对任意固定 $\Psi_0$，左侧算子为收缩，右侧为关于 $x$ 的界不超过一的实乘法。沿初始稠密类在二次范数逼近即可。极化同理。

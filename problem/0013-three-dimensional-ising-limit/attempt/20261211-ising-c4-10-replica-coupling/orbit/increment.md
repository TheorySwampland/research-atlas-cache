# 一次平移差与带边能量的量纲

ising-10，Lacia。使用[无穷远磁源判据 (1)–(7)](green.md)、[动量入口 (1)–(8)](inlet.md)、[角宽估计 (2)–(5)](sector.md)及 t16y 的[无穷远磁源截断 (1)](../../20261211-scale-rigidity/sphere/green.md)和上述候选前提。本页不对谱密度求导，也不测首态。取同一条实际切线 $Y$ 上的一枚向量和一根轴，读两次平方范数之差。原始模型及全部格距量词同[主入口](../ATTEMPT.md)。

## 两个标量

记 $K_Y(1)=1$，$U=(A+C)^{-1}\Lambda_\infty$，$P$ 为任一轴的自伴水平动量，$p=|\mathbf P|$，$V=e^P U$。由[高频源 (3)](source.md)加低段，$V$ 的二次范数有共同上盖。对 $R\ge2$ 记
$$
 \begin{aligned}
    \mathcal N_Y(R)
       &= K_Y(1/\sqrt R)
           \big[\|e^P U\|^2-\|e^{(1-1/(2R))P}U\|^2\big],\\
    w(x)&=(1-e^{-x})x^{-3/2},&
    a_X(x)&=\min_{d\in I_*}2^{d+1}A_{d,X}(x),\\
    \mathcal L(X)&=\frac1{2\sqrt\pi}
                       \int_0^\infty\frac{w(x)}{a_X(x)}\,dx .
 \end{aligned}
$$
$A_{d,X}$ 和 $I_*$ 如实磁源判据。$\mathcal L$ 只读二点，是实际切线紧集上的正连续函数。确实 $a_X(x)\asymp J_X(x)=K_X(x^{-1/2})/\sqrt x$，$x\le1$ 时 $J_X(x)\ge c x^{\beta-1/2}$，$x\ge1$ 时 $J_X(x)\ge c x^{\alpha-1/2}$。两端均可积，固定紧段用磁谱连续性。

**尖锐方向。** 若 $Y_j$ 是任意实际切线，$R_j\to\infty$，$X_j=(Y_j)_{[1/\sqrt{R_j}]}\to X$，则
$$
 \boxed{\qquad
       \liminf_j\mathcal N_{Y_j}(R_j)\ge\mathcal L(X).
       \qquad}                                                      \tag{1}
$$
在 (1) 取等即迫使 $X$ 整场尺度固定。反过来若 $X$ 自身以维数 $d/2$ 伸缩，取 $Y_j=X$，有
$$
   \lim_{R\to\infty}\mathcal N_X(R)=
                 \mathcal L(X)=\frac{\pi}{2d\sin(\pi d/2)} .       \tag{2}
$$
因而存在一枚尺度固定切线，当且仅当存在一列 $R_j\to\infty$ 与任意实际 $Y_j$ 使 $\liminf_j[\mathcal N_{Y_j}(R_j)-\mathcal L(X_j)]\le0$。完整 C 则等价于每枚实际 $X$ 都满足
$$
             \liminf_{R\to\infty}\mathcal N_{X_{[\sqrt R]}}(R)
                                                    \le\mathcal L(X).
                                                                    \tag{3}
$$
由 (1)、(2) 和 07 [固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)即得。**尚缺 (3) 的上盖。**

## 从实际物理谱换到水平谱

采用高频源稿的非增密度 $m_Y$。有一致的绝对误差
$$
 \boxed{\qquad
       \mathcal N_Y(R)
          =\frac{J_Y(R)}{2\sqrt\pi}
                 \int_{3/R}^\infty w(x)m_Y(Rx)\,dx+o(1).
       \qquad}                                                      \tag{4}
$$
写 $d\nu=d\nu_U(E,p)$ 为 $U$ 的能量、水平动量模的联合谱，不除以范数。左边方括号等于
$$
           \int [I_0(2p)-I_0((2-1/R)p)]\,d\nu .
$$
低段 $p\le3$ 即使乘 $K_Y(1/\sqrt R)$ 也只有 $O(R^{\beta-1})$。在 $p\ge3$ 有
$$
      I_0(2p)-I_0((2-1/R)p)
               =\frac{e^{2p}}{2\sqrt{\pi p}}(1-e^{-p/R})(1+O(1/p)).
$$
这是在 $[2p-p/R,2p]$ 积 $I_0'(z)= e^z(2\pi z)^{-1/2}(1+O(1/z))$，后式由角积分在零附近的二次展开及 Gaussian 尾给出。把 $z^{-1/2}$ 换为 $(2p)^{-1/2}$ 时另付的相对量至多 $C/p$ 乘截断指数分布的一阶矩，后者至多一。没有把两个大数的相对误差直接相减。

在这个积分中把 $d\nu$ 换成 $(E/p)d\nu$。取 $\eta\in(1/3,1/2)$ 小于 t16y 磁源截断的 $\zeta$。一档 $L\le p\le 2L$ 上，该稿 (1) 给
$$
   \int_{L\le p\le 2L} e^{2p}(E-p)d\nu\le C L^{1-\eta}.
$$
于是乘上 $K_Y(1/\sqrt R)$ 后总误差上界为
$$
      C R^\beta \sum_{L=2^j\ge2}
             L^{-1/2-\eta}\min(1,L/R)
                    \le C' R^{\beta-1/2-\eta}=o(1).
$$
在能量谱中使用 $W(p)^2=e^{-2p}p^{-1}(1+O(1/p))$，两处 $O(1/p)$ 由 $m_Y\le C$ 合计付
$C R^\beta\int_3^\infty p^{-5/2}\min(1,p/R)dp=O(R^{\beta-1})$。代 $p=Rx$ 即得 (4)。

## 临界小端

为使用动量入口，需稍微放宽其中 (1) 的历史。只取 (1) 左侧下极限有限且达到下极限的子列。按 (4) 及 $w(x)\asymp x^{-1/2}$ 于 $0<x\le1$，
$$
       J_Y(R)\int_{3/R}^1 x^{-1/2}m_Y(Rx)\,dx\le C .
                                                                    \tag{5}
$$
这次逐点只能推出动量入口稿 (2) 取 $\tau=1/2$，即 $J_Y(R)m_Y(Rx)\le C\max(1,x^{-1/2})$。用 (5) 本身支付该稿 (3) 前的能量矩即可，不能把这个临界逐点式再积分到零。低段、$x\ge1$ 段和推进后的弱方程均不变。

还需在该稿 (7) 后使双曲线误差可积。分别取磁槽和源槽的两枚嵌套截断，支在 $\sigma P$ 的正紧段，$\sigma u=s$。位置型的配对有
$$
             |C(\ell\psi_{\sigma,u},\widetilde\ell Z_\sigma)|
                            \le C u^{1/4}.
                                                                    \tag{6}
$$
确实，按两种角宽稿 (3)–(5)，磁槽乘 $e^{-c\varphi^2/\sigma}$ 权后的 Fourier 梯度的一阶导数平方积分至多 $C u^{3/2}g_Y(\sqrt s)^2$。另一槽要用**局部**的反向权。去掉截断微分时，高频源径向虚移给角方向的三列表示；在 $p\ge c'/\sigma$ 以三列 Gram 将反向权换成无权。无权量要留在 $p\ge c'/\sigma$，可用一枚在该段取一、在 $p\le c'/(2\sigma)$ 取零的径向截断。动量入口 (7) 的证明对这个高通截断仍给 $C\sqrt\sigma\,m_Y(c''/\sigma)$，因为只需低端离零、上端由 $e^{-2\sigma p}$ 给出。截断微分那一项用同样的角平均，代价为 $C\sigma^2 A$ 在这段上的值。故第二槽加反向权后的平方积分开根再乘 $g_Y(\sqrt s)$ 至多 $C u^{-1/2}$。两项相乘得 (6)。这里 $c$ 可依赖两枚截断，取值充分小。

其余低段误差和源项仍为任意幂。于是动量入口稿 (6) 中的 $\rho$ 正幂可取 $1/4$，有效参数仍是二，磁零点仍为 $1/(2\sqrt{2\pi})$。这证明 (5) 已足以给[实磁源 (4)–(5)](green.md)及其取等结论。

## 取下极限

由 (4)、(5)，对每个固定 $x>0$，
$$
       \liminf J_Y(R)m_Y(Rx)\ge 2\pi\|V_{\rm int}(x)\|^2
                                               \ge 1/a_X(x).
$$
$V_{\rm int}$ 是动量入口的内部热向量，和本页的真面 $V$ 不同。Fatou 得 (1)，若等号成立，则固定提取的弱极限在几乎处处的 $x$ 使末个比较取等，由实磁源稿 (5) 后即得整场尺度律。

固定切线上由实磁源稿 (7)，
$$
      J_Y(R)m_Y(Rx)\longrightarrow
                  \frac{\sqrt\pi\,\Gamma(d/2)}2 x^{-(d-1)/2}.
$$
固定正起点以后的共同幂上盖可支配收敛。这个极限与 $1/a_X(x)$ 相同，因为取真实 $d$ 即给上盖，前面的下盖给反向。代入 (4)，用
$\int_0^\infty(1-e^{-x})x^{-1-d/2}dx=\Gamma(1-d/2)/(d/2)$ 即得 (2)。

## 同一量的实空间写法

另有普通面内平移 $\tau_z$ 的表示
$$
       \mathcal N_Y(R)=
       \frac{K_Y(1/\sqrt R)}2
         \int_{\mathbb R^2}
             \|\tau_z V-V\|^2
               \frac{R^2\,d^2 z}{2\pi(1+R^2|z|^2)^{3/2}}+o(1).
                                                                    \tag{7}
$$
确实二维 Poisson 核的 Fourier 乘子为 $e^{-p/R}$，右侧的角平均为 $(1-e^{-p/R})I_0(2p)$。这与 (4) 前的角差有相同主项，误差仍为 $O(R^{\beta-1})$。也可保留 $U$ 本身，不作复移，改以非负级数
$$
     \mathcal N_Y(R)=K_Y(1/\sqrt R)
          \sum_{n\ge1}\frac{4^n-(2-1/R)^{2n}}{(2n)!}
                                     \|P^n U\|^2 .                 \tag{8}
$$
两式都只在已证的带宽内或闭端点操作。级数由角反射消去奇项后单调收敛。

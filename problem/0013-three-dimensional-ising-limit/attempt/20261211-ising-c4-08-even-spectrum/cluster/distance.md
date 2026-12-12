# 双簇到两个指定位置的距离

本端 ising-c2-08，Lacia。取[外部滤波](../charge/filter.md)、[抛物线域](../ward/domain.md)、[二次增长剖面](../ward/profile.md)及其候选输入。先在任一条实际切线上工作，只要求翻号偶的非真空输出满足 $Q=b(Y^2+\Lambda^2)$，$\Lambda^2=\mu(x^2)$ 及剖面的模作用。单簇可以是翻号奇。此处给出随横向分离 $R$ 一致的距离尾。后续在[二位置检验](tube.md)中使用。

## 距离

用 $Y=i\partial_k,\ G=bY$。在 $b>0$ 上按 $(b,Y)$ 将外变量分解。内部位置 $x$ 按 $\mu$ 的联合谱读取。其条件概率 $p$ 均值零，二阶矩为 $\lambda^2$，$\lambda$ 为真长度。定义
$$
  d_R(y)=\min(|y|,|y-R|),\qquad
  L_R^2=\int d_R(Y+x)^2\,\mu(dx),\qquad Q_R^{\rm pair}=b L_R^2 .
$$
$L_R$ 是实际光向动量的概率分布到支在 $\{0,R\}$ 的概率全体的最小二次 Wasserstein 距离。这里的优化包括权重。$L_R$ 与 $b,Y,\Lambda$ 强对易。它和[07 的传播距离](../../20261211-ising-c4-07-radial-comparison/wave/propagation.md)在固定端点上相同。下文 $Q_R^{\rm pair}$ 与[同楔乘积](../charge/product.md)中的整条平移抛物线 $Q_R$ 不同。

固定 $\gamma>3/2$。在[外部滤波 (8)](../charge/filter.md)的正压力构造中，可以要求实际两簇乘积 $x_R=X_1\tau_R(X_2)\Omega$ 对任意固定的光滑紧支滤波 $h_R=h(b,G/R)$，满足
$$
 \boxed{\quad
     \|\mathbf1_{\{L_R>(\log R)^\gamma\}}(1+L_R)^l h_R H^j x_R\|
            =O_{h,l,j,N}(R^{-N})
       \quad (j,l,N\ \text{任意非负整数}),\qquad H=\mathsf M^2 .
       \quad}                                                       \tag{1}
$$
$h$ 的 $b$ 支撑紧含于正轴。也可用同一正紧带上任意一致有界的可测外部窗，包括随 $R$ 变化的锐窗。常数可依赖两组固定的局域测试。若只需 $R^\epsilon$ 宽度，取通常的光滑测试和推进 Gaussian 即可，见末节。

## 推进平滑与区间端点

取 $s>1,\ 0<\eta<1/2$ 使 $s+1/\eta<2\gamma$。第一、二簇都先作紧支光滑 Poincaré 卷积，另用一个紧支 Gevrey $s$ 阶推进窗。可在足够小的推进区间内作这种逼近。下面的小窗可由 $\exp(-t^{-1/(s-1)})\mathbf1_{t>0}$ 在有限区间的两端构造。对 $t>0$ 取半径 $c_s t$ 的复盘，盘内实指数至多 $-c'_s t^{-1/(s-1)}$，用 Cauchy 导数式再优化 $t$ 即得 $C^{n+1}n!^s$ 的上盖。平移、乘法和缩放保持此阶。

第二簇在此之后再以如下解析窗作推进卷积，
$$
             k_\alpha(t)=c_\alpha \exp(-\alpha\cosh(\eta t)),
                \quad \alpha>0,\quad\int k_\alpha=1 .
$$
在 $|\Im t|\le\pi+\epsilon_0$ 的一条带中，该窗及固定阶导数受 $C\exp(-c e^{\eta|\Re t|})$ 控制，取 $\eta(\pi+\epsilon_0)<\pi/2$。因此[有界对楔代表](rate.md#两簇的测试)所需的模半圈平移、在推进参数上乘固定指数与多项式、固定阶平移微分后的图积分全部仍然成立。具体实现时模解析元在此闭带上由移动卷积核给出，Tomita 公式和 $a$ 的逐阶导数只取带内值。[压力乘积与加法 (1)、(7)–(8)](../charge/product.md)只用这些性质及允许将推进积分截回紧段的可积尾。因此可用该窗替代 Gaussian，外部滤波证明同样成立。$\alpha\to\infty$ 是近似单位，测试可在[压力图](../charge/flux.md#压力的图延拓)和所需的有限平移图内任意逼近。这里先固定所有宽度和测试，再送 $R\to\infty$。

在对 $k_\alpha(t)$ 积分**之前**，将第二簇先推进 $t$ 再横移 $R$。任一固定平移多项式作用后的乘积波，均可分成固定有限份来自 Hermitian 局域测试的真空波 $\xi_{R,t}$ 及其复数倍。两簇在同一楔中，以下取右楔。实虚分解可用算子及其伴随，即使两个支撑暂不类空也成立。由 $\tau_R$ 与推进对易，另一次共同推进的微分只作用于各自的紧支 Gevrey 窗。固定平移微分换过推进只多固定指数。故
$$
      \|B^n\xi_{R,t}\|\le C e^{C|t|} C_1^n n!^s\qquad(n\ge0),       \tag{2}
$$
其中 $B$ 为楔推进，所有常数与 $R,t$ 无关。

两簇落在同一剖面楔内，
$$
       \xi_{R,t}\in K(W_{\alpha_t d_R^2}),\qquad
                      \alpha_t=c\min(1,e^t)                         \tag{3}
$$
对某个固定 $c>0$。第一簇的紧支撑含于 $W_{c y^2}$，第二簇原支撑同样可取该 $c$。第二簇经搬运后在 $W_{c e^t(y-R)^2}$，因为 $e^{itB}Qe^{-itB}=e^t Q$。$d_R^2$ 不超过两条抛物线中的任一条，因此两个较小楔均含于 (3) 所用楔。由[剖面公式 (1)](../ward/profile.md)，$K(W_{\alpha_t d_R^2})=e^{i\alpha_t Q_R^{\rm pair}}K(W)$。真实荷只在乘积的偶扇区上用位置表示。

## 仿射群的定量估计

给出 (2)–(3) 推出的统一形式。若 $P\ge0$、$e^{itB}P e^{-itB}=e^t P$，$\xi=e^{i\alpha P}f$，$f\in K(W)$，且 $\|B^n\xi\|\le D C_1^n n!^s$，则
$$
           \|\mathbf1_{\{\alpha P>T\}}\xi\|
                        \le C D\, e^{-c T^{1/s}}\qquad(T\ge1).      \tag{4}
$$
这里只需 $s>1$。可略去 $P=0$ 部分，它与 $B$ 强对易。用 $\log(\alpha P)$ 的 Weyl 表示，$P=\alpha^{-1}e^x,\ B=-i\partial_x$，允许任意重数。于是 $f=e^{-ie^x}\xi$，Tomita 给 $\|e^{-\pi B}f\|\le D$。由 $\|\mathbf1_{B>T}\xi\|\le T^{-n}\|B^n\xi\|$ 取 $n$ 为小常数乘 $T^{1/s}$ 的整数部，得 $B$ 的相应上尾。

取非负 Gevrey $s$ 阶紧窗 $\chi$，支在 $[-1,2]$，于 $[0,1]$ 上至少为一。置 $v=x-\log T$，则
$$
 \|\mathbf1_{\{0\le v\le1\}}\xi\|^2
            \le\langle f,\chi(v)e^{-iT e^v}\xi\rangle .
$$
将第一槽限在 $B\ge-c_0T$，第二槽限在 $B\le c_0T$，其余部分由上述两端尾界支付。要求 $2c_0<e^{-1}/2$。中间的 Fourier 卷积核只在 $\omega\ge-2c_0T$ 处使用，那里有
$$
   \left|\int\chi(v)e^{-i(T e^v+\omega v)}dv\right|
                        \le C e^{-c(T+|\omega|)^{1/s}} .             \tag{5}
$$
确实相位导数除以 $T+|\omega|$ 后在固定小复邻域仍远离零，其倒数 $b(v)$ 各阶导数为 $C^{j+1}j!$ 上盖。反复分部用 $g\mapsto(bg)'$。其 $n$ 次迭代第 $j$ 阶导数的上盖可取 $D_1 D_2^n D_3^j(n+j)!^s$。由 Leibniz 公式，取 $D_3>2C$ 吸收分到 $b$ 上的导数，再以 $D_2$ 吸收固定倍 $D_3$ 即可。故 (5) 用 $n$ 阶分部后优化得到。对可用半轴取一次范数，Young 不等式给两个谱段间的算子范数至多 $C e^{-c'T^{1/s}}$。对 $T,eT,e^2T,\ldots$ 的区间求和并开方，即得 (4)。这一步不要求高阶图界中的未知常数对阶数有统一控制。

## 测量到两个位置的距离

将 (4) 用于 $P=Q_R^{\rm pair}$ 和 (2)–(3)。在外部 $b\ge b_0>0$ 的带上，$L_R>L$ 意味 $P\ge b_0 L^2$，所以对 $H^j x_R$ 再乘外窗所得的尾范数至多
$$
   C\int_{\mathbb R}\exp\left(
      -c e^{\eta |t|}+C_j|t|-c'\big(L^2e^{-|t|}\big)^{1/s}
                          \right)dt
        \le C' \exp\!\left(-c'' L^{\,2/(s+1/\eta)}\right).          \tag{6}
$$
当 (4) 的参数小于一时只需放大常数。末式由两负项各留一半作最小值估计，另一半支付平方可积波的参数积分。固定阶 $L_R$ 权用二幂求和即可。取 $L=(\log R)^\gamma$ 得 (1)。

若使用原来的推进 Gaussian，紧局域时直接对 $P$ 用[抛物线域 (3)](../ward/domain.md#紧局域向量的-q-域)的同一仿射群证明，给任意固定阶 $P^n$ 的上盖 $C_n e^{C_n|t|}$。Gaussian 积分后 $L_R$ 的全部固定阶矩一致有界，已足以把 (1) 中的阈值换为任意 $R^\epsilon$。这里两种证明均无须控制非零输出的最小质量。

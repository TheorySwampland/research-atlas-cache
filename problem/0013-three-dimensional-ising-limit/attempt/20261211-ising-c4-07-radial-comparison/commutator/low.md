# 近单点零质量列的全部静止自旋向高端逃逸

本端 ising-c4-07，Lacia。候选证明。采用[能量紧列](../massless/leak.md#能量有界序列中的实现)、[局部正规](../massless/local.md)、[空间平移不变态](../massless/ground.md)、[磁点](../massless/point.md)、[多重插入](../massless/word.md)、[应力夹取](bridge.md)与[角平均全光线公式 (2)](../massless/angle.md#使用的光线公式)。只使用角平均公式本身，不需要角频尾的阶数。取[无奇偶零壳排除](../massless/energy.md)以便使用正质量的[适配静止标架](frame.md)。单枚实际切线的内部表示写 $\Lambda=\sqrt\kappa$，$M$ 为质量，$S$ 是静止轴的整数自旋；$M,S$ 强对易，未假设它们与 $\Lambda$ 交换。

## 命题

设 $X_j$ 为任意实际切线列，$c_j$ 为内部单位向量，满足对每个 $\epsilon>0$
$$
           \|\mathbf1_{M_j>\epsilon}c_j\|
                  +\|\mathbf1_{\Lambda_j>\epsilon}c_j\|\to0 .
                                                                   \tag{1}
$$
则对每个固定 $R<\infty$，
$$
       \boxed{\quad
                  \|\mathbf1_{\{|M_j S_j|\le R\}}c_j\|\to0 .
           \quad}                                                  \tag{2}
$$
这里允许任意翻号和重数。不同于[单原子排除](exclude.md)，本页既不需要楔场的一致有界代表，也不要求 $c_j$ 精确在任一零长度空间上。严格地说 (2) 尚未排除超出所有 $R$ 的部分。

## 一条固定轴上的降能

取任意趋于目标切线的子列及自由超滤。记 $\mathcal L$ 为上述能量紧序列空间，$b=P\cdot n,\ a=P\cdot d$，$n=(1,1,0)/\sqrt2,d=(1,-1,0)/\sqrt2$，$k$ 为横动量。$Y=i\partial_k$。在各纤维非真空的光向表示上，定义等距
$$
         j:\mathfrak h\to\mathcal L,\qquad
        j z=[\,z(b,k)c_i\,],\qquad \mathfrak h=L^2(db\,dk/b),
                    \qquad\mathcal R=j\mathfrak h .
$$
方括号内用 $i$ 表列指标。由 (1) 固定紧支外波的质量尾趋零，可直接截至 $M_i\le1$ 而不改等价类，故确在能量紧空间。先取紧支外波再稠密延拓。$\mathcal R$ 约化平移，$a$ 在其中为 $k^2/(2b)$，特别真实质量为零。对固定光滑紧支实 $g$，[能量紧列上的光线荷](../massless/leak.md#能量有界序列中的实现)满足
$$
                      H_g j z=j(b g(Y) z)                          \tag{3}
$$
于 $b$ 紧带。事实上内部概率 $\rho$ 有质心零且二阶矩 $\Lambda^2$，故其剖面平均与 $g(Y)$ 之差模至多 $\min(2\|g\|_\infty,\|g'\|_\infty\Lambda)$。由 (1) 得 (3)，也适用于所有 Schwartz 窗。特别本页未扣除任何旁观动量。

对任意能量有界的 $\xi\in\mathcal R,\eta\in\mathcal L$，有
$$
      \boxed{\quad
       b_\eta\le r,\quad b_\xi\ge r+\gamma,\quad\gamma>0
            \quad\Longrightarrow\quad \langle\eta,T(F)\xi\rangle=0
                      \quad(F\text{ 为 Schwartz 窗}).\quad}          \tag{4}
$$
下标读为谱支撑。为说明由上述候选前件到 (4) 的细节，先证磁点。对 $b_\eta$ 另有正下界时，直接采用[磁点稿 (3)–(5)](../massless/point.md#两端都落在窄窗)的两窄窗论证，取 $B=b$。实际时间或空间位置先由平移归到零点。$e^{it(b-H_g)}$ 对 $g(0)=1$ 保持点型，$b$ 紧带上 $H_g$ 保持法向半阶图，(3) 提供输入侧的单点模型。对 $\eta$ 只需 $H_i\le b$ 和固定能量带上 $\|H_i\eta\|=O(h^{1/2})$、$\|\sqrt a H_i\eta\|=O(h^{-1/2})$，其中 $H_i$ 为宽 $h$ 的光线窗。两式用原网的有限横频及二重对易子上盖，不要求普通角子空间或任何约化角条件。两端点型配对为 $O(h^{1-\beta})$，送 $h\downarrow0$。再去输出的正下界，只余 $b_\eta=0$。

最后一份按[空间直线不变量](../massless/ground.md)处理。$b=0$ 时前向谱迫使横动量为零，所以 $\eta$ 属于全局真空中心支撑。按[外部稿的真空重数](../massless/exterior.md#真空重数)及[中心支撑](../massless/singular.md#中心支撑)，该支撑上的局域代数为真空表示的重数放大，总平移为 $U_*\otimes V$。第二因子的谱仍在前向锥，因为在 $\Omega_*\otimes\mathcal K$ 上限制即可。两份前向动量之和在零壳时，由目标的[完整零壳排除](../massless/energy.md)，第一份只能是真空。特别 $\xi$ 投到此中心支撑后，若非零，只能在 $\Omega_*\otimes\mathcal K$，其 $b$ 方向能量全在第二因子。任意有界局域算子都不能将它送至严格更低的 $b$ 带。由[磁点稿的能带夹取](../massless/point.md#点型与超积)，时空磁场可以在两有界能带之间以有界局域截断及 Schwartz 尾逼近，故同样如此。点值在紧转移带上由一枚 Schwartz 磁窗读出，所以 $b_\eta=0$ 的部分亦为零。这里不要求真空中心支撑约化 $H_g$。

于是磁点的降能消去对全部输出成立。按[多重稿 (1)–(2)](../massless/word.md)的首尾移位论证，取一条固定轴，$B=b$，输入在对平移约化的 $\mathcal R$，输出可在整份 $\mathcal L$。该证明的两个半轴谱支撑、严格法向次序和去次序原样成立，不涉及其它角变量。传至全部磁乘积，再用[夹取 (1)](bridge.md)得 (4)。

## 旋转的窄角平均

在内部有界序列的 Hilbert 超积中，记 $c=[c_i]$，$P$ 为到各共同有界 $|M_i S_i|$ 谱带的闭张成的投影，$c_{\rm r}=Pc$。它由固定门槛的超积投影单调强极限给出，故 $c_{\rm r}$ 同样集中在质量零。$z c_{\rm r}$ 表相应外波的等价类。令 $U_i(\theta)$ 为空间旋转，$w\in C_c^\infty((1,2))$ 非负、积分一，$w_\delta(\theta)=\delta^{-1}w(\theta/\delta)$。则对任一外波 $z$ 光滑紧支于 $b>0$，
$$
 \boxed{\begin{aligned}
  \lim_{\delta\downarrow0}
    \left[\int w_\delta(\theta)U_i(-\theta) z c_i\,d\theta\right]
                             &=z c_{\rm r},\\
  \lim_{\delta\downarrow0}\lim_{\mathcal U}
      \sup_{|\theta|\le2\delta}
       \|U_i(-\theta) z c_{{\rm r},i}-z c_{{\rm r},i}\| &=0 .
 \end{aligned}}                                                     \tag{5}
$$
这里选 $c_{\rm r}$ 的代表时可取质量在 $[0,1]$ 内。负角的一侧平均也成立。

具体地，在输出外变量 $p=(b,k)$ 上，旋转后的波为在反向旋转动量处读 $z$，并在自旋 $j$ 部分乘 $e^{ij\gamma(\theta,p,M)}$。在 $0<M\le1$ 及小角上，支撑留在共同紧带且 $b$ 离零。按[标架稿 (1)](frame.md)的静止轴公式，
$$
     2(1-\cos\gamma)
           =2M^2\frac{n\cdot R_\theta n}{b b'},\qquad
       n\cdot R_\theta n=(1-\cos\theta)/2 ,
$$
$b'$ 为逆换元处的 $b$。因此连续选 $\gamma(0)=0$ 后
$$
    |\gamma|\le C M|\theta|,\qquad
    |\partial_\theta\gamma|\ge c M,\qquad
    |\partial_\theta^2\gamma|\le C M .
$$
这是对小角取带符号的反正弦得到的，符号不影响估计。$b'$ 的任意两个固定阶导数均一致有界。对 $|Mj|\le R$ 部分得到 $O_z((1+R)\delta)$ 的连续模。对 $|Mj|>R$ 部分，固定 $\delta$ 按 $\theta$ 分部一次，积分后输出的模至多 $C_{z,\delta}/R$ 乘该自旋分量的模，输出外支撑统一紧。先固定 $\delta$ 再送 $R\to\infty$ 即消去 $(1-P)c$ 的整个平均。对 $Pc$ 用先固定 $R$ 再缩角及尾部普通范数控制，得 (5)。这一步是在原列中先作平滑积分，未假设强连续的空间旋转作用于整个超积。

## 小角转移的矛盾

选取 $\widehat g$ 平滑紧支在 $q>0$ 或 $q<0$ 的一枚紧带内，取法向平移窗 $h$ 的 Fourier 变换为紧支光滑，在所用两份实时间能带全部法向动量差附近为一。按[全光线 (2)](../massless/angle.md#使用的光线公式)，
$$
           \int w_\delta(\theta) U_i(\theta) H_{g,i}
                               U_i(-\theta)\,d\theta
$$
在两带间恰是单枚 Schwartz 应力 $T_i(F_\delta)$ 的夹取。事实上可在积分内先沿旋转后的法向轴以 $h$ 磨光，夹取不变。所有转移形如
$$
               r=\lambda n_\theta+q e_\theta ,
$$
$\lambda$ 固定有界。于是 $r\cdot n=\lambda(1-\cos\theta)/2+q\sin\theta/\sqrt2$，若 Fourier 约定使 $q$ 反号则同改之。选择 $w_\delta$ 在正角或负角的一侧，使得对固定小 $\delta>0$，转移满足 $r\cdot n\le-c_g\delta$。由 (4)，夹取对输入 $z c$、任意有界能带输出均为零。严格地，按宽度小于 $c_g\delta/3$ 的有限多个 $b$ 带切分输入，使用应力的紧转移支撑，再逐个用 (4)。

取输出 $z' c_{\rm r}$，外波同样光滑紧支。在角积分中将左侧旋转的测试向量换回原测试，由 (5) 第二行及 $H_g$ 在能带输入上的一致界，先取超滤再缩角误差趋零。剩余角积分直接对输入作平均。用 (5) 第一行和同一能带上界得到
$$
                  \langle z' c_{\rm r},H_g z c_{\rm r}\rangle=0 .   \tag{6}
$$
两外波均可先截成共同物理能带而不改等价类。这里没有让 $F_\delta$ 的 Schwartz 半范数在缩角时保持一致，(4) 总在每个固定角窗先用。

对 $c_{{\rm r},i}$ 读内部测度 $\mu_i$ 得有限正测度，取超滤的模糊极限 $\nu$。由 (6) 对 $z,z'$ 的任意性，
$$
                     \int g(Y+x)d\nu(x)=0\qquad(Y\in\mathbb R).
$$
先在 $k$ 空间以紧支光滑外波测试，再由有界性延拓至任意外波，可得几乎处处零；卷积连续即逐点零。$\widehat g$ 可取任意离零的单侧紧支，故 $\widehat\nu$ 在非零处消失。有限性给连续性，得 $\nu=0$。但对任意非负光滑紧支窗 $0\le f\le1$ 在零附近为一，(1) 给 $\mu_i(f)c_i-c_i\to0$。于是
$$
       \|c_{\rm r}\|^4=|\langle c_{\rm r},c\rangle|^2
               \le \lim_{\mathcal U}\langle c_{{\rm r},i},
                               \mu_i(f)c_{{\rm r},i}\rangle=0 .
$$
故 $Pc=0$。若 (2) 对某个固定 $R$ 失败，取该带范数有正下界的子列再取目标与超滤，即得矛盾。

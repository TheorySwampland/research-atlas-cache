# 有号实源的单轴压强对频率平方联合凸

ising-04，Lacia。本页针对三维最近邻、单位耦合、精确临界、零场、无限体积自由态。$X$ 是任意实际切线，允许固定正常数。除紧性、Wick、欧氏对称与固定阶矩外，采用 [锐时间面分隔与半群](../../20261211-tangent-uniqueness/fk/sharp.md#时间转移) 的候选输入。只用强连续可逆保正 Markov 半群，不要求谱锥，不用热浴与平移速度的微观等价。与 [单轴超模序 (5)–(6)](../../20261211-c4-01-dilation-order/gauge/layer.md) 对照，以下对**任意符号**的时变面源保持一个方向，带有相应的体积因子。与 [双层稿 (1)](../gradient/slice.md) 对照，以下允许一般时间依赖并取速度平方。

## 结论

以 $\Lambda_X(f)=\log E e^{X(f)}$，$f$ 为三维实 Schwartz 窗。写空间为 $(x,t)\in\mathbb R^2\times\mathbb R$，可任选一根轴作 $t$。则
$$
 \boxed{\qquad
      B_X(s,f)=\sqrt s\,\Lambda_X\big(f(x,\sqrt s\,t)\big)
         \quad\text{对 }(s,f)\in(0,\infty)\times\mathcal S_{\mathbb R}
                     \text{ 联合凸，且关于 }s\text{ 非增}.
       \qquad}                                                      \tag{1}
$$
每次更改一根轴便可应用 (1)，其余两轴只需保持一致。两侧用相同的确定场单位。还可把沿时间积分的源换成任意有界、关于时间分片常值的面函数。该版本只需有平稳可逆 Markov 半群和时间积分的矩配对规则。

## 有限状态连续时间链

设 $K$ 是有限状态不可约连续时间 Markov 链的生成元，$K_{ij}\ge0$ 于 $i\ne j$，每行和为零。初值为可逆概率 $\pi$。记 $V(t,i)$ 为 $[a,b]$ 中的有界分片连续实势，$\alpha=\sqrt s>0$。在正概率单纯形的分片 $C^1$ 连续路径 $\rho:[a,b]\to\mathbb R^m$ 上有
$$
 \begin{aligned}
    &\alpha\log E_\pi\exp\left(\int_{a/\alpha}^{b/\alpha}
                                  V(\alpha t,\xi_t)\,dt\right)\\
    &=\sup_\rho\left\{
           \int_a^b
             \left[\sum_i V(u,i)\rho_i(u)-I(\rho(u))
                                   -J(\rho(u),\alpha\dot\rho(u))\right]du
          -\frac{\alpha}{2}\big(H(\rho(a)\mid\pi)+H(\rho(b)\mid\pi)\big)
                 \right\}.                                         \tag{2}
 \end{aligned}
$$
这里 $H$ 为自然对数相对熵，取无向正边 $i<j$ 求和，
$$
 \begin{aligned}
        I(\rho)&=\sum_{i<j}\big(\sqrt{\rho_i K_{ij}}
                                     -\sqrt{\rho_j K_{ji}}\big)^2,\\
        \Psi_\rho(g)&=\sum_{i<j}2\sqrt{\rho_i\rho_j K_{ij}K_{ji}}
                                      [\cosh(g_i-g_j)-1],\\
        J(\rho,v)&=\sup_g \big\{\langle v,g\rangle-\Psi_\rho(g)\big\},
                                           \qquad \sum_i v_i=0 .
 \end{aligned}
$$

为证，先取 $\alpha=1$，定义
$$
        \mathcal H(\rho,d)
             =\sum_{i\ne j}\rho_i K_{ij}(e^{d_j-d_i}-1),\qquad
        L(\rho,v)=\sup_d[\langle v,d\rangle-\mathcal H(\rho,d)] .
$$
将每个 $d_i$ 写成 $g_i+\frac12\log(\rho_i/\pi_i)$，按反向边配对即得
$$
         L(\rho,\dot\rho)
               =\tfrac12\partial_u H(\rho\mid\pi)+I(\rho)+J(\rho,\dot\rho).
$$
设 $h$ 为正的后向解，$h'+Kh+Vh=0$、$h(b)=1$，$Vh$ 按坐标相乘。有限链逐段条件化得配分为 $\sum_i\pi_i h_i(a)$。在 $L$ 中取 $d=\log h$，由
$$
        \partial_u\langle\rho,\log h\rangle
          =\langle\dot\rho,\log h\rangle
                      -\mathcal H(\rho,\log h)-\langle \rho,V\rangle
$$
和初值熵变分上盖，得 (2) 右侧至多为左侧。取 $\rho_i(a)$ 正比于 $\pi_i h_i(a)$，再按速率 $K_{ij}h_j/h_i$ 解前向概率方程，始终严格正。此时 $\dot\rho=\nabla_d\mathcal H(\rho,\log h)$，恰在 $L$ 中取等，初值也取等。一般 $\alpha$ 以 $u=\alpha t$ 换元，乘回 $\alpha$，即得 (2)。

## 速度平方的方向

固定 $\rho,v$。$J(\rho,\alpha v)$ 对 $\alpha\ge0$ 非减，由偶凸性。下证
$$
       \alpha\,\frac{d^2}{d\alpha^2}J(\rho,\alpha v)
                         \le\frac{d}{d\alpha}J(\rho,\alpha v)
                                          \qquad(\alpha>0).         \tag{3}
$$
在总和为零的 $g$ 空间中 $\Psi_\rho$ 严格凸且超线性增长，故唯一的最优 $g$ 存在，$\alpha v=\nabla\Psi_\rho(g)$。写 $z_e=g_i-g_j$，$D_e g=z_e$，$c_e=2\sqrt{\rho_i\rho_j K_{ij}K_{ji}}$，令
$$
             M=\nabla^2\Psi_\rho(g)
                          =\sum_e c_e\cosh(z_e)D_e^* D_e .
$$
$M$ 在该空间正定。一次导数为 $\langle v,g\rangle$，二次导数为 $\langle v,M^{-1}v\rangle$。对任意 $w$，加权 Cauchy 给
$$
   |\alpha\langle v,w\rangle|^2
       =\left|\sum_e c_e\sinh(z_e)D_e w\right|^2
       \le\langle w,M w\rangle
                      \sum_e c_e\,\frac{\sinh^2(z_e)}{\cosh(z_e)}
       \le\langle w,M w\rangle\,\alpha\langle v,g\rangle .
$$
最后用 $\sinh^2 z/\cosh z\le z\sinh z$。取 $w=M^{-1}v$ 即 (3)，也即 $J(\rho,\sqrt s v)$ 对 $s$ 凹。故对每一固定路径，(2) 右端括号关于 $s$ 凸且非增，关于 $V$ 仿射，二者相加联合凸。取上确界保留这个结论。有限链可约时，可先在生成元上加趋零的按 $\pi$ 整体重抽速率，再作极限。

## 到一般平稳可逆过程

$P_t$ 为 $L^2(\pi)$ 的强连续可逆 Markov 半群，$P_t=e^{-tD}$。把生成元先换成 $K_h=(P_h-I)/h$。它给一条以速率 $h^{-1}$ 按 $P_h$ 刷新的跳过程。取一列递增有限可测分割，条件投影 $\Pi_n$ 强趋于一，可限定在可数生成的面资料上。用 $\Pi_n P_h\Pi_n$ 在各分割上作转移，$V(t)$ 也换成 $\Pi_nV(t)$。所得链可逆，忽略零概率胞。

对固定 $h$，转移算子指数在 $n\to\infty$ 时强趋于 $e^{tK_h}$，由固定 $h$ 的一致有界性与指数级数即可。各势乘法算子亦强收敛，因为函数有共同上界并在二次范数中收敛。随后 $h\downarrow0$ 时 $e^{tK_h}\to P_t$ 强收敛，由谱定理。故各指定时间的势乘积矩沿两次极限收敛，由 Markov 配对。对有限时间积分的指数展开，一切项由有界势的普通指数级数控制。因而 (2) 所得的联合凸性和方向传到原过程，不要求无限状态上的路径极值公式已经成立。

## 回到磁面

先取法向时间分片的光滑横向磁窗。对所比较的两份势函数分别截幅到 $[-M,M]$，再用两份截幅势的凸组合。时间区间取两份支撑的共同包络；窗在空余段补零。每份随机积分在 $M\to\infty$ 时以二次范数收敛。其指数在任意固定实倍下的一致可积性，由对绝对值面读数用 Jensen 再用 Wick 的次高斯估计得到。磨光时间窗及一般紧支光滑窗由面读数的均方连续、同一上盖及 Riemann 和逼近。最后三维 Schwartz 窗在真实场的二次范数中用紧支窗逼近，由标准差控制的次高斯或直接用绝对窗 Wick 上盖传递。取有限个给定 $s$ 时所有伸缩都是有界换元，故可依次完成这些极限。

(1) 不把正实外场的比较改成符号确定的磁化率比较。特别是三轴分开的联合凸性没有直接给出三轴同时变动时的凸性。

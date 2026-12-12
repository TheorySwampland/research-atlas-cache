# 后验协方差的分数阶能量读出磁二点系数

本端 `ising-c4-06`，Lacia。固定一枚有尺度律的实际切线 $X$，$K(v)=|v|^{-2\Delta}=|v|^{p-3}$，$3/2<p=3-2\Delta<2$。$H$ 为相容、平移与正交不变、翻号偶、恰三次且有双向三次密度上界的外响应。沿用[后验鞅](../information/kernel.md)、[近点展开](../information/cusp.md)与[梯度复核 (5)](../audit/curvature.md)的全部候选输入。写 $h(v)=H(X(0)X(v))=c_H|v|^p$。本文给出 $c_H$ 等于后验协方差一项**有号**能量的公式。消去该能量仍待证。

## 位移的导数

报告为 $Y_t=W+\sqrt t X$，后验磁化为 $M_t(x)$，后验协方差为 $C_t(x,z)$。下列带 $H$ 的式子先在 $D_L=(-L,L)^3$ 观测，按 $x$ 在固定体积一的立方内积分，再令 $L\to\infty$。$z$ 积分先限在 $D_L$。省去 $x$ 的平均，记

$$
 \begin{aligned}
 D_t(v)&=H\big(M_t(x)M_t(x+v)\big),\qquad
 V_t(v)=H\big(C_t(x,x+v)\big)=h(v)-D_t(v),\\
 \Xi_t(v)&=H\int C_t(x,z) C_t(x+v,z)\,dz .
 \end{aligned}
$$

各核旋转不变，单一非负实数自变量代表半径。对所有 $t>0$，

$$
 \boxed{\qquad \Xi_t(v)=\partial_t D_t(v)=-\partial_t V_t(v),
       \qquad c_H=p\int_0^\infty \Xi_1(r)\,\frac{dr}{r^{p+1}} .\qquad} \tag{1}
$$

右端绝对可积。已知 $\Xi_t(0)=0$ 只给其中一个位置的值。

先说明极限。在有界位移集上，[后验核 (3)–(4)](../information/kernel.md)对两个因子分别成立，局部奇点由
$2|C(x,z)C(x+v,z)|\le K(x-z)^2+K(x+v-z)^2$
控制。比较 $L$ 和 $L'\in[L,2L]$ 时，中心部分用 (4)，外余部用 (3)。误差乘代表费用 $O_H(L^3)$ 后仍为任意负幂，关于紧正强度区间和有界位移集一致。对固定观测盒，按 $x,z$ 的局部 $L^2$ 平移连续性，$\Xi_t$ 的有限盒版本关于 $v$ 连续。取 $|v|=r$ 很大时，先用 $L=32r$，两因子之一的两点至少相隔 $r/2$，用 (3) 和另一因子的 $K$ 上盖。此后各倍宽的比较仍有同样的任意幂误差，因两中心一直深在盒内。故 $\Xi_t$ 在无穷远比任意幂快地衰减。

将[后验鞅 (5)](../information/kernel.md)的平方改为 $M_t(x)M_t(x+v)$。二次变差给 $\Xi_t(v)$ 的有限盒式，另外两项各含一个外代表条件差 $U(z)$。在内半盒用[报告 (4)](../information/input.md)，在其余部分用搭配的后验协方差的远距离界，仍一致趋零。可先在 $v$ 上用光滑紧支测试，格极限只需后验核在有界区的二次收敛，见[外插入复核](../audit/chain.md)。再用上述局部一致上盖与连续性。由此

$$
              D_b(v)-D_a(v)=\int_a^b\Xi_t(v)\,dt \quad(0<a<b).
$$

尺度换算给
$D_t(v)=t^{-1}D_1(t^{1/p}v)$、$V_t(v)=t^{-1}V_1(t^{1/p}v)$、$\Xi_t(v)=t^{-2}\Xi_1(t^{1/p}v)$，最后一个式子多出的尺度来自 $dz$ 积分。故 $\Xi_t(v)$ 关于 $t>0$ 连续，积分式可逐点微分。用 $D_1(0)=0$ 及 $D_1\in C^2$ 得

$$
 \Xi_1(r)=\frac r p D_1'(r)-D_1(r)
         =V_1(r)-\frac r p V_1'(r)=O(r^2)\qquad(r\downarrow0).
$$

乘 $p r^{-p-1}$ 后是 $(r^{-p}D_1(r))'$。在零处 $r^{-p}D_1(r)\to0$，在无穷远由 $V_1$ 快速衰减得 $r^{-p}D_1(r)\to c_H$，证得 (1)。

## 一个与质量参数无关的量

取 $\widehat f(k)=\int e^{-ik\cdot x}f(x)dx$、$dk_*=(2\pi)^{-3}dk$。定义

$$
 \widehat K(k)=k_p|k|^{-p},\quad
 k_p=\frac{2^p\pi^{3/2}\Gamma(p/2)}{\Gamma((3-p)/2)},\qquad
 I_p=\int(1-\cos v_1)|v|^{-3-p}\,dv .
$$

$k_p$ 可由 $|v|^{p-3}$ 的 Gamma 积分表示逐项变换高斯得到。对 $a\ge0$ 令
$\widehat F_a(k)=(a+|k|^p/k_p)^{-1}$，即 $F_0=K$。令 $S_{t,a}(x,z)=C_t(x,z)-F_a(x-z)$，定义

$$
 \begin{aligned}
 B_{t,a}(v)&=H\int |S_{t,a}(x+v,z)-S_{t,a}(x,z)|^2\,dz ,\\
 \mathcal E_{t,a}
   &=\frac{1}{2 I_p k_p}\int_{\mathbb R^3} B_{t,a}(v)\,
                      \frac{dv}{|v|^{3+p}}
       +a H\int S_{t,a}(x,z)^2\,dz .
 \end{aligned} \tag{2}
$$

$a=0$ 时整个末项省略。先对有限盒和固定 $v$ 作用 $H$，再取盒极限，最后才作位移积分。该次序下外积分绝对收敛，且

$$
       \boxed{\displaystyle
           \mathcal E_{t,a}=-\frac{4\pi}{t p I_p k_p}\,c_H
                       \qquad(t>0,\ a\ge0).} \tag{3}
$$

这给 $C_t-F_a$ 在算子 $K^{-1}+aI$ 下的分数阶能量以明确的有号意义。系数 $1/(2 I_p k_p)$ 来自实平移差平方的 Fourier 乘子 $2(1-\cos k\cdot v)$。未宣称可先在全空间样本上取能量再作用 $H$。

设 $Z_a=F_a*V_t$。$a>0$ 时 $F_a\in L^2$，用到 $2p>3$，而 $F_0=K$ 局部平方可积且远处有界。展开平方，确定性项消失，得到

$$
 \begin{aligned}
 B_{t,a}(v)
   &=2(\Xi_t(0)-\Xi_t(v))-4(Z_a(0)-Z_a(v)),\\
 H\int S_{t,a}(x,z)^2\,dz
   &=\Xi_t(0)-2 Z_a(0)\qquad(a>0).
 \end{aligned} \tag{4}
$$

交叉项可先把卷积核限制到固定有界区，用[近点稿 (2)](../information/cusp.md) 的分布式和局部 $K$ 上盖按二次逼近传递。远尾以 $|x-z|\asymp R$ 分带，在半宽 $O(R+|v|+1)$ 的盒先作后验核的远距估计，再逐级放大，费用由 $O_H(L^3)$ 及至多多项式增长的带内核范数支付。误差的任意次幂足以求和。故该展开也适用于不紧支的 $F_a$。

对任意有界偶函数 $Z$，在绝对收敛时写

$$
        \mathcal J Z=\frac1{I_p k_p}
                 \int\frac{Z(0)-Z(v)}{|v|^{3+p}}\,dv .
$$

下面证明

$$
                     \mathcal J Z_a +a Z_a(0)=V_t(0)=0. \tag{5}
$$

$a=0$ 时，$Z_0=K*V_t$ 在零附近为 $C^2$。将 $V_t$ 分成紧支近零部分和远部，近部有局部平方可积的二阶弱导数，因 $V_t=h-D_t$，$|\partial^2h(v)|\lesssim |v|^{p-2}$。导数落在该部分上后与局部平方可积的 $K$ 卷积，所得函数连续。远部直接微分 $K$。此外 $Z_0$ 全局有界，因 $V_t$ 有界且可积。故 $\mathcal J Z_0$ 绝对收敛。先把 $Z_0$ 用偶光滑紧支概率核 $\rho_\epsilon$ 磨光。由 $\widehat K$ 的公式及快速衰减的 $\widehat\rho_\epsilon$，可交换位移与 Fourier 积分，得到 $\mathcal J(Z_0*\rho_\epsilon)=(V_t*\rho_\epsilon)(0)$。用局部二阶界和全局有界性让 $\epsilon\downarrow0$。

$a>0$ 时，

$$
       \widehat Z_0-\widehat Z_a=a\,\widehat K\widehat F_a\widehat V_t.
$$

右端可积，乘 $|k|^p$ 后仍可积。零处用 $p<3$，无穷远对 $\widehat F_a,\widehat V_t$ 用 Cauchy。故对差作同一 Fourier 计算直接得 $\mathcal J(Z_0-Z_a)=a Z_a(0)$，其中 $\mathcal J$ 的绝对收敛用偶性配成余弦后由相同绝对积分给出。这证明 (5)。

在 (4) 中用 $\Xi_t(0)=0$ 和 (5)，所有 $Z_a$ 项消失。最后由尺度换算和 (1)，

$$
   \mathcal E_{t,a}=-\frac{4\pi}{I_p k_p}
       \int_0^\infty\Xi_t(r)r^{-p-1}dr
       =-\frac{4\pi}{t p I_p k_p}\,c_H .
$$


## 线性估计给相同的有号数

令 $f_a$ 的 Fourier 乘子为 $a\widehat F_a$，$a>0$。这是在精度 $a$ 用同二点的高斯先验时，对单位信号加方差 $1/a$ 白噪声的线性预测乘子。对真输入 $Y_t$ 记 $L_a=Y_t(f_a)/\sqrt t$。有

$$
 \boxed{\displaystyle
  H\big((M_t-L_a)(M_t-L_b)\big)
     =-\frac{4\pi c_H}{p I_p k_p}
       \begin{cases}
          \dfrac{\log b-\log a}{b-a},&a\ne b,\\[5pt]
          1/a,&a=b .
       \end{cases}} \tag{6}
$$

左边按下文的紧支逼近定义，省略对中心的平均。当 $a=b=t$，(6) 等于 (3)。尤其，若 $c_H\ne0$，在任意有限组相异 $a$ 的这些误差所张成的空间上，$H$ 的平方型都严格定号。此处结论不延伸到一般后验估计或一般函数。

具体地，在[线性估计 (2)](../information/linear.md) 中先取光滑紧支、质量一的实窗。用两个这样的窗及其算术平均极化，即得由 $\widehat f\mapsto 1-\widehat f$ 后在 $L^2(|k|^{-3-p}dk)$ 中配对、再乘 $-c_H/I_p$ 的公式。对 $f_a$ 可先在频域作实偶光滑截断，在 $|k|\le 1/n$ 置为常数一，$|k|\ge n$ 置为零，中间仅在临界半径的二倍带内光滑过渡。由 $|1-a\widehat F_a|\lesssim_a\min(1,|k|^p)$，所得差在上述带权空间趋零。每个固定截断对应 Schwartz 实窗，再在物理空间用光滑紧支截断并重调积分一。固定截断下该逼近在 Schwartz 拓扑中成立，故两 Fourier 变换之差在零处由一次小量控制，在无穷远可积地控制。于是能按所需范数用紧支窗逼近。此处只对误差乘积成组取极限，未把 $H$ 分别作用于无限支撑的两个发散项。

在该极限中，用 $u=|k|^p/k_p$，所需积分为

$$
  \int_{\mathbb R^3}\!
   \frac{(1-a\widehat F_a(k))(1-b\widehat F_b(k))}{|k|^{3+p}}\,dk
       =\frac{4\pi}{p k_p}\int_0^\infty\frac{du}{(u+a)(u+b)} .
$$

积分直接给 (6)。不同极点的函数 $1/(u+a)$ 线性独立，故 Gram 矩阵严格正定。

## 对符号法的限制

若 $\Xi_1$ 或 $V_1$ 是条件负定核或其相反数，则 $c_H=0$。确实对任何趋零于无穷远、零处值零的连续实偶核 $U$，若在零质量测试上条件负定，则对任意有限测试 $\sum_i b_i\delta_{x_i}$，取减去其远平移的零质量版本，让平移距趋无穷，得到原二次型非正。因对角为零，二点测试即迫使所有值为零。对 $\Xi_1$ 用 (1)，对 $V_1$ 用短距首项。该论证对相反数相同。

核 $h(v)$ 在零质量测试上的符号由 $c_H$ 确定，而后验时的上述两个核是**有号平均**。逐报告的 $C_t$、$C_t C_t^\top$ 半正定不保证相应符号能通过 $H$，(3) 和 (6) 也不提供这种传递。因此此文未排除 $c_H\ne0$，更未推出 Comparator C。

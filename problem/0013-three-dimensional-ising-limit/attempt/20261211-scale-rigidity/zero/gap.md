# 不同切线的一枚有号窗必有幂次分离的最近复零点

本页采用[奇阶指定](jet.md)和[稀疏阵列](array.md)的条件推导，另用[非负窗的首根][simple]。不假设尺度协变或二点同律。最近复零点指距复平面原点最近的零点，**不限定在一条直线上**。令
$$
    r_Z(f)=\inf\{|t|:t\in\mathbb C,\quad E e^{t Z(f)}=0\},
                        \qquad\inf\varnothing=+\infty.
$$
$f$ 是实 Schwartz 窗。定理中的测试均光滑紧支。

## 切线上的分离

取同一探针方差一的两枚不同实际切线 $X,Y$。存在固定实光滑紧支窗 $h$，$\int h=0$，一列 $R\to\infty$，沿此列的整数 $n\to\infty$，及 $\lambda,\eta>0$，使[阵列稿](array.md)中的
$$
           H_{R,n}(x)=\sum_{i=1}^{n^3}\rho(u_i)h(x-Ru_i)
$$
满足（必要时交换 $X,Y$）
$$
           r_X(H_{R,n})\asymp R^{-\lambda},\qquad
           r_Y(H_{R,n})\ge R^{-\lambda+\eta}.                      \tag{1}
$$
$\rho$ 可预先任取非负非零、紧支于开单位立方的光滑窗。$h$ 的任意预定有限阶光滑范数可要求小于任意给定正数。可要求 $h$ 立方对称。中心间隔 $R/n\ge R^{2/3}$，$n^3\le R$。两侧读的是同一张真实窗。其作用范围增长，因而 (1) 与任何固定窗上的紧性不冲突。

### 选择三种尺度

按 (1) 的滑动幂记 $\alpha,\beta$ 如[阵列稿](array.md)。先在 $R\to\infty$ 的整数列上选无穷子列，命名两场使 $g_X(R)\ge g_Y(R)$。再按[奇阶指定 (1)](jet.md)取一枚 $h$ 和固定奇数 $m\ge3$，让 $X$ 上磁荷的 Taylor 首项为 $t^m$，$Y$ 上从 $m+2$ 或更高阶开始。取固定
$$
 0<\delta<\min\{1-\beta,\gamma/3\},\qquad
 n=\left\lfloor (R^\delta/g_X(R))^{1/3}\right\rfloor,\quad
 N=n^3,\qquad \tau=(N g_X(R))^{-1/m}\sim R^{-\delta/m}.
$$
$\gamma$ 是阵列稿 (2) 中的幂。于是最终 $N\le R$，$L=R/n\ge R^{2/3}$，两侧的阵列误差 $E_0\lesssim R^{\delta-2\gamma/3}\to0$。

抽一条子列使 $X^{(R)}\Rightarrow X_*$，仍为实际轴距规范的切线。取 $t=\tau z$，$z$ 留在任意复紧集，则
$$
     N g_X(R) Q_X(t\rho(u_i)h)
                         = z^m\rho(u_i)^m+O_z(\tau^2)
$$
一致于各点。由[阵列式 (3)](array.md)有
$$
   \frac{E e^{\tau z X(H_{R,n})}}
        {\prod_i E e^{\tau z \rho(u_i) X(h)}}
             \longrightarrow E e^{z^m X_*(\rho^m)}                 \tag{2}
$$
复紧集上一致。右边在零为一，有一枚非零的有限复根，因为 $\rho^m$ 非负且非零。分母各因子在固定复紧集上最终无零。从小圆盘无零及任一围住一个孤立根的小圆上应用 Rouché 定理，左侧分子的最近零点在 $z$ 单位下夹在正的常数之间。事实上模收敛到右侧的最近根模。

取 $0<\eta<2\delta/(m(m+2))$。对 $Y$，整个 $|z|\le R^\eta$ 上有 $|t|=o(1)$，且
$$
 N g_Y(R)\max_i |Q_Y(t\rho(u_i)h)|
      \le C R^\delta(\tau R^\eta)^{m+2}
      =O(R^{-2\delta/m+(m+2)\eta})\longrightarrow0 .
$$
阵列定理第一项使左侧换成 $Y$ 后在该扩大的复圆盘上一致趋一，因而无零。取 $\lambda=\delta/m$，必要时略缩 $\eta$ 吸收常数，即得 (1)。

若 $Y$ 是 $X$ 的固定正倍数和固定倍率伸缩的合成，则两侧 $g$ 在无穷远处始终可比，可任取指定的一边作 $Y$。这时取 $N$ 用 $g_X$，另一侧只改常数。因而一条非伸缩协变的轨道在该倍率下的两种方向都会产生无界的复零点模之比。

## 原格上的等价判据

取固定方差一的 $X_s$，$s=1/a$ 允许所有正实数。对每个非零紧支实光滑窗 $f$ 令
$$
 \begin{aligned}
 r_s(f)&=\inf\{|t|:E e^{tX_s(f)}=0\},\\
 D(f)&=\frac{\limsup_{s\to\infty}r_s(f)}
                 {\liminf_{s\to\infty}r_s(f)} .
 \end{aligned}
$$
对任意固定非零 $f$，分母在正数和无穷之间。正下界由二阶半范数与 Wick。为说明有限性和传递，沿任意取得 $Z$ 的格距列，整函数在复紧集上一致收敛，故 $r_s(f)\to r_Z(f)$，允许 $+\infty$。每个这样的切线上，$Z(f)$ 非退化，由 t13s [联合密度稿的非退化性][density]，或用[谱下界][spectrum]。另有
$$
               |E e^{tZ(f)}|\le \exp(C_f(1+|t|^{4/3}))
$$
由[正源证明中的上盖 (5)][ray]（带号窗用绝对值包络）。若无零，零点自由的整函数可取整对数。实部上盖配合 Borel–Carathéodory 和 Cauchy 估计令二阶及更高导数全零，对称性则迫使常数，矛盾。故最近根存在且有限，紧性给 $1\le D(f)<\infty$。该有限性只用于把判据写成普通比值；(1) 本身不需要有号窗的一般非退化性。

于是以下三项等价。

1. Comparator C 成立。
2. 有常数 $C$，使每个非零零积分实光滑紧支窗均满足 $D(f)\le C$。
3. 对每一枚固定非零零积分、立方不变、光滑紧支实窗 $h$，及一枚预先固定的 $\rho$，有
   $$
     \limsup_{R\to\infty}\frac1{\log R}
       \log\sup_{\substack{1\le n^3\le R\\ H_{R,n}\ne0}} D(H_{R,n})
          =0 .                                                    \tag{3}
   $$
   其中 $\rho$ 如上。对充分大 $R$ 必有可选的 $n$，亦可把 $R$ 限于二幂。

C 成立时每个比值都等于一。反之若 C 失败，按[方差规范与全律的换算][summary]有两枚这样的 $X,Y$。固定 (1) 的每一枚阵列后，先分别沿两列格距取极限，所以 $D(H_{R,n})\gtrsim R^\eta$，与 (3) 矛盾。整个推导可从 $R=2^j$ 开始。不需要把 $R$ 与 $s$ 同时送极限。

目前**待证**的是 (3) 或其它能控制有号窗复零点的全尾估计。非负窗的 Lee–Yang 定理没有直接提供这类有号窗的控制。尤其在 (2) 的极限中有 $z^m$，最近的一圈零点通常含离开虚轴的点。

[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[density]: ../../20261211-tangent-uniqueness/field/density.md
[spectrum]: ../../20261211-tangent-uniqueness/rigidity/spectrum.md
[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[summary]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md

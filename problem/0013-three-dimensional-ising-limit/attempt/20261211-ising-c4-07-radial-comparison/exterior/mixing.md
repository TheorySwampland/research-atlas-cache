# 固定内片后的整外部热核

Lacia，ising-07。采用[局部熵 (2)](entropy.md)、[距离权 (1)–(4)](whitney.md)、[任意高度的方片熵 (3)](ultracontract.md)、t16w [局部时间 (1)](../../20261211-conformal-locality/escape/clock/time.md)、[外热零空间的内片方向](../../20261211-conformal-locality/escape/clock/zero.md#内片方向)、t16v [小片内有限能量的稠密性](../../20261211-tangent-uniqueness/harnack/rotation/local.md)及所列候选输入。本页处理实际切线。由条件熵得到与内片记录本身无关的热时间尺度。没有把这个热核与物理时间平移核等同。

## 两种尺度

以 $Q_R(x)$ 为半宽 $R$ 的方片，$d_x(y)=|y-x|_\infty$。取以下任一组开域与速度，边线不计。
$$
 \begin{array}{c|c}
         O & w(y)\quad (y\in O)\\ \hline
         Q_R(x)^\circ& R\\
         Q_R(x)^c& d_x(y)^2/R
 \end{array}
$$
写 $\mathcal C=\sigma(\xi_{O^c})$，$\Pi=E[\cdot\mid\mathcal C]$。初始型
$$
        b(F)=\int_O w |D F|^2d\mu
$$
取在全平面 $D^*(R+|y-x|^2/R)D$ 的最大型域上，再取闭包。记其生成元为 $L$，$K_t=e^{-tL}$。有
$$
 \boxed{\begin{aligned}
    \ker L&=L^2(\mathcal C),\qquad K_t(\phi F)=\phi K_t F
                                          &&(\phi\in L^\infty(\mathcal C)),\\
    |K_t F|&\le \exp(C/t^2)\,(\Pi |F|^2)^{1/2}
                                          &&(0<t\le1),\\
    |K_t F-\Pi F|&\le C e^{-ct}\,\Pi |F|
                                          &&(t\ge2).
 \end{aligned}}                                                     \tag{1}
$$
前两行对二次输入，末行对一次输入，均按几乎处处理解。特别对一切非负 $F$，在统一的充分大时间有
$$
                          K_t F\ge \tfrac12\Pi F .
$$
若在外部使用 $d_x^2$ 作速度，末行的时间参数改为 $Rt$，故充分大时间只需 $C/R$。允许把 $d_x^2$ 改为 $|y-x|^2$，或在此范围内使用与原速度固定倍可比的正权。

## 从局部型到条件空间

初始型可闭。如果 $F_n\to0$ 于二次且 $D F_n$ 在 $L^2(\mathbf1_O w\mu)$ 中 Cauchy，其极限在 $O$ 的每个紧片为零，取一枚光滑非负速度支在 $O$ 内而在该片恒一，使用[局部时间稿](../../20261211-conformal-locality/escape/clock/time.md#从应力交换子取回物理速度)的可闭性即可。新型仍为保常数的 Markov 型，闭梯度仍满足有界复合与乘积法则。确实先将有界极限函数的逼近列平滑截到同一稍大范围，截断在极限取值附近恒等，导数有界。取几乎处处收敛子列，$\mu$ 的记录边际对 $\pi$ 绝对连续，有界因子与二次收敛的梯度相乘仍二次收敛。位置权即使无界也可先乘入梯度。

$\mathcal C$ 的二次空间包含于零空间。对支在 $O^c$ 内部的小方片，t16v 的[局部稠密性](../../20261211-tangent-uniqueness/harnack/rotation/local.md)给有界有限物理能量的局部逼近。任一这样的函数在支撑方片外的梯度为零，由[内片方向](../../20261211-conformal-locality/escape/clock/zero.md#内片方向)及局部型在全物理型域上的取值。因此它属于初始域且新能量为零。有限乘积亦然，再用这些方片内穷尽及闭性。于是乘 $\phi\in L^\infty(\mathcal C)$ 保持型域且梯度只乘 $\phi$，由积法则先对有界输入再截断。极化后即得 $\phi$ 与预解式和半群对易。

## 条件熵的余量

对 $0<u\le1$ 有
$$
 \begin{aligned}
   E\operatorname{Ent}(F^2\mid\mathcal C)&\le C b(F),\\
   E\operatorname{Ent}(F^2\mid\mathcal C)&\le u b(F)+C u^{-2}\|F\|^2.
 \end{aligned}                                                       \tag{2}
$$
先在初始域。首行直接用[距离权 (1)](whitney.md)，因 $w\ge\operatorname{dist}(y,O^c)$ 的固定倍。次行在内方片直接用[任意高度 (3)](ultracontract.md)。外部换单位归到 $R=1,x=0$，沿用[距离权稿](whitney.md)的 Whitney 覆盖。每次删除后得到的方片边长 $s$ 与其到内方片的距离可比，重叠度固定，且 $w\asymp(1+s)^2$。一档原 Whitney 格边长 $\asymp s$，格数至多 $C\max(1,1/s)$，因为 $s<1$ 时只在固定周长的边条中，$s\ge1$ 时在边长 $O(s)$ 的方片内。每格最终只配固定枚方片，大小可差固定倍。

对每个最终方片用[任意高度 (3)](ultracontract.md)，高度 $c_0 u(1+s)^2$，若超过边长只用无余量式。首项求和后由重叠度取 $c_0$ 充分小，余项至多
$$
              C u^{-2}\sum_{s=2^j,\ j\in\mathbb Z}
               \max(1,s^{-1})\frac{s^2}{(1+s)^4}\,\|F\|^2 .
$$
两端收敛。穷尽同距离权稿。由型逼近和条件熵下半连续性得新型域的 (2)。首行的方差版本给 $\|F-\Pi F\|^2\le C b(F)$，从而零空间已识别。

## 条件化热估计

写 $\Gamma_b(F)=\int_O w |D F|^2dM$，这里 $D$ 为新闭梯度。对 (2) 中函数乘任意 $\mathcal C$ 事件的指示，于是几乎处处有
$$
       \operatorname{Ent}(F^2\mid\mathcal C)
         \le u\,\Pi\Gamma_b(F)+ C u^{-2}\Pi |F|^2 ,
           \qquad
       \Pi|F-\Pi F|^2\le C\Pi\Gamma_b(F).                            \tag{3}
$$
变量取实数。先对严格正上下有界的输入 $F$，$U_t=K_tF$，$p=p(t)>1$ 光滑。在任一严格正紧时间段内，
$$
  \partial_t\Pi U_t^p =
       p'\Pi(U_t^p \log U_t)
          -\frac{4(p-1)}p\,\Pi\Gamma_b(U_t^{p/2}).                   \tag{4}
$$
作为一次空间中的积分恒等式，先作二次半群微分再乘 $\mathcal C$ 的任意事件，以型和链式法则分部即可。故可选关于 $t$ 几乎处处绝对连续的条件版本，(3) 沿所用 $t$ 由 Fubini 确保几乎处处。对 $(\Pi U_t^p)^{1/p}$ 取对数，令 $p=2(T/(T-t))^3$，$0<T\le1/2$，用[半群幂积分 (5)](ultracontract.md)同一计算得
$$
                 |K_T F|\le e^{C/T^2}(\Pi F^2)^{1/2}.
$$
在两端可先取趋端点的一列时刻，使每个固定整数次矩的条件均值同时几乎处处收敛，由强连续性与有界性取得。其余时间用半群律和条件二次压缩，推广步骤同该稿。得 (1) 第二行。

最后 (3) 的方差式沿 $K_tF$ 给条件二次范数以固定指数速率趋于条件均值，按 (4) 的 $p=2$ 版本或将输入乘 $\mathcal C$ 事件后用谱隙即可。由自伴性，$K_1$ 亦有 $(\Pi|K_1F|^2)^{1/2}\le C\Pi|F|$，先在条件二次对偶下使用第二行。具体可取测试 $K_1F/((\Pi|K_1F|^2)^{1/2}+\epsilon)$，用条件事件极化和交换性，最后送 $\epsilon\downarrow0$。因此在两端各留一个时间单位即得 (1) 末行。

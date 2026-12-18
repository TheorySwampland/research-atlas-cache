# 常磁场下的第一项共振对数恰是磁系数的平方和

沿用[两个源](ball.md)的固定端归一，$b=3-\Delta$。另外用[同列的常源拼接 (1)–(4)][glue]、[外端向量 (1)–(3)][out]、[向内递推 (2)–(3)][rec]、[磁一阶投影 (3)][rad]及各自的候选前提。取热参数为零，**不用**原格磁场有纯幂振幅。正实常源 $s$ 按当前磁单位对 $\sigma$ 耦合，记真磁化为 $m_s$。由[正场极限][bias]及翻号，$s m_s>0$ 对 $s\ne0$。下文给出一条直接在该带场模型上的读法。

## 系数和符号

令 $E$ 为固定端维数三的翻号偶标量初级态空间。用球面内积将 $c$ 与向量 $c^\sharp$ 等同，$c(O)=\langle O,SM\rangle$。对单位向量 $n$，用**未截断**磁二点。存在 $\delta>0$ 使
$$
 \boxed{\begin{aligned}
       r^{2\Delta} E_s[\sigma(-rn/2)\sigma(rn/2)]
        ={}&1+\sum_{0<\lambda<3} a_\lambda(s) r^\lambda\\
           &+4\pi\,s m_s\|c\|^2\,r^3\log(1/r)
                   +a_3(s) r^3+O_s(r^{3+\delta}) .
 \end{aligned}}                                                    \tag{1}
$$
求和只用临界翻号偶、正交不变的能级，有限项。没有假设低于三只有热方向。若读截断二点，另减 $m_s^2 r^{2\Delta}$。故在任意一份固定非零磁场上，减尽严格低于三的有限幂后，只要有一列趋零半径的余项上盖是 $o(r^3\log(1/r))$，就有 $c=0$。反之 $c=0$ 时余项是 $O_s(r^3)$。未知的是这样的上盖在实际模型上是否成立。

等价地，取 $E$ 的任一正交归一基 $O_i$。对数系数分别可写成
$$
   16\pi s m_s\sum_i \mathcal E_{O_i}(S,R)^2
     = \frac{s m_s}{4\pi\log^2 B}
                     \sum_i |D\Gamma(0)[O_i]|^2 ,                  \tag{2}
$$
用[球面增量 (4)](ball.md)及[磁增益 (1)](step.md)。此处的 $R$ 是扣首项的球外常源，$B$ 是分块倍率。此项是否为零是固定端的问题。即使严格为正，实际原格也可能不走这些方向。

## 球壳里只插一次

设 $w(r)$ 是当前带场律在半径 $r$ 处的外端向量，$t=-\log r$。在题引文献的常源递推中
$$
       w(r e^{-v})= T_v(s r^b) w(r),\qquad  T_v(0)=e^{-vA},
                            \qquad 1\le v\le2 .
$$
$T_v$ 沿用从外到内的方向。它在零处的导数在 $O\in E$ 与 $S$ 间有精确矩阵元
$$
   \boxed{\displaystyle
    \langle O,T'_v(0)S\rangle
        =4\pi\int_0^v e^{-b u}\,
              e^{-3(v-u)}e^{-\Delta u}\langle O,MS\rangle\,du
        =4\pi\,v e^{-3v} c(O).}                                   \tag{3}
$$
确实，按距外边的对数深度 $u$ 把一次体积分切成球面平均，体积与磁权给 $4\pi e^{-bu}$。两段用临界半群和本征值。可先在两端各去掉任意宽的小层，再由 $M$ 二次可积、两端本征态有界恢复。磁源没有热方差扣项。

按[短距稿 (1)–(3)][rad]的证明，在只留磁源时，指数 $\lambda+j b$ 的驱动需要 $j$ 次磁源。因 $2b>3$，到三为止只用 $j=0,1$。产生偶部的 $j=1$ 驱动来自奇谱，而最低奇能级是 $\Delta$，单重。于是三以下偶部只有纯幂，其三次驱动恰为 $s T'_1(0)m_s S$。这里 $m_s S$ 是 $w$ 在指数 $\Delta$ 的整项，取单位距临界磁二点为一。由[低谱识别][low]，偶标量能量三就是 $E$。投到 $E$ 后，[递推 (3)][rec] 的三次多项式系数 $P_3$ 满足
$$
      \Pi_E\big(P_3(t+1)-P_3(t)\big)=4\pi s m_s c^\sharp .
$$
正交补只得常向量。故有对数的向量项为
$4\pi s m_s c^\sharp r^3\log(1/r)$。
与内端配对。内端关于 $s r^b$ 解析，一次项遇到最低奇投影才达三，未带对数。零阶项在 $O\in E$ 上的配对恰为 $c(O)$，因为两点相距一，见[磁磁标量三点](contact.md)。由此得到 (1)。离散谱和下一阶的严格间隔给出所写余幂。

## 固定端四点的一次独立核算

也可以完全不加无限体常磁场。定义
$$
   L(r)=\frac{r^{2\Delta}}{4\pi}
       \int_{|x|<1}\!\left[
          E_0[\sigma(0)\sigma(re_1)\sigma(x)\sigma(\infty)]
                        - r^{-2\Delta} \right]\,d^3x .
$$
用[磁四点 (1)–(3)](cylinder.md)中的 $a_d\ge0$，不与 (1) 的 $a_\lambda(s)$ 混同。对 $r<|x|=u<1$，按整体换单位和球面谱，角平均乘 $r^{2\Delta}$ 后恰为 $\sum_{d>0}a_d(r/u)^d$。更准确地说这里取的是方括号的平均，真空项已减。对 $0<|x|<r$，换单位到 $r=1$ 得固定常数 $C_0$ 乘 $r^3$。常数有限，由 Wick 上盖，两个碰撞幂均可积。故
$$
    L(r)=C_0r^3+
       \sum_{d>0,\ d\ne3} a_d\frac{r^d-r^3}{3-d}
                          +\|c\|^2 r^3\log(1/r).                  \tag{4}
$$
系数可和，三的两侧均有谱间隔。尤其所有严格低于三的系数在此处非负，对数项也非负。它与 (1) 在除去球面积和外端磁化后完全一致。

[glue]: ../../20261212-ising-cft-independent/glue.md
[out]: ../../20261212-ising-cft-independent/outside.md
[rec]: ../../20261212-ising-cft-independent/recursion.md
[rad]: ../../20261212-ising-cft-independent/radial.md
[bias]: ../../20261212-ising-cft-independent/bias.md
[low]: ../../20261211-ising-c4-07-radial-comparison/spectrum/value.md

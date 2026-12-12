# 严格反向纵动量上的磁点与应力

固定一枚题定实际切线，用 02 [单磁输入 (1)、(4)][magnetic]的因果分裂、08 [实时间应力][tensor]、07 [单条切线的应力谱][stress]、t16w [磁点型][point]与各自的候选输入。参考 08 [两光线色散][dispersion]中先作法向 Cauchy 减项的办法。这里把第二个张量改为磁点，输出保留翻号奇的每个静止自旋及全部重数。相对纵动量先留在严格开域。无需另一条零光线上磁点本身的无减项公式。

## 标架

在输出正质量的内紧段取 $p=(N,0,0)$ 静止标架，度规 $(+,-,-)$。约定 $R_\theta$ 是空间逆时针转动，$S$ 取号使其在静止内部空间的表示为 $e^{i\theta S}$，$\Pi_j$ 是 $S=j$ 的投影。记
$$
    n_0=(1,1,0),\qquad \bar n_0=(1,-1,0)/2,\qquad e_0=(0,0,1).
$$
将 $n_0,e_0$ 一并转动，记作 $n_\theta,e_\theta$。$I$ 为单磁等距，$R_z(m)=(m^2+z)^{-1}$，$G_q=\mu(e^{iqx})$。$N$ 在输出作质量谱变量，$P$ 专用于应力腿质量。位置和质量均用同一增广网。以 $k$ 表应力转移，取
$$
 \begin{aligned}
       k&=t n_0+b\bar n_0-y e_0,\qquad
       b>N,\quad y>0,\quad q\in\mathbb R\setminus\{0\},\quad
       t=(y^2-q^2)/(2b),\\
       z&=-(p-k)^2=y^2+(b-N)\left(N-\frac{y^2-q^2}{b}\right)>0,\\
       e^{i\theta}&=-\frac{b+i(y-q)}{b-i(y-q)},\qquad
                     d=1+(y-q)^2/b^2 .
 \end{aligned}                                                       \tag{1}
$$
这里 $-k^2=q^2$ 且 $k=k^0 n_\theta+q e_\theta$。确实将空间部分写成复数，有 $k^1+i k^2_{\rm sp}=(k^0+iq)e^{i\theta}$，其中 $k^2_{\rm sp}$ 表第二个空间分量。故 $d n_\theta$ 的三个分量是 $q$ 的至多二次多项式。由[单磁输入 (1)][magnetic]，按该稿归一，
$$
 \boxed{\qquad
  \Pi_j \mathcal U_{n_\theta n_\theta}(p,k)
              =2 N^2 e^{ij\theta}\Pi_j G_q I R_z .
         \qquad}                                                    \tag{2}
$$
这是同一惯性系的静止输出读数。对 $R_\theta$ 旋回到 $n_0$ 的标架，$p\cdot n_0=N$，横动量为零，输出相位即由上面的自旋约定得到。$n_0$ 的时间分量一与时间分量 $1/\sqrt2$ 的约定只差轴的伸缩，两端同时按其平方变换。

## 用消矩测试去掉接触

以下使用动量壳测度 $d^2\mathbf K/K^0$，常数吸收到静止质量标签。设 $\mathbf t_{\mu\nu}(K)$ 为应力真空波，按 $P$ 分为迹和两剪切偏振，质量谱测度记为 $d\rho_i(P)$。令
$$
      K=\frac{P^2+y^2}{2b} n_0+b\bar n_0-y e_0 .
$$
用 $\mathcal X_j(p;K)$ 表磁点在应力槽至自旋 $j$ 输出的矩阵元。下式中 $\mathcal X_j\mathbf t$ 已收缩偏振标号，$\sum_i\int d\rho_i(P)$ 表包括这份收缩的物理质量积分，按分布与能带测试读取。

存在固定整数 $d_0$。取关于 $q$ 实或复的光滑紧支窗 $c$，支撑离零，允许还依赖 $b,y,N$。若逐组其余参数有
$$
              \int_{\mathbb R} q^m c(q)dq=0
                                      \qquad(0\le m\le d_0),
$$
则
$$
 \boxed{\begin{aligned}
     \int c(q) d^2 e^{ij\theta}\Pi_j G_q I R_z\,dq
       &=C_{\rm F}\sum_i\int d\rho_i(P)\ \mathcal X_j(p;K)
           \int c(q)\frac{d^2\mathbf t_{n_\theta n_\theta}(K)}
                              {N^2(P^2+q^2)}\,dq .
 \end{aligned}}                                                      \tag{3}
$$
$C_{\rm F}$ 是只含壳 Fourier 规范的共同常数，后面只用其有限性。左边 $d^2$ 是 (1) 的标量平方。若 $b$ 和 $y$ 在内紧片上，等式按其光滑联合测试使用，在 (1) 用到的整个 $q$ 区间留 $z>0$。下文只需 $y^2+(b-N)(N-y^2/b)>0$，使这条不等式在整个实轴成立。$N$ 和偏振可带各自的输出测试。不对任意算子核要求在一个指定的 $b$ 值上有连续代表。

证明。取 $D(x)=[T_{\mu\nu}(x),X(0)]\Omega$ 及[单磁稿][magnetic]的过去分裂 $D^+$，$\mathcal U=-i\widehat D^+$。先不收缩指标，用相对 Fourier 因子 $e^{-ik\cdot x}$。令 $u=n_0\cdot x$。对充分大的固定整数 $h$，有
$$
                     u^h D^+=u^h\mathbf1_{\{u<0\}}D .              \tag{4}
$$
因为右边的因子具有 $h-1$ 阶连续导数，在零面上低于 $h$ 阶的导数均为零。取 $h$ 大于分裂所需的分布阶数加二。过去锥只在 $u\le0$，未来锥只在 $u\ge0$，在厚度 $\epsilon$ 的小带中平滑截断时，任一所用阶的测试误差有正的 $\epsilon$ 幂，配 Schwartz 窗同样成立。故两边在零面不留接触。可取 $h$ 与输出能带无关。具体可先按 07 [原始分裂][split]在相对点和共同中心上作有限阶 Taylor 扣除。磁点和应力的能带上界都为固定多项式，故两点是真空向量温和分布。固定能带上与物理分裂的差为点支撑，次数也可统一，因为原始分裂有共同有限阶增长，物理分裂在一份开类空频率锥有[硬界 (4)][magnetic]。在同一开锥取归一放大测试即能检出多项式最高项。此处只需次数一致，常数可依赖能带。

输出静止系的用法如下。先在一般正质量、能量紧片对 $p,k$ 联合测试。输出上的 $\mathbf p/p^0$ 可用一个小盒，按标准推进将 $p$ 及相对坐标同时搬到静止系。换元对相对变量线性，对参数光滑，空间 Jacobian 和自旋标架一并用协变壳测度换元。然后在两个外部速度上乘总质量一的光滑平均，按 Lorentz 协变删去它。这样 (4) 中的轴可以在新坐标固定为 $n_0$，等价于对原输出依赖的一条零轴作测试。每个正紧片所用的有限阶收敛不变。等式可先与质量带上任意一份固定内部向量配对，测试对 $N$ 的光滑依赖由紧盒 Fourier 分离实现。这与 07 [正质量行的联合测试][soft]使用同一原理，不取一个未经涂抹的外动量核的点值。

在 $u$ 的部分 Fourier 变换中，$u^h$ 对应 $i^h\partial_t^h$。先对其余变量作部分变换，$T(x)X(0)\Omega$ 只在 $p-k$ 未来时有谱，故 $b>N$ 时这一序为零。另一序 $X(0)T(x)\Omega$ 的中间波恰为上面的 $K$，其 $t$ 向频率为 $\omega=(P^2+y^2)/(2b)$，测度为 $db\,dy/b$ 乘应力谱。于是 (4) 使得 $\partial_t^h\mathcal U$ 等于这一序对 $(\omega-t)^{-1}$ 作 $h$ 次导数的积分，差一个共同常数。直接对 $u<0$ 乘 Abel 因子再令因子趋一可见，在 $t<y^2/(2b)$ 的内紧段有严格间隙。大 $P$ 端由 $h$ 次导数多出的 $(1+P)^{-2h}$、应力线性谱和固定次数的点型上盖足以去掉中间能带。可以在 (4) 前先切这一序的中间带作计算，去带时在 Schwartz 测试和上面用到的有限阶测试上收敛，因相对频率高端可用相应次数的分部。取 $h$ 足够大即可同时满足两种次数。

故在相连开区间 $t<y^2/(2b)$ 中按分布，$\mathcal U$ 等于这份 Cauchy 积分减去在任一内点的前 $h$ 个 Taylor 项，再加 $t$ 的次数小于 $h$ 的多项式。系数可以是其余变量的分布。这里只对减过的核求和，在相应 $z>0$ 的区间上应用 (2)。改回 $q$ 变量，两种符号共用同一 $t$ 多项式。收缩 $d n_\theta$ 的两份多项式向量后，减项与多项式都被 $q$ 的 $2(h-1)+4$ 阶消矩消去，可逐个中间带先消去减项。$\omega-t=(P^2+q^2)/(2b)$，其 $b$ 因子和壳测度相消，再用 (2) 即为 (3)。这也说明可以随时增加 $d_0$。

## 应力腿的两个估计

设 $N\in[L,2L]$，$L$ 大，$b/N\in[1,1+2L^{-6}]$，$y$ 在固定正紧段。下面仅对 $b>N$ 使用 (3)。记
$$
          B(P,N,b,y,q)=
               \frac{d^2\mathbf t_{n_\theta n_\theta}(K)}
                           {N^2(P^2+q^2)} .
$$
当 $0<P<L/16$ 时，用与 $\mathbf K$ 同向及正交的空间轴取应力的静止标架。有
$$
         |B|\le C L^{-4}(P^2+q^2).                                 \tag{5}
$$
这也适用于 $P/D$ 在 $[1,2]$、$N/L,b/N,y$ 各自固定阶导数，$q$ 不求导。事实上在 $K$ 的正交空间中，$n_\theta$ 的空间投影范数为 $n_\theta\cdot K/P$，且
$$
              n_\theta\cdot K=(P^2+q^2)/(b d).
$$
应力静止振幅为 $P^2$ 乘固定偏振矩阵，见[应力谱][stress]。得 (5)。导数可把两个空间分量先乘 $dP$ 写成
$$
       \frac{K^0(P^2+q^2)/b-dP^2}{|\mathbf K|},\qquad
                   dP\sin(\arg\mathbf K-\theta)
$$
至固定符号。第一项为 $O((P^2+q^2)/L)$。第二项用 $\arg\mathbf K$ 在 $P=q=0$ 时正好是 $\theta$，以及 $d n_\theta$ 的二次多项式公式，同样为 $O((P^2+q^2)/L)$。具体地 $|d\sin(\arg\mathbf K-\theta)|\le C(P^2/L^3+|q|/L+q^2/L^2)$，从 $K^1=(P^2+y^2-b^2)/(2b)$，$K^2_{\rm sp}=-y$ 得到，固定阶缩放导数亦然。

若 $D\ge1$，$P\in[D,2D]$，$c$ 在 $q$ 上有任意指定的快速下降及足够多零矩，则
$$
       \left|\int c(q)B(P,N,b,y,q)dq\right|
           \le C_m D^{-m}
               \begin{cases}
                  L^{-4},& D<L/32,\\
                  (1+D)^{C_*},& D\ge L/32 .
               \end{cases}                                        \tag{6}
$$
其中 $m$ 可任意指定，$C_*$ 固定，允许上面所用的有限阶导数。因为分子是关于 $q$ 的至多四次多项式，将分母的倒数作有限几何展开，余项保留原分母再乘 $(-q^2/P^2)^r$，零矩取到 $4+2r$ 即够。小 $D/L$ 用 (5)，在第二段可用固定光滑的无旋推进标架，不需要 $\mathbf K\ne0$，固定阶上盖只花 $(1+D)$ 的固定次幂。导数的常数可依赖 $m$，幂次 $C_*$ 不随它增加。这里 (5)、(6) 只界应力真空波的系数，未对磁点矩阵元作逐质量上盖。下一页用[静止系的能带估计](impact.md)一起检测。

[magnetic]: ../../20261211-ising-c4-02-entropy/front/magnetic.md
[tensor]: ../../20261211-ising-c4-08-even-spectrum/operator.md
[stress]: ../../20261211-ising-c4-07-radial-comparison/orbit/fiber.md#质量波的图范数
[point]: ../../20261211-conformal-locality/shellflux/point.md
[dispersion]: ../../20261211-ising-c4-08-even-spectrum/ward/dispersion.md#减项的分离
[split]: ../../20261211-ising-c4-07-radial-comparison/metric/parallel.md#带高次横导数的限制
[soft]: ../../20261211-ising-c4-07-radial-comparison/metric/soft.md#补足质量壳上的测试

# 固定一枚计算切线，用小块真信号检出全部有号外响应

本端 `ising-c4-06`。以下只用[报告估计](../information/input.md)的候选上游、局部磁矩的 Wick 界以及 t13w [无穷远插入的分离解析性](../../20261211-scale-rigidity/mirror/infinity.md)。不假设真场或计算场的尺度律。不要求两条切线的二点可比。不使用原场的任意多槽累积量符号。

## 检出

固定中心单位立方 $Q$，取一枚实际计算切线 $Z$，在某个非负 $f\in C_c^\infty(Q)$ 上有 $\kappa_4(Z(f))<0$。只需有这样一枚切线及窗，见[正窗第四累积量的复用入口](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md#positive-fourth)，必要时固定换单位。计算模型是全空间 $W+\lambda Z$，$\lambda>0$。$M_{\lambda,L}(x;y)$ 表只在 $D_L=(-L,L)^3$ 读 $y$ 时模型对 $Z(x)$ 的后验均值。

另取任意实际真场 $X$ 和 t13w [周期稿](../../20261211-scale-rigidity/mirror/cycle.md) 的 $H\in\mathcal N_X$。真输入只在 $E\subset Q$ 上有信号，别处为纯白噪，定义
$$
  T_{\lambda,E}(\epsilon)
     =\lim_{L\to\infty} H\int_Q
         M_{\lambda,L}(x;W+\epsilon\mathbf1_E X)^2\,dx.             \tag{1}
$$
$H$ 作用前对独立白噪声平均。令 $h_n(\mathbf z)=H(X(z_1)\cdots X(z_n))$ 为有号磁矩核。若 $H\ne0$，则有最小偶数 $n\ge2$ 使 $h_n\not\equiv0$，且存在 $Q$ 内至多 $n$ 个两两有正距的开小长方体之并 $E$，满足
$$
 \boxed{\quad
    \lim_{\lambda\downarrow0,\ \epsilon\downarrow0}
       \frac{n!\,T_{\lambda,E}(\epsilon)}
            {\lambda^n\epsilon^n}
                 =b_E\ne0 .
          \quad}                                                   \tag{2}
$$
这里两参数可独立趋零。$Z,Q$ 可预先固定，小盒可取有理端点，$E$ 在两个振幅趋零前固定。故两序列例如 $\lambda=\epsilon=2^{-j}$ 已足够。仅从 $T_{\lambda,E}(\epsilon)\to0$ 不能排除 $H$，所需的是相应阶的消失。

## 带号密度

以 $\gamma$ 表示纯白噪声。$H$ 在 $Q$ 上由有界密度 $h_Q$ 代表。$X$ 的磁窗有所有指数矩，有限柱多项式在二次空间稠密，理由同[外插入](chain.md)。因 $H\ne0$ 在某有界域上非零，存在首个 $n$ 如上。常数和奇次被消去。每个有界区域 $V$ 上，$h_n\in L^2(V^n)$，因为任意光滑核 $u$ 有
$$
 E|X^{\otimes n}(u)|^2\le
       \|E X^{\otimes 2n}\|_{L^2(V^{2n})}\|u\|_{L^2(V^n)}^2 .
$$
右边用 Wick 和 $4\beta<3$。不存在对角附加项。由[无穷远解析性](../../20261211-scale-rigidity/mirror/infinity.md)，$h_n$ 在分离构形上实解析，该构形空间连通，故 $h_n\ne0$ 几乎处处，特别是在 $Q^n$ 内。

真输入的有号密度用 [混沌 (5)](../../20261211-conformal-locality/field/base.md) 和[外插入](chain.md) 展开为
$$
 P_{H,\epsilon,E}=\sum_{m\ge0}
        \frac{\epsilon^m}{m!} I_m(\mathbf1_E^{\otimes m}h_m).
                                                                    \tag{3}
$$
$\gamma$ 参照下的 $I_m$ 用 $m!$ 的二次等距规范。只读 $E$ 的坐标。对每个有界振幅区间在 $L^2(\gamma)$ 中绝对收敛，固定有限次振幅导数亦然，由两倍振幅的二次密度界。后文将 (3) 与模型的纯噪声后验平方相乘。

## 全空间计算模型在弱振幅下的局部矩

记 $m_{k,L,\lambda}(\mathbf z;y)$ 为给定 $D_L$ 报告的计算模型条件磁矩，$k=0$ 时为一。这里所有输入均按纯白噪 $\gamma$ 积分。固定 $k$ 和 $2\le q<\infty$。对 $0\le\lambda\le1$、$R$ 充分大和 $L\ge R$，有
$$
 \begin{aligned}
  \|m_{k,L,\lambda}\|_{L^q(\gamma;L^2(Q^k))}&\le C_{k,q},\\
  \|m_{k,L,\lambda}-m_{k,R,\lambda}\|_{L^q(\gamma;L^2(Q^k))}
                               &\le C_{k,q}R^{-\alpha},
                         \qquad \alpha>0.                          \tag{4}
 \end{aligned}
$$
这里用不到强度下界。若只用正强度下的任意幂完整壳屏蔽，常数可随 $\lambda\downarrow0$ 发散，不能给出下面的极限。

先在计算模型原格上取共用的白噪声。各格点只多任意实场。在 $Q$ 内的 $k$ 个位置，令 $d_i$ 为各点距其余点最小距离截于一。给定各自分离小盒以外的全部自旋，内部独立。由实场差比较和单臂，任一小盒中心的条件均值至多为相应完整后验均值的绝对值加 $C d_i^{-\beta}$，其中 $\beta<3/4$ 是上滑动幂。由此
$$
 |m_{k,L,\lambda}(\mathbf z;y)|
      \le C^k\prod_i (|M_{\lambda,L}(z_i;y)|+d_i^{-\beta}).
$$
格胞碰撞直接用该格胞场的绝对值，见 [碰撞 (1)](../../20261211-conformal-locality/field/collision.md) 的无微分部分。上述无微分论证容许小盒内有场。磁化的任意固定次矩由 [报告 (3)](../information/input.md) 给出，纯白噪输入和 $0\le\lambda\le1$ 只用强度上界。对报告用 Hölder，再积位置，$\prod_i d_i^{-2\beta}$ 可积，由[碰撞 (7)](../../20261211-conformal-locality/field/collision.md) 的最近点有向图论证。

为比较两个宽度，先条件在一张距 $Q$ 至少一的固定立方分隔面 $S$。给入 $D_R$ 内相同报告后，改变 $D_R$ 外任意实场，$S$ 的后验密度比距一至多 $C R^{-\alpha}$。这是 [任意实场交叉比 (3)](../../20261211-tangent-uniqueness/box/posterior.md) 后的远近比较，$S$ 固定大小，外端距离 $\asymp R$，$g_R/g_1$ 型物理比值按下滑动幂控制。两种后验给定 $S$ 图样后在面内是同一条件核。每张图样下上述乘积上盖统一成立，因固定面导致的每个均值改动至多 $C$。对面图样积分后即多乘 $C R^{-\alpha}$。先固定 $L,R,k$，按[混沌 (5)](../../20261211-conformal-locality/field/base.md) 传到连续核，Fatou 给 (4)。

记相应的条件联合累积量核为 $u_{k,L,\lambda}$，$u_1$ 是均值。累积量是按集合分割的矩乘积之和，每一项的坐标集不交，故 (4) 对 $u$ 也成立。先令 $L\to\infty$，得 $m_{k,\lambda},u_{k,\lambda}$。再令 $\lambda\downarrow0$，有
$$
          u_{k,\lambda}\longrightarrow \kappa_{k,Z}
                    \quad\text{于 }L^q(\gamma;L^2(Q^k)).            \tag{5}
$$
确实，先用 (4) 统一退到固定 $D_R$。此时各条件矩的混沌分子、分母随 $\lambda\downarrow0$ 趋向不加报告的磁矩及一。固定域上的强收敛用混沌等距、超压缩和分母负矩，也可用依测度收敛、(4) 的更高矩及上述位置包络。最后送 $R\to\infty$。因此全空间白噪声的远端未留下额外倾斜。

## 后验平方的系数

令 $F_{\lambda,L}=\int_Q M_{\lambda,L}(x)^2dx$。由 (4) 它在 $L^2(\gamma)$ 中有极限 $F_\lambda$。故 (1) 等于 $\int P_{H,\epsilon,E}F_\lambda d\gamma$。对任意固定整数 $m\ge1$ 定义
$$
 A_{\lambda,m}(\mathbf z)=\int_Q E_\gamma\!
    \sum_{J\subset[m]}
      u_{|J|+1,\lambda}(x,\mathbf z_J)\,
      u_{m-|J|+1,\lambda}(x,\mathbf z_{J^c})\,dx .                  \tag{6}
$$
在 $L^2(Q^m)$ 中一致有界。事实上两个因子只共用变量 $x$，先对 $x$ 作 Cauchy，再积分其余各自的变量、对 $\gamma$ 作 Hölder。$\lambda=0$ 时用裸累积量定义右端，记作 $A_{0,m}$。由 (5)，$A_{\lambda,m}\to A_{0,m}$ 在 $L^2(Q^m)$ 成立。

在格上，沿报告方向求一次导就给条件累积量多一条腿和系数 $\lambda$。乘积求导及 Gaussian 分部积分给
$$
 \int I_m(v) F_\lambda\,d\gamma
             =\lambda^m\langle v,A_{\lambda,m}\rangle
                      \qquad(v\in L^2_{\rm sym}(Q^m)).             \tag{7}
$$
先在固定 $D_L$ 对简单光滑 $v$ 做格胞投影，右边的每个分割项按上节矩核收敛和统一更高阶矩传递。对位置平方可积的确定包络由 (4) 的证明给出，故有强收敛。再由二次等距和 (6) 延拓到一般 $v$，最后由 (4) 送 $L\to\infty$。

要让两振幅独立趋零，还须给余项多出 $\lambda^n$。固定 $n$，在原格上对 $F_{\lambda,L}$ 作 $n$ 次局限在 $Q$ 的 Gaussian 导数，未取期望前仍是 (6) 的积和乘 $\lambda^n$。同样的 Cauchy 和 (4) 给
$$
          \|\nabla_Q^n F_{\lambda,L}\|_{L^2(\gamma;L^2(Q^n))}
                                       \le C_n\lambda^n .
$$
也可先把报告条件投影到 $Q$ 的白噪声，再对这部分求导，界由 Jensen 保留。按混沌等距，$Q$ 上条件投影的第 $m\ge n$ 阶范数平方在左端平方中乘 $m!/(m-n)!$。传至连续场和全空间只需对任一有限阶、有限坐标投影用 (4) 的 $F$ 收敛，再取上确界。故投影到 $Q$ 上的全部 $\ge n$ 阶之和的二次范数至多 $C_n\lambda^n$。结合 (3) 和首阶定义，
$$
 T_{\lambda,E}(\epsilon)=
    \frac{(\lambda\epsilon)^n}{n!}
       \langle \mathbf1_E^{\otimes n}h_n,A_{\lambda,n}\rangle
                  +O_H(\lambda^n\epsilon^{n+2}).                   \tag{8}
$$
余项只用偶次及 (3) 在单位振幅的二次上盖。

## 裸核非零

只需以下单腿符号。对非负 $g,f$，$r\ge1$，
$$
 (-1)^{r-1}\kappa_{2r,Z}(g,f^{[2r-1]})\ge0.
                                                                    \tag{9}
$$
当 $g=f$ 且第四累积量严格负时，对所有 $r$ 严格。为给出独立的有限图核验，先取有限零场铁磁图，令 $f_i$ 是同一 $a>0$ 的正整数倍。格点归一常数并入源。把各站正自旋赋权 $w_i$，配分多项式在所有 $|w_i|<1$ 时无零点。逐边先用
$1+uv+e^{-2J}(u+v)$，固定 $|u|<1$ 时由 $|1+e^{-2J}u|\ge |u+e^{-2J}|$ 得无零。再将同站两份变量按 $A+Bu+Cv+Duv\mapsto A+Dw$ 合并。固定其余变量，置 $u=v$ 后的二次多项式在开单位盘无根，故 $|D|\le|A|$ 且 $A\ne0$。合并仍无零，孤立点取 $1+w_i$。这证明所需多变量零点性质。

取 $w=e^{2iaz}$，$w_i=w^{f_i/a}$。令 $m_i(w)$ 为相应复场磁化，$-m_i$ 在单位盘实部非负。确实对单变量写配分为 $A+B w_i$，$|B|\le |A|$，则 $-m_i=(A-Bw_i)/(A+Bw_i)$。由翻号对称，$-m_i$ 在单位圆上除极点外实部为零。于是
$$
   -m_i(w)=\sum_{|\zeta|=1} c_{i,\zeta}
                  \frac{\zeta+w}{\zeta-w},\qquad c_{i,\zeta}\ge0 ,
$$
和只取有限个极点。说明分解。半平面局部坐标 $s=(\zeta+w)/(\zeta-w)$ 把该极点送到无穷远，正实部迫使最高增长项为一次且系数实非负，否则沿右半平面的某条射线实部为负。减去全部一次项后余函数在闭盘解析，边界实部为零，故是纯虚常数。$w=0$ 处各项实，该常数为零。$\zeta=1$ 处配分严格正，无极点。

对非负 $g$，以 $\zeta=e^{2ia b_\zeta}$ 写出
$$
 \frac{E[\sigma(g)e^{iz\sigma(f)}]}{i E e^{iz\sigma(f)}}
      =\sum_\zeta c_\zeta\cot(a(b_\zeta-z)),\qquad
              c_\zeta=\sum_i g_i c_{i,\zeta}\ge0 .
$$
$2r-1$ 阶导数在零点左边即 (9) 的有限图版本。右边逐项介于两个只依赖 $r$ 的正常数乘
$a^{2r-1}(1+\cot^2(a b_\zeta))^r$ 之间。令 $u=\cot(a(b_\zeta-z))$，逐次微分用 $a(1+u^2)\partial_u$ 即得该界。记左边第 $2r-1$ 阶导数为 $L_r$。以 $c_\zeta a(1+u(0)^2)$ 作权，Jensen 进一步给
$$
              L_r\ge c_r L_2^{r-1}/L_1^{r-2}
                           \quad(r\ge2,\ L_1>0).
$$
先用有理正向量逼近非负 $f$，再送有限自由盒和格距极限，固定次数矩收敛给 (9) 及所需严格性。

回到 (6)。记 $b_j(x)=(-1)^{(j-1)/2}\kappa_{j+1,Z}(x,f^{[j]})$，$j$ 奇。由 (9)，$b_j\ge0$ 几乎处处。$b_1=K_Z*f>0$，且 $\int f b_{n-1}>0$。将 $A_{0,n}$ 与 $f^{\otimes n}$ 配对，因翻号对称仅有 $|J|$ 奇的项，所有项同号 $(-1)^{n/2-1}$，$|J|=1$ 的项绝对值为 $\int_Q b_1 b_{n-1}>0$。故 $A_{0,n}\not\equiv0$。

## 选取小盒与适用边界

对称函数 $G=h_n A_{0,n}$ 在 $Q^n$ 可积且不恒零。若所有至多 $n$ 个有正距的有理小长方体之并 $E$ 都使 $\int_{E^n}G=0$，对 $n$ 个两两分离的小盒 $B_i$ 将各子并按容斥相加，得到 $n!\int_{\prod B_i} G=0$。这些乘积覆盖分离构形并在其上给出测度确定类，矛盾。取使该积分非零的 $E$，由 (8) 得 (2)，$b_E=\int_{E^n}G$。

[报告估计](../information/input.md)与[错配稿的局部比较](../information/mismatch.md#所需局部比较)容许这类实际输入，因为计算模型仍在整个保护壳上有正强度，本稿的 (4) 还只用远近交叉比。但[错配稿 (3)](../information/mismatch.md)用到真报告自身的完整正强度保护壳、齐次性、真输入与模型的同步强度导数。只给 $E$ 真信号、其它地方给纯白噪时，这些条件一般不成立。即使在全空间齐次真输入下，(3) 消去的是两个后验之差的平方，[弱振幅首项](amplitude.md) 显示其中一个后验平方本身可以检出 $c_H$。本稿给出可检出性。尚缺迫使 (2) 左边消失的独立估计。

# 标记漂移差的累计能量与全极限

本页用[原时钟](../clock/window.md)，先取两层实际切线，后取时间至无穷。沿用[终端角度的三个值](atom.md)的候选输入与记号。$Q_X,Q_Y$ 是两份标记的有限正测度，和为概率 $Q$。$m_X,m_Y$ 为其质量。题面指定的最近邻临界原格保持不变。

## 角度能量

在[共同布朗参考律](../limit/transport.md)的张量记号中，未归一的一阶响应为 $A_t^X(z),A_t^Y(z)$，$A=E F^2$ 仍指确定常数。对给定位置 $z$ 写
$$
 k_t^e(z;x)=\frac{\sum_j v_t^j(x) M_2(t;(z,e),(x,j))}
                      {A_t^e(z)},\qquad
     \ell_t(z)=\log\frac{A_t^X(z)}{A_t^Y(z)}=\log\frac{r_t(z)}{1-r_t(z)} .
$$
$j$ 跑两层，$v_t$ 是单位观测方向。置
$$
             q_t(z)=\int_D|k_t^X(z;x)-k_t^Y(z;x)|^2dx,\qquad
             I_T(z)=\int_0^T q_t(z)\,dt .
$$
分子张量在未归一的先验记录密度下计算。两层若同时除以记录密度，对数响应的漂移分数各减同一项，差不变。

在位置与记录的过滤中，两份标记在 $t$ 的密度相对 $dz\,d\mathbb W$ 分别是 $A_t^e(z)/A$。由[张量方程 (2)](../limit/transport.md)有
$$
                      dA_t^e(z)=A_t^e(z)\,\langle k_t^e(z),dZ_t\rangle
                   \quad\text{于 }\mathbb W .
$$
故在 $Q_X/m_X$ 和 $Q_Y/m_Y$ 下分别有局部鞅 $N^X,N^Y$，
$$
 \boxed{\quad
   \ell_T=\ell_0+N^X_T+I_T/2,\qquad
   \ell_T=\ell_0+N^Y_T-I_T/2,\qquad
   \langle N^X\rangle_T=\langle N^Y\rangle_T=I_T .
 \quad}                                                            \tag{1}
$$

有限段的核对如下。先在共同参考律下对格上 (2) 传极限。$M_2$ 在每个有限段的一致时间 $L^2$ 空间范数下依概率收敛，$v_t$ 有界且在概率、时间、位置的乘积测度下收敛，故乘积在时间和两份空间的平方范数下依概率收敛。对固定的极限 $M_2$ 可先截断其密度再用有界系数，后送截断。随机积分于是按括号停止后收敛。用[张量行界 (6)](../limit/transport.md)和 Fatou 可在位置上用随机 Fubini，对几乎每个 $z$ 取连续的标量鞅版本，等式也可直接在 $dz\,d\mathbb W$ 上成立。正密度在每个固定时刻由[有限段下界 (5)](../limit/transport.md)保证，非负连续鞅若击中零便一直为零，故在每个有限段都严格正。以此局部化分母，密度换律或 Itô 乘积公式即给 (1)。这样 $I_T$ 在有限 $T$ 下几乎处处有限，无须引入无穷时间布朗参考密度。

## 一个几乎处处的二择

设 $E_*=\{0<r<1\}$。有
$$
 \boxed{\qquad
    \{I_\infty<\infty\}=E_*\quad\bmod Q .
 \qquad}                                                           \tag{2}
$$
若累计括号有限，局部鞅有有限极限。若趋于无穷，$N_T/I_T\to0$，可用指数鞅在二幂括号时刻的最大值界及 Borel–Cantelli。由 (1) 在 $Q_X$ 下后一情形 $\ell_T\to+\infty$，在 $Q_Y$ 下趋 $-\infty$。再用 $r_t\to r$ 即证。

更强地，若有共同质量，用[三点稿 (1)](atom.md)的 $c$，则
$$
 \boxed{\qquad
     \sqrt c \int_{E_*} e^{I_\infty/8}\,dQ_X
       =\frac1{\sqrt c}\int_{E_*} e^{I_\infty/8}\,dQ_Y
       \le Z_{1/2}(0) .
 \qquad}                                                           \tag{3}
$$
在 $Q_X$ 下，$\exp(-\ell_T/2+I_T/8)$ 是非负局部鞅，初始积分 $Z_{1/2}(0)$。在 $E_*$ 上 $\ell_\infty=-\log c$，Fatou 得上盖。两份测度在此精确差 $c$ 倍，故有等号。若无共同质量，限制于 $E_*$ 的两项均为零。这说明只要在某一份标记下排除无穷能量，就自动有该份的固定正指数矩，不再需要另证有限值的长尾估计。

## 分数幂与极限次序

固定 $0<p<1$，设
$$
      d\nu_{p,t}=Z_p(t)^{-1}r_t^p(1-r_t)^{1-p}\,dQ .
$$
则
$$
 \boxed{\qquad
   \frac{p(1-p)}2\int_0^T E_{\nu_{p,t}}q_t\,dt
                  = \log\frac{Z_p(0)}{Z_p(T)} .
 \qquad}                                                           \tag{4}
$$
事实上在 $Q$ 下 $r_t$ 为有界鞅，按两密度之比有
$d\langle r\rangle_t=r_t^2(1-r_t)^2 q_t\,dt$。
对 $r^p(1-r)^{1-p}$ 作 Itô 公式，漂移恰为 $-p(1-p)r_t^p(1-r_t)^{1-p}q_t/2$。先把 $r_t$ 停在远离两端的区间，再提升括号门槛，函数值有界且漂移同号，故期望等式可传到整段。取对数得到 (4)。有限原格用[重启稿 (6)](restart.md)同一恒等式，那里使用的分层时钟和本页不同，本处始终代入原时钟。

令
$$
              \mathcal I(p)=\frac{p(1-p)}2
                            \int_0^\infty E_{\nu_{p,t}} q_t\,dt
                    \quad\text{允许为无穷}.
$$
由[三点稿 (3)](atom.md)及单调收敛，
$$
 \mathcal I(p)=\log\frac{Z_p(0)}{\omega c^{1-p}},\qquad
 \lim_{p\uparrow1}\mathcal I(p)=\log\frac{m_X}{\omega},\qquad
 \lim_{p\downarrow0}\mathcal I(p)=\log\frac{m_Y}{c\omega}.           \tag{5}
$$
$\omega=Q_X(E_*)$。若 $\omega=0$，所有右端均取无穷。特别地，若仅有一个内点 $p$ 上积分有限，则每个内点都有限，且除去显式先验项后是 $p$ 的仿射函数。这仍允许两个端点极限都为正。

## 一对与全部两层

对一对实际方差一切线有
$$
 \boxed{\quad
 \begin{split}
  \mu=\nu
 &\ \Longleftrightarrow\quad
        I_\infty<\infty\quad Q\text{ 几乎处处}\\
 &\ \Longleftrightarrow\quad
        \lim_{p\uparrow1}\mathcal I(p)=
                         \lim_{p\downarrow0}\mathcal I(p)=0 .
 \end{split}
 \quad}                                                            \tag{6}
$$
由 (2)、(5) 和[三点稿 (4)](atom.md)直接得到。若同律，$r_t\equiv1/2$，故此时 $I_\infty=0$。反过来，**不要求**先证明某项能量等于零。由 (3)，(6) 第一行的几乎处处有限也可换为在 $Q$ 下具有指数 $1/8$ 的矩，或普通一次矩有限。

令 $\mathcal K$ 为全部实际方差一切线。则
$$
 \boxed{\qquad
 \text{Comparator C}
    \quad\Longleftrightarrow\quad
   \text{每一有序对 }(\mu,\nu)\in\mathcal K^2
             \text{ 均有 }\lim_{p\uparrow1}\mathcal I_{\mu,\nu}(p)=0 .
 \qquad}                                                           \tag{7}
$$
只取一端因可交换两层。事实上换层并对原记录取负保持闭环方程，或在[固定时段极限](../limit/transport.md)先按相反顺序读同一有限表即可。即使网格的粗细身份交换，有限张量极限也只依赖两份先验。任意两条切线可按整数 $R_j,k_j$ 实现为 $(\mu_{R_j},\mu_{k_jR_j})$ 的极限。先取第一条，再从第二条实现列中选比 $R_j$ 大任意多的半径，取最近的 $R_j$ 倍数，按[原格相对改宽](../../20261211-tangent-uniqueness/transport/mesh.md)不改变极限。于是 (6) 使所有方差一切线相同。按[已有量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)，得到全正实格距的场律及全部混合矩收敛、非零性和任意正单位下非零弱切线只差正常数。这里没有调用不同尺度协变轨道之间的慢漂移排除。反向若 C 成立，全部切线已同律。

(7) 也可以纯用原格积分表述。对上述任一有序对的实现列，在有限原格计算 (4) 左侧。先送 $j\to\infty$，再送 $T\to\infty$，最后送 $p\uparrow1$。第一步只须在 (4) 右侧用固定时间一阶张量的收敛及一致可积性，因为 $Z_p(t)=A^{-1}E_{\mathbb W}\int (A_t^X)^p(A_t^Y)^{1-p}$，且固定 $T$ 极限严格正。这个次序不可任意交换。

## 缺口

尚未证明 (2) 的无穷能量事件在每份标记下都为空。即使在所有内点上能证明单独的可积性，仍需控制 (5) 的端点。已证的[固定倍率时段上盖](restart.md)仅为分层时钟的对数增长估计，没有给本页所需的无穷时段可积性。

# 任意一个预先指定的磁窗门槛都能判别两层

ising-04，Lacia。采用[桥分解 (1)–(6)](bridge.md)、[初始源的标记](entrance.md)、[反向二次密度 (1)](endpoint.md)及原 t13s [有限窗密度](../../20261211-tangent-uniqueness/field/density.md)的候选前提。固定题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。$P,Q$ 表两条实际切线在同一立方 $D$ 的边际，允许各自乘固定正数。仍以共同的域内创新 $B$ 及同一物理精度实现。

## 一个比特

给定非负非零 $v\in C_c^\infty(D)$、任意确定实数 $y$，包括零，记
$$
                      F=X_Q(v),\qquad I=\mathbf1_{\{F>y\}} .
$$
对任意 $0\le a<b<\infty$，令 $A$ 表[第一层真实报告除去这段仪器布朗桥的全部资料](bridge.md#留下一段仪器布朗桥)。有
$$
                 \boxed{\quad
                      I\text{ 可由 }A\text{ 确定}
                        \quad\Longleftrightarrow\quad P=Q .
                        \quad}                                     \tag{1}
$$
更强地，若 $P\ne Q$，可在所述桥内只留下一个预定实高斯坐标 $\xi$ 未知，其余记 $R$，就有
$$
                 \Pr_\gamma\big(0<\Pr_\gamma(I=1\mid R)<1\big)>0 .
                                                                    \tag{2}
$$
可以从稠密的确定光滑方向中选这枚坐标。这里固定 $v,y$ 后选方向。由 (1)，$I$ 若只由整份 $X_P$ 确定，当然亦得 $P=Q$。这比先比较整枚实窗的可测性只需一位信息。没有证明在题定两格宽的原模型上总有这个可测性。

## 门槛自己的标记

下面所有后验都先取 $Q$ 层。以 $D_t$ 表 $\operatorname{Cov}(I,X_Q\mid\mathcal F_t)$ 在空间中的密度。按原格 FKG 及后验矩传递，它非负，且由 Cauchy 与协方差算子界有 $\|D_t\|_2\le C$。传递时先用连续有界递增函数逼近指标，由 $F$ 有有界密度去掉门槛误差。更直接地，由终端强实现，格上的 $I_R$ 在每个固定次范数收敛。故格上 $D_{t,R}$ 对每枚确定二次窗配对收敛，可与有确定二次上盖并在二次范数中收敛的随机测试配对。

按照[初始源的各时刻构造](entrance.md#初始源的标记)，将 $C_t U_{t,s}$ 换成一行
$$
                        D_t^* U_{t,s}.
$$
此处 $U$ 仍为 $Q$ 层由 $C_t^Q$ 驱动的正向方程，星号指与 $D_t$ 作空间内积。对每枚有界非负 $u$，$D_t^* U_{t,s}u$ 在 $t\ge s$ 是非负鞅。在格上给时刻 $s$ 的报告加初值 $\lambda u$，从此重新开始，门槛事件的条件概率为鞅，其对 $\lambda$ 在零处的导数恰是该式。导数有固定时段确定上盖，允许取出微分并按上述收敛传格极限。取 $s=0,u=1$ 的投影密度得路径测度 $\Lambda_I$，总质量为 $E X_Q(1)I>0$。事实上 $1-cv\ge0$ 对充分小的 $c>0$ 成立，故由 FKG 总质量至少为 $c E F I$，它由[真磁窗的双侧全支撑](support.md)严格正。

对其它 $s,u$ 作相同解体，沿用[反向关系 (4)–(5)](entrance.md#反向关系与空间密度)，仅去掉末端位置 $x$，得到 $\Lambda_I$ 下的空间核 $k_s$。其初始总质量为一，$k_s\ge0$，$\kappa_s=\int k_s$ 非增，且
$$
      \int\kappa_s\,d\Lambda_I
         =E\langle D_s,1\rangle
                \le C_p s^{-1+1/(2p)} \quad(s\ge1,\ 2\le p<\infty).
                                                                    \tag{3}
$$
为证后一个上盖，在协方差中将 $I$ 换成 $I-\mathbf1_{\{Y_s^Q(v)/s>y\}}$。二者不一致的概率至多 $C s^{-1/2}$，因 $F$ 的有界密度和独立仪器误差。同时 $\|X_Q(1)-M_s^Q(1)\|_p\le C_p s^{-1/2}$ 由[真报告误差 (5)](uniform.md#有限时间的网格)。Hölder 即得 (3)。这也说明尾端总质量趋零，故[反向密度的构造](entrance.md#反向关系与空间密度)确实给出空间密度。

取[二次密度稿 (1)](endpoint.md)中的 $\tau>0$，同一插值对 $r\ge1$ 给
$$
    \int d\Lambda_I\int_r^{2r}\|C_s^Q k_s\|_2 ds
                  \le C r^{1-\tau}\int\kappa_r\,d\Lambda_I
                  \le C_p r^{-\tau+1/(2p)} .
$$
选 $p$ 足够大后二幂可和。因此 $k_s$ 是连续的 $L^2$ 值反向解，$\kappa_a\ge e^{-Ca}$。不能只用事件有界给出的 $O(s^{-1/2})$ 替代 (3) 进行此步。

## 转到另一层的仪器桥

对[桥稿](bridge.md#桥方向的导数)中的单位光滑方向 $g$，令
$$
                 L_g=\int_a^b
                       \langle (C_s^Q-C_s^P) k_s,g_s\rangle ds .
$$
对 $R$ 上有界可测函数乘 $\xi$ 的紧支光滑测试 $H$，有
$$
               \int H L_g\,d\Lambda_I
                           = E_\gamma[I(\xi H-\partial_\xi H)].     \tag{4}
$$
固定 $T>b$ 先以条件概率 $E[I\mid\mathcal F_T]$ 做分部积分，其关于改变 $P$ 桥的导数为
$$
               \int_a^b D_T^* U_{T,s}
                                   (\dot g_s-C_s^P g_s)\,ds .
$$
格上对有限表概率可直接微分，根本不用对指标求通常导数。固定时间传递按本稿 $D_T$ 的测试收敛与[桥稿 (6)](bridge.md#桥方向的导数)对随机向量的强收敛。由标记投影及反向方程，此式乘原高斯律即 $L_g\Lambda_I$ 的 $\mathcal F_T$ 投影。送 $T$ 至无穷得 (4)，不必在 $\Lambda_I$ 下为指标另取终值版本。

若所有稠密表方向的 $L_g$ 同时为零于一份正 $\Lambda_I$ 质量，便有一条非负反向解在整段满足两个方程。因 $\Lambda_I$ 每段有限时间投影对高斯绝对连续，按[零端判别](germ.md)或[中途重启](restart.md)，必有 $P=Q$。故 $P\ne Q$ 时至少有一枚 $g$ 使 $L_g\Lambda_I$ 为非零有号测度。若 $I$ 可由 $R$ 确定，(4) 右侧恒为零，矛盾，故有 (2)。反向 $P=Q$ 时 $X_Q=X_P$ 已由 $A$ 确定，得到 (1)。

## 原格上的固定换桥试验

固定一枚非负非零 $v\in C_c^\infty((-1,1)^3)$，只用 $y=0$ 和 $[a,b]=[0,1]$。对每个整数分辨率 $R,S$，使用题定原无限自由态在 $D=(-1,1)^3$ 的格胞信号，二者各自以题面高斯探针的原场标准差定单位，按[共同驱动 (4)](../intertwine/realize.md#固定区域的驱动)用同一物理精度。记 $I_S(B)=\mathbf1_{\{\mathcal X_S(B)(v)>0\}}$。以 $R$ 层作如下操作。

1. 在 $0\le t\le1$ 算 $R$ 的真实报告 $Y^R_t$，保留 $Y^R_1$。在格胞子空间外仍保留白噪声坐标。
2. 取另一份独立的标准柱布朗桥 $Z'$，令 $\widetilde Y^R_t=tY_1^R+Z'_t$。令
   $$
        \widetilde B^R_t=\widetilde Y^R_t
               -\int_0^t m_R(s,\widetilde Y^R_s)ds
                                  \qquad(0\le t\le1).
   $$
   其中 $m_R$ 是该层按当前报告计算的后验均值。时间一以后只复制原创新的增量。
3. 用 $\widetilde B^R$ 再读一次 $S$ 层。两次都只取上述同一比特。

则以下判据等价于[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)，
$$
          \boxed{\qquad
           \Pr(I_S(B)\ne I_S(\widetilde B^R))
                              \longrightarrow0
                          \quad(R,S\to\infty).
              \qquad}                                              \tag{5}
$$
仅对每个充分大的 $R$ 和任意 $S\ge\max\{R,\Phi(R)\}$ 使用亦够，$\Phi$ 是任何预定有限下界函数。这里二者分别从原格实际自由态取边际，只需共同格胞细化中的噪声。换桥后仍有标准创新边际，$R$ 层的整个终端原场保持不变。

为证，沿任意两列分别取到全空间方差规范切线，局部边际为 $P,Q$。在同一 $B,Z'$ 上，$\widetilde B^R$ 在每个固定时空测试上依概率趋于以 $P$ 换桥的 $\widetilde B$。具体地 $Y^R_1=B_1+A^R_1$，漂移部分在 $H$ 的一次范数强收敛，按[固定时间收敛 (6)](../intertwine/realize.md#固定时间的强收敛)。换桥后的均值以 $tB_1+Z'_t$ 为裸高斯，平移为 $t A^R_1$，用同稿允许随机平移的 Lipschitz 估计。在 $0\le t\le1$ 积分由该稿裸均值上盖及漂移的一次矩上盖支配。故得所称收敛。两份换桥创新均有原高斯律，对 $I_S$ 先用固定域强实现与窗无原子得到 $I_S\to\mathbf1_{\{X_Q(v)>0\}}$ 在原高斯下的一次收敛，再将极限指示用有界连续柱函数逼近。于是 (5) 左侧在该子列的极限恰为
$$
                      2E_\gamma[p(A)(1-p(A))],
           \qquad p(A)=\Pr_\gamma(X_Q(v)>0\mid A).
$$
该量为零当且仅当 $P=Q$，由 (1)。

若 C 成立，同一探针方差规范下全空间切线唯一，所以 (5) 成立。反向，任意两条方差规范切线均可分别沿整数分母实现，且后者可越过所需的任意有限下界，按[量词转换](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)。故 (5) 使所有方差规范切线在 $D$ 上相同。对任意固定放大倍率 $c>1$，把两条切线同时重标到 $cD$，并仍各按同一全空间探针重定方差。重标后仍为实际规范切线，按[共同实现 (2)](../intertwine/realize.md)所用的格胞伸缩。故原两场在 $cD$ 上的律至多差一个正常数。限制回 $D$，一枚非零窗方差已相同，这个常数只能为一。穷尽全空间并按所引量词转换得到完整 C。没有假设原场是纯幂。未证 (5) 的极限为零。

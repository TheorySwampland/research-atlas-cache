# 前段少访以后，下一段的电流律

用 $Q_s=\{v\in\mathbb Z^3:|v|_\infty\le s\}$，下文的半径均取最大范数。概率 $P$ 指四份独立电流的乘积律，按 $(0x,\varnothing)$、$(0z,\varnothing)$ 分为两组。每组取两流之和中含 $0$ 的连通分量 $K_x,K_z$。$x,z$ 是两枚保留下来的真实远磁源，$T=K_x\cap K_z$。对环 $J=(m,b]$ 记

$$
 X_J=\sum_{v\in T\cap(Q_b\setminus Q_m)}\frac1{B_{|v|}},\qquad
 t_J=\sum_{s=m+1}^b\frac{B_s-B_{s-1}}{B_s},\qquad
 a_J=\log\frac{B_b}{B_m}.
$$

由 $(B_s-B_{s-1})/B_{s-1}\le C/s$ 可知 $t_J\asymp a_J$，且 $0\le a_J-t_J\le C/(1+m)$。最后一式将 $\log(1+u)-u/(1+u)=O(u^2)$ 逐壳相加。若两枚远端在所用球上均满足 $|G(y-v)/G(y)-1|\le\xi\le1/4$，两次一访等式给

$$
 E X_J=\sum_{v\in Q_b\setminus Q_m}\frac{G(v)^2}{B_{|v|}}\,
 \frac{G(x-v)}{G(x)}\frac{G(z-v)}{G(z)},\qquad
 \operatorname{Var}X_J\le C(1+t_J+\xi t_J^2).                    \tag{1}
$$

方差使用两访上界，远处主项的系数须保留为一。以下取 $\xi$ 充分小，记 $F_J=\{X_J<t_J/2\}$、$p_J=P(F_J)$。对 $t_J\ge1$，Chebyshev 给 $p_J\le C/(1+t_J)+C\xi$。给定任意 $\theta>0$，对 $a_J\ge\theta$ 还有 $p_J\le1-c_\theta$，由 (1) 对实际均值应用 Paley–Zygmund 即得，内半径取充分大。[加权方差，式 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/bubble-weighted-intersection.md) · [一访与两访，命题 A.3](https://arxiv.org/html/1912.07973v4#A1.SS2)

## 两个紧接的增量

取两个确定的相邻环，分别为 $J_1=(m,b]$、$J_2=(b,c]$，令 $h=P(F_{J_1})>0$。把前一环用完整根簇读出的失败事件保留在概率里，直接有

$$
 P(F_{J_2}\mid F_{J_1})\le\min(1,p_{J_2}/h),\qquad
 |E[X_{J_2}\mid F_{J_1}]-EX_{J_2}|
 \le \sqrt{\operatorname{Var}X_{J_2}\,(1-h)/h}.                   \tag{2}
$$

均值式是对 $\operatorname{Cov}(X_{J_2},\mathbf1_{F_{J_1}})$ 用 Cauchy–Schwarz。两环同败蕴含 $X_{(m,c]}<(t_{J_1}+t_{J_2})/2$，故联合失败至多 $C/(1+t_{J_1}+t_{J_2})+C\xi$。这些公式也适用于把第一环替换为一个给定的低总量历史（联合失败的包含关系按实际总阈值计算）。若确实指定一个已访问的 $v$，换源会把每组电流送到 $(0v,vx)$、$(0v,vz)$，总流的条件律有这个精确表达。观察到前环少访时，旧环中的共同点位置和两份骨架的出入口都是隐藏的。[一次指定访问后的换源，式 (A.12)](https://arxiv.org/html/1912.07973v4#A1.SS2)

固定素数 $q$，取 $\mathbb F_q^d$ 上的均匀向量 $U$，在对偶空间的每条一维子空间取一枚非零线性型 $\ell_i$，令第 $i$ 段成功当且仅当 $\ell_i(U)\ne0$。每段失败率为 $1/q$，不同段的读数两两独立。将成功指标乘 $\theta/(1-1/q)$，每段均值为 $\theta$、方差为 $\theta^2/(q-1)$。取 $q-1\ge\theta$，任意连续段的总方差至多其总均值。共有 $k=(q^d-1)/(q-1)$ 段，全败概率却为 $q^{-d}=1/[1+(q-1)k]$。依次读 $\ell_1,\ell_2,\ell_1+\ell_2$ 时，前两段失败后第三段必败。这个有限概率例说明，仅从一、二阶资料走到条件相遇还需要 Ising 电流的空间结构。

## 留间隔后的两段

下面接用指定多环稿的有限截止估计。把根平移到 $0$，大截止记为 $X$，记 $M=2+\max_{s\le X}s^{3/2}q(s)$。固定整数 $H\ge12$，在每个中环 $(m_i,b_i]$ 外另取内侧 $m_i^{1/H^2},m_i^{1/H}$、外侧 $b_i^H,b_i^{H^2}$ 四个保护半径。圆整时向支撑外留一格。用闭环内的键寻找从最内边界到最外边界的穿越分量。两份图各有唯一穿越分量时，以这两个分量在中环的交集计算 $\widehat X_i$，其余情形置零。真源在最外边界之外，源路径必须穿环，因而逐配置有 $\widehat X_i\le X_{J_i}$。

每份图需排除两次骨架回返和两次避开骨架的穿越。对相邻的保护尺度 $s,t\simeq s^H$，每项上界是 $Cs^2t^2q(\lfloor t/2\rfloor)^2$ 乘有界远端比。取 $CM^8\ll m_i^{1/H^2}$、$t\le X/2$，则 $q(\lfloor t/2\rfloor)\le Ct^{-5/4}$，每项至多 $Cs^{2-H/2}$。八项之和记为 $\delta_i$。排除这些坏事后，中环里的每个真实根簇顶点都在相应的局部穿越分量中，于是 $P(\widehat X_i\ne X_{J_i})\le\delta_i$。[骨架、避骨架与顶点辨认，CP10–CP12](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/current-pressure.md) · [保护尺度及端点条件](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/marked-bubble-annulus.md)

取 $m_2\ge b_1^D$，其中 $D>4D_0H^4$，$D_0$ 是有限截止混合的固定幂。记 $n=\lceil b_1^{H^2}\rceil+2$。要求 $n^{D_0}\le X^{1/16}$，两远端的距离均在 $[n^{D_0},2X^{1/4}]$ 内，局部支撑和位移均在所用梯度控制域。则前一局部事件支撑在 $Q_n$，后一局部事件在 $Q_{n^{D_0}}$ 外，乘积误差的**绝对值**至多 $\eta_2=C/\sqrt{\log n}$。令 $\widehat F_i=\{\widehat X_i<t_{J_i}/2\}$，有 $F_{J_i}\subset\widehat F_i$。因此

$$
 \begin{split}
 P(F_{J_1}\cap F_{J_2})&\le(h+\delta_1)(p_{J_2}+\delta_2)+\eta_2,\\
 P(F_{J_2}\mid F_{J_1})&\le p_{J_2}+\delta_2+
              \frac{\eta_2+\delta_1(p_{J_2}+\delta_2)}h .           \tag{3}
 \end{split}
$$

例如若 $p_{J_2}+\delta_2\le1-\pi$ 且分式至多 $\pi/2$，真实条件律下下一段有至少 $\pi/2$ 的成功机会。$\pi>0$ 可固定。应用这个判据需要历史概率 $h$ 的下界。[有限截止定量转换](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/local-bubble-jump.md) · [Panis 的三维绝对混合定理 2.5](https://arxiv.org/html/2406.15243v2#S2.SS1)

## 递推与未闭合处

对同一列原电流，把 (3) 的历史换成 $H_{j-1}=\bigcap_{i<j}F_{J_i}$，以 $\sum_{i<j}\delta_i$ 代 $\delta_1$、$P(H_{j-1})$ 代 $h$，证明相同。为估联合下尾可免除除法。在有上述间隔的环上令 $L_j=P(\bigcap_{i\le j}\widehat F_i)$、$\rho_j=P(\widehat F_j)$。逐步用混合，有

$$
 L_k\le \prod_{i=1}^k\rho_i+
           \sum_{j=2}^k\eta_j\prod_{i=j+1}^k\rho_i,\qquad
 \rho_i\le p_{J_i}+\delta_i .                                       \tag{4}
$$

这个递推也适用于各局部环上任取的 $[0,1]$ 值函数，以其均值代 $\rho_i$，用层集积分即可。由此得到一条真正的总量下尾。设留下的 $k$ 个中环各有 $a_i\in[\theta,\theta+C_0]$，$\theta>0,C_0$ 固定，且远端与保护误差足够小。则存在与 $k$ 无关的 $\gamma,c>0$ 使

$$
 P\!\left(\sum_{i=1}^k X_{J_i}<\gamma k\right)\le C e^{-ck}.        \tag{5}
$$

确实，各个 $S_i=\mathbf1_{\widehat F_i^c}$ 的成功率至少为 $\pi>0$，成功贡献至少 $c_\theta>0$。在 (4) 中用 $e^{-S_i}$，各均值至多 $\rho=1-(1-e^{-1})\pi<1$。连续保留的内半径至少按 $m_{i+1}\ge m_i^D$ 增长，故 $\eta_j\le C D^{-(j-2)/2}$。两个几何序列的卷积至多 $C e^{-c_1 k}$（底数相等时吸收因子 $k$）。对 $e^{-\sum S_i}$ 用 Markov 并选充分小的 $\gamma$ 即得 (5)。对原宽环而言，每一个丢入保护间隔的 $\log B$ 增量仍须收费。

若要直接沿指定的少访硬阈值递推，第一条欠缺的条件估计是下面的相对下界。对无需幂次间隔的固定增量环，所求为固定 $p,\tau>0$，使已有的少访历史 $H$ 满足

$$
             P(H\cap\{X_{\rm next}\ge\tau\})\ \ge\ p\,P(H).          \tag{6}
$$

只控制历段全败的 (6) 可估无一成功。要对总加权访问偏少用指数矩，还需对相应的成功/失败记录或负指数加权历史有同样的估计。在完全相邻的两段，少访读取的是完整根簇，连到某个内环点的路径可出环再回来。条件化还把原先独立的两份根簇按共同未访问的位置重加权。即使改为揭露内球的电流键，外图也继承切口上的奇偶源集和内侧连通关系。给定一个已访问点的换源和针对局部支撑的绝对混合均未给出 (6) 的相对误差。后续对负指数历史保留了真实未命中概率，能按全部 $a=\log(B_b/B_m)$ 推出带振幅费用的下尾。[未命中条件律](target-avoidance.md) · [完整多环预算](annulus-budget.md)

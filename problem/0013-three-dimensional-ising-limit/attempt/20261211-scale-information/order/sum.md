# 由分歧簇的访块数到正相三维磁化率

ising-04，Lacia。原格是 [#13](../../../problem.md) 的三维最近邻、单位耦合、精确临界、零场、无限体积自由态。沿用 [连通块集 (1)](animal.md)、[固定尺度两臂 (1)–(2)](../route.md)、[无场响应 (1)](deficit.md) 所列候选输入。辅助图是同一实际磁切线、同一单位、同一格网的两物理层，正剂量 $t$。$\pi_t$ 表双层自由耗尽，$\pi_{t,+}$ 是共同正磁源 $h\downarrow0$ 的选择，单层均值为 $m_t>0$。用 $Y_J=X_1(\mathbf 1_J)+X_2(\mathbf 1_J)$，$V_J=\int_J X_1X_2$，$D_R=(-R,R)^3$，$I=D_{1/2}$。

## 结论

记 $\Gamma(U_J,W_K)=\operatorname{Cov}_{t,+}(U_J,W_K)$，令
$$
 \begin{aligned}
     \chi_t(R)&=\Gamma(Y_I,Y_{D_R}),&
     T_t(R)&=\Gamma(Y_I,V_{D_R}),&
     B_t(R)&=\Gamma(V_I,V_{D_R}).
 \end{aligned}
$$
各项非负，随 $R\uparrow\infty$ 的极限记为 $\chi_t,T_t,B_t$。平移不变性给全空间热磁积分的两种次序相同，翻号对称化使热热截断与 $\pi_t$ 相同。对任意 $[a,b]\Subset(0,\infty)$，有 $C,A,c>0$ 使对每个 $t\in[a,b]$ 和充分大 $R$，
$$
 \boxed{\quad
    \Gamma(Y_I,Y_{D_{2R}\setminus D_R})
          \le C\Gamma(Y_I,V_{D_{AR}\setminus D_{R/A}})
                         + C e^{-cR^{1/4}} .
       \quad}                                                       \tag{1}
$$
进而对每个 $t\in[a,b]$，允许无穷大，
$$
 \boxed{\qquad
    \chi_t\le C(1+T_t),\qquad
    \chi_t\le C(1+B_t),\qquad B_t+T_t\le C(1+\chi_t).
        \qquad}                                                     \tag{2}
$$
三者均在剂量的正紧段局部可积。用 [无场响应稿](deficit.md) 的记号，$b(t)=P'(t)$，则
$$
 \boxed{\quad
     2\,dm_t=T_t\,dt,\qquad db(t)=B_t\,dt,\qquad
     d[t b(t)]=S_t(0)\,\frac{dt}{t}.
        \quad}                                                      \tag{3}
$$
特别 $V_{\log}(t)=S_t(0)$ 几乎处处成立，无额外奇异测度。$S_t$ 采用 [结构因子 (1)–(4)](../structure.md) 的单位。本页未假定 $\chi_t$ 在每个剂量有限。

## 有限图的根和两种实簇

采用 [连通块集稿](animal.md) 的 $Q_{4N}$ 有限图、粗块 $J_z$、固定块宽 $l$、核心外壳的正磁场和共同鬼点 $\partial$。$n$ 是格宽倒数。磁量和竖键量分别以 $1/(n^3g_n)$ 和 $1/(n^3q_n)$ 对相应自旋及同位积求和。$I$ 按整格胞取近似。有限图截断记作 $\Gamma_n$，省去 $N$。双副本取两个鬼自旋均为正，下文概率除另说外都按此约定。记 $C_i^D$ 为 $D$ 实键中含站 $i$ 的簇，若 $i\notin D$ 则为空。类似地 $C_\partial^E$ 是鬼点的 $E$ 簇。独立赋号给
$$
                   \Gamma_n(\sigma_i,\sigma_u)
                              =2\Pr(u\in C_i^D).                   \tag{4}
$$
确实两个副本自旋差的一半在 $D$ 上等于其簇符号，在 $E$ 上为零。

取 [固定尺度稿](../route.md#一个物理单位上的比较) 允许的 $s=\lfloor\rho n\rfloor$。可使 $\rho<1/10$。记 $A_i$ 为 $C_i^D$ 从 $i$ 到达空间半径 $s$ 的事件，$\mathcal I$ 为 $I$ 中两层站的并。由 [单站臂上盖](local.md#条件上盖与局部改权)，
$$
                \left\|\frac1{n^3g_n}\sum_{i\in\mathcal I}
                              \mathbf 1_{A_i}\right\|_2\le C.      \tag{5}
$$
此处给定鬼自旋为正不妨碍对分区及实键的条件估计。可先使鬼点自由，再给出它属于 $E$，固定共同符号不影响分区及实键。对空间距离为 $d$ 的两站，在各自半径 $\lfloor\min(d,s)/4\rfloor$ 的分离盒应用单站臂上盖，先给出其中一盒外的分区与外外实键，再处理另一盒。故两臂概率至多 $Cq_{1\vee\min(d,s)}$，距离不足四时改常数。按 [滑动幂](local.md#图与量) 对 $i,j$ 求和即得 (5)。

## 先对根簇的质量计数

固定充分大整数 $L$，$N\ge 10L$。取块指标环带
$$
     P_L=\{z:L\le |z|_\infty\le 2L\},\qquad
     P_L^*=\{z:L/2\le |z|_\infty\le 3L\}.
$$
用 $\mathcal J(P)=\bigcup_{z\in P}J_z$，以及 $P_L'$ 表 $P_L$ 增加一圈最大范数邻块。对每一根 $i\in\mathcal I$ 令
$$
      U_i=\{z:C_i^D\cap J_z\ne\varnothing\},\qquad
      W_i(z)=\Pr(z\in U_i,\ C_\partial^E\cap J_z\ne\varnothing).
$$
有
$$
    \Gamma_n(Y_I,Y_{\mathcal J(P_L)})
           \le \frac C{n^3g_n}\sum_{i\in\mathcal I}
                                      E\,|U_i\cap P_L'|.           \tag{6}
$$
对 $u\in J_z$，$z\in P_L$，若 $u\in C_i^D$，则根簇曾碰到 $J_z$ 连同一圈邻块的并，且 $u$ 自身须出半径 $s$ 的臂。前一事件只读并集的内边界和外侧，故给定 $u$ 的 $s$ 盒外记录时已经确定。后者条件概率至多 $C g_n$。对 $u$ 求和时每块有 $2(nl_n)^3$ 个站，$l_n=\lfloor nl\rfloor/n$，$l$ 固定。按 (4) 计入两个磁量的归一，得到 (6)。这一步保留了根簇实际所占格站数的正确单位。

若 $U_i\cap P_L^*$ 的某一最近邻连通分量碰到 $P_L'$，则它至少有 $L/3$ 个站。因为从该处沿 $D$ 实路径回到 $i$，块指标只能停留或走最近邻，离开 $P_L^*$ 前已经过这一数量的不同块。$D$ 实路径不能借鬼点跳跃。按 [连通块集 (1)](animal.md)，除去一个概率至多 $C e^{-c L^{1/4}}$ 的事件 $\mathcal E_L$，每一枚这样的分量至少一半的块被 $C_\partial^E$ 同时碰到。确实，该稿对任意指定起点 $o\in P_L^*$ 的证明不变，壳和坏分量的估计不动，只将其 (3)–(4) 的起点由零换成 $o$。对 $O(L^3)$ 个起点及所有 $k\ge L/3$ 求和即可，$\mathcal E_L$ 与根 $i$ 的选择无关。于是
$$
        E\,|U_i\cap P_L'|
             \le 2\sum_{z\in P_L^*}W_i(z)
                         + C L^3 E(\mathbf 1_{A_i}\mathbf 1_{\mathcal E_L}).
$$
根簇碰到 $P_L'$ 必已出臂，故最后一项可保留 $A_i$。用 (5) 和 Cauchy 在对根求和后控制例外，得
$$
    \Gamma_n(Y_I,Y_{\mathcal J(P_L)})
       \le \frac C{n^3g_n}\sum_{i\in\mathcal I}
                  \sum_{z\in P_L^*} W_i(z)+C e^{-c L^{1/4}}.      \tag{7}
$$
此处未用给定有号边界下的分歧臂估计。

## 将同访换成热磁截断

令 $Y_p^\circ=\sigma_{p,1}\sigma_{p,2}$，$p$ 用格站坐标，$d(p,J_z)$ 是到相应空间块的格距离。设
$$
              \widetilde P_L=\{z:L/4\le |z|_\infty\le 4L\}.
$$
对 $P_L^*$ 中每一块，
$$
 \begin{aligned}
    W_i(z)
       &\le C g_n e^{-cL}+
              \frac C{n^3q_n}
                  \sum_{p\in\mathcal J(\widetilde P_L)}
                   e^{-c d(p,J_z)/n}
                                  \Gamma_n(\sigma_i,Y_p^\circ).
 \end{aligned}                                                      \tag{8}
$$
求和按空间位置，不按物理层重复。为证 (8)，先解除两鬼自旋的钉正。此时同访事件必须有 $\partial\in E$，故其概率恰为 $W_i(z)/2$。在单份自由鬼图上，
$$
    \operatorname{Cov}(\sigma_i\sigma_\partial,Y_p^\circ)
                                  =\Gamma_n(\sigma_i,Y_p^\circ).
$$
以两个外根 $i,\partial$ 用 [固定尺度稿 (1) 的移点](../route.md#固定步数的两色比较)。具体地，以固定数目的半径 $r$ 小盒覆盖块 $J_z$，其中 $r$ 是该稿取的 $s$ 的固定小倍。对两枚命中小盒，若相近就用同一个半径 $s$ 的盒，否则将一个中心向另一个逐步移动。每步若另一根绕不开待移盒的固定扩大，则两根已同碰某一 $s$ 盒。若能绕开，用一色臂比较移动。至多 $O(1+l/\rho)$ 步即可。所以 $W_i(z)$ 由固定倍数的若干同碰半径 $Ks$ 盒的概率和上盖，中心均距 $J_z$ 至多 $C s$。常数可依赖已经固定的 $l,\rho$。

对这些中心应用 [固定尺度稿 (2)](../route.md#从坏中心跳到可用中心)，取该稿的步数 $m'=\lfloor c_0 L\rfloor$，$c_0>0$ 充分小。所有所需放大盒在 $\mathcal J(\widetilde P_L)$ 内，竖键完整同强，均不含鬼边。该稿的剩余上盖可取 $M=C g_n$，因为只需根 $i$ 的出臂，另一根是鬼点。其主项用 $\lambda u_s^2\asymp n^3 q_n$，便得 (8)。每一位置 $p$ 的指数权对 $z$ 求和有共同上盖，故由 (7)
$$
       \Gamma_n(Y_I,Y_{\mathcal J(P_L)})
            \le C \Gamma_n(Y_I,V_{\mathcal J(\widetilde P_L)})
                               + C e^{-c L^{1/4}}.                  \tag{9}
$$
根的臂上盖和 (5) 各用一次，均未把鬼点当作一枚需要 $g_n$ 归一的磁标。

## 由外壳选出正相

固定 $t$，同时送 $n,N\to\infty$。在所有固定局部窗上，翻号偶磁矩收敛到 $\pi_t$ 的值，由 [局部偶矩](../phase.md#两侧极限) 和 [可微性](smooth.md)。带固定枚数 $V$ 因子的同样结论可用 [分片逼近 (6)](../phase.md#反向检测)。补充说明，$V_J$ 的任意固定阶偶矩有界，可在局部增加竖键剂量，按 [钉面上盖 (2)](../wall.md) 控制指数矩，再用 GKS 的未截断矩非负。分片量的高矩也可用 Wick，按同层核平方可积和异层有界估计。在分片的每层中同一空间变量都只出现一次，每一配对图对变量的次数至多二。用二点核对应的 Hilbert–Schmidt 范数控制各长度至少二的圈和各条链，同一变量的物理异层配对用异层核上盖即可。片平均是 $L^2$ 收缩。因此分片误差的一次控制及高矩上盖足以传递固定混合矩。窗边的格胞取整也由同样的局部可积核上盖处理。

令 $Z_K$ 为 $Q_K$ 全部块的 $M_z$ 的算术平均，先固定 $K$ 送 $n,N\to\infty$，再送 $K\to\infty$。则
$$
                 \lim_{K\to\infty}\limsup_{n,N\to\infty}
                                    E\,(Z_K-m_t)^2=0.              \tag{10}
$$
先由局部偶矩和 [正相的二次收敛](deficit.md#远距平台) 得到 $|Z_K|\to m_t$ 依概率成立。确实在 $\pi_t$ 的翻号分解中大盒均值趋向两点，固定高矩由单位窗分块和 Jensen 一致控制。另一方面，在单份普通 FK 中，按 [包络 (3) 和外壳接鬼](animal.md#外壳接鬼和低磁化块) 用于整个 $Q_K$，以趋一概率鬼簇在 $Z_K$ 上的权至少为 $(1-\eta)(1-\epsilon)m_t$。把未接鬼的全部实簇同时翻号，得同分布的 $Z'_K$，二者之和为两倍鬼簇权。因为 $|Z_K|,|Z'_K|$ 均趋于 $m_t$，该正下盖排除了负号。用四次上盖即可得 (10)。

对任意翻号奇的局部读数 $H$，为磁窗和竖键窗的固定乘积，$H Z_K$ 为翻号偶。按 (10) 和 Cauchy，将 $E H$ 换成 $E(H Z_K)/m_t$ 的误差在上述次序下趋零。固定 $K$ 的偶矩极限可按 $\pi_{t,+}$ 计算，送 $K\to\infty$ 时其 $Z_K\to m_t$ 二次收敛。故 $E H\to E_{t,+}H$。由此 (9) 的两边都可按固定 $L$ 传到 $\pi_{t,+}$。

取 $L$ 为 $R/l$ 的适当相邻二幂档，用固定数目的 $P_L$ 覆盖 $D_{2R}\setminus D_R$。所有右边的 $\widetilde P_L$ 均在 $D_{AR}\setminus D_{R/A}$ 中，$A$ 取固定大数。这里块中心半径与实际位置的差至多一个块宽，可多用左右各一档。由非负截断得到 (1)。

## 全空间积分

对二幂半径求和，右边环带的重数有共同上盖，近端用局部矩界。故对充分大 $R$ 有
$$
                    \chi_t(R)\le C\{1+T_t(A'R)\}.                 \tag{11}
$$
另有对任意固定 $d\ge1$ 的比较
$$
     \chi_t(dR)\le C_d\chi_t(R),\qquad
     T_t(dR)\le C_d\sqrt{\chi_t(R)B_t(R)} .                         \tag{12}
$$
确实，把 $I$ 的整单位平移铺在 $D_R$ 内，至少有 $cR^3$ 个完整单位窗。每个平移后的二端测试立方都含于 $D_{(d+2)R}$。用平移不变和非负截断，
$$
     cR^3 T_t(dR)\le
                    \Gamma(Y_{D_R},V_{D_{(d+2)R}}).
$$
对右端用 Cauchy。两枚大盒可各切成有界数目的边长至多 $R/3$ 的小盒。任一小盒的磁量方差至多 $C R^3\chi_t(R)$，竖键量至多 $C R^3B_t(R)$。这是再用单位窗覆盖小盒，第二端小盒含于每个单位窗中心半宽 $R$ 的立方得到。均方三角不等式给 (12) 第二式，两端都换磁量即得第一式。不需要对交叉截断假设逐点正谱。

由 (11)–(12) 有 $\chi_t(R)\le C(1+B_t(R))$，送 $R\to\infty$ 得 (2) 前两式。最后一式使用 [正磁源稿的远截断上盖](response.md#其余二阶导) 后令 $h\downarrow0$，近端用局部矩。由 [无场响应稿 (1)](deficit.md)，$T_t,B_t$ 局部可积，故 $\chi_t$ 亦然。特别
$$
               \int_a^b \chi_t\,dt
                    \le C_{a,b}\big[b-a+m_b-m_a\big].
$$
同一常数也可用于其任一子段，右端改用相应的两个端点。

## 零磁源的剂量测度

在共同磁源 $h>0$ 下，$F(t,h)$ 表双层压强。[正磁源稿 (1)](response.md) 及 GHS 给
$$
             0\le F_{th}(t,h)\le C F_{hh}(t,h)\le C\chi_t
                                  \qquad(0<h\le1).
$$
$\chi_t$ 为 [有限磁化率稿](regular.md) 中识别的极限。对每个 $\chi_t<\infty$ 的 $t$，固定距离内的热磁截断随 $h\downarrow0$ 趋于 $\pi_{t,+}$ 的相应值。远处以该点零磁源正相的磁截断乘常数上盖，先按正磁源下逐项 GHS 比较，再以 GHS 去掉正磁源。由此 $F_{th}(t,h)\to T_t$。对剂量使用上式的可积上盖并令 $h\downarrow0$，因 $F_h(t,h)\to 2m_t$，得到 $2dm_t=T_t\,dt$。再由 [无场响应稿 (1)](deficit.md)
$$
           0\le db-B_t\,dt\le d(m_t^2)-m_tT_t\,dt=0.
$$
因此 (3) 成立，连同前述 [结构因子定义](../structure.md) 给出最后的乘积公式。

**边界。** 结论针对同一实际切线的同格同单位双层。未由局部可积性声称每个 $t$ 的三维磁化率有限，也未得到原态全律唯一。

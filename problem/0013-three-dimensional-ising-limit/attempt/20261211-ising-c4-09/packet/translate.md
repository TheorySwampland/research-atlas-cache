# 同一紧支探针的有限个分离平移

Lacia，ising-09。加强[有限阶判据 (1)](jet.md)。除该稿的[有限速度][speed]和[首次退出][exit]等候选前提外，只用[分离磁标的传递][point]和[带一条远腿的固定阶磁矩][odd]。**单向符号仍待证。** 下列检验中只有模板份数和 Taylor 阶数有固定上盖，位移表仍可数无限，最高阶没有显式数值。

## 判据

固定任一非负光滑概率窗 $p$，支在最大范数单位球内。用这同一枚 $p$ 将所有实际切线归一为方差一，写 $T_r X$ 为空间伸缩后的归一场。可另换一枚固定非负非零归一窗，证明不变。令 $2m\ge2$ 不小于[有限磁矩速度 (1)][speed]所用有限表的最高阶。置 $z_0=0$，取
$$
       w_{\mathbf z}=\sum_{i=1}^n\tau_{z_i}p,\quad
       1\le n\le 2m,\qquad z_i\in\mathbb Q^3,\qquad
        |z_i-z_l|_\infty>3\quad(0\le i<l\le n).
$$
则在上述输入下
$$
 \boxed{\begin{gathered}
         \text{Comparator C}\\
          \Longleftrightarrow\\
   \displaystyle
    \limsup_{s\downarrow0}
       \frac{b_X(s w_{\mathbf z})[p]-
                          b_{T_k X}(s w_{\mathbf z})[p]}
                          {s^{2m}}\le0\\
    \text{对每个实际 }X,\quad k=2,3,\quad\text{每张上述位移表}.
 \end{gathered}}                                                    \tag{1}
$$
统一反向也成立。源和探针全用同一个尺度、形状及取向，源中各份权重相同。检验时不需要沿轨道先确认二点尺度律。若不使用有限速度输入，改为要求每个 $m\ge1$ 的条件。

## 这些读数如何检出非固定轨道

写 $q_{j,X}(w)=[s^{2j+1}]Q_X(sw)$，令
$$
    a_{j,\mathbf z}(X)=[s^{2j}]b_X(s w_{\mathbf z})[p]
                         =Dq_{j,X}(w_{\mathbf z})[p],
                          \qquad 1\le j\le m.
$$
这些读数随场及位移连续，由[同点迹稿 (2)–(3)][trace]对局部磁泛函的传递及 Wick 上盖。以下先证
$$
 \boxed{\quad
   \text{若 } a_{j,\mathbf z}(T_r X)\text{ 对全部上述 }j,\mathbf z
       \text{ 均与 }r>0\text{ 无关，则 }X\text{ 对全部伸缩不动。}
 \quad}                                                             \tag{2}
$$
只在已经确认**各个系数取等**时由有理位移延至实位移，不对 (1) 的首项符号直接取稠密极限。

取 $Y=T_u X$，$u>0$ 任意。记 $T_r Z=d_Z(r)Z(r\,\cdot)$，$d_Z(r)>0$。同一轨道相隔定倍，$d_X(r)/d_Y(r)$ 有统一正上下界，因原场二点在定倍距离上双向可比，且 $p$ 非负。沿同一列 $r\downarrow0$ 令该比值趋于 $\lambda>0$。若 $S_r w(x)=r^{-3}w(x/r)$，则
$$
        q_{j,T_r Z}(w)= d_Z(r)^{2j} q_{j,Z}(S_r w).                 \tag{3}
$$
这是远腿单位归一的换算。等式对任意固定实际场成立，无需预设 $d_Z$ 是幂。

令 $B_{j,Z}=D^{2j+1}Q_Z(0)$。对 $2j$ 枚互异平移并使它们与原点满足上述间隔，按子集 $I$ 作差，有
$$
       \sum_{I\subseteq\{1,\ldots,2j\}}(-1)^{2j-|I|}
          a_{j,\mathbf z_I}(Z)
             = B_{j,Z}(p,\tau_{z_1}p,\ldots,\tau_{z_{2j}}p).       \tag{4}
$$
空子集的值定义为零。右侧不多出阶乘，因为单方向 Taylor 系数中本有 $(2j)!$ 分母。各子集均是允许的等权表。

任取互异的 $x_0,\ldots,x_{2j}$。用 $z_i=(x_i-x_0)/r$，小 $r$ 时全部间隔成立。将 (4) 用于 $T_r X,T_r Y$，左边由假定相等。由 (3) 及平移不变性，若 $p_{r,x}=\tau_x S_r p$，则
$$
      B_{j,Y}(p_{r,x_0},\ldots,p_{r,x_{2j}})
       =\left(\frac{d_X(r)}{d_Y(r)}\right)^{2j}
          B_{j,X}(p_{r,x_0},\ldots,p_{r,x_{2j}}).
$$
送 $r\downarrow0$ 得互异点上的核取等至系数 $\lambda^{2j}$，对全部 $j$ 用同一 $\lambda$。具体地，$B_j$ 是带一条远腿的原始磁矩和其余普通矩按分区的有限线性组合，见[固定点组 (4) 及证明][odd]。分离点有连续核，且每项由留一枚不配对的标、其余二点配对之和上盖。固定紧域上每个二点奇异度至多 $C|x-y|^{-2\beta}$，每槽只用一次，故局部可积，无额外对角分布。也可先将上式用分离支撑的各 $x_i$ 积分，再按 Wick 去对角。于是对一切紧支光滑窗
$$
                      q_{j,Y}=\lambda^{2j}q_{j,X}
                               =q_{j,\lambda X}.
$$
按[有限阶取迹](jet.md#有限阶足以识别不动轨道)，$Y$ 与 $\lambda X$ 至 $2m$ 阶的矩均同。方差一给 $\lambda=1$。因 $u$ 任意，整条轨道上的有限速度表已不变，应用[同一节][finite]中将速度上盖传至单条轨道的论证，得 $X$ 不动。若使用所有 $m$，直接由全部磁矩确定律。证毕 (2)。

## 先出现差的那一阶

现在用 (1)。在任一伸缩轨道上，若所有 $i<j$ 的上述读数都沿轨道恒定，则所有位移表同时有
$$
        a_{j,\mathbf z}(T_{kr}X)\ge a_{j,\mathbf z}(T_r X)
                          \qquad(k=2,3,\ r>0).                     \tag{5}
$$
这是在每一份固定表和固定 $r$ 上先扣除恰为零的低阶差。低阶不恒定时不作此步。利用非负整数组合 $l\log2+n\log3$ 在充分远的正半轴任意稠密，(5) 的每个读数沿全轨道的正、负端分别收敛到上、下确界，证明见[有限阶稿](jet.md#首个有变化的系数)。

在非空极小紧不变集上，先对 $j=1$ 用正端极限使其全部读数为常数，再用 (5) 归纳到 $m$。故每个非空紧不变集都包含不动点，由 (2)。将位移表列成 $\mathbf z_1,\mathbf z_2,\ldots$。在不动点紧集上依次最大化
$$
              d_j(Z)=\sum_{i\ge1}2^{-i}
                              \arctan a_{j,\mathbf z_i}(Z),
                          \qquad j=1,\ldots,m .
$$
使用[端点与首次退出](jet.md#端点与首次退出)的同一证明。若从依次最大化的点 $P$ 发生首次退出，负端集合内的一枚不动点由 07 端局部长度、记忆和单射必等于 $P$。正端也有不动点 $P'$。出轨非固定，由 (2) 有首个发生变化的阶 $j$，此时 (5) 给出 $d_i(P')=d_i(P)$ 对 $i<j$ 成立而 $d_j(P')>d_j(P)$，矛盾。可数多阶版本取逐次最大化后的嵌套紧集的交，首个变化阶仍有限。反向以极小化代替极大化。于是得单点性及[完整 C 的归约][unit]。

在 C 失败的反设下，(1) 给出一个有限模板见证，差的首个非零系数严格为正。使用统一反向版也会得到一个严格为负的见证。两个见证不保证在同一条切线、同一个倍率或同一阶出现。这里没有把位移表也缩减到先验给定的有限张。

[speed]: ../../20261211-conformal-locality/choice/variation/speed.md
[exit]: ../../20261211-ising-c4-10-replica-coupling/hinge/exit.md
[trace]: ../../20261211-tangent-uniqueness/transport/charge.md
[point]: ../../20261211-tangent-uniqueness/field/point-zero.md
[odd]: ../../20261211-ising-kac-fold/extremal/point.md
[finite]: jet.md#有限阶足以识别不动轨道
[unit]: https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md

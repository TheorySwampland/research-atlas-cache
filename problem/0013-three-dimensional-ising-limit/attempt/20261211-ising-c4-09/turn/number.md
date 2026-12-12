# 任意排名靠近首根时，能切出的近临界窗有多少

ising-max-09 子任务，Lacia。候选，采用[整组法向 (1)–(6)](trace.md)的实际磁切线、尺度单位和版本。体窗非负、有界、紧支，各次试验之间不需要共同上界、共同支撑或任何共同幂和上盖。与 01 [反向分配 (4)][packet]（`f14edbaa`）的区别在于这里估计**份数**且允许先固定分配阈值再把谱顶宽度送到零。一般铁磁图上的 [完全图 (7)][opposite]（`4bd22e4e`）不具备所用的三维局部输入。

## 主张

$Z$ 任取题定三维临界磁切线的正常数倍。取任一 $0<\kappa<1$，$F_Z(f)=1$。令 $N_\delta(f)$ 为 $\lambda_{j,Z}(f)\ge1-\delta$ 的排名数。令 $P_\kappa(f)$ 为可从 $f$ 中切出 $F_Z\ge1-\kappa$ 的互不交可测限制窗的最大份数，互不交按 $f\,dx$ 零集理解。则有
$$
  \boxed{\qquad
     \limsup_{\delta\downarrow0}\ \sup_{Z,f}
             \frac{N_\delta(f)}{P_\kappa(f)}\le 1 .
         \qquad}                                                   \tag{1}
$$
以下的最小半径选球本身即给出足够多份，不要求每份占有统一的原质量。若要求各限制窗相隔正距，先用稍小的 $\kappa$，再对有限份分别作内紧逼近即可。若要在 $f$ 还光滑时改取光滑子窗，各紧集周围可选互不交开邻域，再乘光滑非负截断。

例如对固定 $j$，若 $\lambda_j(f_i)/F(f_i)\to1$，则能切出 $j$ 份，各自首根倒数除以整窗的首根倒数趋一。这一步使用了整数性。对 $j_i\to\infty$，(1) 只给至少 $(1-o(1))j_i$ 份。若另知一个统一的 $F_Z\le F_W$，则这些份在 $W$ 侧也都有同一下盖。跨场计数另见末节。

## 从小到大选取

以下 $F=F_Z$，$\mu=\mu_{f,\delta}$ 为[整组近顶法向 (1)](trace.md)。在 $f_1=f$ 上开始，若 $F(f_i)\ge1-\kappa$，选所有满足
$$
             F(f_i\mathbf1_{Q_{r_i}(o_i)})\ge1-\kappa
$$
的半径中最小的 $r_i$，记 $a_i=f_i\mathbf1_{Q_{r_i}(o_i)}$，置 $f_{i+1}=f_i-a_i$。于是
$$
      r_1\le r_2\le\cdots,\qquad
      F(f_i\mathbf1_{Q_b(x)})<1-\kappa
                              \quad(0<b<r_i,\ x\in\mathbb R^3).
                                                                    \tag{2}
$$
每一行最小半径为正且取得，因支撑紧、有界密度、二点核局部可积及首根连续。该行的 $G(f,f)$ 有限，任一份 $G(a_i,a_i)\ge2(1-\kappa)^2$，由 Lee–Yang 乘积，且各份间的二点非负。因此选择有限步后停止。记份数为 $m$，$f_{m+1}$ 的首根倒数小于 $1-\kappa$。各份**支撑所用的盒可以重叠**，参与计数的实际源不重叠。圆球中心可以重复，以下用 $d(x,y)=|x-y|_\infty$。

下面给 $\mu$ 的总量上盖。固定 $T\ge100$，再取 $\Lambda\ge1000 T$。常数 $C_\kappa,\theta>0$ 采用[整组法向 (2)](trace.md)的跨壳估计，$C_{\kappa,T}$ 可以依赖 $T$，均不依赖 $m$。目标为
$$
 \boxed{\quad
 \mu(\mathbb R^3)\le m\left[1+o_{\delta\downarrow0}(1)
                  + C_\kappa T^{-\theta}
                  + C_{\kappa,T}\Lambda^{-\theta}
                  + C_\kappa\sqrt\delta\right] .
      \quad}                                                       \tag{3}
$$
小量允许依赖 $\kappa,T,\Lambda$。于是先送 $\delta\downarrow0$，再送 $\Lambda\to\infty$，最后送 $T\to\infty$，由 $m\le P_\kappa$ 得 (1)。

## 归给第一次覆盖的盒

取 $U_i=Q_{\Lambda r_i}(o_i)$。在 $\bigcup U_i$ 外，令 $B=f_{m+1}$，并从 $B$ 中删去各半径选在 $[\Lambda r_i/2,\Lambda r_i]$ 内的同心球，剩下 $u$。按[选切面](trace.md#穿过一张圆壳的代价)使 $G(u,B-u)\le C m$。每个 $a_i$ 与 $u$ 在 $o_i$ 处内外分离，故
$$
      K_B(u,f-B)=\sum_i K_B(u,a_i)\le C_\kappa m\Lambda^{-\theta}.
$$
外部所有 $f$ 都在 $u$ 中。[整组法向 (2)](trace.md)给外部质量至多 $C_\kappa m(\Lambda^{-\theta}+\sqrt\delta)$。

在并集内令 $i=i(x)$ 为第一个有 $x\in U_i$ 的下标，置
$$
       d_x=\min_{j<i} d(x,o_j),\qquad \min\varnothing=\infty .
$$
每个 $j<i$ 皆有 $d(x,o_j)>\Lambda r_j$。若 $d_x\ge r_i/(100T)$，则 $Q_{r_i/(300T)}(x)$ 不碰任何早先的实际源，因距 $Q_{r_j}(o_j)$ 至少 $(1-1/\Lambda)d_x$。由 (2)，整窗在该小盒上的首根倒数有余量 $\kappa$。对每个 $i$ 已分到的这些点，它们在 $Q_{\Lambda r_i}(o_i)$ 内，故[整组法向 (3)](trace.md)给每个 $i$ 的质量至多 $1+o(1)$。这是 (3) 里首项的全部费用。

余下只数 $d_x<r_i/(100T)$ 的点。令 $D$ 是满足 $D\le d_x<2D$ 的二幂数。于是
$$
                  r_i>100TD .
$$
对任一这样的点，以它为心在 $T D$ 附近取固定大小倍数的盒，在其中用 $B$ 为 $f_i$ 的限制便有首根余量。早先的每个盒 $Q_{r_j}(o_j)$ 若碰到 $Q_{2TD}(x)$，则
$$
          D\le d(x,o_j)\le 3TD,\qquad
                        r_j\le3TD/\Lambda.                        \tag{4}
$$
余点带有任意小的 $D$，不能每个 $i$ 的每个小尺度都付一次固定费用。下面的分组用全部中心的几何，不用各份质量。

## 同一量级出现两枚分开的中心

先取 $Q_{64D}(x)$ 含有一对中心、两者距离至少 $D/64$ 的点。对给定 $D$ 用边长 $D/64$ 的半开立方格分组。**全部非空组的数目不超过 $C m$**，这里跨所有二幂 $D$ 求和。证明如下。

从有限个中心的不同位置组成的集合 $S$ 出发。对 $D=2^k$ 作嵌套网 $S_k$，尺度充分小时取 $S$，每次在 $S_{k-1}$ 内取极大 $D/1024$ 分离子集。于是每个位置到 $S_k$ 距离至多 $D/512$。一枚被计入的格子附近有两枚不同的 $S_k$ 点，皆在离该格 $65D$ 以内。至多一个留在 $S_{k+18}$，其分隔距已达 $256D$。每个 $S_k\setminus S_{k+18}$ 的点在这一档只能对应至多固定数目的格子。于是总数至多
$$
              C\sum_k(\# S_k-\# S_{k+18})\le C' m .
$$

每个非空组任选一枚代表 $x$，用其 $i=i(x)$。令 $B=f_i\mathbf1_{Q_{TD}(x)}$，$u$ 为其在半宽介于 $D/8$ 与 $D/4$ 的同心小盒内的限制，选切面使 $G(u,B-u)\le C$。由 (4) 及 $\Lambda\ge1000T$，此小盒内没有早先的源，故 $u$ 是全窗在小盒上的限制，覆盖整组。$f-B$ 分成 $f_i$ 的盒外部分与全部早先源。中心距超过 $3 T D$ 的早先源也都在 $Q_{TD}(x)$ 外，合并后只算一份首根倒数至多一的远窗。其余早先源按 (4) 逐个付费。由[整组法向 (2)](trace.md)本组质量至多
$$
       C_\kappa\left[
         T^{-\theta}+\sqrt\delta+
                \sum_{j<i:\ d(x,o_j)\le3TD}(r_j/D)^\theta
                \right].                                          \tag{5}
$$
每个 $j$ 和每个 $D$ 只有 $C_T$ 个格子能收到这一项，又有 $D\ge \Lambda r_j/(3T)$。对 $D$ 作几何求和，每个 $j$ 的总费用至多 $C_{\kappa,T}\Lambda^{-\theta}$。

## 只有一团中心时合并整个半径段

剩余点满足 $Q_{64D}(x)$ 内所有中心的直径小于 $D/64$。记该位置集合为 $C\subset S$，非空，因最近的早先中心在场。取一枚代表 $p_C\in C$，对相同 $C$ 固定。则
$$
 \operatorname{diam}C<D/64,\qquad
 \operatorname{dist}(C,S\setminus C)>60D,\qquad
                    0.9D\le d(x,p_C)\le 2.1D .                   \tag{6}
$$
所有可能的 $C$ 两两不交或互为包含。确实若相交，按两份 $D$ 的大小排序，较小者的全团直径都小于另一团到外面的距离。这样的非空集合族在 $\# S$ 个点上大小至多 $2\# S-1$，补上单点与全集后数树中至少两叉的节点即可。

对每个 $C$，再按整数 $\#\{j:o_j\in C,\ r_j\le D\}$ 分组。新增的组数合计至多 $m$。确实同一团中每相邻两组之间至少有一个下标的半径位于两档之间。对同一个位置，包含它的不同团的 $D$ 范围严格分离，由 (6) 的前两项即可，故同一个下标不会支付两次。每个非空组的 $D$ 有最小值 $D_0$ 与最大值 $D_1$，因为 $0<\Lambda\min_j r_j\le d_x$，且 $d_x$ 受有限中心表和 $\max r_i$ 上盖。记达到两端的点为 $x_0,x_1$，分别取其分配下标 $i_0,i_1$。此处不假设 $i_0\le i_1$。

令 $B=f_{i_1}\mathbf1_{Q_{T D_1}(p_C)}$，按 $r_{i_1}>100T D_1$ 和 (2) 有统一余量。考察 $j<i_1$ 的各份。

* 若 $o_j\in C$，$x_1$ 不在较早的 $U_j$，所以 $r_j<3D_1/\Lambda<D_1$。按分组这些半径必已不超过 $D_0$。这使 $j<i_0$，因为 $r_{i_0}>100TD_0$ 且半径非减。再用 $x_0$ 不在 $U_j$ 得 $r_j<3D_0/\Lambda$。由 (6)，整个 $a_j$ 在 $Q_{D_0/8}(p_C)$ 内。
* 若 $o_j\notin C$，则中心距 $p_C$ 超过 $60D_1$。距离不超过 $3T D_1$ 时由 $x_1$ 得 $r_j\le4TD_1/\Lambda$，整个源在 $Q_{32D_1}(p_C)$ 外。距离更大的与 $f_{i_1}$ 的盒外部分合为一份 $Q_{TD_1}(p_C)$ 外的远窗，仍只需 $x_1$ 给 $r_j<d(x_1,o_j)/\Lambda$。

在 $B$ 中取同心环带 $u$，内半径在 $[D_0/4,D_0/2]$，外半径在 $[4D_1,8D_1]$，两壁费用之和至多 $C$。上述检查使 $u$ 为原窗在该环带上的限制，覆盖整组。跨越整段只有两条新切面，故 [整组法向 (2)](trace.md)给本组质量至多
$$
 C_\kappa\left[
      T^{-\theta}+\sqrt\delta
       +\sum_{j<i_1:\ o_j\in C}(r_j/D_0)^\theta
       +\sum_{\substack{j<i_1:\ o_j\notin C\\
                     d(o_j,p_C)\le3T D_1}}(r_j/D_1)^\theta
              \right] .                                          \tag{7}
$$
此处对每个内洞直接以 $o_j$ 为心应用跨壳界，$u$ 离它至少 $D_0/5$。外洞同理至少相隔 $D_1$。对整份远窗用 $p_C$ 为心，$T/8\ge8$。所有窗的首根倒数都不超过一。

对每个固定下标 $j$，内洞在同一 $D_0$ 档至多出现一次，因同档的各团相隔，且相同 $C,D_0$ 只对应一组。按 $D_0>\Lambda r_j/3$ 求和即可。外洞在同一 $D_1$ 档至多出现 $C_T$ 次，由 (6) 的分隔和距离上盖得到，按 $D_1\ge \Lambda r_j/(4T)$ 求和即可。故 (7) 中两份和合计至多 $C_{\kappa,T}m\Lambda^{-\theta}$。连同 (5)、外部及每个 $U_i$ 的首份费用，得到 (3)。

## 传到两场的计数

令 $Z,W$ 为两条实际磁切线的正倍数，所有非负光滑体窗有 $F_Z\le F_W$，并有 $F_W(f)\le1$。允许场对变化。若 $\lambda_{j,Z}(f)\ge1-\delta$，则
$$
         \boxed{\qquad
         \#\{l:\lambda_{l,W}(f)\ge 1-\epsilon\}
                  \ge (1-o_{\delta\downarrow0}(1)) j
                      \qquad(0<\epsilon<1\text{ 固定}).\qquad}     \tag{8}
$$
确实对 $Z$ 应用 (1) 于 $f/F_Z(f)$，取 $\kappa<\epsilon/4$，每份在两场都至少有 $(1-\kappa)(1-\delta)$ 的首根倒数。$F$ 序对限制窗逐行磨光即可。用 [01 对称分块 (1)][opposite]，这 $m$ 份使 $W$ 的第 $m$ 枚倒根至少为
$$
       \frac{a_0 F_W(f)}{2F_W(f)-a_0}
                        \ge\frac{a_0}{2-a_0},\qquad
                            a_0=(1-\kappa)(1-\delta).
$$
这就给出 (8)。对 $j$ 有统一上界时，充分小的 $\delta$ 给出同一个 $j$ 的结论。

在[截顶稿](tilt.md)的首根单位 $a=M(1)=1$ 下，若某个固定 $c>1$ 有 $M(c)=c$，则每条相应的极值列定标到 $F_Y(f)=1$ 后必有
$$
    j\to\infty,\qquad \lambda_{j,X}(f)\to1,\qquad
    \lambda_{j,Y}(f)\to1/c,\qquad
    \frac1j\#\{l:\lambda_{l,Y}(f)\ge1-\epsilon\}\to1
                               \quad(0<\epsilon<1-1/c).
$$
最后的上盖只因目标排名已在阈值下方。这排除固定排名和任何有固定比例排名短缺的机制。它未排除 $j-1$ 枚都在顶端附近而只差一枚的情形，也没有证明 [01 反向分配 (4)][packet] 所要求的线性宽度，更未得到 Comparator C。

[packet]: ../../20261211-c4-01-dilation-order/covariance/packet.md
[opposite]: ../../20261211-c4-01-dilation-order/covariance/opposite.md

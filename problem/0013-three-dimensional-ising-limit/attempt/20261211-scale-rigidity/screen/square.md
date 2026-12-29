# 固定方片内的一枚窄窗与自身后验

采用[白报告首项 (1)](detect.md)、[单腿 (1)–(4)](../traceprobe/velocity.md)、[层次配对 (1)–(2)](../mirror/hierarchy.md)及各自的候选输入。固定点选择只用 10 端[首次退出证明](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md)中的停留段，特别用其[单个负向固定点版](../../20261211-ising-c4-10-replica-coupling/plane/ratio.md#退出段只需一个负向聚点固定)。这一步依赖 07 的局部长度、图表和记忆等工作稿。下面不需要在非紧轨道上积分不变测度。

## 同一个符号

在所有实际切线上用 $K_X(1)=1$，置
$$
      \lambda_X=-K_X'(1)/2,\qquad R_X(f)=V(f)-\lambda_X\xi(f).
$$
固定 $D=(-2,2)^2$，一枚非负光滑紧支面概率窗 $\phi$，$\phi_h(x)=h^{-2}\phi(x/h)$。$b$ 只取 $D$ 中的非负光滑紧支函数，$b\le1$。按[精度稿](jet.md)写
$$
 \begin{aligned}
             Y&=\sqrt{t b}\,\xi+W,\\
      A_X(h,b,t)&=E[E[R_X(\phi_h)\mid Y]E[\xi(\phi_h)\mid Y]] .
 \end{aligned}
$$
只须给下列符号就有[完整 C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)，
$$
 \boxed{\quad
  \exists\epsilon\in\{1,-1\}\quad\forall X,b\quad
    \text{存在任意小的 }h>0,\ \text{对该 }h\text{ 存在任意小的 }t>0
                        \text{ 使 }\epsilon A_X(h,b,t)\ge0 .
       \quad}                                                       \tag{1}
$$
两列均可依赖切线和模板，不涉及白报告在原格的收敛速率。反之 C 时 $A$ 恒零。等价地若 C 失败，则对两种方向分别存在 $X,b$，使一切充分小的 $h$ 上，$A$ 在某个 $0<t<t_0(h)$ 区间严格取反向符号。尚未在模型中证明 (1)。

## 二点先定

令 $\delta_X(s)=-sK_X'(s)/(2K_X(s))$。应用[首项 (1)](detect.md)的 $n=1$，再沿 (1) 允许的 $h$ 送零。对离原点有正距的 $b$，单腿混合二点给
$$
         \epsilon\int b(y)
                 (\delta_X(|y|)-\delta_X(1))K_X(|y|)^2\,dy\ge0 .
$$
故 $s\in(1/2,2)$ 时 $\epsilon\delta_X(s)\ge\epsilon\delta_X(1)$。对 $\sigma_{\log s}X$ 用 $1/s$ 反向，取等。对全部轨道这样做，故
$$
          K_X(r)=r^{-2\lambda_X}\quad(r>0),\qquad
                         \lambda_{\sigma_u X}=\lambda_X .          \tag{2}
$$
这里 (2) 是从候选判据推出的切线二点结论，没有给原格加纯幂前提。

## 最先可能变化的阶

对偶数 $m\ge4$，以 $U_m$ 表通常有号的磁累积量密度。记
$$
     T_m(x_1;x_2,\ldots,x_m)
       =\kappa(R_X(x_1),\xi(x_2),\ldots,\xi(x_m)).
$$
一枚 $R_X$ 的点记号只用于分离核和按窗积分。单腿公式及其逐边上盖给出，$T_m$ 在互异点连续，按面积局部可积，绝对值由全部 Wick 配对的常数倍上盖。确实每一矩分划中只有一块带单腿；对这块先用[逐边上盖 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md)，其余用零场 Wick。$T_m$ 对 $X$ 在分离紧集连续，可用[伸缩势稿的导数连续性](../traceprobe/order.md#以远端磁荷测量单腿)。由 (2) 和单腿伸缩的链式法则有
$$
       \partial_u U_m^{\sigma_u X}\big|_{u=0}
             =-\sum_{i=1}^m T_m(x_i;\mathbf x_{\widehat i}).        \tag{3}
$$
用光滑窗先对矩作，再对累积量分划作即得。右端无额外接触项。

暂在满足 $T_l=0$（全部偶数 $2\le l<m$）的切线上，$T_2=0$ 已由 (2) 给出。令 $n=m-1$。奇偶性及该条件允许对 $F=R_X(\phi_h), G=\xi(\phi_h)$ 用[首项 (1)](detect.md)，即使观测与被预测窗相交。先固定 (1) 中的 $h$，取任意小的 $t$ 得
$$
       \epsilon\int_{D^n}
             T_m(\phi_h;\mathbf y)\,U_m(\phi_h,\mathbf y)
                        \prod_{j=1}^n b(y_j)\,d\mathbf y\ge0 ,
$$
其中第一槽分别做窗平均。下节核验去掉两份平均，得到
$$
 \boxed{\qquad
          \epsilon\int T_m(0;\mathbf y)\,U_m(0,\mathbf y)
                        \prod_j b(y_j)\,d\mathbf y\ge0 .
        \qquad}                                                     \tag{4}
$$

## 两份核的共同碰撞

在有界片内用 $K(s)\lesssim s^{-2\beta}$。$m$ 个标签的任一 Wick 配对乘 $|U_m|$ 有一致可积上盖，固定其中一个标签、其余在面积下积分也成立。具体地，按[层次配对 (1)](../mirror/hierarchy.md)约束 $U_m$ 的配对，使几何阈值图的每个非空真分量都有边出界。第一份 Wick 配对不受限制。在距离阈值 $r$ 的图中若有 $p>1$ 个分量，每个大小 $s$ 的分量内两份配对的短边总数至多
$$
           \lfloor s/2\rfloor+\lfloor(s-1)/2\rfloor=s-1 .
$$
所以短边数总计至多 $m-p$，即一棵最小生成树在此阈值之下的边数。整图连通时多算一条最长树边。按长度排序，故乘积由
$$
               C_m\,g(d)^2\prod_{e\in\tau}g(|e|)^2                  \tag{5}
$$
上盖，$d$ 是直径，$\tau$ 为最小生成树。直径 $\asymp r$ 的一档内固定一枚根，向叶依次积分的等价做法为从叶积分回到根，共付 $C_m r^{2(m-1)-2m\beta}$，指数严格正因为 $m\ge4,\beta<3/4$。亦可将全部指数略增后保持可积。

在 (4) 前实际有两份近点 $x,z$，分别作用于 $T_m,U_m$。不作它们相等的假设。令 $x=h a,z=h c$，把全部 $y$ 平移为 $z+y$，固定 $c$。在第一份 Wick 配对中仅有接 $x$ 的一条边受影响。将 $a$ 按 $\phi$ 积掉，该边满足
$$
       \int \phi(a) K(|h(a-c)-y_i|)\,da\le C_\phi K(|y_i|).
$$
远于 $C h$ 直接比较，近处用 $2\beta<2$ 及滑动幂。故按 (5) 支配，先对互异构形取极限即可得到 (4)。同一上盖给出下节平方的可微性和连续性，因为 $U_m$ 自身也有 Wick 上盖。

## 每一阶的单调量与取等

取光滑非负 $w$ 紧支在直径小于一的一枚圆盘，$w\le1$。在 (4) 取 $b(y)=w(x+y)$，$x\in\operatorname{supp}w$，有效支撑在 $D$。按 $w(x)\,dx$ 积分和对称化，得到
$$
 \begin{aligned}
 J_{m,w}(X)&=-\epsilon\int U_m^X(\mathbf x)^2
                                    \prod_i w(x_i)\,d\mathbf x,\\
 \dot J_{m,w}(X)&=2m\epsilon\int T_m(x_1;\mathbf x_{\widehat1})
                        U_m(\mathbf x)\prod_i w(x_i)\,d\mathbf x\ge0 .
 \end{aligned}                                                      \tag{6}
$$
(3) 及 (5) 允许在此真积分中求导，也可以先离开碰撞带再取极限。沿任一满足所有更低阶等号的整轨道，$J_{m,w}$ 单调。大直径窗的对应结论可按整条轨道换单位，因 (2) 的指数在轨道上固定。

若 (6) 对该 $X$ 所有小窗均取等，则 (4) 中的积分被 $w$ 加权为零且逐个平移非负。平移读数连续，由 (5) 平移后的固定可积包络，故对 $w(x)>0$ 的每个 $x$，该积分为零。现在固定原点，用所有支在小圆盘且在零点严格正的 $w$，先缩小整体振幅，再作任意有限组非负窗的多项式极化，可取一枚在零附近严格正的公共底窗。于是
$$
                T_m(0;\mathbf y)U_m(0,\mathbf y)=0
$$
在小圆盘的全部互异构形上成立。$U_m$ 的核实解析且不恒为零，见[分离解析](../../20261211-conformal-locality/stress/kernel.md)和[单窗严格累积量](report.md#低精度首个非零项)，后者用正窗的 Lee–Yang 根；Wick 上盖排除纯接触项。故由连续性 $T_m$ 在该圆盘互异构形上为零。若整条轨道的全部这些读数恒定，按共同缩放和面平移，得到 $T_m$ 在整张面上消失。

## 按阶选择固定点

在任一非空紧不变子集内取极小非空紧不变集。在此集上 (2) 成立。依次取 $m=4,6,\ldots$，连续单调读数在极小集上必为常数，因为任一正端极限集仍是该集。上节取等就给出该阶 $T_m=0$，使归纳可继续。故集内每条切线的 $R_X$ 与全部面磁多项式正交，按稠密性及[单腿判据 (4)](../traceprobe/velocity.md)都是固定点。特别每条轨道的正端、负端极限集都各含至少一枚固定点。

在固定点紧集 $\mathcal F$ 上先令 $m=4$，最大化该阶的一份连续函数 $J_m$。它取 (6) 对一族可数稠密小窗的严格正权平均，每项先除以 $1+\sup_X |J_{m,w}(X)|$，权可取 $2^{-j}$。在所得非空紧集依次最大化 $J_6,J_8,\dots$，取交得到一枚 $P$。不需要不同阶数有同一个严格余量。

若 C 失败，按[10 首次退出](../../20261211-ising-c4-10-replica-coupling/hinge/exit.md#原格的一个退出段)，从 $P$ 的原格邻域首次离开，得到一条 $Z$，其所有充分远的负整数倍率留在该邻域。负端至少有一枚固定点 $Q$。用[10 单负端版本](../../20261211-ising-c4-10-replica-coupling/plane/ratio.md#退出段只需一个负向聚点固定)，此 $Q$ 必为 $P$ 且 $Z$ 非固定。正端另取固定点 $P'$。从 $m=4$ 开始，单调性给 $J_m(P')\ge J_m(P)$，最大性给相等，因此整条 $Z$ 轨道每个小窗的 (6) 均恒定，故 $T_m=0$。连续性和稠密性允许从可数小窗回到全部。$P'$ 还在该阶最大化所得的集合内，故可逐阶重复。最终 $Z$ 也固定，矛盾。这证明 (1) 的充分性。必要性由唯一切线的尺度律和 $V=\lambda_X\xi$ 即得。

# 一枚原格内站在两种曲率下的平方根配对

本端 ising-c2-08，Lacia。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。沿用[单侧二阶界 (1)–(7)](one-side.md)及其候选前提。另取 02 [中心一枚自旋 (3)–(6)][center]、[原格图的两侧逼近][graph]、12 [两侧半径极限 (2)][radius]、06 [外正则盘 (1)][disk]、07 [固定点族的选择][choose]、t13s [格距换元][mesh]和各自输入。与 02 盘心测试的差别是把唯一标记移到切点附近，有限差分消除一阶项，允许直接以原格下极限选到一枚固定切线。

## 有限矩阵

取整数 $N,n\ge2$，零层以第一坐标轴 $e_x$ 为法向，在零层格点上取
$$
       I_{N,n}=\{z: |z-nN e_x|<nN\},\qquad
       z_{N,n}=\left\lfloor N(1-1/(2n))\right\rfloor e_x .
$$
因此盘在原点与右半面相切。用盘内全部图样作矩阵指标。令 $\rho_{N,n}$ 是 02 [原格矩阵][center]在这枚平移盘上的真空矩阵。具体地，$J_0(a)$ 是零层内触盘的键指数和，$B_-(a)$ 是盘到负一层的竖键指数和，均在盘内代入图样 $a$，盘外取实际记录，
$$
   (\rho_{N,n})_{aa'}=
      \mathbb E\left[\mathbf1_{\{\sigma_{I_{N,n}}=a\}}
        \exp\left\{\frac{J_0(a')-J_0(a)}2+B_-(a')-B_-(a)\right\}\right].
$$
取 $S_{N,n}$ 为对角矩阵，元素 $a_{z_{N,n}}$。写 $G(j)=\mathbb E[\sigma_0\sigma_{j e_x}]$。定义
$$
 \begin{aligned}
      Q_{N,n}&=\operatorname{tr}
          \big(\sqrt{\rho_{N,n}}\, S_{N,n}
                              \sqrt{\rho_{N,n}}\,S_{N,n}\big),\\
      F_{N,n}&=\log \frac{Q_{N,n}}{G(2N)},\\
      D_{N,n,L}&= n^2\left(F_{N,n}-\frac Ln F_{N,L}\right)
                                     \qquad(L>n).
 \end{aligned}                                                       \tag{1}
$$
这里 $\rho$ 半正定、迹一。$Q_{N,n}$ 非负，由两份 $\rho^{1/4}$ 的 Hilbert–Schmidt 平方。实际上严格正。若为零，令 $T(a,c)=\sqrt{\Pr(a\mid c)}$，$c$ 为全外部记录，底测度取外部真律。则 $\rho=TT^*$，有限维支撑上 $S$ 的压缩为零，故 $T^*ST=0$。对外部乘任一有界函数再取迹，得到标记站与外部该函数的期望为零。取外部任一单自旋即与严格正二点矛盾。

三层极限均按整数，最先送格尺度 $N\to\infty$。有
$$
 \boxed{\begin{aligned}
 D_{\rm one}
    &=\liminf_{n\to\infty}\liminf_{L\to\infty}
                     \liminf_{N\to\infty}D_{N,n,L}
                          \ \ge\ \tfrac12\min_{X\in\mathcal K}V_X,\\
 D_{\rm all}
    &=\liminf_{n\to\infty}\liminf_{L\to\infty}
                     \limsup_{N\to\infty}D_{N,n,L}
                          \ \ge\ \tfrac12\max_{X\in\mathcal K}V_X .
 \end{aligned}}                                                       \tag{2}
$$
$V_X$ 是[单侧稿 (1)](one-side.md#真实路径)中时间能量与两份真实荷之和在一枚单磁波上的方差，连续且仅在整场固定点为零。所以
$$
 \boxed{\begin{aligned}
       D_{\rm one}\le0
           &\ \Longleftrightarrow\
                   \text{存在至少一枚实际整场伸缩固定切线},\\
       D_{\rm all}\le0
           &\ \Longleftrightarrow\
                   \text{完整 Comparator C}.
 \end{aligned}}                                                      \tag{3}
$$
两条的反向均得到数值零。此处的有限矩阵权本身是原格期望，矩阵维数随盘面积指数增长。式 (3) 是条件等价，未证明任一所需的原格非正上盖。

## 离开圆心的原格站

取任一实现 $X$ 的整数列 $N\to\infty$，单位于格距 $1/N$，归一 $g_N^2=G(N)$。对固定 $n$ 置 $c=1/(2n)$。写 $A_X(c)$ 如[单侧稿](one-side.md)，即外正则盘的读数，$A_X^{\rm in}(c)$ 为同一内点在开盘增广代数上的读数。则
$$
        A_X(c)\ \le\
           \liminf_N Q_{N,n}/G(N)\
             \le\limsup_N Q_{N,n}/G(N)
                           \ \le\ A_X^{\rm in}(c).                  \tag{4}
$$

先对标记站取宽 $\epsilon N$ 的面窗 $S_{\epsilon,N}$，在以它为原点的偶子格上按 02 中心稿取平均。窗差的四分之一次模幂半范数满足
$$
 \frac{\|\rho^{1/4}(S_{N,n}-S_{\epsilon,N})\rho^{1/4}\|_{\rm HS}}{g_N}
    \le C\epsilon^{(1-\beta)/2}(1+|\log\epsilon|)^{1/4}
          \qquad(N^{-1}\le\epsilon\le\epsilon_0)
                                                                    \tag{5}
$$
对所有充分大的 $N$，常数与 $n$ 无关。确实以标记站为心的半径 $\lfloor N/2\rfloor$ 小盘包含在原盘内。原格盘矩阵代数嵌套，见 12 [半径极限稿的末段][radius]。真空图包含使 02 中心稿 (6) 的图距离只减小。于是窗差在大盘的半范数至多是小盘的读数。把 02 的 (5) 用于该小盘，调整固定倍数的 $g_N$ 和 $\epsilon$ 即得。无需将原格站分成两种平移不相容的晶格。固定一份 $\epsilon$ 再用普通面窗的二次范数，得 $Q_{N,n}/G(N)$ 的共同上盖。

对固定 $\epsilon>0$，$S_{\epsilon,N}\Omega/g_N$ 强趋于在 $(1-c,0)$ 为中心的相应面窗波。离对角二点 Riemann 和及近对角幂界如 02 的 (6) 前，中心的取整偏移为 $O(1/N)$。相应的盘图按 02 [原格图的两侧逼近][graph]与 12 [半径夹逼][radius]，任一固定开盘图测试可强逼近，格上有界图列的弱极限在任意稍大同心开盘图中。因此在每个固定图权下用投影变分式和弱下半连续性，按 02 的 (6) 积分，得到上侧开盘与下侧任意稍大同心盘的夹逼。先在固定几何送 $\epsilon\downarrow0$，格上用 (5)，连续盘用 02 [偏心去窗 (3)][point]。最后缩回稍大的同心盘。此处下侧可精确落到外正则盘，理由如下。

记同心开盘为 $D_r$。当 $r\downarrow r_0$ 时，$K(D_r)$ 的实交为 $K(\mathcal C(D_{r_0}))$。确实 06 [盘外交 (1)][disk]给出后者等于 $K(D_{r_0}')'$，其中撇号依次表开外部和辛正交。任一严格外部的有限组有界局域元最终都在所有较小盘的外部，与实交辛正交，反向由代数包含。共同放在稍大楔的 Tomita 图内，实空间取交亦即图取交。因此图投影强收敛。对固定实面窗用 (6) 的共同可积上盖，点窗差的四分之一次半范数由一枚更小而仍含点的开盘控制。故点读数也收敛至外正则盘。这就证 (4)，未要求该半径本身无例外。

## 两份曲率的次序

由[单侧稿 (1)、(5)](one-side.md#两端之间只保留第一次相遇)，有共同常数 $C$ 使
$$
     \log(A_X(c)/k_X)\ge
                      2c l_X+2c^2 V_X-Cc^3
$$
在充分小的 $c$ 上成立。另一方面
$$
          \log(A_X^{\rm in}(c)/k_X)
                           =2c l_X+o(c)                              \tag{6}
$$
对 $X$ 一致。下侧由外正则盘。上侧只须用同一切点、曲率 $c'=c+c^2$ 的较小外正则盘，上下盘的边界虽在切点接触，可先把小盘向正 $x$ 平移 $\delta>0$，小到严格内含于原盘，再送 $\delta\downarrow0$。移动回小盘坐标，磁点的模波关于位置连续，见偏心去窗。故上盖中小盘的测试点仍为 $1-c$。依单侧稿的一阶证明，真实光荷前乘 $c'$，点波仍为 $e^{cP}\psi$。由于 $c'/c\to1$，有同一一阶展开。这证明 (6)。此处仅用真实盘内波，没有把两种盘的外部开集混同。

因为 $G(2N)/G(N)\to k_X$，(4)–(6) 给出沿每条实现列
$$
      \liminf_N D_{N,n,L}
              \ \ge\ \tfrac12 V_X-C'/n-n\,\epsilon(L),
                             \qquad\epsilon(L)\longrightarrow0       \tag{7}
$$
其中 $\epsilon(L)$ 与 $X$ 无关。固定 $n,L$，全体整数的下极限可取实现某枚 $X$ 的子列，故得以 $\min_X V_X$ 为准的下盖。全体整数的上极限至少是任一指定实现列的下极限，故得以 $\max_X V_X$ 为准的下盖。先送 $L\to\infty$ 再送 $n\to\infty$，即得 (2)。

若 $X$ 固定，在其实例列中 (4) 两侧由共形几何相等。按[单侧稿的固定点计算](one-side.md#一阶和严格性)，
$$
        \lim_N F_{N,n}=l_X/n+O(n^{-3}) .
$$
误差可按共同维数上界取一致。故对每个固定的 $n,L$，这条列给 $D_{N,n,L}$ 的极限至多 $C(1/n+n/L^2)$。若只存在一枚固定点，全体下极限已有这个上盖。若所有切线固定，取全体上极限的子列再抽出切线，同一上盖仍成立。与 (2) 合用给两条反向。全部切线固定到整场全格距唯一用 07 与 t13s 所引的选择和换元。反过来，完整 C 给唯一单位距归一切线，因切线集在距离流下不变，这枚切线必固定。

**次序**　没有把 $L\to\infty$ 与 $N\to\infty$ 互换，也没有先将有限格盘换成无限半平面。消去线性项时只需要大盘的一阶余量，故用 (6) 的开盘上盖即可，即使个别半径有开盘和外正则盘的差异。

[center]: ../../20261211-ising-c4-02-entropy/front/center.md
[graph]: ../../20261211-ising-c4-02-entropy/glide/disk.md#原格图的两侧逼近
[radius]: ../../20261212-ising-12-scale-flow/cone/radius.md
[disk]: ../../20261211-c4-06-exterior-response/disk/intersection.md
[point]: ../../20261211-ising-c4-02-entropy/front/middle.md#中线上的向量
[choose]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md

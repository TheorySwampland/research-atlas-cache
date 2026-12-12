# 三次磁荷配准后首差的精确费率

本页结合[衰减系数](coefficient.md)、[窄区间漂移](drift.md)、[有限时间控制](window.md)与[粗分裂](escape.md)。这些推导使用同端 skeleton 的[驻点稿](../skeleton/saddle.md)、[理想读数](../skeleton/switch.md)、[磁荷投影](../skeleton/projection.md)等及其原格工作前提。本题的切线唯一性尚未由此推出。下文是在一个**指定首差**假设下，对特殊表列的双向估计。

## 结论

取[首差 (1)](escape.md)的 $m\ge2$、$\rho>0$。即在固定测量立方上，$Q_X$ 与 $Q_{\rho Y}$ 匹配至 $2m-1$ 阶，首次在 $2m+1$ 阶不同。用[系数稿 (1)](coefficient.md)的
$$
     D=d_X+\rho^2 d_Y,\quad
     T_X=-D^3Q_X(0),\quad U=D^{2m+1}(Q_X-Q_{\rho Y})(0),
$$
其中 $D^l$ 作导数符号，$d_X,d_Y$ 为两层常窗方差。取固定 $k\ge2$ 的同一共同聚点列，按[两标起步](ratio.md)与 $q=\delta,1+\delta,\ldots,1+\delta$ 共 $j+1$ 次复制得 $E$，最后常权复制一次得 $E'$。当
$$
     \delta\downarrow0,\qquad
       t=j\delta^{m+1}\to\infty,\qquad j\delta^{m+2}\le c_1
$$
且 $c_1>0$ 充分小时，每一终深可以选择实际原格表使
$$
 \boxed{\qquad
 \begin{aligned}
   \frac{-\log\mathcal J_*(E)}{t}
       &\longrightarrow\Lambda_* ,\qquad
   \frac{-\log[J_f(E')/(M'b_{R'})]}{t}
       \longrightarrow\Lambda_* ,\\
   \Lambda_*&=\frac1{2\pi}
            \sqrt{\frac{4\|T_X\|_2^2}{18D^2}\,
              \frac{\|U\|_2^2}{(2m+1)(2m+1)!\,D^{2m}}} .
 \end{aligned}
 \qquad}                                                            \tag{1}
$$
$J_f$ 用真实非负紧支光滑非零体窗的同向正负倾斜，支撑与测量立方保持正距。精度次序为先给定有限终深及全部光滑控制参数，再选实际半径。后文的反向率下盖不要求 $j\delta^{m+2}\le c_1$，该限制用于[系数稿](coefficient.md)的率上盖。

## 窗口外只需较粗的辨认

置 $\eta=\delta^{m-1}$。沿每个分支用[窗口稿](window.md)的质量 $M=\rho a+b$ 和比值 $x=(b-\rho a)/M$。$a,b$ 分别为两份实际原格磁荷，其中第二份乘了 $\lambda$。质量守恒，按子节点质量份额取期望则 $E x'=x$。以下写 $u=|x|$。给定 $0<\varepsilon<\Lambda_*/2$，希望每用 $n$ 次复制就能使某个上盖收缩
$$
                    \exp[-(\Lambda_*-\varepsilon)n\delta^{m+1}].
                                                                    \tag{2}
$$

先选[粗分裂 (6)](escape.md)中的充分小固定 $\xi$，在 $u>L\eta$ 时作一段 $N^2$ 步粗分裂，$N=\lceil1/\delta\rceil$，$L\ge2$ 稍后固定。它的两支满足
$$
        x_\pm=\frac{x\mp d}{1\mp d x},\qquad
                   c u\le d\le u/4 .
$$
这里减小 $\xi$ 以保证上界，$c>0$ 与 $L$ 无关。因此两支同号，$E u'=u$，且
$$
            |u'-u|\asymp u(1-u)
$$
对两个结果都成立。沿每个跳步，当前值与 $u$ 可比，距一的距离也与 $1-u$ 可比。

固定正数 $A$，取 $\delta$ 充分小使 $A\eta\le1/4$。对整个区间采用同一函数
$$
           P(u)=(1-u)^{1-A\eta}
                    +A\eta(1-u)\log\left(1+\frac{u}{L\eta}\right).
$$
有 $1-u\le P(u)\le (1+o(1))(1-u)^{1-A\eta}$，后式对 $u$ 一致。在 $u>L\eta$，
$$
       -P''(y)= A\eta(1-A\eta)(1-y)^{-1-A\eta}
                     + A\eta\left(\frac2{y+L\eta}
                                  +\frac{1-y}{(y+L\eta)^2}\right)
$$
沿跳步皆可用。若 $u\ge1/2$，第一项乘跳步平方至少为 $c A\eta P(u)$。若 $u<1/2$，最后一项给同样上盖所需的固定正倍 $A\eta$。一次项由 $E u'=u$ 消去，故
$$
               E P(u')\le(1-c_0 A\eta)P(u).                       \tag{3}
$$
$c_0$ 不依赖 $A,L$，只要求固定参数后 $\delta$ 充分小。取 $A$ 足够大使 $c_0 A>2\Lambda_*$，再取 $L\ge 2+2A$。因 $N^2\delta^{m+1}=(1+o(1))\eta$，(3) 足够给出 (2)。此处的大系数来自补偿项，窗口外并未取得单个粗分裂的最优常数。

## 窗口内计算一次绝对偏差

当 $u\le L\eta$，应用[有限时间控制 (1)](window.md)，其中允许的误差取 $\varepsilon/4$。在 $(T+1+o(1))\delta^{-2}$ 次复制后，
$$
           E u'\ge(\Lambda_*-\varepsilon/4)\eta T,\qquad
                 u'\le C_{L,\varepsilon}(1+T)\eta .
$$
关键是后式中的常数不随 $T$ 放大。因 $P(u)\ge1-L\eta$，且 $(1-u')^{1-A\eta}\le1-(1-A\eta)u'$，所以
$$
 P(u)-E P(u')
   \ge \eta\left[(1-A\eta)(\Lambda_*-\varepsilon/4)T-L
                  -A\log(1+C_{L,\varepsilon}(1+T)/L)\right].
$$
先选 $T$ 足够大，方括号超过 $(\Lambda_*-\varepsilon/2)(T+1)$，对固定参数取小 $\delta$ 成立。用 $P(u)\le1+o(1)$ 就得到 (2)。窗口内产生的线性于 $T$ 的绝对偏差比补偿项的对数变化大，无需在整个比值轴上同时构造接近最优的高斯读数。

## 不同分支可在不同深度完成一段

一开始的两标父读数取逐站和的平均，首步 $q=\delta$ 后按[首差稿](escape.md)有 $K/\delta$ 的两层投影平方预算。各分支在每次分裂后检查自身的比值，窗口内、外分别按上述两条规则决定下一段的长度。若剩余次数不足则只作常权复制。活动分支的预算归纳由[粗分裂](escape.md)和[窗口稿末节](window.md)分别保持。分支所用的额外常权步数可先按最坏界统一取整，因此终止时各分支耽搁的次数至多 $(T+2)\delta^{-2}$。

按质量取一条随机分支。到本节点已经完成的活动复制次数记为 $s$。由 (2)，
$$
                e^{(\Lambda_*-\varepsilon)s\delta^{m+1}} P(u)
$$
在各段末构成非负超鞅。对有限树迭代，并用终止时 $s\ge j-(T+2)\delta^{-2}$，得
$$
        \sum_{\rm terminal} M P(u)
                 \le C \exp[-(\Lambda_*-\varepsilon)t+O_T(\eta)] .
                                                                    \tag{4}
$$
剩余常权步骤不改变比值与质量。终端每个节点两原磁荷中较小者至多为 $C M(1-u)\le C M P(u)$。全部节点的读数相加仍恰为整张真表的平均，故[微分同翻上盖 (2)](../skeleton/infinitesimal.md)可用。

这里说明同一批物理中心的实现。给定有限终深，先以理想递推指定各节点的类型、分段规则、阈值及所用平均。每次复制对所有活动节点使用同一组位置，允许各自在这组位置的读数上作不同的保序处理。不同分支不要求独立。高斯输入联合极限要保留的额外有限读数可全部一起列入[规则复制](../skeleton/switch.md)，空间分区取共同细化。对一个内段的连续参数只须在最后使用有限组合，按[有限实现](../skeleton/switch.md#参数化读数的规则)从后往前指定近似精度。用额外私有数时逐样本保持对父读数的预算，段末先在各原站输入下平均掉它们再继续粗分裂。

若后续粗分裂需要 $P_X,P_Y$ 的分投影，则在有限个参数值的联合近似中加入各自一个条件独立副本即可。具体地，
$$
   \|P_X V\|_2^2
        = E V(X,Y)^2-E[V(X,Y)V(X',Y)],
$$
$X'$ 独立同律，$V$ 先平均掉私有数。联合中心极限及有限维极值近似对这批多出的读数同样成立。实际上每次从窗口内转出时，已先按总二阶矩及两份磁荷的下界用常权复制恢复分投影预算。阈值的选择依据理想比值固定，不在有限格近似后重新决定。这样即使恰在阈值上，所有终端磁荷也能在同一张实际表上逼近。按固定终深把总误差取到小于 (4) 的任意小倍。

于是 (4) 给出 $\liminf(-\log\mathcal J_*)/t\ge\Lambda_*-\varepsilon$。可对 $\varepsilon\downarrow0$ 选择对角表，所有固定常数、区间和辅助时间均先定再取小 $\delta$。同一批半径还可实施[系数稿](coefficient.md)所需的矩阵及张量精度，给出反向上盖。再按[最后常权复制](../skeleton/decision.md)传至真实体窗，证明 (1)。

这个精确值描述首差的代价，仍容许正首差存在。它没有给出只在同一原格的伸缩对上为零的额外条件。

# 全格距磁律的候选结论

在[题定临界自由态](../../../problem.md)上，取 $R=1/a$，写
$$
     M_R(f)=R^{-3}\sum_{x\in\mathbb Z^3}f(x/R)\sigma_x .
$$
本页的 $M_R$ 指磁化，圆角势另用 $M_\epsilon(t)$。以下是研究稿的条件陈述。复用旧 DAG 和同题其它尝试的候选结论，未独立核验整链。

## 命题

在下面列出的前件下，存在同一非退化随机温和分布 $X$，使对每个非零非负 Schwartz 窗 $g$ 和 $p=1,2,3$ 都有
$$
  \boxed{\qquad
        \frac{M_R}{\|M_R(g)\|_p}\quad\Longrightarrow\quad
        \frac{X}{\|X(g)\|_p}\qquad(R\to\infty)
       \qquad}                                                       \tag{1}
$$
沿全部正实 $R$ 成立，且任意有限组实 Schwartz 测试的全部混合矩同时收敛。任何随 $R$ 确定的正常数乘 $M_R$，只要有非零弱子列极限，该极限就与 $X$ 的一个正常数倍同律。

可取 $X$ 的二点核为 $|x-y|^{-2\Delta}$。在[严格滑动幂 (2)][power]及其候选输入下，$1/2<\Delta<3/4$。在 [Ising I 的非高斯子列][one]及相应 OS 输入下，$X$ 是非高斯的，满足相应的 OS 条件。在[菱形](diamond.md)和[磁矩](ward.md)所用的模输入下，全部分离磁矩有标量 Möbius 协变。没有把任意一般尺度不变场当作共形场。

**与 Comparator 的关系。** 按[五项声明](https://github.com/ACACIA0047/constructive-qft--comparator/blob/main/archive/Ising3D/ScalingLimit/README.zh.md)，Ising I 的非零 OS 子列和分离四点累积量分别给 A、B。由本次 C 及[Ising II 的全极限与伸缩律](https://github.com/ACACIA0047/research-release/blob/main/manuscript/three-dimensional-ising/conformal-invariance/v3/en/paper.tex#L34-L59)，同一场有 D。接该稿的局部估计前件与共形提升，或接本次取等场的[模推导](ward.md)，同一场满足 E。A 至 E 均允许使用依格距确定的一般正归一化。

**Atlas 第 13 题的额外要求。** 对一张固定球高斯 $g$ 和 $p=3$，写
$$
         L(R)=R^\Delta \frac{\|M_R(g)\|_3}{\|X(g)\|_3}.
$$
则 $L(\lambda R)/L(R)\to1$，一致于 $\lambda$ 的正紧段。要把 (1) 写成题面的 $c\,R^\Delta M_R\Rightarrow X$，还需 $L(R)\to L_\infty\in(0,\infty)$，此时 $c=1/L_\infty$。任意小的局部斜率误差都可能在长区间积累。具体按[零场选站 (1)–(5)](mark.md)，置 $p_i=R^{-3}g(i/R)$，$U=M_R(g)$，按 $p_iE[\sigma_i U|U|]/E|U|^3$ 抽站 $i$。在 (1) 下有
$$
  3-E|i/R|^2\longrightarrow\Delta ,
$$
而正有限的纯幂振幅等价于
$$
       \lim_{R\to\infty}\sup_{S\ge R}
             \left|\int_R^S (3-E|i/r|^2-\Delta)\,\frac{dr}r\right|=0 ,
                                                                    \tag{2}
$$
被积函数在每个 $r$ 重新按该半径抽站。此处 $g$ 取单位协方差。本文未从唯一性推出 (2)。

## 证明的四个接口

1. **实际格距列。** 磁律的紧性、紧倍率换元及统一矩界用[实格距稿][mesh]和[绝对磁化](absolute.md)。按任一固定正窗方差一写 $Y_t$，$t=\log R$。从原格零时面平方根态的完整矩阵熵作[直扫][sweep]。使用[正距传递][transfer]、[条带率][strip]、[净损失][net]和[取等时的两半轴][sector]至[两只盘][two]的候选链。单枚实际场的量词按[带权版本][turn]与[内探头 (6)–(8)](inner.md)。
2. **从局部斜率到宏观量。** [圆角 (5)–(7)](fillet.md)给两半径的势，[改变角上限](transport.md)允许对数角速度。[圆角正多边形 (1)、(5)–(10)](polygon.md)恢复被截掉的帽端。这里用[矩形](rectangle.md)、[两处固定真弧](crown.md)及[单角 (BO)、(BX)–(BY)](arc.md)。由[有限步 (2)–(8)](finitearm.md)及[移动角表 (1)–(11)](lift.md)，每个固定小口径在晚时刻的负速度至多为口径的正幂。口径趋零而导数趋零时，极限场固定，且每个固定物理长度的直臂完整传递。这里没有对微观首斜率的一致上盖。
3. **在取等场上识别端值。** [固定上盖 (2)](closure.md)只用原格粗估。因而[取等集](landing.md)非空。对其中每一场，可由高度测度取[空间平移公式 (1)](diamond.md)，再由[联合图范数和磁矩 (5)–(8)](ward.md)取空间保角搬运。平面网的[混合对偶][patch]、[曲切口接回][restore]及[反向切口][reverse]使用该固定场的变换律。按[整段估计](collar.md)和[沿环滚动](roll.md)代入[单环 (87)–(97)](disk.md)。在一段趋长的小摆幅窗上，同一固定磁律就给同一势值，见[收尾 (3)](closure.md)。转动力矩消去了相同曲率符号处未确定的那一侧，实际只需要两半径的满秩参数平均。
4. **排除反复离开。** 只在上述取等场旁用 07 [不动点编码][code]和[局部长度 (5)–(6)][length]及其全部候选前件。若全极限失败，偏离该闭集的每次访问都会使势至少上升固定量。每张固定小角表有上盖，因而有任意晚的间隙要回落固定量。[两个端点 (2)](landing.md)使选出的最大、最小值窗都趋于同一枚取等场。第三步给出矛盾，故全部实格距的极限唯一。另有[采用旧回归稿的版本](closure.md)，可以独立选择该末步。

取等集非空，又因实际极限已经唯一，最后的唯一极限必在取等集中。故第三步所取的共形性属于这同一枚场。以[严格滑动幂][power]夹住二点的倍率，得到所列 $\Delta$ 区间。非高斯性及 OS 性质只需一枚已有的非零子列，先统一单位，再由唯一性继承。对固定正窗，二范数比有正上下盖，Wick 型矩界及 Hölder 给绝对一、三阶矩相应结论。用唯一极限传递这些范数就得到 (1)。若另一单位相对这一单位趋零，则仅给零场，若趋无穷则用固定窗及 Paley–Zygmund 破坏紧性。其余情形取相对单位收敛的子列即可比较。最后 $M_R(\lambda^{-3}g(\cdot/\lambda))=M_{\lambda R}(g)$，在 (1) 中用同一分母及伸缩律即给 $L$ 的慢变性。

## 只从零场读数看

取非零非负紧支光滑窗 $f$，令 $U=M_R(f)$，$V$ 用同一份自旋把 $f$ 平移一格。有
$$
            R^2\frac{E[|U|(V-U)^2]}{E|U|^3}
              \ \longrightarrow\
                   \frac{E[|X(f)|X(\partial_1 f)^2]}{E|X(f)|^3}
$$
（沿第一轴平移）。反向，[零场一格 (1)–(5)](third.md)只用较基本的原格估计即可从所有这类窗的读数收敛推出唯一性。这个等价刻画本身不供应收敛速度。

[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
[power]: ../../20261211-tangent-uniqueness/rigidity/upper.md
[one]: https://github.com/ACACIA0047/research-release/blob/989d7b7bd5e78193fcdd4581ea7bd5ba724ba4d1/manuscript/three-dimensional-ising/non-gaussian-qft/v3/en/paper.tex#L29-L82
[sweep]: ../../20261214-fixed-point-subtraction/work/sweep.md
[transfer]: ../../20261214-fixed-point-subtraction/work/transfer.md
[strip]: ../../20261214-fixed-point-subtraction/work/striprate.md
[net]: ../../20261214-fixed-point-subtraction/work/net.md
[turn]: ../../20261214-fixed-point-subtraction/work/turn.md
[sector]: ../../20261214-fixed-point-subtraction/work/sectorcut.md
[two]: ../../20261214-fixed-point-subtraction/work/twodisk.md
[patch]: ../../20261214-fixed-point-subtraction/work/patch.md
[restore]: ../../20261214-fixed-point-subtraction/work/restore.md
[reverse]: ../../20261214-fixed-point-subtraction/work/reverse.md
[code]: ../../20261211-ising-c4-07-radial-comparison/flow/fixed.md
[length]: ../../20261211-ising-c4-07-radial-comparison/drift/length.md

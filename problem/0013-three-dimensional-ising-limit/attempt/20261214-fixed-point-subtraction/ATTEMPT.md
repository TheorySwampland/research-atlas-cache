# 三维临界 Ising 的固定点抵消与全格距唯一性

* **目标**　证明 [Comparator C](../../../../../Lean/constructive-qft-comparator/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。三维立方格、最近邻单位耦合、精确临界、零场、无限体积自由态固定。求一个正归一化使磁化场沿全部正格距依律和全部混合矩收敛到非零场，并使任意正归一化的任何非零弱子列极限只差一个正常数。无纯幂振幅要求。
* **路线**　用实际截锥与磁质量波做固定点抵消。先从[投影相对熵](../20261213-bridge-entropy/work/entropic.md)接续应力差波，再用[截锥增量](work/band.md)和新的[单磁读数](work/focus.md)提取未消去的信号。
* **状态**　2026-12-14 开始，C 未解。纸面研究，前序结果按各自的假设调用，未做 Lean 核验。
* **首要结论**　若 C 失败，真实截锥中一枚中心磁点沿光向的模配对导数，在反例平衡测度的正测集上至少盖过一个严格正的投影差平方积分。在同一条轨道上，两个预定类空位置的光向导数与负波算子读数还可同时为正。固定点上两者精确为零，有限宽局域窗也有精确扣除式。

## 原格圆盘与条件互信息

* [直扫 (1)–(4)](work/sweep.md)　让零时面原格圆盘从两边各向外直扫一段，给定**完整中盘**。两臂伸长的条件互信息除以短步，先把长步送到无穷再送短步到零，恰得 $L(r)=s'(r)/\pi-p(2r)$。条带每单位长熵为 $p$。圆盘面积系数精确为 $\pi p(\infty)$，扣除后有 $b'=\pi(L-i(2r))$，其中 $i(w)=p(\infty)-p(w)$。由闭环和直扫联合得到 $-O(\log r)\le b(r)\le O(1)$ 及 $r L(r)$ 的对数平均上盖。
* [连续传递 (1)–(5)](work/transfer.md)　对原格长时间经验概率的任一极限，单位盘两端完整量子条件互信息有可积上盖乘短步长度。两臂允许接触中盘，可取另一臂无限长。用内窗和正距互信息传回，两端恢复为全代数，未使用无缝单片熵。未把这份概率换成端点平衡测度。
* **未决**　直线部分消去了共同面积项。还要处理 $L$ 与 $i(2r)$ 的同阶背景，并控制接缝变形。接续优先检验光滑变形下同一对正量能否有相反方向的比较。依赖 07 [平面扫管](../20261211-ising-c4-07-radial-comparison/cone/plane.md)、[正距传递](../20261211-ising-c4-07-radial-comparison/cone/limit.md)和[条带稿](../20261213-bridge-entropy/work/light.md)的候选上游。

## 截锥中心

* [中心导数 (1)–(8)](work/center.md)　以长度谱尾的整族指数权为起点。中心的参数恰使有号核消去一阶尺度差，留下一个二阶导数。用随切线选取的唯一根和两端单侧积分，构造有界连续势 $U$。向紫外的导数为 $w(J_*-D)$，$w$ 有正上下界，$J_*$ 正且只在固定点为零，$D=-\partial_a\Gamma_X(a,1/2)|_{a=1}$ 是真正还要上盖的有号局域响应。无需磁加权概率覆盖所有移动点。
* [两枚局域窗 (1)–(6)](work/mirror.md)　焦点使一整条横向上的混合磁配对完全相同。一次光向导数和负波算子读数因此有同一核。多项式修正使两枚严格类空分离的光滑体窗在有限宽时就消掉全部固定点贡献。测试仍用真实截锥的模共轭。
* [单磁正质量检验 (1)–(7)](work/focus.md)　在正实点一取 Green 公式。Cauchy 分布下 $\log(1+y^2)$ 的均值为 $\log4$，所以四倍率的对数范数差精确分成连续势导数与非负射影损失，损失只在固定点为零。反例端点平衡给严格不等式。把正指数放回单磁内积，虚轴上用负阶质量图取极限，即得正紧带测试。用到[单磁支撑](../20261211-conformal-locality/light/scalar.md)、[方向熵](../20261213-bridge-entropy/work/anglepoisson.md)、[单档刚性](../20261213-bridge-entropy/work/anglegap.md)等上游。
* [逐点导数 (1)–(4)](work/band.md)　沿 $W=\sigma_{-\log(2T)/2}X$，每个固定倍率正紧段上 $(k_W^+)'(sT)\gtrsim T^{-1-\delta_+}$，$\delta_+<1/4$。下盖在原切线 $X$ 中只读固定质量窗和固定光向参数段，在 $W$ 中对应的质量为 $T^{-1/2}$ 量级。固定点在这份窗上有指数小，故不需估计全部质量能量。
* **未决**　优先攻[中心稿 (2)](work/center.md)的有号响应，或[局域窗 (6)](work/mirror.md)两份严格正号的相容性。普通正性或全锥模期望有限还不能推出上界。同步后见前端的[逐切线质量窗](../20261213-bridge-entropy/work/coneupperwave.md)也有逐点导数和真质量窗，本目录的加强在于压回单磁及局域定号。

## 应力波

1. [换向响应 (1)–(9)](work/response.md) 先在单条切线上得到精确式。反例的端点平衡测度可以有无穷质量。在该测度上，单曲线的两端同时决定两个正定核。普通槽比临界半次指数多一幂余量，质量槽却有严格正的半次首项。两核合起来的尺度差平方只在没有残差时取零。还留有无量纲的有号补偿。
2. [一阶矩 (1)–(5)](work/moment.md) 算出质量槽的下一项。若 [02 双迹表](../20261211-ising-c4-02-entropy/beam/table.md) 消失，这一项精确为零。以 $r$ 表真长度，$w=e^{-r}\zeta-A_1 C_1$，则 $y=\sqrt r e^{r/2}w$ 的质量能量和 $r>1$ 上的正费用只能由 $r<1$ 上的负项抵消。在 [零双迹回归 (Z+)](../20261213-bridge-entropy/work/return.md) 的概率上有共同的紧带下盖。
3. [三分量反测 (1)–(5)](work/triangular.md) 直接实现质量平方算子、真长度、点源及传播。通过最后两行相消算出 $h(h+1)\log k+O(1)$，以连续性精确调到二阶矩等号。这个例子不实现实际两光线换轴或双迹表，对 Ising 只限制证明方法。[数值检查](work/test.py) 用两种网格独立检查上述对数项的符号，证明本身不依赖浮点数。
4. [真长度光滑窗 (1)–(11)](work/rotation.md) 使用实际转动和横向环带。双迹表为零时，每个固定正紧长度窗作用于高次有理迹波仍有共同的超过半阶转动正则性。对真长度平方的幂 $Q^z$，可控制的实部由单点 $1$ 扩到 $\Re z>1-\epsilon$。证明在高转动壳再切掉极低横频，用去常数后的二次矩与严格位置尾处理切掉的部分。在同一横向带差上插值，避开了未经证明的自旋乘子性质。

## 依赖与恢复点

* 研究续接从[中心导数](work/center.md)和[混合窗](work/mirror.md)开始。新增依赖为[中点上盖](../20261211-conformal-locality/escape/length/upper.md)、[指数尾等号](../20261213-bridge-entropy/work/anglestop.md)、[截锥逐点连续](../20261211-ising-c4-02-entropy/infinite/cone.md)及[偏心点](../20261211-ising-c4-02-entropy/isolate/cap.md)。正式目标和各前件不变。
* 本次续接按 Owner 更新的逐批同步约定执行。在 main 检查状态后用 `git pull --no-rebase --no-autostash origin main` 合入，只提交本目录，再用 `git push origin main` 并核对远端。保留他人工作及双方历史。遇推送竞争先合入重试，路径重叠、需取舍他人内容或同步受阻时留断点报告。
* 题面见 [#13](../../problem.md)，起点见[前一轮入口](../20261213-bridge-entropy/ATTEMPT.md)。主线依赖 [03 余弦变分](../20261211-ising-c4-03-even-channel/ray/neumann.md)、[图传递](../20261211-conformal-locality/ray/transfer.md)、[全偶首项](../20261211-ising-c4-02-entropy/tile/even.md)、[端点平衡](../20261211-ising-c4-02-entropy/balance/return.md)与[单余弦比较](../20261211-conformal-locality/ray/single.md)。从切线集合回 C 仍需[原格消漂移](../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)等候选上游。
* [旧稿 (7)](../20261213-bridge-entropy/work/entropic.md) 已限制长步乘法。新响应式中的有利方向不能直接换成所需的长步，见 (3)、(6)、(9)。第三篇排除了只由质量角联络和余弦支撑把一阶矩严格定号的办法。接续要使用反测遗漏的实际偏振或角向换轴。双迹一般分支必须保留 $A_1$ 权。
* 接续[零双迹回归差波](../20261213-bridge-entropy/work/return.md)与[长度相位](../20261213-bridge-entropy/work/spin.md)。[转动稿 (11)](work/rotation.md)删去了所有固定正长度带和过短带。小幂图的困难只留在 $T^{-b}\lesssim\Lambda\lesssim T^{-a}$ 后投到 $|J|\asymp T$ 的部分，且质量相对低。仍需越过真长度缩短时的损失，才可能排除这一分支。该稿依赖[严格位置尾](../20261213-single-source-dynamics/work/trace.md)等候选，尤其 (7) 用到了远离零横频的任意固定阶转动分部。
* 另已核对[三盘差](../20261212-ising-11-scale-rigidity/cone/chord.md)、[相切盘条件](../20261211-ising-c4-07-radial-comparison/cone/ball.md)和[错开探针失读](../20261213-bridge-entropy/work/corner.md)。[远端截锥增量稿](https://github.com/ACACIA0047/research-atlas-cache/blob/eed7d28fa94814eac9f6610fff0a7ad37f345197/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/rgplus.md)只读核对，见其 (1)、(4)、(5) 的移动切线与四分之一次幂条件。上界未作已证输入。

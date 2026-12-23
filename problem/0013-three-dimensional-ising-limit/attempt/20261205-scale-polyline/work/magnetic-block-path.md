# 用块磁化把逐尺度调节带到可算的四点模型

**目标**　在三维周期格上，每层调遍当前的格，粗粒化后拿完整有效作用接着调。原格的四个光滑磁窗及其归一化单位始终固定。本研究每次上下文压缩后，Lacia 先重读 [Owner 的尺度路径原文](../PHILOSOPHY.md)。

**路线**　每个小块保留总磁化，以及还接着外部最近邻键的边界自旋。在当前整格上将同一层的物理键逐步替换成块磁化相互作用，再依据实际到达的模型中各块两半的磁化差调下一层。最终的层级模型有完整的四窗计算公式。

**状态**　已有一族逐层接合的自旋模型，能对原来的四个分离磁窗严格回传。母块根据上一层已探簇的大小启用新的自旋耦合。修改端可把其余站的耦合放到零，再按任意预定的尺度次序接回。已证负连通四点沿接回路径单调不减。自由 \(128^3\) 的整盒响应上界估为 \(0.8716\pm0.0104\)，周期盒为 \(0.5973\pm0.0011\)。该试验中起始线网承担了大部分收益。[单调性证明](fk-contact-return.md) · [逐层规则与同一四窗的数据](fk-contact-experiment.md)

整盒非高斯还可归结到一个固定的有限维判据。用原二点归一，只取最大的 33 枚普通 FK 簇的大小，已有显式函数的期望下盖原负四阶。函数冻结后，在边长 16、32、64、128 的独立检验中下界估为 0.155、0.142、0.144、0.137。当前待证的是精确临界一列无界好尺度上这份期望的统一正下界。一般已证的分离四窗下界仍为 \(c/\log R\)。[固定函数、严格尾部预算及独立检验](fk-contact-rank.md) · [同协方差高斯的接缝树对照](seam-gaussian-control.md)

较早的整格四副本模型也可严格回传。用前一步的磁提案选方向，已证对训练取平均后，每一步的四窗读数都不减。周期 \(L=8\) 可分辨出按已调子块的中位数调强的收益，\(L=16\) 的独立双向留出未能分辨收益。

若只求原场存在非高斯子列，已把正键多层模型的末层二点直接接到原整盒磁化的负四阶。完整模型的归一化磁响应在自由边长 8、16、32 约为 0.841、0.859、0.860；若沿无界尺度与高斯值 1 保持固定差额，即得原场非高斯子列。树形终点已知的四点常数还不能确定这个差额。[末层二点比较与自由盒检验](terminal-response.md)

依照剩余分支的原自由盒方差，已构造四强四弱的铁磁层级参照。每层精确归并八份一维磁化律。对一般平方边际方差已证该参照在无界子列上的末层响应与 1 有固定差额。纯幂输入时给出了全部层的显式常数。传回原模型仍需估计真实接缝的两个正场自由能。[逐层相互作用、证明与原格一步检验](split-block-response.md)

真实接缝的中点号现可逐层压成有限状态并重新调键。用边长 64 的整套标签表与边长 128 的零场二点，九次合并预报 128 自由盒的磁响应为 0.8526(53)，独立原格读数为 0.8575(91)。保留完整接缝时，真实内部换成条件均值的四阶压力费用已有严格二点上界。在 128 盒分成 512 块时估为 0.0447(9)。无界尺度仍缺真实边界条件均值的联合信号，或其到有限标签树的统一误差。[真实接缝、误差与验证](seam-label.md) · [角上的真实增益与单一共同场的损失](corner-return.md)

## 如何判定重复相遇帮助了原四窗

每个父块接收所有子块实际能传的符号关系和完整权重。子块重复传了 \(D\) 个独立关系时，原模型的接合因子为 \(2^D\)。可只在 \(D\) 达到子模型自己的中位数时给一份额外权重，再把这份修改律交到下一层。每次实际拒绝采样的平均尝试数至多二，已证修改端的四窗读数不大于原读数。计算该层收益时，分别给有四窗负载和无源两种触发概率加一，再取前者与后者的比。全部层的倍率要在同一份振幅上累积。[子块作用、单侧回传与净收益](rank-glue.md) · [冻结中位数的周期试验](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/rank-quantile-result.json)

若触发主要来自无源重复，反向减权也能严格传回。由一份上一步的磁提案决定两个方向的选择概率，给定旧有效作用后的准确平均倍率是 \(1+(s-p)^2/[(1+p)(2-p)]\)，其中 \(s,p\) 是有源与无源的触发概率。用有固定计算上限的普通提案也有非负收益公式。周期 \(4^3\) 真实随机选向的相对增益估为 \(1.69\%\pm0.85\%\)，独立备用位给同一收益较精的 \(0.95\%\pm0.16\%\)。周期 \(L=8\) 的独立正向根变化估为 \(0.00157\pm0.00048\)。在 \(L=16\) 首批观测后预选的反向检验为 \(0.000004\pm0.000095\)。要证明非高斯子列，仍需下盖跨尺度累计的真实磁差。[双向选择的严格公式](signed-rank-choice.md) · [真正随机选向的有限格](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/signed-rank-trial.json) · [新种子的双向检验](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/rank-direction-result.json)

固定判断“有任一重复”会在大的父块上失去作用。已证一张内部面上有 \(cR^2\) 份可能的小圈，沿棱也有 \(cR\) 份。即使从全部可能的关系中扣去直径不大于 \(d\) 的每一种局部回路，当 \(d\) 固定或只按足够小的系数随 \(\log R\) 增长，剩余空间非空仍以高概率发生。这个估计只排除如此选择的一位末层加权。直接在 \(L=8\) 的实际开边中扣掉最短方圈，消去了 \(88.5\%\) 的平均重复秩。[有限能证明与增长尺度](local-cycle-saturation.md) · [方圈去除后的独立留出](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/rank-local-result.json)

周期边界的影响另在同一组原窗上测量。令 \(W\) 为三个二点配对的和，\(F\) 为普通四点，则 \(W_{\rm free}-F_{\rm tor}\le K_{\rm free}\le K_\infty\)。在 \(L=8R\) 的独立试验中，用原 \(L=R\) 的周期窗方差平方作共同单位，\(R=8\) 得 \(0.006030\pm0.001431\)，\(R=16\) 得 \(0.002368\pm0.004353\)。第二个尺寸未分辨回传符号。直接测量 \(R=16,L=128\) 的自由四窗得到 \(K_{\rm free}/V_{\rm free}^2=0.02081\pm0.00173\)。试验温度为临界估计值。[固定边长比的严格结果](interior-transfer.md) · [八倍宿主首个尺度](interior-window-extension-note.md) · [第二个独立尺度](interior-window-second-note.md)

## 从能算的终点回到原四窗

把拆壁嵌进全高斯反设后，普通单房间的跨入口二点占原值的比例必须趋零。结合尖锐面迹与正加键的四阶输运，这在壁上还保留 \(c/(R^2q(R))\) 量级的逐站额外强度时仍成立。在同一两点配准路径的强壁端，生成树键强 \(J-\log R\to+\infty\) 已足以保住 \(2+o(1)\) 的四点，单位为 \(C_R^2\)。两端之间的净损失仍缺独立上盖。[高斯反设、单房间二点和可控制的两端](gaussian-wall-return.md)

在最后一层加一枚连接全盒的铁磁自旋。即使在估计时把八个子盒拆开，给定这枚号后各盒独立，只需四份普通正场磁化就能证修改端有固定正四点。可分解的那一部分小于同协方差高斯加相同共号产生的信号。精确揭示共号的贡献是 \(2\prod_i m_i\)，其中 \(m_i\) 是完整原盒在该正场中的第 \(i\) 窗均值。扣去这项后，四副本正交变换把余量写成正权和。在只留末星的图上，每一项都必须在原物理站有四种颜色同时为奇数的接点。在完整多层路径上，早期辅助边的费用由同一个正幂级数控制。[可算终点和铁磁比较](common-hub.md) · [精确剔除、同四窗回传与实际限制](four-color-contact.md)

自由 \(4^3\) 的严格计算先在全部八个 \(2^3\) 子块调星，计算这份真实有效作用下的配分比，再选末层强度并在两档上重放。所得原四窗下界为 \(1690409/10^{10}\)，裸四点只作核查。在更大尺寸，周期格全路径的原四窗下界估为 \(0.297,0.309,0.297\)。自由盒相同读数依次为 \(0.001047\pm0.000127,0.000910\pm0.000258,0.000693\pm0.000225\)，这里合并了预先独立的短批与长批，\(L=32\) 长批单看约为两个标准误。[两层有理证书](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/cube-star-contact-result.json) · [完整路径](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/hub-path-return-result.json) · [自由盒控制变量和分批对照](hub-path-control-note.md)

还有一族直接给四种颜色各自加辅助键，每种独立的辅助号只准传自己的一路，人工点没有四路接合的局部权重。高斯原场经此改动后的标记量恒为零。在最大自由盒的独立长批中，单独测末层得到 \(0.00226\pm0.00027\)，但较强两档传回指定原四窗的估计仅 \(0.00011\pm0.00030\)。下一项严格目标是从原站的带权约束中给修改端低档读数一个独立下界，并支付高档的费用。在周期 \(L=16\) 的短跑中，完整原四窗读数约六成的见证要到最后一个整盒才出现。只数一个局部接点会损失这份信号。[三种普通外场的修改模型](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/color-routing-result.json) · [粗块合并后的约束张成](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/hadamard-contact-scale-result.json)

与此独立，同号场和反号场的连通二点已证有固定次序。在每个删掉的原电流分量上，该差都是两枚辅助磁源在共有边上断开的正权事件。由正系数可用两个强度回传，小信号也不需支付固定的加法误差。[反号、同号与相对回传式 (2)](polarity-order.md)

## 怎样既调模型又保住原场

在每个父块加两半磁化差的平方，同半块内加强、两半间减弱。根据走完前一层后实际留下的磁化差来选下一层的方向。周期格上用原整盒与原父块的两个方差给每层力度加上限。若 \(m=\log_2 L\) 层各分相同额度，证明整份修改自旋律与原周期格律的总变差为 \(O(1/m)\)。原临界自由盒直接等分也成立。故这族模型的尺度极限相同，且任一独立算出的四窗固定正下界都能回到原来这四个窗。若将固定份额留在最后几层，略去其余细层造成的误差为 \(O(2^{-k/2})\)，其中 \(k\) 为留下的宏观层数。这样可以集中算大块分布。[尺度分配、总变差和高斯分支](scale-allocation.md)

还可在每个父块里放入真二元辅助自旋，用到两半的正负键实现调节。辅助自旋给定后，原立方格上只多了一组确定的普通外场。等分族每个方向用一枚辅助自旋就保有同一标度极限。对末层三个方向，至多 128 份普通外场配分比就能读出一个非零源强度的四窗量。三个正源强度给可控余项，每组外场的配分函数也能通过其普通二点响应算出。[真实二体星模型与回传](block-star.md)

数值使用原四窗的同一磁性归一化。正背景的双强度配分函数给周期 \(L=8,16,32\) 的原四窗下界估计 \(0.2921(49),0.3047(133),0.2930(174)\)，真正自由盒分别为 \(0.000908(117),0.001689(223),0.001138(101)\)，括号是一倍抽样标准误。删掉正背景的对照也给正读数，且在相同物理强度下，纯正背景的两强度下界只能下降。有符号的局部族另作等分与几何分配试验。周期两点限幅的等分方案实测总变差依次为 \(0.001977,0.000737,0.000513\)。有符号自由盒用未经 FK 条件平均的原快照估计，误差大于所见信号。[双强度读数与独立确认](wick-path-note.md) · [有符号回传和逐层数据](signed-scale.md)

严格算术给出自由 \(4^3\) 四个指定格点的 \(K>17401/10^8\)，并由单调性传到精确临界温度的相同四点。将每个实际奇块积分后只剩四个偶块符号，稀疏条件图的两个估计也已核算。主问题还差在放大的盒子中独立控制修改端的四窗配分函数。直接删掉一张普通接缝要付面积阶的调键预算。现有的完整可算层级端不在上面的有界预算内。[有理数证书和比较原理](wick-transfer.md) · [条件四号图](native-sign-release.md) · [原无限格的对数下界](../../20261205-four-source-bubble/four-point.md)

普通二点的早期三档试验在另外两枚原窗分别给同号与反号外场，比较余下两枚原窗的连通二点。三档固定强度的六种普通场用独立自由盒样本给 \(L=8,16,32\) 的原四窗重建值 \(0.001090(117),0.001844(234),0.001263(112)\)。在精确原方差单位中，三档最强取 \(0.05\) 时，所有体积的解析误差统一小于 \(0.000092\)。剩下要证两种极性造成的二点下降相差固定量。另用一枚反射反号的真实辅助自旋，可以得到在高斯场上精确为零、在原 Ising 中非负的单个二点下降。[六种场的严格误差与反射试验](field-response.md)

## 按实际粗格模型选下一步

保留八个原格点的正负号，并在留出样本上预测一个原磁窗的磁化，\(L=8,16,32\) 的可解释方差比例分别为 \(0.774,0.403,0.222\)。改用窗所在子块的平均磁化，单一线性预测给 \(0.668,0.706,0.710\)。因此用块磁化作粗变量，原磁窗继续作为原格可观测量保留。在原铁磁模型的宽窗二点界下，以任意强度重加权固定数量的原格点，所能改变的归一化四点仅为 \(O(V_R)\)。[原格数值](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/native-carrier.json) · [有限点估计](local-return.md)

弱四次端和强双井端已分别给出可算的四点与返回原 Ising 的窗口。这次取一个适合在两个方向之间逐层移动的中间模型。在边长 \(2,4,\ldots,L\) 的各个块上加入总磁化的二次、四次函数。末端的每个块由八份子块磁化分布卷积得到。四个原窗分处不同的顶层子块，它们的普通四点可用四个带磁化标记的卷积因子精确计算。只用原格训练组的块二阶矩校准 \(u=0.15\) 的参照，\(L=8,16,32\) 的 \(K_H/V_I^2\) 分别约为 \(0.293,0.319,0.340\)。这三个数的磁性分子是所选有限模型的解析有限和，参数和原格方差来自采样。两个原窗相减的方差还保有原值的 \(1.076,0.850,0.803\) 倍。[可算模型与无界尺度的一组显式参数](hierarchical-endpoint.md) · [有限参照结果](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/block-reference.json) · [空间对比](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/window-contrast.json) · [旧的软、硬两个窗口](../../20261205-local-interaction-tuning/critical-quartic-family/README.md)

## 形状可以调，终点四点保持

同样的块总磁化，可以在块的两边分布得很不一样。把三个坐标方向上两半磁化差的平方相加作为可调项。对每个给定的总磁化分别归一化，使孤立母块的总量分布精确维持。由立方对称和子树条件独立，改任意多个非根层，终点的跨窗二点和普通四点依然精确相同。用物理模型的条件平方差来定系数后，还能证出响应纯方向场的单块对数误差从二阶降到四阶。[逐层不变性、条件拟合与严格界](block-shape.md)

在 \(2^3\) 块上直接算出第一份形状权重。独立原格样本上，第一种局部替换对四点的初始导数，在三个尺寸均缩为原来的约一成。第二层根据**已走完第一段**的样本重新拟合 \(4^3\) 母块中的形状，再与之前的完整权重一起传下去。独立采样的终点二点和四点与精确卷积一致。[第一层全边界计算](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/local-replacement.json) · [初始磁响应](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/local-replacement-response.json) · [第二层反馈](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/layer2-shape-result.json)

用统一的五节点积分比较同一个 \(u=0.10\) 终点。在每一段的内部把四点导数的正部计作回传费用，下面是终点信号支付各段费用后的余量。表中误差为抽样的一个标准误，另有数值积分误差。

| 原格边长 | 每层只调块和 | 调第一层形状 | 调前两层形状 |
| ---: | ---: | ---: | ---: |
| 8 | \(-0.081\pm0.017\) | \(+0.105\pm0.016\) | \(+0.085\pm0.013\) |
| 16 | \(-1.851\pm0.121\) | \(-1.048\pm0.132\) | \(-0.639\pm0.069\) |

在 \(L=16\) 的两层形状方案中，单看第二、第四段的**端点**正增量之和就有 \(0.05644\pm0.00154\)，而相同单位下精确终点只有 \(0.04526\)。因此这一条路逐段舍弃有利变化时，积分网格加密本身无法补足余量。[完整形状路径](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/shape-path-result.json) · [继承上一段模型的原始拟合](path-note.md)

另一条试验把各段直接接到从原格方差预先选定的层级参数，途中第一段的有序化很大。再加覆盖整个周期格的总磁化二次项，用当前模型的涨落实时配准全格方差，\(L=8\) 的第一段净增量由约 \(+6\) 变为 \(-0.147\pm0.009\)，全程按点计正费用的余量为 \(0.033\pm0.012\)。\(L=16\) 的若干内部节点独立链不能给出一致的方差，延长采样仍未解决。该尺寸没有可信的全程余量。[固定终点对照](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/anchored-result.json) · [全格方差控制与诊断](anchor-thermal-note.md)

## 已经能严格传回到哪里

* 在可算端的每个 \(2^3\) 块装回全部内部原键，逐个块和用一个显式系数补偿，精确保住原四窗的二点和四点。这样在遍及整个格的 \(3L^3/2\) 条物理键上已取原强度。在最终的 \(2^3\) 子块几何，四个磁窗都在偶块。按奇块的真实条件配分函数补偿，还能装回所有顶层的普通接缝，同时精确保住整个四窗联合律。[装回原键与剩余补偿](seam-return.md)
* 在比较单位 \(v_R=R^{-3/2+o(1)}\) 的剩余分支，另一套可算的块和约束使**所有原最近邻键同时保留**。对任意固定 \(\alpha<1/4,\ \alpha>0\)，可以完全去掉边长 \(R^\alpha\) 以下的附加作用，四个原始光滑窗仍有 \(K\ge c\,v_R^2\)。每站相对熵趋零，平移平均后的固定微观区域亦趋于真正的原临界 Ising 律。残留的大尺度约束可以在宏观场里制造整片共同的正负号。此结论说明局部收敛与每站代价本身仍不足以传回非高斯性。[构造、熵界、热力学极限与宏观检验](mesoscopic-return.md)

目前需要估计的是撤掉大块约束或接缝补偿时，和四个原磁窗相关的那一部分损失。直接把接缝键分为块平均磁化和相对平均的涨落，后一部分在可算端的四窗一阶响应严格为零。原条件二点给出二阶项。归一化的 \(K''(0)\) 在 \(L=8,16\) 为 \(-1.192\pm0.010,-4.607\pm0.058\)。这把最后一段所需的误差定位到了一个实际能算的条件边界自由能。尺寸一致的原格回传上界仍缺。[条件接缝与原格四号表示](seam-return.md) · [独立参照抽样与精确小格核对](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/centered-seam-result.json)

在这段反向路径中直接算出全部奇块的条件自由能后，\(L=8,16\) 均能对带二阶补偿的满强度中心化接缝取样。再用独立数据配准整盒磁化方差，归一四点从参照分别改变 \(-0.0029\pm0.0014,-0.0664\pm0.0065\)。两端均尚有正信号。这是一个反向段的结果。[有限接缝与方差配准](seam-return.md#以真实条件自由能评估有限恢复) · [冻结的正向参数和逐段读数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/path-record.zip)

下一项严格估计已有具体对象。以上述可算参照 \(H\) 为起点，令 \(r=\exp[L(1)-L''(0)/2+bY^2/\mathbb E_H Y^2]\) 为奇块积分后的实际偶块权重，\(\delta C=\operatorname{Cov}_H(P_2,r)/\mathbb E_Hr\)。这个反向段造成的四点变化精确等于
\[
 K_{\rm end}-K_H
   =3(\delta C)^2-\frac{\operatorname{Cov}_H(P_4-6C_H P_2,r)}{\mathbb E_H r}.
\]
应从参照块的条件边界磁矩给第二项一个对尺度一致的单侧上界，再核算未装回的其余接缝成分与未撤去的附加作用。仅控制 \(r\) 的体积总涨落会丢掉它与四个原磁窗之间的抵消。

## 复算

独立参照的有限求和校验可直接运行。原格采样、形状选择和接缝条件积分的原始样本已于 2026-12-23 清理。冻结的正向作用量、含抽样误差的汇总与第二层条件查找表见[提交 `38bcfd5`](https://github.com/TheorySwampland/research-atlas-cache/tree/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path)，复算脚本随本尝试保存。[主路径命令](path-note.md#复现) · [全格方差试验命令](anchor-thermal-note.md#复现)

~~~sh
uv run --python 3.11 script/block_reference.py --verify
uv run --python 3.11 script/magnetic-ensemble.py
uv run --python 3.11 script/native-carrier.py
uv run --python 3.11 script/block_reference.py --output output/block-reference.json
uv run --python 3.11 script/local-replacement.py
uv run --python 3.11 script/local-replacement-response.py
uv run --python 3.11 script/path-run.py --side 4 8 16 --refine
uv run --python 3.11 script/path-run.py --side 16 --work measure --refine --audit-stage 3
uv run --python 3.11 script/shape-path-run.py --work all
uv run --python 3.11 script/shape-path-run.py --work summary
uv run --python 3.11 script/centered-seam.py --draws 8192
uv run --python 3.11 script/seam-counterterm.py --draws 8192
uv run --python 3.11 script/seam-variance-control.py
uv run --python 3.11 script/window-contrast.py
~~~

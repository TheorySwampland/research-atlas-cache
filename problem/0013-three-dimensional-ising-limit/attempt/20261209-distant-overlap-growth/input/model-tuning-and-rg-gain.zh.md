# 三维临界 Ising：调节模型与受控近似重整化的收益

**调节模型已经带来可计算的终点、可回传的中间量，以及对传播机制的定量检验。** 例如，裂点柱把原轴磁响应定位到强缝合区；逐层调键能在修改端把逆对数四阶放大到常数；整面接合能算出哪些中继有效，也能把漏掉的盒内反馈单列出来。有些收益已经回到指定的原磁量，有些只在修改后的模型中成立。

**受控近似重整化已经在若干指定观测量上走过无界层数。** 回传最完整的是原磁场或混合响应的保真、边界信息压缩、同构形的 FK 删枝，以及背侧调窗的原轴两点；这些轨迹保住了原模型的临界信息，却还没有算出原模型欠缺的那笔红外信号。反过来，能显式产生这笔信号的层级模型，还缺同量的末段回传。两头各有实质收益，尚未在同一条轨迹会合。

## 比较基线

原模型是零外场、精确临界、自由边界的三维立方格最近邻铁磁 Ising 无限体积态。原两点函数记为 $G(x)=\langle\sigma_0\sigma_x\rangle$，原轴两点为 $q(r)=G(re_1)$，其中 $e_1$ 是第一坐标方向的单位向量。写 $A(r)=r^{3/2}q(r)$，内盒磁化率 $\chi_R=\sum_{|x|_\infty\le R}G(x)$，内盒平方和 $B_R=\sum_{|x|_\infty\le R}G(x)^2$。两点的两个目标不同：取 $p_*=\liminf_{r\to\infty}[-\log q(r)]/\log r$，阶段目标是 $p_*<3/2$；固定纯幂还要求在所有方向、所有大距离有同一指数和有限正常数振幅。沿无界尺度让 $A$ 增长一个对数幂，并不排除 $p_*=3/2$。下文所说的 FK（Fortuin–Kasteleyn）磁簇是开边形成的簇，给每个簇独立赋等概率正负号即可还原零场自旋。

四点用四个固定、分离的宏观窗，$w_R=-\kappa_4(M_1,\ldots,M_4)/V_R^2$，其中 $M_i$ 是原窗磁化，$\kappa_4$ 是连通四阶累积量，$V_R$ 是指定原参考窗的方差；有限宿主若用别的单位，必须另作比较。直接在原格上，此前已有 $p_*<3/2$ 分支的非高斯判据、外壳平方和 $B_{2R}-B_R$ 占 $B_R$ 固定正份额的判据，以及剩余分支上同类分离宽窗在好尺度的逆对数基线 $c/\log R$。这不是对所有几何、所有半径的统一最佳界。正式案例里的逐层猜想仍待证明：在四窗缺口趋零的反设下，要使 $q(2r)/q(r)$ 在每一大尺度高于 $2^{-3/2}$ 一个固定相对量。改后终点的四点 $w_R^H$ 只有在扣除同一原单位下的单侧损失后还有固定正余量，才证明原场非高斯。[原反泡下界][anti-bubble] · [Atlas 同尺度分离宽窗][four-source] · [正式案例及误差单位](https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/topic/approximate-renormalization/case-critical-ising-non-gaussianity.zh.md)

以下在同源、同物理距离和同类宿主上比较；若终点改了边界、重新归一或换了取样权，收益只记在能证明或能测量的那一项上。依[受控近似重整化](https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/topic/approximate-renormalization/approximate-renormalization.zh.md)，一条近似轨迹须接用上层实际生成的作用、状态或带源核；在各尺度从头取一份原格来单独比较，不能抵作逐层继承。[短程性的跨尺度传递](https://github.com/ACACIA0047/research-discussion/blob/48635fc7a2c0ff234e3374008383b6339b62786a/topic/approximate-renormalization/short-range-transport.zh.md)进一步要求问清留下什么：原磁源读数、真接缝的条件独立、键能响应或最近邻路的几何，并不都由协方差或泡图保住。

## 调节模型让什么可算

### 早期的作用与读出

**先有精确消元，后有适合比较的模型族。** 主仓 3.3.9 周期保留七分之一的原站，一次消去其余站，得到按连通范围指数可和的偶多体势。保留层本来就含轴上 $0,7r,14r$，这些原自旋两点不必另找替代观测量；对一般窗则用支撑半径 $O(\log R)$ 的条件磁化，在原稿候选纯幂规范下回传场律及固定阶混合矩。3.3.8 把同一周期迹与保留自旋的 Schur 项相比较，对宏观探针得到了 $O(R^3)$ 的绝对余量、即体磁方差单位下的 $O(\chi_R^{-1})$ 相对误差；这没有证明每次消元后作用会自动收缩。后来平移偶扇区接用了相同真实迹，保住两磁源的条件量；没有由此算出 OPE 极限。[周期消元 PD34–PD44][periodic] · [Schur 比较][schur] · [偶扇区的继承][ope-flow]

**短尾的收益是结构与比较窗口，不是临界指数。** 对两点协方差已有早期反例：单靠正性、坐标面反射正性和幂界，不能推出纯幂振幅；乘积尾也不能用一个轴向读数代替对角面的检验。Phase 2 第 7 单元进一步在真实铁磁自旋作用上表明，直接截断配对势能保住铁磁性却丢掉反射正性。完整的单质量格林核可用局部最近邻高斯辅助场产生，保留所检坐标面与对角面的反射正性，并有明确原磁源字典；无直接自旋键时，给定辅助场的每站磁均值是 $\tanh h_x$。在随软自旋硬度 $g$ 收弱的比较族中，软自旋与长尾模型的临界逆温差为 $O(g^{-2})$，原稿的磁化率窗口 $\chi=o(g^2)$ 足以使正窗方差比趋于一；直接对原最近邻的充分窗口只有 $\chi=o(g)$。这项扩窗不是固定非零宽尾下的等普适证明。第 6、8 单元又提供保留完整弱偶余项的铁磁比较和磁源控制，前提是相应连通范数或比较窗口小。乘积尾朝面的列矩可精确拼接；联合边界权和后续源误差并不随之自动闭合。[早期协方差边界][positive-covariance] · [截断反例][reflection-fail] · [完整格林尾 RP6–RP20][reflection-pair] · [方差窗口 SW13–SW19][window-rp] · [弱偶比较][weak-even] · [一致场比较][resolvent-proj]

**早期试验已说明模型差异应按观测量计。** Defect 单元在同一全强度形变路径上，把两个定长分离形变的连通对数自由能界从 $O(K_1K_2/R)$ 改进到 $O(K_1K_2/R^2)$，靠的是两条传播腿和精确的局部反项扣除。3.3.10 的较一般细分可精确消掉新自旋，原磁读出误差 $O(a^{3/2-\Delta})$；正密度微方块重铺再省一幂，得到尖锐的 $O(a^{5/2-\Delta})$，即使完整构形的全变差距离趋于一。另一项在真实有号调键窗内保持完整双色整数碰撞记录，误差相对于原稀有事件质量仍小。这些结果控制了特定读数，不是已能累积任意有限物理形变。[分离形变][critical-modulus] · [细分][series-decoration] · [重铺及同阶下限][remesh] · [稀有碰撞回传][collision-thermal]

早期还有两种可算的排除。Plain-2 的冷却块层级让有限铁磁图的反泡比趋于 $1/3$，排除一般有限铁磁图的对应比较常数大于 $1/3$，不排除固定立方格的特殊估计。3.3.7 的真实秩一正二次倾斜可把同一独立自旋族的归一四阶从 $2/n$ 送到临界倾斜处的正常数，说明四阶可以由调节造出来。该单元的径向软自旋另有正向收益：用高斯传播生成的长键按原最近邻路径支付，把磁相界夹到 $\beta_{\rm sp}(t)=\beta_c+O(t^{-1})$，不再付早期的磁化率分母；在硬端点保留显式距离二的耦合后，局部符号边缘误差为 $O(|\Lambda|t^{-2})$，只调近邻和有界对角时，最坏单站仍有一阶误差。另一端，沿高斯起点的二阶路径会生成三传播子远尾，有界局部反项不能消去 $\Theta(L\log L)$ 的点方差曲率。这些结果未鉴定软自旋相界上的场律。外部严格基准也只作对照：对 $J(x)\propto|x|_1^{-9/2}$，Panis 证明方差归一的每个临界子列均高斯；共同的边际幂计数不足以把最近邻结论从这类模型中区分出来。[冷却块层级][cold-hierarchy] · [秩一前后对照][lee-yang] · [径向相界][radial-spatial] · [硬端点的有效作用][radial-endpoint] · [高斯端曲率][radial-curvature] · [Panis，定理 1.9 与推论 1.11](https://arxiv.org/html/2309.05797)

### Atlas 的可造信号与可退修改

最初的局部调节已把两种存在性分开：同一短程铁磁家族中，一类参数可以造出四窗信号，另一类可证明修改场与原场有同一归一化有限维子列极限，但没有让两类参数重合。强制两路在图论上共点的删弱键路线有趋零的统一上界。给四间房加共同号，再按原两窗相关校准四条磁腿，则让修改端的四阶可直接算出。即使沿拆壁路径精确匹配全部六个二点，同一规范下的四阶比仍可从 $2$ 降到 $0.565$。能够设计一个有负四阶的模型，和能在同一原磁单位撤掉造信号的键，是两个不同问题。[局部调节的五条尝试][local-tuning] · [匹配六个二点的拆壁][matched-tree]

逐档重调平面键的确有可单向回传的有限见证。$R=4,8,16$ 的回传估计为 $0.00876,0.00476,0.00642$；同批原自由盒直接估计为 $0.01687,0.01155,0.01666$，且较长预热的一份独立补样未单独分清回传符号。这里改进的是可控的修改族，不是同盒的直接下界；锁住旧平面，第三档连二点训练门槛也没有达到。另一条尺度路径的磁化平方补偿在 $8^3$ 消去一笔明显的首段方差失配费用，合并末两段还显示费用可以抵消；$16^3$ 中途不能混合，方差未匹配。分析部分成立的是带号回传恒等式，不是无界误差上界。另有一类稀疏双向改键可在规定局域尺寸与正扰动预算下证明同归一混合矩极限，尚无同组固定四阶。[平面重调与同盒对照][running-quartic] · [二次方差补偿][anchor-thermal] · [双向改键保真][signed-transfer]

12 月 Batch 12.2 的两位 Astra Max 分别承接 `local-interaction-tuning → scale-polyline` 和 `fk-overlap-growth → retained-cluster-growth`。在第一条线上，单连接都不产生响应的两个独立部分，可以用一枚四自旋项合接，消去一侧后传下一层一枚二体键。当前外图的实测响应 $s-p$ 可在三种候选中选到至少一整批增益的三分之一；若 $N$ 层各给同一对载窗端口 $1/N$ 的耦合，修改端的四窗常数可显式算出。回传层面的比较不要求每一步再乘一个小数，但原格还须供应这些载窗端口。对三档弱缝周期格，2,592 份报告中只有 5 份通过给定前沿筛选，实际跨层接回的端对为 $0,61,0$，61 对来自同一报告且已有直接红连接；硬化直连后再加这两个中介，增量为零。这个有限样本的全枚举否定的是那套稀疏接线设计，不是整个跨层办法。[Batch 12.2][batch] · [四端候选与消元][port-parity] · [原格供给和枚举][poly-handoff]

第二种选法保留整张外图，让各层依已到达的端口分区更新；给原四窗作下界的同币差可写成各步非负项 $E[(q_j-p_j)(F_j^1-F_j^0)]$。第一因子是改后的开键率增量，第二因子是这枚边经后续真实更新给终点窗添的磁量；当时不载窗权的键也可能有贡献。三档 $R=8,16,32$ 的读数为 $0.02725(513),0.00959(227),0.03312(668)$，是弱缝周期宿主上以同一组三个原二点配对积之和计并含回传系数的有限步估计，最大档走了五层。仅改根旁一圈的树在最大档约 $0.00005$，漏了实际外图权重。有限图的正项公式和单侧回传是理论结果；无界尺度上的绝对定额不是数据给出的。[整格半权与式（4）][native-wired] · [停止交接及单位][poly-handoff]

**最强的修改端放大可以明确定位末段费用。** 在剩余分支的无界二幂好尺度，实际子块每次按方差配准，四强四弱的非负块磁化耦合把叶盒已有的 $c/\log b$ 四阶在 $O(\log\log b)$ 步放大到常数，随后由真的磁腿把它送到四个分离原窗。总层数发散；把原最近邻接缝逐层全加回仍保有常数。细层若逐纤维保端口、块和及一个原窗的条件一阶核，跨窗二点和普通四点可零费用撤回。但上层那组新增块二体作用未撤；逐站附加键强虽为 $L^{-3/2+o(1)}$，同协方差的整体高斯二次指数矩在此参数下反而过了可积阈值。局域版还能用一圈厚 $O_\Delta(\log L)$、增强量固定为 $\Delta>0$ 的有序薄壳，撤尽核内人工作用，给远窗偶矩绝对误差 $O(L^{-5})$，修改端因此可缩到只有原最近邻键略增强。最后撤壳仍缺同时有效的近临界屏蔽宽度与带源损失。薄壳例也说明，改动密度或逐键幅度趋零本身不能作回传预算。[块四阶放大与细层零损][block-amplify] · [薄壳与末段判据][weak-core]

另一个同一周期格的三层调节中，宽 $4,8,16$ 依次继承实得模型，第三层在此前两层之后把所测磁权再增 $4.89\%$，配对的近似区间为 $[1.64,8.13]\%$。这是有限尺度下后层仍有用的证据。同类自由盒方差配准的另一构造还能把产生常数的层级缩成两层，不能声称所有此前层都不可替代。另有从原红报告逐键接回、按当层实际增量选树的轨迹，能在任意批数保住至少总磁损的 $1/8$，但它需要真报告已供应绝对磁量。对比之下，早期 Atlas 稀疏粗面接合的改键密度可小到 $O(1/\ell)$、块内固定局部矩回原态，整窗在改后图自身的归一仍趋高斯。后续恢复原键时，还明引了主仓的三配对换色和邻点删站响应，用于同图绕路和双磁臂估计。局部收敛与全窗保真是两笔账。[同一路径的三层消融][three-layer-probe] · [同族撤至两层][two-layer] · [正向条件树][flux-tree] · [早期宽窗接合与恢复][block-face] · [真并图绕路][native-bypass] · [继承双臂响应][star-restoration]

## 同一原读数能传多远

### 簇增长：保住分区与自行生成分区

簇压缩有早期基线。主仓 3.3.8 在同一原 FK 构形中保留权重最大的 $J$ 个带符号簇，把其余独立簇号用完整条件协方差的高斯向量代替，保住跨尺度协方差，固定光滑探针、特征函数与固定混合矩的误差是 $O(1/J)$；短簇删减可求和。此前的 FK 着色和四阶公式并非新结果。缓存的磁化联接接用这一字典，实际用前 32 簇的两窗权与条件协方差测角度读数；前 8 簇不足以在误差下判信号。该方案压缩的是一份原几何上的磁读数，不生成下一层的几何。[主仓同尺度联合观测][fk-top] · [角度读数与有限链结果][fk-angle]

Atlas 后来的真删枝从已删过的分区出发，在每层优先删有单站末梢的边，保护最细叶格的交界站，名额不足可少删。叶宽 $b\asymp\log L$ 时层数发散；好尺度上同一原盒单位的方差损失 $O(1/b)$，共同着色保固定宏观窗的联合极限。对远窗，在同一原构形未来开闭不变的条件下，最细缝站外的连通逐层逐样本相同；把全部站的远窗平方站对拿回来，只证明以**整个窗**原平方质量为分母的 $O(1/b)$ 损失。裸按分数取前四分之三可能剪断远桥，不能引用带保护规则的定理；裸九成的无界结论另有增长叶宽和坏事件预算。[单站删枝及两种保留规则][singleton] · [双图分区、远窗分母][locality]

簇增长还做了原改模前没有的局部闭合。对只露两个端口的实际带环区域，保留一个有效耦合及其条件开键质量，串并接以后仍能计算原站数；八个终点、只允许每个背景接两端的阶段可用 128 个符号配置计算。完整留种簇接触的有限实验把 64 端点的同时求和宽度压到 9，和逐层重抽原盒是不同的计算收益。若两个子区先独立提议，真实接合律需要按跨区回路秩 $r$ 乘 $2^r$；只截这个秩并保全部端口和质量可给显式单侧费用。反过来，固定叶宽时递归独立抽取孩子，即使每次在给定孩子后精确抽满接缝，仍遗漏接缝对已抽孩子的配分反馈；特定的固定代封顶族有亚临界支配和指数衰减。这条排除把应保留的对象从“赢家质量”推进到了被动端口分区及其条件权。[两端口质量][passive-terminal] · [有限簇算法及对照][retained] · [回路改权][region-gluing] · [固定叶重抽的亏损][local-deficit]

晚期用原宿主上的最大共同簇测远窗，单侧、双侧选择在固定样本保住远窗权约 $94.9\%$、$89.8\%$，而这两项只占整窗的 $0.718\%$、$0.680\%$。从原稿的无界好尺度引理传回原量分别有 $c/(\log R)^2$、$c/(\log R)^3$，没有固定正份额。把相邻层的净增长加起来可逼近原窗最大簇份额，但仍能调用原宿主的真实背景接线。原数据让人区分“压缩没有显著损失”与“被压缩的量本身已经足够大”。[远窗份额][overlap-window] · [外圈与累计读数][overlap-collar]

辅助簇的另一条弱化保留已探簇，对余站的耦合从弱端单调接回原端；用条件二点匹配的高斯读出余图时，原四阶差精确等于余图四阶的期望。有限自由盒里起始线网承担大部分可见效应，后两层的反馈增量未分辨。另有在全高斯反设下对确定小端口区域的保边界权替换，原整盒最大簇外部质量误差沿四倍尺可和；不能用于依原构形挑出的主导背景大区。[辅助簇的回传][fk-contact] · [同构形数值][fk-contact-exp] · [确定端口的可和替换][third-cluster]

### 磁源、热源与几何源

主仓 3.3.8 已在任意嵌套网格的原模型上辨认高斯化的贡献：单纯删去条件创新须内外磁化率之比趋零，改用匹配完整随机条件协方差的高斯替代后，所有亚宏观终宽 $s=o(R)$ 都可估，费用依终宽而不随层数累乘。它不辨识实际墙边缘。精确源输运也有多层半群的先例，例如 Phase 2 第 2 单元在同一终记录上精确复合原源 Taylor 系数；若只截源而不改零场作用，这一结果属于比照，不是一次物理调键。[主仓层级高斯化][early-grid] · [源半群][balaban-source]

早期 Phase 2 已有可核对的正例。第 2 单元在删一次真分隔网之后，用每块的一枚磁化逐层精确聚合；同一正光滑源的方差、负四阶与实源非线性压强缺额按原稿条件相对保到 $O(m^{-1}+am)$，费用按起终宽度，不靠后层再调作用。这保的是原非线性量，不产生非线性下界。第 5 单元则确实从当前有限解码核卷积并重新编码，把已相关的先验推前，不重抽微观原块；在 $O(\log R)$ 层上仍保原方差单位的完整磁场与固定非线性读数，专门的尺度表给 $O(1/\log R)$。只留条件均值的终端编码压低了记录成本，但单次直接取终端磁化已有同阶信息标尺；新的是能从途中继承的核或墙预测读出，而非字母数最优。强内部作用完整保留时，小远尾可多步收缩；这是分量范数，不是全临界作用或熵密度的收缩。[第 2 单元非线性流][balaban-flow] · [第 5 单元递归编码][iterated-code] · [均值与终端基线][retained-mean] · [远尾收缩与信息代价][surface-fiber]

第 5 单元的另一种实改用高斯标记取代条件热涨落。在保留强自旋边缘和实际磁、热方差归一的条件下，第二次消元也用首步生成的带源作用，完整源实验误差仍为 $O(R^{-3/22})$；第三次照搬同一读出规则可能生成不可积的三次高斯项。固定室内用三分量高斯能量坐标另有稀疏化方案，各块标记独立，但每种室宽从该宽度的原块核校准，不能算作上述规则的第三次。单标量在正高斯观测噪声下仍不自动成为精确有限程 Gibbs 作用；这不妨碍扩作用范围的近似，也不否定已得的源保真。[第二次真消元及三次项][second-gaussian] · [三能量坐标][block-thermal] · [带噪空间障碍][spatial-obstruction]

应力路线的基线是 Atlas 对同一原磁源、几何得分作精确推前；可保固定阶矩跨 $O(\log R)$ 层，宏观有一套有限记录，但得分条件均值没有统一的局部应力范数。缓存应力单元在此基础上实际改律：留真实嵌套格墙边缘，在每间室内换成同条件均值、协方差的高斯场，并保它们对一次几何变形的导数。两个原磁源与一次几何源的响应精确相同，含重叠与接触；塔律保证从已到达的模型合并房间与一次直达终宽的零源律和一次导数相同。室宽 $b\asymp R^\alpha$、$0<\alpha<1/12$ 时，任意固定磁阶的新增误差趋零，依终宽而非层数收费。格墙之外的室内平移力可显式写成高斯坐标形变。但磁窗与几何支集分离时，目标响应整个落在原墙边缘的条件得分上。条件高斯不是对墙律的计算，也没有给一个同一的局部应力算符同时支付磁荷和反射范数。[精确度量源推前][metric-transport] · [条件高斯与几何响应（1）–（5）][stress-gaussian]

唯一性单元用相同思想比较两个起始格距，各有自己的原场归一。可在一段共同物理宽度中选一层，保真实墙预测，换掉室内创新为独立白噪声；在 $N\asymp\log(\min(R,S))$ 层、保留网格再粗 $k$ 层的参数下，原磁特征函数的回传误差 $O(\lambda+N^{-1}+\sqrt{k/N})$，$\lambda$ 是物理室宽，分离源矩可精确保留。两种原墙预测的**联合律**及噪声强度未识别。端点平面稿在其高斯谱条件下还给出正的预测缺口：两个远离面的连续磁区即使作任意非线性预测，也不一定读得出整张微观面的条件磁均值。这解释了为何“给定原墙的独立性”不能直接当成连续磁场自己的独立性。[共同网格式（1）–（10）][grid] · [平面读出限度][plane-pred]

应力原稿另有同范围的回传反例：零源一直是同一批临界自旋，所有固定阶磁边缘可完全相同，附加势总幅度可趋零；调整端仍能实现一次 Ward 接触，而回原态的该读数为零。发散的是沿路得分的范数。这说明非导数磁场同态不能替代几何混合响应的预算。[同源的 Ward 回传反例][local-spin-ward]

### 正式两点路线：回传已可结算，奇磁谱仍待算

早期原格已有真实边界缝的有限矩阵和磁响应比较，也已有自由柱对平滑体窗方差的镜像估计。正式两点改为同一轴磁点的未归一读数 $S(R)=\sum_{n\ge0}(n+1)e^{-n/R}q(n)$。将原格调为横半宽 $W$ 的自由柱并实降逆温 $u$ 后，有有限正矩阵 $T$ 和原磁向量 $v$，读数精确为 $\|(I-e^{-1/R}T)^{-1}v\|^2$。回传相对损失 $O(R/W+uRW)$，可选参使之在倍尺上可和；有符号多项式还把纵向计算压到 $O(\sqrt R\log(2+\log R))$ 个转移步。每步横截面的维数仍指数大，近似矩的条件数也须另算。若这个读数经 $R^{p-2}$ 归一在**全尺度**有正极限 $C_0$，就能反推出原轴振幅 $C_0/\Gamma(2-p)$；也可用实际降温同盒的三个距离构造双向判别，单个倍尺比在正谱模型中会误判。这里的新量是可以计算、可以反演的读数及误差，不是已经证明读数有该极限，也不是让每个 $R$ 的柱参数从上一倍尺生成。[早期边界传播][boundary-propagation] · [体窗自由柱][old-cylinder] · [原轴读数（1）–（9）][cylinder] · [纵向变分][magnetic-trial] · [三距判别][three-radius]

裂点柱把新增自旋拆成沿各面键的独立梯子，准确消元有收缩递推；但同一 $S(R)$ 在弱缝只为 $O(1)$，原读数至少 $c\sqrt R$。缝粗后的可解性恰来自扔掉了领先磁量。把真实缝逐渐接回，磁–键能协方差的正积分则保住原领先项；有限缝强 $h$ 对全部中央偶矩可用真实均匀温差 $\Theta(e^{-2h})$ 双夹。在 $p_*=3/2$ 分支，这笔积分集中于 $h/\log R\to3/4$；若在 $h=c\log R$、$1/4\le c<3/4$ 就保有固定份额，便推出 $p_*\le 8c/(1+4c)<3/2$。这定位了哪笔正量要算，未给出它。后续双梯子精确留下非零的两格正键，内部可用 16 态递推，但裂点柱中每个分量若只留至多三端口，即使硬缝仍有轴两点指数衰减上界。四端口在端点分支须靠近两磁端，并在相关轴段覆盖至少 $R^{1-o(1)}$ 个不同轴向投影；这是必要条件，没有证明覆盖即足够。三端口证书采用 [Qiu 预印本的临界区间](https://arxiv.org/html/2611.31872v1#S1.SS3)。[弱缝与正积分][surface-bond] · [缝强与温差][seam-scale] · [双梯子][paired-ladder] · [三端口排除][three-port] · [四端口覆盖][four-port]

这一路还得到不靠重新定模的短程读数：原格的位移平方差 $d_n=\sum_y[G(y+ne_1)-G(y)]^2$ 满足 $n(d_{n+1}-d_n)\to\infty$，而原稿的指定反射正临界长程例同量有界。折叠 FK 还把单步增量写回最近邻实际路径与层内取样。这个区分能识别原模型的局域作用，但相应谱比的发散仍可很慢，并非固定幂差。[位移增量的长短程对照][displacement-flow] · [原折叠层读数][local-displacement]

### 快衰减尾：背侧振幅、体相热漂移与整面接合

首次实验 t11q 用活动面间的横向指数尾。保留原面内键时，第二次消元继承第一步完整带源权重，弱尾的三内面模型有对端面构形和尾长一致的截断误差；旧两层临界薄膜已有带源比较，新在宽尾下的误差常数。第三次有七内面，即使零尾，原先只禁止立即折返的路径计数也失去收缩；这个结果只排除使用该计数的续推。为让消元更简单而撤掉原面内键，则同一物理距离的倍尺比会有随距离线性增长的对数损失。若相反地在原温度均匀加固定正尾，首层已是有序相，累计绝对对数误差至少 $\log R-O(1)$。同列补偿可计算部分阈值漂移，仍缺错列尾的总效应和同原格距的倍尺比较。[旧两层薄膜][old-film] · [两步与七面障碍][planes] · [撤面损失与热漂移][tail-attempt] · [原距补偿][compensation]

背侧窗是一条实际能无限续推的对照。每层在离源 $M2^j$ 处把半宽 $2^{j/8}$ 量级的窗逐站消元，原源和新权重都留下。尾的中心强度不用趋零；从第 $J$ 层起原轴对数改动的尾和是 $O(2^{-J/8})$。以**同一纯删窗图**为基线，加回两翼得到严格正的远距二阶振幅增量 $A_{\rm tail}(a)-A_{\rm tail}(0)=a^2K_*+o(a^2)$，$K_*>0$；小 $a$ 时调后振幅仍低于原模型。这确实修回被删掉的一部分磁量。对任意随原距增长的步数 $m(r)\to\infty$，调后两点与原 $q(r)$ 的比趋于有限正常数，倍尺比的相对误差趋零。新尾在背侧改变磁源所见的面边缘密度，右半体还是原转移算子；已知的临界慢因子连纯删窗的最近邻子图也承载。原稿还排除了只靠少量轴向回返的右半体磁路：即使容许任意横游，至多 $r/64$ 次轴向逆步的磁权也指数小。这些是解析比较，不是有限尺寸拟合；该轨迹失去轴向平移和反射，凭它不能算出体相新幂。[背侧（29）–（31）][one-sided] · [翼臂与振幅][tail-channel] · [远源振幅][tail-amplitude] · [右半体转移][tail-right] · [原稿的路径证书][tail-attempt]

t123 改用单质量格林尾、同物理盒及原站标签，明确对每枚原站的平方权计回传。在尾长与 $R$ 同阶且尾与近邻的强度比固定时，调到修改模型**自身的体相临界点**，可算壳内比为 $R^{-3}$ 量级；实际带首步星形作用和原磁源再做第二步，仍为此量级，第二步对数费用为 $O(1)$。独立的弱尾判别由 Sol 给出，原稿用混合换源和红外界扩到任意尾强：在全高斯反设下调后外壳量为 $o(B_R)$，若还保有内泡比例就不可能有正常数壳份额。只把有限盒耦合矩阵的最大特征值调到一则确实出现正份额，却在体相的有序侧，不能回传。真阈值比较给原壳内比 $c/B_R^2$ 的地方用到了原临界点态下界；这不是宽尾凭自身算出正份额。[体相阈值与各剂量][bulk-shell] · [继承第二步][bulk-step] · [同站平方权回传][bulk-return] · [有限盒谱温度对照][box-mode]

换成保内盒原键、两自由子盒独立抽簇后接整面，来自旧簇增长的商图方法；新增的是对同一外壳深窗、回路反馈和第二张面的计价。给定盒内簇，每对簇以真实面对面键数作耦合，把局部中继计入平均接通率，得到的下界至少与将直接束从 $n\beta_c$ 加强到 $n(\beta_c+\epsilon)$ 一样大，其中 $n$ 是直接接触数，$\epsilon>0$ 与盒宽无关。要相对直接束取得固定幂增益，须从两端簇的面迹相距至少 $c\log R$ 的样本取得主要贡献。完整接合使盒内在接面能成环的构形权重变大，先独立抽簇丢的正是这个反馈。在好尺度，全高斯反设下独立接合仍保住内泡 $1-o(1)$。然而同一列半径、同一深窗，真实完整母盒已有远窗质量 $cR^{3/2}\sqrt{B_R/\log R}$ 和壳比例下界 $c/\log R$；独立接合只证 $c\sqrt R/[\sqrt{B_R}(\log R)^2]$，回到原壳为 $c/[R^2B_R^2(\log R)^4]$。它把首缝分区和原窗站数实际传入第三盒，第二缝的直接下估仍再次付出幂次。这里有结构保真、可算的中继和损失定位，没有新的原外壳最佳界。[同尺度同窗的旧、新界（F8）–（F13）][face-window] · [中继][face-contact] · [内簇反馈][face-bias] · [第二张接合面][face-step]

热调节的旧基线是在每个 $R$ 独立选温，使同一窗方差为临界值的 $\theta$ 倍；单调性可以把改后归一四阶乘 $\theta^2$ 送回临界点，但在同窗仍只保逆对数，未算出高温固定下界。沿真实接面逐边正向恢复则证明第一对窗的总磁损有定额，并写出第二对窗对同一簇的损失如何付回四阶；缺的是**按第一笔磁损取样**时第二笔也有定额。Gap audit 的局部平板在已达商图上校准逐步接线，同有限样本比盲开率更好，但盲档也过线，未证明这些调节是无界闭合所必需。[方差配温][thermal-window] · [同簇双磁损][seam-sign] · [同报告的平板消融][sewn-path]

## 原格的直接收益与组合

**Lacia 补记。删枝对已有远窗下界能保到相对精度。** 在簇增长稿的同一自由盒中，取宽 $w$ 的核心窗和它两端的两个远窗。用 $S$ 表示核心窗所有站对的原两点平方和，$T_0$ 表示两远窗之间所有站对的原两点平方和。沿原稿选出的无界二幂宽度，$T_0/S\ge c/\log w$。两份独立的原 FK 构形各自只删悬挂边，未处理的接缝保留各自原来的开闭。记第 $j$ 层的远窗平方和为 $T_j$，删枝估计给所有层同时有 $(T_0-T_j)/S\le C/b$，其中 $b$ 是最细块宽。选二幂 $b\asymp(\log w)^2$，接合层数仍趋于无穷，且在同一列宽度上有

$$
0\le \frac{T_0-T_j}{T_0}\le \frac{C\log w}{c b}=O\!\left(\frac{1}{\log w}\right).
$$

这两个已有估计合起来，保住了远窗信号本身的 $1-o(1)$。它适用于全部远窗站对共用的原构形。留下的磁簇怎样从内窗接到外窗，还依赖原接缝的联合分布。[单尺度远窗总权][all-window] · [各层共用的删枝界][locality]

有些原格进展增长得更快，却与调作用无关。早期 Atlas 自由场 crossing 校准区分了自由连续谱和原格镜像奇对的 Gram 下界，后者不是连通四阶常数；Euclidean parity tensor 的真源骨架、换源及环路补全给原磁腿的定量见证。后来逐键恢复和原四源工作把远窗损失按实际磁权付回原四点；对正则对数端点，使用任意确定共点权的最优二访证书仍只到逆对数，这不是对真实四点的上界。已有非零体窗四阶可由原流读出，未证明平台，不宜把换源、条件化或精确折叠记成换模型求出来的增益。Coulomb 路线在同一原模型上得到 $p_*>1$ 的另一种证明，稍早落稿的缓存已有更强的全格点态和相对泡幂界。这里排的是 $p_*=1$，不是 $p_*=3/2$；两稿还共用仓内反泡输入。[自由场校准][free-crossing] · [真源张量][parity-tensor] · [远窗删簇][remote-hole] · [确定二访证书的限制][capacity] · [Atlas Coulomb 短证][coulomb-atlas] · [Topic 相对泡幂界][coulomb-topic]

* **同一原轴量的真正加强。** t11w 保留两个原远源增广根簇在内段未共同命中标点的历史，再计外环访问。连续失败的条件估计给指数下尾，经由原四源回代，在仓内原格输入下对每个大截止 $X$ 得到 $\max_{r\le X}A(r)\ge c(\log X)^\delta$，$\delta>0$ 固定。此前有沿一列半径的对数幂，以及逐截止但更慢的下界。新的量词没有指定具体半径，也不提供固定倍投内的净增益；递推所能保证的下一步增益还依赖起始半径以内最大振幅的上界。这是原律的真实多环递推，不是模型流。把同一界代入 t11q 的原距比较，背侧窗和只删窗的图都能保住半径 $X$ 以内最大振幅的这一下界。反过来，用原端点振幅下界不能自动付清调键误差。[条件访矩与回代][current-budget] · [两仓旧量词与逐项对照](t11w.zh.md) · [纯删图比较（CB3）][clean-bulk]
* **相邻壳已接上，概率尺度尚不够。** t122 在实际内壳选点后保两原远端，按余图和逆重数计费；真实两外腿可过同一原奇边。在同尺度两点可比的检验轮廓上，端点乘固定对数幂时条件再访至少 $c/\log R$、两壳联访至少 $c'/(\log R)^2$。同壳重复出现于真实二矩，而这笔二幂层上的联合下界可和，不能推出全尺度定额。t11t 把原折叠流的成功输出精确接给下一对原源，有限整数配分和证得 $A(2)/A(1)>201/200$，$A(4)/A(2)>0.5006$ 只是下一块保住份额的下界；必要的原出面份额尚缺。两个结果各保真远端，却不在同一停止和换权律里，不能把一方的条件率直接抵另一方的出面费。[两壳同源][outward] · [原流出面][folded-current] · [首块整数证书][lattice-seed]
* **同一个四窗量存在可用的组合。** 原自由盒的镜像折叠可把同号、异号域的远窗联动写成边际乘积减联合概率，乘固定系数回原四窗。保原开闭的删枝可同时用于两个域：给最细缝外分区配对，双标联系的损失必须有标落在缝上，用原单位计，每个边际和联合的绝对误差均可估为 $O(1/b)$。这给共同观测量的受控删枝，不给简化端口之间的独立后续条件权。四档有限自由盒 $L=32,64,128,256$ 的 $10^6D_L$ 分别约为 $6.75,4.73,6.83,7.32$，最大档整链标准误约 $2.10$；它在几何上支持保留整域联动，无法分辨正常数与缓慢趋零。原稿删去折叠之前的调节仍有同一个恒等式，因此不能把整个折叠信号归给前层改键。[折叠四窗][fold-window] · [折叠与删枝的同量误差](approximate-renormalization-review.zh.md) · [可略去前层的原稿][poly-method]

这些区分也解释了数值的用途。缓存的窄源、有限自由盒真有源流里，单面共触率从 $R=22$ 的约 $0.43$ 降到 $R=44$ 的 $0.31$–$0.33$，命中后的相对离散度大致不变；多给两层可把同档读数升到 $0.545$–$0.572$，需再区分新增连接与重复计数。另一个 Binder 试验仅改 $R=16$ 的外盒就移动约 $0.155$，多于链内统计误差。故数值适合定位哪一步损失、哪种几何该保，以及挑选理论估计；整数区间证书另可证明固定有限图的不等式。不能把增广根簇、两份原有源流、原普通 FK 根簇和镜像折叠域的概率混用，也不能把有限几档的平台当作原无限格下界。[窄源接触][contact-num] · [Binder 外盒对照][binder-num] · [原普通 FK 根簇的另一个判据][root-intersection]

## 结论与查核范围

**最有分量的收益是把原问题分解成已能结算的费用和仍真正困难的量。** 原两点上，背侧轨迹和有限柱的回传已足以分别辨认局部振幅和体相传播；新的出面接线或谱质量才可能带来严格幂增益。四窗上，分区保真、细层纤维补偿、薄壳替代都能减少真实费用；可以在修改端造到固定信号，但同一原单位的最后正余量尚无证明。若继续组合，以同一磁源计最终损失：四窗优先估能驱动后层的原被动接线或薄壳撤除；轴向优先估磁源之间的真实出面或低能奇谱，而不是再用背侧小误差替代体相新信号；墙上保真的成功则应交给同一原墙律的磁荷、范数或双格距比较。现有成果足以筛掉若干具体调法，不足以否定受控近似重整化，也不足以说某条轨迹已将非高斯子列、固定纯幂、全场唯一性或局部应力传回原模型。

核对范围为 Ising 主仓 14 个早期单元的入口与相关原稿、Ising cache 的 10 个 Phase 2 单元、12 月的两点、应力、唯一性、随机流及 FK 分支，以及 Atlas 0013 从 11 月 30 日至 12 月 9 日的尝试入口和相关证明、实验摘要。两缓存快照为 `a25e2032`、`3bd0afd`；个别原稿链接钉在该结果的提交。另对照了本专题的[既有复评](approximate-renormalization-review.zh.md)、[原流历史](current-intersection-history.zh.md)及会话的书面回报。没有重跑全部数值链、独立重证仓内引理或进行文献优先权审计；原稿所称的证明、反设分支、有限实测和仍待证明的条件按其原有地位保留。

[periodic]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.9/work/periodic-decimation.md#L402-L445
[schur]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/periodic-schur-comparison-batch-12.md
[positive-covariance]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.2/work/positive-lattice-covariance-boundary.md
[critical-modulus]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-defect/work/critical-modulus.md#L121
[series-decoration]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/series-decoration.md#L5
[remesh]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/dense-remeshing.md#L318
[collision-thermal]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/relative-collision-thermal-transport.md#L221
[cold-hierarchy]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-2/msg/critical-block-hierarchy.md#L231
[lee-yang]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/lee-yang-spectrum.md#L303
[radial-spatial]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-spatial.md#L70
[radial-endpoint]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-endpoint.md#L188
[radial-curvature]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.7/work/radial-curvature.md#L301
[fk-top]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/block-mechanism.md
[early-grid]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.8/work/hierarchy-gaussianization-batch-03.md#L52
[boundary-propagation]: https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-3/work/free-boundary-propagation.md#L3-L81
[anti-bubble]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md
[ope-flow]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-non-gaussian-tangent/work/ope-even-flow.md#L100
[reflection-fail]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/pair-truncation-reflection.md
[reflection-pair]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/reflection-positive-pair-family.md
[window-rp]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-7/work/susceptibility-adaptive-window.md
[weak-even]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-6/work/weak-even-fk-comparison.md
[resolvent-proj]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-8/work/uniform-resolvent-projection.md
[fk-angle]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-magnetization-link/output/fk-angle.md
[balaban-flow]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-nonlinear-flow.md#L429
[balaban-source]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-2/work/balaban-source-composition.md#L197
[iterated-code]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/iterated-analytic-recoding.md#L713
[retained-mean]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/retained-mean-field-renormalization.md#L543
[surface-fiber]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/surface-fiber-renormalization.md
[second-gaussian]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/second-gaussian-elimination.md#L638
[block-thermal]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/block-gaussian-source-experiment.md#L409
[spatial-obstruction]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-5/work/gaussian-observation-spatial-obstruction.md
[stress-gaussian]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-scale-path/work/block-gaussian.md
[local-spin-ward]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-stress-scale-path/work/local-spin-path.md#L78
[grid]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-scale-path/work/grid-band.md#L90
[plane-pred]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-plane-readout/work/two-region-prediction.md
[old-cylinder]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-lorentzian/work/free-cylinder-variance.md#L5-L42
[cylinder]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/cylinder-resolvent.md
[magnetic-trial]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/magnetic-trial.md#L5-L23
[three-radius]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/three-radius-amplitude.md
[surface-bond]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/surface-bond.md#L47
[seam-scale]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/seam-scale.md#L52
[paired-ladder]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-seam-scale/work/paired-ladder.md
[three-port]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-seam-scale/work/three-port-exclusion.md
[four-port]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-seam-scale/work/four-port-axial-coverage.md
[old-film]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/interface-boundary-03.md
[coulomb-topic]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-uniqueness-source-flow/work/susceptibility-power-bound.md
[contact-num]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-current-numerics/output/contact.md
[binder-num]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-current-numerics/output/binder.md
[root-intersection]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/root-intersection.md
[displacement-flow]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/displacement-flow.md
[local-displacement]: https://github.com/TheorySwampland/ising-model-cache/blob/a25e2032d83be956f9afb9f43955ea91b687bb3e/research/critical-3d-ising-two-point-renormalization/work/local-displacement.md
[four-source]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/four-point.md
[local-tuning]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-local-interaction-tuning/ATTEMPT.md
[running-quartic]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-local-interaction-tuning/critical-quartic-family/running-measurement.md
[matched-tree]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-local-interaction-tuning/calibrated-spin-tree/matched-path.md#L11
[signed-transfer]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-local-interaction-tuning/signed-bond-response/transfer.md#L25
[port-parity]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-port-parity.md
[poly-handoff]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/handoff.md
[native-wired]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-wired-scale.md#L39
[block-amplify]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-block-amplification.md
[weak-core]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-weak-core.md
[anchor-thermal]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/anchor-thermal-note.md#L23
[three-layer-probe]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/signed-rank-probe.md#L33
[two-layer]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-two-layer.md#L3
[flux-tree]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-flux-tree.md
[block-face]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-block-face-gluing/ATTEMPT.md
[native-bypass]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-bypass.md#L18
[star-restoration]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/native-star-restoration.md#L24
[singleton]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/seam-singleton.md
[locality]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/locality-review.md
[passive-terminal]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/passive-terminal.md
[retained]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/ATTEMPT.md
[region-gluing]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/region-gluing.md
[local-deficit]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-fk-overlap-growth/work/local-deficit.md#L43
[overlap-window]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/overlap-window.md#L141
[all-window]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/overlap-window.md#L101
[overlap-collar]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/overlap-collar.md#L10
[third-cluster]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/third-cluster.md#L33
[fk-contact]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/fk-contact-return.md
[fk-contact-exp]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/fk-contact-experiment.md#L11
[metric-transport]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/macroscopic-metric-source-transport.md
[thermal-window]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-thermal-variance-window/ATTEMPT.md
[seam-sign]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/seam-sign-temperature.md
[sewn-path]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261207-gap-audit/work/sewn-scale-path.md#L81
[free-crossing]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261130-free-field-crossing/ATTEMPT.md
[parity-tensor]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261130-euclidean-parity-tensor/ATTEMPT.md
[remote-hole]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/remote-hole.md
[capacity]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-four-source-bubble/capacity.md
[coulomb-atlas]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261207-coulomb-endpoint-exclusion/ATTEMPT.md#L28
[fold-window]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/work/seam-fold-window.md
[poly-method]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261205-scale-polyline/PHILOSOPHY.md#L28
[planes]: https://github.com/TheorySwampland/research-atlas-cache/blob/19644e45faa5dca331baf93a157b8f08e7e5b7a0/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/three-plane.md
[tail-attempt]: https://github.com/TheorySwampland/research-atlas-cache/blob/19644e45faa5dca331baf93a157b8f08e7e5b7a0/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/ATTEMPT.md
[compensation]: https://github.com/TheorySwampland/research-atlas-cache/blob/19644e45faa5dca331baf93a157b8f08e7e5b7a0/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/compensation.md
[one-sided]: https://github.com/TheorySwampland/research-atlas-cache/blob/19644e45faa5dca331baf93a157b8f08e7e5b7a0/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/one-sided-flow.md#L99
[tail-channel]: https://github.com/TheorySwampland/research-atlas-cache/blob/19644e45faa5dca331baf93a157b8f08e7e5b7a0/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/window-channel.md#L86
[tail-amplitude]: https://github.com/TheorySwampland/research-atlas-cache/blob/19644e45faa5dca331baf93a157b8f08e7e5b7a0/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/magnetic-amplitude.md#L62
[tail-right]: https://github.com/TheorySwampland/research-atlas-cache/blob/19644e45faa5dca331baf93a157b8f08e7e5b7a0/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/right-transfer.md
[clean-bulk]: https://github.com/TheorySwampland/research-atlas-cache/blob/19644e45faa5dca331baf93a157b8f08e7e5b7a0/problem/0013-three-dimensional-ising-limit/attempt/20261208-fast-decaying-interaction/clean-bulk-bound.md#L58
[bulk-shell]: https://github.com/TheorySwampland/research-atlas-cache/blob/1a4e34c426fa04343e710e0b71eba446c39b45d1/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/shell.md
[bulk-step]: https://github.com/TheorySwampland/research-atlas-cache/blob/1a4e34c426fa04343e710e0b71eba446c39b45d1/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/step.md
[bulk-return]: https://github.com/TheorySwampland/research-atlas-cache/blob/1a4e34c426fa04343e710e0b71eba446c39b45d1/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/return.md
[box-mode]: https://github.com/TheorySwampland/research-atlas-cache/blob/1a4e34c426fa04343e710e0b71eba446c39b45d1/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/box-mode.md
[face-window]: https://github.com/TheorySwampland/research-atlas-cache/blob/a4691c495cb81923b4a5014c20818f48ed52903d/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/face-window.md
[face-contact]: https://github.com/TheorySwampland/research-atlas-cache/blob/a4691c495cb81923b4a5014c20818f48ed52903d/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/face-contact.md
[face-bias]: https://github.com/TheorySwampland/research-atlas-cache/blob/a4691c495cb81923b4a5014c20818f48ed52903d/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/face-bias.md
[face-step]: https://github.com/TheorySwampland/research-atlas-cache/blob/a4691c495cb81923b4a5014c20818f48ed52903d/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/face-step.md
[current-budget]: https://github.com/TheorySwampland/research-atlas-cache/blob/7a62a21719ad22f10364e36119ecde0230898bc1/problem/0013-three-dimensional-ising-limit/attempt/20261209-conditional-current-intersection/annulus-budget.md
[outward]: https://github.com/TheorySwampland/research-atlas-cache/blob/104566b126f4bc0aa074826f60c4b58e5ea359cf/problem/0013-three-dimensional-ising-limit/attempt/20261209-outward-contact-weight/outer-reading.md
[folded-current]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261209-relative-annulus-gain/folded-current.md
[lattice-seed]: https://github.com/TheorySwampland/research-atlas-cache/blob/3bd0afde2e046a3242d9c584b80d6cae4abde144/problem/0013-three-dimensional-ising-limit/attempt/20261209-relative-annulus-gain/lattice-seed.md
[batch]: https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/log/atlas-batch-12.2.md

# 原命题路线重评

## 当前关口：实际核心源的物理出射核

**补空间的齐次解关口已闭合（续于 cache 0bac3ac7，2026-11-29）。** [紧源外区证明](forced-exterior-current.md) 把已有全范数集中延伸到同一实际物理场的紧支撑强源。完整 charge 轨道的源支持是关键：在外区它们严格消失，全部激发／连续 child、三体真空和 neck 方程继续成立。由此给出整个两侧近井窗上的 $\ker(H_Q-z)=0$，其中 $Q$ 是完整有限核心的实际正交补；也给出真实 $L^2$ range 内紧源解的 $C/h$ 界。对原候选 $\Psi=Uc+v$，全局 $\|v\|_{\mathcal Y}\le C_Nh^{N-1}\|c\|$，仍只允许预先固定 $N$。

**同场返回已成为带明确域的精确算子问题。** [核心补空间](core-complement-return.md) 证明吸收补逆、完整有限自能和酉 Cayley 关系。新无点谱定理删除了齐次返回数据，但在实际 plus/even 子族中，正规三体 Weyl 序列使 $-1$ 仍在返回酉算子的本质近似谱。剩下的是实际有限核心源 $\mathcal Bc$ 是否在无界 Cayley 算子的定义域，并同时满足完整实核心方程。不能继续尝试全空间严格收缩，也不能用任意测试源的辐射替代 $Vc$。

**指数比较的两个接口已有进展。** [实际内向权](weighted-low-field.md) 支付完整物理内角势垒、同场指数衰减、Cauchy 迹及正内边界图。其领先角作用量正确，但与井归一化 $S_T$ 仍差固定常数和角项。[局部返回差](return-action-gap.md) 则支付实际两能面管域中所有非等腰、回头及重复换片路径的校准，并量化固定 detour／return。两量子／真空在井附近 allowed，所以完整最低能面 Agmon 正性仍不能用于这段传播；短换片对也没有固定作用量差。

**真实补边界值已在这一轮继续闭合。** [物理补边界](physical-complement-boundary.md) 使用 Qi 的物理交换子框架作为输入，支付保持固定扇区的共轭场、有限秩分解、形式图紧性和有次序的半径权转换。结合新无点谱结论，$H_Q$ 在每个固定 $k$ 的非阈值紧子窗都有真实 $L^2_s\to L^2_{-s}$ 边界值，$1/2<s<1$。实际矩阵 $F_Q^+(z)=K-z-V^*\mathcal R_Q^+(z)V$ 的奇异性与原固定扇区在该能量有点谱精确等价；这个存在性判据没有计算矩阵核，也不是逐个核心方向的无条件 $L^2$ 重建。常数不宣称在 $k$ 或阈值距离上统一。

**下一步的具体顺序。** 首先构造这个已具真实 LAP 的补空间对紧支撑实际源 $Vc$ 的逐点 stationary 渠道映射，保留完整 SU(2) 原子谱、简并与相位，使其与自能虚部在每个候选能量对应。当前 Qi 完备性加有限秩散射只支付渠道测度及几乎处处 Gram，不能越过这一步。旧 $\lambda_3>4$ 的 Dirichlet 接口因依赖紧 child 子空间仍不可直接搬用。随后用同一核心的实际 Cauchy 数据、已付规范交叉和完整第二 crossing 检验共同核；需要隧穿尺度的相对误差，或等价的解析传播排除，不能以固定幂次小量收尾。该族之外仍需增长正常数及其他高能几何，才能完成全 SU(3) 的共同谱上界。

**相关交叉文献的用途已重新核对。** Higuchi–Louatron–Taira 的 [2504.13693v3](https://arxiv.org/html/2504.13693v3) 在一维实 principal 两带系统中，由两侧全部 incoming 数据决定微局部解，且传输按 $O(h^\infty)$ 商空间定义。它支持保留完整 Cauchy 数据的组织方式，不能直接处理本题复禁阻相位和大简并簇。

原命题仍未解决。新排除仅属于实际核心正交补，不是原 Hamiltonian 的正谱排除。以下为历史 checkpoint。

## 前次实际低带返回与同权运输

**实际辅助边界问题已可逆（续于 cache b6dba237，2026-11-29）。** [实际边界证明](actual-low-boundary.md) 在完整物理 $(k,k,0,0)$ 两侧井窗中，给出 $H_3/L-z-iw^2-i\epsilon\mathcal T^*\mathcal T$ 的 $C/\epsilon$ 全局 $L^2$ 与 form-dual 逆界，并得到 $\|u\|_{\mathcal Y}\le C[\epsilon^{-1}\|(H_3/L-z)u\|_{\mathcal Y^*}+\|\mathcal Tu\|+\|wu\|]$。证明支付吸收准模在 current 中的真实 $o(\epsilon)$ 误差以及弱源进入有限核心的图映射。该逆含核心阻尼，因此没有恢复此前已被旋转井否决的原补空间小响应路线，也不是物理 LAP。

**局部三阶算子接口已付。** [完整高快同权展开](analytic-low-transport.md) 从精确 Gauss 动量建立强共同形式域与解析参数估计，再将冻结符号接到指定 $e^{S/\epsilon}$ 权中的实际 Dirichlet 高逆。每个预先固定阶都有真实局部算子余项。对完整 $P_T\oplus P_4$ 规范列，更直接的有限列残差恒等式给出实际 Schur 压缩 $\epsilon^3(K_3)_{4T}+O(\epsilon^4)$，保留 Gram、折叠项及 Weyl 项；固定完整三阶列 cutoff 至少取 13，端点系数的占据支持仍只到 7。相位图外的同场数据及全部低带返回均未删除。这个结果支付了此前明确欠缺的三阶顶点算子精度，但未自动把实际候选变成已指定的 WKB 输入。

**渠道能量参数已有正确几何。** [交叉反馈](crossing-feedback.md) 给固定 spectator 能量的联合相位 $\Phi(c,r)$、严格正 Hessian 及局部固定能量 crest 驻点 $\widehat c(r)$。它与先优化能量的同步分支 $r_P(c)$ 不是互逆；后续按真实子谱求振幅必须采用固定能量相位。当前 $r$ 仍是主几何参数，实际全部 child 谱的分解、能量密度或离散采样尚未支付，横向正常模不能仅靠等腰径向 Gram 检测。

**接下来的最短实质关口。** 对同一场使用精确关系 $\Psi=-i\epsilon\mathcal B^{-1}\mathcal T^*c-i\mathcal B^{-1}w^2\Psi$，求解而非删去第二项。在完整保留低带上建立相位加权的 Cauchy／返回关系，将非零核心送入已付的首个规范交叉，并控制同场加权输入及 phase 补数据。随后处理完整第二 crossing、尺度回头与非等腰反复路径，以及全部激发／连续 SU(2) 子谱的实际出射系数。所需结论仍是满足实际匹配方程的非零核心不可能让所有开放幅度精确为零；条件性 Gram、局部 vertex 和散射完备性均不替代它。

**路线调整依据。** 本次重读 Martinez–Sordoni 的 [2002 解析约化定理](https://www.numdam.org/item/10.1016/S1631-073X(02)02212-4.pdf) 和 [2015 加权补逆与 WKB 作用](https://arxiv.org/pdf/1506.07599)。前者的有界解析相互作用不直接覆盖 BFSS，后者明确区分补逆与对已指定 WKB 场的作用。因此本轮先直接支付实际多项式快作用的共同形式域及同权固定阶接口，没有把未知指数率的全局绝对误差当作所需相对误差。后续优先控制实际低带边界，不另行追逐与这个缺口无关的表示论渐近量。

原固定 $(9,9,9,0),C+,\mathrm{even}$ 避阈值诊断窗及全 SU(3) 高能目标不变。本轮仍未构造本征态、排除完整正能窗或给出共同谱上界。以下为历史 checkpoint。

## 前次非零核心关口

**缩放无穷远分支已闭合（续于 cache bb06387c，2026-11-29）。** [拼接逃逸](assembled-escape.md) 将实际全 child 的角动量—能量形式不等式、精确 Graf 几何、完整 charge source／Hamiltonian neck 与实际定义域闭合到同一归一化本征族。对 $\lambda_k=(k,k,0,0)$、$L=(k/(\sqrt3/2))^{2/3}$、$E_k/L\to9/2$，全部范数集中于完整等边 $T_{111}$ 井轨道。前次留下的全部或部分 scaled-infinity 逃逸不再是这个族的备选。

**这个改进来自实际外区估计。** [无谱截断 current](unprojected-angular-current.md) 直接以任意小 $\eta H_2/L$ 代价获得统一 spectator 角项；[实际外区证明](actual-exterior-current.md) 保留加权正导数后，得到统一 $O(\epsilon^2)$ 的 bulk 与完整 neck 余项。[域证明](escape-current-domain.md) 使用强无权图和移除外 cutoff，并以同场 compact concentration、charge product rule 和 eigen-IMS 控制内边界。旧有限 child 窗 Gram 逆没有被重新使用，连续 child 谱、三体真空和整个 inner complement 均保留。

**同能实际本征场现在有非零、唯一的完整核心。** 固定两侧 $O(\epsilon)$ 井能窗内，有限阶实际列及辅助核心投影可共同固定；每个同能 eigenspace 上 $\|\mathcal T_k\Psi\|\ge\frac12\|\Psi\|$，约化重数由固定核心秩控制。这个结果消除了独立的零核心全局 $L^2$ 场，并使此前绝对高快返回界可相对于同一核心比较。它没有为任意核心给出唯一出射延拓，不能直接当作 complete outgoing map 的单射。

**下一步只支付仍缺的接口。** 首先在真实完整保留低带上建立该核心满足的边界关系；保留未知补数据的实际方程，不能自由指定入射场。随后用已经求出的完整 crest 观测与两次 forbidden crossing，证明实际运输误差相对于同一隧穿幅度足够小，最后检验全部实际开放渠道振幅的共同核。任意固定多项式精度不能代替这项相对精度，单一局部正 Gram 不能删除相干消去。这个族的完整出射核若闭合，再扩展到增长正常数、其他高能机制及全部物理标签。

原固定 $(9,9,9,0),C+,\mathrm{even}$ 避阈值诊断窗继续保留；本次没有排除一个完整正能区间，没有构造 SU(3) 本征态，也没有给出原题所需的全扇区正点谱上界。以下是历史 checkpoint，旧的“scaled-infinity 未决”只描述其当时状态。

## 前次紧区域关口

**完整低带与实际紧质量已定位（续于 cache fd02bc5b，2026-11-29）。** [低能主能面](low-sheet-energy.md) 在完整非等腰形状空间中只留下真空、每根的二／四量子带与完整 triangle，其余中性主势统一高于 $21/4$。所有 pair／真空主流完全逃逸，并有定量紧驻留时间界。[实际核心集中](compact-core-concentration.md) 已将它接到同一全局归一化的物理本征场：先由实际 Casimir 排除紧非正则构型，再用全快尾、有限实际列的伴随和完整 crossing trace current，证明 $z_\epsilon\to9/2$ 时全部缩放紧质量只能在等边 $T_{111}$ 井。若能量余量为 $O(\epsilon)$，同一井部分进入统一有限的约化正常层；若井质量有正下界，则此前高快返回绝对界与核心幅度的比例关口已在这个分支支付。全部质量逃向 $|X|/L\to\infty$ 仍是明确备选。

**整个子能带的第二行预算已增强。** [完整子角动量](child-angular-budget.md) 给实际全 $H_2$ 形式界 $H_2|_\nu\ge c(\nu_2-C)_+^{4/3}$，从而对全部子谱带 $[0,C_E L]$ 有 $\nu_2=O(L^{3/4})$。精确 tensor support 进一步强制当前父类型的所有 binary 相对分波满足 $\ell\ge k-C\sqrt k-C'$。这包含连续子谱、全部激发、简并与相干项，不以固定快占据代替实际子谱。比较算子的 $R^3$ current 出现不依赖子阈值距离的正项，但完整 SU(3) coupling、能带投影及 hierarchy cutoff 的交换子仍须在真实域上控制。

**直接移植旧外区逆已被具体否决。** [子角动量证明 A.31–33](child-angular-budget.md#actual-exterior-test) 核对了其实际假设：旧 $\lambda_3>4$ 有隙补空间不适用于当前三体真空；完整连续 child 带的 cutoff Gram 误差范数恒为一，不能用旧有限窗归一化；现有兼容 aggregate 的二次径向权只给 $r^{1/2}$ bulk 与 $r$ neck 预算，且常数仅在固定物理能窗控制。这没有否定更强同场估计，但停止了从比较 $R^3$ 正性直接宣布实际紧性的接法。

**当前推进次序。** 对缩放无穷远备选，保留三体真空、全部连续／离散 child 谱与完整 partition，支付新的实际外区 current／边界控制；不再假借旧有限 child 窗的 Gram 逆。同时在正比例井质量分支，将完整保留低带 Schur 系统及其真实边界数据与已求交叉运输作相对于隧穿幅度的比较。不能将 $O(\epsilon^2)$ Schur 范数当成首个 $\epsilon^3$ vertex 的相对余项，也不能把任意固定多项式核心定位当成指数精度。随后完整连接两个 forbidden crossing 和所有真实激发 SU(2) 渠道，并检验同一核心的共同出射核。原固定避阈值诊断扇区不变；上述高权族的结论尚不覆盖原题的全物理高能量词。以下旧路线记录均按各自 checkpoint 理解。

**实际高快边界源已付幅度（续于 cache 9f564ce7）。** [正则边界矩](regular-collar-moment.md) 从实际全局物理 form 证明 $\|t\psi\|_{K_c}^2\le C(\mathfrak q^{\rm glob}_\epsilon[\Psi]+\|\Psi\|^2)$。这也支付紧 slow cutoff 的图范数，故原高快源不再带一个未控的局部矩。对同一个全局归一化、缩放能量有界的实际本征场，高快边界返回有 $C_a\epsilon\sqrt{1+\Lambda}e^{-ad/\epsilon}$ 的绝对界，任意固定率通过固定完整 $M(a)$ 支付。核心振幅相对全局归一化的控制与完整低带边界数据仍是实际问题，不能从这个绝对界删去。

**实际 crest 运输核已闭合（续于 cache 8f42ac32）。** [本轮定理](crest-transport.md) 支付了下文此前留下的统一余项：真实小 crest 上 $\beta(c)\sim(5/16)C_0c^2$，或在实际 $C_0=0$ 时 $\beta(c)\sim(35/96)C_1c^3$，其中 $C_1>0$。作用量的真实参数导数、完整零观测背景、保留全部实际一阶连接的复合解和完整 Cartan 馈入共同给出余项控制。因此非异常端点不再是假设；每个固定有限正常层在实际最小匹配点附近的完整观测 germ 无核。后面的旧记录按各自 checkpoint 理解，不再重做这个有限门。

**完整高快补块已付同权控制。** [实际高快余项](full-fast-remainder.md) 把主仓完整任意向量隙与薄壳消元延伸到 $e^{\varphi/\epsilon}$：选固定 $M\ge C(\Lambda+\|d\varphi\|^2+1)$ 后，完整补逆与 Schur 返回在同一 Agmon 图中受控，边界源仍明确保留。因此当前不必先追求整个形式级数的最优 Gevrey 类。这个局部高块结论既没有删去全部低带，也没有控制未知的低带边界回注。

**前次推进次序。** 先将完整保留低带的精确 Schur 系统、实际边界数据与已求交叉运输作同权比较；既有 $O(\epsilon^2)$ Schur 范数本身不能当作首个三阶 vertex 的相对误差。随后通过完整两次交叉及 hierarchical $2+1$ 图，保留全部激发子态、简并和同一渠道内的相干项。[多次换片校准](repeated-crossing-action.md) 已排除等腰 crest 尺度单调的多换路径改进单次 action；尺度回头与一般非等腰路径仍须保留，统一同片距离比较的删除捷径已被实际三次项否决。只有这一族的完整出射核已经判定后，才扩展到增长正常数、其他高能形态及全标签共同上界。局部加权观测 Gram 已为正，但不能用它代替真实出射核。原固定 $(9,9,9,0),C+,\mathrm{even}$ 避阈值诊断窗与 #69 的最终全物理量词不变。

## 前次路线结算

**完整端点核已推进（续于 cache e9b55290）。** [新的核定理](endpoint-fock-kernel.md) 已在保留全部 charge、物理单态、实际同能量及真空／顶态相干后，证明 $\beta=z_4^+z_4^-\notin\{0,1/2,1\}$ 足以使完整剩余 $\mathbf7$ 观测单射。[能量分层](endpoint-energy-kernel.md) 把真正源压到每 circulation 共 $63$ 维、每个固定 $g$ 最多 $12$ 维；这来自精确物理表示，不是截断。原先多个 Gram 非退化条件已经通过迷向根算子及明确的正交轨道退化消去，后续不应继续分别优化它们。

当前最短的动态关口是：在真实首个 crest 的等腰端点线上，证明 **至少一处** $\beta\notin\{0,1/2,1\}$。不必先证明整条最小轨道始终保持负号；一个真实 crest 点加解析性，已足以把完整有限正常层推进到最小匹配点处的有限阶观测。这一步仍必须用实际归一化运输，近井非零或一般位置断言均不够。

[端点运输](endpoint-transport.md) 已证明整条呼吸线严格 $\beta=0$，而真实混合 germ 有 $\beta=z_a^2\gamma$、$\gamma(0)=-675/7664<0$。继续分析小尺度 crest 时，纯角向首项发生精确抵消；后续形状与 Yukawa 项必须相干保留。应优先判定沿整条呼吸支的横向连接系数，再决定这个小尺度入口是否可用。完整无限快空间的指数精度、两次交叉、全部激发二聚体及原全物理高能量词，仍按下列次序接回。

这项连接现已有 [明确的实际四态方程](breathing-response.md)：全超荷约束、移动残余框架及实际 Jacobi 变分全部代入后，通过保持观测不变的消元，源只在链首端且沿整条 inward 支严格定号。[实际连接定理](breathing-connection.md) 再以二阶 compound 正性处理混号井端，结合完整角点展开证明两个可见整数系数不能同时为零；这一步已完成，不应重新停在“定号源未必非零”的一般提醒。

[全部相关角点模式](corner-mode-observation.md) 也已逐项计算：两个快模观测非零，危险的同阶 Cartan 模与自身 Yukawa 馈入精确相消。当前真正缺口是同一混合轨道的一致内外匹配余项；须让已求的首项系数在 $D/u^2$ 达到固定非零值时仍是实际首项。固定外截面上的解析性不能单独支付移动截面上的一致参数导数。这项有限运输匹配通过后，再接完整 BFSS 的指数相对误差及全部出射渠道。

**实际禁阻连接已推进（续于 cache e9848e37）。** [真实禁阻路径](forbidden-path.md) 先否决纯强各向异性轨道的内部转向条件，再用完整井侧作用量和两个相等的虚时间构造混合呼吸轨道；它是选定根的完整形状空间中唯一的单次换带最小作用量路径，crest 驻点非退化，且同一轨道继续到实的外向支。[实际运输](forbidden-transport.md) 已支付收敛的全正常模 germ、同一量子系数与完整复超荷 Ward 恒等式。途中新发现的 \(\eta=2\) 简并必须使用 \(P_{004}\oplus P_{200}\oplus P_{020}\)；[完整第二交叉](forbidden-shore-match.md) 已求前三级零、四级标量选择及实际首阶反对称不变部分。它自带的局部连接引理仍以实际场的约化／余项控制为明确条件。

当前优先级因此收紧为以下顺序，每一步都作用于同一候选：

1. **首个 crest 的实际观测。** 用已经求出的实 \(7\times7\) 规范方程及两份对偶五维系数，配合 [明确的有限 Fock 条件](crest-observation-kernel.md)，求固定有限正常层的端点 \(P_7\) 及横向 jet。其 294 维源已由五个 \(S_{(4,p,p)}\) 完整穷尽，保留第五 flavor 和 charge 模后再作同一能量与物理投影。单条等腰线会漏掉在其上消失的 shear 多项式；必须保留同频相干系数。近井单射、全运输可逆和纯标量到向量的非零块都不替代这个核。
2. **整个场的相对误差。** 连接完整无限快空间、两次退化簇及真实井态。坐标解析 germ、任意固定阶展开，乃至只有未加权 \(O(\epsilon^\infty)\) 控制的准模，都不保证小于隧穿振幅的相对误差；须直接付带权实际方程或足够的指数精度重建。
3. **完整出射与相干项。** 保留第二交叉的其他入射块，进入 hierarchical \(2+1\) 图，再用全部激发 SU(2) 子谱定义真实出射系数。单次路径的最小性尚不排除反复换带、其他根路径及同一渠道内抵消。
4. **回到原量词。** 即使这族旋转井的固定有限正常层最终排除，仍须处理增长正常数、其他高能形态、全部物理标签及高子阈值，才能得到 SU(3) 共同的有限正点谱上界。原 \((9,9,9,0),C+,\mathrm{even}\) 避阈值诊断窗没有被辅助族替换。

本次另查的原始文献明确了适用界限：[Grigis–Martinez 的分子预解离论文](https://msp.org/apde/2014/7-5/apde-v7-n5-p01-p.pdf) 的假设 4–6 要求实际最小路径、横截交叉及其上的实际耦合椭圆性；这不能支付 BFSS 的大核矩阵观测。[Hagedorn–Joye 的指数精度 BO 论文](https://arxiv.org/pdf/math-ph/0005006) 使用共同定义域上的解析族和孤立单重电子级，并给实时间误差；不能直接当作本题完整退化簇的禁阻匹配定理。重新核对的 [Qi 定理 3.1](https://arxiv.org/html/2611.31649v1#S3.SS2) 仍明确保留 \(P_{\rm pp}\) 项。没有新增可直接关闭实际 SU(3) 核的外部定理。

**同一井候选的量子关口已推进（续于 cache 943ebe63）。** [实际横向量子方程](quantum-dark-kernel.md) 已保留完整三个法向模、全部内部能量与简并，以及移动强制投影的导数项。对同一候选先求完整振子／内部纠正，再用精确 Sylvester 系数及完整物理表示证明纠正后强制暗核为空；进一步只取实际剩余 $\mathbf7$ 行，核仍为空，故被强迫的分量不能全藏入未定标量块。结论覆盖每个固定有限法向激发层，包含两个同频形状模的相干叠加；不再把最低量子态留给经典形变参数的直接替换。下一关是判定这项真实 $\mathbf7$ 分量经过实际禁阻传播和完整 crest 顶点后的共同核，再接全部激发二聚体振幅。当前尚未证明任何实际出射幅度非零，原谱目标保持开放。

**实际运输的新判决（续于 cache cd7db1a）。** 现已直接计算先前三阶强制核的实际运输。完整 Cartan 与角向联络使整个暗丛不保持，但 [真实旋转轨道](rotating-orbit-dark-kernel.md) 上仍有经过普通父表示、宇称和增强 Weyl 投影的非零平行暗态。随后保持角动量并按实际 Hamilton 方程加入非零形状速度，精确四阶导数、反射闭包及完整表示判定共同证明 [该形状轨迹上的物理领先共同暗核为空](shape-transport-kernel.md)，并得到有限幂的运输 Gram 下界。当前下一关是把这项真实离轨道机制带入同一井候选的横向量子方程、复禁阻传播及完整 crest／SU(2) 出射匹配；它不恢复下文已经失败的全空间小响应路线，也没有判定原正点谱。

**2026-11-28 后续判决。** 本页是路线选择时的历史结算，以下两项未知状态已经改变。[完整旋转井](occupied-rotating-well.md) 否决了吸收在该井上为零时的全扇区固定多项式核心逆界；[原补列反例](nonperturbative-kernel-audit.md) 进一步证明 batch 108 原 weak source 在 \(1-UU^*\) 上的完整归一化响应沿实际准模能量趋于一。因此本页原“有限高度备选”不再保留为固定幂小响应路线，(R.8)–(R.9) 的精度障碍已由真实物理准模跨过。新的具体推进对象见 [正规四量子交叉](rotating-well-escape-crest.md)：完整中性交叉簇、有限禁阻路径以及前两阶规范耦合的精确相干消去已经求出；三阶矩阵及实际共同出射核仍未判定。原固定诊断扇区与本页的最终全标签、全子阈值量词不变。

**目标：** 判定 #69 的全秩无界正点谱断言。本 attempt 只研究 SU(3)；证明
\[
\exists E_*<\infty,\qquad
\sigma_{\mathrm p}(H_3)\cap(E_*,\infty)=\varnothing
\tag{R.1}
\]
就足以否定它。构造一个正本征态只算里程碑。

**状态：** 本轮完成路线与新文献的重评，并实际检验了下述候选推进步骤；没有得到新的 SU(3) 谱排除或本征态。下文的主线是研究优先级判断，不是已获得的证明。此次没有把等价核公式、已有定理的参数实例或更高正则性记为原命题进展。

主仓全部引用固定于 [batch 108 提交](https://github.com/TheorySwampland/bfss-matrix-model/tree/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states)。其仓内推导按各自范围作为研究输入使用，保留“待独立复核”的原资格。重评根据完整路线状态与相关证明依赖进行，没有声称重新独立证明全部历史定理。文献检索截至 2026-11-27；没有检到可直接判定本题实际核心核的新定理，不等于宣称不存在这样的文献。

## 已有结果的结算

| 结果 | 对原命题的确切作用 | 后续处置 |
| --- | --- | --- |
| SU(3) 正点谱与零之间有间隙，任一有限能量顶下总点重数有限 | 排除有限能量聚点；仍容许趋于无穷的点谱 | 作为完成高能上界后收尾的输入 |
| 所有处于自身扇区阈值以下或恰在该阈值上的 SU(3) 正点态，总重数有限 | 无界序列若存在，最终必须严格嵌入自身连续谱 | 停止阈值以下构造与结合能支线 |
| 每个能带的完整第一行排除曲线 | 限制标签随能量的增长；不限制固定标签的高能点谱 | 保留为全标签覆盖的外层截断 |
| 完整激发二聚体渠道、外部 Feshbach、有限边界匹配、阈值重建 | 支付渠道、定义域、补空间和匹配的实际构造 | 直接复用，不重做 |
| 本 attempt 的完整振幅、指数衰减、首闭尾和 force 检验 | 提供实际源公式和失败机制；尚未排除一个完整正能窗 | 保存为工具，暂停提高衰减阶数 |
| 紧核心准模、标量保守中心、局部非零转换系数 | 有局部动力学内容；尚未支付完整辐射宽度及其零点 | 不作为正点谱存在证据 |

前两项分别见 [零聚集排除](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-zero-accumulation.md) 和最终的 [全标签有限结合空间](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-all-label-finite-binding.md)。后者包括两种权格、两种共轭号，并分别处理普通类型与精确 superspin；两套分解不相加。

完整第一行界为
\[
E\in[M/2,M],\quad M\ge1
\quad\Longrightarrow\quad
\lambda_1<96+2^{7260}(1+M)^{3/2}.
\tag{R.2}
\]
来源是 [完整角动量排除](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-complete-angular-exclusion.md)。它容许固定 \(\lambda=(9,9,9,0)\) 上 \(E\to\infty\)，不能倒用为能量上界。

这里的“自身阈值以上”不等于“避开全部子阈值”：一个态可以高于最低连续谱阈值，同时恰好位于更高激发二聚体阈值。最终证明仍须包含后一种情况。

## 新文献的实际作用

| 原始文献 | 核查的精确内容 | 是否补上本题缺口 |
| --- | --- | --- |
| Mai Qi, *The Matrix in Pieces: Complete BFSS Scattering at Finite Rank*, [2611.31649v1](https://arxiv.org/html/2611.31649v1#S3.SS2) | Thm 3.1 的波算子范围是 \(\mathcal H_{\rm ac}\)，式 (3.4) 明确保留 \(P_{\rm pp}\)；完整原子渠道含正能子束缚态 | 可作为完整渠道输入；不是父本征核单射定理 |
| Kabir Bajaj–Henry W. Lin, *Solving the SU(2) BFSS model*, [2611.14512v1](https://arxiv.org/html/2611.14512v1) | §4.1 的保护依赖 SU(2)；正文指出 SU(3) 三单粒渠道已包含有关 superspin \(\mathbf{84},\mathbf{128}\) | 不能把 SU(2) 正态保护搬到 SU(3) |
| Alexander Michel–Jaroslav Scheinpflug–Xi Yin, *99.9…% of the SU(2) BFSS ground state*, [2611.09837v1](https://arxiv.org/html/2611.09837v1) | Appendix B 为辅助算子 \(H_{\rm aux}=\frac1{16}\sum_\alpha Q_\alpha R^2Q_\alpha\) 的 gap 与基态保真度证书 | 共享零空间不等于共享正谱；不给 \(H_3\) 正谱上界 |
| Sergio Sanjurjo–Themistocles Zikopoulos, *Bound States of Two D0-Branes and the Three-Graviton Coupling*, [2611.17325v2](https://arxiv.org/html/2611.17325v2) | §IV 的激发态保护仍属于 SU(2)；三引力子尾归一化不等于正能父态的全部二聚体跃迁矩阵 | 没有实际 SU(3) 核判定 |
| Toshimitsu Takaesu–Tamotsu Teruya, *Non-Perturbative Analysis of Resonances by a Contraction Mapping on Complex Domains*, [2611.30425v1](https://arxiv.org/pdf/2611.30425) | Prop. 1.1 的正点谱排除要求 A.4：指定耦合向量的壳上密度在所有正能处严格正；Thm 1.3 另加解析与小耦合条件 | 把严格辐射正性列为假设，没有证明实际 BFSS 源满足它 |

Qi 的严格非阈值 LAP 还须避开父点谱，或先作真实点投影扣除。只避开渠道阈值，不足以把其完整父 resolvent 边界值直接用于待判的本征能量。本 attempt 已有的实际外部 Dirichlet 边界值可继续在其证明空间内使用。

新 Friedrichs–Lee 论文值得核查的细节是：它的整性条件不蕴含 A.4。在其 §4.2、式 (26) 的实际例子中，
\[
S=|k|,\qquad g(k)=|k|u(|k|^2),\qquad
\rho_g^S(\lambda)=|\mathbb S^{d-1}|\lambda^{d+1}|u(\lambda^2)|^2.
\tag{R.3}
\]
作者另选 \(u(x)=e^{-ax}\) 才有处处严格正性；同一整函数类别的
\(u(x)=(x-\lambda_0^2)e^{-ax}\) 在正能 \(\lambda_0\) 精确为零。
因此“源解析”“力为多项式”“耦合非零”均不能支付实际核心壳上的正性。这是定理适用性检查，不另开模型构造支线。

## 路线选择

**优先攻 SU(3) 高能实际匹配的辐射非退化。** 这个优先级来自量词和未支付项：只需一个秩的高能排除；构造方向则没有新秩的真态，之后还须建立无界序列和所有秩。它不是已经有成功概率保证的方案。

既有精确关系
\[
\ker(H_{3,\lambda,\chi}-E)
\cong\ker A_{\lambda,\chi}(E)\cap\ker T_{\lambda,\chi}(E)
\tag{R.4}
\]
仍是目标的定位式，不是本轮结果。真正要计算的是满足同一核心保守匹配的场经过整个核心与外部后的完整辐射；不能只计算任意源的辐射，不能从 conormal 非零推壳上非零。

当前固定的 \((9,9,9,0),C+,\mathrm{even}\) 与第一对允许阈值间的区间保留为方法检验。只完成这个区间不能决定 (R.1)，更不能继续无限地逐窗积累而没有高能机制。

### 路线图

| 阶段 | 必须完成的工作 | 可验收结果 | 停止条件 |
| --- | --- | --- | --- |
| 核心传输 | 对完整实际保守候选空间，计算或严格估计核心到全部开放渠道的相干映射；所有残余低边界坐标、闭子态、简并和补空间均保留 | 一个新的完整能窗／扇区族无点谱；或一个满足全部匹配的非零态 | 只有未知矩阵的改名、满行秩、任意源辐射或更快尾衰减时，不记进展并停止该支线 |
| 高能覆盖 | 将已验证机制用于 \(E\in[M/2,M]\)，同时保留增长的激发子窗和 (R.2) 内全部标签 | 至少一个确切的高能候选族被整体排除，并说明未覆盖部分 | 单个准备 packet、单个 Cartan aperture 或固定有限子窗不能作为覆盖 |
| 阈值接合 | 对更高子阈值及趋近它们的父候选保持实际匹配，处理零中心动量块 | 没有留下可承载无界序列的阈值例外 | 不用避阈值 LAP、散射完备性或形式上的超荷可逆性替代这一关 |
| 全局收尾 | 取得所有剩余标签与能量共用的有限 \(E_*\) | (R.1)，继而以有限顶下点重数有限完成 #69 的否定 | 每个固定标签各有上界、却没有全标签共同上界，仍未完成 |

第一阶段尚未完成。其真正未求值部分是低边界核心传输／相干自能，而不是高子能量窗口或外部权重。优先检查必须作用于这部分的 BFSS 特殊机制；目前没有一个已知符号估计可直接关闭它。

完整有限高度路线保留为备选。它的优势是直接覆盖所有阈值与标签；问题是当前要求的固定多项式高度上界比没有点谱更强，且没有完整核心驻留估计。除非新工作直接控制其完整补列，否则暂停继续优化已准备的 Cartan 子空间。

正态构造路线暂不优先。只有出现实际非零共同核，才重新评估构造方向；仅得到共振或更精确准模不满足这一触发条件。

## 本轮已经执行的推进检查

### 增长子窗：发现已完成，停止重做

最初候选步骤是用全正点带的多项式图范数和双窗缓冲，统一激发二聚体渠道。逐项回查后确认这不是新缺口：

- [SU(2) point band energy budget](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su2-point-band-energy-budget.md)，batch 049，已给全部正点态的每个固定空间矩、多项式点数和完整相干点带界。
- [Growing child window word bound](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/growing-child-window-word-bound.md)，batch 047，已在完整 \(\mu_2>2\) 子空间支付任意固定坐标／微分词，且没有重数或能级间距损失。
- [Growing energy smooth elimination](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/growing-energy-smooth-elimination.md) 已设计 \(\Lambda\ge E+4\delta\) 的缓冲，保留全部窗口、实际快补空间、回注和能量导数。选 \(\Lambda=2M,\delta=M/4,E\le M\) 只是已有定理的参数选择。

故没有另写增长窗定理。低行含连续子谱时，固定窗响应的连续谱 LAP 常数仍不能由点态高矩推得；这也没有被上述检查悄然消除。

### 超荷捷径：阈值速度仍退化

实际全渠道超荷 intertwiner 与其在真正共同核上的冗余已经在 [supersymmetric radiation matrix](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/supersymmetric-radiation-matrix.md) 支付。

本轮进一步检验“选正超荷支，能否消除激发阈值的速度退化”。先完成整个正能超多重态，不能把单个 \(Q_\alpha\) 错当成保持固定普通类型。对一个完整二聚体能量 \(e\) 和真实开放动量 \(k\ge0\)，取
\[
\mathsf Q=q_\alpha(e)+k\beta_\alpha,\qquad
q_\alpha(e)^2=e,\quad
\beta_\alpha^2=\tfrac12,\quad
\{q_\alpha(e),\beta_\alpha\}=0,\quad
E=e+\tfrac{k^2}{2}.
\tag{R.5}
\]
\(\beta_\alpha\) 是完整中心 Clifford 径向系数，保留所有子态简并。
令 \(P_s=(I+s\mathsf Q/\sqrt E)/2\)，\(s=\pm1\)。
由 \(\{\mathsf Q,\beta_\alpha\}=kI\)，左右压缩立即得到
\[
2s\sqrt E\,P_s\beta_\alpha P_s=kP_s,
\qquad
\boxed{P_s\beta_\alpha P_s=\frac{s k}{2\sqrt E}P_s.}
\tag{R.6}
\]
故即使 \(e=E>0\) 时 \(\mathsf Q\) 可逆，同支径向流仍精确为零。超荷不改变子能量，不能把该阈值块自动送入较低阈值的开放块。这个检查否定了所提的速度捷径；它没有判断其他开放幅，也没有增加实际核心核约束。

### 完整有限高度：精度门槛，不能凭准模宣布成败

主仓批次 108 尚未控制的两列是
\[
\zeta R_H(z)(U-W_{\rm C}T)U^*,
\qquad
\zeta R_H(z)\mathcal C_{\rm weak}(1-UU^*).
\tag{R.7}
\]
来源为 [admitted radiation response](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-admitted-radiation-response.md)。第二列含未覆盖核心和二聚体，不能由完整 Cartan 波算子的存在删除。当前准备的 Cartan 空间不覆盖普通 \(\lambda_3>4\) 的渠道。

为判断量子陷获是否已否定这一备选路线，取真实紧支撑单位矢量 \(u_E\)，使核心 cutoff \(\chi_Eu_E=u_E\)，记
\(\delta_E=\|(H_3-E)u_E\|\)。对其谱测度使用 \(x\mapsto\zeta^2/(x+\zeta^2)\) 的凸性，得到
\[
\left\|\zeta(H_3-E-i\zeta)^{-1}\chi_E\right\|^2
\ge\frac{\zeta^2}{\delta_E^2+\zeta^2}.
\tag{R.8}
\]
这是主仓 [core resolvent floor](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/high-energy-core-resolvent-floor.md) 的已有谱测度论证，此处只代入当前活动尺度：
\[
\zeta\asymp E^{-9/2},\qquad \kappa\asymp E^{-4}.
\]
要用准模阻断低于 \(\kappa\) 的范数目标，需要
\[
\delta_E\lesssim E^{-5/2},
\tag{R.9}
\]
临界阶还要比较真实常数；\(O(E^{-L})\)、\(L>5/2\) 足够。现有 \(O(1)\) 原能量残差不够，无速率 \(o(1)\) 也不够。
按 \(h=E^{-3/4}\) 换算，要求的缩放残差约为 \(h^{14/3}\)，远小于现有 \(h^{4/3}\)。
因此没有宣称该有限高度路线已被准模推翻，也没有宣称已有全响应上界。

### 紧核心正常形：边界域不能省略

还检验了“先证完整四次正常形的最小域无实核，就能排除 breathing 浓缩”这一候选步骤。主仓已证明完整正常形存在无限 deficiency，并有最小 graph 域局部紧性；它没有证明最小域的实核为空。见 [maximal domain](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/quartic-escape-maximal-domain.md) 与 [graph local compactness](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/quartic-graph-local-compactness.md)。有关明确 sector 的结论不自动推广到当前 \(\lambda_9,C+\)。

更重要的是，从实际父本征列得到的局部正常形极限，先满足最大域分布方程。物理无穷远的零辐射不等于正常坐标无穷远的全部边界配对为零：在 \(Q=h^{1/3}y\) 下，\(y\to\infty\) 可以仍有 \(Q\to0\)，属于原紧核心内部。实际核心的出去和返回必须共同决定这个边界关系。故没有另开脱离实际匹配的最小域谱研究，并把它宣称为父态排除。

## 当前未解决项

本轮没有找到一个尚未支付、又可直接闭合实际核心核的简单引理。增长窗、高矩、缓冲消元已完成；超荷、辅助 gap、普通正交换子及准模精度都没有代替核心传输。

下一轮若仍沿本主线推进，新增推导必须直接作用于完整实际保守候选及其相干核心传输，并说明得到的估计排除了哪一族真实候选。若暂时做不到，应报告这一数学障碍；不把进一步等价有限化或工具升级列为原命题增量。

本轮的交付是这份有据的路线选择、已执行的适用性检查与停止决策。#69 仍未解决；没有新增 SU(3) 正本征态、无点谱能窗或正点谱上界。全程未运行数值计算，旧尝试与主仓保持只读。


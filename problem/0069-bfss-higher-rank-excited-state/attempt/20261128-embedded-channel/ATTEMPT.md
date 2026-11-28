# SU(3) 嵌入态的完整渠道匹配

**目标：** 判定 [Physics Atlas #69](../../problem.md) 所问的无界正点谱。本轮只研究 SU(3)；证明其正点谱有上界即可否定原命题。

**路线：** 原命题优先，以同一实际核心到全部开放渠道的传输为判定对象。本次检验了增长核心路线最强的未知关口：完整中性三占据旋转井给出任意指定阶的真实物理准模，从而否决吸收在该井上为零时的全扇区固定多项式逆界。后续框架须允许这种精度的准模，再控制实际辐射幅的精确零点。原固定普通类型 \(\lambda=(9,9,9,0)\)、正颜色共轭号、偶宇称及最低两允许激发二聚体阈值之间的紧区间继续用于诊断；最终结论须覆盖全部物理扇区和高能子阈值。

**状态：未解决。** 没有建立新的 SU(3) 正能本征态，没有排除一个完整正能区间，也没有证明 SU(3) 正点谱有上界。

**一句话结论：** 完整三占据带的高空间角动量井产生超出任意固定幂精度的物理准模，否决此前所选全扇区增长核心多项式吸收关口；实际嵌入态共同核仍未判定。

## 本次旋转井与核心关口判决

续于提交 b8fd9229d5877bceaadcf6494bea422f1cfc321a。完整证明见 [三占据旋转井](work/occupied-rotating-well.md)。这是对一个原先明确列为未知的充分关口的反证，没有把准模当成本征态。

完整残余 \(T^2\) 中性要求，在总快占据数为三时，三个有向根只能各占据一次，电荷形成两个方向的 circulation。因此整个带——包含全部 Bose/Fermi 装饰、Cartan Clifford 因子和带内简并——具有标量主势
\[
W_\triangle=|b^1-b^2|+|b^2-b^3|+|b^3-b^1|.
\]
在等边形状附近，它与整个快补空间有统一谱隙。

固定完整 rank-four 空间角动量后，正交 Jacobi Gram 矩阵 \(G\) 上的主势为
\[
\mathcal U_j(G)=W_\triangle(G)+\frac{j^2}{2}\operatorname{tr}G^{-1}.
\]
它在等边形状的全部三个形状方向都有严格正 Hessian。真实量子实现取普通 Spin(9) 类型 \((k,k,0,0)\)；精确径向离心系数为 \(\epsilon^2k(k+6)/2\)。分支与 Casimir 估计证明，完整快带简并只影响低阶矩阵，不能用其删除主井。

进一步用完整快补空间的纤维逆递推任意指定有限阶。各阶关于慢动量都是有限多项式，故修正列可实现为保紧慢支撑的有限阶协变微分算子；快加权图支付实际 \(L^2\) Taylor 余项。辅助矩阵井保留全部简并、精确父类型和 Weyl 约束，其本征场经实际列重构后满足
\[
\|(H_3-E_{k,m})\Psi_{k,m}\|
\le C_m L_k\epsilon_k^m,\qquad
\epsilon_k=\frac{\sqrt6}{27k},\quad L_k=\epsilon_k^{-2/3},\quad
E_{k,m}=L_k(1+O_m(\epsilon_k)).
\]
这里 \(\|\Psi_{k,m}\|=1\)，\(\rho/L_k\) 支撑在 \(2/9\) 的任意固定小邻域。每个 \(m\) 固定后再令 \(k\to\infty\)；不要求收敛的全阶展开。

在 \(h=E^{-3/4}\) 的原核心缩放下，残差为 \(O_m(h^{2m})\)。若吸收在 \(|x|\le A/h\)、\(A>2/9\) 内为零，则这些向量也避开吸收。因此不存在某个固定 \(N\)，使完整物理空间的吸收逆对所有小 \(h\) 都满足 \(Ch^{-N}\) 上界。原接口取充分大的 \(R(E)=AE\) 正属于此情形；[原框架](work/escape-framework.md) 的停止条件已触发。

空间标签随 \(E\) 增长，\(k\asymp E^{3/2}\)，所以该反证针对全扇区核心关口，不是原固定诊断窗的核计算。相同慢相空间点上的快带间隙，也不消除其他动量处的开放渠道。下一步须在允许超多项式小泄漏的框架中判定完整共同出射矩阵的精确核；有限阶正常形和散射完备性均不支付这一判定。没有新本征态、无点谱能窗或正点谱上界，全程未运行数值。

## 前次表示结构与实际约化推进

续于提交 829bc957465f84c617ead3673ac424e7f6b53183。完整证明见 [物理色支撑](work/color-reduction.md) 与 [Yukawa 及局部约化](work/yukawa-reduction.md)。本次没有改写原匹配方程充作新结果，而是计算实际算子所允许的表示和约化机制。

首先，完整 Clifford 模块的两种费米宇称分别满足
\[
\mathscr F_3^\pm\simeq2^{15}V_{(1,1)}^{\otimes16}
\quad\text{作为 SU(3) 色表示}.
\]
使用 2026 年 Biswal–Jeralds 的 type-A 张量积分量定理，并显式验证权条件，得到其色支撑恰为
\[
p,q\ge0,\quad p\equiv q\pmod3,\quad
2p+q\le48,\quad p+2q\le48.
\]
Gauss 约束据此给出所有物理态一致的 sharp 界
\[
\sum_a\|G_B^a\Psi\|^2\le576\|\Psi\|^2.
\]
所以高能缩放 \(h=E^{-3/4}\) 下总色动量为 \(O(h)\)。总色最高权趋于无穷不对应本题的高能极限；仍然无界的是轨道重数、空间旋转标签及可能的中间耦合标签。

随后直接计算实际 Yukawa 系数。色伴随生成元的对称乘积在 \(\mathbf1,\mathbf8,\mathbf{27}\) 上具有非零特征值 \(-6,-3,2\)，从而其反对易积张成全部实对称 \(8\times8\) 矩阵。完整 Clifford 括号链给出
\[
\operatorname{Lie}_{\mathbb R}\{\Gamma_I\otimes A_a\}
=\mathfrak{so}(128),\qquad
\operatorname{Comm}\{B_I^a\}
=\mathbb CI\oplus\mathbb C(-1)^F.
\]

更强的是，这个分类经过实际 Gauss 动能后仍可用于坐标依赖的局部投影。任意物理水平一阶 jet 先迫使与 \(H_3\) 对易的乘法矩阵沿水平方向常数；九个矩阵位于八维色空间，使机械连接的曲率张成全部规范方向，继而迫使它处处常数。因此完整物理空间上的 \(C^2\) 纤维乘法约化投影只有
\[
0,\quad I,\quad\Pi_{\rm even},\quad\Pi_{\rm odd}.
\]
这排除了由额外光滑局部费米子子丛提供精确保护的机制；空间旋转等非局部投影和单个本征态的相干消光仍未排除。

实际开放投影仍包含子 Hamiltonian 的径向谱切断，全部激发二聚体、简并和相干项保留。下一关必须控制真实谱切断后的全局传输；不能把上述系数 Lie 代数直接当作固定扇区内 \(\ker A_E\) 的作用，更不能由它宣布 \(T_E\) 单射。本次取得实际算子的结构定理，尚无新的谱排除或本征态。全程为解析推导。

## 前次共同 current 与核心推进

续于提交 9e7875b36ec15fe050f4003d8a39dce2a9269605。推导分别见 [共同 current 的正估计](work/joint-current.md) 与 [增长核心的响应](work/core-response.md)。本次沿同一框架处理两个此前未付的具体部分。

首先，构造三个 binary face 共用的 Weyl 不变二次齐次半径 \(\Phi\)，在深管中精确为 \(r_a^2/2\)。以同一个十八维场和共同 Hardy 权完成平方，得到
\[
\langle u,i[-\Delta/2,\mathscr A_\Phi]u\rangle
\ge\tau\int\nabla u^*(\operatorname{Hess}\Phi)\nabla u
+\kappa\int\mathcal W|u|^2,\qquad \mathcal W\ge\rho^{-2}.
\]
完整有符号 bi-Laplacian、两个不相容 Jacobi 权及一个明确对数分区的全部 kinetic IMS 均已支付。保留的退化 Hessian 动能还把实际 bulk 源的粗 current 费用改善到 \(C_{\varepsilon,\mathcal I}R^{-3}n_R^2\)。这个源预算尚须返回同一物理场；前次运输后的真实测试 \(\mathcal D_E^*\mathcal C_E^{-*}\mathscr A f\) 仍完整保留。

其次，在原固定扇区构造严格支撑于增长核心内的实际二聚体传播包，得到
\[
\|(P_h-1-iW_h)^{-1}\|\ge cR_h/h.
\]
因此物理接口 \(R(E)\asymp E\) 已强迫至少 \(h^{-2}\) 的损失；固定缩放紧核的更小损失不能直接使用。

对全标签核心分析有关的 principal SU(3) 旋转解，还证明七个形状零模的四阶能量在允许二阶径向松弛后全部抵消，并构造同一 Gauss、同一完整角动量下的精确路径，能量变化为 \(-96b^6+O(b^8)\)。它排除该点的局部能量极小值，未被升级为动力学不稳定或量子谱结论。

下一关是共同物理测试与完整图／源返回的加权控制，再接同一增长接口的核心上界。原共同核、无点谱能窗及 SU(3) 正点谱上界均未判定；全程没有数值验证。

## 前次实际运输推进

续于提交 db2cf9611793eddbf604a083ba95289ca07c8e3f，完整推导见 [同一实际场的正常形运输](work/actual-frame-transfer.md)。本次调整了列构造：保留旧物理正交分解和它已经建立的完整补空间逆，新列只承担可逆坐标变换。因此无需另做一个会产生新 Hamiltonian 源的辅助 Gram 归一化。

对完整新旧列差作严格中心动量 cap，并逐项支付真实 chart、fast graph、正常形 flow、原 exact Gram 和高频修补源。由此在同一个候选上得到精确式
\[
(K_0+aM_\Lambda-E)f=s_{\rm nf},\qquad
\|s_{\rm nf}\|_{Y_{b+6}}
\le C_{\rm pol}(\|f\|_{X_b}+\mathfrak S),
\qquad f=S^{-1}I_0^*\Psi_{\rm ext}.
\]
这里 \(a=m^{-5}\)，\(M_\Lambda\) 是完整有限 child 窗压缩，\(Y\) 是形式对偶空间。五阶 \((1-\Pi_\Lambda)\mathcal M\Pi_\Lambda\) 源没有删除：其直接 retained 分量由完整列差取得额外权，完整补空间返回则由旧混合列的一权界支付。全部激发二聚体、简并和相干项始终保留。

实际源预算先独立闭合，再对同一个 \(f\) 过滤并作合法零迹 current 配对。结果为固定 \(E_*,c>0\) 下
\[
T_C[f]+c(E-E_*)\langle f,af\rangle
\le C_{\rm coll}(E,\Lambda,R_0)\mathfrak S^2,
\qquad E>E_*.
\]
外部起点可承担能量、窗口和阈值距离的固定多项式费用；内 collar 的源常数不被当成远端小量。该式首次把前次完整 child 正性接到原实际匹配场，右侧仍是同一个核心的真实注入与完整返回，不能置零。

下一关收束到同一界面的跨 cluster current 与增长核心返回。继续提高单独远端余项的阶数已不是优先事项。本次没有新增本征态、无点谱能窗或全扇区正点谱上界；全程为解析推导。

## 前次实际源推进

续于提交 1a6563a0f2888785e121c577acd686a00dc4e713，详见 [实际系数的源图与完整回返](work/actual-source-graph.md)。本次沿原端部框架支付两个实际预算，没有重新选择核心候选态。

对原实际方程 \((K_0-E+W_E)u=s_0\)，保留精确高能余部
\[
h=(1-P^2)u=\frac{1-P^2}{K_0-E}(s_0-W_Eu).
\]
原 \(5/2\) 权增益与实际 parent 动量图插值后，固定有限阶 \(j\) 满足
\[
\partial_C^j h\in L^2_{b+2-j/2}.
\]
因此完整有限 child 窗上，原先卡在五阶的 \(r^{-6}p_C^2\)、\(r^{-7}p_C^4\) 等 post-five 源词可支付到六阶；高余部单独获得七权增益。实际内 collar 源、完整 high child 和 fast 重建始终保留。内部动量 cap 提高到 \(R^{3/4}\)，使实际 PM 尾有严格小量。

另由旧实际 charge 块证明
\[
B_0:X_b\to\mathcal D^*_{Q_0,b+1},\qquad
B_0^*R_0(E):L^2_b\to Y_{b+1}.
\]
这给完整五阶激发二聚体源再取得一权的路径，输出仍是形式对偶，未擅自升级为 \(L^2\)。完整回返的弱 current 只需控制同一列在 \(f,Af,af\) 上的作用；三阶 offblock 的六阶回返已经足够，无须先证明整个回返有十权增益。

运输核查同时找到具体障碍：新旧真实 chart 的微小 slow-base 位移，在任意高中心频率上并不 operator-small。下一步须 cap 完整列差，并支付精确正 Gram 的 Hamiltonian 源，才能把新正常形用于同一实际场；现有准备态的有限源展开不能直接充当这一步。完整 \(aQ_\Lambda\mathcal M\Pi_\Lambda\) 仍保留，实际匹配核没有被删除。这是源图与混合列估计的进展，尚无新增谱排除；没有数值验证。

## 前次框架与子块推进

续于提交 d8b77c49fd528647a881739715abb027399cc127，详见 [高能逃逸框架与完整子块估计](work/escape-framework.md)。停止扩展上一轮局部 jet／接触行，改以能推出原命题否定的三个实际关口组织工作。

新增的完整 child 形式界是
\[
\boxed{
\mathcal M+\frac19i[H_2,D_2]
\ge\frac{|\nabla U|^2}{16}+\frac{H_2}{18}
+\frac{T}{12}+\frac U6-\frac{592}{27}.
}
\]
它由十六个完整超荷的正平方得到，保留激发二聚体、连续子空间、简并及跨能级相干项，不使用内部能隙。在明确的五阶端部模型上，修正 current \(D_C+(5/9)m^{-5}D_2\) 的混合项可全部吸收，得到保留真实源的 \((E-C)\langle m^{-5}\rangle\) 控制。该子块结论不等于完整父 Feshbach 估计。

实际适用性检查定位了两项必须处理的剩余：原诊断扇区的 smooth Schur 完整回返目前只有五权增益，不能直接并入另一个 frame 的 \(m^{-5}\mathcal M\)；含 \(111\) 的扇区还要支付同一个场的 binary／regular 重叠。孤立分区的 \(R^{-2}\) 项不能靠推远界面吸收到 \(E R^{-5}\)。为此构造了三个 binary face 共用的 Weyl 不变凸 Cartan 半径，并精确保留其量子项和 kinetic IMS；真实物理提升仍未完成。

核心方面，现有 \(O(h^{4/3})\) 紧准模排除非陷获的 \(h^{-1}\)，尚未否定某个固定多项式损失。旋转膜文献也未提供完整 BFSS 的全阶紧准模。所选核心估计保持未知，且必须作用于同一真空端接口以内的增长核心，不能拿固定缩放核心替代。

下一步优先在新正常形的同一实际 frame 中计算完整五阶回返，再向跨 cluster 联合 current 推进。本轮没有实际共同核单射、完整无点谱能窗或 SU(3) 正点谱上界；全程没有数值验证。

## 前次共线核心检查

续于提交 712c0cf0266a2dcd0c5f158738a9be0c725c1748，详见 [同一核心场的共线 jet 检查](work/collinear-core-jet.md)。使用真实协变 occupation 提取而非另选准备态，证明当前 \((9,9,9,0)\) 普通扇区在严格共线层的第 \(N\) 个系数、第 \(j\) 阶法向 jet 若非零，必须满足 \(N+j\ge14\)。这是局部表示约束，不删除激发二聚体渠道，也不要求整个场只有 \(N\ge14\)。

另在实际三次顶点的固定弯曲方向上，保留全部 Bose/Fermi 装饰，算出同能 \(N=7\) 输入到 \(N=6\) 两个 circulation 目标块的精确右逆。它检出最低 \(N=5\) 正 Gram 未控制的相干抵消；完整法向 jet、直接输入、其他行及全局核心返回仍未支付，故不构造真实暗态，也不构成辐射下界。此次没有重复路线图，或把这个局部核查算作新的谱排除。

## 前次路线重评

续于提交 b96799440c6b90d42d9ae9973c40e719c5c21f77，详见 [原命题路线图](work/roadmap.md)。
本轮交付为有据的路线选择与已执行的适用性检查，没有新增谱结论。

重评区分主仓真正的谱结论、实际构造工具及尚未求值的判据。SU(3) 的有限能顶下点重数有限、全标签有限自身阈值以下点谱、完整第一行排除都保留为输入；无界序列仍只能来自高能嵌入态。
核查 Qi、三篇新 SU(2) 研究及新的 Friedrichs–Lee 共振论文后，没有发现实际 SU(3) 核排除定理。
其中新共振论文把壳上严格正密度直接列作假设，解析性不能替代它。

已实际检查并停止三项不能补上原缺口的步骤：增长二聚体窗及双窗缓冲属于主仓 batch 047、049 已有结果；正超荷支在激发阈值上的径向速度仍退化；正常形的最小域问题不能脱离完整核心回返独立选择边界条件。
完整有限高度路线保留为备选，只有控制其整个剩余补列才重新投入。现有紧核准模的精度也不足以否定所选多项式高度。

路线图按“完整核心传输—高能全标签覆盖—子阈值接合—共同能量上界”设置验收门槛。第一关尚未完成，未把它再写成核公式计为进展。原先的指数场、首闭尾和 force 检验保留为工具与失败记录。

## 前次核心力检验

续于提交 a3857f449af6f0517b25b7496cecb657d90f631e，完整推导见 [实际核心力检验](work/core-force-test.md)。
本轮优先直接检验原匹配核，没有继续增加外部衰减阶数。

对同一候选 \(c\)、完整实际源 \(j_E(c)\) 及零辐射场 \(f_E(c)\)，取完整有限内部窗的 dilation \(D_\Lambda\)，得到
\[
\mathfrak B_E(c)
=2\operatorname{Im}\langle D_\Lambda f_E(c),j_E(c)\rangle
-\mathfrak C_{V_E}[f_E(c)]
=\langle f_E(c),i[H_\Lambda,D_\Lambda]f_E(c)\rangle .
\]
这里 \(\mathfrak C_{V_E}\) 是完整非局域形式的交换子配对。
保留全部简并和不同内部能级的相干项后，实际 child 力乘子满足
\[
\langle f,\mathcal Mf\rangle
\ge \|f\|^2 b\!\left(
\frac{(2\langle f,H_\Lambda f\rangle-\mathfrak B_E(c))^2}
{4\langle f,H_\Lambda f\rangle\|f\|^2}
\right),
\]
其中 \(b\) 是主仓单能级力下界的显式函数；\(\|f\|>0\) 才使用此归一化。
父能量不能直接替换函数中的有效能量，核心注入项也没有远区小因子。

进一步在原紧核心、同一固定物理扇区构造径向高频测试场，证明包含正 force-square 的完整 SU(3) 交换子有负的 \(k^2\) 主项。
这否定了这一具体全空间正交换子闭合；测试场没有被当成本征候选。
当前仍未在 \(A_*c=0\) 上控制注入项、证明总出射幅非零，或构造其共同零点。

## 首闭尾增量

续于提交 88b68a3f6f2c7767081892b0874043dae5a5e860，完整证明见 [首闭渠道尾](work/closed-channel-tail.md)。
固定原核心 \(c,A_*,T_*\)，只把同一物理候选场传输到更远界面，并精确扩大内部保留窗。
所需更强分离指数由实际补空间谱隙支付，不改变候选态。

令 \(\kappa_2(E)=\sqrt{2(e_2-E)}\)。对全部开放幅精确为零的实际候选，得到
\[
f_E(c)=U_2a_2(c)+h_E(c),\qquad
h_E(c)\in\mathscr X_{\gamma_1(E)},\qquad
\gamma_1(E)>\kappa_2(E),
\]
其中 \(a_2(c)\) 保留 \(e_2\) 的全部简并。
若 \(a_2(c)\ne0\)，完整物理场具有所有低于 \(\kappa_2\) 的指数矩，而临界指数矩发散；
若 \(a_2(c)=0\)，完整场获得严格更高的 \(\gamma_1\) 指数矩。
开放分量仍保留闭尾驱动的 \(O(r^{-5/4}e^{-\kappa_2r})\) 项。

这个尾向量由同一实际核心的有限矩阵精确给出：
\[
a_2(c)=-C_2^{-1}Z_2^{>}c,\qquad
Z_{<,R}c=Z_{\rm o}^{>}c-B_{{\rm o}2}C_2^{-1}Z_2^{>}c.
\]
\(C_2\) 可逆，\(B_{{\rm o}2}=O(R^{-5/4})\)，但两项的相干抵消仍须在同一个 \(A_*c=0\) 上判定。
闭尾本来允许非零且不携带出射通量；把 \(a_2=0\) 额外加入原本征方程会错删候选。
当前没有获得这个实际抵消的排除下界，也没有构造共同零点。

## 前次增量

完整证明见 [指数场与核心迹检验](work/exponential-field.md)。本节续于首次提交 9f6e40e0da06839047772ef17c390f9f57ffc839，沿用同一个扇区、能窗及实际源。

把实际 \(V_E\) 的多项式小量与补空间逆的分离指数界放到单位径向区间上插值，得到
\[
\|V_E\|_{\mathscr X_\gamma^0\to\mathscr Y_\gamma}
\le C_{\gamma,\theta,I}R^{-\frac52(1-\theta)},
\qquad 0<\gamma<a\theta,\quad0<\theta<1.
\]
使用开放终端逆、闭合 Dirichlet 逆和显式零迹修正，在指数空间构造解，再用普通一阶图空间的收缩唯一性与同一个实际零辐射场识别。完整物理重建给出
\[
T_Ec=0\ \Longrightarrow\
e^{\gamma(\widetilde r-R)}\Psi_{{\rm ext},E}(c)\in L^2_{\rm phys}.
\]
这一步使用真实的指数分离界，超出了既有逐阶多项式/Schwartz 衰减；全部闭渠道与物理补空间均保留。

指数构造进一步定义有限开放迹矩阵 \(Z_E\)，并得到
\[
T_E=-S_EZ_E,\qquad
S_{0,E}=-\operatorname{diag}_{a\in{\rm o}}
\frac{\sqrt{k_a/2}}{h_a^+(R)},\qquad
\|S_E-S_{0,E}\|\le C_IR^{-3/2}.
\]
因此 \(S_E\) 在固定窗口内一致可逆，实际共同核精确改写为
\[
\ker(H_{3,\lambda,+}-E)\cong\ker A_E\cap\ker Z_E.
\]
这是同一实际核心的等价有限迹检验。已支付的下界只属于 \(S_E\)，不能替代尚缺的 \(Z_E|_{\ker A_E}\) 下界。闭渠道的非零指数尾仍然允许，指数衰减自身也不排除核心匹配。

## 首次增量

完整推导见 [嵌入渠道匹配](work/embedded-channel.md)，核查见 [审查记录](output/review.md)，固定来源见 [来源记录](input/source.json)。

沿用主仓已经构造的实际全局 Feshbach 相互作用
\[
V_E:X_q^0\longrightarrow Y_{q+5/2}
\]
及其物理补空间重建，在固定无阈值窗口内得到
\[
\|V_EG_0^\pm(E)\|+\|G_0^\pm(E)V_E\|
\le C_I R^{-3/2}.
\]
原先容纳阈值块的统一估计是 \(O(R^{-1/2})\)。本轮保持已经支付物理边界值的权重 \(1<s<5/4\)，先使用实际 Dirichlet 外部 resolvent 的复能量构造，再取实轴边界值。

对同一实际有限匹配数据 \(c\)，令 \(j_R(c)\) 为其完整边界 lift 经物理补空间消元后的源。把全部保留渠道分成开放块 o 与闭合块 c，定义
\[
Q=V_EG_0^+,\qquad
D_{\rm c}=1+Q_{\rm cc},\qquad
L_{\rm o}=1+Q_{\rm oo}
 -Q_{\rm oc}D_{\rm c}^{-1}Q_{\rm co}.
\]
完整出射振幅是
\[
\boxed{
T_R(E)c=
-\Gamma_{0,\rm o}L_{\rm o}^{-1}
\left[j_{\rm o}(c)
-Q_{\rm oc}D_{\rm c}^{-1}j_{\rm c}(c)\right].
}
\]
其中全部简并子空间、相干项、快补空间、高内部能级和高边界模反馈均保留。相应算子估计为
\[
Q_{\rm oc}D_{\rm c}^{-1}=O(R^{-5/2}),\qquad
Q_{\rm oc}D_{\rm c}^{-1}Q_{\rm co}=O(R^{-4}).
\]
它们是算子上界，不能把实际源的闭合分量删除，也不能推断某个振幅精确非零。

进一步给出全阶收敛展开及余项，以及作用在实际保守候选空间 \(K_R(E)=\ker A_R(E)\) 上的充分单射证书。该证书需要一个尚未获得的限制奇异值下界。本轮没有把一般测试源的辐射性质计为该下界。

同一核心候选场在不同外部界面的出射振幅完全一致。因此增大 \(R\) 改善级数收敛，却不会改变原核心范数中的出射 Gram 或其核。完整源与核心迹传输必须随界面一起保留。

## 实际核判定停在哪里

主仓已有的精确有限匹配为
\[
M_R(E)=A_R(E)-iT_R(E)^*T_R(E),\qquad
\ker(H_{3,\lambda,+}-E)\cong
\ker A_R(E)\cap\ker T_R(E).
\]
这一有限化、Fano 公式以及辐射映射满行秩都是继承结果，本轮没有重复记为新的谱进展。

仍须在同一个非零 \(c\in\ker A_R(E)\) 上判定
\[
\Gamma_{0,\rm o}L_{\rm o}^{-1}
\left[j_{\rm o}(c)
-Q_{\rm oc}D_{\rm c}^{-1}j_{\rm c}(c)\right]
\stackrel{?}{=}0.
\]
当前未证明这个共同核平凡，也未构造其中的非零向量。只求闭合/非辐射子空间上的压缩核心方程会漏掉其与辐射方向之间的匹配方程。

后续的指数构造已将同一个零振幅条件等价写成 \(Z_Ec=0\)，但仍须保留完整 \(A_Ec=0\)。两种表示具有完全相同的待判定核。

Qi 定理 3.1 的散射完备性作为明确输入：完整原子渠道穷尽绝对连续子空间，点谱仍独立保留。它不决定上面的共同核。最终的 SU(3) 正点谱上界还需要覆盖所有物理扇区及可能承载本征值的高能阈值；单个无阈值窗口的结论不足以完成该量词。

## 工作边界

只新增本尝试。题面、旧尝试及 BFSS 主仓均保持只读。没有运行数值计算、谱对角化或数值截断。三项并行解析核查分别检查了渠道与扇区、Qi 的边界值范围、实际匹配与闭渠道反馈；最终公式另经交叉复核。旧定理的完整依赖链作为固定版本研究输入使用，其状态与本轮推论在正文中分别标明。


## 固定诊断类型的稳定子分支（本轮）

续于本轮提交。为避免把高权旋转井的 \((k,k,0,0)\) 当成原固定诊断扇区，单独计算了 \(\lambda=(9,9,9,0)\) 的精确
\(\mathrm{Spin}(9)\to\mathrm{Spin}(8)\to\mathrm{Spin}(7)\) 分支：
\[
\operatorname{Res}^{\mathrm{Spin}(9)}_{\mathrm{Spin}(8)}V_{(9,9,9,0)}
=\bigoplus_{r=0}^{9}V_{(9,9,r,0)},
\]
以及
\[
\boxed{\operatorname{Res}^{\mathrm{Spin}(9)}_{\mathrm{Spin}(7)}V_{(9,9,9,0)}
=\bigoplus_{s=0}^{9}\bigoplus_{t=0}^{s}(s-t+1)V_{(9,s,t)}.}
\]
父表示限制后出现的 Spin(7) 不可约分量总重数为 220；这不是实际 fast–parent Hom 空间的维数。相应父、Spin(8)、Spin(7) Casimir 见 [fixed-sector-branching.md](work/fixed-sector-branching.md)。

这给出原诊断扇区真正需要的约化空间：\(\operatorname{Hom}_{\mathrm{Spin}(7)}(V_{(9,9,9,0)},\mathcal F_{\rm fast})\)，而非一个 invariant scalar seed。collinear 逆平方算子必须保留 fast–parent 耦合 \(C_8(T)=C_8(S^{\rm fast})+C_8(J^\lambda)-2S^{\rm fast}\cdot(J^\lambda)^t\)，不能只代入父 Casimir。

**状态与下一步：** 目前只完成父表示的分支账本；尚未计算完整 fast/Clifford fiber 中 220 个块的实际重数与 crossing 矩阵元。下一步应先求这些稳定子类型在完整三占据及相邻共振占据中的重数，再构造固定 \(\lambda\) 的有限矩阵 radial operator。没有由此得到辐射下界或谱结论；没有数值计算。


## 固定父类型的实际快模支撑与角动量下界

续于本轮。把父表示 branching 与真实 fast fiber 接合，见 [fixed-type-collinear-angular-bound.md](work/fixed-type-collinear-angular-bound.md)。主仓的完整 fiber 为 \(\mathcal F_P=U^{\widehat\otimes6}\)、\(\mathcal F_T=U^{\widehat\otimes7}\)、\(\mathcal F_D=U^{\widehat\otimes8}\)，其中 \(U=V_8\oplus S_+\oplus S_-\)，且 Cartan Clifford 模块的四个 \(U\) 因子已计入。故 Spin(8) 第一最高权坐标上界分别为 6、7、8。

而父类型 \((9,9,9,0)\) 限制到 Spin(8) 的所有分支均有第一坐标 9。次数 \(l\) 的法向谐波最多增加第一坐标 \(l\)，所以任何非零 collinear Taylor 分量必须满足
\[
l\ge3\ (P),\qquad l\ge2\ (T),\qquad l\ge1\ (D).
\]
相应径向密度共轭后的逆平方系数至少为 \(143/4,99/4,63/4\)。这不是精确 Hom 分解，也不保证最低阶出现；其余最高权坐标还可能提高最低阶。它明确说明原固定父类型不能由 invariant scalar seed 或固定方向 packet 代替。

**下一步：** 计算 \(V_{(9,9,r,0)}\) 与 \(\mathcal F_j\otimes\mathcal H_l\) 的实际 Spin(8) tensor-product multiplicities，随后在允许谐波的完整径向矩阵系统中计算 crossing/Yukawa 映射。尚无辐射单射或谱结论。


## 更强的固定类型最高权支撑界

上一节仅使用第一坐标所得 \(l\ge3,2,1\) 是正确但很粗的界，现由完整 Spin(8) 支撑函数优化取代。对父分支 \((9,9,r,0)\)，取 dominant 泛函 \((1,b,c,d)\)，并用单根完整 fiber \(U=V_8\oplus S_+\oplus S_-\) 的支撑函数 \(\max\{1,(1+b+c+d)/2\}\)，得到
\[
\boxed{l\ge18-n+\max(0,r-n/2)},
\]
其中 \(n=6,7,8\) 分别对应 \(P,T,D\)，整数向上取整。故 \(r=9\) 时最低必要次数分别为 \(18,17,15\)，径向逆平方系数至少为 \(1763/8,1599/8,1295/8\)。完整推导见 [fixed-type-collinear-angular-bound-sharp.md](work/fixed-type-collinear-angular-bound-sharp.md)。

这是必要权支撑，不是实际 tensor-product 分解；不可把它写成 crossing 单射。先前粗界仍成立但不再作为有效估计。下一步应在这些高次谐波空间计算完整 multiplicities 和 Yukawa/bend 矩阵。


## Spin(8) 手征分辨修正

对精确 multiplicity 计算，不能把每个一量子因子写成 \(V_8\oplus S_+\oplus S_-\)。真实因子是 \(U_\pm=V_8\oplus S_\pm\)；只有限制到 Spin(7) 后两者才同构为 \(1\oplus7\oplus8\)。完整占据的手征因子数为：\(P=(3,3)\)，两个 triangle circulations 分别为 \((3,4),(4,3)\)，\(D=(4,4)\)，次序为 \((n_+,n_-)\)。物理 Cartan Clifford 已贡献其中两正、两负因子。

用 \(h_\pm(1,b,c,d)=\max\{1,(1+b+c\pm d)/2\}\) 重新优化，得到 orientation-resolved 必要界：
\[
P:\ l\ge12+\max(0,r-3),\quad
T_+:(3,4):\ l\ge11+\max(0,r-3),
\]
\[
T_-:(4,3):\ l\ge\lceil11+\max(0,r-7/2)\rceil,\quad
D:\ l\ge10+\max(0,r-4).
\]
因此原先 chirality-blind 支撑界仍然有效，但合并的 24 维 \(U\) 不能用于精确 Spin(8) multiplicity 计算。详见 [chirality-resolved-fixed-type-support.md](work/chirality-resolved-fixed-type-support.md)。下一步按这四种真实张量积计算 character multiplicities，再压缩实际耦合矩阵。

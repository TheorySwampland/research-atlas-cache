# 接续结果

开始日期：2026-10-27；最近接续：2026-10-28（Asia/Shanghai）。

## 结论

本尝试从源单元提交 8fd695b4692cba500887221f9a827c61d0c0cb93 的未闭合项出发，经过十一个连续批次得到以下推进：

1. 点或曲线 Mori 基底与 Picard 数一曲面基底的混合配对可闭合。因此在源项目的精确半稳定 K3 链框架内，每端的终端基底现在可为点、曲线或 Picard 数一曲面，任意组合。
2. 高 Picard 数曲面基底在共同实际底映射情形可控；进一步，对合生成有限群且两收缩配置的完整群轨道并集负定时可控。最新证明已不要求两配置相同，并保留共同收缩中消失的判别式分量。对合无需交换，群阶自动不超过 $16$。
3. 完整判别式 trace 约束排除所有非零齐次分配方向。对固定 K3、固定对合对及固定 trace 上界，预算无界必迫使两对合共同保持一个 genus-one 边界纤维化；此结论尚未跨变化的几何数据统一。
4. 共同 genus-one pencil 的三种底作用、可约纤维、水平出现项及水平例外边界收缩已统一处理：质量、亏格、完整判别式与终端／整链拓扑仅额外依赖整数 $H=F(E_1+E_2)$。固定除子含亏格至少二分量的一端满足 $FE_i\le171$。第七批新增椭圆固定分量子类：单端界为 $9$、$18$ 或一般的 $36$；两侧固定椭圆类相同时 $H\le72$，双双椭圆时进一步为 $18$。这些结论逐条保留共同类条件及原整链假设。
5. 第六批的实际 $(2,3)$ K3 cap 已展示水平例外及指定 pencil 次数无界。第七批用 Coble 覆盖构造实际光滑有理 cap 和真实 scaling MMP，再通过同一 cap 的成对标记证明 $\min_F F(E_1+E_2)\to\infty$，最小值遍历全部共同 primitive genus-one pencils。因此仅凭个别 cap 条件，优化 pencil 也不能自动控制 $H$。第八批证明，实际共同极化严格排序却排除了不同 Coble 收缩标记组成同一条匹配链，即使允许额外普通光滑边界曲线吹起。这保留了单 cap 结论，并闭合其双端实现障碍。
6. 完整加权最小选择子截面环的权 $-3$ 在一个数值分支消失，在另一分支由三次常数和四次线性值检测。第六批新增三阶矩对称和四阶矩结合条件，构造有限中心商；真正积分后该商必须半单且其局部迹满足有限整数谱。固定公共商条件还把充分维数比较降为 $\dim M>p_M+q_0+d(d-1)/2$，但尚未找到满足它的实际非零方向。
7. 可积分三次类的 lci 固定中心局部迹只能是零或正负中心长度。因此 $|\tau|>\operatorname{length}H_\xi$ 强制非 lci 固定中心；Gorenstein 性进一步迫使该中心切空间维数至少七，并产生更强的有限 Jacobian 子式证书。没有把 canonical/Gorenstein 假设误当成排除非 lci 奇点的条件。
8. 第七批从完整 canonical 固定除子及全部移动基点得到实际三次生成元数的两个上界，因而给出新数值子分支，迫使可积分方向具有非 lci 固定中心。一个显式 septic 有限模块又把保留四次相对切向方向的中心缩减至至多 $w$ 个；完整 Jacobian 公式保留权一与权四变量的耦合。尚未在实际非零方向上完成排除证书。
9. 对一般高秩底项，只保留每端一个法类交数上界不足以控制分配质量。固定 K3 上有明确数值反例；该反例同时明确违反实际锥曲线判别式有效性，故没有构造目标 CY₃ 反例。
10. 第八批得到不依赖共同 pencil 的负定支撑定理：初始法丛和若由负定有效配置支撑，则全部边界吹起和内部 link 缺陷之和恰等于该实际除子。再要求个别法类落在支撑空间、两端限制像均包含该空间，便有精确秩 $\operatorname{rank}\delta=22k+\dim(I_-+I_+)$。对同一有理分歧除子的单节点双覆盖端帽子类，任何满足源框架全部假设的平滑都有 $h^{1,1}+h^{2,1}\le62$；同商 Coble 子类进一步为 $h^{2,1}=10,\ h^{1,1}\le16$。
11. 加权方向把 $|c_a|\le\ell_a$ 推广到嵌入维数七的全部非约化固定中心。同为嵌入维数七的约化中心有精确关系字符公式；迹绝对值至少三迫使最小局部理想包含于 $\mathfrak m^4$。实际切空间上的非零不变二次初始关系恢复长度界，由此给出新的全局必要证书。更高嵌入维数及低次关系退化的约化中心尚未排除。
12. 第九批证明，垂直于 primitive nef fiber 类的任意有效整类，其整个线性系恰为唯一固定有理除子加可移动整纤维；并处理分数负部的整性补全。有效负半定但非负定支撑本身就导出适用的 pencil。实际修正质量与亏格满足联合预算 $A+33G\le K+34M$，不需要 deck 群或 cap MMP。
13. 单节点 canonical 双覆盖端帽的 Hodge 界已覆盖全部分歧类型：只需两端运到同一 K3 的分歧类相同，允许实际除子、商对合及限制像不同，在源框架的合格平滑下有 $h^{1,1}+h^{2,1}\le6200$。新的联合根投影范数控制正平方分歧部分，单侧限制秩下界完成初始端帽拓扑的抵消；纯有理分歧仍保留 $62$。
14. 全部分歧分量有理的共同极化问题中，对固定同商 K3 与固定实际投影极化 $J$，收缩选择至多 $55$ 条。逃离全部有限集的标记迫使归一化 $J^2\to0$；实际重复吹起系数还给出跨接触向量的相对交数界。未证明 $J$ 变化时的全局有限性或相对间隙统一下界。
15. 局部迹长度界已推广到任意总嵌入维数，只要求非不变切向维数 $N\le6$。$N=7,8$ 的迹由明确的中间 Tor 字符决定；嵌入维数八、固定切空间一维的非约化中心可用有限关系模截断精确检测。嵌入维数至多八时的剩余中心因而有完整的带符号必要证书，但还没有一般性地证明这些证书全部排除。

16. 第十批把 canonical 端帽扩展到零个或多个两两不交节点；不同分歧类在 deck 对合乘积有限阶、并具备指定源平滑时，有显式 Hodge 和界 $<15\,000\,000$，允许实际修正出现新支撑。一般情形另以非负混合交数 $J$ 给线性界，故该端帽类的无界 Hodge 序列必须伴随无界混合交数。
17. 上述 canonical 端帽中，实际修正除子恰等于 $2R_-+2R_+$ 时，共同极化构造同时不变的大类，强制两 deck 对合生成有限群；这个 exact-cycle 子类在指定源平滑下的直接 Hodge 和界为 $70$。同一纯有理分歧除子的共同极化路径进一步强制两对合相同，在同一平滑框架下有 $h^{2,1}=11-q$。
18. 上述 canonical 端帽在源框架合格平滑中，若两端分歧均垂直于同一 primitive nef fiber 类，则无需分歧类相同或预设两对合保持该类，得到 $h^{1,1}+h^{2,1}\le450$，分别有 $h^{1,1}\le448,\ h^{2,1}\le20$。完整纤维的二色支撑与 Euler 总数使质量预算绝对化；负半定但非负定联合支撑自动进入此分支。
19. 加权方向把真实二次初始关系精确归结为完整 Jacobian 行核上的 Hessian。嵌入维数八、固定切向一维且长度二的中心，其 Tor 字符区间可仅用二阶方程数据及其三次乘法缩小；容量饱和时确定相应模，再代入带符号局部与全局迹检验。仍是必要证书，没有把候选代数当作已积分族。

20. 第十一批识别任意双覆盖线丛产生的端帽：对 $A\in\operatorname{Pic}(S)$，$V=\mathbb P_Y(\pi_*A)$ 含实际反典范 K3，法丛为 $2R+(1-\sigma^*)A$，限制像为 $\pi^*H^2(Y)+\mathbb Q A$。有限群轨道和消去全部新增反不变法丛项，因而在指定源平滑中，同一对合仍有 $6200$ 界；一般有限 deck 群也有不依赖 $A_\pm$ 的绝对界。
21. 实际新修正支撑确实改变共同极化问题：沿 Wehler K3 上两条光滑新支撑曲线各吹起一次，可构造共同极化真实 ample、法丛互逆的射影 d-semistable SNC 配对，而两个 deck 对合乘积具有大于一的谱半径。故“共同极化加数值匹配强制有限群或零熵”不能作为一般归约。此处未断言存在平滑，也未构造无界 Hodge 族。
22. 无限阶且在 NS 上谱半径一的 deck 乘积自动产生两对合共同保持的 primitive nef fiber 类。canonical 端帽中，两侧底作用均非平凡时仍有 $450$ 界；一平凡一非平凡时有 $416998$ 界。双平凡底作用则得到内禀位移 $s$ 及 $833702+272s$ 的条件界，尚未控制 $s$。
23. 非零积分加权源类的三次 Veronese 商图是 canonical Fano 的开集，其准 étale 覆盖使实际局部四维环成为 rational Gorenstein。二次初始关系总数因此至少为 $\binom{e-4}{2}$；嵌入维数七、八分别至少三、六条。嵌入维数七的约化固定中心局部迹绝对值降至二，单字符二迹残余仍在；另给出由二次数据认证的等变 minimal reduction 条件及更强字符约束。

**原题仍然未解决。** 新推导与源项目依赖在各证明稿中分开列示。源项目自述待独立复核的几何结论没有在本批次中自动升级为已独立验证定理。

首批提交：[a3169914c2e21453abf5452bfbb98326202daf6a](https://github.com/TheorySwampland/research-atlas-cache/commit/a3169914c2e21453abf5452bfbb98326202daf6a)；第二批：[6f437932e504f209cc8c2f234bc4479b7534ce77](https://github.com/TheorySwampland/research-atlas-cache/commit/6f437932e504f209cc8c2f234bc4479b7534ce77)；第三批：[b2f1ebb95d1fe242f5a76f2457fa8bc0c996a61c](https://github.com/TheorySwampland/research-atlas-cache/commit/b2f1ebb95d1fe242f5a76f2457fa8bc0c996a61c)。第四批新增四篇完整证明：[可约 pencil 的完整预算](../work/reducible-pencil-vertical-budget.md)、[可约 pencil 的终端拓扑](../work/common-pencil-reducible-topology.md)、[竖直例外边界与半定轨道](../work/vertical-exceptional-pencil.md)、[三次移动中心关联簇](../work/cubic-moving-center-incidence.md)。

提交前发现同一尝试的第四批并行提交 [774b3dc177c691147aa91cbebe74a4fbbac6fd33](https://github.com/TheorySwampland/research-atlas-cache/commit/774b3dc177c691147aa91cbebe74a4fbbac6fd33)。本次在它之上合并：完整保留其三篇原稿和来源记录，接续其根质量缺口，并保留判别式质量及底作用群的补充结果。下文单列两组结果的关系，避免把原稿的历史未解项误读为当前缺口。

上述第四批合并接续已发布于 [f29d2ee8f4a7aa18ac0b557721f770eedd51437e](https://github.com/TheorySwampland/research-atlas-cache/commit/f29d2ee8f4a7aa18ac0b557721f770eedd51437e)。第五批新增 [全部底作用预算](../work/common-pencil-all-actions-budget.md)、[相应终端拓扑](../work/common-pencil-all-actions-topology.md)、[竖直例外收缩推广](../work/common-pencil-vertical-contractions-all-actions.md) 和 [三次固定截面障碍](../work/cubic-fixed-section-obstruction.md)；所有此前稿件保留。

第五批已发布于 [c4a69a0d7900bd731aca79290736e34ee744ac26](https://github.com/TheorySwampland/research-atlas-cache/commit/c4a69a0d7900bd731aca79290736e34ee744ac26)。第六批新增 [水平例外预算](../work/common-pencil-horizontal-exceptional-budget.md)、[实际水平收缩几何](../work/common-pencil-horizontal-contraction-geometry.md)、[矩代数商与整数谱](../work/cubic-moment-algebra-quotient.md) 和 [lci 固定中心障碍](../work/cubic-lci-fixed-center-bound.md)。下文保留此前各阶段结论，并单列这四项新推进。

第六批已发布于 [f9777efee59996260c0ef73ed24ac0535ff827b4](https://github.com/TheorySwampland/research-atlas-cache/commit/f9777efee59996260c0ef73ed24ac0535ff827b4)。第七批新增 [固定椭圆曲线约化](../work/common-pencil-elliptic-fixed-locus-reduction.md)、[非平凡底作用的 Coble 例子](../work/common-pencil-nontrivial-base-exceptional-bound.md)、[优化全部 pencil 的次数障碍](../work/common-pencil-optimized-degree-obstruction.md)、[三次生成元数与 septic 模块](../work/cubic-numerical-fixed-center-budget.md)，并附 Coble 格的精确复算。此前证明与并行贡献完整保留；下列旧段的历史未解项须结合第七批结论阅读。

第七批已发布于 [41a5df193447fd8d4e73c72265beb73a39cf6fb4](https://github.com/TheorySwampland/research-atlas-cache/commit/41a5df193447fd8d4e73c72265beb73a39cf6fb4)。第八批新增 [负定支撑匹配预算](../work/negative-support-normal-matching-budget.md)、[精确限制秩](../work/negative-support-restriction-rank.md)、[Coble 共同极化排序](../work/coble-common-polarization-ordering.md)、[余维三固定中心局部迹](../work/cubic-codimension-three-fixed-index.md)。本批不新增算例或数值脚本；下列旧段的开放问题继续保留其历史语境，并以第八批的明确范围更新。

第八批已发布于 [9f39128fbd7b0e19243e684234d658e0bf081d9b](https://github.com/TheorySwampland/research-atlas-cache/commit/9f39128fbd7b0e19243e684234d658e0bf081d9b)。第九批新增 [各向同性法丛与完整纤维预算](../work/isotropic-normal-fiber-budget.md)、[全部分歧类型的双覆盖端帽界](../work/canonical-double-cover-cap-topology-bound.md)、[分歧接触向量与投影极化](../work/ramification-profile-polarization-reduction.md)、[非不变切向超额与有限 Tor](../work/cubic-excess-koszul-fixed-index.md)。旧稿及历史来源完整保留，本批没有新增算例或算术脚本。

第九批已发布于 [042bb5a148a190f4d1f36c4ae48af147f4dbe0d5](https://github.com/TheorySwampland/research-atlas-cache/commit/042bb5a148a190f4d1f36c4ae48af147f4dbe0d5)。第十批新增 [有限阶乘积与混合分歧拓扑](../work/finite-product-ramification-topology.md)、[原始修正除子与共同极化](../work/mixed-ramification-polarization-bound.md)、[不同分歧类的共同纤维预算](../work/mixed-ramification-isotropic-bound.md)、[低阶方程与 Tor 长度障碍](../work/cubic-low-jet-tor-obstruction.md)。旧证明及历史来源完整保留，本批没有新增算例或数值实验。

第十批已发布于 [4c43a42ab6612c763045dd576a772baa3cc99fb9](https://github.com/TheorySwampland/research-atlas-cache/commit/4c43a42ab6612c763045dd576a772baa3cc99fb9)。第十一批新增 [一般 bundle 端帽的轨道法丛迹](../work/tautological-cap-orbit-trace-bound.md)、[新修正支撑与正熵配对](../work/general-correction-polarization-constraint.md)、[抛物乘积与共同纤维化](../work/parabolic-deck-product-reduction.md)、[canonical 性强制的二次关系与字符](../work/cubic-jet-character-rigidity.md)。按照本批研究负责人的组织要求，团队集中探索新命题与实质缺口，仅作作者基本检查和提交完整性检查，没有再安排独立互审。必要的实际几何构造用于否定不成立的推广，没有开展数值实验或配置枚举。

## 原题与文献基线

原题要求
\[
\exists B\in\mathbb Z_{\ge0}\quad\forall X:\quad
h^{1,1}(X)+h^{2,1}(X)\le B,
\]
其中 $X$ 光滑、连通、复射影、三维，$K_X\simeq\mathcal O_X$，且 $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$。不附加极化次数、纤维化或基本群条件，也不以变形类型有限性替换目标。

[Engel–Filipazzi–Greer–Mauri–Svaldi, Corollary 1.2](https://arxiv.org/html/2507.00973v1) 给出纤维化 CY 三维簇的有界性；本批次核对了其纤维化限制。[Filipazzi–Xu, §1.1.1](https://arxiv.org/html/2607.27048v1) 仍将三维中间 Betti 数的一般上界列为开放难题，其 Hodge bundle 整性定理绕过该估计，没有给出所需上界。这些文献提供问题背景，不承担本批次新曲面不等式的证明。

源 README 与 continuation 明确留下混合基底配对、高秩锥曲线底项、负权一至三及全局退化产生等缺口。此次没有重新进行全档案独立审计，而是读取这些缺口的直接证明依赖并接续。

## 混合端点

### 几何范围

所有整链推论保持以下假设：射影 SNC 中央纤维为路径，分量光滑射影，双曲面为光滑 K3，无三重交，中央对偶化层平凡，两个端帽有理连通；存在总空间光滑的 proper semistable smoothing，其一般纤维为目标类中的光滑射影 CY₃。两个普通端帽 $K$-MMP 必须由同一个实际中央 ample 有理除子的限制、通过 scaling 选出。

任意链接、实际粘合与重复根贡献保留。这里没有断言每个 CY₃ 都有这样的退化。

### 新曲面机制

令源项目的共同 K3 分配为
\[
A_-=\sum_a\lambda_ac_aC_a,\qquad
A_+=\sum_a(1-\lambda_a)c_aC_a,\qquad
c_a\ge1/\iota,\quad0\le\lambda_a\le1.
\]
这里 $\iota=\operatorname{lcm}(1,\ldots,20)$；证明稿沿用源记号 $r$ 表示该指数。本节用 $\iota$，避免与后文截面维数 $r$ 混淆。

曲面端的实际底项为 $yq$，其中 $q$ 是整数 nef and big 类，
\[
2\le q^2\le D_0,\qquad qn\le C_0,\qquad nR\ge0\quad(qR=0).
\]

点端的分配为
\[
A_-=a-yq,\qquad A_+=n+yq,\qquad a^2\le V_0.
\]
$A_-$ 的有效性和 Hodge index 给出
\[
yq^2\le \frac{a^2q^2}{aq}\le\sqrt{V_0D_0}.
\]
这同时控制曲面端的测试次数，并将另一侧放入有界平方的 nef and big 有效补全中。

曲线端令 $C^2=0$，$d=n_CC\in\{1,\ldots,9\}$，
\[
A_-=n_C+xC-yq,\qquad A_+=n+yq-xC.
\]
由于 $e=qC\in\mathbb Z_{\ge1}$，
\[
ye\le d\le9,\qquad xe\le C_0+9D_0.
\]
规范化类 $q_C=n_C+\alpha C$ 的 nef 性进一步给出
\[
\alpha\le x+2d\le C_0+9D_0+18.
\]
这补齐实际 del Pezzo 终端负反典范体积的控制。对 $q$-零根，
\[
CR\le e,\qquad A_+R\ge-xe\ge-(C_0+9D_0),
\]
所以重复根贡献有下界约束，不能从预算中省略。

### 统一预算

取
\[
T=C_0+\max\{\sqrt{V_0D_0},9D_0\},\quad
J=\lceil T+V_0/2\rceil,\quad D_*=\max\{V_0,162+18J\}.
\]
完整推导得到
\[
M:=\sum_ac_a\le9691\iota^3D_*+12921T=:M_*,
\]
\[
G:=\sum_ac_ag(\widetilde C_a)\le M_*+2\iota D_*+\iota T^2=:G_*.
\]
实际锥曲线判别式同时满足 $H_B\Delta\le T$。源项目的终端 Betti 估计、MMP 拓扑转移与半稳定链公式据此给出整个平滑族的统一 Hodge 上界。证明见 [mixed-endpoint.md](../work/mixed-endpoint.md)，其中明确列出了每个几何依赖，且给出了可直接采用的整链上界表达式。

## 高秩曲面基底

### 共同实际底映射

若两个共同 K3 到终端基底的映射满足 $h_+=u\circ h_-$，其中 $u$ 是底面同构，则源有界底面定理产生一个共同 nef and big 拉回类 $q$。此时
\[
A_-+A_+=n_-+n_+,
\]
底项完全抵消，并且每条 $q$-零根对两个实际映射都竖直，故对应根交数非负。

若 $qn_i\le C$，直接对完整有效和应用逆 Cartan 估计可取
\[
M\le 2C\cdot9691,\qquad G\le M+\iota C^2.
\]
此处不需要两个底面 Picard 数为一，也不要求底映射有限。

### 从交换对合推广到有限覆盖群

首批 [higher-rank-conic.md](../work/higher-rank-conic.md) 处理了有限底映射与交换对合。新的 [finite-deck-group.md](../work/finite-deck-group.md) 将其推广为
\[
G_{\mathrm{aut}}=\langle\sigma_-,\sigma_+\rangle\text{ 有限},\qquad
\operatorname{Exc}(h_-)=\operatorname{Exc}(h_+)=\mathcal E.
\]
允许 $\mathcal E\ne\varnothing$，两个映射均有限时 $\mathcal E=\varnothing$。两个覆盖对合都是非辛对合，乘积 $\tau=\sigma_-\sigma_+$ 是有限阶辛自同构。[Mukai, Basic Observation 3.4](https://www.impan.pl/~pragacz/mukai.pdf) 的阶数界给出
\[
|G_{\mathrm{aut}}|=2\operatorname{ord}(\tau)\le16.
\]
证明稿另给出忠实格作用及模 $3$ 同余核的初等论证，能用一个较大的绝对常数替代 $16$，从而不依赖这项精确阶数分类。

相同的实际收缩配置给出共同 Du Val K3 曲面 $S\to Y$。各底面是 $Y$ 的二阶子群商，并向 $Z=Y/G_{\mathrm{aut}}$ 作次数至多 $8$ 的有限映射；子群无需正规。共同商是有理连通的 $1/16$-lc log CY 曲面。[Birkar, Theorem 1.6](https://arxiv.org/html/2305.18770v2) 给出 $Z$ 的有界性。商上有界 very ample 除子拉回为共同 nef and big 类 $q$，其零曲线恰为 $\mathcal E$。

设 $-K_ZH_Z\le C_Z$，可以取 $C=32C_Z$。分歧和判别式公式、完整有效分配给出
\[
qn_i\le C,\quad q(n_-+n_+)\le2C,\quad H_i\Delta_i\le2C.
\]
每条 $q$-零根对两个实际底映射均竖直，因此
\[
M\le2C\cdot9691,\qquad G\le M+\iota C^2.
\]
若两个映射有限，$q$ ample，第一式改进为 $M\le2C$。

新增的有限覆盖拓扑引理控制底面与判别式的 Euler 数和奇点数：有界嵌入曲面上的有限覆盖，只要覆盖次数、完整分歧支撑次数及目标曲线次数有界，就可沿光滑分层计算这些量。分歧曲线的光滑点处局部模型为 $(u,v)\mapsto(u^e,v)$；其余点落在有界有限集上。这使相同非空收缩配置的奇异底面情形也能闭合，不需把光滑底面的 Matsusaka 定理用于奇异底面。随后沿用源终端纤维、MMP 和半稳定链公式。

这份早期证明在不同收缩配置下留下两个缺口：新增零根可能并非对两个原映射都竖直；共同商中的 birational contraction 可能把判别式分量收缩掉。第三批通过下面的完整 trace 修正和有效补项同时处理这两项。

### 不同收缩配置：完整轨道根预算

令 $E_i=\operatorname{Exc}(h_i)_{\mathrm{red}}$，现只要求
\[
\mathcal F=\left(\bigcup_{g\in G_{\mathrm{aut}}}g(E_-\cup E_+)\right)_{\mathrm{red}}
\quad\text{具有负定交矩阵}.
\]
这是完整群轨道并集的条件。收缩它给出共同 Du Val K3 与有界商 $Z$；共同 $q$ 的零曲线正好是 $\mathcal F$。新的 [orbit-root-discriminant-budget.md](../work/orbit-root-discriminant-budget.md) 首先将实际映射分解为
\[
S\xrightarrow{\pi_i}\overline B_i=S/\sigma_i
\xrightarrow{g_i}B_i,
\]
其中 $\overline B_i$ 光滑有理，$g_i$ 双有理。记 $R_i$ 为 $\pi_i$ 的分歧除子，严格得到
\[
n_i+\sigma_i^*n_i\equiv4R_i-h_i^*\Delta_i+D_i,
\qquad\operatorname{Supp}D_i\subset E_i.
\]
$D_i$ 是有符号 exceptional 修正；不能从一个二次映射的推前核直接推断此支撑结论，因为该核还含反不变方向。

自身 exceptional root $C$ 满足 $n_iC,n_i\sigma_i(C)\ge0$。分歧根交数有三种情况：逐点固定时为 $-2$，保留但非逐点固定时为 $2$，交换两根时至多为 $1$。因此 $D_iC\ge-8$，逆 Cartan 矩阵给每个修正系数 $\le1360$。于是
\[
F_i:=h_i^*\Delta_i+1360E_i-D_i\ge0,
\quad n_i+\sigma_i^*n_i+F_i\equiv4R_i+1360E_i.
\]
这里保留完整总拉回，包括共同收缩中消失的判别式分量。

令 $N=|G_{\mathrm{aut}}|\le16$，对完整有效出现项 $A=n_-+n_+$ 和上述补项平均，得到
\[
A_G+B_G\equiv D_{\mathrm{out}}+D_{\mathrm{root}},
\quad qD_{\mathrm{out}}\le T:=4NC_Z,
\quad\text{每个根系数}\le U:=1364.
\]
对整个有效左侧作 Cartan 反演，不再要求它与零根交数非负，得到
\[
M(A_G+B_G)\le9691T+19U.
\]
因此可以取
\[
\begin{aligned}
M(A)&\le M_0:=620224C_Z+25916,\\
G(A)&\le M_0+128\iota C_Z^2,\\
\sum_iM(h_i^*\Delta_i)&\le2M_0,\\
\sum_iG(h_i^*\Delta_i)&\le2M_0+512C_Z^2.
\end{aligned}
\]
更精确的次数核算保留为
\[
qA+\frac12\sum_iq\,h_i^*\Delta_i=qD_{\mathrm{out}}\le T.
\]

### 判别式根拓扑的闭合

[conic-discriminant-root-topology.md](../work/conic-discriminant-root-topology.md) 处理从共同收缩返回原始底面的步骤。令 $\overline\Delta_i$ 是 $\Delta_i$ 在 $\overline B_i$ 上的严格变换，$D=(\pi_i^{-1}\overline\Delta_i)_{\mathrm{red}}$。取
\[
L=\lceil2T\rceil,\qquad K_L=L+19,\qquad
Q_L=\lceil L^2/4\rceil+K_L.
\]
由 $qD\le L$，K3 上的 adjunction、Hodge index 和归一化序列给出：分量数 $\le K_L$、归一化总亏格及总 $\delta$ 均 $\le Q_L$。对 $D\cup E_i$ 使用同一估计，又得到全部收缩接触点数 $\le Q_L$。

有限商的归一化序列取不变量，使 $\overline\Delta_i$ 的 $\delta$ 不增加；双有理像只在至多 $19$ 个收缩点改变拓扑。因此
\[
\#\operatorname{Sing}\Delta_i\le Q_L+19,
\qquad |e(\Delta_i)|\le2K_L+4Q_L.
\]
该论证不需要奇异底面点处的代数 $\delta(\Delta_i)$ 上界。加上源单纤维 Euler 界，获得
\[
b_3(W_i)\le259+2K_L+5Q_L+76\iota.
\]
这闭合了有限群、完整轨道根并集负定情形的整链 Hodge 推论。若轨道配置是 affine 或 indefinite，当前收缩与负定 Cartan 论证仍不适用。

### 完整判别式与固定对合对的纤维化替代

对实际有限双覆盖 $h_i:S\to B_i$，记 $R_i$ 为分歧除子。源判别式恒等式给出比一个标量交数更强的约束：
\[
n_i+\sigma_i^*n_i
=h_i^*(-4K_{B_i}-\Delta_i)
=4R_i-h_i^*\Delta_i\preceq4R_i.
\]
这里 $u\preceq v$ 表示 $v-u$ 伪有效。将 trace 上界记为固定类 $K_i$，并保留实际分配
\[
A_i=n_i+b_i-b_j\succeq0,\qquad
b_i\text{ nef},\quad\sigma_i^*b_i=b_i,
\quad n_i+\sigma_i^*n_i\preceq K_i.
\]

[full-discriminant-allocation.md](../work/full-discriminant-allocation.md) 首先证明：若 $K_1=K_2=0$，则
\[
A_1=A_2=n_1=n_2=0,\qquad b_1=b_2.
\]
关键是 $b_1b_2\le\min\{b_1^2,b_2^2\}$ 与 Hodge index 同时成立：big 情形迫使两底类相同，isotropic 情形迫使其位于同一条射线，再由两侧 trace 确定系数相等。零类情形单独处理。

对固定 $S,\sigma_i,K_i$，若 $H(A_1+A_2)$ 无界，归一化紧致性因此产生一个两对合共同固定的非零 nef 类。共同不变子空间若有正平方向量，格稳定子和极化自同构群的有限性产生共同 ample 类，反而直接给出预算上界。因此无界情形只能落在共同不变子空间的一维有理 radical，产生
\[
0\ne F\in\operatorname{NS}(S)\text{ primitive integral nef},\qquad
F^2=0,\quad \sigma_i^*F=F.
\]
其线性系是边界 K3 上共同保持的 genus-one pencil；所用 K3 线性系与自同构标准事实见 [Huybrechts, Proposition 2.3.10、5.3.3 及 Remark 15.2.2(ii)](https://www.math.uni-bonn.de/people/huybrech/K3Global.pdf)。

当固定数据下存在次数上界 $D_H$ 时，出现项的质量和亏格满足
\[
M\le D_H,\qquad G\le D_H+\frac{\iota D_H^2}{2H^2}.
\]
这没有给出随 $S$ 与对合对变化的统一 $D_H$。第三批在有限边界映射情形将共同 pencil 下降到终端 cap，并闭合下面的一个竖直子类；向 CY 平滑的纤维化延拓仍未证明。

## 共同 genus-one pencil 的终端曲面纤维

在两个实际边界映射均有限时，设共同 primitive nef 类 $F$ 给出 $p:S\to\mathbb P^1$。令 $a_i\in\{1,2\}$ 是 $\sigma_i$ 在 pencil 底上的商映射次数。实际有限商使 pencil 下降为
\[
B_i\xrightarrow{g_i}\mathbb P^1,
\qquad W_i\xrightarrow{g_if_i}\mathbb P^1.
\]
前者一般纤维 $G_i$ 满足 $h_i^*G_i\sim a_iF$、$g(G_i)=a_i-1$。相应 cap 的一般曲面纤维 $V_i$ 光滑，边界 $D_i\sim-K_{V_i}$：$a_i=1$ 时是椭圆二截面，$a_i=2$ 时是两个不交椭圆截面。

记 $d_i=Fn_i$、$\delta_i=\Delta_iG_i$。精确公式及配对预算为
\[
a_id_i=8(2-a_i)-\delta_i,
\qquad
\frac{\delta_1}{a_1}+\frac{\delta_2}{a_2}
\le8\,\#\{i:a_i=1\}.
\]
所以各 $\delta_i\le16$；混合底作用情形的有理侧甚至 $\delta_i\le8$。全部水平出现项的质量不超过 $16$，混合情形不超过 $8$。双方底作用非平凡时，$d_i=\delta_i=0$，全部出现项竖直。

[common-pencil-cap-fiber.md](../work/common-pencil-cap-fiber.md) 进一步证明一般曲面纤维对实际有界：逐一收缩至多 $16$ 个退化 conic 分支后，有理侧来自 $\mathbb F_0,\mathbb F_1,\mathbb F_2$ 上的光滑反典范曲线；椭圆侧来自
\[
\bigl(\mathbb P_E(\mathcal O\oplus L),\text{两个坐标截面}\bigr),
\qquad |\deg L|\le8.
\]
反向只需有界次边界点吹起。双方底作用非平凡时不需吹起，且 $L\in\operatorname{Pic}^0(E)$。这控制一般曲面纤维对，尚不控制任意特殊曲面纤维。

### 不可约纤维情形的绝对竖直预算

进一步假设双方底作用均非平凡，且 K3 pencil 的每个纤维都不可约。此处不要求覆盖对合生成有限群。

每个竖直素因子此时是完整纤维，数值等于 $F$。因此实际分配、分歧与完整判别式拉回可写成
\[
A_i\equiv\alpha_iF,\quad \alpha_1+\alpha_2=M,
\quad R_i\equiv\ell_iF,\quad \ell_i\in\{1,2\},
\quad h_i^*\Delta_i\equiv\theta_iF.
\]
所有重数均保留。实际中央极化关系 $H_i=t_i n_i+B_i-E_i$ 给出
\[
b_1F=b_2F=u>0;
\]
这个严格正值不能由任意 nef 底类替代。

完整 trace 恒等式与 $F^\perp$ 上的负半定性给出新的精确预算
\[
\boxed{
2M+\theta_1+\theta_2
=4(\ell_1+\ell_2)+\frac{2(b_1-b_2)^2}{u}
\le16.
}
\]
故 $M\le8$，而每个不可约纤维的归一化亏格至多一，给出 $G\le8$。这正是此前各向同性测试没有看到的整纤维倍数预算。

该子类的终端拓扑也可精确计算。分歧支撑是光滑椭圆纤维，所以 $e(B_i)=12$、$\rho(B_i)=10$。判别式的竖直不可约分量互不相交，均为光滑椭圆曲线或单节点有理曲线，故其 Euler 数等于节点数。conic Euler 公式遂给出
\[
e(W_i)=24,\qquad \rho(W_i)=11,\qquad b_3(W_i)=0.
\]
完整证明 [irreducible-pencil-vertical-budget.md](../work/irreducible-pencil-vertical-budget.md) 将这些输入接回源 MMP 与 semistable-path 公式，得到一个新的统一整链 Hodge 有界子类。例如沿用源点收缩常数 $D'_d$，取
\[
Q_*=\max_{0\le d\le8\iota}D'_d+2+19\cdot119,
\]
可用粗界
\[
h^{1,1}(X_t)\le29+8\iota,
\qquad h^{2,1}(X_t)\le29+4\iota Q_*.
\]
仍未断言每个目标 CY₃ 都落入这一退化类。可约 K3 纤维中，竖直分支不再等于完整 $F$，上述配对左侧不能直接写成 $uM$，这是该路线下一项具体缺口。

### 第四批并行稿：加权根预算与有限底作用

并行提交的 [reducible-pencil-weighted-budget.md](../work/reducible-pencil-weighted-budget.md) 在同一有限边界、双非平凡底作用设定下，由未经修正的实际 $b_i$ 得到
\[
\frac{b_1A_1+b_2A_2}{u}
+\frac{b_1h_1^*\Delta_1+b_2h_2^*\Delta_2}{2u}
+\frac{-(b_1-b_2)^2}{u}
=\frac{2(b_1R_1+b_2R_2)}u\le8.
\]
该式保留实际 joint polarization，且各项非负。可约纤维根的总数由秩估计至多为 $36$；非根竖直 prime 是完整不可约纤维。因此它已给出 $G\le8$，并把可能的质量增长局限于有限根支持上的重复系数。

该稿还有保留价值的独立判别式估计：$\Delta_i$ reduced 且 $h_i$ 是有限双覆盖，每条根在 $h_i^*\Delta_i$ 中系数至多二；非根部分的总质量由能量式至多为十六。故
\[
\boxed{\sum_iM(h_i^*\Delta_i)\le160,\qquad
\sum_iG(h_i^*\Delta_i)\le16.}
\]
这是有限边界下完整判别式拉回的单独预算，与下文的联合加权预算并存。原稿对出现项给出的条件 $b_iC\ge\varepsilon u$ 会推出 $M\le8/\varepsilon$，但未证明统一 $\varepsilon$；下文通过 signed vertical correction 直接控制质量，无需加入这一分离条件。

并行 [reducible-pencil-topology.md](../work/reducible-pencil-topology.md) 用有限双覆盖的节点提升，结合 K3 奇异纤维的总 Euler 数 $24$，证明每端判别式节点数 $\nu_i\le24$。若 $r_i^\Delta$ 为判别式的有理归一化分量数，conic Euler 公式给出
\[
b_3(W_i)=2(\nu_i-r_i^\Delta)\le48.
\]
这份节点计数原稿完整保留。下文对整个连通判别式使用 scheme fiber 上同调，将同一设定的结论加强为 $b_3(W_i)=0$。

最后，[pencil-base-dihedral-action.md](../work/pencil-base-dihedral-action.md) 给出独立的底作用结论：若 $\bar\sigma_i$ 是两个非平凡底对合，则
\[
\operatorname{ord}(\bar\sigma_1\bar\sigma_2)\le24,\qquad
|\langle\bar\sigma_1,\bar\sigma_2\rangle|\le48.
\]
证明使用相对 Jacobian 的最小 Weierstrass 权 $8,12,24$ 数据：非恒定 $j$ 的一般纤维控制 deck 阶；恒定 $j$ 时最小性确保至少三个坏纤维位置，再由至多二十四个位置控制 Möbius 旋转阶。乘积适当幂沿一般 genus-one 纤维是 Jacobian 平移，可以具有无限阶。有限底作用不意味着整个 K3 deck 群有限。这个补充结果没有被下文的质量证明作为有限群假设使用。

### 所有可约纤维：恢复完整质量预算

第四批 [reducible-pencil-vertical-budget.md](../work/reducible-pencil-vertical-budget.md) 保留有限实际边界、共同 primitive nef fiber class $F$ 和双方非平凡底作用，去掉所有纤维不可约的假设，也不要求 pencil 有 section。

关键是为整个竖直数值子空间构造一个正泛函。若 scheme fiber
\[
T=\sum_{j=1}^{k_T}m_jC_j\sim F,\qquad s_T=\sum_jm_j,
\]
则令
\[
\ell(C_j)=1/s_T,\qquad\ell(F)=1.
\]
每个纤维的交矩阵核恰为其重数向量；不同纤维互相正交。因此全部数值关系仅由“各完整纤维等于 $F$”生成，$\ell$ 数值良定义，并被任何保持 pencil 的自同构固定。竖直根空间嵌入 $F^\perp/\mathbb RF$，总秩至多 $18$。Kodaira 表遂给出 $s_T\le34$，且
\[
M(D)\le34\ell(D),\qquad G(D)\le\ell(D)
\]
对每个有效竖直出现项列表成立，保留全部重复及系数。

实际极化仍给出 $b_1F=b_2F=u>0$。分别添加 signed vertical correction $r_i$，使
\[
q_i=b_i+r_i,\qquad \sigma_i^*q_i=q_i,\qquad
q_iC=u\ell(C)
\]
对每条竖直 prime 成立。修正通过逐纤维的半定交矩阵求解，再只对各自对合平均；不要求两个对合生成有限群，也不要求 $q_i$ nef。

令 $e=q_1-q_2$，则 $e$ 与整个竖直子空间正交，所以
\[
e(b_1-b_2)=e^2\le0.
\]
把完整 trace $n_i+\sigma_i^*n_i=4R_i-h_i^*\Delta_i$ 与各自 $q_i$ 配对，得到精确恒等式
\[
\boxed{
2\ell(A)+\ell(h_1^*\Delta_1+h_2^*\Delta_2)
=4\ell(R_1+R_2)+\frac{2e^2}{u}\le16.
}
\]
每个 $R_i$ 只在两个固定底点对应的纤维上，且 reduced，故 $\ell(R_i)\le2$。于是
\[
\boxed{M\le272,\qquad G\le8.}
\]
更精确地，若 $\mathcal D=h_1^*\Delta_1+h_2^*\Delta_2$，则
\[
2M+M(\mathcal D)\le544,\qquad
2G+G(\mathcal D)\le16.
\]
旧的 $M\le8$ 是没有可约纤维时的更强特例。新的证明没有将单个纤维分支替换成整个纤维，也没有把 $n_i\in F^\perp$ 偷换成 $n_i$ 竖直。

### 可约 pencil 的终端第三 Betti 数仍为零

[common-pencil-reducible-topology.md](../work/common-pencil-reducible-topology.md) 给出独立于上述质量预算的拓扑证明。对任意 scheme fiber $T\in|F|$，包括非约化者，
\[
0\to\mathcal O_S(-F)\to\mathcal O_S\to\mathcal O_T\to0
\]
与 $h^0(F)=2$、Serre 对偶给出 $h^1(\mathcal O_T)=1$。任何约化子曲线 $D\subset T$ 的 $H^1(\mathcal O_D)$ 是其商，故维数至多一。有限对合商的取不变量与上同调相容；对两个被交换的纤维，取不变量只保留其中一个。由此，底曲面上每条连通约化竖直曲线 $C$ 都有
\[
p_a(C)\le1,\qquad \chi(\mathcal O_C)\ge0.
\]

实际有限边界使 $W_i,B_i$ 光滑；判别式 $\Delta_i$ 是节点曲线。若节点数为 $\nu_i$，则
\[
e(W_i)=2e(B_i)+e(\Delta_i)-\nu_i,\qquad
e(\Delta_i)=2\chi(\mathcal O_{\Delta_i})+\nu_i.
\]
结合 $\rho(W_i)=\rho(B_i)+1$ 与有理连通 Betti 公式，得到
\[
b_3(W_i)=-2\chi(\mathcal O_{\Delta_i}).
\]
两端分别非负和非正，故
\[
\boxed{b_3(W_i)=0.}
\]
每个连通判别式分量因此恰有算术亏格一。若 $r_i^{\rm fix}$ 为对合有理固定曲线数，double-cover Euler 还给出
\[
\rho(B_i)=10+r_i^{\rm fix}\le20,\qquad
\rho(W_i)=11+r_i^{\rm fix}\le21.
\]
这个计算允许任意可约纤维，不从竖直性错误地推断判别式次数有界。

令
\[
Q_{272}=\max_{0\le d\le272\iota}D'_d+2+19\cdot119.
\]
结合源 MMP／link／平滑公式，可取整链粗界
\[
h^{1,1}(X_t)\le313+272\iota,\qquad
h^{2,1}(X_t)\le29+136\iota Q_{272}.
\]
它仍只适用于既有源 K3 路径框架。

### 非有限边界与负半定轨道配置

[vertical-exceptional-pencil.md](../work/vertical-exceptional-pencil.md) 进一步允许两个实际边界映射非有限，条件是所有 $h_i$-例外曲线均被 $F$ 垂直，并保留两种非平凡底作用。对 quotient factorization $h_i=g_i\pi_i$，上一批已建立
\[
n_i+\sigma_i^*n_i=4R_i-h_i^*\Delta_i+D_i,\qquad
\operatorname{Supp}D_i\subset E_i,\qquad D_i\le1360E_i.
\]
这部分逐个端点的证明不需要对合群有限。与 $F$ 配对得到
\[
2Fn_i=-Fh_i^*\Delta_i\le0.
\]
有效总分配使二者之和非负，故各项均为零；分配及完整判别式总拉回随之竖直。实际极化继续保证 $u>0$，pencil 也通过竖直的双有理收缩下降到正规基底。

每个负定例外配置注入 $F^\perp/\mathbb RF$，至多含 $18$ 条根。每条根位于可约纤维，$\ell(C)\le1/2$，因此 $\ell(E_i)\le9$。带 signed trace 的同一恒等式遂给出
\[
2\ell(A)+\ell(h_1^*\Delta_1+h_2^*\Delta_2)
\le16+1360\cdot18=24496,
\]
即
\[
\boxed{M\le416432,\qquad G\le12248.}
\]

判别式拓扑不需要把这个大质量常数代入次数界。光滑 K3 纤维的像是互不相交的光滑椭圆曲线，Euler 贡献为零。其余分支在全部奇异 K3 纤维内；Kodaira Euler 总数 $24$ 控制其分支、归一化亏量和与例外根的接触点。有限商和双有理点替换给出
\[
|e(\Delta_i)|\le72,\qquad
\#\operatorname{Sing}\Delta_i\le43.
\]
移除至多 $38$ 个奇异基底／终端奇点像，结合源每条遗漏 conic 纤维 Euler 至多 $2\iota+1$，得到
\[
|e(W_i)|\le311+76\iota,\qquad
b_3(W_i)\le355+76\iota.
\]
这些常数与质量／亏格界足以再次完成源整链 Hodge 转移；证明稿列出显式粗式。没有把光滑有限边界的精确 $b_3=0$ 公式用于奇异终端。

还有一个新的轨道入口：若完整例外根轨道是有限集合，其交矩阵负半定且奇异，则某个连通块有正整数核向量，构造有效 nef 平方零类。Hodge 指数迫使所有群平移固定其 primitive ray，得到共同 $F$，全部例外根竖直。**若所得两个底作用都非平凡**，即进入本节；这覆盖了一类上一批负定共同收缩无法处理的配置。带正方向的轨道矩阵、混合／平凡底作用和非竖直例外曲线仍不在结论内。

### 第五批：三种底作用的统一预算

[common-pencil-all-actions-budget.md](../work/common-pencil-all-actions-budget.md) 现在补齐混合及双平凡底作用，允许水平出现项。仍要求两实际有限边界映射来自同一共同极化，且其非辛对合保持同一 primitive nef 类 $F$、$F^2=0$。令 $m\in\{0,1,2\}$ 为平凡底作用的数量，$\iota=\operatorname{lcm}(1,\ldots,20)$。

保留原始分配
\[
A_i=n_i+b_i-b_j\ge0,\qquad
n_i+\sigma_i^*n_i=4R_i-U_i.
\]
非平凡底作用有 $FR_i=0$，平凡底作用则在一般 genus-one 纤维上有四个固定点，故 $FR_i=4$。这给出精确水平预算
\[
\boxed{FA+\frac12F(U_1+U_2)=8m.}
\]
每个原始水平出现项因此有 $1\le FC_\alpha\le8m\iota$。这里使用的是原始 $c_\alpha\ge1/\iota$，没有把下界错误地施加给任意小的分配系数 $\lambda_\alpha c_\alpha$。

沿用上一批的竖直泛函 $\ell(C)=1/(\sum_jm_j)$。从实际 $b_i/(Fb_i)$ 出发，经逐个对合不变的竖直校正及平方归零，构造
\[
q_i^2=0,\quad q_iF=1,\quad q_i|_{\mathrm{vertical}}=\ell,\qquad
b_i=u_iq_i+t_iF+v_i,\quad \ell(v_i)=0.
\]
$u_i=Fb_i=0$ 时，nef 性与 Hodge index 已使 $b_i$ 为 $F$ 的非负倍数，改从任意归一化不变 ample 类构造 $q_i$ 即可，没有新增严格正性假设。

令 $P_i=q_i+2F$、$s=q_1q_2\ge0$。双曲平面分解与 K3 上素曲线 $C^2\ge-2$ 给出
\[
P_i^2=4,\quad P_iF=1,\quad
P_iC\ge
\begin{cases}
1/34,&C\text{ 竖直},\\
2FC-1/(FC)\ge1,&C\text{ 水平}.
\end{cases}
\]
两端都在竖直方向上取同一泛函，故实际底项的交叉贡献精确为
\[
(P_1-P_2)(b_1-b_2)=-s(u_1+u_2).
\]
平凡底作用时，泛纤维的反演作用使所有不变零纤维次数类属于竖直空间。于是 $R_i-4q_i$ 竖直；ADE 逆矩阵行和、$|R_iC|\le2$ 和 $R_i^2\le16$ 给出 $P_iR_i\le6130$。非平凡侧仍有 $P_iR_i\le2$。完整能量恒等式为
\[
\boxed{
\sum_iP_iA_i+\frac12\sum_iP_iU_i+s(u_1+u_2)
=2\sum_iP_iR_i\le T_m:=8+12256m.
}
\]
可能很大的两端位移 $s$ 带着非负号留在左侧；不需要另行限制 Jacobian 平移高度。

对原始出现项取 $z_\alpha=\lambda_\alpha P_1C_\alpha+(1-\lambda_\alpha)P_2C_\alpha$，便有 $\sum c_\alpha z_\alpha\le T_m$。水平项的两条 adjunction 界可按相同分配权重平均，得到
\[
\boxed{M\le34T_m,\qquad G\le(1+8m\iota)T_m.}
\]

| $m$ | $T_m$ | 质量上界 $34T_m$ | 亏格上界 |
| --- | ---: | ---: | --- |
| $0$ | $8$ | $272$ | $8$ |
| $1$ | $12264$ | $416976$ | $12264(1+8\iota)$ |
| $2$ | $24520$ | $833680$ | $24520(1+16\iota)$ |

[common-pencil-all-actions-topology.md](../work/common-pencil-all-actions-topology.md) 同时使用 $\sum P_iU_i\le2T_m$ 和 $\sum FU_i\le16m$。对约化逆像 $D_i$，K3 上的等式
\[
\delta(D_i)+g(D_i^\nu)=D_i^2/2+\#\operatorname{Irr}(D_i)
\]
结合上述双曲平面分解，给出总归一化亏格与缺陷至多 $(68+32m)T_m$。取有限商保留该上界，再用光滑 conic 的精确 Euler 公式，得到
\[
\boxed{\rho(W_i)\le21,\qquad
\frac{b_3(W_1)+b_3(W_2)}2\le(68+32m)T_m.}
\]
在 $m=0$ 时继续采用更强的 $b_3(W_i)=0$，不以这个粗界替代。

### 全部底作用与竖直例外边界收缩

[common-pencil-vertical-contractions-all-actions.md](../work/common-pencil-vertical-contractions-all-actions.md) 去掉两边界映射有限的要求，只保留所有实际例外曲线竖直这一条件。个体商分解仍给出
\[
n_i+\sigma_i^*n_i=4R_i-U_i+D_i,\qquad
\operatorname{Supp}D_i\subset E_i,\qquad D_i\le1360E_i.
\]
由于 $FD_i=0$，上述水平等式不变。每侧负定竖直例外配置至多十八根且 $P_iE_i\le9$，因此修正后的完整预算为
\[
\sum_iP_iA_i+\frac12\sum_iP_iU_i+s(u_1+u_2)
\le T_m+680(9+9)=L_m,
\quad L_m=12248+12256m.
\]
随之得到
\[
\boxed{M\le34L_m,\qquad G\le(1+8m\iota)L_m.}
\]

拓扑方面先控制光滑商上判别式严格变换，再估计其逆像与例外根的全部接触点。设 $J_m=(68+32m)L_m$，收缩后有
\[
\sum_i|e(\Delta_i)|\le136L_m+3J_m+144m+36,\qquad
\sum_i\#\operatorname{Sing}\Delta_i\le J_m+38.
\]
这没有把奇异基底点处的代数归一化缺陷误称为已控制。加上源单元的指数、终端奇点及省略纤维估计，得到
\[
\frac12\sum_i b_3(W_i)
\le C_m:=(204+64m)L_m+72m+277+76\iota.
\]
令 $M_m=34L_m$、$G_m=(1+8m\iota)L_m$ 及
$Q_m=\max_{0\le d\le\iota M_m}D'_d+2+19\cdot119$，源整链公式给出
\[
\boxed{
h^{1,1}(X_t)\le41+(\iota+1)M_m,\qquad
h^{2,1}(X_t)\le C_m+G_m+21+\frac{\iota M_m}{2}Q_m.
}
\]
$m=0$ 的既有较小终端常数仍可使用。

上一批有限、奇异、负半定的完整例外根轨道配置所导出的共同 pencil，现在无论两个底作用如何都适用：正 kernel 向量给出不变 primitive nef 平方零类，所有例外根竖直，随后直接代入本定理。仍未覆盖水平例外曲线、无共同 pencil 的实际端点配对或未经其他约化的带正方向轨道配置，也没有构造所有 CY₃ 必备的 K3 退化链。

### 第六批：水平例外收缩只留下一个次数参数

在同一实际共同极化链中，允许 $h_i$ 的例外配置 $E_i$ 对共同 primitive pencil $F$ 含水平根。令
\[
H=F(E_1+E_2),\qquad
K_{m,H}=8m+680H,\qquad
L_{m,H}=12248+12256m+1095480H.
\]
[水平例外预算](../work/common-pencil-horizontal-exceptional-budget.md) 证明
\[
\boxed{M\le34L_{m,H},\qquad
G\le(1+\iota K_{m,H})L_{m,H}.}
\]
系数下界仍用于原始 $c_\alpha\ge1/\iota$，不用于分配后可能任意小的 $\lambda_\alpha c_\alpha$。

新的关键是实际底项满足 $b_iE_i=0$。将一个归一化 nef 前驱写成 $a_i=q_i+t_iF+v_i$，其中 $v_i$ 在竖直根空间内，nef 性使每个竖直根上的 $|v_iC|$ 至多一。逆 Cartan 行和界因而给出
\[
-v_i^2\le18\cdot170=3060.
\]
若 $C$ 是该端的水平例外根、$f=FC\ge1$，则 $a_iC=0$ 和负定正交空间的 Cauchy–Schwarz 不等式给出
\[
P_iC\le1532f+\sqrt{6120}\le1611f,
\qquad P_i=q_i+2F.
\]
所以 $P_iE_i\le9+1611FE_i$；预算不再含一个独立的未知测试次数。实际底项为零时只更换辅助 nef 前驱，原来的 $b_i$ 与分配保持不变。

保留 signed exceptional correction $D_i\le1360E_i$ 与完整判别式 $U_i=h_i^*\Delta_i$，两条能量不等式为
\[
FA+\tfrac12\sum_iFU_i\le K_{m,H},\qquad
\sum_iP_iA_i+\tfrac12\sum_iP_iU_i\le L_{m,H}.
\]
第二式还舍去了非负的实际底项位移能量。这里没有把第一式误换成仅适用于竖直收缩的 $8m$。

为记录终端拓扑的完整常数，缩写 $K=K_{m,H}$、$L=L_{m,H}$，置
\[
J=(68+4K)L,\qquad N_H=36+\min(2,H),
\]
\[
\Xi=J+18K+2HL+9H+1611(2KH+H^2)+N_H.
\]
将判别式严格变换的约化拉回与全部 $E_i$ 合并，K3 归一化公式同时控制其奇点缺陷、亏格和收缩接触点，得到
\[
\sum_i|e(\Delta_i)|\le136L+2J+\Xi,\qquad
\sum_i\#\operatorname{Sing}\Delta_i\le J+38.
\]
沿源终端纤维与 Betti 公式，
\[
\tfrac12\sum_i b_3(W_i)\le
\mathcal C_{m,H}:=68L+\tfrac32J+\tfrac12\Xi+259+76\iota.
\]
令 $M_{m,H}=34L$、$G_{m,H}=(1+\iota K)L$，以及
\[
Q_{m,H}=\max_{0\le d\le\iota M_{m,H}}D'_d+2+19\cdot119.
\]
源 MMP／半稳定链公式给出
\[
\begin{aligned}
h^{1,1}(X_t)&\le41+(\iota+1)M_{m,H},\\
h^{2,1}(X_t)&\le\mathcal C_{m,H}+G_{m,H}+21+
\tfrac{\iota M_{m,H}}2Q_{m,H}.
\end{aligned}
\]
当 $H=0$ 时精确恢复第五批竖直收缩的常数；没有重新声称源常数 $D'_d$ 已被本批独立证明或数值计算。

### 高亏格固定分量给出新的绝对子类

若某端的固定除子 $R_i$ 含光滑亏格至少二的分量 $Q$，则 $Q^2\ge2$ 且 $Q$ nef。对该端任意例外根 $C$，有 $0\le QC\le2$：若 $C$ 逐点固定，它与另一固定分量 $Q$ 不交；若仅作为集合固定，其上两个固定点给出 $R_iC=2$；若被交换，负定性给出 $R_iC\le C\sigma_i(C)\le1$。逐点固定根虽有 $R_iC=-2$，不影响单独的 $QC=0$ 结论。

$Q^2>0$ 迫使 $FQ>0$，故该端的 pencil 底作用必平凡，且 $FQ\le FR_i=4$。按 $Q$ 正交分解并使用 Hodge index，
\[
FC\le
\frac{(FQ)(CQ)}{Q^2}+
\sqrt{\frac{(FQ)^2}{Q^2}
\left(2+\frac{(CQ)^2}{Q^2}\right)}
\le4+\sqrt{32}<10.
\]
由于 $FC$ 为整数，每根至多九；每个负定例外配置至多十九根，故
\[
\boxed{FE_i\le171.}
\]
两侧都有这样的固定分量时 $m=2,H\le342$；一侧满足该条件、另一侧例外曲线全竖直时 $H\le171$。代入上一节即得这些实际子类的绝对整链界，而不要求其例外曲线本身竖直。

### 水平收缩的实际例子与剩余几何条件

[几何稿](../work/common-pencil-horizontal-contraction-geometry.md) 区分有限光滑商 $S\to\overline B$ 与其后的双有理映射 $g:\overline B\to B$，证明给定 pencil 的不变底商经 $g$ 下降，当且仅当全部实际例外曲线竖直；底作用非平凡时，其纤维拉回对应 $2F$。将水平根正交投影掉会产生 nef-big 类，不能继续当作原来的 isotropic pencil。另一方面，任何水平曲线若有有限的全对合群轨道，则该群有限；这仍不保证全部例外轨道负定。

取两条光滑横截平面三次曲线 $A_3,C_3$，在
\[
W=\mathbb P^1\times\mathbb P^2,\qquad
S=\{x^2A_3+y^2C_3=0\}
\]
得到实际光滑反典范 K3 边界。投影到 $\mathbb P^2$ 收缩九条 $(-2)$ sections。对原 $\mathbb P^1$ pencil 的纤维类 $F$，有 $FE=9$、$R=2F$，而完整迹的修正恰为
\[
D=2E,\qquad FD=18,\qquad Fn=9.
\]
因此水平修正项确实存在，不能由一般 conic cap 几何自动删去。

选择一般三次 pencil，使其十二个奇异纤维均不可约；在光滑商 $\overline B=\operatorname{Bl}_9\mathbb P^2$ 上以 Mordell–Weil 平移改变同一 cap 的边界标记，可以得到两组各自负定的例外根，其中一对交数为 $2n^2-2$，对 $n\ge2$ 产生正方向。两覆盖对合仍相同，生成群仅二阶。

进一步固定另一条 pencil $F_{\rm r}=\pi^*(\overline H-\overline E_1)$，其一般纤维是沿四点分歧的双覆盖 $\mathbb P^1$。对某条被平移的实际例外根 $C_n$，
\[
\boxed{F_{\rm r}C_n=4n^2-6n+2\longrightarrow\infty.}
\]
这说明固定给定 pencil 的 $H$ 不能仅由单 cap 条件统一控制。原来的共同 $F$ 仍对每端满足 $FE_i=9$，故该例子本身没有证明 $\min_F H$ 无界；也未构造满足实际共同极化及平滑条件的完整 paired path。这是第六批的边界。第七批下面用不同的 Coble 模型处理全部 pencil 的优化问题，同时说明这个双椭圆固定集例子为何保留低次数选择。

### 第七批：固定椭圆曲线给出更小的绝对子类

[椭圆固定集稿](../work/common-pencil-elliptic-fixed-locus-reduction.md) 取某一覆盖对合的光滑固定椭圆曲线 $Q$。它本身就是 primitive nef 等向类，定义完整 genus-one pencil $|Q|$；沿 $Q$ 的局部作用为 $(u,v)\mapsto(u,-v)$，故该对合在 pencil 的底上必非平凡。其他固定椭圆曲线与它不交，因此与它同类；至多有两条。两条椭圆曲线已占满两个固定底纤维，此时不存在额外有理固定分量。

令 $F_Q=[Q]$。要把它用于两端预算，所需条件是另一覆盖对合保持这个类，而非只知道生成群有限。若两个对合交换，该条件自动成立，因为另一对合把椭圆固定分量送到同类分量。一般有限群下不作这一推断。

在本端的负定例外配置中，逐点固定的有理根与 $Q$ 不交；非逐点固定但集合不变的根满足 $QC\le2$；被交换的根满足 $QC\le1$。双椭圆固定集时 $R=2F_Q$，交换根必竖直，水平不变根的次数至多一。进一步在光滑有理商面 $Y$ 上按实际双有理例外像计数，可把“十九条 K3 根”换成更紧的商面 Picard 预算：若固定集为一条椭圆加 $k$ 条有理曲线，则
\[
K_Y^2=-k,\qquad \rho(Y)=10+k,\qquad
\#\operatorname{Irr}\operatorname{Exc}(Y\to B)\le9+k.
\]
每个非分支水平例外像的总拉回次数至多二；双椭圆时至多一。因此
\[
\boxed{
F_QE\le
\begin{cases}
9,&\text{两条椭圆固定曲线},\\
18,&\text{一条椭圆且无有理固定分量},\\
2(9+k),&\text{一条椭圆加 }k\text{ 条有理固定曲线}.
\end{cases}}
\]
不使用固定集分类，$\rho(Y)\le20$ 已给出最后一项至多 $38$。Nikulin 的固定集公式由 Artebani–Sarti–Taki Theorem 3.1 核对，给出不变格秩与判别长度
\[
r_\sigma=10+k,\qquad a_\sigma=10-k.
\]
$k=10$ 会产生签名 $(1,19)$ 的偶幺模格，与签名差须被八整除矛盾，故 $k\le9$，改进为 $F_QE\le36$。这里 $r_\sigma$ 是格秩，不是前述端点指数或下述截面环维数。

以下均附带原整链与实际共同极化等源假设；这些附加固定集条件把上一批依赖 $H$ 的条件界变成绝对界：

| 两端固定集与共同类条件 | $m$ | $H$ 上界 |
| --- | --- | --- |
| 两侧均有椭圆固定分量，且椭圆类相同 | $0$ | $72$ |
| 两侧各有两条椭圆固定曲线，且类相同 | $0$ | $18$ |
| 一侧双椭圆，另一侧仅一条椭圆，且类相同 | $0$ | $27$ |
| 两侧各仅一条椭圆，且类相同 | $0$ | $36$ |
| 一侧椭圆类被另一对合保持，另一侧有亏格至少二固定分量 | $1$ | $207$ |
| 上一行的椭圆侧为双椭圆固定集 | $1$ | $180$ |

此外，若一侧固定椭圆类被另一侧保持，而另一侧例外曲线全竖直，则 $H$ 只需本侧的 $9$、$18$ 或 $36$ 界。所有常数都直接代入第六批的 $K=8m+680H$、$L=12248+12256m+1095480H$ 及相应质量、拓扑公式。

群论上也有更明确的分界：无限对合群若已保持共同 primitive pencil $F$，那么任何有限群轨道的 nef 等向类必等于 $F$。否则其轨道和与 $F$ 产生一个不变正平方类，迫使积分格作用及其自同构核均有限。有限群下，轨道平均只保证 nef-big，不能恢复全部例外轨道的负定性；这仍是联合几何问题。

### 非平凡底作用仍可有无界的指定 pencil 例外次数

[Coble 稿](../work/common-pencil-nontrivial-base-exceptional-bound.md) 从一张一般 unnodal Coble 曲面 $Y$ 出发：它是一般有理平面六次曲线十个普通节点的 blowup，唯一 $|-2K_Y|$ 分支是一条光滑有理曲线。对应规范双覆盖
\[
\pi:S\longrightarrow Y
\]
为光滑 K3，其覆盖对合 $\sigma$ 的固定集仅有一条有理曲线 $R=-\pi^*K_Y$。写几何格基为 $h,e_1,\ldots,e_{10}$，$k=K_Y=-3h+\sum e_i$。每条 $(-1)$ 曲线 $E_j$ 的拉回 $C_j=\pi^*E_j$ 是 $(-2)$ 曲线，且 $RC_j=2$。

收缩 $E_j$ 得指数二 Halphen 曲面。投影公式证明
\[
F_j=R+C_j=\pi^*(e_j-k)
\]
是 primitive genus-one pencil，两个截面有相反覆盖特征，因此 $\sigma$ 的底作用非平凡。固定底纤维 $R+C_j$ 为 $I_2$ 型，但只有 $R$ 逐点固定；不能把另一个分量或另一个固定底纤维自动计入固定除子。

这个模型实现为真实三维 cap。设 $b:Y\to B$ 收缩 $E_{10}$，$L=-K_B$，取
\[
W=\mathbb P_B(\mathcal O_B\oplus L),\qquad
T=\{u^2=s_Dv^2\}\in|-K_W|,
\]
其中 $D\in|-2K_B|$ 有唯一普通节点。$T$ 有唯一 $A_1$ 奇点；在其点作三维 ambient blowup $\beta:V\to W$ 后，严格变换 $S'=-K_V$ 光滑并等同于上述 $S$。$V$ 光滑、射影、有理。适当选取
\[
P_W=-K_W+f^*A_B,\qquad
P_V=\beta^*P_W-\varepsilon Q_{\rm amb}
\]
为 ample 类，实际 scaling 先在 $2/\varepsilon$ 收缩 $\beta$，再在 $1$ 到达 Mori $\mathbb P^1$ 丛 $f:W\to B$。边界映射仅收缩 $C_{10}$，实际末端正常类及 trace 修正为
\[
n_0=2(R+C_{10}),\quad n_0C_{10}=0,\quad
N_{S/V}=2R,\quad D_0=4C_{10},\quad\Delta=0.
\]
这不仅是一个抽象格或双有理商的数值模型。

Cantat–Dolgachev 的 unnodal Coble 自同构定理实现以下格变换。令
\[
f=e_9-k,\qquad g=e_{10}-k,\qquad v=e_1-e_2,
\]
则 $f^2=g^2=0,\ fg=1,\ v^2=-2$ 且 $v\perp f,g,k$。Eichler 平移
\[
T_f(x)=x+2(xf)v-\bigl(2xv-4xf\bigr)f
\]
属于相应 Weyl 群的二级同余子群，并提升为与 $\sigma$ 交换的 K3 自同构。改变同一实际 cap 的标记，得到单一例外根 $C_n$，而固定共同 pencil $F=\pi^*g$ 满足
\[
\boxed{FC_n=8n^2,\qquad RC_n=2.}
\]
终端正常类为 $2(R+C_n)$，其 trace 修正 $4C_n$ 的 $F$ 次数为 $32n^2$。所以非平凡底作用与固定有理分量本身不能统一控制指定 pencil 的水平修正。

### 优化全部共同 pencil 后，单 cap 条件仍不足

[优化障碍稿](../work/common-pencil-optimized-degree-obstruction.md) 在同一 Coble K3 和同一 $\sigma$ 上取 $w=T_fT_g$。它在 $(f,g,v)$ 上的列矩阵为
\[
\begin{pmatrix}
25&4&20\\4&1&4\\10&2&9
\end{pmatrix},
\qquad
\chi_w(t)=(t-1)(t^2-34t+1).
\]
令 $\lambda=17+12\sqrt2$、$q_n=\lambda^n+\lambda^{-n}$，则 $q_0=2,q_1=34$，$q_{n+1}=34q_n-q_{n-1}$ 且 $q_n\equiv2\pmod4$。

用 $w^n$ 与 $w^{-n}$ 的提升分别标记同一个 cap。两侧各只有一条实际例外根，记为 $C_n,C_{-n}$，覆盖对合仍都等于 $\sigma$。存在固定的有理类 $u_S,z_S$ 使
\[
C_{-n}+C_n=q_nu_S+z_S,\qquad
u_S^2=\tfrac12,\quad z_S^2=-10,\quad u_Sz_S=0,
\]
且 $A=4u_S$ 是整的 nef-big 类，$A^2=8$。这里 $u_S$ 是实际 nef 类的归一化极限；并非凭格正平方直接断言 nef。

现在让 $F$ 遍历整个 $\operatorname{NS}(S)$ 中非零、整、nef、平方零的类，范围甚至比共同 primitive pencils 更大。$x=Fu_S=FA/4\ge1/4$。Hodge index 对 $u_S^\perp$ 上的分量给出
\[
|Fz_S|\le2\sqrt5\,x.
\]
因此对于每个 $n\ge1$，
\[
F(C_{-n}+C_n)\ge\frac{q_n-2\sqrt5}{4}
\quad\Longrightarrow\quad
\boxed{F(C_{-n}+C_n)\ge\frac{q_n-2}{4}.}
\]
最后一步使用左侧整数及 $q_n\equiv2\pmod4$。没有假定 $\operatorname{NS}(S)=\pi^*\operatorname{Pic}(Y)$，所以额外的 K3 类也无法绕开此界。共同 pencil 集非空，例如 $\pi^*g$。

| $n$ | $q_n$ | 对所有共同 pencil 同时成立的次数下界 |
| --- | --- | --- |
| $1$ | $34$ | $8$ |
| $2$ | $1154$ | $288$ |
| $3$ | $39202$ | $9800$ |
| $4$ | $1331714$ | $332928$ |

这些是统一下界，不是已算出的精确最小值。另有 $C_{-n}C_n=q_n^2/4-3>2$，因此两侧各自负定，完整并集却有正方向，即使对合群仅有二阶。

结论的范围是实际单 cap 条件下的成对边界标记；同一 cap 的拓扑本身没有变化。因此它排除了一种仅靠单端条件选择低次数 pencil 的证明路线，不给出实际整链 Hodge 数无界，更不反驳原题。第八批下面使用真正双端条件，证明这些不同 Coble 收缩标记不能组成实际共同极化链，并直接控制相应负定支撑子类的拓扑。

## 第八批：负定法丛支撑与真正双端约束

### 全部匹配缺陷由一个实际除子锁定

[负定支撑稿](../work/negative-support-normal-matching-budget.md) 从两个初始光滑反典范 K3 端帽出发。用实际粘合及 orbit 标记把所有边界运到同一 $S$，设

\[
N_-^0+N_+^0\equiv Z_0=\sum_\nu d_\nu R_\nu,\qquad d_\nu\ge0,
\]

其中 $R_\nu$ 的交矩阵负定。允许任意多次普通光滑连通边界曲线吹起，以及源框架中的任意光滑射影双 K3 边界 links。记两端实际吹起中心总除子为 $B_\pm$，links 的实际有效法丛缺陷总和为 $E$。法丛匹配先给出数值等价；本批证明它自动加强为

\[
\boxed{B_-+B_++E=Z_0}
\]

的有效除子等式。

关键是负定支撑上的有效代表唯一性。对任意 ample $A$，令 $M=-(R_\nu R_\eta)$，$v_\nu=AR_\nu$。正定且非对角元非正的矩阵满足 $M^{-1}v>0$，从而

\[
Q=A+\sum_\nu(M^{-1}v)_\nu R_\nu
\]

nef 且 big，零交的素曲线恰为这些 $R_\nu$。与 $Z_0$ 数值等价的任意有效除子必须全部落在这个支撑内；交矩阵可逆再强制系数相同。故实际链一旦存在，全部 $d_\nu$ 自动为整数，全部新增中心和缺陷曲线均为有理 $(-2)$-曲线，并且

\[
b_-+b_++\operatorname{mass}(E)=\operatorname{mass}(Z_0).
\]

源 link 定点预算于是把内部固定曲线／孤立点贡献 $a_i$ 与 cap 吹起数 $b=b_-+b_+$ 一起控制：

\[
b+\sum_i a_i\le\operatorname{mass}(Z_0),\qquad g_i=0.
\]

这条路线不需要共同 pencil 或 $H$ 上界。若只使用法丛和的负定性，不能擅自断言两端极化差也落在支撑空间。实际极化传递给出的精确形式是

\[
H_+-H_-=L N_-^0-T,\qquad
LB_-\le T\le L(Z_0-B_+)\le LZ_0,
\]

其中 $L\ge0$ 来自实际极化传递；有内部 link 时 $L>0$，无内部 link 时取 $L=0$。只有再控制个别 $N_-^0$，才得到对应的支撑结论。拓扑部分还明确要求初始端帽 $b_1=0$；有理连通端帽满足此条件。

### Coble 收缩曲线由实际极化唯一选出

[共同极化排序稿](../work/coble-common-polarization-ordering.md) 对第七批的实际 cap $V_E$ 证明如下性质。令 $\pi:S\to Y$ 为固定 Coble 商，$R$ 为唯一有理分歧曲线，$C_E=\pi^*E$ 为所选 $(-1)$-曲线的拉回。初始法类都是 $2R$，因此两端之和为 $4R$，上述定理迫使所有附加边界吹起及 link 缺陷都沿 $R$，两端实际极化之差落在 $\mathbb Q[R]$。

对经过这些吹起后的一个 cap，设 $H$ 是其实际 ample 限制。把其 ample 类写回原始环境，但不假设写回的类仍 ample。原 cap 中避开全部附加中心的零截面、环境例外平面内一般直线及过节点的严格变换纤维，分别强制 $D$ ample、$\varepsilon>0$ 和 $a-\varepsilon>0$。于是对任何不同的 $(-1)$-曲线 $E'$，都有

\[
\boxed{
HC_{E'}-HC_E
=2\bigl[(a-\varepsilon)(EE'+1)+(b_E^*D)E'\bigr]>0.
}
\]

也就是说，所选例外曲线是全部这类拉回曲线中唯一的最小次数曲线。另一方面 $RC_E=RC_{E'}=2$，所以增加 $\mathbb Q[R]$ 中的类不改变这两个次数的比较。若双端选择不同 $E_-,E_+$，两端 ample 性要求相反的严格排序，而实际极化传递要求排序相同，矛盾。

因此同一 Coble 商上的实际共同极化匹配链必须选择同一收缩曲线。第七批使最优 $H$ 无界的不同双曲标记被排除，结论允许全部上述附加边界吹起。它并未证明选择同一曲线就一定有平滑。多个有理分歧分量时，相同接触向量 $(R_jC_E)_j$ 的两个选择也必须相同；不同接触向量的情况尚未由此排序论证排除。

### 从完整限制映射得到精确秩

[限制秩稿](../work/negative-support-restriction-rank.md) 在负定匹配条件上增加两项明确假设：

\[
\mathcal W=\operatorname{span}_{\mathbb Q}[R_j],\qquad
[N_-^0],[N_+^0]\in\mathcal W,\qquad
\mathcal W\subset I_-\cap I_+,
\]

其中 $I_\pm$ 为初始端帽 $H^2$ 在完整 $H^2(S,\mathbb Q)$ 中的限制像。设 $d=\dim(I_-+I_+)$，内部 links 数为 $k$。则完整差限制映射满足

\[
\boxed{\operatorname{rank}\delta=22k+d.}
\]

证明在 $S^\circ=S\setminus\bigcup R_j$ 上比较两个实际开胞。Thom 同构及 excision 给出 $H^2(S)\to H^2(S^\circ)$ 的核恰为 $\mathcal W$；缺陷外的两个开胞拼成 $\mathbb P^1$-丛，法类在此处的有理第一陈类为零，故两截面限制之差落在 $\mathcal W$。这只需要第一陈类消失，不需要法丛全纯平凡。源 link 的入端限制满射允许逐个消去 $22$ 维内部变量；传递算子 $J_i$ 满足 $(J_i-1)H^2(S)\subset\mathcal W$。消元不假设 $J_i$ 可逆，端点包含 $\mathcal W$ 的条件保证最终剩余像恰为 $I_-+I_+$。

对有理连通初始端帽及确有源框架内严格 CY 平滑的路径，得

\[
\boxed{
\begin{aligned}
h^{1,1}&=b_2(V_-^0)+b_2(V_+^0)+b+\sum_i a_i-d-1,\\
h^{2,1}&=\tfrac12\bigl(b_3(V_-^0)+b_3(V_+^0)\bigr)+21-d.
\end{aligned}}
\]

额外零缺陷 links 的数量不会增加剩余不确定量。

### 有理分歧单节点端帽的绝对子类

进一步取光滑有理曲面上的 canonical 双覆盖 $\pi:S\to Y$，分歧原像为 $q$ 条互不相交的光滑有理曲线之和 $R$。把一条与分歧横截于两个不同点的 $(-1)$-曲线收缩，双覆盖分歧产生一个普通节点；按第七批的环境点吹起构造得到光滑有理端帽 $V_E$。这一构造及以下计算不要求底面反典范类 nef。

本批直接计算

\[
N_{S/V_E}=2R,\qquad
\rho(Y)=10+q,\qquad b_2(V_E)=11+q,\qquad b_3(V_E)=0,
\]

\[
I_E=\pi^*H^2(Y,\mathbb Q),\qquad \dim I_E=10+q,
\qquad [R_j]\in I_E.
\]

两端可以来自不同有理商，只要运到 $S$ 的完整分歧除子相同，且都按上述单节点方式构造。则

\[
1\le q\le10,\qquad 10+q\le d\le20,\qquad
b+\sum_i a_i\le4q,
\]

\[
\boxed{
h^{1,1}=21+2q+b+\sum_i a_i-d,\qquad h^{2,1}=21-d.
}
\]

因此该明确子类的所有合格平滑均满足

\[
\boxed{
h^{1,1}\le11+5q,\qquad h^{2,1}\le11-q,\qquad
h^{1,1}+h^{2,1}\le22+4q\le62.
}
\]

若两端限制像相同，则 $h^{2,1}=11-q$。特别地，同商 Coble 标记有 $q=1$，从而

\[
\boxed{h^{2,1}=10,\qquad h^{1,1}\le16.}
\]

相同分歧支撑没有被用来推断两商对合或限制像必相同。这里的 $62$ 是该单节点端帽子类的条件统一界，不是全部 CY₃ 的上界，也不保证任意候选匹配存在射影平滑。一般端帽的初始 Betti 数、个别法类及限制像支撑条件仍需另行控制。

## 第九批：从半负定支撑到全部分歧类型

### 垂直类的完整线性系，而不只是交数预算

[完整纤维预算稿](../work/isotropic-normal-fiber-budget.md) 取 K3 上 primitive nef 的 $F^2=0$ 类及其 genus-one pencil $p:S\to\mathbb P^1$，不要求 section。若整类 $\alpha$ 满足 $F\alpha=0$ 且有有效整代表，则存在唯一有效整除子 $Z_{\rm fix}$ 和整数 $M\ge0$，使

\[
\boxed{
|\alpha|=Z_{\rm fix}+p^*|\mathcal O_{\mathbb P^1}(M)|,
\qquad h^0(S,\alpha)=M+1.
}
\]

$Z_{\rm fix}$ 只含可约纤维的有理分量，且不能从中减去任何完整 scheme fiber。它的支撑未必负定：一个非约化纤维的全部约化分量可以留在固定部分，仍不足以构成完整 scheme fiber。

证明逐纤维使用交矩阵。其核恰由完整纤维重数向量 $\mu$ 张成，且 $\gcd(\mu_j)=1$。同一数值类的两个有效垂直整除子之差，因而只能是整数倍完整纤维之和。从任一代表中减去尽可能多的完整纤维，所得余部与起始代表无关，恰为 $Z_{\rm fix}$。K3 上数值等价等于线性等价，再由连通纤维得到上述截面数。

对 $\alpha\equiv mF+Z$，若 $Z$ 是整有效负定垂直除子，直接有 $Z_{\rm fix}=Z,\ M=m$。若 $Z$ 的系数是有理数，则每个相关纤维上必须解

\[
z_{tj}+\eta_t\mu_{tj}\in\mathbb Z,
\qquad 0\le\eta_t<1.
\]

存在解时余数唯一，固定整除子是 $Z+\sum_t\eta_tT_t$，移动次数为 $m-\sum_t\eta_t$；若整性或非负整数条件不成立，就不存在相应实际匹配。对于有效负半定而非负定支撑，一个连通奇异块的正核向量还会自动给出完整纤维，从而产生所需 primitive pencil。

记 $K=\operatorname{mass}(Z_{\rm fix})$。rank-eighteen 的纤维分量预算及 Kodaira 重数表给出每个完整纤维的质量至多 $34$；贡献亏格的光滑纤维质量只有一。因此同一实际修正除子的质量和亏格不能分别取最坏值，而有

\[
\boxed{
A+33G_{\rm eff}\le K+34M,
\qquad G_{\rm eff}\le M.
}
\]

这里 $A$ 包括 cap 吹起数与全部 link 的二阶拓扑贡献，$G_{\rm eff}$ 包括 cap 中心和 link 固定曲线的全部亏格。若初始两端 $b_1=0$ 且确有源框架内平滑，则

\[
h^{1,1}+h^{2,1}
\le B_0+G_0+K+34M+20-2\kappa,
\]

其中 $B_0$ 为初始两端 $b_2$ 和，$G_0$ 为初始两端 $b_3$ 和的一半，$\operatorname{rank}\delta=22k+\kappa$。这直接用于初始法丛和，不需要原先关于端点 deck 作用或所选 MMP 的假设；$K,M,B_0,G_0$ 对任意端帽仍未绝对有界。

### 同分歧类的单节点双覆盖端帽：全部分歧类型统一有界

[双覆盖端帽稿](../work/canonical-double-cover-cap-topology-bound.md) 推广第八批的实际构造。每端从光滑有理面的 canonical K3 双覆盖出发，收缩一条与光滑分歧横截两点的 $(-1)$-曲线，再在相应 $\mathbb P^1$-丛中吹起唯一双覆盖节点，得到光滑有理端帽。若 $R$ 为 K3 上的约化分歧除子，则不论其分量亏格，都有

\[
N_{S/V_E}=2R,\qquad
b_2(V_E)=r+1,\qquad b_3(V_E)=0,
\]

\[
I_E=\pi^*H^2(Y,\mathbb Q),\qquad
\dim I_E=r=10-R^2/2.
\]

新的双端假设只要求运到同一 K3 后 $[R_-]=[R_+]$，不要求实际除子、商对合或限制像相同。全部实际修正的总除子于是满足 $D\equiv4R_-$。对任意内部 links，两向消元分别保留一个端帽限制像，故 $\kappa\ge\max\{r_-,r_+\}$。两端均为上述 node cap 时，一般有

\[
h^{1,1}+h^{2,1}\le22-|r_--r_+|+M(D)+G(D).
\]

同分歧类使 $r_-=r_+$，于是只需统一控制整个有效类 $4R$，不必先确定 $\kappa$ 的精确值。

高亏格分歧写为 $R=C+\sum_{j=1}^qR_j$，$g(C)=g\ge2$，$d=C^2=2g-2$。Nikulin 固定集公式给出 $g\le10,\ g+q\le11$。本批的独立曲面估计是：对任意整 nef-big 类 $H$、$d=H^2$、其零交根上的有效整除子 $N$，以及实际有效整 $D\equiv mH+N$，有

\[
\boxed{
\begin{aligned}
M(D)&\le M(N)+md+m\sqrt{\mathcal Kd(1+2d)},\\
G(D)&\le md+\tfrac12m^2d,
\end{aligned}
\qquad \mathcal K=\mathbf1^{\mathsf t}\mathsf C^{-1}\mathbf1\le3230.
}
\]

其中 $\mathsf C$ 是完整零交根配置的正 Cartan 矩阵。关键是把每条正次数曲线投影到全部零交根空间，先以 Hodge index 控制联合范数，再用 Cauchy–Schwarz 控制全部根系数之和；不再分别支付每个根接触点的最坏常数。初始负部 $N$ 的真实系数始终保留。

取 $H=C,m=4,N=4\sum R_j$ 后，结合上述单侧秩下界，得到

\[
h^{1,1}+h^{2,1}
\le22+4q+16d+4\sqrt{3230d(1+2d)}<6182.
\]

有理分歧由负定唯一性处理，椭圆分歧由完整纤维定理处理，统一结果为：

| 分歧类型 | 合格平滑的 Hodge 和界 |
| --- | --- |
| 全部 $s$ 个分量有理 | $22+4s\le62$ |
| 一个椭圆分量及 $q$ 个有理分量 | $158+4q\le198$ |
| 两个椭圆分量 | $294$ |
| 一个亏格 $g\ge2$ 分量及有理分量 | 上式，严格小于 $6182$ |

因而该整个明确端帽子类可以取

\[
\boxed{h^{1,1}+h^{2,1}\le6200.}
\]

这里始终要求实际匹配、所列端帽构造及源框架内平滑。它没有把 normal matching 当成共同极化或平滑存在性，也没有控制分歧类不相同的两端，更没有给出一般 CY₃ 的绝对界。

### 固定实际投影极化的有限选择与逃逸条件

[分歧接触向量稿](../work/ramification-profile-polarization-reduction.md) 继续处理同一 canonical 商、全部分歧分量有理的情形。两端实际极化差在 $\mathcal W=\operatorname{span}[R_j]$ 中，故有共同的 nef-big 投影

\[
J=H_i+\frac12\sum_j(H_iR_j)R_j.
\]

所选收缩曲线 $E$ 的接触向量 $\mathbf p(E)=(R_j\pi^*E)_j$ 为非负整数向量，坐标和为二。实际 ample 条件强制 $\pi^*E$ 是同一接触向量族内 $J$-次数的唯一严格最小者。因此，对一个固定 $J$，候选收缩曲线总数至多

\[
\frac{q(q+1)}2\le55.
\]

有限性不只来自向量数目：每个向量族内的唯一选择依赖实际极化排序。固定 ample $A$ 并归一化 $AJ=1$，若选中曲线逃离全部有限集，则 $J^2\to0$。证明在 $J^2\ge c>0$ 的紧集内，以每个向量族的一条参考曲线给统一次数界，Hodge index 再把所选整根类限制到有界格点集合。极限可能是无理各向同性类，不能因此宣布得到 primitive pencil。

对于不同接触向量的两个选择，实际重复边界吹起给严格递减的 exceptional 系数；一般分歧纤维的接触阶为二，前两次吹起后的实际 ample 度进一步限制它们的总和。保留这些系数和 link 极化传递后，设 $x_i=a_i-\varepsilon_i>0$，$L\ge0$ 为总 orbit degree，$s=\tfrac12\|\mathbf p(E_+)-\mathbf p(E_-)\|_1\in\{1,2\}$，有

\[
E_-E_++1<\frac{s(a_-+a_++2L)}{x_-+x_+}.
\]

无额外 cap 边界吹起时，右侧加强为 $2sL/(x_-+x_+)$，所以 $x_-+x_+\ge4L$ 足以排除全部不同选择。一般情形尚未证明比值

\[
\eta=\frac{x_-+x_+}{a_-+a_++2L}
\]

具有统一正下界；也没有把多分歧情形的 $a_i/2,\varepsilon_i/2$ 无条件当成实际 MMP 墙。因此这是可检验的相对约束与逃逸条件，不是全局有限性定理或无界例子。

## 第十批：不同分歧类、实际极化与混合交数

本批几何稿分别为 [有限阶乘积与混合分歧拓扑](../work/finite-product-ramification-topology.md)、[原始修正除子与共同极化](../work/mixed-ramification-polarization-bound.md)、[不同分歧类的共同纤维预算](../work/mixed-ramification-isotropic-bound.md)。三者处理不同的明确假设，没有把其中任何一个条件当作一般 CY₃ 自动具有的结构。

### 初始端帽不再限于一个节点

在每个光滑有理商面 $Y_i$ 上，可选择零条、一条或多条两两不交的 $(-1)$-曲线，每条与光滑分歧横截于两个不同点。收缩它们后，在 split $\mathbb P^1$-bundle 中取 canonical 双覆盖边界，再吹起所有环境节点，得到光滑有理端帽。令 $R_i$ 为运到共同 K3 的约化分歧除子，$r_i=\rho(Y_i)$。无论所选节点数多少，均有

\[
N_{S/V_i^0}=2R_i,\qquad
b_2(V_i^0)=r_i+1,\qquad b_3(V_i^0)=0,
\]
\[
\operatorname{im}H^2(V_i^0,\mathbb Q)|_S
=\pi_i^*H^2(Y_i,\mathbb Q),\qquad
r_i=10-\frac{R_i^2}{2}\le20.
\]

因此第九批的单侧限制秩下界与拓扑抵消仍适用。令 $D$ 为全部实际 cap 吹起中心及 link 缺陷的有效整除子总和，则

\[
D\equiv D_0:=2R_-+2R_+,
\qquad
h^{1,1}+h^{2,1}
\le22-|r_--r_+|+M(D)+G(D).
\]

这里 $M$ 是系数质量，$G$ 是加权归一化亏格。原有同分歧类的 $6200$ 界也随相同初始数据扩展到这个端帽类。

### 实际修正除子相等时的 $70$ 界与有限群结构

先考虑更强的实际除子条件

\[
\boxed{D=2R_-+2R_+\quad\text{作为有效除子相等}.}
\]

这比上述数值等价强。固定集分类给每侧 $M(R_i)+G(R_i)\le12$，所以直接得到

\[
\boxed{h^{1,1}+h^{2,1}\le70-|r_--r_+|\le70.}
\]

这一拓扑推论需要实际源平滑，但不需要先证明对合生成有限群。共同极化另外给出一个更强的结构结论：在该除子条件下，两个覆盖对合必生成有限群。

证明保留真正的 ample 测试。把一个端帽上实际极化的限制写成

\[
H_i=a_iR_i+\sum_j x_{i,j}C_{i,j}+\mathcal B_i-\Lambda_i,
\qquad
x_{i,j}>0,\quad \mathcal B_i\text{ nef-big}.
\]

无节点时求和为空。一般纤维与节点处的实际曲线给这些正号；分歧纤维与边界的接触阶为二，给沿该分歧分量重复吹起的系数和上界。属于 $R_i$ 而不属于另一端的分量，在 $D_0$ 中总系数恰为二，因此该端沿它的极化扣除系数严格小于 $a_i$。

设 $B_i$ 为实际 cap 中心除子，$L\ge0$ 为总 link orbit degree。传递式保留

\[
H_+-H_-=2LR_--T,\qquad
LB_-\le T\le L(D_0-B_+).
\]

按两端独有分量及共有分量逐项配平，可以构造同时被两个覆盖对合保持的有理大类：在任一端表达中，它都是 $\mathcal B_i+\sum_jx_{i,j}C_{i,j}$ 加非负分歧组合。共有分量本身同时不变，可以增大其共同系数。这个论证没有假定吹下的极化仍然 ample。

K3 上固定一个有理大类的自同构群有限。稿件直接证明这一点：取 $mK=A+E$，其中 $A$ ample、$E$ 有效；保持 $K$ 的自同构使 $A\cdot gA$ 有界，Hodge index 将 $gA$ 限制到有限个整类，再用极化 K3 的有限稳定子。于是两对合之积为有限阶 symplectic 自同构。

因此，若两端分歧除子有共有分量，两个覆盖对合实际上相同。特别地，同一纯有理分歧除子的情形由负定唯一性自动满足 $D=4R$；实际共同极化进一步排除不同商对合，恢复相同限制像。若有 $q$ 个分歧分量，则

\[
h^{2,1}=11-q,\qquad h^{1,1}+h^{2,1}\le22+4q\le62
\]

仍以指定源平滑为前提。旧稿允许不同限制像的拓扑条件式保持为历史结果；本批补上的是实际共同极化造成的更强约束。

### 允许修正出现新支撑时的有限阶乘积界

若只知道 $D\equiv D_0$，则 $D$ 可能出现新的曲线，不能套用 $70$。新的有限阶乘积定理在这个更大的类中给出

\[
\boxed{\sigma_-\sigma_+\text{ 有限阶}
\quad\Longrightarrow\quad
h^{1,1}+h^{2,1}<15\,000\,000.}
\]

这个常数未作优化；其作用是去掉两端分歧类相同的条件，并允许所有实际有效整代表。

若两对合不同，它们的分歧曲线无共有分量，且所有交点横截。理由是：乘积为非平凡有限阶 symplectic 自同构，固定点数至多八；在共同固定点同时线性化有限群并平均 Hermitian 度量，两反射若具有同一固定切线就相等，导致乘积局部、进而全局恒等。于是

\[
R_-R_+\le8.
\]

为把交数转成完整除子预算，新稿先在 $D_0$ 的系数盒中取最大 nef 子除子 $P$，并直接证明

\[
D_0=P+N,\qquad
0\le P,N\le D_0,\qquad PN=0,
\]

其中 $N$ 为负定有理曲线配置。若其某连通块不负定，Perron 正特征向量会允许继续增大 nef 子除子，产生矛盾。ADE 逆矩阵给 $P$ 的分母界；此处不需要额外输入一般 Zariski 分解定理。

同时，对任意整 nef-big 测试类 $H$，记 $d=H^2$、$B=HD_0$、$K_0$ 为 $D_0$ 在 $H$-零交根上的原始系数质量，新稿证明

\[
M(D)+G(D)\le K_0+92B+\frac{B^2}{2d}.
\]

关键是保留原始零交根系数：实际根向量等于原始根向量加实际正次数曲线的投影，再减去原始正次数曲线的非负投影。因此不必先把 $D_0$ 写成整 nef 类加零交有效除子。

在两对合不同的分支，若正亏格分歧分量之和是 big，直接有 $B\le104$，得到 $h^{1,1}+h^{2,1}<12\,500$。否则所有分歧分量亏格至多一，$P^2\le8R_-R_+\le64$；负部每个 ADE 块最多九个顶点，统一分母 $2520$ 足够，得到所列 $15\,000\,000$ 界。负定与各向同性分支另由刚性及整纤维定理处理；两对合相同时直接使用同分歧类的 $6200$ 界。

无有限阶假设时，定义不含共有分量自交的非负混合交数

\[
J=\sum_{\substack{C\subset R_-,\,C'\subset R_+\\C\ne C'}}CC'.
\]

同一证明给

\[
h^{1,1}+h^{2,1}
\le66+\left(92\cdot2^{19}+\frac12\right)(288+8J).
\]

所以这个 canonical 端帽类中的无界 Hodge 序列，必须伴随无界混合交数；有限阶乘积分支已被排除。没有声称实际无限阶分支存在无界序列。

### 共同纤维类下的 $450$ 界

另一个不要求分歧类相等的子类是：存在 primitive nef 整类 $F$，满足

\[
F^2=0,\qquad FR_-=FR_+=0.
\]

不预设两个覆盖对合都保持 $F$。由 nef 性，每个分歧分量都竖直；亏格至少二的分量因此不可能出现。整纤维分类写成

\[
D=Z_{\rm fix}+\sum_tk_tT_t,\qquad
\sum_tk_t=M,\qquad K=M(Z_{\rm fix}).
\]

这里 $T_t$ 为完整 scheme fiber。新的预算分别控制联合修正成本和实际 Hodge 成本：

\[
\boxed{A+33G_{\rm eff}\le612,\qquad
h^{1,1}+h^{2,1}\le450.}
\]

两个常数来自不同估计，不能相互替代。

纯有理分歧时，若两侧在某可约纤维上共同覆盖全部分量，则该纤维不能含共有分歧分量：相邻分量会因此不能归属于任一侧。全覆盖纤维遂被两组各自不交的分量二色化，$D_0$ 在其每个分量上的系数恰为二。因此每个完整纤维可抽取的次数至多二，并受其 scheme multiplicity 进一步限制。

若两侧有理分歧分量数均至多九，则 $K+34M\le612$。令 $c$ 为 $S$ 上最大的完整纤维系数质量，则任意实际代表满足

\[
M(D)+G(D)\le K+cM,\qquad K\le36-2M.
\]

取质量达到 $c$ 的纤维 $T$。由 $\sum_t e(T_t)=24$ 与原始除子在 $T$ 上至多能抽取的次数 $k_T^0$，

\[
M\le24-e(T)+k_T^0.
\]

Kodaira 各类型的通式给 $(c-2)M\le392$，故 $M(D)+G(D)\le428$，加上至多 $22$ 的初始拓扑项即得 $450$。这是类型公式和二次不等式的解析估计，没有运行纤维样本。

在两侧均为纯有理分歧的情况下，若某侧有十个分量，其商面的限制像已占满 $\operatorname{NS}(S)_{\mathbb Q}$，迫使该侧对合保持 $F$。它在 pencil 底上的作用非平凡，全部固定曲线只落在两个底固定纤维，于是该分支有更小的 $198$ 界。含椭圆分歧分量时，相应固定纤维的限制给 $294$ 界。三者合并还分别给出 $h^{1,1}\le448$、$h^{2,1}\le20$。

若两端分歧支撑的联合交矩阵负半定但非负定，先前正核论证自动给上述 $F$；负定联合支撑则直接有 $62$ 界。这里仍未把共同边界 pencil 延拓到一般 CY 平滑，也未证明任意端帽对都落入这些分支。

## 第十一批：一般 bundle 端帽、实际正熵与抛物分支

### 任意线丛产生的真实端帽及其法丛

完整证明见 [OT1–25](../work/tautological-cap-orbit-trace-bound.md)。对光滑有理曲面的 canonical K3 双覆盖 $\pi:S\to Y$，任取线丛 $A$，评价商给出闭嵌入
\[
S\hookrightarrow V=\mathbb P_Y(\pi_*A),\qquad
\mathcal O_V(1)|_S=A.
\]
局部双覆盖代数中的坐标为 $[1:t]$，其像由二次方程定义。伴随与 $\operatorname{Pic}(Y)$ 无挠性说明它恰为反典范除子；norm 的行列式公式给出
\[
\pi^*(\det\pi_*A-K_Y)=A+\sigma^*A,
\qquad
N_{S/V}=2R+(1-\sigma^*)A.
\]
反过来，光滑 rank-two bundle 中任何向有理底面有限二比一的反典范 K3 都来自此构造。这里不要求丛分裂，也不限制 $A$ 的反不变部分。

初始拓扑与限制像是
\[
b_2(V)=\rho(Y)+1,\quad b_3(V)=0,\qquad
I=\pi^*H^2(Y,\mathbb Q)+\mathbb Q[A].
\]
因此像维数可能比旧模型多一；稿件保留这项，用单侧限制秩下界仍得到
\[
h^{1,1}+h^{2,1}\le22+M(D)+\gamma(D),
\]
其中 $D$ 是全部实际 cap 修正与 link 缺陷的有效整除子。这一拓扑结论继续要求指定源半稳定平滑。

若两端对合相同，则
\[
D+\sigma^*D\equiv8R.
\]
质量用轨道和估计，再除以二；亏格则直接用原来整除子 $D$ 与不变测试类的交数估计，避免把二次项放大。由此保留原有全部常数：有理分歧 $62$，一个椭圆分量 $198$，两个椭圆分量 $294$，任意分歧类型 $6200$。这里的共同对合条件不能仅以共同分歧类替代，因为必须同时消去两个任意反不变项。

一般有限乘积的阶记为 $n\le8$，生成群 $\mathfrak G$ 阶为 $2n$。令 $T$ 为全部 $n$ 个反射对合的分歧除子之和，二面体共轭重数给出
\[
\sum_{g\in\mathfrak G}g^*D\equiv8T.
\]
不同分歧除子无共同分量且交数至多八，故 $T$ 的最大 nef 子除子 $P$ 满足
\[
P^2\le n(8n+10).
\]
它由唯一性自动群不变。用 $qP$ 作整测试类，$q\le2^{19}$，可同时控制实际 $D$ 的次数、根系数和归一化亏格。完整上界为
\[
h^{1,1}+h^{2,1}\le140+27232\cdot2^{19}.
\]
若全部正亏格分歧分量之和为 big，则改善为 $49202$。这些常数旨在给出不依赖任意 $A_\pm$ 的统一性；原先更特殊的 canonical 模型继续使用它自己的较小界。

### 共同极化确实允许正熵的新修正支撑

[GC1–32](../work/general-correction-polarization-constraint.md) 首先证明可复用的修正 ampleness 引理：设 $\alpha:\widetilde V\to V$ 沿 $C\subset S$ 吹起，$S'$ 为严格边界，$B$ 为原端帽上的 ample 类，$t>0$。若
\[
P=\alpha^*B+tS',\qquad P|_{S'}\text{ ample},
\]
则 $P$ 在整个 $\widetilde V$ 上 ample。证明对曲线、曲面及三维体积应用 Nakai–Moishezon；没有把边界 ample 偷换成环境 ample。

此引理给出成对新中心的充分构造准则，并在经典 Wehler incidence K3 的两个双平面投影上实现。两边各做一次普通光滑曲线吹起后，实际积分极化同限为 $2(h_-+h_+)$，法丛互逆；足够高次共同极化的截面给出射影 SNC 粘合。对合乘积特征值为 $7\pm4\sqrt3$，且共同不变的 NS 实子空间为零。

该构造的作用是严格否定“共同极化加线性／数值匹配必迫使有限群或零熵”的推广。它达到实际射影 d-semistable SNC 配对，并明确列出若要继续取得平滑尚须接上的全局接口；本文没有对它附加平滑 CY 的 Hodge 数，也没有声称原题的反例。

### 零熵自动产生共同纤维化，并留下一个内禀位移

[PD 稿](../work/parabolic-deck-product-reduction.md) 从 $\tau$ 无限阶且 NS 谱半径一出发。整格上的特征值为单位根，取非平凡 unipotent 幂；对一般 ample 类的多项式轨道取最高次项，得到非零有理 nef 各向同性射线。固定射线的唯一性与 $\sigma_i\tau\sigma_i=\tau^{-1}$ 使两个对合都保持其 primitive 整生成元 $F$。因此这里不再预设共同 pencil。

每侧对底 $\mathbb P^1$ 的作用只有两个分支：非平凡时 $FR_i=0$，平凡时一般椭圆纤维上的对合有四个固定点，$FR_i=4$。对前述 canonical 端帽及所有允许的实际修正：

| 两侧底作用 | 指定源平滑下的 Hodge 和控制 |
| --- | --- |
| 均非平凡 | 已有共同竖直分歧定理给 $450$ |
| 恰一侧平凡 | 新的逐曲线预算给 $416998$ |
| 均平凡 | 新的内禀位移 $s$ 给 $833702+272s$，尚无统一 $s$ 界 |

混合分支选用平凡侧的修正 nef 测试类 $P$，有 $P^2=4$、$PF=1$、所有 prime 曲线的度至少 $1/34$。平凡侧的 $PR_h\le6130$，另一侧的分歧位于最多两个完整纤维，$PR_v\le2$。因此任意实际整代表 $D\equiv2R_h+2R_v$ 满足 $PD\le12264$、$FD=8$；对每条水平曲线和竖直曲线分别估计 $1+g$，得到
\[
M(D)+\gamma(D)\le34\,PD\le416976.
\]
这一步直接用于实际修正，不要求它停留在原分歧支撑。抛物混合分支还另有非负混合交数 $J\le22$ 的几何结论。

双平凡分支的两个归一化有理等向类 $q_\pm$ 由实际对合和共同纤维化唯一确定，$s=q_-q_+\ge0$。它既控制测试次数，也刻画抛物平移的二阶幂零位移。因而下一步缺口是实际共同极化能否约束这个 $s$；本批没有将其假定为有界。

## 三次权切向

本节回到截面环，$r$ 表示 $\dim R_1$，与前述 K3 指数无关。对源项目的实际非纤维化最小选择子，令
\[
R=P/I,\quad V=H^3\ge730,\quad c=c_2(X)H,\quad12r=2V+c,
\]
\[
w=\dim\frac{R_4}{R_1R_3+R_2R_2},\quad
\mu_3=\dim\frac{R_3}{R_1R_2},\quad E_j=(I/P_+I)_j.
\]

源项目已经消去所有 $T_R^1(-m)$、$m\ge4$。本批次证明以下更细分支。

若 $r\le w+2$，四次预算 $2w\le10+V-3r$ 给出
\[
0<\delta=r-3\le(V-1)/5.
\]
因此
\[
3\delta-\frac{\delta^2}{V}-c
\ge\frac{4V-853-1/V}{25}>0,
\]
源项目的完整 HN 判据直接推出 $T_R^1(-3)=0$。

若 $r\ge w+3$，五次方程系数矩阵在每个素除子泛点满秩。源项目的局部多项式结构及极点消除方法于是对所有负权的相对核有效：凡消去四次以下方程的 conormal map，都来自四次坐标环境导子。

令 $\mathcal T_3$ 为三次生成元平移在四次方程上的值，便得到
\[
T_R^1(-3)\hookrightarrow
\frac{E_3^*\oplus\operatorname{Hom}_{\mathbb C}(E_4,R_1)}
{0\oplus\mathcal T_3}.
\]
在该分支 $\dim\mathcal T_3=\mu_3$，所以
\[
\dim T_R^1(-3)\le\dim E_3+r\dim E_4-\mu_3.
\]

这项切向检测本身不断言任意低次元组满足 syzygy，也不消去位于 $T_R^2(-6)$、$T_R^2(-9)$ 的障碍。详细证明及与此前有限基点结果的差别见 [low-weight-window.md](../work/low-weight-window.md)。本次进一步得到下面的完整障碍检验。

## 三次常数核内的积分判据

令 $S_j=\operatorname{Tor}_2^P(R,\mathbb C)_j$ 为最小一次 syzygy 空间。源全加权环的变量次数至多 $4$、方程次数至多 $8$、一次 syzygy 次数至多 $12$。新的 [cubic-obstruction-kernel.md](../work/cubic-obstruction-kernel.md) 证明
\[
\boxed{T_R^2(-9)\hookrightarrow S_9^*\oplus
\operatorname{Hom}_{\mathbb C}(S_{10},R_1).}
\]
因此权 $11$ 的二次值与权 $12$ 的三次值不携带独立的障碍数据。这不是只检测权 $9$ 常数，也不是把一个 Artin 商上的消失直接提升到全环。

证明在实际 $(1,1,2,2)$ 参数商中使用源 syzygy 恒等式：低权值消失时，权 $11$ 的值被 $Q_2$ 湮灭。源 radical localization 使一个固定全环二次截面在移动曲线上属于每个一般二次 pencil，因而消失。再对权 $12$ 的值使用 $Q_1$ 湮灭、移动 pencil 的乘积空间交为零，消去全环三次值。整个论证让同一个实际截面在不同参数选择下比较，保留固定曲线与非约化除子。

将三次方程常数映射记为 $c_3:T_R^1(-3)\to E_3^*$，取实际切向类 $\xi\in K:=\ker c_3$。固定 conormal 代表与多项式 lift $u_i$，其中 $u_i=0$ 对所有 $d_i:=\deg F_i\le3$ 成立。令参数 $\deg t=3$，待求的二阶修正属于
\[
C_6=\operatorname{Hom}(E_6,\mathbb C)
\oplus\operatorname{Hom}(E_7,R_1)
\oplus\operatorname{Hom}(E_8,R_2).
\]
实际 syzygy 求值矩阵定义
\[
\Delta_6:C_6\longrightarrow
\bigoplus_{j=6}^{12}\operatorname{Hom}(S_j,R_{j-6}),
\qquad v\longmapsto\left(\sum_i a_i v_i\right)_\sigma.
\]
由于 $T_R^1(-6)=0$ 且不存在次数 $-6$ 的环境导子，$\Delta_6$ 单射。故主障碍为零时，二阶修正在这个一次 gauge 中是唯一的，不能把它当作额外自由变量消去下一阶障碍。

具体地，对 $\sigma=\sum_i a_i[F_i]$ 选取
\[
\sum_i a_i u_i=\sum_i b_iF_i,
\qquad h_2(\sigma)=-\sum_i b_i u_i\pmod I.
\]
主障碍为零当且仅当 $h_2\in\operatorname{im}\Delta_6$，此时
\[
v=-\Delta_6^{-1}(h_2).
\]
再选取 $\sum_i a_i v_i-\sum_i b_i u_i=\sum_i c_iF_i$。完整三阶障碍为
\[
h_3(\sigma)=-\sum_i b_i v_i-\sum_i c_i u_i\pmod I.
\]
新的检测单射与次数约束将其消失精确化为
\[
\begin{aligned}
-\sum_{d_i=6}b_i v_i&=0&&\text{在 }S_9\text{ 上，值在 }\mathbb C,\\
-\sum_{d_i=6,7}b_i v_i-\sum_{d_i=4}c_i u_i&=0
&&\text{在 }S_{10}\text{ 上，值在 }R_1.
\end{aligned}
\]
不存在三阶方程修正，因为 $d_i-9<0$。强制的八次方程修正虽不单独出现在两式第一项中，仍可通过第二误差影响 $c_i$，没有被省略。

上述检验成功后，源 $T_R^2(-m)=0$（$m\ge12$）消去所有后续障碍；正次数分次使实际方程只能为
\[
P[t]/(F_i+t u_i+t^2v_i)_i.
\]
证明稿进一步由分次的 $t$-进分离性与无扭性证明这是一族 $\mathbb C[t]$-平坦代数。对非零 $\xi$，沿用源内禀延拓定理可得到其指定的 canonical Gorenstein Fano 延拓及 $27V\le V_4$。

固定线性代表与分解后，主障碍是 $K$ 上的二次式，两组剩余元组是三次式。若主障碍实际值张成空间的维数为 $p$，$q=\dim T_R^2(-9)$，则
\[
q\le\dim S_9+r\dim S_{10},\qquad
\dim K>p+q\ \Longrightarrow\ \text{存在非零可积三次类}.
\]
这是一项有明确矩阵输入的条件判据。当前没有取得所需的维数比较，也没有构造非零解；主障碍及非零切向的产生仍然开放。

## 扭曲迹对二阶修正的进一步限制

第三批 [cubic-trace-centered-correction.md](../work/cubic-trace-centered-correction.md) 对上述实际二阶平坦变形建立新的规范。这里 $r=\dim R_1$，令
\[
C_3=R_3/(R_1R_2),\quad \mu_3=\dim C_3,
\quad J=3r-V,\quad \tau=V-3r+9=9-J.
\]
实际源环的平方零商 $R/(R_1,R_2)=\mathbb C\oplus C_3\oplus W$ 给出固定满射
\[
\rho_6:E_6\twoheadrightarrow\operatorname{Sym}^2 C_3,
\]
即抽取 sextic 方程中的纯 primitive cubic 二次项。低权 $(1,1,2,2)$ 参数的消去不改变这个全环矩阵。

对主障碍为零的实际 $\xi\in K$，只取 $B=\mathbb C[t]/(t^3)$ 上的二阶平坦变形，再除以同一实际正则参数，得到有限自由 $B$-代数 $\mathcal Q_B$。参数权小于 $\deg t=3$，无需修正参数；分次滤过证明正则性及平坦性保留。

以 primitive cube root $\zeta$ 定义次数作用 $g$，其固定 $t$。扭曲迹
\[
\Lambda(a)=\operatorname{Tr}_B(g\circ m_a)
\]
由迹循环性湮灭所有非平凡特征变量生成的理想，包括总特征已经平凡的相应乘积。实际 Artin Hilbert 向量
\[
(1,r-2,V-1,2V-2r+4,V-1,r-2,1)
\]
给出 $\Lambda(1)=\tau$。写 $\Lambda(z_i)=t a_i$，其中 $a_i\in\mathbb C$ 是由分次确定的系数。当 $\tau\ne0$，每个 cubic lift 具有唯一的平移
\[
\widehat z_i=z_i-t a_i/\tau,
\qquad\Lambda(\widehat z_i)=0.
\]
这个一次规范依赖固定参数选择，但在切向坐标中仍是线性的。定义二次迹矩
\[
\Lambda(\widehat z_i\widehat z_j)=t^2\beta_\xi(z_i z_j).
\]
对实际 sextic 方程取迹，得到强制修正的全环公式
\[
\boxed{v_6=-\tau^{-1}\rho_6^*\beta_\xi.}
\]
因此 $v_6$ 在中心规范中只有 $\nu=\mu_3(\mu_3+1)/2$ 维可能值，而不是任意 $E_6^*$ 元素。该论证没有使用三阶提升或假设已积分。

真实 quartic/Francia 分支 $w>0$ 满足源预算 $2w\le10-J$，自动给出 $\tau\ge2w-1>0$。若 $\mu_3=0$ 且 $\tau\ne0$，则 $v_6=0$，权九 syzygy 上的标量三级障碍自动消失；权十线性元组仍需检验。一般 $\mu_3>0$ 时，没有从非零迹推出 $\beta_\xi=0$。

记 $q=\dim T_R^2(-9)$，并令
\[
q_0=\dim\ker\bigl[T_R^2(-9)\to S_9^*\bigr]
\le r\dim S_{10}.
\]
额外施加至多 $\nu$ 个二次条件 $\beta_\xi=0$，可使全部剩余三级障碍落在这个固定 $q_0$ 维核内。结合前一节的主障碍维数 $p$，得到改进的充分条件
\[
\boxed{
\dim K>p+\min\{q,\nu+q_0\}
\quad\Longrightarrow\quad\text{存在非零可积三次类}.
}
\]
新条件严格改善原计数恰在 $\nu<\operatorname{rank}[T_R^2(-9)\to S_9^*]$ 时。这里 $\beta=0$ 是一个更强的充分子簇，可能排除某些可积方向；它不等于完整积分条件。由于权九第一误差映射随 $\xi$ 变化，也没有把其全部三次方程直接误算成 $\nu$ 条。

尚未取得实际 $\dim K,p,q_0,\mu_3$ 的足够比较或非零解。所得推进是约束强制修正与缩减一项有效的充分检验，而非预先证明积分存在。

## 可移动三次中心：全部可积类的有限关联簇

第四批 [cubic-moving-center-incidence.md](../work/cubic-moving-center-incidence.md) 把上节的充分切片 $\beta_\xi=0$ 推进为全部可积三次类的有限描述。保留实际全环、$V\ge730$、$K=\ker c_3$、固定低权参数和 $\tau\ne0$；写 $\mu=\mu_3$、$\nu=\mu(\mu+1)/2$，并缩记 $\rho=\rho_6$。

中心规范的一阶代表 $u(\xi)$ 给出 sextic 纯三次映射
\[
L_\xi:E_6\to C_3,\qquad
L_\xi(F)=[u(F)]\bmod R_1R_2.
\]
引入可移动中心 $a\in C_3^*$，作实际坐标代换
\[
z_j=\widetilde z_j+t a(z_j),\qquad \deg t=3.
\]
它不改变切向类。平移后的 sextic 二阶常数恰为
\[
\boxed{
\Psi(\xi,a)=v_6(\xi)+a\circ L_\xi+\rho^*(a^2).
}
\]
施加 $\Psi=0$ 后，权九 syzygy 的标量三级障碍自动消失，剩余障碍仍落在固定的 $q_0$ 维核内。

定义真正需要计算的额外秩
\[
\kappa=
\operatorname{rank}\bigl[
\ker\rho\to K^*\otimes C_3,\quad
F\mapsto(\xi\mapsto L_\xi(F))
\bigr].
\]
在 $\ker\rho$ 上，中心迹公式已给出 $v_6=0$，所以新的方程仅为 $a(L_\xi(F))=0$，共 $\kappa$ 个独立双线性式；其余至多 $\nu$ 个二次式。于是存在由
\[
p+\nu+\kappa\ \text{个二次式与}\ q_0\ \text{个三次式}
\]
定义的齐次闭关联簇 $\mathscr Z\subset K\times C_3^*$，满足：

1. $\xi$ 可积，当且仅当存在 $a$ 使 $(\xi,a)\in\mathscr Z$。
2. $\mathscr Z\to K$ 是有限态射，每个几何纤维的概形长度至多 $\mu+1$。
3. $\xi=0$ 的纤维只有 $a=0$ 这个闭点，虽可带非约化结构。

充分性直接使用二阶平坦变形、坐标变换及此前的完整障碍截断。必要性则严格从“$\xi$ 已可积”开始：先证明其精确多项式族除以固定正则参数后在整个 $\mathbb C[t]$ 上有限自由，再取真正的 $t=1$ 纤维。次数 $\mu_3$ 作用的迹恒为 $\tau\ne0$；若有限 Artin 代数没有固定闭点，所有 local factors 都被三循环置换，迹应为零。因此存在固定点。该点的权一、二、四变量均为零，三次变量的值正好给出 $\Psi(\xi,a)=0$。这里没有对仍未积分的 $\mathbb C[t]/(t^3)$ 族假设一般纤维。

有限性也具体可见：$\rho$ 满射使每个辅助二次单项式 $a_i a_j$ 都可用一次项和常数表达，所以坐标环作为 $\mathbb C[K]$-模由 $1,a_1,\ldots,a_\mu$ 生成。维数比较因此给出
\[
\boxed{
\dim K>p+\nu+\kappa+q_0-\mu
\quad\Longrightarrow\quad
\text{存在非零可积三次类}.
}
\]
零切向上没有非零中心，故新增辅助变量不会制造伪解。

还可限制允许的平移空间 $A\subset C_3^*$。记相应双线性方程秩为 $\kappa_A$，取
\[
\Gamma=\max_{A\subset C_3^*}(\dim A-\kappa_A),\qquad
0\le\Gamma\le\mu.
\]
结合原来的 $p+q$ 判据，得到不会弱于上一批的新条件
\[
\boxed{
\dim K>p+\min\{q,\nu+q_0-\Gamma\}
\quad\Longrightarrow\quad
\text{存在非零可积三次类}.
}
\]
若实际矩阵满足 $\kappa=0$，则 $\Gamma=\mu$，二次预算由 $\mu(\mu+1)/2$ 降至 $\mu(\mu-1)/2$。这项矩阵条件尚未由 Hilbert 向量推出。

对单个主障碍为零的 $\xi$，令 $U_\xi=L_\xi(\ker\rho)\subset C_3$，则每个中心属于 $U_\xi^\perp$，纤维长度进一步至多 $1+\mu-\dim U_\xi$。因此若 $U_\xi=C_3$ 且 $\beta_\xi\ne0$，该 $\xi$ 不可积。这是可检查的逐类排除条件；没有声称已在某个实际源上实现它。

这一批仍未取得实际 $\dim K,p,q_0,\kappa$ 的足够比较，也未产生非零可积方向。新增结果是更完整的方程描述及有效计数增益，原始无条件 Hodge 上界并未随之解决。

## 第五批：三次迹根与奇异固定截面

[cubic-fixed-section-obstruction.md](../work/cubic-fixed-section-obstruction.md) 从同一实际中心规范出发，保留 $\tau\ne0$，令
\[
U_\xi=L_\xi(\ker\rho),\qquad s_\xi=\dim U_\xi,\qquad
H_\xi=\mathbb C[a_1,\ldots,a_\mu]/(\Psi(\xi,a)).
\]
先前的中心代数已经满足 $\operatorname{length}H_\xi\le1+\mu-s_\xi$。

新增的直接三阶障碍是
\[
\boxed{
\beta_\xi(L_\xi(F),z)=0
\quad(F\in\ker\rho,\ z\in C_3),\qquad
\operatorname{rank}\beta_\xi+s_\xi\le\mu.
}
\]
证明只需假设二阶族提升到 $\mathbb C[t]/(t^4)$。对 $F\in\ker\rho$，中心规范中 $v_6(F)=0$；将 sextic 关系 $F+t u(F)=0$ 乘一个 cubic，再取扭曲迹，得到 $t^3\beta_\xi(L_\xi(F),z)=0$。因 $t^3$ 在三阶基底上尚未消失，该三次系数必须为零。反之，非零即否定三阶提升。这个张量没有被宣称能检测全部三级障碍；在二阶截断 $\mathbb C[t]/(t^3)$ 上也不能得到这一条件。

对**已积分**的 $\xi$，真正的四维仿射纤维在权三循环作用下的固定概形恰为 $\operatorname{Spec}H_\xi$。固定参数商的每个固定局部因子给出一个整数迹 $c_a$，而中心迹矩满足
\[
\sum_a c_a=\tau,\qquad
\sum_a c_a a=0,\qquad
\beta_\xi=\sum_a c_a\,a\otimes a.
\]
这里允许奇异中心有负迹或零迹。由于整个 $H_\xi$ 由 $1,a_1,\ldots,a_\mu$ **线性张成**，对不同闭点的求值矩阵满行秩，故有精确计数
\[
\boxed{\#\{a:c_a\ne0\}=1+\operatorname{rank}\beta_\xi.}
\]
因此 $\beta_\xi\ne0$ 至少要求两个不同中心；单点支撑的非约化中心代数即使长度很大，也不能满足这个要求。

中心 Gorenstein 商的 socle degree 为六。将其完美配对沿实际有限自由参数族延拓，Gram 行列式加权度恰为零且中央值非零，因此在整个参数直线上不退化。该配对对三循环不变，使每个固定局部因子的两个非平凡特征空间等维，故 $c_a$ 为整数。

若某固定中心在实际四维仿射纤维上光滑，有限固定概形排除余切空间的平凡特征。对局部参数与固定正则参数分别作 Koszul 计算，得到
\[
c_a=\frac{9}{(1-\zeta)^h(1-\zeta^2)^{4-h}},
\qquad h\in\{0,1,2,3,4\}.
\]
五种值中唯一整数为 $1$，对应 $h=2$。所以每个光滑固定中心的局部迹恰为 $1$。若全部中心光滑，则中心概形约化，并有
\[
\boxed{
\tau=\operatorname{length}H_\xi
=1+\operatorname{rank}\beta_\xi\le1+\mu-s_\xi.
}
\]
于是 $\tau\ne1+\operatorname{rank}\beta_\xi$ 已迫使一个**局部迹非零的奇异固定中心**。

这给出有限的 Jacobian 排除证书。令 $N$ 为实际全环的变量数、$J_\xi(a)$ 为 $F_i+u_i+v_i$ 在固定中心处的 Jacobian，$D_\xi$ 为其 $(N-4)$ 阶子式理想。在主障碍为零且 $\tau\ne1+\operatorname{rank}\beta_\xi$ 时，若
\[
\boxed{1\in(\Psi(\xi,a))+D_\xi,}
\]
则 $\xi$ 不可能积分：假定积分后每个中心局部维数为四，所需奇异固定中心必须使这些子式全为零，与单位理想矛盾。候选方程可在积分前计算，但其平坦性、局部维数和 $t=1$ 的几何解释仅在反证的积分假设下使用。

这些判据保留同一实际全环，并把部分剩余问题转为可计算的三次张量、有限中心代数及秩降条件。仍未算出某个实际源的非零可积方向或满足充分维数条件的数据；奇异固定截面也没有仅因 extension 为 canonical 或 Gorenstein 就被排除。原先 $27V\le V_4$ 的体积结论仍以获得非零可积分方向为前提。

## 第六批：矩代数、有限整数谱与更小的积分计数

### 三阶矩对称与四阶矩结合

沿用实际中心规范；本节逐点检验均取主障碍为零的 $\xi\in K$ 且 $\tau\ne0$。记 $C=R_3/(R_1R_2)$、$\mu=\dim C$，固定 $\rho:E_6\to\operatorname{Sym}^2C$ 的线性截面 $j$，令
\[
T_\xi(x,y)=L_\xi(j(xy)),\qquad U_\xi=L_\xi(\ker\rho).
\]
[矩代数稿](../work/cubic-moment-algebra-quotient.md) 将上一批必要条件 $\beta_\xi(U_\xi,C)=0$ 扩充为新的三次条件
\[
\boxed{\beta_\xi(T_\xi(x,y),z)=\beta_\xi(x,T_\xi(y,z)).}
\]
它来自真实三阶平坦提升中 sextic 关系乘 cubic 后的扭曲迹，等价于第三矩完全对称。于是 $N_\xi=\operatorname{rad}\beta_\xi$ 对 $T_\xi$ 封闭，可定义商空间 $\overline C=C/N_\xi$ 上的乘法
\[
\mathscr A_\xi=\mathbb C\mathbf1\oplus\overline C,\qquad
x*y=\tau^{-1}\overline\beta_\xi(x,y)\mathbf1-\overline T_\xi(x,y).
\]
令 $\lambda(\mathbf1)=\tau$、$\lambda(\overline C)=0$。其乘法配对为 $\operatorname{diag}(\tau,\overline\beta_\xi)$，已经非退化；结合性还需要
\[
\begin{aligned}
\mathcal W_\xi(x,y,z,w)={}&
\tau\bigl[\beta_\xi(T_\xi(x,y),T_\xi(z,w))-
\beta_\xi(T_\xi(y,z),T_\xi(x,w))\bigr]\\
&+\beta_\xi(x,y)\beta_\xi(z,w)-
\beta_\xi(y,z)\beta_\xi(x,w)=0.
\end{aligned}
\]
结合子的标量部分由第三矩对称消失；向量部分与 $w$ 的配对正是 $\mathcal W_\xi/\tau$。所以旧条件、第三矩对称及 $\mathcal W_\xi=0$ 足以构造有限中心代数 $H_\xi$ 的一个非零商，维数为 $1+\operatorname{rank}\beta_\xi$。这保证 center 存在并消去标量三级障碍，**原始 $q_0$ 个残余三次障碍仍需消失**。秩至多一时结合性自动成立。

此处的候选 Frobenius 商允许非约化。仅在 $\xi$ 真正积分后，实际局部迹及满行秩的中心求值矩阵才进一步证明
\[
\mathscr A_\xi\simeq
\mathbb C^{\{a:c_a\ne0\}}.
\]
所以半单性是额外的积分必要条件，并非从配对非退化直接推出。

### 低秩矩的整数谱排除证书

取 $\overline\beta$ 的一组基与逆矩阵 $(\beta^{ij})$，定义 Frobenius Euler 元
\[
\mathfrak e_\xi=
\frac{k+1}{\tau}\mathbf1-
\sum_{i,j}\beta^{ij}\overline T_\xi(e_i,e_j),
\qquad k=\operatorname{rank}\beta_\xi.
\]
它满足 $\lambda(\mathfrak e_\xi b)=\operatorname{Tr}(m_b)$。真正积分后，其在非零迹中心 $a$ 上的值必须为 $1/c_a$。源 Artin 商的实际字符重数给出
\[
n_0=2V-2\dim R_1+6,\qquad
n_1=n_2=V+\dim R_1-3,
\]
因而 $-n_1\le c_a\le n_0$ 且 $c_a\ne0$。得到有限的矩阵检验
\[
\boxed{\prod_{\substack{-n_1\le j\le n_0\\j\in\mathbb Z,\ j\ne0}}
(I-j\,m_{\mathfrak e_\xi})=0.}
\]
在固定秩坐标片中，这些矩阵由实际 $L_\xi,\beta_\xi$ 计算，分母可用非零 Gram 子式清除。该检验失败即可否定积分，通过它仍不代替全部残余三级条件。

秩一时，写 $\overline\beta(e,e)=b\ne0$、$\overline T(e,e)=\alpha e$，则
\[
\mathscr A_\xi=\mathbb C[e]/(e^2+\alpha e-b/\tau).
\]
积分必要求
\[
\alpha^2+4b/\tau\ne0,\qquad
c_\pm=\frac{\tau}{2}
\left(1\pm\frac{\alpha}{\sqrt{\alpha^2+4b/\tau}}\right)
\in\mathbb Z\setminus\{0\}.
\]
特别是满足旧迹根条件且 $T(C,C)\subset\operatorname{rad}\beta$、$\operatorname{rank}\beta=1$、$\tau$ 为奇数时，不可积分。这个排除式无需假定中心光滑或 lci。更一般地，若 $d_0=c_+-c_-$，则
\[
\frac{\tau\alpha^2}{b}=
\frac{4d_0^2}{\tau^2-d_0^2},\qquad
d_0\equiv\tau\pmod2,\quad |d_0|\le n_0+n_1,\quad d_0\ne\pm\tau,
\]
故左侧只能属于一个由实际字符重数决定的有限有理集合。这里仍要求秩一候选满足旧迹根条件及第三矩对称；它们已通过 center 存在检验，因此整数谱失败说明残余三级障碍必非零。

### 真正消除 sextic 方程的固定商

设固定线性空间 $M\subset K$ 和固定 $N\subset C$ 对全部 $\xi\in M$ 满足
\[
L_\xi(\ker\rho)\subset N,\qquad
T_\xi(N,C)\subset N,\qquad
\beta_\xi(N,C)=0.
\]
第三式是在 $M$ 上核对实际二阶矩的固定二次延拓，不能任意替换主障碍为零处的矩。令 $d=\dim(C/N)$，在辅助中心 $a\in N^\perp$ 上，所有 $\ker\rho$ 方程以及所有含 $N$ 的二次 sextic 方程恒为零，真正只剩 $d(d+1)/2$ 条。纤维仍有限且长度至多 $d+1$，零切向上没有非零中心。

若 $p_M$ 为主障碍二次式在 $M$ 上的张成维数，加入原始 $q_0$ 个残余三次条件后，
\[
\boxed{\dim M>p_M+q_0+\frac{d(d-1)}2
\quad\Longrightarrow\quad M\text{ 内有非零可积分方向}.}
\]
这既减少辅助变量，也消除了相应的方程；与只限制中心空间而不减去任何 sextic rows 的旧计数不同。点态 $\operatorname{rank}\beta_\xi\le d$ 并不自动提供同一个固定 $N$。目前尚未在源实际全环中找到满足这些矩阵条件及维数不等式的非零族。

## 第六批：从光滑中心障碍推进到非 lci 中心

[lci 固定中心稿](../work/cubic-lci-fixed-center-bound.md) 保留同一真实积分族及 $\tau\ne0$。在固定中心 $a$ 处记局部中心长度为 $\ell_a$，实际参数 Artin 商的局部整数迹为 $c_a$。新结论是
\[
\boxed{X_\xi\text{ 在 }a\text{ 为 lci}
\quad\Longrightarrow\quad c_a\in\{0,+\ell_a,-\ell_a\}.}
\]
证明在完备等变局部表示中把变量和正则方程按 $1,\zeta,\zeta^2$ 分解，再对同一组 Tor 作两次 Koszul 字符计算。令不变变量数为 $v_0$、不变方程数为 $e_0$，固定中心有限迫使 $e_0\ge v_0$。若严格大于，限制到不变变量后的 Koszul Euler 特征为零；若相等，它等于 $\ell_a$。其余非平凡特征因子的模长相消，结合实际 $c_a\in\mathbb Z$，得到上述三种可能。论证只对有限长度的 Koszul 同调取迹。

因此若所有非零迹中心都是 lci，
\[
|\tau|\le\sum_{c_a\ne0}\ell_a
\le\operatorname{length}H_\xi\le1+\mu-s_\xi.
\]
反之，
\[
\boxed{|\tau|>\operatorname{length}H_\xi}
\]
迫使一个非零迹、非 lci 中心。实际参数 Artin 商有完美配对，故为 Gorenstein；沿四个正则参数上升，实际四维局部环也为 Gorenstein。余维至多二的 Gorenstein 局部环为完全交，因此这个被迫出现的中心还必须满足
\[
\boxed{\dim T_aX_\xi\ge7.}
\]
这些基本代数输入已核对 Stacks 的 Cohen–Macaulay 参数判据、Gorenstein 正则元上升、Auslander–Buchsbaum 公式及 Watanabe 原文的余维二说明；稿内也给出了相应最小自由分解论证。

令 $N_{\rm var}$ 为真实全环的变量数，$J_\xi(a)$ 为候选方程在中心处的 Jacobian。当 $N_{\rm var}\ge7$ 时，取其 $(N_{\rm var}-6)$ 阶子式理想 $D^{(6)}_\xi$。在主障碍为零及上述迹长度不等式下，
\[
\boxed{1\in(\Psi(\xi,a))+D^{(6)}_\xi
\quad\Longrightarrow\quad \xi\text{ 不可积分}.}
\]
若 $N_{\rm var}\le6$，迹长度不等式本身已排除积分，无需定义负阶子式。这里仍只在反证的积分假设下赋予候选 $t=1$ 方程真实四维平坦纤维的含义。

若 $H_\xi$ 约化，所有非零迹中心为 lci 还要求
\[
|\tau|\le1+\operatorname{rank}\beta_\xi,\qquad
\tau\equiv1+\operatorname{rank}\beta_\xi\pmod2.
\]
这给出另一组触发上述秩降检验的条件。没有断言迹长度或奇偶性违反必在每个实际源发生，也没有用 canonical/Gorenstein 性排除一般非 lci 固定中心。


## 第七批：实际三次生成元数与固定中心的有限模块

[数值与模块稿](../work/cubic-numerical-fixed-center-budget.md) 保留实际非纤维化最小选择子全环，记 $V=H^3\ge730$、$r=\dim R_1$、$J=3r-V$、$\tau=9-J\ne0$，$\mu=\dim R_3/(R_1R_2)$、$w=\dim R_4/(R_1R_3+R_2R_2)$。参数 Artin 商的 Hilbert 向量并不单独决定 $\mu$；还缺少实际乘法秩
\[
m_3=\operatorname{rank}(Q_1\otimes Q_2\to Q_3),\qquad
\boxed{\mu=2V-2r+4-m_3.}
\]

### 保留完整固定部分及所有基点的上界

在已解决奇点的 canonical 曲面上写
\[
|K_\Sigma|=|M|+Z,\quad a=K_\Sigma Z,\quad b=MZ,\quad
k_Z=h^1(Z,\mathcal O_Z).
\]
设消除全部孤立移动基点所需的 successive multiplicities 为 $m_i$，并记
\[
q_{\rm pt}=\sum_i m_i^2,\qquad p_{\rm pt}=\sum_i m_i,\qquad
\beta_{\rm mov}=V-d=a+b+q_{\rm pt}.
\]
这里 $\beta_{\rm mov}$ 是 canonical 移动缺陷，与三次迹二次型 $\beta_\xi$ 不同。设
\[
\Gamma_Z=2k_Z+
\frac{3(\beta_{\rm mov}-a)-p_{\rm pt}}2.
\]
由于 $b$ 偶且 $q_{\rm pt}\equiv p_{\rm pt}\pmod2$，这是非负整数。

新结果为
\[
\boxed{
3w\le\mu\le
\min\{V-r+2+k_Z,\ r-4+\Gamma_Z\}.
}
\]
下界继承源 weighted Francia 定理；两个上界由实际 canonical 移动曲线上的乘法证明。源输入沿用其待独立复核状态。

关键是不能把实际限制像换成完整截面空间。在约化两个一次参数之后，canonical 曲线 $D=C_0+Z$ 上的环限制到一般整的移动分量 $C_0$，一次与二次像分别有维数
\[
\dim P_C=r-2,\qquad \dim W_C=V+1-k_Z.
\]
一次限制单射；二次限制的核是 $H^0(Z,\omega_Z)$。整曲线上按一个光滑点的不同消失阶选基，得到
\[
\dim(P_CW_C)\ge\dim P_C+\dim W_C-1.
\]
再扣除两枚二次参数造成的实际分母，维数至多 $2(r-2)$，即得第一个上界。

更强估计在消除全部基点后的曲面 $\Sigma'$ 上进行。设 $T=\pi^*K_\Sigma$、$M'$ 为 free moving class、$B=T-M'$、$E=K_{\Sigma'}-T$。每次被 blowup 的真实基点都有 $m_i\ge1$，故 $B-E\ge0$。一般 $C'\in|M'|$ 光滑且整，$L=M'|_{C'}$ 满足
\[
h^0(C',L)=r-2,\qquad P_C=s_BH^0(C',L).
\]
取其中无共同零点的二元 pencil。对不完全的 $W_C$，其乘法核仅需嵌入 $H^0(C',(2T-M')|_{C'})$；不需要 $W_C$ 完备。再次扣除同一二次参数分母，得到
\[
\mu\le h^0\bigl(C',(2T-M')|_{C'}\bigr)+2k_Z-2.
\]
由 $B-E\ge0$，这个线丛的 Serre 对偶嵌入 $L$。结合
\[
g(C')=1+V-\frac{a+\beta_{\rm mov}-p_{\rm pt}}2,\qquad
\deg(2T-M')|_{C'}=V+\beta_{\rm mov}-2a
\]
与 Riemann–Roch，得到第二个上界。$\mu$ 是内禀生成元数，因此这部分计算可选一般 canonical 参数；不需要断言扭曲迹在任意换参数下不变。

源固定周期界 $k_Z\le a\le3\beta_{\rm mov}/5$ 还给出较易使用的
\[
\boxed{\mu\le r-4+\left\lfloor\frac{9\beta_{\rm mov}}5\right\rfloor.}
\]
$\beta_{\rm mov}=0$ 时为 $\mu\le r-4$，但该情形 $w=0$，没有把它误当作真正的 quartic 分支。

### 哪些数值条件真正触发非 lci 中心

仍记 $s_\xi=\dim L_\xi(\ker\rho)$。将两个新上界代入
$\tau>1+\mu-s_\xi$，得到任一足够条件：
\[
\boxed{s_\xi>2r-6+k_Z}
\qquad\text{或}\qquad
\boxed{V-4r+12+s_\xi>\Gamma_Z.}
\]
若实际方向积分，任一条件都迫使出现非零迹、非 lci、切空间维数至少七的固定中心。它们并不证明这种中心不存在。

实际乘法秩的等价条件为
\[
\boxed{\tau>1+\mu-s_\xi
\iff m_3+s_\xi>V+r-4.}
\]
在真正 quartic 分支写 $\delta=10-J-2w\ge0$、$\epsilon=\mu-3w\ge0$，同一条件等价于
\[
\delta+s_\xi>w+\epsilon+2.
\]
这精确解释了为何只有 $\mu\ge3w$、$\tau\ge2w-1$ 并不够。源预算允许的唯一负迹是 $J=10,w=0,\tau=-1$；$J=8$ 时 $\tau=1$。这两种情况的非空中心代数均不能只靠严格迹长度比较排除；严格超长方法要到 $J\le7$ 才可能触发。

另若 $k_\xi=\operatorname{rank}\beta_\xi$ 且 $k_\xi+s_\xi=\mu$，实际积分后的 $k_\xi+1$ 个非零迹点已用尽中心总长度。于是中心代数必约化且每个点均为非零迹点；所有中心为 lci 还必须满足
\[
|\tau|\le k_\xi+1,\qquad \tau\equiv k_\xi+1\pmod2.
\]
这是可由矩数据直接验证的另一条触发方式。

### septic 模块与完整 Jacobian

权一、二、三、四变量记为 $x,y,z,w$。对 primary-zero 候选 $\xi$，使用实际一次修正及唯一二次修正，令候选代数为
\[
A_\xi^{\rm cand}=P/(F_i+u_i+v_i).
\]
在尚未假定积分时，它只是有限检验用的候选方程。源纯系数映射给出
$E_7\simeq C\otimes W$、$E_8\simeq\operatorname{Sym}^2W$。消去全部 $x,y$ 后，sextics 恰为中心方程，septics 为
\[
z_iw_j+\sum_\ell m^{(i)}_{j\ell}w_\ell,
\]
octics 恰为全部 $w_jw_\ell$。因此有精确分裂
\[
\boxed{
A_\xi^{\rm cand}/(x,y)=H_\xi\ltimes\mathcal M_\xi,\qquad
\mathcal M_\xi^2=0,\quad \dim\mathcal M_\xi\le w.
}
\]

在四次生成元空间上定义 $T_i(e_j)=-\sum_\ell m^{(i)}_{j\ell}e_\ell$，其列矩阵为 $-M_i^{\mathsf T}$。初始 $T_i$ 未必交换。先取所有 $[T_i,T_j]$ 与中心方程 $q_\alpha(T)$ 的像，再反复加入其所有 $T_i$ 像，得到最小共同稳定空间 $N$；则
\[
\mathcal M_\xi\simeq W/N.
\]
只有在这个实际商上，所有 $T_i$ 才交换且满足中心方程。这是至多 $w$ 维的精确线性代数过程。

对中心 $a$，septic 的四次列块为 $B_7(a)$，
\[
q_a:=w-\operatorname{rank}B_7(a)
=\dim(\mathcal M_\xi\otimes_{H_\xi}\mathbb C_a).
\]
按有限局部模块分解，有
\[
\boxed{\sum_aq_a\le\dim\mathcal M_\xi\le w.}
\]
所以至多 $w$ 个不同中心保留这种四次相对切向方向。$q_a$ 不是整个特征 $\zeta$ 的切空间维数。

完整 Jacobian 的三个特征块为
\[
J_0=D_a\Psi,\qquad
J_1=
\begin{pmatrix}A_4&0\\A_7&B_7\end{pmatrix},
\qquad
J_2=\begin{pmatrix}B_5\\B_8\end{pmatrix}.
\]
令 $\pi_a$ 是到 $\operatorname{coker}B_7(a)$ 的商映射，
$D_1=(A_4,\pi_aA_7)$。精确公式是
\[
\boxed{
\operatorname{edim}_a A_\xi^{\rm cand}
=(\mu-\operatorname{rank}J_0)
+(r-\operatorname{rank}D_1)
+q_a
+(\dim U_2-\operatorname{rank}J_2).
}
\]
这保留权一与权四变量的全部耦合。即使 $q_a=0$，仍须保留 $\pi_aA_7$ 的限制。并且对每个非零实际类 $\xi$ 和每个 $a$，完整四次检测引理给出 $A_4(a)\ne0$；这只保证秩至少一，没有把它扩大成足够的全秩结论。

因此，一旦数值条件迫使非 lci 中心，而上述精确切空间维数在全部中心都至多六，就得到不可积分证书。现在已经把检验缩减为明确的生成元数据、有限模块及小矩阵；尚未给出真实非零候选满足这一证书。一般非 lci 固定中心、实际余下 Jacobian 秩以及无条件选择子体积界仍未解决。


## 第八批：嵌入余维三的非 lci 固定中心

[余维三局部迹稿](../work/cubic-codimension-three-fixed-index.md) 继续使用实际完整最小选择子环，保留 $\xi\in\ker c_3$ 及 $\tau=V-3r+9\ne0$ 的假设。对已经积分的这类 primary-zero 三次方向，固定中心的完成局部环 $A$ 为四维 Gorenstein 环，实际四参数商 $Q_a$ 有完美不变配对，参数字符为 $(\zeta,\zeta,\zeta^2,\zeta^2)$。局部迹 $c_a=\operatorname{Tr}(g\mid Q_a)$ 为整数，且 $\sum_a c_a=\tau$。这些局部性质只在假定已经积分后使用；候选方程仍只接受必要性检验。

### 非约化固定中心也满足长度界

设局部嵌入维数恰为七，取最小等变表示

\[
A=P/I,\qquad I\subset\mathfrak m_P^2,\qquad
P=\mathbb C[[z_1,\ldots,z_{v_0},x_1,\ldots,x_{v_1},y_1,\ldots,y_{v_2}]],
\]

其中三类变量的字符分别为 $1,\zeta,\zeta^2$，总数为七。固定局部代数为 $H_a=A/(x,y)$；$v_0$ 就是它的切空间维数，$v_0=0$ 等价于 $H_a=\mathbb C$。

本批将前批 lci 长度界加强为

\[
\boxed{\dim T_aX_\xi=7,\quad H_a\text{ 非约化}
\quad\Longrightarrow\quad |c_a|\le\ell_a:=\operatorname{length}H_a.}
\]

证明不是假设该 Gorenstein 环为完全交。其最小自由分解长度为三；实际参数商的 socle 字符强制末项字符为 $\chi^\delta$，其中 $\delta\equiv v_1+2v_2\pmod3$。普通 Gorenstein 对偶经等变比较给出分解对偶。再令 $S=\mathbb C[[z]]$，$T_i=\operatorname{Tor}_i^P(A,S)$，这些 Tor 群均有限长，且

\[
T_i\simeq\operatorname{Ext}_S^{v_0}(T_{3-v_0-i},S)\otimes\chi^\delta,
\]

\[
c_a(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}
=9\sum_i(-1)^i\operatorname{Tr}(g\mid T_i).
\]

四维参数数目强制 $0\le v_0\le3$。当 $v_0>0$，上述有限对偶及普通 Euler 长度恒等式直接给出长度界；$v_0=3$ 时恰有 $c_a=\ell_a$，$v_0=2$ 时只有 $0,\pm\ell_a$。推导不在无限维幂级数自由模上取迹。

因此 $|\tau|>\operatorname{length}H_\xi$ 所迫使的非 lci 中心已经更具体：某个非零迹中心必须嵌入维数至少八，或者嵌入维数恰为七而固定局部代数约化。

### 约化中心的关系字符与 Pfaffian 阶数

对剩余约化情形，设 $n_j$ 为最小局部关系空间 $I/\mathfrak m_PI$ 的字符 $\zeta^j$ 维数，$n=\sum_jn_j$，$\chi_1=n_0+n_1\zeta+n_2\zeta^2$。则

\[
\boxed{
c_a=
\frac{9(1-\chi_1+\zeta^\delta\overline{\chi_1}-\zeta^\delta)}
{(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}},
\qquad |c_a|\le\left\lfloor\frac{n+1}{3}\right\rfloor.
}
\]

原始 Buchsbaum–Eisenbud 定理给出 $n=2m+1$ 为奇数，理想由一个矩阵元落在最大理想中的奇数阶交替矩阵的 submaximal Pfaffians 最小生成。因此

\[
I\subset\mathfrak m_P^m,
\qquad
\boxed{|c_a|\ge3\ \Longrightarrow\ n\ge9,\ I\subset\mathfrak m_P^4.}
\]

若实际最小局部理想中存在二次或三次初始关系，就有 $|c_a|\le2$。若存在非零二次初始关系，则 $n\le5$；要达到 $|c_a|=2$，必须 $\delta\ne0$ 且全部五条最小关系均有同一非平凡字符 $\zeta^\delta$。因此，非零不变二次初始关系进一步强制

\[
\boxed{|c_a|\le1=\ell_a.}
\]

这里始终区分普通局部阶数与原始 weighted degree。权至多八的方程经消去带线性项的变量后，并不自动产生所需普通低阶关系。本批使用原始 Pfaffian 定理，等变字符由本地证明导出，没有引用未经核实的等变 Pfaffian 版本。

### 实际二次、三次方程给出的必要证书

$\xi\in\ker c_3$ 的 primary-zero 方向保持权二、权三方程不变：$F_2(x)$ 及 $F_3^{xxx}(x)+F_3^{xy}(x,y)$。它们在固定中心的一阶 jet 为零，所以在完整 Jacobian 的核 $V_a=\ker J_\xi(a)$ 上限制后，得到真正最小局部二次初始关系

\[
\mathcal Q_{a,2}=\operatorname{span}\{F_2|_{V_a}\},\qquad
\mathcal Q_{a,0}=\operatorname{span}\{F_3^{xy}|_{V_a}\}.
\]

两空间字符分别为 $\zeta^2$ 和 $1$，设维数为 $\lambda_{a,2},\lambda_{a,0}$。消去线性关系时，因这些行的一阶 jet 原本为零，二次限制不会被变量替换的二阶修正改变。嵌入维数七的任何积分候选必须满足

\[
\lambda_{a,0}+\lambda_{a,2}\le5.
\]

约化固定中心若 $\lambda_{a,0}>0$，就恢复长度界；若 $\lambda_{a,2}>0$ 且 $\delta\ne2$，同样恢复。实际计算必须保留完整 $x$–$w$ Jacobian 耦合。在 septic 模块之外，先前的 Schur 商只把 $w$ 表为 $x$ 的线性函数，不能任意把 $w$ 独立设零。精确关系字符则由实际候选理想模其最大理想倍数，再取一阶 jet 映射的核得到，不能直接数原始 weighted 方程行数。

设所有中心的嵌入维数至多七，$\mathcal E$ 为嵌入维数七且 $H_a=\mathbb C$ 的全部中心，按上述关系字符公式算得 $\widehat c_a$。积分的一个保留符号的必要条件是

\[
\boxed{
\left|\tau-\sum_{a\in\mathcal E}\widehat c_a\right|
\le\operatorname{length}H_\xi-\#\mathcal E.
}
\]

此式不要求先找到低阶关系。若进一步每个这些约化中心都有二次或三次初始关系，令 $b_\xi$ 为尚未由更强检验降到 $|c_a|\le1$ 的中心数，$k_\xi=\operatorname{rank}\beta_\xi$，则

\[
|\tau|\le\ell_\xi+\min\{b_\xi,k_\xi+1\}\le2\ell_\xi,
\qquad \ell_\xi=\operatorname{length}H_\xi.
\]

从而更强的迹超额

\[
|\tau|>\ell_\xi+k_\xi+1
\]

迫使某个非零迹中心嵌入维数至少八，或具有约化固定局部代数、嵌入维数七且最小局部理想包含于 $\mathfrak m^4$。可直接使用的充分数值条件为 $|\tau|>\mu-s_\xi+k_\xi+2$。这些都是实际积分必须通过的有限局部条件；本批没有证明所需二次限制处处非零，也没有产生非零可积方向。

## 第九批：真正控制局部迹的是非不变切向超额

[非不变切向与有限 Tor 稿](../work/cubic-excess-koszul-fixed-index.md) 保留实际完整选择子环、$\xi\in\ker c_3$、主障碍为零及 $\tau\ne0$。在假设已经积分后，固定中心完成局部环 $A$ 为四维 Gorenstein 环，实际四参数商仍有完美不变配对。候选方程与实际积分族继续严格区分。

设最小局部表示有 $t$ 个不变变量、$v_1$ 个字符 $\zeta$ 变量及 $v_2$ 个字符 $\zeta^2$ 变量，总嵌入维数为 $e=t+v_1+v_2$，余维为 $c=e-4$。本批发现控制有限 Tor 论证的量是

\[
N=v_1+v_2,\qquad d=c-t=N-4,
\]

而非总嵌入维数。实际固定代数有限长强制 $N\ge4$。令 $S$ 为不变变量的幂级数环，$T_i=\operatorname{Tor}_i^P(A,S)$，$\ell=\operatorname{length}H_a$，则

\[
T_i\simeq\operatorname{Ext}_S^t(T_{d-i},S)\otimes\chi^\delta,
\qquad T_i=0\ (i>d),\qquad \delta\equiv v_1+2v_2\pmod3,
\]

\[
\iota_a(1-\zeta)^{v_1}(1-\zeta^2)^{v_2}
=9\sum_{i=0}^d(-1)^i\operatorname{Tr}(g\mid T_i).
\]

所有取迹对象都是有限同调；没有在无限维幂级数自由模上取迹。对 $d>0$，普通 Euler 长度和为零。把三种字符的交错重数记为 $E_j$，对偶再给 $E_j=(-1)^dE_{\delta-j}$；这把三元组缩成一个整数系数，并产生分母为 $3^{\lfloor(d-1)/2\rfloor}$ 的精确局部迹公式和整除条件。

### 长度界不再受总嵌入维数限制

前批余维三中对前三种 Tor 长度的证明可在任意余维使用。因此

\[
\boxed{N\le6\quad\Longrightarrow\quad |\iota_a|\le\ell.}
\]

特别地，嵌入维数八而不变切空间维数至少二的中心已经全部回到长度界；更高总维数也可能如此。实际 Jacobian 的非不变部分给出

\[
N_a=u_a+q_a+v_a,
\]

其中 $q_a$ 是 septic 模块纤维维数，$u_a$ 保留 $x$–$w$ 耦合后的核，$v_a$ 是另一非平凡字符块的核。于是

\[
\boxed{
|\tau|>\operatorname{length}H_\xi
\ \Longrightarrow\ 
N_a\ge7\text{ 在某个非零迹中心成立}.
}
\]

额外的不变切向维数不能单独解释超额。这给出了比总 Jacobian corank 至少七更集中的必要条件。

### 后两个分支的精确中间同调修正

令 $h_1=\operatorname{length}T_1$。对 $N=7$，有限 Tor 的外侧项长度为 $\ell$，中间两项互为扭对偶；对 $N=8$，还保留一个自对偶的中间 $T_2$。直接字符计算给出

\[
\boxed{
\begin{aligned}
N=7&:\quad |\iota_a|\le\left\lfloor\frac{\ell+h_1}{3}\right\rfloor,\\
N=8&:\quad |\iota_a|\le\left\lfloor\frac{h_1}{3}\right\rfloor.
\end{aligned}}
\]

因此局部超出长度界时，分别必须有 $h_1\ge2\ell+3$ 或 $h_1\ge3\ell+3$。稿中还保留三种字符的精确带符号公式，强于只用长度上界。这里没有借用不存在的高余维 Pfaffian 结构或 Gorenstein Betti 数统一界。

在首个新增非约化分支 $e=8,t=1,N=7$，写 $S=\mathbb C[[z]]$、$H_a=S/(z^\ell)$、$J$ 为所有非不变变量生成的理想。实际关系模满足

\[
0\to T_1\to\mathcal N:=I/JI\to(z^\ell)\to0,
\qquad \mathcal N\simeq S\oplus T_1,
\qquad z^\ell T_1=0.
\]

因此只需有限截断

\[
\overline{\mathcal N}
=\mathcal N/z^{\ell+1}\mathcal N
\]

即可精确算出 $T_1$ 字符：不变部分维数减去 $\ell+1$，其余两部分维数保持原值。这个模恒等式在候选阶段也成立；只有把所得字符代入局部迹公式时才使用积分假设。计算必须采用实际候选理想的真实 syzygies，并先完成必要的等变局部消元。

若 $n_j$ 为最小局部关系的字符数，则 $T_1$ 的字符 $j$ 最小生成元数为 $q_j=n_j-\mathbf1_{j=0}$。DVR 分解使相应长度介于 $q_j$ 与 $\ell q_j$ 之间，形成有限的带符号整数区间。在积分假设下，限制后的最小自由复形还强制第二自由项的字符数为 $q_j+q_{\delta-j}$；未改变的实际低次方程给 $\lambda_{a,0}\le n_0-1,\ \lambda_{a,2}\le n_2$。这些是额外必要数据，没有被误读成长度必然足够小。

若每个中心 $N_a\le8$，令 $\mathcal D$ 收集 $N_a=7,8$ 的中心，按精确 Tor 字符公式算得 $\widehat\iota_a$，则积分必须满足

\[
\boxed{
\left|\tau-\sum_{a\in\mathcal D}\widehat\iota_a\right|
\le\operatorname{length}H_\xi-\sum_{a\in\mathcal D}\ell_a.
}
\]

当所有总嵌入维数至多八时，只剩三种需要单独输入的类型：

| $(e,t)$ | 必要局部迹的有限数据 |
| --- | --- |
| $(7,0)$ | 最小关系字符，沿用 PF7 |
| $(8,1)$ | 上述固定轴关系模截断 |
| $(8,0)$ | 最小方程及其第一 syzygy 的字符 |

其余中心自动满足长度界。更高非不变维数仍有精确有限 Tor 恒等式，但中间同调尚未受控；本批也未证明上述有限必要证书对全部实际候选均失败。

## 第十批：从真实方程的低阶项到有限迹检验

新增 [低阶方程与 Tor 长度障碍](../work/cubic-low-jet-tor-obstruction.md) 接续 EK 的必要条件，仍保留 $\xi\in\ker c_3$、$\operatorname{ob}_2(\xi)=0$、$\tau\ne0$ 及完整最小选择子环。候选方程可以先计算；只有真正积分后，才把计算结果解释为 Gorenstein 局部环的整数迹。

### 完整二次关系由 Jacobian 行核和 Hessian 决定

取实际候选元组的全部方程行，按 $\mu_3$ 字符分成三组。令 $M_j$ 为第 $j$ 组行数，$R_j$ 为其完整 Jacobian 的秩，$\mathcal T_a$ 为整个 Jacobian 的核，$V_a=\mathcal T_a^*$。对首阶部分相消的常数行组合 $\lambda$，定义

\[
\mathcal H_a(\lambda)
=\frac12\sum_\alpha\lambda_\alpha
d^2\mathcal F_{\xi,\alpha}(a)|_{\mathcal T_a\times\mathcal T_a}.
\]

新稿证明最小局部表示中的全部二次初始关系恰为

\[
\boxed{\mathcal Q=\operatorname{im}\mathcal H_a.}
\]

先消去线性独立的方程行，再将余下首阶为零的行限制到完整切空间，便得到这个等式。消元的二阶修正不会通过已为零的首阶项引入新二次关系。这里必须使用完整 Jacobian，包括权一与权四变量的耦合，也必须保留高权方程的线性组合。

### 长度二的固定中心只需二阶方程数据

考虑嵌入维数八、固定切向维数一的分支：

\[
P=\mathbb C[[z,x_1,\ldots,x_{v_1},y_1,\ldots,y_{v_2}]],
\quad v_1+v_2=7,\quad J=(x,y),\quad
H_a=P/(I+J)=\mathbb C[[z]]/(z^\ell).
\]

$z$ 不变，$x,y$ 的字符分别为 $\zeta,\zeta^2$。由最小性 $\ell\ge2$。且

\[
\ell=2\quad\Longleftrightarrow\quad
\mathcal Q_0\longrightarrow\mathbb Cz^2\text{ 非零}.
\]

在这个长度二分支，令

\[
W_0=\ker(\mathcal Q_0\to\mathbb Cz^2),\qquad
W_j=\mathcal Q_j\ (j=1,2),\qquad u_j=\dim W_j.
\]

这些二次关系都能提升为真正沿固定轴恒为零的关系。设 $J_1$ 为非不变线性空间，并计算

\[
r_j=\operatorname{rank}\left[
W_j\xrightarrow{\,q\mapsto zq\,}
\operatorname{Sym}^3V_a/(J_1\mathcal Q)
\right].
\]

这个三次乘法空间完全由二次数据构成，不需要方程的三阶 jet。分母必须采用全部 $\mathcal Q$；遗漏关系会虚增所谓存活秩。

写

\[
T_1=(I\cap J)/(JI),\quad
b_j=\dim(T_1)_j,\quad
q_j=\dim((T_1)_j/z(T_1)_j),\quad
U_j=M_j-R_j-\mathbf1_{j=0}.
\]

候选阶段即有 $I/JI\simeq\mathbb C[[z]]\oplus T_1$、$z^2T_1=0$ 及

\[
\boxed{
u_j\le q_j\le U_j,\qquad
q_j+r_j\le b_j\le2q_j,\qquad
u_j+r_j\le b_j\le2U_j.
}
\]

关键新信息是 $r_j\le\dim z(T_1)_j$。若 $r_j=U_j$，则所有不等式同时饱和，直接确定

\[
(T_1)_j\simeq H_a^{\oplus U_j}\otimes\chi^j,
\qquad b_j=2U_j.
\]

这给出无需计算真实 syzygy 模的精确长度判据。$U_j$ 始终只是从方程行数和 Jacobian 得到的容量上界，没有被误当作最小关系数。

真正积分后，令 $\delta\equiv v_1+2v_2\pmod3$，则符号 $\varepsilon_a\in\{1,-1\}$ 由切向字符确定，局部迹满足

\[
\iota_a=\frac{\varepsilon_a}{3}
\begin{cases}
b_2-b_1,&\delta=0,\\
2-b_0+b_\delta,&\delta=1,2.
\end{cases}
\]

将上述三组上下界代入，并保留分子被三整除的条件，得到有限的带符号局部候选集。若相关两个字符块都达到 $r_j=U_j$，局部迹的必要值精确确定，且必须是偶整数。整除条件失败或局部集合为空即排除积分；没有声称其余整数都可实现。

### 更长固定因子与约化八方向中心

对一般 $\ell\ge2$，可将最高乘法 $z^{\ell-1}$ 放入有限 Taylor 商

\[
P/(JI+\mathfrak m_P^{\ell+2})
\]

中，得到秩 $r_j^{\rm top}$，它至多是 $(T_1)_j$ 中长度恰为 $\ell$ 的循环因子数。同时，对 $j=1,2$，混合二次项 $zx,zy$ 的秩 $\rho_j$ 给到 $(\mathbb C[[z]]/(z^{\ell-1}))^{\rho_j}$ 的商映射；约定不变块 $\rho_0=0$。因此

\[
\boxed{
b_j\ge q_j+(\ell-2)\max\{\rho_j,r_j^{\rm top}\}
+r_j^{\rm top},
\qquad b_j\le\ell U_j.
}
\]

取最大值而非直接相加，保留了可能落在同一循环因子上的贡献。$r_j^{\rm top}=U_j$ 仍强制 $(T_1)_j\simeq H_a^{\oplus U_j}\otimes\chi^j$。当 $\ell>2$ 时，不变块必须选取实际沿固定轴为零的关系；“二次轴系数为零”本身不足以替代这一要求。原始未改变的权三方程提供了可用关系。

约化的嵌入维数八中心另有直接屏幕。令 $\widehat U_j=M_j-R_j$，则在积分假设下，EK 的中间 Tor 字符与自对偶性把局部迹分子 $h$ 限制到

\[
\begin{array}{c|c}
\delta&h\text{ 的必要区间}\\ \hline
0&[-\widehat U_1-\widehat U_2,\ \widehat U_0-1]\\
1&[1-\widehat U_0-\widehat U_1,\ \widehat U_2]\\
2&[1-\widehat U_0-\widehat U_2,\ \widehat U_1].
\end{array}
\]

此时 $\iota_a=(-1)^{v_2+1}h/3$，仍要求 $3\mid h$。这是无需第一 syzygy 字符的外包围；实际有限 Tor 计算可以进一步缩小它。

### 同时保留总迹与活跃中心数

给每个中心一个已证明包含其积分后局部迹的有限整数集 $\mathscr C_a$。上述低阶屏幕、已有余维三结果及 $N_a\le6$ 时的长度区间可以在适用的中心上组合使用。实际矩恒等式要求

\[
\tau=\sum_a\iota_a,\qquad
\#\{a:\iota_a\ne0\}=k_\xi+1,\qquad
k_\xi=\operatorname{rank}\beta_\xi.
\]

构造有限 Laurent 多项式

\[
\mathcal P_\xi(u,v)=
\prod_a\left(
\mathbf1_{0\in\mathscr C_a}
+\sum_{c\in\mathscr C_a\setminus\{0\}}uv^c
\right).
\]

则积分必须满足

\[
\boxed{[u^{k_\xi+1}v^\tau]\mathcal P_\xi(u,v)>0.}
\]

系数非负，因此系数为零准确表示：这些必要局部集合中，找不到同时具有正确总迹和正确活跃个数的选择。它比只取绝对值的三角不等式保留更多信息。系数为正仍只说明通过这项必要检验。

若所有中心嵌入维数至多八，此前的局部结果与本批屏幕已覆盖全部例外类型；对未控制的更高非不变维数中心不能直接套用这个完整性断言。现在还没有证明实际方程强制所有存活秩饱和，或使全部局部集合落入长度界，也没有证明存在非零可积方向。

## 第十一批：源 canonical 性强制二次关系

完整证明见 [JR1–27](../work/cubic-jet-character-rigidity.md)。此处从一条**已经积分的非零**实际三次类出发，不把候选代数预先认作 canonical。源的高权方向定理在第三 Veronese 后保留非零一阶邻域类；其 projectivization 是源中的 canonical Gorenstein Fano 扩张。令实际仿射纤维为 $A_\xi$，则 $t\ne0$ 商图的坐标环是
\[
A_\xi^{\mu_3}.
\]
固定方案有限使商在余维一 étale；结合实际环的 Cohen–Macaulay 性得到正规性，再由覆盖的 discrepancy 公式上升 canonical 性。因此每个固定中心的四维局部环是 rational Gorenstein。这是对既有源扩张定理的精确接口补充，不是新的普遍积分定理。

### 原先的高阶关系残余受到强制限制

对嵌入维数 $e$ 的局部环取四个一般线性参数构成 maximal ideal 的 minimal reduction。Huneke–Watanabe 的 rational singularity 定理给出 Artin 商的 $\mathfrak n^4=0$。Gorenstein 对偶将其二次层维数压到至多 $e-4$，因而实际完整二次初始关系空间 $\mathcal Q$ 必满足
\[
\boxed{\dim\mathcal Q\ge\binom{e-4}{2}.}
\]
更精细的必要条件保留了把 $\mathcal Q$ 限制到一般四个线性参数商后的秩。该空间正是 LJ 从完整 Jacobian 行核与 Hessian 提取的实际空间，不是任选低次方程的数量。

于是 $e=7$ 至少有三条独立二次关系。此前 PF 中局部迹绝对值至少三所需的高阶纯关系分支不再可能；最小关系数只能为三或五，约化固定中心的局部迹绝对值至多二。二迹的单字符残余没有被这一事实自动排除。$e=8$ 则至少有六条二次关系，并对一维固定切向的关系挠模给出相应生成元下界。

### 可以用二次数据认证的进一步条件

另设条件 $(\mathrm E)$：能选取两个 $\chi$、两个 $\chi^2$ 字符的**线性函数**，组成 maximal ideal 的 minimal reduction。稿中用完整二次关系与这四个线性式的零维性给出充分判据，也给出四次乘法矩阵满秩的有限证书。这里 minimal reduction 比 system of parameters 更强；原先的全局四个参数不能直接替代它。

在 $(\mathrm E)$ 下，Artin 商的 socle 字符不变，且它的有限迹与原先局部指标相同。于是：

- 对约化固定中心，不限制总嵌入维数，局部指标总是至多一；$e\ge7$ 时非正。这是带符号上界，不是绝对值长度界。
- 对 $(e,t)=(8,1)$，固定长度至多四，局部指标属于 $\{0,1,2\}$，并恢复绝对值长度界。
- 若全部中心嵌入维数至多八，并在三个例外类型 $(7,0),(8,0),(8,1)$ 认证 $(\mathrm E)$，则有带符号全局界 $\tau\le\operatorname{length}H_\xi$，约化例外中心还带严格扣减项。

因此正迹超过固定长度时，活跃中心要么存在嵌入维数至少九的分支，要么某个例外中心不能满足上述等变 minimal reduction 条件。下一步需要迫使该条件成立，或控制它失败时的几何；本批没有把有限证书的可写性当成自动满足，也没有构造非零可积方向。

## 数值失败记录

固定一个沿光滑 $(4,4)$ 曲线分歧的双覆盖
\[
S\longrightarrow\mathbb P^1\times\mathbb P^1,
\]
令 $E,F$ 为 ruling 拉回，$EF=2$，$E^2=F^2=0$。固定光滑亏格三曲线 $C\in|E+F|$ 及 $q_1=E+F$、$q_2=E+2F$。对 $N\ge1$ 取
\[
n_1=6N(E-F),\quad n_2=4N(-E+2F),\quad
b_1=N(E+8F),\quad b_2=N(6E+F).
\]
则 $q_i$ 和 $b_i$ 都 ample，$q_1n_1=q_2n_2=0$，且两个有效分配均为 $NC$。用 $2N$ 个单位出现项与权 $1/2$ 表示后，
\[
M=2N,\qquad G=6N.
\]
故所列标量约束不足以推广高秩结论。实际锥曲线正常类还必须满足对所有 nef 底测试类的判别式不等式；这个模型的 $Fn_1=12N$、$En_2=16N$ 却分别应当不超过 $8$，对每个 $N\ge1$ 都违反。因此它精确指出丢失的几何条件，同时不能充当 CY₃ 反例。见 [base-term-diagnostic.md](../work/base-term-diagnostic.md)。

## 检查与后续

[精确算术脚本](../script/check_identity.py) 使用标准库 Fraction，对总秩不超过 19 的全部 38 个不可约 ADE 类型检查逆 Cartan 矩阵非负性、逆矩阵恒等式和最大行和 170（在 $D_{19}$ 达到），从而复算 9691 与 12921。它还精确验证三次权 HN 下界的展开及 $V=730$ 时的正值。[输出](check.json) 不声称机器验证几何定理。

前十个批次均逐一读取新证明并核对其源输入适用条件，没有重新审计源单元的全部历史证明。第五批定向团队交叉核对了零底项分支、泛纤维不变 Picard 引理、根范数、原始分配系数的 genus 估计、非有限边界实际底项、signed trace、收缩接触点、终端常数及半负定轨道推论；加权稿的有限自由性、全局 Frobenius 配对、双 Koszul 局部迹及求值矩阵秩计数也获交叉检查。

第六批四篇完整新稿均逐项读取；定向团队复核覆盖水平例外根的 Cauchy–Schwarz 估计、零底项前驱、高亏格固定分量的三种局部情形、矩根的理想性、四次结合子、积分后的半单与整数谱、固定公共商的实际方程消失，以及 lci 双 Koszul Euler 特征、Gorenstein 上升和低余维结论。实际光滑 cap、两种 pencil 及平移例子的范围也逐项检查。这些是团队内的数学复核，不等同于外部独立审查或形式化验证；所有源证明的既有复核边界保留。

既有 Kodaira 表、K3 纤维及前五批基本代数来源保持不变。第六批新登记 Stacks 02JN、0DW6、090U，Watanabe 1973 年原文，以及 Schütt–Shioda 的 elliptic surface 综述；它们分别承担局部完全交代数事实与实际椭圆曲面的平移／高度公式。至第六批共有十九个固定源文件、二十四个主参考。

第七批四篇新稿均已完整读取。团队交叉复核覆盖 Coble 双覆盖与两种格变换、实际光滑 cap 的反典范边界及 scaling 墙、整个 Néron–Severi 格上的全部 pencil 下界、椭圆固定集的例外像计数及群轨道条件；加权稿复核了不完全限制空间的 free-pencil 核、完整二次分母、Riemann–Roch、稳定模块商、矩阵转置以及完整特征 Jacobian。检查没有把个别 cap 的标记直接升级为实际共同极化链，也没有把候选代数直接升级为积分族。

新增 [Coble 复算脚本](../script/check_coble_lattice.py) 和 [精确输出](coble-lattice-check.json)，验证完整十一维 Picard 格上的模二同余、反射分解、等距与逆变换、双曲特征多项式、递推、配对交数及前七项精确分解。它只检查整数／有理数恒等式；nef 性、几何存在性、cap 实现及 Hodge 推论由证明承担。

第七批追加两个固定源文件：free-double-quartic-generation 与 canonical-quartic-cohomology-bound；追加 Cantat–Dolgachev、Cantat–Dujardin、Artebani–Sarti–Taki、Nikulin 原始书目及 Stacks 0BS6，主参考总数二十九，固定源文件总数二十一。Nikulin 固定集公式实际核于 Artebani–Sarti–Taki Theorem 3.1；原 Nikulin 记录用于正确归属，并未声称完整审计其原始证明。复用的 Huybrechts 偶幺模格签名条件另有精确定位。全部定位、检查范围与源证明的保留状态见 [provenance](provenance.json)。提交前检查本目录内文件链接、固定源提交及 blob、公式标记、历史元数据及路径范围；旧并行稿保持原样。

第八批四篇新稿均已完整读取并作团队交叉复核：NM1–35 的负定有效代表、法丛匹配及拓扑预算；PO1–29 的实际 ample 测试、附加吹起稳定性及多分歧接触向量；NR1–30 的补集限制核、两截面比较、不假设传递可逆的消元、单节点端帽限制像与两商版本；PF1–43 的有限 Tor、等变对偶、Pfaffian 阶数、实际二次初始关系、最小关系字符及全局带符号迹界。针对摘要易遗漏条件，已显式写入 NM 拓扑部分的初始 $b_1=0$ 和 PF 全局界的中心嵌入维数前提。团队内部复核不等于外部独立数学审查。

第八批新增固定源文件 k3-link-polarization-transport、link-divisor-budget、link-topology-projectivity，源记录总数为二十四；源 FT40–41 只用于一般 link 限制满射和链上同调公式，不引入其另行的 Fano 端点假设。新增 Hatcher 的 Thom／Leray–Hirsch 原始教材定位及 Buchsbaum–Eisenbud 的原始论文，主参考总数为三十一。后者扫描页的 Theorem 1.5、Theorem 2.1、Corollary 2.2 已直接视觉核对。所有新结论、输入使用范围及内部复核记录见 [provenance](provenance.json)。本批未增加算例或算术输出，保留旧算例的历史状态。

第九批四篇稿均已完整读取并交叉复核。IF1–38 核对了整纤维差、固定部分、分数负部的整性补全、半负定支撑的正核及联合质量／亏格预算；NC1–31 核对了任意分歧亏格的实际 node cap、两向限制秩下界、联合根投影范数、整数系数下的亏格界和 $6200$ 常数；RP1–29 核对了固定 $J$ 的唯一最小与有限性、归一化紧性、重复吹起的真实曲线测试及跨向量比较；EK1–41 核对了任意余维的等变对偶、奇偶 Euler 字符、$N=7,8$ 的修正、DVR 有限截断、复形分裂及带符号全局证书。RP 的序列结论已明确限于逃离有限集或交数趋于无穷，避免把仅有无界子序列扩大为所有极限的断言。

第九批没有新增源文件快照，仍为二十四条；重新核对了源 FT14 的逆 Cartan 行和、FT40–41 的一般链公式，并直接核读 Artebani–Sarti–Taki Theorem 3.1。新增主参考为 Stacks 0ASL 的 PID／赋值环有限模结构，精确定位 Lemmas 15.126.3、15.126.8，主参考总数三十二。Buchsbaum–Eisenbud 一般自对偶只按 Theorem 1.5 使用，没有将其余维三 Pfaffian 定理推广到余维四。既有 Huybrechts 来源和数学输入的使用范围逐项保留；本批未重复运行旧例子或新增数值实验。完整记录见 [provenance](provenance.json)。

第十批四篇新稿均已完整读取并交叉复核。FP1–29 核对了零／多个节点的端帽数据、最大 nef 子除子、Perron 负定性、原始零交根系数、分母控制、有限 symplectic 固定点的横交论证及显式常数；MP1–32 核对了任意边界中心下仍成立的真实 ample 测试、重复系数、共同不变大类、有限稳定子、$70$ 界及同纯有理分歧时的对合相等；MI1–36 核对了未预设 deck 保持 pencil 的分支、二色支撑、scheme multiplicities、整纤维提取、Euler 数预算和 $450/448/20$；LJ1–38 核对了完整 Hessian 像、双点零轴提升、真实二次分母、最高乘法及法向导数、Tor 层数、约化八方向符号和带活跃数的 Laurent 系数检验。两处局部 TeX 排版问题已修复，符号重名也已消除。以上均为内部数学复核，尚非外部独立审查或形式化证明。

第十批没有新增源文件快照或主参考，固定源记录仍为二十四条，主参考仍为三十二条。重新直接核读 Mukai Basic Observation 3.4，此次不仅使用阶数上界，还使用其有限固定点公式；实际 link 传递的 (20)–(22) 也已重读。纤维稿作者从 Huybrechts 官方索引正文重新核对 Chapter 11 Remark 1.12 的 Euler 恒等式及既有 Kodaira 定位；加权稿作者重新打开 Stacks 0ASL。历史对象、来源适用范围和新稿依赖按原记录保留，不把本批阅读扩大为对原文献全部证明的审计。本批只作一般性推导及文件、引用和哈希核查，没有新增数学算例、数值输出或算术脚本。

第十一批调整了组织方式：由负责人分配一般 bundle 端帽、实际修正极化、抛物动力学及加权局部代数四条探索方向，作者承担必要的推导与文本自检，没有另行安排独立互审。提交前仅核对本尝试路径、历史文件保留、公式标签、文内链接、源固定版本、来源元数据及远端发布完整性。该流程不构成外部数学复核；此前及本批的源依赖边界保留。

本批固定源快照仍为二十四条；JR 所需的 negative-weight extension 原文已经在既有记录内。新登记 Stacks 的 projective bundle 与 norm 条目、Popa 的 Nakai–Moishezon 定位、Grivaux 与 Cantat 的曲面动力学来源、Huneke–Watanabe 原文以及 Kollár 的覆盖公式版本，共七条主参考。Huybrechts 的 Wehler 定位及先前 K3 固定集、纤维预算来源只记录本批用途，不改写历史参考对象。完整读取范围与新结论的依赖见 [provenance](provenance.json)。

下一步几何工作聚焦于两个不同缺口：抛物双平凡底作用的内禀位移 $s$，以及实际正熵配对中修正预算的控制。共同极化已经不能一般性地排除正熵；新的 bundle 法丛公式则提供了接续更广端帽模型的准确起点。加权工作需要将强制二次关系与等变 minimal reduction 证书用于实际候选，或控制认证失败及嵌入维数至少九的活跃中心。全局上仍没有证明任意目标 CY₃ 都能进入上述退化类，也没有绝对选择子体积／Chern deficit 上界，亦未得到满足原题全部假设的无界 Hodge 序列。


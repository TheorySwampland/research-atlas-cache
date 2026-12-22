# 源端恢复：半典范 ACM 模与椭圆曲线的全阶 jet 约束

- **目标：** 沿“潜在无界序列受到约束”路线，推进 strict projective CY 三维簇的统一 Hodge 和上界；优先处理实际最小可动体积的源端恢复代价。
- **路线：** 从完整小纤维及实际 ideal jets 构造第一像的半典范 ACM 模，再以椭圆度一曲线约束高阶首项，并精确定位完整环的符号加厚障碍。
- **状态：** 第十批次完成。已得相对半典范消失、全次数 ACM 模、条件性的二次 jet 预算及三次射影正规性；新推论经内部交叉核查，外部数学复核仍待完成；统一体积上界开放。
- **一句话结论：** 有限曲线型分支的第一像缺陷被识别为例外 Artin 平面层的商；约化光滑椭圆见证子分支的高阶 jet 代价降到二次，但尚未给出同一 CY flop 类的完整体积下降。

## 任务与来源

题目为本目录所属的 [problem.md](../../problem.md)。本尝试只修改自己的目录。参考仓库固定于 `TheorySwampland/calabi-yau-threefold@535f63be490220aa2c32d32dcb444323f30d7892`；初始工作仓库为 `TheorySwampland/research-atlas-cache@00a653727ca9a942994dd60e4f560813fb56fb67`。开始日期为用户时区的 2026-10-28。

已阅读两个 Hodge 单元的入口、相关历史与当前交接，精读用户指定的三份原始证明及其相关后续。旧交接中的配额暂停属于此前批次；本轮用户明确指定在本仓库新建尝试并继续。

## 第十批次：完整纤维、半典范模与椭圆见证

续算日期：2026-10-30（UTC；对应此前 America/Los_Angeles 记录的 2026-10-29）；承接 [0a0d7f1ac5a3](https://github.com/TheorySwampland/research-atlas-cache/commit/0a0d7f1ac5a367f9f1e647d6b3961bd53126953d)。本批仍在实际 nonfibred smooth-flop 最小选择子、有限曲线型基底与已证 small ordinary graph 的范围；完整假设见 [assumption-audit.md](work/assumption-audit.md) 及三份新稿。内部输入的 pending-review 地位不变。

**完整概形纤维可以回到实际 CY 源端。** ordinary graph 到 $X\times Y$ 是闭浸入，所以整个 $b_X$ 纤维（含一般点重数、嵌入点）都是实际源子概形，完整 $H$ 截面在其上限制秩至多一。历史原子 Serre 定理在 $r\ge4$ 时给纤维上的 $H^1(H)$ 消失；相对维数至多一的最高次基变换无需平坦性，因而

$$\boxed{R^1b_*\mathcal O_{\mathcal X}(E)=0.}$$

独立地，以实际 $R_n|_{B_0}$ 满射逐层校正 ideal jets，证明所有 $n\ge2$ 都有

$$R_n\twoheadrightarrow H^0(X,(\mathcal O_X/I^{n-1})(nH)).$$

在 $K_Z=2F$、$P=M+F$ 的主化上，这给 $H^{>0}(Z,F+nM)=0$（$n\ge1$）；对偶给所有整数 $n$ 的中间上同调消失。这条证明不增加原子 Serre 输入。

**第一像有精确的半典范 ACM 模，但不能把它当作 CY 环。** 令 $\Theta=b_*\mathcal O(E)$、$d=V-\Delta$，则 $\Theta^{[2]}=\omega_Y$，$\nu_*\Theta$ 的正则度恰为四。其完整截面模 $N$ 是 $S=\operatorname{Sym}R_1$ 上维数四的 Cohen–Macaulay 自对偶模，Hilbert 级数为

$$\boxed{\operatorname{Hilb}_N(t)=
\frac{1+(r-4)t+(d-2r+6)t^2+(r-4)t^3+t^4}{(1-t)^4}.}$$

这里 $\Theta$ 未被赋予代数结构，也没有推出 $Y$ 本身 CM。剩余完整缺陷 $\mathcal R=R^1b_*\mathcal O$ 满足

$$0\to\mathcal O_Y\to\Theta\to b_*\mathcal O_E(E)\to\mathcal R\to0.$$

约化基底时，它是线性平面上 $\mathcal O(-1)$ 之和的 Artin 商；$T$ 端完整纤维泛点约化，故 $\mathcal R_y$ 的最小生成元数等于约化纤维的算术亏格。亏格零等价于该点缺陷为零，亏格不能替代缺陷长度。完整纤维循环另有 $\sum m_i e_i\le\sum_{p:y\in\Pi_p}k_p$。见 [half-canonical-first-image-module.md](work/half-canonical-first-image-module.md)。

**光滑椭圆见证把高阶 jet 损失从三次改为二次。** 历史上已知 $V\ge730,r\ge228$ 时每个基点有度一曲线见证；这不保证它光滑椭圆。新证明在约化基点、有光滑椭圆见证、$r\ge10$ 时，用实际一阶法向 jets 和完整 $I_C^2$ 邻域排除不稳定法丛，得到 $N_{C/X}$ 半稳定且无截面。随后对每个 $j$ 证明

$$W_j=H^0(HI^{j+1})\subset H^0(HI_C^j),\qquad
\text{第 }j\text{ 阶法向首项}\in H^0(C,\operatorname{Sym}^jN_{C/X}^*).$$

同一曲线进入每个适用的高阶乘子理想支持。如果全部基点均约化并各有光滑椭圆见证，则

$$\boxed{\dim W_j\ge r-\Delta(j^2+2j).}$$

因此当 $r/\Delta\ge36$，可取平方根规模的 $j$，将已有实际源曲线次数预算改进为 $\sum H C_i\le24\Delta$。混合基点类型则保留逐点混合预算；未用此代替源端除子体积。另证明不可分解半稳定法丛排除所有这些残余 lc 边界；约化点处 $j=3$ 若 lc，则必须是非平凡三阶挠线丛的分裂型 $P\oplus P^{-1}$，且实际首项两个纯立方系数皆非零。这些只是 lc 必要条件。见 [elliptic-witness-jet-budget.md](work/elliptic-witness-jet-budget.md)。

**完整环的三次正规生成与符号平方障碍。** 实际有限基底乘法给

$$R_3R_n=R_{n+3}\quad(n\ge2),$$

故 $3A$ 射影正规；历史已有 $3A$ very ample 与 $6A$ 射影正规，新增的是三次正规生成及 residue-module 的准确生成元描述。对实际加权表示 $R=P/I$，记 $D=P/I^{(2)}$，厚点的三个剩余微分提升代价分别是

$$H^3_{\mathfrak n}(D)_3,\qquad H^2_{\mathfrak n}(D)_4,\qquad H^1_{\mathfrak n}(D)_5.$$

最后一项不是 conormal kernel $I^{(2)}/I^2$。三项全部为零再加 $T_R^1(-2)=0$，才给 $\Delta=s$；尚未证明该消失，即使成立也只排除厚点。见 [cubic-normality-symbolic-defects.md](work/cubic-normality-symbolic-defects.md)。并已在上批 [cone-differential-window.md](work/cone-differential-window.md) 补记历史归属：$T_R^1,T_R^2$ 对偶与 Euler splitting 已有，新增窗口是 $T_R^3,T_R^4$ 及其实际应用。

三稿经交叉审查和根端复核；[精确算术脚本](script/check_module_jet_budget.py) 与 [输出](output/module-jet-budget-check.json) 核对 Hilbert 分子、jet 多项式、平方根选择及对偶指标，不认证几何。**仍未消除非空基底、证明旧 proper-quartic MMP 的 $\tau$ 下界，或构造同一 CY flop 类内完整体积 $O(V^\theta)$、$\theta<1$ 的实际整大可动除子；统一 $V$/Hodge／双有理有界性和所有光滑模型的变形有限性仍分别开放。**

下一步优先研究半典范模的实际乘法及平面 Artin 缺陷能否控制恢复代价；在椭圆子分支继续处理存活的分裂挠率型、非光滑见证及 $H$-null 附件；完整环路线则须直接控制上述三个实际符号加厚缺陷，不能用形式上的高次切片平移替代提升。

以下保留前九批次记录。

## 第九批次：逐基点的源曲线与完整环微分窗口

续算日期：2026-10-29（America/Los_Angeles；UTC 2026-10-30）；承接 [63896698cb00](https://github.com/TheorySwampland/research-atlas-cache/commit/63896698cb0034c601d9660212cc57204727f4d1)。继续保留实际 nonfibred smooth-flop 最小选择子、有限曲线型分类及各历史输入的准确范围；不把曲线次数当作完整除子体积。

**Nadel 缺陷必须回到每个原基点。** 写 $I_p=(x,y,z^{k_p})$、$\Delta=\sum k_p>0$、$W_j=H^0(HI^{j+1})$。当 $j>2,\dim W_j\ge2$ 时，令 $c=2/j$，由实际 $W_j$ 的基理想 $\mathfrak b_j$ 构造

$$\mathfrak a_j=\mathcal J_X(I^{1-c}\mathfrak b_j^c)\subset I.$$

在指定主化上用绝对消失加 Serre 定理证明所需高阶推前为零，得到

$$H^{>0}(X,H\mathfrak a_j)=0,\qquad
H^1(X,H\otimes I/\mathfrak a_j)\simeq H^0(B_0,H|_{B_0}).$$

完整 $H$ 截面在 $B_0$ 上限制为零，但向 $V(\mathfrak a_j)$ 的截面满射，故每个基点必在其曲线分量上。进一步删掉零维 torsion 后，整个非约化 $B_0$ 仍作为闭子概形包含于纯一维 CM 源概形。这里没有声称约化曲线本身奇异；奇异性属于高阶系统在曲线一般点的横截理想。

**这些实际固定曲线及例外首项有量化约束。** 横截 lct 不超过 $2/j$；二维局部 multiplicity–lct 不等式给

$$\boxed{j^2\sum_{\text{distinct reduced }C}H\cdot C\le V.}$$

基点均由其中正 $H$ 次数的曲线覆盖。按实际长度预算选择 $j$，次数规模为 $O(V^{1/3}\Delta^{2/3})$，仅代入一次既有估计可写为 $O(V^{5/6})$，不反推 $V$ 有界。每个原基点的例外平面首项系统都有公共零点，因此若 $s=\#\operatorname{Supp}B_0$，

$$\dim W_j-\dim W_{j+1}\le\Delta\binom{j+3}{2}-s.$$

$m\ge2964$ 是 $j=3$ 系统至少二维的一个充分范围；结论本身只需实际维数条件。见 [high-jet-source-curves.md](work/high-jet-source-curves.md)。

**lc 临界边界只能落在极端缺陷值。** 若某个实际 $G_j\in|L-jE|$ 满足 $(\mathcal X,(2/j)G_j)$ lc，则经 small morphism 推下的是 $K_Y+\Gamma_j$ 为 $\mathbf Q$-Cartier 的 lc 对，不预设 $K_Y$ 为 $\mathbf Q$-Cartier。Fujino 的 ample 消失给

$$\lambda=\Delta,\qquad h^1(Z,nM)=\Delta\ (n\ge1),\qquad
\operatorname{reg}(\nu_*\mathcal O_Y)=4.$$

因此 $\lambda\ne\Delta$ 时所有这种实际残余边界都严格不 lc；没有证明存在 lc 边界，亦未把该 lct 等同于旧恢复阈值 $\tau$。

**小收缩与 nef 失败各自给真实源曲线。** 普通基底吹起上一个约化纯一维收缩纤维下降为原 CY 源端中的曲线，其一次截面限制秩为一，次数等于与原基底的交长度，因而不超过 $\Delta$。另在 $V>27\Delta$ 时，$P-3F$ 不能 nef，否则 KV 消失与 $h^1(M)=\Delta$ 矛盾；所得同一源曲线满足 $q\le H\cdot C<3q$，并固定于所有非零 $W_j$（$j\ge2$）。只有等号 $H\cdot C=q$ 才说明它被第一映射收缩，不能把 $\Delta$ 的小纤维预算擅加到所有此类曲线上。见 [small-fiber-source-curves.md](work/small-fiber-source-curves.md)。

**厚点提升窗口现在有精确微分含义。** 令 $T$ 为完整 CY ample 模型、$R$ 为其完整环，与第一正规像 $Y$ 区分。Gorenstein 维数四、$a(R)=0$、穿孔 lci 和分次局部对偶给

$$\Delta-s\le h^2(T,\Omega_T(2A))+3h^1(T,\Omega_T(3A))
+3\dim\operatorname{coker}\Gamma_4+\dim H^0_{\mathfrak m}(\Omega_R)_5,$$

其中 $\Gamma_4$ 是 $R_1\otimes R_3\oplus\bigwedge^2R_2$ 的混合 Gaussian 映射。实际曲线型分支中，其像生成 $\Omega_T(4A)$ 这个层，但尚未证明全局截面映射满射。最后一项是权五顶点微分挠率，需要保留真正的 Kähler 关系。额外采用原 orbifold HN／完整锥消失时只去掉第一项；其他三项均未消失。见 [cone-differential-window.md](work/cone-differential-window.md)。

三份新稿完成内部交叉审查；[算术脚本](script/check_source_curve_budget.py) 和 [输出](output/source-curve-budget-check.json) 核对 4 个精确恒等式、2 个全范围 cutoff、7 个 Euler 权数计算和四项对偶窗口，不认证几何。**尚未排除非空基底、得到旧 $\tau$ 的亚临界下界或构造实际亚线性完整体积竞争类；统一 $V$/Hodge／双有理有界性与所有光滑模型的变形有限性仍分别开放。**

以下保留前八批次记录。

## 第八批次：Rees 支持、实际 jets 与厚点提升代价

续算日期：2026-10-30（UTC）；承接 [05e069caf797](https://github.com/TheorySwampland/research-atlas-cache/commit/05e069caf7972ee1ff5c9bcd760f80cfbe5c41dc)。仍取实际 $V=H^3=\mu_{\mathrm{mov}}(X)$，保留 nonfibred smooth-flop 残余、原子性及各历史输入的准确范围。

**一般第一像的剩余缺陷必须依附于保留的 Rees 曲面。** 对原基理想的正规图 $\mathcal B$，$P=M+F$ 且 $F$ 相对第一像态射 $b$ ample。把整个 Cartier $F$ 限制到 surviving Rees 曲面像的补集，负性引理迫使其为零，进而 $b$ 在该补集同构。每个连通 Rees 配置都必须含至少一个映到曲面的分量。结合此前排除源素因子的定理，若每个连通配置仅有一个 Rees 素除子，则 $b$ small；实际约化整 lci 曲线基底属于这一类。共同截面核的余维改进为 $3\alpha$，其中 $\alpha=FM^2$，剩余除子收缩另有

$$\Delta_{\rm exc}\le V-\sqrt{Vd}
=\frac{\Delta}{1+\sqrt{d/V}}=(\tfrac12+o(1))\Delta.$$

这些新结论不增加 Du Val 假设，未将单个 Rees 分量误作 Cartier。见 [rees-support-localization.md](work/rees-support-localization.md)。

**实际 jet 系统去掉了上同调界中的最大厚度因子。** 有限曲线型分支中，令 $W_j=H^0(HI^{j+1})$；实际长度公式给

$$\dim W_j\ge r-\left\{\binom{j+3}{3}-1\right\}\Delta.$$

若该维数至少二，源端原子性排除固定素因子。选一般 $H$ 曲面避开其固定曲线，得到 $\ell-jJ$ nef。这是实际源端系统的结论。取 $j=1,2$，结合曲面消失和 4-regular 乘法，排除正上同调的长期平台，得到：

| 充分范围 | 孤立缺陷界 | $h^1(Z,nM)=\lambda$ 的充分次数 | $\operatorname{reg}(\nu_*\mathcal O_Y)$ |
| --- | --- | --- | --- |
| $m\ge468$ | $\lambda\le4\Delta$ | $n\ge3+4\Delta-\lambda$ | $\le4+4\Delta-\lambda$ |
| $m\ge1404$ | $\lambda\le\Delta$ | $n\ge3+\Delta-\lambda$ | $\le4+\Delta-\lambda$ |

第二行的准确几何数值条件是 $r-9\Delta\ge2,\ d>8\Delta$，可在个别选择子上更早成立。这里 $\nu_*\mathcal O_Y$ 是第一正规像的有限推前层，不是完整 CY 环。另有 $\epsilon_2\ge3\Delta$，未将它返喂原预算或范围。见 [jet-nef-effective-stabilization.md](work/jet-nef-effective-stabilization.md)。

**消去例外典范项的 klt 边界捷径有实际障碍。** 非空分支中，每个存在的 $G_j\in|L-jE|$、$j>2$ 都有 $\operatorname{lct}_{\mathcal X}(G_j)\le2/j$；否则 KV 将与 $h^1(Z,M)=\Delta>0$ 矛盾。对应 Nadel 非 klt 子概形承载全部 $\Delta$ 维一阶上同调。此阈值不是旧 proper-quartic MMP 的 $\tau$，也没有得到其亚临界下界。

**非约化基点给实际截面环的变形，并精确留下提升账目。** 对完整源环 $R$ 的三一般线性正则切片 $S=R/(s_1,s_2,s_3)$，在实际有限迹代数中构造 flat 的权 $-2$ 变形，证明

$$\dim T_S^1(-2)\ge\sum_p(k_p-1)=\Delta-s.$$

每个厚点至少一个方向还可显式整合到全阶。若额外采用历史完整锥消失 $T_R^1(-2)=0$，则

$$\Delta-s\le3\dim T_R^2(-3)+3\dim T_R^3(-4)+\dim T_R^4(-5).$$

不能从这些截面类直接推出完整 $R$ 的负权类；旧权 $\le-7$ 的障碍消失不控制此低权窗口。即使将右端全消掉，也只迫使基点约化，不迫使基底为空。见 [curvilinear-slice-lifting.md](work/curvilinear-slice-lifting.md)。

三份新稿已交叉核查；[脚本](script/check_jet_stabilization.py) 和 [输出](output/jet-stabilization-check.json) 给 11 个精确恒等式、4 个全参数正系数证书及谱序列指标核查，不认证几何或 CY 实现。**尚未消除 $\Delta,\lambda$，未产生同一 CY flop 类的亚线性完整体积竞争类，未控制旧 $\tau$ 或统一 $V$；分支闭合、全局 Hodge／双有理有界性和所有光滑模型的变形有限性仍分开。**

以下保留前七批次的历史记录。其中第七批次“未得统一稳定次数”的状态已由本批次的明确次数界推进。

## 第七批次：一般第一像、厚度预算与残余曲线排除

续算日期：2026-10-30（UTC）；承接 [08e391ee27ea](https://github.com/TheorySwampland/research-atlas-cache/commit/08e391ee27eafd8b429f3419099c33a79a4f1fee)。保持实际 nonfibred smooth-flop 最小选择子、原低 Chern 残余及全部输入地位。以下各模型均有独立标记，不把第一正规像当成完整 CY ample 模型。

**一般基底也能排除源素因子收缩。** 在原基理想的正规吹起 $\beta:\mathcal B\to T$ 上，写 $P=\beta^*A=M+F$、$F=\sum b_iE_i$。正规图到 $T\times Y$ 是有限态射；不假定它是闭嵌入。由此得到

$$\Delta=\sum_i b_i e_i,\qquad
e_i=PME_i+M^2E_i\in\mathbf Z_{>0},\qquad
\operatorname{rank}\bigl(R_1\to\bigoplus_iH^0(E_i,M)\bigr)\le3\Delta.$$

因此至少 $r-3\Delta$ 个实际截面共同消失于全部例外像。若一个非源例外素因子被收缩，其收缩曲线必与 $F$ 相交；这些截面就共同含有一个实际源素因子，违反原子性。整数预算给

$$r-3\Delta\ge\frac{m^3(m-468)}6+3,$$

故 $m\ge468$ 时原第一映射不收缩任何源素因子。正规图到第一正规像的纤维维数至多一，但仍允许源例外曲面映到曲线，**不能称该态射为 small**。主证明不增加 Du Val 或有限基底假设，见 [general-first-image-contraction.md](work/general-first-image-contraction.md)。

**孤立上同调缺陷有了基点厚度预算。** 在继承的有限曲线型分支，$k_p$ 是实际局部理想 $(x,y,z^{k_p})$ 的厚度，$\Delta=\sum k_p$。由一般移动曲面上的 nef 除子 $\Delta\ell-J$，先得

$$\lambda\le4\Delta^3.$$

若所有例外平面的共同原始线性张成空间余维至少二，且 $k_*^2d-(2k_*+1)\Delta>0$，其中 $k_*=\max k_p$、$d=V-\Delta$，则用 $k_*\ell-J$ 加强为

$$\boxed{\lambda\le4k_*^2\Delta.}$$

这两个额外条件在 $m\ge468$ 的实际残余中统一成立。约化有限基底于是有 $\lambda\le4\Delta$。证明明确处理 raw image 正规化的额外曲线、可能重合的平面，以及非约化 Cartier 例外除子；没有由层满射误推全局截面满射。这里只给单调性和最终值上界，没有证明 $\lambda=0$ 或统一稳定次数。见 [curvilinear-cohomology-budget.md](work/curvilinear-cohomology-budget.md)。

**有理正规曲线残余通过实际源素因子被排除。** 对光滑射影三维簇，只需 $H^1(\mathcal O_X)=0$、完整双有理移动系统和截面原子性，在 $r\ge9,d\ge2r-7$ 时，一般三超平面残余不能落在有理正规曲线上。证明将残余 quadrics 通过 Koszul 满射提升到固定四维最小次数包络；其卷轴 ruling 产生实际源素因子，与原子性矛盾。核心证明不需要 CY 典范条件、curvilinear 或 Du Val。当前低 Chern 残余自动满足更强的 $d\ge2r-5$。有限曲线型分支结合注明待复核的完整环检测器给 $\ker c_3=0$，见 [atomic-quadric-hull.md](work/atomic-quadric-hull.md)。

**单独记录历史完整锥判据的数值后果。** 若另采纳 pinned orbifold HN 消失定理和完整锥 cotangent bridge，则在所需 CY ample 模型已存在的前提下，$V^{1/4}\ge136$ 给全部权重 $\le-2$ 消失，$V^{1/4}\ge327$ 给全部负权消失。136 只是数值阈值，并未将当前 $168^4$ 小模型构造降到更低体积；此处的锥属于完整 CY 环，也不是第一像的正规化环。因而在更大历史输入包下，当前三次权消失已有更强来源；本批独立的新内容是上述几何排除机制。见 [low-chern-cone-cutoff.md](work/low-chern-cone-cutoff.md)。

[算术脚本](script/check_first_image.py) 和 [证书](output/first-image-check.json) 验证 15 个精确恒等式与 12 个覆盖全参数范围的非负系数证书，不认证几何。新证明已交叉复核。**尚未消除 $\Delta$ 或 $\lambda$，未得到旧 quartic MMP 的 $\tau$ 亚临界下界、实际亚线性完整源端竞争类、统一 $V$/Hodge 上界或所有光滑模型的变形有限性。**

## 第六批次：孤立小收缩、完整环识别与负伴随代价

续算日期：2026-10-29（UTC）；承接 [687f9ff1b52b](https://github.com/TheorySwampland/research-atlas-cache/commit/687f9ff1b52bf10c48749fce1d25b07ec61ef74f)。原实际最小选择子和各历史输入的范围不变。新 Hodge 构造另选充分一般的 dense 点组，不声称此前固定 retained tuple 自动扩展到它。

**曲线型分支的第一像只剩有限个小收缩缺陷。** 在 $\delta_2=0$ 的有限曲线型分支，原理想在完整 CY ample 模型 $T$ 上的普通吹起 $\mathcal X$ 已是 Gorenstein canonical，且 $K_{\mathcal X}=2E$。实际截面原子性迫使到第一正规像 $b:\mathcal X\to Y$ 没有例外素除子。其非同构像是有限集，恰等于 $Y$ 的非 $\mathbf Q$-Gorenstein locus。令

$$\lambda=\operatorname{length}R^1g_*\mathcal O_Z.$$

则

$$h^1(Z,nM)=\lambda\ (n\gg0),\qquad
\lambda=h^2(Y,\mathcal O_Y),\qquad
\lambda=0\Longleftrightarrow Y\text{ rational}\Longleftrightarrow Y\text{ CM}.$$

没有证明 $\lambda=0$；即使为零也不推出 $\Delta=0$。详见 [curvilinear-small-image.md](work/curvilinear-small-image.md)。

**三次伴随缺口就是实际新增三次生成元。** 补齐低 Chern 分支的残余度数条件后，迹配对给

$$\boxed{R_1R_2=H^0(X,3H\otimes I)=H^0(Z,K_Z+3M),\qquad q_3=\Delta=\delta_3,\quad q_4=0.}$$

并可从实际二次／四次乘法恢复整个有限代数 $\prod_p\mathbf C[z]/(z^{k_p})$，保留厚度。一般基底分支另有

$$q_4\le\min\{\delta_2,\ V-\sqrt{V(V-\Delta)}\}\le(13+o(1))V^{3/4}.$$

这里一般 $q_4$ 界还使用注明待复核的历史固定循环定理；完整环和第一正规化环始终区分。详见 [finite-base-cubic-recovery.md](work/finite-base-cubic-recovery.md)。

**负伴随也不能免费离开原源端类。** 任何至少二维的一次有符号例外修正系统恢复的源端 trace 仍是 $H$。固定主化上负修正满足

$$\sigma_r\le\frac{\sigma_H}{1+r\sigma_H}.$$

非空曲线型分支的完整 $W_q=H^0(HI^q)$ 若有三维像及移动 cube $d_q$，则

$$d_q+3\le V/12\Longrightarrow
\sigma_q<4(2\Delta/V)^{1/3}<4\cdot52^{1/3}V^{-1/12}$$

（同时要求 $(V/(2\Delta))^{1/3}\ge4$，无界残余序列中最终满足）。高次 $pM-rK_Z$ 要真正出现源固定除子、从而有机会给新类 $pH-D$，必要有

$$\frac rp>\frac12\bigl((V/\Delta)^{1/3}-4\bigr).$$

这是指定构造的必要代价；$\sigma_q$ 不是旧 quartic MMP 的 $\tau$，也没有构造实际反例。详见 [signed-adjoint-source-barrier.md](work/signed-adjoint-source-barrier.md)。

**高体积残余的 Hodge 常数改进。** 对 $V\ge168^4$、$h^{1,1}+h^{2,1}>42$ 的同一非纤维化最小选择子，取

$$N_0=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor.$$

新 dense 偶数截面与 $6A$ very ample 推论给

$$\boxed{h^{1,1}+h^{2,1}<1048V^{3/4}-2N_0-722.}$$

此式依赖历史 Du Val／自由双倍及四次生成输入；不增加这两项输入时，另一条已写出的构造给系数 $2976$。两者都保留原小模型 Chern 等研究输入地位。新方法改变常数，不改变指数，不产生新的最小源端体积。详见 [dense-even-hodge-control.md](work/dense-even-hodge-control.md)。

四份证明已经内部交叉复核；[本批算术证书](script/check_dense_recovery.py) 与 [输出](output/dense-recovery-check.json) 区分全范围多项式认证和有限算术样例，不认证几何。**旧 $\tau$ 的亚临界下界、实际完整体积亚线性竞争类、统一 $V$／Hodge 上界及全局有界性仍未得到。**

## 第五批次：一次恢复与两种二次缺口的精确区别

续算日期：2026-10-29（UTC）；承接 [c8735e1fee12](https://github.com/TheorySwampland/research-atlas-cache/commit/c8735e1fee12997e18e32d5ed267442083da3aa8)。仍使用实际非纤维化 smooth-flop 最小选择子及同一个合格 retained 点组，未把任意局部模型当作实际 CY 反例。

**先纠正历史输入的使用范围。** pinned reference 的 `all-chern-canonical-section-normality.md` 已在 $V\ge730$ 的同一最小选择子分支证明一般 $H$ 截面 normal Du Val，并给 $|2H|$ 自由，**没有额外 Chern 条件**。这不是本次新发现的定理；其内部 conductor 证明明确仍待复核，也不属于三个明确采用的 `openai/math` 稿件。新应用的这一依赖单独列在 [du-val-source-recovery.md](work/du-val-source-recovery.md)。

由已直接核查的 plt inversion，原基理想 $I=\mathfrak b_H$ 满足 $v(I)\le a_X(v)$，所以

$$F_H\le K_Z,\qquad \sigma_{\rm res}=\sigma_H\ge1,\qquad
R(Z,M_H+K_Z)=R(X,H),\qquad
R(W,M_U+K_W)=R(T,Q_{m-2}).$$

完整体积曲线统一延伸至 $0<t\le1$；曲线一般点阶数二、点阶数三已不属于该实际分支。Reider 与提升还给全部 $|nH|$、$|nQ_m|$ 在 $n\ge2$ 时自由。后一个结论对原已合格的**同一固定 tuple** 同时成立，无需另取可数个非常一般条件。

**两个缺口现在有不同的精确检测意义。** 记 $\Delta=V-M_H^3$、$\eta=K_ZM_H^2$，以及

$$\delta_n=h^0(nH)-h^0(K_Z+nM_H),\qquad
\epsilon_n=h^0(nH)-h^0(nM_H).$$

乘子理想、局部赋值和独立曲面论证共同给

$$\boxed{\delta_2=0\Longleftrightarrow\operatorname{lct}(I)>2
\Longleftrightarrow I=\mathcal O_X\text{ 或其非空基底有限且局部 }I_p=(x,y,z^{k_p}).}$$

非空等号分支有

$$\sigma_H=2,\qquad \Delta=\sum_p k_p,\qquad
\eta=2\Delta,\qquad \mathcal J(I^n)=I^{\max(n-2,0)},\qquad
\delta_n=\Delta\binom n3.$$

这是对**实际原始理想**的分类，未断言非空情形一定能在实际最小 CY 上实现。一般情形还有

$$\delta_n=\binom n3\Delta+\binom n2\delta_2,\qquad
\delta_3=0\Longleftrightarrow |H|\text{ 自由}\Longleftrightarrow\epsilon_2=0.$$

因此二次伴随缺口为零仍可留下有限曲线型厚点，不能替代二次正规化检验。主证明见 [curvilinear-adjoint-equality.md](work/curvilinear-adjoint-equality.md)。[canonical-surface-defects.md](work/canonical-surface-defects.md) 给 $\Delta,\eta$ 的 canonical 固定曲线／点重数分解，并核查 $H$-平凡及 crepant 曲线不存在零代价漏项。

**正规化缺口的上同调项已确定。** 独立于上述新增 Du Val 输入，证明原移动部分满足 $H^2(Z,nM_H)=H^3(Z,nM_H)=0$，并得到

$$\boxed{\epsilon_n=\frac{n^3-n}{6}\Delta+
\frac{n^2+n}{4}\eta-h^1(Z,nM_H),\qquad h^1(Z,M_H)=\eta/2.}$$

正规第一像的 $R^2g_*\mathcal O_Z=0$，但尚未消除 $R^1g_*\mathcal O_Z$，因此不声称其有理奇点。历史完整环四次生成定理也不能把新增生成元放进第一正规化环。详见 [graded-normalization-cohomology.md](work/graded-normalization-cohomology.md)。

四份证明已交叉复核。[新算术证书](script/check_canonical_defects.py) 核对精确多项式、逐点主化与局部幂／乘子理想长度，见 [输出](output/canonical-defect-check.json)；它不认证继承的几何定理或任何 CY 实现。**本批次没有证明旧 quartic MMP 的 $\tau$ 下界、亚线性完整源端体积竞争类或统一 $V$ 上界。** 一次恢复仍返回 $H$；曲线型等号分支的 $2M_H+K_Z$ 返回 $2H$、体积 $8V$。

以下保留前四批次的历史计算。第四批次的 $\sigma_H\ge1/2$、两次典范修正和 $n\ge4$ 自由性仍是较弱输入下的有效结论，现已在明确附加的历史 Du Val 输入下加强。

## 第四批次：残余基点原样保留，源端恢复端点确定

续算日期：2026-10-29（UTC）；承接 [93e3eafae7b0](https://github.com/TheorySwampland/research-atlas-cache/commit/93e3eafae7b0b9da6469a7f53e4341e388274b61)。继续使用同一个实际最小选择子、$m\ge51$、reserve-21 点数与完整 $U=H^0(Q_m)$；所有 nonfibred smooth-flop 和采用输入的范围不变。

**新增残余基点已排除。** 在固定的原 $|H|$ 基点解消上，移动标记点的关联空间具有如下约束：任何新增基点分支只能依赖一个标记点，而且两端都支配源端。两端因而可同时落在单点 Seshadri 好集合；不要求二者独立。已有 $\epsilon(H;x)\ge V^{1/3}/3>m+5$，配合两点吹起上的 nef 凸组合与 Kawamata–Viehweg 消失，分离该标记点的 $m$ 阶消失条件和另一端的点值，产生矛盾。

所以在固定原基点主化之后，没有新增曲线、额外点或无限近条件。准确说，源端残余基理想与原 $|H|$ 基理想的**整闭包和所有除子赋值相同**，不声称未经整闭包的理想必然相等。两层 jets 与连通纤维进一步给

$$Y_U\simeq\operatorname{Bl}_{\mathcal P}Y_H,\qquad
\delta_{\rm res}=V-d_H.$$

这里 $Y_H$ 是原第一正规像，仍不能自动视为 crepant CY。完整证明见 [marked-tuple-base-preservation.md](work/marked-tuple-base-preservation.md)。

**环缺口与自由性已精确归约。** 对每个 $n\ge1$，上一批次的满射加强为同构

$$\boxed{S_{m,n}/B_{U,n}\simeq R_{H,n}/B_{H,n}.}$$

Kawamata 的一般成员 lc 定理，加上阈值大于 $3/2$ 时的一般成员光滑性和 Reider 的奇偶性排除，给出

$$\boxed{B_{U,2}=S_{m,2}\ \Longleftrightarrow\
B_{H,2}=R_{H,2}\ \Longleftrightarrow\ |H|\text{ 自由}
\ \Longleftrightarrow\ |Q_m|\text{ 自由}.}$$

这是二次**正规化空间**的检验，不是要求原乘法映射满射。目前未证明该二次缺口为零。对同一个非常一般点组，还证明 $|nQ_m|$ 与 $|nH|$ 对每个 $n\ge1$ 同时自由；因此实际 $|nQ_m|$ 对所有 $n\ge4$ 自由。这里先在原 CY 上使用 Liu，再由新证明转移。见 [quadratic-normalization-test.md](work/quadratic-normalization-test.md)。

**恢复成本不再含未知的新增残余项。** 原系统的 lc 基点约束给 $\sigma_H\ge1/2$，于是

$$\boxed{\sigma_{\rm res}=\sigma_H\ge\tfrac12,\qquad
\sigma_U=\tfrac2m,\qquad
\operatorname{vol}(K_W+tM)=t^3V-N\max\{tm-2,0\}^3\ (0<t\le\tfrac12).}$$

还有完整环等式 $R(W,M+2K_W)=R(T,Q_{m-4})$；卸除标记平面后，两次 canonical correction 恢复的正是 $R(X,H)$。一阶残余伴随缺陷现在准确为零，两层标记 adjoint jets 全部提升。

记 $\Delta=V-d_H$、$\eta=M_H^2K_Z$，其中 $Z\to X$ 是固定原基点解消。Riemann–Roch 与消失给所有 $n\ge1$ 的伴随缺陷

$$\delta_n=\frac{n^3-n}{6}\Delta-\frac{n^2-n}{4}\eta,\qquad
\eta\in2\mathbf Z_{\ge0},\quad \eta\le2\Delta<52V^{3/4}.$$

伴随缺陷与正规化环缺陷仍是不同对象。完整证明和独立的六阶余量阈值论证见 [uniform-residual-adjoint-recovery.md](work/uniform-residual-adjoint-recovery.md)。[算术证书](script/check_residual_geometry.py) 验证全部 $m\ge51$ 的余量及精确多项式恒等式；[输出](output/residual-geometry-check.json) 通过，几何论证未被机器形式化。

**剩余目标：** 原 $|H|$ 的基点／正规化缺口仍可能非零。即使消除它，标记点吹下仍补回 $Nm^3$，源端完整类仍是 $H$、体积仍是 $V$。本批次没有得到旧 quartic MMP 的 $\tau$ 下界、亚线性整源端竞争类或全局有界性。

## 第三批次：degree-one 的实际源端恢复

续算日期：2026-10-29（UTC）；承接已提交的 [4ddb6e59a523](https://github.com/TheorySwampland/research-atlas-cache/commit/4ddb6e59a523466f18d997c8f6d445ea82c1bfa5)。本批次没有另换任意双有理模型，而是继续使用同一个最小选择子、同一个 retained 点组和完整 $U$。

**先修正历史衔接的范围。** 删除二十点前的 $R_{\rm old}$ 与删除后的 $R_{\rm new}$ 是两个字段。上次结果强迫 $R_{\rm new}=\mathbf C(X)$，也使新的完整 generic canonical map 双有理；它没有排除旧 proper 字段。$5740V^{3/4}$ 的正规闭包预算要求新字段仍为四次，不能在新字段已变全后改贴到旧字段上。完整衔接、实际标记曲线、曲面数值相容性及两层 adjoint jet 障碍见 [degree-one-field-transition.md](work/degree-one-field-transition.md)。其中的无界数值数据明确未被几何实现，不是 CY 反例。

**实际收缩了第一正规像上的全部标记平面。** 设 $B$ 是当前双有理 $U$-第一正规像的超平面极化。完整 next jets 和连通纤维证明它在标记平面附近光滑；随后用逐次加平面的精确序列证明 $B+m\sum T_i$ 半丰富，不额外假定目标 $\mathbf Q$-Gorenstein。得到射影收缩和整 ample Cartier 类 $L$，满足

$$
L^3=B^3+Nm^3=V-\delta_{\rm res},\qquad
0\le\delta_{\rm res}=Q_m^3-B^3<26V^{3/4}.
$$

全部残余基点仍由明确的源端理想族保留。对应的光滑完整体积恢复端点为

$$
\sigma_{\rm before}=\min\{2/m,\sigma_{\rm res}\},\qquad
\sigma_{\rm after}=\sigma_{\rm res}.
$$

清理已知点条件准确补回 $Nm^3$，所以端点改善时，辅助极化体积已经回到 $V-O(V^{3/4})$。这不是旧 quartic MMP 的 $\tau$，也未产生更小的 CY 源端体积。详见 [degree-one-point-unloading.md](work/degree-one-point-unloading.md)。

**完整环给出原系统的新约束。** 令 $R_H$ 为 $H$ 的完整环，$B_H$ 为原 $|H|$ 第一像的正规化环，$S_m=R(Q_m)$ 为完整点环，$B_U$ 为当前第一 $U$-像的正规化环。完整 jets 的乘积给每个 $n\ge1$ 的满射

$$S_{m,n}/B_{U,n}\twoheadrightarrow R_{H,n}/B_{H,n}.$$

因此原第一像的体积缺口也有上界 $0\le V-d_H<26V^{3/4}$。结合 Liu 的 $|4H|$ 自由性定理，得到有限次数的充分条件

$$B_{U,4}=S_{m,4}\quad\Longrightarrow\quad |H|\text{ 自由}.$$

目前没有证明左侧等式；即使得到 $|H|$ 自由，也仍需额外论证才能界定 $V$。同一文稿证明了点环的每次 Hilbert 函数、精确 $4/3$ 恢复尺度，以及所有非负完整 adjunction 的源端 trace 仍为 $pH$。详见 [degree-one-section-rings.md](work/degree-one-section-rings.md)。

[精确算术脚本](script/check_degree_one_recovery.py) 以平移多项式正系数验证全部 $m\ge51$ 的新体积常数，并检查未实现的曲面数值相容数据；[输出](output/degree-one-recovery-check.json) 全部通过。三个新证明已交叉核查，仍待外部独立数学复核。源端残余缺口的消失、$\tau$ 的亚临界下界和新的亚线性整源端类均未得到。

## 第二批次：实际 retained quartic 分支排除

第二批次承接 [5c8e7612ae57](https://github.com/TheorySwampland/research-atlas-cache/commit/5c8e7612ae57256b47d1f196c4d3ff921aa6dafe)，沿标记点剩余三次因子推进；该批次日期为用户时区的 2026-10-28，结果已提交于 [4ddb6e59a523](https://github.com/TheorySwampland/research-atlas-cache/commit/4ddb6e59a523466f18d997c8f6d445ea82c1bfa5)。

完整新证明见 [marked-companion-volume-exclusion.md](work/marked-companion-volume-exclusion.md)。先证明一般三维判据：若 $h^0(H-D)\le1$ 对每个源端素除子成立，实际完整点系统 $U$ 满射到各点的 leading 和 next jets，且 $Q=\pi^*H-\sum_i m_iE_i$ nef，则

$$
\boxed{\deg\phi_U>1\ \Longrightarrow\
Q^3>\sum_i m_i^3,\quad\text{等价于}\quad H^3>2\sum_i m_i^3.}
$$

每个标记 Veronese 平面的额外 sheet 必须由实际残余基点的例外素除子提供。比较该素除子在光滑吹起中首次出现时的一般 ruling fibre／直线，证明其总基点系数至少为 $m_i$，而移动交数至少为 $m_i^2$，因此每点至少消耗 $m_i^3$。

对原构造的精确参数

$$
m=\lfloor V^{1/4}\rfloor\ge51,\qquad
N=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor-21,
$$

已有输入给 $N\ge27$、完整 jets 和 $Q_m$ nef-big；直接计算给

$$Q_m^3=V-Nm^3<26m^3<Nm^3.$$

故 $U$ 的比值字段已是 $\mathbf C(X)$。原 adjoint $A$ 包含 $U$，其字段也必须是全字段；指定的四次真子字段不可能发生。该结论不需要正规闭包为 general type，也不需要估计原来的 $\tau$。

辅助 cube 仅用于同一系统的精确基点损失比较，未被当成新的 CY 源端最小体积；也未循环使用 $V^{3/4}$ 的 Chern、Hodge 或 canonical-cover 估计。

## 第一批次结果（保留条件计算）

以下是本次排除证明的历史背景；这里的假想无界 quartic 序列，在上述精确高体积 retained 构造中已经被本次结果排除。一般整 big 提取与精确恢复端点仍保留其各自适用范围。

1. **起点的准确范围。** $V=\mu_{\mathrm{mov}}$ 是实际完整体积的整最小值；$c_2H$ 在选择子的光滑 nef 模型计算。排除 fibred smooth flop 与 Hodge 和不超过 $42$ 的分支后，$V\ge27^4$ 给 $c_2H<48V^{3/4}$；$V\ge168^4$ 给 $h^{1,1}+h^{2,1}<36\,243\,581\,184V^{3/4}$。详见 [假设审核](work/assumption-audit.md)。
2. **另一实际源端除子。** 对原源端任何整 big 除子 $N$，统一整数 $m_{\mathrm{CY}}$ 使 $P_N=\operatorname{Mov}|m_{\mathrm{CY}}N|$ 成为整大可动除子，并有 $\operatorname{vol}(P_N)\le m_{\mathrm{CY}}^3\operatorname{vol}(N)$。对真正正规闭包的约化分歧 $B$，设 $t=\operatorname{lct}(X,B)$，则
   $$V\le\operatorname{vol}_X(P_B)\le8m_{\mathrm{CY}}^3t^{-3}b<45920m_{\mathrm{CY}}^3t^{-3}V^{3/4}.$$
   此处 $b=\operatorname{vol}(\mathscr L)/[\mathscr L:\mathbf C(X)]$。没有把辅助模型的 cube 当作源端体积。详见 [源端分歧恢复](work/source-branch-recovery.md)。
3. **具体必要奇性。** 实际四次分支若 $V\to\infty$，必有 $t=O(V^{-1/12})$，并在全有限光滑映射区域之外存在 $\operatorname{mult}_xB\gtrsim V^{1/12}$。因此只需在该坏区域证明 $\operatorname{mult}_xB\le CV^\gamma$、$\gamma<1/12$，就能关闭这个分支；该上界仍待证明。
4. **实际最小性强迫基点损失。** 四次惯性与目标预算给可见分歧 degree 小于 $130V^{3/4}$；最小性给源端交数至少 $V/m_{\mathrm{CY}}$。差额精确分解为
   $$\sum_i a_i^2\operatorname{mult}_{q_i}(B)+\mathfrak D_{\mathrm{rest}}\ge V/m_{\mathrm{CY}}-130V^{3/4},\qquad\mathfrak D_{\mathrm{rest}}\ge0.$$
   因而标记点重数必须达到 $V^{1/4}$ 量级，或其余基点带来线性的交损失。额外两阶 jet 满射给每个标记点例外赋值 $e=f=1$，定位出剩余三次因子。详见 [实际基点损失](work/branch-base-defect.md)。
5. **精确恢复端点。** 对旧 norm 源端类，定义了与进一步解消无关的 $\sigma_{\mathrm{sm}}$，证明其同时是完整环和完整体积恢复的精确端点，并在已构造的 point cleanup 下单调。固定 quotient 的另一个精确参数 $\sigma_{\mathrm q}$ 则满足 $\tau\le\sigma_{\mathrm q}$；两者未混同。详见 [内在恢复阈值](work/intrinsic-recovery-threshold.md)。

## 验证与下一步

本轮交叉检查了伴随赋值是否出现在实际主化模型上、源端素除子的原子性排除、标记平面的保持、首次出现的基点阶数及后续有效扣除的符号。[精确算术脚本](script/check_marked_companion_budget.py) 用平移后的多项式非负系数验证全部 $m\ge51$ 的常数，结果见 [marked-companion-check.json](output/marked-companion-check.json)。几何证明未被机器形式化。

第六批次将曲线型等号分支的剩余正规化上同调集中到有限不变量 $\lambda$，并识别实际三次损失为 $\Delta$。下一步仍须控制正的 $\delta_2$，或进一步排除／约束 $\Delta,\lambda$；源端路线则必须识别真正不同于 $pH$ 的整 big 类。高次负伴随只有跨过本批必要尺度后才可能出现源固定除子，此后仍须重新计算其完整体积与恢复阈值。即使证明 $|H|$ 自由，也尚无统一 $V$ 界。较早点数的旧 proper 字段另需自己的完整预算，不能借用已被排除的新 quartic 分支。原 [有限置换检查](script/check_quartic_inertia.py) 和 [历史障碍](work/recovery-barriers.md) 作为历史记录保留。

## 目前不能声称的结论

尚未证明原相对 MMP 的 $\tau\ge aV^{-\gamma}$，也尚未无条件构造体积小于 $CV^\theta$、$\theta<1$ 的源端整大可动除子。这些结论对排除本次具体 quartic 分支已非必需，但全局恢复问题仍在；第一批次的 $t$ 比较仍不能称为对 $\tau$ 的已证控制。

本次实际四次分支排除不等于全局分支穷尽。统一 Hodge 上界、双有理有界性、所有光滑模型的变形有限性均未在本次推出，分别需要相应的全局论证。

完整综合与下一步见 [结果](output/result.md)；版本、原始定理和证据地位见 [来源](SOURCES.md)。

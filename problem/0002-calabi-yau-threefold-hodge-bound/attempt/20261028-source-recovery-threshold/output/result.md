# 源端恢复：半典范 ACM 模与椭圆曲线的全阶 jet 约束

更新日期：2026-10-30（UTC）。第十批次建立完整纤维的源端识别、相对半典范消失与精确 ACM 模；在约化光滑椭圆见证子分支中，将高阶 jet 代价降至二次，并证明完整环的三次射影正规性。新稿经内部交叉核查，历史输入及新推论仍待外部独立数学复核。**尚未得到统一体积或原题全局 Hodge 上界。**

本尝试为 CY3 #2 的 20261028-source-recovery-threshold。参考仓库固定于 535f63be490220aa2c32d32dcb444323f30d7892。完整版本与证据地位见 [SOURCES.md](../SOURCES.md)。

## 当前结果：第十批次

续算日期：2026-10-30（UTC；对应此前 America/Los_Angeles 记录的 2026-10-29）；承接 [0a0d7f1ac5a3](https://github.com/TheorySwampland/research-atlas-cache/commit/0a0d7f1ac5a367f9f1e647d6b3961bd53126953d)。本批仍在实际 nonfibred smooth-flop 最小选择子、有限曲线型基底与已证 small ordinary graph 的范围；完整假设见 [assumption-audit.md](../work/assumption-audit.md) 及三份新稿。内部输入的 pending-review 地位不变。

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

约化基底时，它是线性平面上 $\mathcal O(-1)$ 之和的 Artin 商；$T$ 端完整纤维泛点约化，故 $\mathcal R_y$ 的最小生成元数等于约化纤维的算术亏格。亏格零等价于该点缺陷为零，亏格不能替代缺陷长度。完整纤维循环另有 $\sum m_i e_i\le\sum_{p:y\in\Pi_p}k_p$。见 [half-canonical-first-image-module.md](../work/half-canonical-first-image-module.md)。

**光滑椭圆见证把高阶 jet 损失从三次改为二次。** 历史上已知 $V\ge730,r\ge228$ 时每个基点有度一曲线见证；这不保证它光滑椭圆。新证明在约化基点、有光滑椭圆见证、$r\ge10$ 时，用实际一阶法向 jets 和完整 $I_C^2$ 邻域排除不稳定法丛，得到 $N_{C/X}$ 半稳定且无截面。随后对每个 $j$ 证明

$$W_j=H^0(HI^{j+1})\subset H^0(HI_C^j),\qquad
\text{第 }j\text{ 阶法向首项}\in H^0(C,\operatorname{Sym}^jN_{C/X}^*).$$

同一曲线进入每个适用的高阶乘子理想支持。如果全部基点均约化并各有光滑椭圆见证，则

$$\boxed{\dim W_j\ge r-\Delta(j^2+2j).}$$

因此当 $r/\Delta\ge36$，可取平方根规模的 $j$，将已有实际源曲线次数预算改进为 $\sum H C_i\le24\Delta$。混合基点类型则保留逐点混合预算；未用此代替源端除子体积。另证明不可分解半稳定法丛排除所有这些残余 lc 边界；约化点处 $j=3$ 若 lc，则必须是非平凡三阶挠线丛的分裂型 $P\oplus P^{-1}$，且实际首项两个纯立方系数皆非零。这些只是 lc 必要条件。见 [elliptic-witness-jet-budget.md](../work/elliptic-witness-jet-budget.md)。

**完整环的三次正规生成与符号平方障碍。** 实际有限基底乘法给

$$R_3R_n=R_{n+3}\quad(n\ge2),$$

故 $3A$ 射影正规；历史已有 $3A$ very ample 与 $6A$ 射影正规，新增的是三次正规生成及 residue-module 的准确生成元描述。对实际加权表示 $R=P/I$，记 $D=P/I^{(2)}$，厚点的三个剩余微分提升代价分别是

$$H^3_{\mathfrak n}(D)_3,\qquad H^2_{\mathfrak n}(D)_4,\qquad H^1_{\mathfrak n}(D)_5.$$

最后一项不是 conormal kernel $I^{(2)}/I^2$。三项全部为零再加 $T_R^1(-2)=0$，才给 $\Delta=s$；尚未证明该消失，即使成立也只排除厚点。见 [cubic-normality-symbolic-defects.md](../work/cubic-normality-symbolic-defects.md)。并已在上批 [cone-differential-window.md](../work/cone-differential-window.md) 补记历史归属：$T_R^1,T_R^2$ 对偶与 Euler splitting 已有，新增窗口是 $T_R^3,T_R^4$ 及其实际应用。

三稿经交叉审查和根端复核；[精确算术脚本](../script/check_module_jet_budget.py) 与 [输出](module-jet-budget-check.json) 核对 Hilbert 分子、jet 多项式、平方根选择及对偶指标，不认证几何。**仍未消除非空基底、证明旧 proper-quartic MMP 的 $\tau$ 下界，或构造同一 CY flop 类内完整体积 $O(V^\theta)$、$\theta<1$ 的实际整大可动除子；统一 $V$/Hodge／双有理有界性和所有光滑模型的变形有限性仍分别开放。**

下一步优先研究半典范模的实际乘法及平面 Artin 缺陷能否控制恢复代价；在椭圆子分支继续处理存活的分裂挠率型、非光滑见证及 $H$-null 附件；完整环路线则须直接控制上述三个实际符号加厚缺陷，不能用形式上的高次切片平移替代提升。

以下保留前九批次记录。

## 第九批次结果（历史记录）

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

$m\ge2964$ 是 $j=3$ 系统至少二维的一个充分范围；结论本身只需实际维数条件。见 [high-jet-source-curves.md](../work/high-jet-source-curves.md)。

**lc 临界边界只能落在极端缺陷值。** 若某个实际 $G_j\in|L-jE|$ 满足 $(\mathcal X,(2/j)G_j)$ lc，则经 small morphism 推下的是 $K_Y+\Gamma_j$ 为 $\mathbf Q$-Cartier 的 lc 对，不预设 $K_Y$ 为 $\mathbf Q$-Cartier。Fujino 的 ample 消失给

$$\lambda=\Delta,\qquad h^1(Z,nM)=\Delta\ (n\ge1),\qquad
\operatorname{reg}(\nu_*\mathcal O_Y)=4.$$

因此 $\lambda\ne\Delta$ 时所有这种实际残余边界都严格不 lc；没有证明存在 lc 边界，亦未把该 lct 等同于旧恢复阈值 $\tau$。

**小收缩与 nef 失败各自给真实源曲线。** 普通基底吹起上一个约化纯一维收缩纤维下降为原 CY 源端中的曲线，其一次截面限制秩为一，次数等于与原基底的交长度，因而不超过 $\Delta$。另在 $V>27\Delta$ 时，$P-3F$ 不能 nef，否则 KV 消失与 $h^1(M)=\Delta$ 矛盾；所得同一源曲线满足 $q\le H\cdot C<3q$，并固定于所有非零 $W_j$（$j\ge2$）。只有等号 $H\cdot C=q$ 才说明它被第一映射收缩，不能把 $\Delta$ 的小纤维预算擅加到所有此类曲线上。见 [small-fiber-source-curves.md](../work/small-fiber-source-curves.md)。

**厚点提升窗口现在有精确微分含义。** 令 $T$ 为完整 CY ample 模型、$R$ 为其完整环，与第一正规像 $Y$ 区分。Gorenstein 维数四、$a(R)=0$、穿孔 lci 和分次局部对偶给

$$\Delta-s\le h^2(T,\Omega_T(2A))+3h^1(T,\Omega_T(3A))
+3\dim\operatorname{coker}\Gamma_4+\dim H^0_{\mathfrak m}(\Omega_R)_5,$$

其中 $\Gamma_4$ 是 $R_1\otimes R_3\oplus\bigwedge^2R_2$ 的混合 Gaussian 映射。实际曲线型分支中，其像生成 $\Omega_T(4A)$ 这个层，但尚未证明全局截面映射满射。最后一项是权五顶点微分挠率，需要保留真正的 Kähler 关系。额外采用原 orbifold HN／完整锥消失时只去掉第一项；其他三项均未消失。见 [cone-differential-window.md](../work/cone-differential-window.md)。

三份新稿完成内部交叉审查；[算术脚本](../script/check_source_curve_budget.py) 和 [输出](source-curve-budget-check.json) 核对 4 个精确恒等式、2 个全范围 cutoff、7 个 Euler 权数计算和四项对偶窗口，不认证几何。**尚未排除非空基底、得到旧 $\tau$ 的亚临界下界或构造实际亚线性完整体积竞争类；统一 $V$/Hodge／双有理有界性与所有光滑模型的变形有限性仍分别开放。**

## 接下来真正需要补的论证

1. 控制实际 \(W_j\) 的首项映射或固定源曲线：若在允许的阶数找到一个原基点，其约化例外平面首项无公共零点，即可排除这个非空有限曲线型分支。现有长度预算本身不证明这种生成。
2. 将小纤维的源曲线等式 \(H[D_y]=\ell(B_0\cap D_y)\) 与实际限制秩、曲线邻域结合。基底厚度、非约化纤维及 formal 上同调仍可能承载缺陷；目前不能从约化纤维的次数或 genus 界推出 \(\lambda=0\)。
3. 研究 \(\Gamma_4\) 的全局余核、真正 Kähler 关系后的权五顶点挠率，以及 \(H^1(T,\Omega_T(3A))\)。已有层生成和负切向消失不足以去掉它们；即使全部去掉，厚点预算至多先给 \(\Delta=s\)，仍须排除约化基点。
4. 保留源端恢复的最终检验：任何新构造必须给同一 CY flop 类的实际整大可动除子及其完整体积，或给旧 proper-quartic \(\tau\) 的亚临界下界。上述曲线结论尚未完成这一步。

单一 retained 四次分支的闭合、仍存的 earlier proper fields、全局 Hodge／双有理有界性，以及所有光滑模型的变形有限性继续分别处理。以下仅保存旧批次历史结论。

## 第八批次结果（历史）

承接 [05e069caf797](https://github.com/TheorySwampland/research-atlas-cache/commit/05e069caf7972ee1ff5c9bcd760f80cfbe5c41dc)。继续使用已经审计的实际最小选择子

$$V=H^3=\mu_{\rm mov}(X),\quad r=V/6+c_2(X)H/12,\quad
d=M^3,\quad\Delta=V-d<26m^3,\quad m=\lfloor V^{1/4}\rfloor.$$

一般图层结论只需正规双有理图与两端极化。应用到原 CY 选择子时，保留非纤维化 smooth-flop、原子性及既定小 ample 模型范围。有限曲线型分支仍保留其分类所需的内部 Du Val／自由双倍输入；完整锥消失另外依赖已单列的 orbifold HN 与 cotangent bridge。

### 1. 每个连通 Rees 配置都必须有保留下来的曲面

在原基理想的正规吹起 $\beta:\mathcal B\to T$ 上，$P=\beta^*A=M+F$、$M=b^*B$。有限图态射 $(\beta,b)$ 使 $P$ 及 $F$ 相对 $b$ ample。令

$$\mathcal H=\bigcup_{\dim b(E_i)=2}b(E_i).$$

在 $Y\setminus\mathcal H$ 上，整个 Cartier $F$ 既有效、例外又相对 nef，负性引理迫使它为零。于是 $P=M$；相对 ample 与从基底拉回的性质合在一起排除正维纤维。因此

$$\boxed{b^{-1}(Y\setminus\mathcal H)\simeq Y\setminus\mathcal H,\qquad
b(\operatorname{Supp}F)=\mathcal H.}$$

将 $F$ 按其支持的连通分量分解，每一块仍是 Cartier。若某块全部被收缩，同一负性论证给矛盾。因此每个连通配置含 surviving prime。结合上一批的源素因子排除，单 Rees prime 的连通配置使 $b$ small；实际约化整 regular-immersion 曲线基底也满足这一条件。任意参数理想或非约化 lci 基底并没有被断言只有一个 Rees prime。

vanishing kernel 只需限制到 surviving 分量，故

$$\dim W_F\ge r-3\alpha,\qquad\alpha=FM^2.$$

旧混合 Hodge 不等式给 $\alpha\ge\sqrt{Vd}-d$。用于剩余被收缩 Rees 分量的独立预算后，

$$\boxed{\Delta_{\rm exc}\le\Delta-\alpha
\le V-\sqrt{Vd}
=\frac{\Delta}{1+\sqrt{d/V}}.}$$

所有剩余例外素因子的数量也不超过这个整数预算。在原无界残余中它是 $(1/2+o(1))\Delta$。以上无需 Du Val、目标 Q-Gorenstein 或分量各自为 Cartier；也没有把 $W_F$ 视为新的源类，其源端 trace 仍是 $H$。见 [完整证明](../work/rees-support-localization.md)。

### 2. 实际 jet 空间给线性缺陷界，稳定次数变得有效

有限曲线型分支 $I_p=(x,y,z^{k_p})$ 中，$\Delta=\sum k_p$。在选定的 crepant 主化上 $K_Z=2F$；对一般 $S\in|M|$ 记 $\ell=M|_S,\ J=F|_S$，有

$$K_S=\ell+2J,\qquad\ell^2=d,\quad\ell J=\Delta,\quad J^2=-\Delta.$$

新论证使用实际源端 $W_j=H^0(X,H I^{j+1})$，而不只使用 reduced exceptional planes。长度预算给

$$\dim W_j\ge r-\left(\binom{j+3}{3}-1\right)\Delta.$$

当 $\dim W_j\ge2$ 时，原子性排除其固定源素因子；一般 $H$ 曲面不含其有限个固定曲线分量。在该曲面上，非例外曲线由适当截面的有效性给非负交数，例外曲线由 $L|_{\mathbf P^2}=\mathcal O(1)$、$E|_{\mathbf P^2}=\mathcal O(-1)$ 给非负交数。因此

$$\boxed{\ell-jJ\text{ nef},\qquad
(\ell-jJ)^2=d-j(j+2)\Delta.}$$

取 $j=1$ 已在 $r-3\Delta\ge2,\ d>3\Delta$ 下给 $\lambda\le4\Delta$，不再含 $k_*^2$。取 $j=2$，在

$$r-9\Delta\ge2,\qquad d>8\Delta$$

下有 $H^i(S,n\ell)=0$ 对 $i>0,n\ge2$。于是 $h^1(Z,nM)$ 从 $n=1$ 起不增，起值为 $\Delta$，故 $\lambda\le\Delta$。

要控制稳定次数，还需排除正值平台。一般目标超平面避开有限缺陷集，其推前层由上述消失成为 4-regular。若某次正一阶上同调从 $n-1$ 到 $n$（$n\ge4$）不降，则限制截面满射；4-regular 乘法将满射传到所有更高次数，违反 Serre 最终消失。因此正值每步至少降一，得到：

| 条件 | $\lambda$ 上界 | 明确稳定次数 $h^1(Z,nM)=\lambda$ | 第一像层正则性 |
| --- | --- | --- | --- |
| $r-3\Delta\ge2,\ d>3\Delta$；$m\ge468$ 足够 | $4\Delta$ | $n\ge3+4\Delta-\lambda$ | $\operatorname{reg}(\nu_*\mathcal O_Y)\le4+4\Delta-\lambda$ |
| $r-9\Delta\ge2,\ d>8\Delta$；$m\ge1404$ 足够 | $\Delta$ | $n\ge3+\Delta-\lambda$ | $\operatorname{reg}(\nu_*\mathcal O_Y)\le4+\Delta-\lambda$ |

第二行还有 $h^1(Z,nM)=\lambda+h^1(Y,nB)$ 对所有 $n\ge1$，以及 $3\Delta\le\epsilon_2\le4\Delta-\lambda$。令 $N=\Delta+3$，可从单一次数读取

$$\lambda=\Delta\binom{N+2}{3}-\epsilon_N.$$

这使既有 $\lambda=0\iff Y$ rational $\iff Y$ CM 的判据可在明确次数核查；它没有证明判据必成立，也不等价于基底为空。没有用新 $\epsilon_2$ 界循环重估原 $\Delta$。见 [完整证明](../work/jet-nef-effective-stabilization.md)。

### 3. 高阶 residual 除子的 klt 恢复捷径被实际非消失阻断

同一非空分支中，任何存在的 $G_j\in|L-jE|$、$j>2$ 都满足

$$\boxed{\operatorname{lct}_{\mathcal X}(G_j)\le2/j.}$$

因为若 $(\mathcal X,(2/j)G_j)$ klt，则 $K_{\mathcal X}+(2/j)G_j\sim_{\mathbf Q}(2/j)L$，而剩余 $(1-2/j)L$ nef-big，KV 会迫使 $H^1(\mathcal X,L)=0$，与实际 $\Delta>0$ 矛盾。

在光滑 $Z$ 上令 $N_j$ 为相应 multiplier ideal 定义的非 klt 子概形。Nadel 给

$$H^1(N_j,M|_{N_j})\simeq H^1(Z,M),\qquad
h^1(N_j,M|_{N_j})=\Delta.$$

因此其支持正维。精确相对推前还保留 $R^1g_*\mathcal O_{N_j}=R^1g_*\mathcal O_Z$；若 $N_j$ 的第一像是有限集，必有 $\lambda=\Delta$。若 $\lambda<\Delta$，非 klt 支持的第一像必须正维。没有未经核查便将解消上的正维支持推成目标上的正维支持。

该 lct 是当前实际 residual 除子的阈值，区别于原基理想的 $2+1/k_*$、普通 discrepancy 恢复参数及旧 proper-quartic MMP 的 $\tau$。本结果没有给出 $\tau$ 的下界。

### 4. 厚点强迫实际切片变形，但完整环提升有低权代价

令 $R$ 为完整 CY 源 section ring，$S=R/(s_1,s_2,s_3)$ 为三一般线性正则切片，$s=\#\operatorname{Supp}B$。在实际有限代数 $D=\mathcal O(B)\oplus\mathbf C^d$ 中，既有迹计算给

$$S_n=F_nt^n,\quad F_1=(0,U),\quad
F_2=\mathcal O(B)\oplus U^\perp,\quad
F_3=\ker\operatorname{Tr},\quad F_n=D\ (n\ge4).$$

新构造先对有限 Frobenius 代数的一阶乘法作保持单位的基变换，使修正的迹为零，再用权二参数在整个 $S$ 上定义乘法。它逐项满足低次闭合，在 punctured base orbit 的局部化留下独立的 Jacobian 类。因此

$$\boxed{\bigoplus_p\mathbf C[z_p]/(z_p^{k_p-1})
\hookrightarrow T_S^1(-2),\qquad
\dim T_S^1(-2)\ge\Delta-s.}$$

每个 $k_p\ge2$ 的点还至少有一个全阶、有限生成的 flat 切片变形。这里变形的是实际三线性切片；没有从任意 Artin 商直接宣称完整 $R$ 的变形存在。

正则商的余切三角及三列 Koszul 谱序列给

$$\Delta-s\le
\dim T_R^1(-2)+3\dim T_R^2(-3)
+3\dim T_R^3(-4)+\dim T_R^4(-5).$$

若额外采用此前注明的完整锥消失 $T_R^1(-2)=0$，第一个项删除，仍必须保留后三项；没有退化或直接分裂假设。此窗口不同于历史 $T_R^2(-m)=0$ 的 $m\ge7$ 范围。该显式乘法构造也不能简单将参数改成权 $\ge3$，因为两次基底支撑的二次乘积将落入零空间。见 [完整构造与提升边界](../work/curvilinear-slice-lifting.md)。

### 5. 验证与下一步

三份新证明已独立交叉核查。原始负性、Nadel、正则性乘法及余切三角文献均直接读取；历史文件固定版本与 SHA 已补入 [来源](../SOURCES.md) 和 [provenance](provenance.json)。[新脚本](../script/check_jet_stabilization.py) 给 11 个精确恒等式、4 个全参数非负系数证书及 Koszul 指标核查，见 [输出](jet-stabilization-check.json)。这些核验不认证几何、历史待复核输入或任何实际非空基底 CY 的存在。

剩余目标更加具体：一般基底需处理包含 surviving 曲面的混合 Rees 配置；有限曲线型分支需控制非 klt 恢复中心、消除 $\Delta$ 或约束上述低权高阶余切窗口。即使后三项同时消失，也只会迫使所有基点约化，不使基底为空。

**原题缺口仍在：** 没有证明旧 $\tau\ge aV^{-\gamma}$（$\gamma<1/12$），没有构造同一 CY flop 类内完整体积 $CV^\theta$（$\theta<1$）的整大可动除子，也没有统一控制 $V$。单一分支闭合、全局 Hodge／双有理有界性及所有光滑模型的变形有限性仍严格区分。以下前七批次为历史记录，其中“无统一稳定次数”是本批之前的状态。

## 历史结果：第七批次

承接 [08e391ee27ea](https://github.com/TheorySwampland/research-atlas-cache/commit/08e391ee27eafd8b429f3419099c33a79a4f1fee)。仍使用实际最小选择子

$$V=H^3=\mu_{\rm mov}(X),\qquad
r=h^0(X,H)=V/6+c_2(X)H/12,\qquad
\Delta=V-M^3<26m^3,\quad m=\lfloor V^{1/4}\rfloor.$$

源端是已审计的 nonfibred smooth-flop 残余；完整 CY ample 模型 $f:X\to T$ 从 $V\ge168^4$ 的既定范围取得。以下一般第一像结论不增加 Du Val 输入；有限曲线型结论仍保留该分类所需的自由双倍／内部 Du Val 依赖。

### 1. 一般基底的例外像只占次线性截面维数

令 $\beta:\mathcal B=\operatorname{Norm}\operatorname{Bl}_{\mathfrak b_A}T\to T$ 是实际原基理想的正规吹起，$P=\beta^*A=M+F$，$F=\sum b_iE_i$。$M$ 定义到第一正规像 $b:\mathcal B\to Y$ 的双有理态射。正规图的乘积态射 $(\beta,b):\mathcal B\to T\times Y$ **有限**，无需断言闭嵌入或 $\mathcal B$ 光滑、canonical、CM。

每个 $E_i$ 的 $b$-像维数只能是一或二。定义

$$e_i=PME_i+M^2E_i.$$

若像是曲面，$M^2E_i\ge1$；若像是曲线，$\beta(E_i)=C_i$ 也必须是曲线，并有有限对应 $E_i\to C_i\times D_i$，所以

$$PME_i=\nu_i(A\cdot C_i)(B\cdot D_i)\ge1.$$

因此完整缺口精确分配为正整数预算

$$\boxed{\Delta=\sum b_i e_i,\qquad e_i\in\mathbf Z_{>0},\qquad
\#\{E_i\}\le\sum b_i\le\Delta.}$$

非退化像的次数—张成空间界进一步给

$$\operatorname{rank}\left[R_1\to\bigoplus_iH^0(E_i,M)\right]
\le\sum_i(e_i+\dim b(E_i))\le3\Delta.$$

其核 $W$ 是实际源截面空间，$\dim W\ge r-3\Delta$，全部截面同时消失于所有例外像。若有非 $\beta$-例外的素因子 $D$ 被 $b$ 收缩，一般收缩曲线满足 $M C=0$、$F C=P C>0$，故 $b(D)\subset b(F)$。于是 $W$ 的截面共同含有 $D$ 的实际源素因子；只要 $\dim W\ge2$ 就违反截面原子性。

整数缺口给

$$\boxed{r-3\Delta\ge\frac{m^3(m-468)}6+3.}$$

故 $m\ge468$ 时，**第一完整 $H$-映射不收缩源素因子**。正规图到第一像的纤维至多一维，但仍可能有源例外曲面映到曲线；不能推广上一批有限曲线型分支的 smallness。剩余除子收缩的像曲线有 $\mathbf P^1$ 正规化：源基曲线一般点上的二维 regular-local 理想主化提供几何有理纤维，有限乘积对应迫使目标曲线有理。这里有理的是像曲线，不是另一投影的收缩纤维，故没有自动的 $R^1$ 消失。

即使对核 $W$ 再主化，它只要有两个截面，源端 trace 仍是 $H$。在 $\dim W\ge6$ 的既定 $s(X)>42$ 范围内可证明其像三维，但新移动 cube 仍至少为 $r-3\Delta-3=V/6-O(V^{3/4})$。没有循环重用缺口估计，也没有源端体积下降。完整证明见 [general-first-image-contraction.md](../work/general-first-image-contraction.md)。

### 2. 孤立上同调缺陷受到最大基点厚度控制

在实际有限曲线型分支，原理想局部为 $(x,y,z^{k_p})$，普通吹起 $\mathcal X$ 已是 canonical Gorenstein，$K_{\mathcal X}=2E$，且 $\mathcal X\to Y$ small。沿用显式 crepant 主化 $q:Z\to\mathcal X$。在一般光滑 $S\in|M|$ 上设 $\ell=M|_S$、$J=q^*E|_S$，则

$$K_S=\ell+2J,\qquad
\ell^2=d=V-\Delta,\quad \ell J=\Delta,\quad J^2=-\Delta.$$

先逐点使用包含例外 raw plane 的实际超平面，得到 $k_p\ell-J_p$ nef；和为 $\Delta\ell-J$。当 $d\ge4$ 时其平方为正。KV 消失使 $h^1(Z,nM)$ 从 $2\Delta$ 起不增。结合此前

$$h^1(Z,nM)\le n^2\Delta,\qquad
h^1(Z,nM)=\lambda\quad(n\gg0),$$

给出 $\lambda\le4\Delta^3$。

更强地，令 $k_*=\max k_p$，$\Lambda$ 是全部例外 raw planes 的共同线性张成空间。如果 $\operatorname{codim}\Lambda\ge2$，所有位于其逆像中的额外源素因子均被原子性排除；一般 $S$ 不包含剩余有限个固定曲线分量。通过一个包含 $\Lambda$ 的超平面 $G$，有 $k_*G-E\ge0$ 且为 Cartier，故

$$D_*=k_*\ell-J\ \text{nef},\qquad
D_*^2=k_*^2d-(2k_*+1)\Delta.$$

平方为正时，同一论证从 $2k_*$ 起给单调性，因而

$$\boxed{\lambda\le4k_*^2\Delta.}$$

$m\ge468$ 统一满足这两个条件：余维至少 $r-3\Delta\ge3$，且 $d>3\Delta$。约化有限基底于是满足 $\lambda\le4\Delta$；单个厚点时恢复 $4\Delta^3$。证明允许 raw planes 重合及正规化逆像中的额外曲线，没有误将约化平面当成 Cartier 除子。

另写出精确序列

$$0\to\mathcal O_Y\to\omega_Y
\to b_*\mathcal O_{2E}(2E)
\to R^1b_*\mathcal O_{\mathcal X}\to0.$$

中间例外层全局无上同调，并不迫使右端为零；不能把层满射直接升级为全局截面满射。新的界也不给统一稳定次数。见 [curvilinear-cohomology-budget.md](../work/curvilinear-cohomology-budget.md)。

### 3. 有理正规曲线残余导致真正的源素因子矛盾

这一核心结论只需光滑射影三维簇、$H^1(\mathcal O_X)=0$、完整双有理移动系统和截面原子性，不需要 $K_X=0$、nef $H$、curvilinear 或 Du Val。若 $r\ge9,d\ge2r-7$，一般余维三残余 $\Gamma$ 不在有理正规曲线上。

关键是固定主化上的 Koszul 序列；$H^1(\mathcal O_Z)=H^2(-M)=0$ 使所有 $\Gamma$ 的 quadrics 提升为整个第一像的 quadrics，不需要错误的 $H^1(M)=0$。若 $\Gamma$ 落在有理正规曲线上，固定二次包络的一般截面就是这条曲线。于是原三维像包含于次数 $r-4$ 的四维最小次数簇。$r\ge9$ 排除线性空间、quadric 和四维 Veronese cone，剩下 rational normal scroll。其一般 $\mathbf P^3$ ruling 切出实际源素因子 $D$，而 $r-4$ 个独立超平面截面共同含 $D$，违反原子性。

现有低 Chern 预算在 $V^{1/4}\ge51$ 已给更强的 $d\ge2r-5$。有限曲线型分支再结合明确记录待复核的完整环 parameter-base detector，且 $a=r-3>\Delta$，得到 $\ker c_3=0$；后一个不等式在 $V^{1/4}\ge157$ 已满足。此检测器路线排除具有非零初始切向量的实际三次权 graded extension，但本身不证明全部 $T_R^1(-3)$ 消失。见 [atomic-quadric-hull.md](../work/atomic-quadric-hull.md)。

### 4. 更大历史输入包已有完整负权消失的数值后果

单独复核历史完整锥判据

$$c<w\delta-\delta^2/V\Longrightarrow T_R^1(-w)=0,\qquad
\delta=r-3,\quad w\ge1.$$

它使用额外的 orbifold HN 论证和 full-cone cotangent bridge，两项都仍待独立复核。这里 $R$ 是**完整 CY ample 模型的 section ring**，不是第一像的正规化环。正素因子次数 floor 本身不要求 $V\ge137$ 或 $c\le2V+24$；那是原文后续 weight-seven 应用的范围，已在新审计中区分。

代入 $c<48V^{3/4}-36$ 的精确算式给：

| 数值条件 | 额外历史输入下的结论 |
| --- | --- |
| $V^{1/4}\ge136$ | $T_R^1(-w)=0$ 对所有 $w\ge2$ |
| $V^{1/4}\ge327$ | $T_R^1(-w)=0$ 对所有 $w\ge1$ |

所需 crepant lci CY ample 模型仍必须存在；当前已审计的小模型范围是 $V\ge168^4$。因此 136 不是较低体积小模型构造定理。以上是历史判据的数值特化；在该更大输入包下，当前三次权消失比第 3 节的检测器结论更强，不能将后者冒称为所有历史方法都尚未得到的新消失结论。独立的新内容是第 3 节的实际源素因子机制。见 [low-chern-cone-cutoff.md](../work/low-chern-cone-cutoff.md)。

### 5. 验证、接续方向与原题缺口

四份证明和数值特化已交叉核查。[精确算术脚本](../script/check_first_image.py) 用标准 Python 有理系数多项式验证 15 个恒等式、12 个全参数非负系数证书，见 [输出](first-image-check.json)；没有用有限样例扫描代替一般证明，也没有将几何输入机器认证。

下一步应处理剩余源例外曲面到有理曲线的实际收缩、非零 $\Delta$ 及基点最大厚度，而非重复从辅助小 cube 恢复相同的 $H$。在有限曲线型分支，即使控制了 $\lambda$，也没有使原基底消失；即使原系统自由，完整源体积仍是 $V$。若从负权消失导出体积矛盾，还缺一个独立的、确实迫使相关延拓存在的定理，现有论证没有提供它。

**距离 CY3 #2 的缺口保持明确：** 未得到旧 quartic MMP 参数 $\tau\ge aV^{-\gamma}$（$\gamma<1/12$），未构造同一实际 CY flop 类内完整体积 $CV^\theta$（$\theta<1$）的整大可动竞争类，也未统一控制 $V$。单个分支或构型排除、全局 Hodge／双有理有界性、所有光滑模型的变形有限性仍是不同层次的命题。以下保留此前六批次的证明摘要作为历史记录。

## 历史结果：第六批次

承接 [687f9ff1b52b](https://github.com/TheorySwampland/research-atlas-cache/commit/687f9ff1b52bf10c48749fce1d25b07ec61ef74f)。仍以实际最小体积 $V=H^3=\mu_{\rm mov}(X)$ 为唯一源端体积变量；$H$ 在选择子的光滑 nef 模型上，$\Delta=V-M^3$ 是完整第一次映射的原基点损失。原子性、非纤维化 smooth-flop 范围、采用输入和待复核研究输入均保持原审计。

### 1. 第一正规像的残余几何集中到有限点

在上一批分类出的 $\delta_2=0$ 分支，非空原基底局部为实际理想 $I_p=(x,y,z^{k_p})$。有限基底不能落在完整 ample-model 态射 $X\to T$ 的非平凡纤维上，因此对应中心位于 $T$ 的光滑处。

普通吹起 $\beta:\mathcal X=\operatorname{Bl}_I T\to T$ 无需再次正规化。局部图 $z^k=xw$ 直接给 Gorenstein canonical 性，且

$$K_{\mathcal X}=2E,\qquad L=\beta^*A-E.$$

每个约化例外分量是由完整原截面嵌入的线性平面，$L|_{\mathbf P^2}=\mathcal O(1)$。对到第一正规像的 $b:\mathcal X\to Y$，任何收缩曲线 $C$ 满足

$$E\cdot C=\beta^*A\cdot C>0.$$

若有例外素除子，其像便落在某个标记平面；至少两个包含该平面的实际源超平面截面会共含一个源素除子，违反最小选择子的截面原子性。故 **$b$ 是 small**。其非同构像 $\Sigma$ 是有限集，并且

$$\boxed{\Sigma=\operatorname{NonQG}(Y).}$$

这是因为 $K_{\mathcal X}\cdot C=2\beta^*A\cdot C>0$，而若目标在该点 Q-Gorenstein，smallness 会迫使这个交数为零。

因此，令 $\lambda=\operatorname{length}R^1g_*\mathcal O_Z$，有

$$\boxed{h^1(Z,nM)=\lambda\ (n\gg0),\quad
\lambda=h^2(Y,\mathcal O_Y),\quad
\lambda=0\Longleftrightarrow Y\text{ rational}\Longleftrightarrow Y\text{ CM}.}$$

一般分支此前只能得到固定模型上的 $O(n)$；本分支现在得到最终常数。其精确 Hilbert 多项式为

$$\chi(Y,nB)=\frac V6n^3+\frac{c_2(X)H}{12}n-\Delta\binom{n+2}{3}+\lambda.$$

尚未证明 $\lambda=0$，也没有统一稳定次数。非 Q-Gorenstein 点未必非有理；即使 $b$ 是同构或 $\lambda=0$，也没有推出 $\Delta=0$。主证明与 Kollár 原始判据见 [curvilinear-small-image.md](../work/curvilinear-small-image.md)。

### 2. 三次恢复损失被完整环精确记录

设 $R_n=H^0(nH)$。对曲线型基底，一般三个一次截面的有限完全交是原基底 $B_{\rm base}$ 与残余约化线性截面 $\Gamma$ 的不交并。迹配对给 $\deg\Gamma\ge h^0(H)-2$，因而补齐历史精确三次商定理的适用条件，未借用高 Chern 估计。

由此得到实际子空间等式

$$\boxed{R_1R_2=H^0(X,3H\otimes I)=H^0(Z,K_Z+3M),\qquad q_3=\Delta=\delta_3.}$$

该分支的完整环至多三次生成，故 $q_4=0$；这不意味着第一正规化环已等于完整环。通过 $R/(R_1)$ 中二次截面乘到四次的实际乘法数据，进一步恢复

$$H^0(B_{\rm base},\mathcal O_{B_{\rm base}})
\simeq\prod_p\mathbf C[z]/(z^{k_p}),$$

保留每个厚点长度。一般有限基底在明确保留精确三次商假设时，伴随与乘法空间之间的差还分解为

$$\dim\frac{R_1R_2}{H^0(K_Z+3M)}
=\sum_p\ell(I_p/Q_p)+3\delta_2,$$

其中 $Q_p$ 是三个实际一般截面给出的参数约化。

对可能含基曲线的一般分支，历史固定循环定理和当前缺口公式另给

$$q_4\le\min\{\delta_2,\ V-\sqrt{V(V-\Delta)}\}
\le(13+o(1))V^{3/4}.$$

后一个结论保留历史固定循环证明的待复核地位。完整证明见 [finite-base-cubic-recovery.md](../work/finite-base-cubic-recovery.md)。

### 3. 有符号伴随仍需支付临界恢复代价

原子性将此前的非负伴随限制加强为：**一次任意有符号例外修正，只要还保留两个独立截面，完整源端 trace 就仍为 $H$。** 辅助模型上可能很小的 moving cube 不能改变这一事实。

固定原主化上的负伴随 $H^0(M-rK_Z)$ 满足

$$\sigma_r\le\frac{\sigma_H}{1+r\sigma_H}.$$

证明只使用该固定模型上计算 $\sigma_H$ 的实际例外素除子，没有把其系数不等式错误地扩展到所有更高赋值。

在非空曲线型分支，选用 $K_Z=2F$ 的显式点主化，令 $W_q=H^0(HI^q)$。其实际截面数和三维 moving cube 满足

$$\dim W_q\ge h^0(H)-\Delta\left[\binom{q+2}{3}-1\right],\qquad
d_q\ge\dim W_q-3,\qquad \sigma_q\le2/q.$$

所以在 $t=(V/(2\Delta))^{1/3}\ge4$ 时，

$$\boxed{d_q+3\le V/12\Longrightarrow
\sigma_q<4(2\Delta/V)^{1/3}
<4\cdot52^{1/3}V^{-1/12}.}$$

这说明此指定完整负伴随族不能在无界残余序列中，同时具有次线性 moving cube 和 $\gamma<1/12$ 的恢复阈值下界。它不是旧 quartic 阈值 $\tau$ 的反例，也不证明存在这样的实际 CY 序列。

更高次 $pM-rK_Z$ 若真正出现非零源固定除子 $D$、从而可能给新源类 $pH-D$，则必要有

$$\frac rp>\frac12((V/\Delta)^{1/3}-4)
>\frac{V^{1/12}}{2\cdot26^{1/3}}-2.$$

达到这个尺度也不保证 $D$ 存在。若存在，须相对新类重新计算恢复阈值，不能沿用 $2/q$。详见 [signed-adjoint-source-barrier.md](../work/signed-adjoint-source-barrier.md)。

### 4. 更密的偶数截面将 Hodge 系数降到 1048

本节在 $V\ge168^4$、$h^{1,1}+h^{2,1}>42$ 的既定非纤维化实际最小选择子上成立。新选

$$N_0=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor,\qquad m=\lfloor V^{1/4}\rfloor$$

个充分一般点，继承的多点定理给 $P=\pi^*H-mE$ nef-big。完整 $qH$ 自由且 $q(m-k)\ge3$ 时，KV 消失提供所需 jets，已证关联空间引理排除新增基点，故 $|q(\pi^*H-kE)|$ 自由。取 $q=2,k=m-2$，原小模型上的 perverse Artin／模二各向同性论证可直接用于这份较小的偶数截面。

另由“完整环至多四次生成、$2A$ 自由”，偶 Veronese 的生成次数至多三。仿射坐标比值直接证明 **$6A$ very ample**，包括原一次系统含基曲线的情形。它把原小模型 Chern 比较加强为 $e(X)+36c_2(X)H\ge0$，最终给

$$\boxed{
h^{1,1}+N_0<92V^{3/4}-37,\qquad
h^{1,1}+h^{2,1}<1048V^{3/4}-2N_0-722.
}$$

精确式还保留非负局部奇点和精细 Chern 修正。此结论依赖历史 all-Chern Du Val／自由双倍和四次生成输入；不增添它们时，使用已发表的 $|4H|$ 自由性、$q=4,k=m-1$ 和原 Chern 比较，仍给

$$h^{1,1}+h^{2,1}<2976V^{3/4}-2N_0-1874.$$

两种证明都保留此前小模型 Chern 等内部输入。新 dense tuple 不被说成原固定 reserve-21 tuple 的自动扩展。**指数仍为 $3/4$**；辅助曲面只用于上同调限制，未当成实际 CY 体积竞争类。见 [dense-even-hodge-control.md](../work/dense-even-hodge-control.md)。

### 5. 本批验证及尚存的原题缺口

三项子研究及根端常数推导完成交叉审阅；Kollár Corollaries 11.9/11.13、Skoda Theorem 3.13、一般线性位置和 perverse Artin 的原始文献均逐项核查。[算术证书](../script/check_dense_recovery.py) 的 [输出](dense-recovery-check.json) 给 12 个全范围正系数证书、4 个精确恒等式及独立标明的 90 个有限整数检查。它们不认证几何存在或历史定理。

仍缺少排除全局 Hodge 无界候选的机制。具体而言，正的 $\delta_2$、曲线型分支的 $\Delta$ 与 $\lambda$ 尚未消除；源端尚无体积不超过 $CV^\theta$、$\theta<1$ 的实际整大可动竞争类，旧 proper 字段也没有自己的完整恢复预算或所需 $\tau$ 下界。统一 $V$ 界是原题的一个充分方向，直接统一控制残余 Hodge 和也可以解决原题，现均未得到。

单一基底分支的小收缩定理、常数改进、全局 Hodge／双有理有界性及所有光滑模型的变形有限性是不同结论；本批只得到前两类指定范围内的结果。

## 第五批次记录：一次恢复与二次伴随等号分类

本批次承接 [c8735e1fee12](https://github.com/TheorySwampland/research-atlas-cache/commit/c8735e1fee12997e18e32d5ed267442083da3aa8)。仍在实际非纤维化 smooth-flop 最小选择子上计算，保持 $V=H^3=\mu_{\rm mov}(X)$、$m=\lfloor V^{1/4}\rfloor\ge51$ 及此前 reserve-21 点组。设 $a:Z\to X$ 是原完整 $|H|$ 基理想 $I$ 的主化，$a^*H=M_H+F_H$，并记

$$d=M_H^3,\qquad \Delta=V-d<26m^3,\qquad \eta=K_ZM_H^2.$$

### 1. 历史输入补全后，源端残余只需一次典范修正

参考仓库的 `all-chern-canonical-section-normality.md` 已在同一实际最小选择子、$V\ge730$ 范围证明一般 $D\in|H|$ normal Du Val，以及 $|2H|$ 自由；**没有额外 Chern 下界**。此定理原已标记待复核，其核心是内部 nef-big conductor 证明，并非三个明确采用的 `openai/math` 稿件之一。本次把遗漏的历史输入补入并逐项核查假设，没有把它作为新发表定理。

Du Val 截面是 klt。Kollár 原始 plt inversion 及差异数的整性给所有例外赋值 $v(I)\le a_X(v)$，从而

$$F_H\le K_Z,\qquad \sigma_{\rm res}=\sigma_H\ge1,
\qquad\mathcal J(I)=\mathcal O_X,\quad \operatorname{lct}(I)>1.$$

于是

$$\boxed{R(Z,M_H+K_Z)=R(X,H),\qquad
R(W,M_U+K_W)=R(T,Q_{m-2}).}$$

体积曲线在 $0<t\le1$ 上统一为

$$\operatorname{vol}_W(K_W+tM_U)=t^3V-N\max\{tm-2,0\}^3.$$

原基曲线的一般点阶数只能为一，原点阶数至多二；此前可能讨论的曲线阶数二、点阶数三已不在该实际分支内。Reider 奇偶性／整除性及截面提升还给全部 $|nH|$ 在 $n\ge2$ 时自由。通过原完整 jets 的三角乘积修正，原已合格的**同一固定点组**对全部 $|nQ_m|$、$n\ge2$ 同时自由，无需另取可数个非常一般条件。完整审计、证明与原始文献见 [du-val-source-recovery.md](../work/du-val-source-recovery.md)。

这里一次恢复的每个 graded piece 是 $n(M_H+K_Z)$，不是 $nM_H+K_Z$。恢复的是原 $H$ 的完整环，完整 CY 源端体积仍为 $V$；旧 proper-quartic MMP 的 $\tau$ 没有被替换成 $\sigma_H$。

### 2. 二次伴随缺口的全部等号几何

区分

$$\delta_n=h^0(X,nH)-h^0(Z,K_Z+nM_H),\qquad
\epsilon_n=h^0(X,nH)-h^0(Z,nM_H).$$

第一项是伴随缺口，第二项是第一正规像的环缺口。局部消失给 $\delta_n=h^0(V(\mathcal J(I^n)),nH)$。因此在完整 $|2H|$ 自由的明确假设下，

$$\boxed{\delta_2=0\Longleftrightarrow\mathcal J(I^2)=\mathcal O_X
\Longleftrightarrow\operatorname{lct}(I)>2.}$$

阈值大于二先排除基曲线；若某基点的线性初始项秩至多一，权重 $(2,1,1)$ 又给阈值至多二。故实际理想含两个独立正则参数，剩余一维 DVR 将它精确化为

$$\boxed{I_p=(x,y,z^{k_p}),\qquad k_p\ge1.}$$

这是原局部环中的原始理想等式，不只是整闭包相等。对每点作 $k_p$ 次普通点吹起，最终严格变换的基系数与普通差异数为 $b_j=j$、$a_j=2j$。非空等号分支于是满足

$$\boxed{\sigma_H=2,\quad \Delta=\sum_p k_p,\quad \eta=2\Delta,
\quad \operatorname{lct}(I)=2+\frac1{\max_p k_p},\quad
\mathcal J(I^n)=I^{\max(n-2,0)}.}$$

此时 $\delta_n=\Delta\binom n3$。没有给出非空情形在实际最小 CY 上的实现，因而它不是一个反例。也没有证明这份有限曲线型长度必须为零。恢复 $2M_H+K_Z$ 只给完整 $2H$，体积为 $8V$。详见 [curvilinear-adjoint-equality.md](../work/curvilinear-adjoint-equality.md)。

独立曲面论证更精确地解释了代价。设一般 Du Val 截面的最小解消为 $\Sigma$，$|K_\Sigma|=|N_\Sigma|+Z_0$，并以 $b_i$ 表示随后解消其移动系统的点重数，则

$$\Delta=(K_\Sigma+N_\Sigma)Z_0+\sum b_i^2,\qquad
\eta=N_\Sigma Z_0+\sum b_i(b_i+1),$$

$$\delta_2=K_\Sigma Z_0+\tfrac12N_\Sigma Z_0+\tfrac12\sum b_i(b_i-1).$$

因此等号恰允许无固定 canonical 曲线和一串简单基点。$K_\Sigma$-平凡的非零固定循环仍付出 $-Z_0^2>0$ 的体积缺口，没有 crepant 零代价漏洞。完整证明见 [canonical-surface-defects.md](../work/canonical-surface-defects.md)。

### 3. 正规化缺口包含不可省略的第一上同调

仅用此前已有的一阶截面等式及 strict CY 假设，在一般移动截面上证明 canonical 固定部恰为 $K_Z|_S$，进而得到

$$H^2(Z,nM_H)=H^3(Z,nM_H)=0\qquad(n\ge1).$$

该消失不需要本批次新增的 Du Val 输入。Riemann–Roch 因而给出精确等式

$$\boxed{\epsilon_n=\frac{n^3-n}{6}\Delta+
\frac{n^2+n}{4}\eta-h^1(Z,nM_H),\qquad h^1(Z,M_H)=\eta/2.}$$

特别地

$$\epsilon_2-\delta_2=2\eta-h^1(Z,2M_H).$$

在曲线型等号分支，这成为 $\epsilon_2=4\Delta-h^1(Z,2M_H)$；若基底非空，完整 $2H$ 自由强迫 $\epsilon_2>0$。所以二次伴随缺口为零并不消去二次正规化缺口。对正规第一像 $g:Z\to Y_H$ 还证明 $R^2g_*\mathcal O_Z=0$，但没有消除 $R^1g_*\mathcal O_Z$；不声称 $Y_H$ 有理奇点，也不把完整环的历史四次生成定理误用于第一正规化环。

混合 Hodge 指数还给 $\eta\ge\sqrt{Vd}-d$（使用 $F_H\le K_Z$），说明两个原基点缺口具有可比的量级，并未界定 $V$。详见 [graded-normalization-cohomology.md](../work/graded-normalization-cohomology.md)。

### 4. 三次检验、验证与下一步

一般伴随多项式可以写成

$$\boxed{\delta_n=\binom n3\Delta+\binom n2\delta_2.}$$

由于完整 $3H$ 自由，而光滑三维簇上的任何非单位理想都有 $\operatorname{lct}\le3$，得到

$$\boxed{\delta_3=0\Longleftrightarrow\Delta=0\Longleftrightarrow\eta=0
\Longleftrightarrow |H|\text{ 自由}\Longleftrightarrow\epsilon_2=0.}$$

四份新证明已相互审阅；plt inversion、Howald 公式及曲面分解均直接核对原始文献。[算术证书](../script/check_canonical_defects.py) 检查一般多项式恒等式、逐点主化系数及局部幂／乘子理想长度，见 [输出](canonical-defect-check.json)。有限计算不认证几何实现，conductor 输入仍保留待复核状态。

下一步必须进一步控制正的 $\delta_2$，或排除等号分支的非零曲线型长度；正规化侧则要控制精确的 $h^1$ 项。即使消去全部基点，也仍需真正不同的源端整 big 类才能推导新的体积下降。**没有证明旧 $\tau$ 的亚临界下界、$CV^\theta$（$\theta<1$）完整源端竞争类、统一 $V$／Hodge 界、全局双有理有界性或所有光滑模型的变形有限性。**

以下保留前四批次历史。原 $\sigma_H\ge1/2$、两次典范修正及 $n\ge4$ 自由性是在较弱输入下的有效结果，现已由明确附加的历史输入加强。

## 第四批次记录：残余几何就是原基点，恢复端点已经确定

本批次承接 [93e3eafae7b0](https://github.com/TheorySwampland/research-atlas-cache/commit/93e3eafae7b0b9da6469a7f53e4341e388274b61)。保持同一个实际整最小选择子 $H$、$V=H^3$、$m=\lfloor V^{1/4}\rfloor\ge51$ 和

$$N=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor-21.$$

令 $T=\operatorname{Bl}_{\mathcal P}X$、$Q_m=\pi^*H-mE$、$U=H^0(T,Q_m)$。nonfibred smooth-flop 范围、最小选择子的 covering 输入及三个明确采用稿件的证据地位仍按 [假设审核](../work/assumption-audit.md) 执行。以下新结果没有重复套用 Chern/Hodge 的 $V^{3/4}$ 上界去证明几何核心。

### 1. 实际点条件不产生新的残余基点

先在固定的 $|H|$ 基点主化 $a:Z\to X$ 上写 $a^*H=M_H+F_H$，使 $M_H$ 由完整 $H^0(H)$ 生成。对变化的标记点组研究额外基点关联空间。完整 jets 使其评价向量的表示唯一；沿参数微分，并模去各活跃标记的最高已出现 jet 空间，每个活跃标记贡献秩三，而另一端只有三维切空间。因此只能有一个活跃标记，关联空间在点组方向有限、在另一端支配 $Z$。这同时排除了新增基曲线及位于固定原例外集合上的新条件。

唯一标记关联的两端各自都是非常一般点。用继承的单点界

$$\epsilon(H;x)\ge V^{1/3}/3>m+5,$$

在两点吹起上将 $\pi^*H-(m+2)E_q-3E_x$ 写成 nef 类的凸组合，且保留正系数的 nef-big $\pi^*H$。Kawamata–Viehweg 消失于是使完整单点系统 $H^0(H\otimes I_q^m)$ 在 $x$ 的评价满射，矛盾。这里不曾把相关的两点当成独立非常一般点，也没有假定任何联合两点 Seshadri 定理。

结论是：固定原基点主化后，完整 $U$ 只增加规定的 $N$ 个普通 $m$ 重点。原基点除子的全部系数不变；源端残余基理想与原基理想具有相同**整闭包及所有除子赋值**，并未证明原始理想逐项相等。

完整 next jets 保证标记平面附近的 immersion，连通纤维和其余曲线的正交数给实际正规像同构

$$\boxed{Y_U\simeq\operatorname{Bl}_{\mathcal P}Y_H,\quad
B_U=\beta^*B_H-m\sum E_i,\quad
d_U=d_H-Nm^3.}$$

其中本式的 $B_U,B_H$ 表示两像上的超平面 Cartier 类；下文同符号的带次数项表示其截面环。特别地

$$\boxed{\delta_{\rm res}=V-Nm^3-d_U=V-d_H=:\Delta<26V^{3/4}.}$$

吹下已知标记平面准确返回原第一正规像 $Y_H$，并没有自动得到 CY full-ring 模型。见 [完整关联空间及分离证明](../work/marked-tuple-base-preservation.md)。

### 2. 所有次数的正规化缺口相等；次数二已经检测自由性

记 $R_H$ 为完整源端环，$B_H$ 为第一 $H$-像正规化环，$S_m=R(Q_m)$ 为完整点环，$B_U$ 为第一 $U$-像正规化环。刚才的实际吹起识别给

$$B_{U,n}=B_{H,n}\cap S_{m,n}.$$

结合上批已证的 $R_{H,n}=\mathbf C[H^0(H)]_n+S_{m,n}$，得到每个 $n\ge1$ 的自然同构

$$\boxed{S_{m,n}/B_{U,n}\simeq R_{H,n}/B_{H,n}.}$$

不是只有渐近或维数相等，而是具体包含映射诱导的商空间同构。没有新增的、隐藏于上次满射核中的残余正规化缺陷。

新的原源端二次判据为：若 $H^3\ge5$ 且第一 $H$-映射双有理，则

$$\boxed{B_{H,2}=R_{H,2}\Longleftrightarrow |H|\text{ 自由}.}$$

其关键是完整 $|2H|$ 的基理想阈值至少一。若二次正规化空间已完整，则原基理想阈值至少二，迫使一般 $H$-成员光滑。在该曲面上应用 Reider，并用 $K_D=H|_D$ 的交数奇偶性排除两个基点例外，再用消失提升 $|2H|$ 的自由性，最终排除原基点。

于是本批次实际系统满足

$$B_{U,2}=S_{m,2}\Longleftrightarrow B_{H,2}=R_{H,2}
\Longleftrightarrow |H|\text{ 自由}\Longleftrightarrow |Q_m|\text{ 自由}.$$

同一个非常一般点组也允许对所有完整倍数应用基点保留：原 jets 的乘积提供 $nH$ 所需的 $nm+1$ 阶 jets，而单点正性缩放后仍大于 $nm+5$。因此 $|nQ_m|$ 与 $|nH|$ 对每个 $n\ge1$ 同时自由；结合原 CY 上的 Liu 定理，实际 $|nQ_m|$ 对全部 $n\ge4$ 自由。这是通过新几何转移得到的结论，没有把非 CY 点模型直接代入 Liu 的定理。

这里比较的是正规化空间，未要求原次数一乘法满射。审核后的低 Chern 分支还给共同缺口

$$0\le\dim(S_{m,2}/B_{U,2})=\dim(R_{H,2}/B_{H,2})<\frac{128}{3}V^{3/4}.$$

这个上界没有迫使缺口为零。完整证明、实际二次见证以及所有完整倍数的推广见 [quadratic-normalization-test.md](../work/quadratic-normalization-test.md)。

### 3. 残余阈值统一，整个小参数体积曲线确定

Kawamata 的原 CY 一般成员 lc 定理给 $v(\mathfrak b_H)\le a_X(v)+1$。原子性排除了固定源端素除子，故所有正基点赋值的普通差异数 $a_X(v)\ge1$。利用基点保留定理，精确得到

$$\boxed{\sigma_{\rm res}=\sigma_H\ge\tfrac12,\qquad
\sigma_U=\min\{2/m,\sigma_H\}=2/m.}$$

这两个参数是完整体积恢复的光滑端点，不是旧 quartic quotient-MMP 的 $\tau$。在实际主化 $W$ 上，对全部 $0<t\le1/2$，

$$\boxed{\operatorname{vol}(K_W+tM)=t^3V-N\max\{tm-2,0\}^3.}$$

整次数的对应结果是

$$R(W,M+2K_W)=R(T,Q_{m-4}),\qquad
R(Z,M_H+2K_Z)=R(X,H).$$

因此残余部分只需两次 canonical correction，标记部分则准确承担随 $m$ 增长的恢复代价。清理之后极化体积已经是 $d_H=V-O(V^{3/4})$；完整 CY 源端环仍是 $R(X,H)$、体积仍是 $V$。

另外，实际一阶伴随缺陷准确为零，所以上批的两层标记 adjoint jet 障碍已消除。对高次伴随缺陷

$$\delta_n=h^0(T,K_T+nQ_m)-h^0(W,K_W+nM),$$

令 $\eta=M_H^2K_Z$，Riemann–Roch 和消失给

$$\boxed{\delta_n=\frac{n^3-n}{6}\Delta-\frac{n^2-n}{4}\eta,
\quad\eta\in2\mathbf Z_{\ge0},\quad\eta\le2\Delta<52V^{3/4}.}$$

这是原第一正规像的 discrepancy 加权度数约束。$\delta_1=0$ 不意味着乘子理想平凡、系统自由或正规化缺口消失；伴随缺陷与上述商空间缺陷不是同一对象。见 [完整阈值、环和 RR 证明](../work/uniform-residual-adjoint-recovery.md)。该文还独立核查了严格六阶正性及残余 $\operatorname{lct}>2/3$ 的原始论证；基点保留定理进一步将实际阈值加强为至少一。

### 4. 验证、剩余目标和不变的结论边界

关联空间微分、相关两点分离、平面附近局部同构、Reider 奇偶性和 RR 项均经过三路推导与交叉核查。重新阅读 Kawamata 的非消失与 subadjunction 原始证明，以及 Reider 定理的原文书目信息和 Lazarsfeld 的完整证明。[精确算术证书](../script/check_residual_geometry.py) 覆盖全部 $m\ge51$ 的正性余量、曲面平方及 RR/点长度恒等式；[输出](residual-geometry-check.json) 通过。该证书不机器认证几何定理。

下一步已经缩小为原完整 $|H|$ 的基点／二次正规化缺口，或另一真正不同的整 big 源端类。点系统本身不再引入额外未知残余几何；其小 cube 仍然来自已知标记条件，吹下它们会补回 $Nm^3$，不能作为 CY 体积下降。

**仍未证明：** 旧 $\tau\ge aV^{-\gamma}$（$\gamma<1/12$）、完整体积 $\le CV^\theta$（$\theta<1$）的同 flop 类整大可动竞争除子、统一 $V$ 或 Hodge 上界、全局双有理有界性、所有光滑模型的变形有限性。

以下保留前三批次记录。其中未知残余端点、仅满射的环比较和第四次检测目标，已由本节的精确结果加强；旧／新字段区别及其预算限制仍然有效。

## 第三批次记录：点恢复代价与残余缺口比较

本批次承接 [4ddb6e59a523](https://github.com/TheorySwampland/research-atlas-cache/commit/4ddb6e59a523466f18d997c8f6d445ea82c1bfa5)，继续研究已经证明双有理的**实际完整** $U$，保持原最小选择子及精确 reserve-21 点数。所有 nonfibred、smooth flop 和采用输入的假设仍按下文及 [假设审核](../work/assumption-audit.md) 执行。

### 1. 删点后的字段已变全，旧字段不能一并删除

历史点数为

$$N_{\rm old}=\left\lfloor(V-36)/D_m\right\rfloor-1,\qquad N_{\rm new}=N_{\rm old}-20.$$

上一批证明的是 $K_{U,\rm new}=R_{\rm new}=\mathbf C(X)$。原 adjoint residue 等式随即说明新的完整 generic canonical map 也双有理，但 $R_{\rm old}\subsetneq\mathbf C(X)$ 仍不能据此排除。旧 proper 字段至多在二十次单点删除中的某一步变全；degree-preserving 新 quartic 才能使用的 $5740V^{3/4}$ 闭包预算，不能转移到旧字段。

当前标记 canonical 曲线是实际光滑平面曲线，满足 $C_i^2=-m$、$g(C_i)=(m-1)(m-2)/2$、$K_SC_i=m(m-2)$；它们给双有理 $U$-residue 子系统贡献 $2C_i$，并非自动成为完整 canonical 系统的固定部分。Beauville 的双有理 Castelnuovo 下界将实际新 adjoint 像的度数限制在 $\frac{21}{2}m^3<w<31m^3$，仍未界定 $V$。文稿中的无界数值射线只证明这些不等式彼此相容，未被任何 CY 或曲面族实现。见 [字段衔接证明](../work/degree-one-field-transition.md)。

### 2. 在实际第一正规像上卸除全部已知点条件

令 $Y$ 是第一 $U$-像的正规化，$B$ 为 ample Cartier 超平面类，$g:W\to Y$ 为纯 $U$ 主化后的双有理映射。完整 next jets 给沿全部标记平面的局部 immersion；proper birational 到 normal 目标的连通纤维使 $g$ 在这些平面附近成为同构。于是 $T_i\simeq\mathbf P^2$ 在 $Y$ 的光滑部分，法丛为 $\mathcal O(-1)$。

逐次加入 $T_i$ 的精确序列和 Serre 消失，直接证明

$$D=B+m\sum_iT_i$$

半丰富，给出收缩这些平面到光滑点的实际射影映射 $c:Y\to Y^-$。所得 $L$ 为整 ample Cartier 类，$c^*L=D$；这里没有把 nef-big 自动当成 semiample，也没有假定 $Y$ 是 $\mathbf Q$-Gorenstein。

剩余吹起中心避开标记平面，故与最初点吹起交换，实际得到光滑 $W^-$ 和精确源端式

$$
(g^-)^*L=(a^-)^*H-F_{\rm res}^-,\qquad
H^0(Y^-,nL)=H^0\!\left(X,nH\otimes(a^-)_*\mathcal O_{W^-}(-nF_{\rm res}^-)\right).
$$

所有残余基点和无限近赋值都被保留。恢复量为

$$
\boxed{L^3=B^3+Nm^3=V-\delta_{\rm res},\quad
0\le\delta_{\rm res}=Q_m^3-B^3<26V^{3/4}.}
$$

对于所有充分大的 $n$，还准确增加 $N\binom{nm+2}{3}$ 个截面。若残余基点非空，负性引理迫使一个源端例外素除子在 $Y^-$ 上存活，具有正 canonical order；不能将该目标称为 crepant CY。

光滑完整体积恢复端点同样精确分离：

$$\boxed{\sigma_{\rm before}=\min\{2/m,\sigma_{\rm res}\},\qquad
\sigma_{\rm after}=\sigma_{\rm res}.}$$

端点只保证弱增，而代价是补回 $Nm^3$ 的主导体积。这两个光滑参数与旧 quartic quotient-MMP 的 $\tau$ 不同。所有结论都针对实际模型，没有构造或声称存在 $V\to\infty$ 的 CY 反例。完整证明见 [实际点清理](../work/degree-one-point-unloading.md)。

### 3. 原完整系统的归一化缺口也受到约束

记 $R_H$ 为原完整环，$B_H$ 为原第一像正规化环，$S_m=R(Q_m)$ 为完整点环，$B_U$ 为第一 $U$-像正规化环。nef-big 消失给每个 $n\ge1$ 的精确公式

$$
\dim S_{m,n}=\frac{n^3(V-Nm^3)}6-\frac{n^2Nm^2}2+\frac{n(c-4Nm)}{12},\qquad
\dim R_{H,n}-\dim S_{m,n}=N\binom{nm+2}{3}.
$$

更强的是，原 $H$ 的完整 jets 的乘积，已经在 $A_H=\mathbf C[H^0(H)]$ 的每个次数独立生成所需点 jets。因此

$$R_{H,n}=A_{H,n}+S_{m,n},\qquad
\boxed{S_{m,n}/B_{U,n}\twoheadrightarrow R_{H,n}/B_{H,n}\quad(n\ge1).}$$

这得到原第一正规像的体积缺口

$$0\le V-d_H\le\delta_{\rm res}<26V^{3/4},$$

以及一个有限次数的充分条件：

$$\boxed{B_{U,4}=S_{m,4}\Longrightarrow|H|\text{ 自由}.}$$

后者正确地使用 Liu 对原 CY 的 $|4H|$ 自由性，而未把点吹起模型套入 CY 定理。在 $c<48V^{3/4}$ 的审核分支，第四次原环缺口小于 $\frac{880}{3}V^{3/4}$。该上界不迫使缺口为零；$|H|$ 自由本身也不等于 $V$ 有界。

完整点环与第一像正规化环的差仍然重要：前者的 Proj 正是 CY ample model 在这些光滑点的普通吹起，后者可能保留额外基点抽取。完整点环满足

$$21V^{3/4}<Q_m^3<26V^{3/4},$$

故其准确源端恢复尺度为 $4/3$。其光滑 adjoint 体积曲线是

$$\operatorname{vol}(K_T+tQ_m)=t^3V-N\max\{tm-2,0\}^3.$$

端点处的小有理类 $(2/m)H$ 在清分母后返回 $H$ 或 $2H$。更一般地，任何完整 $|pM+rK_W|$，$p\ge1,r\ge0$，的移动部分都仍以 $pH$ 为源端 trace，完整源端体积为 $p^3V$。这些操作没有生成另一亚线性整源端类。见 [完整环与恢复证明](../work/degree-one-section-rings.md)。

### 4. 验证与下一步

三份新证明经过分工推导与交叉审查，仍待外部独立数学复核。[算术证书](../script/check_degree_one_recovery.py) 验证全部新常数、点长度多项式和明确未实现的数值射线，结果见 [degree-one-recovery-check.json](degree-one-recovery-check.json)。它不认证几何存在或深层 vanishing 输入。

本轮将当前 degree-one 恢复问题分成已知点条件和残余基点两部分，并把后一部分与原系统逐次环缺口相连。下一步需要新的几何输入控制残余缺口、或构造真正不同的整 big 源端类。仅消除既知点条件、规范化点环、或继续非负 adjunction 都不降低原源端最小体积。较早点数的 proper 字段应保留各自的真实预算。

**未证明：** $\tau\ge aV^{-\gamma}$（$\gamma<1/12$）、新的 $CV^\theta$（$\theta<1$）整大可动源端除子、统一 $V$ 上界、全局 Hodge 或双有理有界性、所有光滑模型的变形有限性。

以下第零节保存第二批次的 retained 分支排除；第一至六节保存第一批次的条件恢复计算。它们均不能用来排除未满足其实际点数／字段假设的旧分支。

## 零、第二批次：完整点系统已经双有理

新证明见 [marked-companion-volume-exclusion.md](../work/marked-companion-volume-exclusion.md)。它从前一批次的局部 $1+3$ 分解出发，证明另外三张 sheet 无法由实际剩余基点提供。证明不用正规闭包的 canonical-volume 预算或 $\tau$ 的下界。

### 一般判据

设 $X$ 为光滑复射影三维簇，$H$ 满足每个素除子 $D$ 都有 $h^0(H-D)\le1$。令 $U$ 为在点 $q_i$ 消失至少 $m_i$ 阶的完整系统，并假定它同时满射到各点的 leading 和 next jets。若

$$Q=\pi^*H-\sum_i m_iE_i$$

nef，则有

$$
\boxed{\deg\phi_U>1\ \Longrightarrow\
Q^3>\sum_i m_i^3,\quad\text{亦即}\quad H^3>2\sum_i m_i^3.}
$$

这里不要求 $X$ 为 CY；但实际最小选择子的原子性是当前应用中提供首个假设的关键。

### 伴随除子的实际代价

完整 leading jets 使每个标记平面在实际 $U$-像中成为独立的 Veronese 平面，next jets 给其赋值 $e=f=1$。若映射度数大于一，每个标记目标赋值就必须有其他 companion。

原子性排除 companion 来自原 $X$ 上的素除子；在标记平面附近保持同构的纯主化排除它来自任何标记点。因此它必须是残余基点的例外素除子 $S$。

对完整 $U$ 作光滑中心主化，写

$$P=p^*Q=M_U+F_{\rm res}.$$

若 $S$ 支配第 $i$ 个标记平面，则

$$M_U|_S=m_iL_S,\qquad M_U^2S\ge m_i^2.$$

在 $S$ 首次出现的吹起上，一般例外纤维或直线的移动次数等于新基点阶数 $b_S$；后续有效固定部分扣除只会降低其次数。它在最终 Veronese 平面上的像非平凡，因此最终次数至少 $m_i$，给总固定系数 $c_S\ge b_S\ge m_i$。每个 companion 至少贡献 $m_i^3$。

不同标记点需要不同 companion，故

$$
\sum_i m_i^3\le F_{\rm res}M_U^2
\le P^3-M_U^3<Q^3.
$$

这证明一般判据。辅助 cube 只是同一实际系统的基点损失上限，没有被当作新的 CY 源端体积。

### 当前精确点数的矛盾

本单元的实际参数仍是

$$
m=\lfloor V^{1/4}\rfloor\ge51,\quad
D_m=m(m+1)(m+2),\quad
N=\left\lfloor\frac{V-36}{D_m}\right\rfloor-21.
$$

已有原子性、多点正性和本尝试此前证明的额外 jets 满足判据全部条件。精确点数给 $N\ge m-24\ge27$，而

$$
\begin{aligned}
Q_m^3
&=V-Nm^3\\
&<25m^3+8m^2+4m+36\\
&<26m^3<Nm^3.
\end{aligned}
$$

所以完整 $U$ 的字段必须是 $\mathbf C(X)$。实际 $A$ 包含 $U$，故 $A$ 的字段也等于 $\mathbf C(X)$。**指定构造中的四次真子字段因此不可能发生，且无需假设其正规闭包 general type。**

### 当前边界与下一步

精确算术由 [多项式证书脚本](../script/check_marked_companion_budget.py) 验证，输出见 [marked-companion-check.json](marked-companion-check.json)。几何核查重点是完整 $U$ 的纯主化、companion 的实际出现，以及一般出生曲线避开后续例外支撑的包含关系；这些均在完整证明中展开。

该结果不是 $\tau$ 下界，也不产生亚线性完整体积的源端整大可动除子。度数为一时没有强制 companion；其小 hyperplane cube 与原源端完整体积的差仍可能来自非 crepant 提取。下一步应梳理这一 degree-one 情形与其他点数、其他字段构造在全局分支中的关系。

以下第一至六节保留第一批次推导，作为条件性结果及证明历史；其中的高体积 quartic 候选已由本节排除，不再是本尝试当前待控制的存活分支。

## 一、起点核查后的准确表述

设 $X$ 是光滑、连通、复射影 strict CY 三维簇：$K_X\simeq\mathcal O_X$ 且 $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$。$\mu_{\mathrm{mov}}$ 在整 big、closed movable cone 的类中取**完整体积**的最小值；不要求每个初始 $|D|$ 自由。取最小类的光滑 nef flop 代表，仍记为 $(X,H)$，才有

$$V=\mu_{\mathrm{mov}}(X)=H^3\in\mathbf Z_{>0},\qquad c=c_2(X)H.$$

$c$ 必须在这个同一 nef 模型计算。对非 nef 的原始 trace，不能直接将其三次交数或 $c_2$ 配对当成上述不变量。

已有证明链的结论为：

| 范围 | 已有结果 |
| --- | --- |
| 无 fibred smooth flop model、实际最小选择子、$V\ge27^4$ | $s(X)\le42$，或 $c+12h^1(X,H\otimes\mathcal I)<48V^{3/4}-36$ |
| 同一残余分支、$s(X)>42$、$V\ge168^4$ | 实际产生小 crepant Cartier ample model，且 $s(X)<36\,243\,581\,184V^{3/4}$ |

这里 $s=h^{1,1}+h^{2,1}$，$\mathcal I$ 是原证明的完整高阶点理想。没有新增 $|H|$ 自由、$\rho=1$、单连通、首像正规或 jet-surjectivity 假设。第二行经过实际小模型、Euler–Chern 比较和全部源端 $H^2$ 的控制，不能由第一行形式推得。

因此安全的序列结论是：若 $s(X_i)\to\infty$，排除已知 Hodge 有界替代后，$V_i\to\infty$ 且 $c_i/V_i\to0$。这不是对任意未排除替代的 $V_i\to\infty$ 序列的无条件陈述。详细假设、常数和证明位置见 [assumption-audit.md](../work/assumption-audit.md)。

## 二、原源端任意整 big 除子足以作为新的候选

本轮补入一个可直接用于源端的统一提取步骤。Birkar 的 *Geometry of polarised varieties*，Corollary 1.4，对 $(X,0)$ 给出仅依维数的整数 $m_{\mathrm{CY}}$：原 CY 上任何整 big 除子 $N$，即使不 nef，完整 $|m_{\mathrm{CY}}N|$ 仍为双有理系统。

去掉它的固定素除子，得到

$$P_N=\operatorname{Mov}|m_{\mathrm{CY}}N|,$$

这是原 $X$ 上真实的整大可动除子，其完整线性系双有理，并且

$$
\boxed{V\le\operatorname{vol}_X(P_N)
\le m_{\mathrm{CY}}^3\operatorname{vol}_X(N).}
$$

因而未来只需构造**原 CY 上完整体积**为亚线性的整 big 除子；movability 可用固定维数常数后处理。若 $\nu_{\mathrm{big}}$ 是所有源端整 big 类完整体积的下确界，则

$$\nu_{\mathrm{big}}\le\mu_{\mathrm{mov}}\le m_{\mathrm{CY}}^3\nu_{\mathrm{big}}.$$

这个陈述不要求下确界达到，也不将辅助吹起上的小 cube 纳入 $\nu_{\mathrm{big}}$。证明及原始发表版来源见 [source-branch-recovery.md](../work/source-branch-recovery.md)。

## 三、从实际正规闭包分歧生产另一源端类

严格保留 `ruled-height-repair.md` 的实际 quartic 构造：$m=\lfloor V^{1/4}\rfloor\ge51$，$N=\lfloor(V-36)/(m(m+1)(m+2))\rfloor-21$，同一个完整 $U$ 和 adjoint $A$，以及其真实字段

$$R\subset F=\mathbf C(X)\subset\mathscr L,\qquad[F:R]=4.$$

在 general-type 正规闭包分支，令 $h=[\mathscr L:F]\le6$、$b=\operatorname{vol}(\mathscr L)/h$，已有实际预算 $b<5740V^{3/4}$。

取正规化 $X$ 于 $\mathscr L$ 后在**原光滑源端**的约化分歧除子 $B_X$。已有完整赋值证明保证 $B_X$ big，并在 $t=\operatorname{lct}(X,B_X)$ 下给

$$\left(\frac t2\right)^3\operatorname{vol}_X(B_X)\le b.$$

应用上一节，得到另一实际源端整大可动除子 $P_B$，满足

$$
\boxed{
V\le\operatorname{vol}_X(P_B)
\le8m_{\mathrm{CY}}^3t^{-3}b
<45920m_{\mathrm{CY}}^3t^{-3}V^{3/4}.}
$$

该比较不依赖某条相对 MMP；也不声称 $t$ 已控制原来的 $\tau$。统一 birational multiple 与 $t$ 无关，没有把变动边界系数带来的未知常数藏进估计。

若另行证明 $t\ge aV^{-\gamma}$，$a>0$ 统一、$\gamma<1/12$，就实际得到

$$\operatorname{vol}_X(P_B)<CV^{3/4+3\gamma},\qquad3/4+3\gamma<1,$$

从而关闭这一分支。**该下界本身尚未证明。**

反向，目前已经证明每个假想无界实际 quartic 序列必须满足

$$t<2m_{\mathrm{CY}}5740^{1/3}V^{-1/12}.$$

由计算阈值的赋值及普通重数不等式，可在其中心一般点找到

$$\operatorname{mult}_xB_X>
\frac{V^{1/12}}{2m_{\mathrm{CY}}5740^{1/3}}.$$

已有有限光滑四次映射定理给该区域上的阈值至少 $1/16$，故 $V$ 足够大时，这个坏中心全部落在原实际映射的 full finite smooth locus 之外。这是原源端实际约化除子的奇性，不是任意选择的吹起参数。

## 四、最小性进一步迫使线性的实际基点交损失

这一部分将上述新整除子和原来的 quartic 几何直接结合，得到比抽象阈值更具体的账目。令 $M$ 是原 adjoint 系统完整解消后的生成移动除子，$\widetilde B_X$ 是分歧的严格变换。

四次惯性在四张 sheet 上只有五种 cycle type。逐项计算得到

$$g_*\widetilde B_X\le8\Delta,\qquad
d_B:=M^2\widetilde B_X<130V^{3/4}.$$

另一方面，实际最小性对 $P_B$ 给 $H^2P_B\ge V$，而 $m_{\mathrm{CY}}B_X-P_B$ 有效，故

$$H^2B_X\ge V/m_{\mathrm{CY}}.$$

把标记点吹起与其他基点解消分开，记 $a_i$ 为原 adjoint 在标记点 $q_i$ 的实际最小阶，$m-2\le a_i\le m$。完整交数分解为

$$
\boxed{
H^2B_X=d_B+
\sum_i a_i^2\operatorname{mult}_{q_i}(B_X)
+\mathfrak D_{\mathrm{rest}},\qquad
\mathfrak D_{\mathrm{rest}}\ge0.}
$$

残余项由有效例外除子、严格分歧变换与两个 nef 除子的交构成；它保留全部其他基点曲线、无限近点及进一步例外条件。因此

$$
\boxed{
\sum_i a_i^2\operatorname{mult}_{q_i}(B_X)
+\mathfrak D_{\mathrm{rest}}
\ge\frac V{m_{\mathrm{CY}}}-130V^{3/4}.}
$$

由 $N<m$ 和 $a_i\le m$，得到两个明确的必要替代：

- 若 $\mathfrak D_{\mathrm{rest}}=o(V)$，则某个标记点满足 $\operatorname{mult}_{q_i}(B_X)\ge(1/m_{\mathrm{CY}}-o(1))V^{1/4}$。
- 若所有标记点重数都是 $o(V^{1/4})$，则 $\mathfrak D_{\mathrm{rest}}\ge(1/m_{\mathrm{CY}}-o(1))V$。

于是另一个足够关闭本分支的目标是同时证明

$$\max_i\operatorname{mult}_{q_i}B_X\le CV^\gamma,
\quad\gamma<1/4,
\qquad
\mathfrak D_{\mathrm{rest}}\le C'V^\theta,
\quad\theta<1.$$

这比全局重数的 $1/12$ 要求宽，但必须另外控制真实残余交损失。这两个上界都未获得。标记点虽 very general，$B_X$ 却随所选点及其系统而变，不能因此假定这些点不在 $B_X$ 上。完整推导见 [branch-base-defect.md](../work/branch-base-defect.md)。

还有一个实际局部进展：原点数 reserve 足够使 $\pi^*H-(m+5)\sum E_i$ nef-big，故完整 $U$ 同时满射到 $m,m+1,m+2$ 阶 jets。由此每个标记点例外赋值在 $F/R$ 中都有 $e=f=1$，完成后的四次代数分裂为 $1+3$。潜在坏分歧必须涉及另外的三次因子；一张好的 sheet 尚不足以满足整个 finite-smooth cover 定理的假设。

## 五、源端完整环的精确恢复端点

对原 norm 构造的 $D_X$，先把它经 smooth flop 化为 nef-big $L$。共同光滑图上设

$$A=r^*D_W,\quad P=p^*L,\quad C=P-A\ge0,\quad E=K_T,$$

并定义

$$\sigma_{\mathrm{sm}}=\min_{c_Q>0}\frac{a_{X_+}(Q)}{c_Q}.$$

分子是普通 discrepancy，即 log discrepancy 减一。证明给出：

1. 此参数与进一步光滑解消无关。
2. $0<t\le\sigma_{\mathrm{sm}}$ 恰是 $K_T+tA$ 恢复源端完整截面环及 $t^3\operatorname{vol}(L)$ 的区间。
3. 跨过端点时，另有初等截面子空间构造证明损失正比例的渐近截面，故体积确实严格减小。
4. 真正的 normal-closure cover 比较仍给 $\operatorname{vol}_X(D_X)\le(\sigma_{\mathrm{sm}}^{-1}+hm_3)^3b$。
5. 已构造的 point-plane cleanup 增加 nef 转移除子、减小 $C$，因此弱增 $\sigma_{\mathrm{sm}}$；有限基点未被重新解消成一次系统移动部。

必须区别另一参数 $\sigma_{\mathrm q}$：将分子换成 $r^*K_W$ 后，它是固定 quotient adjoint 的精确端点，且任意旧 MMP 都有 $\tau\le\sigma_{\mathrm q}$。$W$ 可能非 canonical，故不能无条件把 $\sigma_{\mathrm q}$ 与 $\sigma_{\mathrm{sm}}$ 排序，也不能把前述 cleanup 单调性移植过去。完整证明见 [intrinsic-recovery-threshold.md](../work/intrinsic-recovery-threshold.md)。

## 六、验证、范围和明确交接

已核对 Birkar Corollary 1.4 的非 nef 原始范围、Mustaţă 的普通重数不等式，以及用于 nef chamber 与分次系列的原始结果。有限惯性账目用 [脚本](../script/check_quartic_inertia.py) 枚举了全部 $24$ 个四次置换，准确输出见 [inertia-check.json](inertia-check.json)。这些检查不等同于独立认证全部历史研究证明。

本次没有产生不满足实际分支的所谓反例。三份指定原文中的 cube-one 模型、精确 pencil trace 和固定源双覆盖分别保留其准确适用范围，详见 [历史障碍记录](../work/recovery-barriers.md)。也未循环使用 $V^{3/4}$ 估计：所有源端比较都应用于实际完整体积，原 cover 预算只使用一次。

第一批次曾把下一步集中到标记点上剩余三次因子的分歧及其残余基点代价。本次第零节正是沿这一方向，把 companion 定位到实际残余基点并证明其最低代价，从而直接排除这个具体 quartic 构造。仅给目标分歧 degree、辅助模型 cube 或固定 canonical index 的旧论证仍不足以恢复源端体积。

第一批次获得的必要条件已经升级为第零节的实际分支排除。但没有证明每个全局 Hodge 无界候选都必须进入这个精确分支，亦没有推出全局双有理有界性或所有光滑模型的变形有限性。

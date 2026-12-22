# 可达收缩终点的分类

本次推导以同目录的[二维切片](slice.md)、[收缩拉回属界](pullback.md)及[结式估计](resultant.md)为输入。以下“终点”是收缩流程的终点，允许 canonical 奇点。**没有要求 $\mathbf Q$-factorial，也没有要求 terminal 奇点。**

## 定理

设 $X$ 为[题定](../../../problem.md)光滑三维簇，$\pi:X\to Z$ 为实际 crepant 双有理态射，$Z$ 正规射影、Gorenstein canonical，$K_Z\sim0$。若 $Z$ 每个非零有理 nef Cartier 数值类均 ample，则以下至少一项成立。

1. $\rho(Z)=1$。
2. $Z$ 为 Oguiso–Sakurai 的 Klein 商 $Z_7$，其光滑来源为 $X_7$。

特别地，若 $c(D)=c_2(X)\pi^*D$ 不恒为零，则只有第一项。这个分类自身不用数值半丰沛性。它也不需要 [Smith 的有理逼近定理](core.md)，因为[切片](slice.md)对任意秩都只作二维切片。与前面的秩四结论相比，增加的输入主要是任意 Weil 素除子的次数、拉回极化下的属界和二阶有理 Chern 数估计。

## 判据在奇异三维簇上的版本

记 $\widehat c_2(T_Z)$ 为第二有理 Chern 类，按 [Greb–Kebekus–Peternell–Taji，以下简称 GKPT，Theorem 3.13](https://arxiv.org/pdf/1511.08822#page=13) 取与 Cartier 类的数值配对。一般它不等于 $c$。设 $h$ 是 $Z$ 上 ample 有理类，在某个光滑点 $x$ 有 $\varepsilon(h;x)>s>0$，令 $C=8/s$。假定
$$
 h^2 P>648 C h^3\quad\text{对每个 Weil 素除子 }P.             \tag{1}
$$
则
$$
 \widehat c_2(T_Z)h\le24 C^2 h^3 .                            \tag{2}
$$

先在 $Z_{\rm reg}$ 上使用[两点 jet 行列式](resultant.md#两点-jet-行列式)。其 jet 分离只在光滑点 $x$ 处需要。在该点的吹起上其余奇点仍 klt，$K_{\widetilde Z}\sim2E_x$，所需消没由 Kawamata–Viehweg 得到。因此存在同样的 $m,C'<C$ 和纤维一般无基点的多项式系统
$$
 V_m\subset H^0(Z_{\rm reg},\operatorname{Sym}^m\Omega^1_{Z_{\rm reg}}
                            \otimes\mathcal O(mC'h)).
$$
在光滑部分定义总阶至少为 $m/6$ 的坏集的投影 $W$。三个一般式子的结式是 $\mathcal O_Z(3m^3 C'h)$ 在光滑部分的非零截面，由正规性延拓到 $Z$。沿任一二维分支的一般点，[结式的局部重数](resultant.md#结式的局部重数)给出至少 $(m/6)^3$ 的消失阶。故由 (1)，$W$ 的闭包维数至多一。

需检查通过奇异点的曲线上所用的向量丛，不能直接将 $T_Z$ 在这类曲线上的普通拉回当作局部自由。按 [GKPT, Lemma 3.19 及 §3.10](https://arxiv.org/pdf/1511.08822#page=15)，从 $Z$ 去掉有限集得到准 étale 的 $\mathbf Q$-簇图册。其局部图光滑，相容图之间的过渡映射 étale。$T_Z$ 对应秩三 $\mathbf Q$-向量丛，每个图上为该光滑三维图的切丛，行列式平凡。上述截面在图的光滑覆盖空间中以对称微分延拓，因为图在余维一 étale，源光滑，而须延拓的集合余维至少二。从稠密开集的一致性知延拓也相容。

取 $S$ 为充分大且可除的 $kh$ 的一般成员，避开上述有限集，不含 $\overline W$ 或 $Z_{\rm sing}$ 中的任何曲线。$|kh|$ 的成员都连通，由 $H^1(Z,-kh)=0$ 可见，此消没用 Serre 对偶和 Kawamata–Viehweg。[GKPT, Proposition 3.11、Theorem 3.13 与 §3.10](https://arxiv.org/pdf/1511.08822#page=13) 给出 $S$ 上的限制图册及相容的 $\mathbf Q$-向量丛。取这个图册的有限整体覆盖 $\gamma:\widehat S\to S$，可用 [GKPT, §3.4 和 Remark 3.7](https://arxiv.org/pdf/1511.08822#page=10)。$\widehat S$ 为正规射影曲面，上面得到局部自由丛 $E$，满足
$$
 \operatorname{rk}E=3,\qquad \det E\simeq\mathcal O,\qquad
 \int_{\widehat S}c_2(E)=(\deg\gamma)\widehat c_2(T_Z)S.       \tag{3}
$$
这里用的是三维切丛的限制，而非曲面切丛。整体覆盖可以有分歧。

具体说明绝对 jet 在覆盖上的使用。在每个光滑三维图的切丛射影丛上取 $\mathcal O(m)\otimes p^*\mathcal O(mC'h)$ 的绝对主部列。将该列先限制到曲面图上方，再用整体覆盖到图的局部映射拉回。这些列可以粘合。具体地，在 $\widehat S$ 上去掉 $\gamma^{-1}(S\cap Z_{\rm sing})$ 的大开集上，各图给同一个从 $Z_{\rm reg}$ 上方拉回的外在 jet 丛，因为主部列在 étale 过渡下相容。$\mathbf P_{\rm lines}(E)$ 正规且删去部分余维二，故图间的向量丛同构及其逆、过滤与截面都由 Hartogs 唯一延拓，相容关系由稠密开集上的关系得到。各项为向量丛、短列局部裂，故拉回保持过滤和单射。原多项式截面在三维图上取绝对 jet 后也可一起拉回。这里没有把覆盖曲面的内蕴 jet 等同于该三维 jet。

对于 $\widehat S$ 中任一整曲线的正规化 $f$， 设 $\lambda=\mu_{\max}(f^*E)$。若 $\lambda>2C\deg f^*\gamma^*h$，在 $f^*E$ 的首个 HN 子丛的射影丛上按[斜率过大时的过滤](resultant.md#斜率过大强迫总消失阶)计算，得到 $0\le j<m/6$ 时每一主符号层的截面都为零。确实，三维图的余切丛拉回为 $E^\vee$，相对 Euler 列仍给原嵌入，因而最大斜率上界仍为
$$
 (-m+3j)\lambda+m C \deg f^*\gamma^*h<0 .
$$
故所取绝对 jet 均为零。该曲线在 $Z$ 中的像是一条曲线，一般点落在 $Z_{\rm reg}$，在该处图的 jet 即原空间 jet 的 étale 拉回。这使该像包含在 $\overline W$ 中，与 $S$ 的选取矛盾。

于是 $\zeta+2Cp^*\gamma^*h$ 在 $\mathbf P_{\rm lines}(E)$ 上 nef，$\zeta=c_1(\mathcal O(1))$。如[曲线到 Chern 数](resultant.md#从曲线到-chern-数)，其四次方非负，与 (3) 及射影丛公式一起给出
$$
 0\le(\deg\gamma)(24C^2 h^2 S-\widehat c_2(T_Z)S).
$$
在正规曲面上同样可以计算该交数，或拉到光滑解消计算。由 $S\sim kh$ 即得 (2)。

## 第二有理 Chern 类消失

设 $\rho(Z)\ge2$ 且 $c\ne0$。任取含 ample 整类 $A$ 的有理二维平面。对两条边界射线分别应用[切片次数界](slice.md)和[相邻极化的覆盖论证](pullback.md#相邻极化共用一个点)。对每端 $B$ 有无限子列的 ample Cartier 整类
$$
 D_i=t_iB+O(t_i^{-1}),\quad t_i\to\infty,\quad
 D_i^3\asymp t_i,\quad l_Z(D_i)\gtrsim t_i,\quad
 \varepsilon(D_i;x)\gtrsim t_i^{1/3}
$$
其中 $x$ 为很一般光滑点。取 $h=D_i$，$s$ 取充分小固定正数乘 $t_i^{1/3}$，于是 $C=O(t_i^{-1/3})$，(1) 最终成立。由 (2)
$$
 \widehat c_2(T_Z)D_i\le O(t_i^{1/3}) .
$$
除以 $t_i$ 得 $\widehat c_2(T_Z)B\le0$。两端合并给 $\widehat c_2(T_Z)A\le0$。

反向非负性用 [Lu–Taji, §2.B.4, 式 (2.3.2)](https://arxiv.org/pdf/1410.0063#page=7) 对 $(A,A)$-半稳定自反层应用有理 Bogomolov–Gieseker 不等式。归一化按 GKPT 的 Theorem 3.13，Lu–Taji 的不等式只取符号。等价地，一般高次曲面上由 Mehta–Ramanathan 保持半稳定，直接套用 Lu–Taji 的曲面不等式 (2.3.1)，再按 (3) 除以相应正倍数。以下检查半稳定性。对 $T_Z$ 的任一饱和子层，在 $\pi$ 的同构开集转移其泛点子空间，在 $T_X$ 中取饱和子层。其一阶类与 $\pi^*A$ 平方的配对等于原来的斜率分子，因为例外除子的贡献为零。$T_X$ 对每个 ample 类由 Ricci-flat 度量半稳定，取极限到 $\pi^*A$ 仍有斜率不等式。故 $T_Z$ 对 $A$ 半稳定。由平凡行列式得
$$
 \widehat c_2(T_Z)A=0 .
$$
由 [Lu–Taji, Theorem 1.2](https://arxiv.org/pdf/1410.0063#page=3)，$Z$ 是一个阿贝尔三维簇 $T$ 对有限群 $G$ 的商，作用在余维一自由。

## 阿贝尔商的曲线奇点

下面排除这种商有一维奇异集 的可能性。每个群元都是平移与保原点自同构的复合，记其线性部分为 $\rho(g)$。$T$ 不含非零真 $\rho(G)$-不变阿贝尔子簇。否则取到商阿贝尔簇的投影，拉回任一 ample 整类，再对 $G$ 求和，得非零非 ample 的不变 nef 整类。该和可由各仿射群元拉回线丛的张量积实现，带自然线性化，取 $|G|$ 次幂可使稳定子在纤维上平凡从而下降。于是 $Z$ 有非零有理 nef 边界类，矛盾。

若某个非恒等群元有一维固定分支，其固定集是 $\ker(1-\rho(g))$ 的平移，所取连通分支是其单位分支的平移，故 $T$ 包含椭圆子簇 $E_0$。其 $G$ 轨道所生成的阿贝尔子簇为整个 $T$，选出三个线性独立的椭圆子簇，求和即得 $E_0^3\to T$ 的同源映射。这里可逐条选取，每次选不在已有和内的子簇，维数恰增一。

置 $K=\operatorname{End}^0(E_0)$，它为 $\mathbf Q$ 或虚二次域。在线性部分下
$$
 W=\operatorname{Hom}^0(E_0,T)\simeq K^3
$$
是不可约 $K[G]$-模，因为任一非零真不变子空间的映射像生成非零真不变阿贝尔子簇。由 Schur 引理，$\mathcal D=\operatorname{End}_{K[G]}(W)$ 是除代数。其 $K$ 维数整除三，因为 $W$ 为其左向量空间。若维数为三，任取非标量元素，其生成的域扩张次数整除三且大于一，故 $\mathcal D$ 本身为三次域。$W$ 在它上面一维，所有 $\rho(g)$ 都在此域上线性。于是一个有非零不动向量的 $\rho(g)$ 只能为恒等，这与原非恒等群元有一维固定分支矛盾。

若 $\mathcal D=K$，取 $G$-不变极化。在该极化下 $\operatorname{NS}(T)_{\mathbf Q}$ 对应 $\operatorname{End}^0(T)$ 中的 Rosati 对称元，作用对应线性部分的共轭。由于 $\operatorname{End}^0(T)=\operatorname{End}_K(W)$，不变 Néron–Severi 类对应 $\mathcal D$ 中的对称元。正对合在 $\mathbf Q$ 上是恒等，在虚二次域上是复共轭，故对称部分为一维。因有限商拉回 $N^1(Z)_{\mathbf Q}$ 单射到不变部分，这与 $\rho(Z)\ge2$ 矛盾。

所以没有一维固定分支。余维一自由已排除二维固定分支。去掉有限个点后 $T\to Z$ 因而 étale 且底光滑。此时 $c(A)=0$。确实，一般高次 $A$ 截面避开这些点，在其附近 $\pi$ 是同构，因为光滑目标上 crepant 双有理态射必为同构。在该截面上 $T_Z$ 经有限 étale 覆盖平凡，故二阶交数为零。非负线性泛函 $c$ 既在 ample 锥内点 $A$ 为零就必恒零。这与假设矛盾。

## 零泛函与原题

当 $c=0$ 时直接由 [Oguiso–Sakurai 的双有理 $c_2$ 收缩分类](core.md#结论)得到秩超过一的终点只能是 $Z_7$。这完成定理。该例的实际光滑来源为 $X_7$，有[旧单元构造的立方 $294$ 的选择](https://github.com/TheorySwampland/calabi-yau-threefold/blob/82c442eae87668790e0afd82f610fde7358cef9d/research/calabi-yau-threefold-deformation-finiteness-3/work/core-chern-cone.md#explicit-klein-selector)。

采用 [OpenAI 数值半丰沛性](../source.md#外部覆盖)后，按[原模型上的收缩](core.md#对原题的意义)和[纤维化情形的已有有界性](../source.md#外部覆盖)，现在只需处理**秩一的可达 canonical 终点**。具体的充分条件是它们的原始 ample Cartier 生成元立方有统一上界。该生成元拉回到原光滑模型是整 nef-big 线丛。这里的秩为 Cartier 秩，允许额外 Weil 类和正维奇异集。光滑秩一本身也在这个剩余问题内。

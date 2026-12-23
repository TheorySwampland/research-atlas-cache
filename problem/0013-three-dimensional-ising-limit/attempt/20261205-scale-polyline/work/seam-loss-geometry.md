# 第一次受阻后的普通根切断了哪些磁路

取固定边长比的三维临界自由盒 \(H\)，\(Y=\sum f_x\sigma_x\) 为四枚预定正体窗的和，令 \(V=G_H(Y,Y)\)。对确定的站集 \(T\) 写 \(X(T)=1-G_{H-T}(Y,Y)/V\)，删端在余图给零。普通根 \(C\) 由按 \(f_af_bG_H(a,b)/V\) 选出的两端、一份 \(ab\) 有源整数电流和一份独立真空产生，取两端的整个并图分量。一次共有边试验受阻后，根律由原律乘 \(X(C)/E X\)，记为 \(\mu_*\)。以下用另一张**独立的原模型** FK 图给每份 \(C\) 一份可累计的下盖，不需要重新平衡穿孔图。另给出在本三维尺度上必然不足的两类几何见证。[条件重试与原窗四阶的关系](seam-repeat-loss.md#三次抽取与一次条件概率)

## 在同一张原 FK 图上先试切断

在有限零场铁磁图 \(H\) 抽自由 FK-Ising 开键图 \(\omega\)，记 \(F(A)=\sum_{x\in A} f_x\)。每个开分量 \(A\) 先有磁质量平方 \(F(A)^2\)。从已抽的图中直接删掉 \(T\)，枚举 \(A\setminus T\) 在剩余开键中的分量 \(D\)，记录
\[
 b_\omega(T)=\sum_{A\in\omega}
             \left[F(A)^2-\sum_{D\subset A\setminus T}F(D)^2\right].
                                                                    \tag{1}
\]
每个括号非负。写 \(B(T)=E_{\mathrm{FK},H}b_\omega(T)/V\)。源窗两端落在不同碎片的有序对和任何一端被删的对都在这里付一次。对**每个确定 \(T\)**，
\[
                          B(T)\le X(T).                              \tag{2}
\]
事实上 \(E\sum_A F(A)^2=V\)。全图开键限制到 \(H-T\) 后，在随机序上支配 \(H-T\) 的自由 FK 图，故其平均剩余磁质量平方之和至少为 \(G_{H-T}(Y,Y)\)。

还可精确指出 (2) 漏下多少。设 \(\eta\) 服从 \(H-T\) 的自由 FK，先将已删站作为零窗权孤点放回。\(S(\eta)\) 是这张图的分量窗质量平方和。令 \(E_T\) 为至少有一个端点落进 \(T\) 的键，\(v_e=e^{2J_e}-1\)。定义
\[
 W_T(\eta)=\sum_{\xi\subset E_T}\prod_{e\in\xi}v_e\,2^{-r_\eta(\xi)},
\]
其中 \(r_\eta(\xi)\) 是加回 \(\xi\) 时减少的分量数。全图在保留键上的边缘律，相对于自由余图的密度为 \(W_T/EW_T\)，由 FK 分量权直接求和。随着 \(\eta\) 增加，\(r_\eta(\xi)\) 非增，故 \(S,W_T\) 均递增。恰有
\[
 X(T)=B(T)+
  \frac{\operatorname{Cov}_{H-T}^{\mathrm{FK}}(S,W_T)}
       {V E_{H-T}^{\mathrm{FK}} W_T}.                               \tag{3}
\]
这份协方差由 FKG 非负。在同一枚 \(C\) 上，两次独立抽原 FK 图，各自按原图中已连通的磁端对取样，检查删 \(C\) 后这对端点是否已被分开。其共同成功率便是 \(E_C B(C)^2\)。真实条件重试率及严重损失事件满足
\[
 \rho=\frac{E X(C)^2}{E X(C)}\ge\frac{E B(C)^2}{E X(C)},\qquad
 \mu_*(X\ge\epsilon)\ge
 \frac{\epsilon\,\Pr_C(B(C)\ge\epsilon)}{E X(C)} .                  \tag{4}
\]
这里的磁端对联合试验可先按磁二点取 \(a,b\)，再抽条件 \(a\leftrightarrow b\) 的 FK 图。等价地，先用 \(\sum_A F(A)^2/V\) 对普通 FK 图作偏置，再按同簇磁质量取端。式 (1) 用普通 FK 平均时已经放入了这个磁质量权。用已受阻的根律亦有 \(\rho\ge E_{\mu_*}B(C)\)。

在条件 \(a\leftrightarrow b\) 的这份试验中，令 \(P\) 是删掉单站即可使原标记对失连的站集，包括两端。取其一访、二访率 \(\pi_z,\pi_{zz'}\)，已对红色磁端和独立 FK 图平均。任给确定的孔 \(T\) 及非负权 \(w_z\)，当分母非零时有
\[
 B(T)\ge\Pr(P\cap T\ne\varnothing)
       \ge \frac{(\sum_{z\in T}w_z\pi_z)^2}
                    {\sum_{z,z'\in T} w_z w_{z'}\pi_{zz'}} .         \tag{5}
\]
因为原图一旦有一枚这种割点落入 \(T\)，余下的开边中已不可能有绕路；再对割点命中数作二矩估计。可以对每份实际 \(C\) 选择 \(w\) 并取上确界。相同分量在 \(C\) 的多个站上同时失去若干支路时，(1) 还收下单站均非割点的共同切断。现有的原整数电流单单位桥在加其余开键后可能已有旁路，它本身不能代作 (5) 的 FK 割点。[真实整数桥的删边强度积分](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/magnetic-component-deletion.md)

例如只删一条 \(e=uv\) 时，可直接区分这两种费用。固定不相同的普通磁端 \(a,b\)，在 \(D=H-e\) 的自由 FK 图中记 \(A=\{a\leftrightarrow b\}\)，\(U=\{u\leftrightarrow v\}\)。令 \(J\) 为 \(A\) 不成立、加 \(e\) 即使它成立的事件。记 \(t=\tanh J_e\)。精确展开一条铁磁键得
\[
 G_H(a,b)-G_D(a,b)
  =\frac{t}{1+tG_D(u,v)}
    \left[\Pr_D(J)+\operatorname{Cov}_D({\bf1}_A,{\bf1}_U)\right].
                                                                    \tag{6}
\]
第一项乘系数恰是全图 FK 中 \(e\) 开且为 \(ab\) 割边的概率。在余图 \(u,v\) 分离时，加开 \(e\) 的相对权是 \(v_e/2\)，否则为 \(v_e\)，给出系数与协方差。也可以在自旋的加键公式中展开四端偶数事件得到同式。

## 一条细管及一张几何隔面的费用

现取原 \(3/2\) 分支的共同好尺度 \(L\)。将窗权选为总质量有界、每站至多 \(C/L^3\)，则 \(V\asymp h\)，其中 \(h\asymp q(L)=L^{-3/2+o(1)}\)。对整个固定宽度比盒内每个 \(z\)，\(\sum_x f_xG_H(x,z)\le C h\)，这是有限自由图受无限图支配及在包含该盒的平移立方体求和的直接结果。故一枚原 \(YY,0\) 源分量在 \(z\) 的准确一访率
\[
               \Pr(z\in C)=G_H(Y,z)^2/V\le C h.                     \tag{7}
\]

对任意确定 \(T\)，写 \(N_r(T)\) 为其格距不超过整数 \(r\) 的邻域（在盒内）。从原 \(YY\) 有源电流中取一条从第一端到第二端的有序奇边骨架。若该骨架避开 \(T\)，则在任意 \(H-T\) 真空的共有边试验中这条路已保证成功。因此对任意 \(1\le r\le L\)，有
\[
                      X(T)\le C\,\frac{h}{r}|N_r(T)|.                \tag{8}
\]
若骨架碰到 \(T\)，且至少一端在 \(N_r(T)\) 外，它在 \(N_r(T)\) 内必含至少 \(r\) 个不同格点。其期望占据数以上式 (7) 之和上盖，因为骨架包含在有源加真空的完整分量内。若两端都在 \(N_r(T)\)，第一端的原边缘概率逐站至多 \(f_xG_H(x,Y)/V\le C/L^3\)，故此项至多 \(C |N_r(T)|/L^3\)。本尺度上 \(1/L^3\le C h/r\)，可并入 (8)。同一点被两端选中时按后项收费。[有序骨架与四源首次相遇](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/first-backbone-meeting.md)

特别，若 \(T\) 落在有界条、总格长 \(O(L)\) 的线的 \(s\) 邻域中，\(1\le s\le L\)，每条线按步长 \(s\) 分段覆盖，给 \(|N_s(T)|\le C Ls^2\)。所以
\[
                        X(T)\le C h L s .                            \tag{9}
\]
即使一条受阻报告完整穿过了这样的管，一条独立重试因**单删这些站**受阻的概率也至多如 (9)。粗细 \(s\le L^{1/2-\epsilon}\) 时这项消失。反过来，若真有 \(X(C)\ge\epsilon\)，则同时对所有 \(r\le L\) 有 \(|N_r(C)|\ge c\epsilon r/h\)。这扣除了只靠一条稀薄宏观路径和某个小尺度首碰位置的方案。已有近根下界能证明附近的两源相会，(8) 中的另一条磁腿仍要按固定**原窗**抽取。

还有一个独立的三维限制。式 (7) 给 \(E|C|\le C L^3h\)。若想让 \(C\) 在普通立方格的顶点意义下断开任意固定两枚相隔宏观距离的正体积子盒，至少要删 \(cL^2\) 个站。证明可在两盒中各取边长 \(cL\) 的小立方，沿两中心连线用一束间隔固定格常数的平行线连接两个小立方。选中心位移绝对值最大的一轴为主轴，逐格横坐标以两段辅助轴步进跟踪同一条离散中心线，将其在横截面作间距至少三格的整数平移。各路横移形状相同，每一主轴层的两个辅助步长均至多一，因而这些格路互不共享顶点。稍缩小束的截面使其留在大自由盒内，就得 \(cL^2\) 条不交路。由 \(E X\ge c/\log L\) 及 \(X\le1\)，第一次受阻后仍有
\[
 \mu_*\big(C\text{ 在原格中把两枚正体积子盒完全断开}\big)
       \le C Lh\log L=L^{-1/2+o(1)}.                               \tag{10}
\]
此费用也上盖要求 \(C\) 形成任何一面完整固定比例隔面的事件。它已小于目标的逆对数条件率。可行的三维估计要针对实际磁路的断裂，例如 (1) 中的分量碎裂或 (3) 中两种开边几何的正相关；一个确定空间割面要求得太多。式 (5) 的条件枢纽命中概率目前还没有无界尺度的固定下界。

## 先看原有源色，能逐份预言补真空后的严重损失

先只抽根的端点 \(a,b\) 及 \(ab\) 有源色，记其连通 \(a,b\) 的**奇边分量**为 \(S\)。条件记录含 \(a,b\) 及 \(S\) 的完整奇边报告；两端相同可只留孤立的标记点。暂缓抽取后来形成 \(C\) 的真空。在此时得到的 \(S\) 前，用第三份独立 \(YY,0\) 实验的完整根 \(K\) 测容量
\[
 H(S)=\Pr(K\cap S\ne\varnothing\mid S),\qquad
 H(S)\ \ge\ E[X(C)\mid S]\ \ge\ 1-\sqrt{1-H(S)}\ \ge\ H(S)/2.    \tag{11}
\]
对有序骨架 \(\Gamma\subset S\) 也可在右端改用 \(H(\Gamma)\)；若只想保留骨架记录，可先固定 \(S\) 及计算骨架所需的内部奇偶信息再条件化。粗粒化时因此可以先在真正到达的奇边路径上选测试权，补入的真空及独立重试仍使用当层真实的原律。

为证 (11)，先冻结整份第一色 \(n^{ab}\)，添真空得 \(C\)。再把所添真空改为另一有源色 \(n^{cd}\)。若两对源不通，普通根 \(C\) 的内部第二色和出边与加真空时相同，补图中第二色改为 \(cd\)。所以真实两源的条件不通率恰是
\[
 E_0[G_{H-C}(c,d)/G_H(c,d)\mid n^{ab}].
\]
先对 \(c,d\) 用原 \(YY\) 磁端权积分，再仅保留 \(S\)，其补数就是 \(r(S)=E[X(C)\mid S]\)。旧的单侧比较对每份 \(S\) 及固定 \(c,d\) 已给 \(H_{cd}(S)\le 1-(1-r_{cd}(S))^2\)。其证明在 \(H-S\) 内先抽 \(cd,0\) 分量 \(T'\)。写 \(\gamma=G_{H-S}(c,d)/G_H(c,d)\)，\(A\) 为分别在整图和 \(H-S\) 删除 \(T'\) 的无源配分比之比，\(B\le1\) 为 \(T'\) 至 \(S\) 各键正偶整数全空的概率因子。有 \(1-H_{cd}=\gamma E A^2\)、\(1-r_{cd}=\gamma E(AB)\)，Cauchy–Schwarz 即得逐报告的不等式。反向写 \(z_D\) 为去除全体 \(\cosh J_e\) 后的零源偶图高温配分和。各直接键的余弦因子消去，给 \(A/B=z_{H-S}z_{H-T'}/(z_H z_{H-S-T'})\le1\)。确实，\(\log z\) 在不同键强上的混合导数为非负能量协方差，且 \(z\) 随加键增加。两删集重叠的直接键已在分母整图中，仍给此方向。因此 \(A^2\le AB\)，即 \(r_{cd}\le H_{cd}\)。端点落在 \(S\) 或 \(\gamma=0\) 直接成立。以固定的红色磁端权积分，平方的 Jensen 不等式给 (11)。[固定端点的逐报告比较，式 (11)–(14)](https://github.com/TheorySwampland/ising-model/blob/main/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro/work/fixed-endpoint-path-defect.md#2-fixed-endpoint-comparison-on-an-arbitrary-finite-graph)

由 (11)，在“独立完整根真实碰到 \(S\)”的试验中，\(S\) 的边缘密度正比于 \(H(S)\)；在“第一次共有边重试受阻”的试验中，密度正比于 \(r(S)\)。两个已成功实验的**本色分量报告**逐份相对密度均介于 \(1/2\) 与 \(2\) 之间。若关心先后两枚独立完整根都实际碰到同一份 \(S\) 的条件率，则有 \(\rho\ge E H(S)^2/(4E H(S))\)。因而这份几何实验若给固定条件率，就能推出原场非高斯子列。

也可直接保留第一色的完整正整数支撑分量 \(S^+\) 及内部整数。此时出边在该色上全为零，上述 \(B\) 改为一，且 \(A\le1\)，两向比较及其条件律结论原样成立。

设某个只看本色报告的事件 \(\mathcal G\) 在普通取根时概率为 \(p_L>0\)，且在该事件上 \(H(S)\ge t\)，其中 \(0<t\le1\)。在同一枚 \(S\) 后补真空，利用 \(E[X{\bf1}_{X\ge t/4}\mid S]\ge E[X\mid S]-t/4\)，得
\[
        \mu_*(X\ge t/4)\ge \frac{t\,p_L}{4 E X}.                    \tag{12}
\]
还可直接使用所有重试阶数。写 \(d=-\kappa_4(Y^4)/V^2\)，\(\gamma=(V\min_j y_j^2)^{-1}\le\sqrt{d/12}\)，\(y_j\) 是 \(Y\) 的 Lee–Yang 零点高度。由 (11)，对凸增函数 \(x e^{x/(2\gamma)}\) 条件作 Jensen，再用已受阻根的指数矩，得
\[
  E_S\!\left[\tfrac12 H(S)e^{H(S)/(4\gamma)}\right]
       \ \le\ E_C[X e^{X/(2\gamma)}]\ \le\ C\,d .                    \tag{13}
\]
故原本色报告中若有固定命中率 \(t\) 的份额 \(p_L\)，有 \(d\ge c_t/(1+\log(1/p_L))^2\)（用 \(d\le2\)）。证明 \(p_L\ge c(\log L)^{-A}\) 即把原四阶下界提高到 \(c_{t,A}/(1+\log\log L)^2\)。固定正份额则给非高斯子列。这一步用的是重试在**同一枚原本色根**上的条件，而只用一次四源接通的无条件比较会给 \(d\ge c_t p_L\)。[首次受阻后的全部重试阶数，式 (9)](seam-repeat-loss.md#反向设计修改模型的损失可以按熵计)

在宏观内盒 \(U\) 上有 \(G_H(Y,z)\asymp h\)。对 \(S\cap U\) 上任一事后选出的概率荷 \(\lambda\)，三维磁二点给
\[
 H(S)\ \ge\ \frac{c h}{\mathcal E_G(\lambda)},\qquad
 \mathcal E_G(\lambda)=\sum_{z,z'}\lambda_z\lambda_{z'}G_H(z,z').  \tag{14}
\]
这是独立 \(YY,0\) 查询在 \(\lambda\) 上的一访和两访不等式。一访为 \(\sum_z\lambda_z G_H(Y,z)^2/V\ge ch\)，两访至多为 \(2\sum_{z,z'}\lambda_z\lambda_{z'}G_H(z,z')G_H(Y,z)G_H(Y,z')/V\le C h\mathcal E_G(\lambda)\)。因此 (12)–(13) 中可只要求原路径在这份报告上能实际放出自能 \(O(h)\) 的单位荷。

给一个可用到多个尺度的充分条件。将 \(U\) 分为二幂立方直至单格。在每层把父块的荷分配到原本色根占据的子块，使每层块荷 \(w_B\) 相加为一、子荷加回父荷。令 \(k\) 为从边长 \(L\) 起算的层数，末层 \(K=\lceil\log_2 L\rceil+O(1)\)。在共同前缀记录上取 \(3/2<\alpha<2\)，有
\[
 \mathcal E_G(\lambda)\le C h\sum_{k=0}^{K}
                  2^{\alpha k}\sum_{B\text{ 于 }k} w_B^2.           \tag{15}
\]
以两点距离的二幂环分组，距离至多 \(L2^{-k}\) 者同处一个或相邻的有限多个该级盒，故该类点对荷至多 \(C\sum_B w_B^2\)。在相应环上用 \(q(c L2^{-k})\le C h2^{\alpha k}\) 即得。最末同点项用同一前缀界。于是例如在某份真实骨架报告上，能逐级分出 \(\sum_B w_B^2\le A\,2^{-(\alpha+\eta)k}\)，其中 \(A,\eta>0\) 固定，就有固定的 \(H(S)\)。也可直接用 (15) 的总和有界，允许少数层分荷集中。此处只是每份合格报告的充分条件，未证这种报告在三维有逆对数份额。仓内已能把实际占据的局部平方荷分给同一骨架的不同盒；在临界剩余分支，仍须给满足 (14) 的原荷在**报告之间**占多少概率。[骨架实际占据及盒重抽](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/backbone-cell-charge.md#在同一条原骨架上按盒重抽占据再分配平方电荷)

## 普通磁容量的稀有尾已受到平方泡控制

写 \(\chi=\chi_L,\ h=\chi/L^3,\ J_L=h\chi,\ B_L=\sum_{Q_L}G_\infty(0,z)^2,\ u=J_L/B_L\)。在未闭合的 \(u\to0\) 子列，取固定宏观内盒 \(W\) 和有固定比例缓冲的内扩盒 \(U\)。令 \(S^+\) 为原有源色正整数支撑的完整标记分量，包含奇边分量 \(S\) 及有序骨架。对任何看过 \(S^+\) 后在 \(S^+\cap W\) 选择的子集 \(T\)，沿上述同列有
\[
 \Pr\!\left(h\,\operatorname{Cap}_{G_H}(T)\ge t\right)
       \le C\exp[-c\sqrt{t/u}]\qquad(t>0).                          \tag{16}
\]
特别，若原本色根上的普通容量以概率 \(p_L\) 提供固定的 \(t>0\)，必须有 \(u\ge c_t/(1+\log(1/p_L))^2\)。而同列原四源早已给 \(d\ge c u\)。所以即使成功证明 (15) 的好分荷出现在逆对数份额的报告中，将这种**普通容量**再经 (13) 传回，也不能提高原下界的阶。若 \(B_L/J_L\) 比 \((\log\log L)^2\) 增长更快，(16) 本身就排除了每个固定逆对数幂的概率下界。此结论对固定中央窗中的容量成立，不上盖真正的 \(H(S)\)。[红容量的原均值上盖，式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/magnetic-capacity-scale.md#共同的红容量上盖) · [原确定四端的 \(J_L/B_L\) 下盖](interior-transfer.md#在盒内计算重复相遇)

证明须用上述旧结果的**逐报告**形式。给定 \(S^+\) 及其内部整数，令 \(N=|C\cap U|\)，其中 \(C\) 由同一第一色补上独立真空得到。对每份报告都可用
\[
                   B_L\operatorname{Cap}_{G_H}(T)
                         \le C E[N\mid S^+].                          \tag{17}
\]
原证明先以双真空三访对每份确定荷求和，再比独立双真空根碰 \(S^+\) 与真实补真空的到站率，两者相差至多两倍。将其用于当前固定边长比自由盒时，需要同一盒内的平方泡。对 \(z\in W\)，六面比较在 \(z+Q_{cL}\subset U\) 给 \(G_H(z,x)\ge [G_\infty(z,x)-Ch]_+\)，从而
\[
 \sum_{x\in U}G_H(z,x)^2\ge B_{cL}/2-C L^3h^2\gtrsim B_L .
\]
最后一步用 \(B_{cL}\asymp B_L\) 和 \(u\to0\)。上界用无限格即可。故 (17) 中的根律及容量核确属同一张自由盒。[原逐报告式 (3) 及双真空三访](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/reflected-root-contact.md#覆盖一枚本色根已经花掉整个平方泡)

对 \(m\ge1\)，\(m\) 个标记站的完整有源根访问率受所有排序的磁腿链上盖，链和的系数为 \(d_{m+1}/(2^m m!)\)，其中 \(d_j=|(\log\cosh)^{(2j)}(0)|\)。将两磁端按 \(Y\) 积分，每条链两端乘积除以 \(V\) 至多为 \(C h\)。在 \(U\) 求和，第一站花 \(C L^3\)，其余每站花 \(C\chi\)。所以
\[
           E N^m\le C^m(2m+2)!\,\chi^m,\qquad
           \|h\operatorname{Cap}_{G_H}(T)\|_m\le C m^2 u .
\]
后式由 (17) 和条件 Jensen 得到。对 \(m\) 优化即得 (16)。这里保留了链和前的 \(d_{m+1}\)，现有估计给的是平方根指数的尾。[原有源根的全阶访问链，式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/conditional-arc-scale.md#每组带固定标签的访问)

反向也能看清门槛。对 \(S^+\cap W\) 本身，若已知 \(m_1=E|S^+\cap W|/\chi>0\)，旧文一盒的低势分配给 \(E[h\operatorname{Cap}(S^+\cap W)]\ge c u a\)，其中 \(a=m_1/[1+\log_+(1/m_1)]^2\)。结合上面的二矩界和 Paley–Zygmund，至少有 \(c a^2\) 的原报告达到 \(c' u a\) 的容量读数。这里的下盖随 \(u\) 缩小；把它当作达到固定门槛的概率会改变事件。上述旧证明中的站数和局部势在同一完整本色分量上计算。[在内胞按首次获得的站数支付，式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/magnetic-capacity-scale.md#在内胞按首次获得的站数支付)

## 真实首碰多出的量可以逐份保留

可以将 (14) 中二矩舍弃的部分单独取出来。在已冻结的 \(T=S\cap W\ne\varnothing\) 上取**全支撑**的非负单位荷 \(\lambda\)，其能量不超过最小值的两倍。有限集上给极小荷掺入足够少的均匀荷即可。令 \(K\) 为独立的 \(YY,0\) 查询，\(Z=\sum_{z\in T}\lambda_z{\bf1}_{z\in K}\)，在 \(K\) 的原律上乘 \(Z/EZ\) 得到标点律 \(\widehat P\)。在这份律下 \(Z>0\)，且
\[
 H(T)=EZ\,\widehat E(Z^{-1})
     \asymp h\,\operatorname{Cap}_{G_H}(T)
                     \,(\widehat E Z)(\widehat E Z^{-1}).            \tag{18}
\]
具体地，\(EZ\asymp h\)，并有 \(E Z^2\asymp h\mathcal E_G(\lambda)\) 的**两侧**界。上侧见 (14)。下侧先在 \(z\) 处按实际访问换源，从 \(az,zb\) 两源的并分量读取 \(z'\)。命中 \(z'\) 的概率至少为 \(az\) 源加真空命中 \(z'\) 的概率：从 \(z'\) 反查双真空分量，给两色加源的避免似然为两枚不大于一的余图磁腿比之积，只给第一色加源时只留第一因子。乘回 \(G(a,z)G(z,b)\)，得 \(G(a,z')G(z',z)G(z,b)\) 下盖。对窗端和两枚荷标求和即得。[双源根相对单腿的逐标命中比较](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/macroscopic-root-switch.md#从目标反向揭示实际颜色)

精确地 \(\widehat E Z=E Z^2/EZ\)，而 \(\Pr(Z>0)=EZ\,\widehat E Z^{-1}\)。两式相乘后用全支撑和近极小能量即为 (18)。令 \(\Xi(T)=(\widehat E Z)(\widehat E Z^{-1})\ge1\)。如果在比例 \(p_L\) 的原本色报告上有 \(H(T)\ge t\)，那么至少 \(p_L/2\) 的报告同时有
\[
                 \Xi(T)\ge
                 \frac{c\,t}{u[1+\log(1/p_L)]^2}.                   \tag{19}
\]
由 (16) 先丢掉 \(h\operatorname{Cap}\) 超过 \(C u[1+\log(1/p_L)]^2\) 的报告，余下用 (18)。故在普通容量证书确有困难的尺度上，仍可追的是**同一份**已访问的独立磁根内，荷占据的均值和倒数均值之积。若要改善现存对数阶，两者的乘积必须在所需份额的报告上增长。已有的一访、两访及容量上盖尚未给出这个频率的下界。

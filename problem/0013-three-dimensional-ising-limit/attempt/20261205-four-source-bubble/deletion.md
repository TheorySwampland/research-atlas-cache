# 真空删簇后，磁预测系数改变多少

固定有限自由宿主 \(H\)，\(G\) 为零场 Ising 二点矩阵。对非负磁窗 \(f\)，记 \(F=Gf,\ V=f^\mathsf T Gf>0\)。蓝端按 \(f_af_bG(a,b)/V\) 抽取，\(K\) 是其有源电流与独立同温真空的并图中含端点的分量。另固定靶 \(T\)，或先冻结一枚独立本色红根再选 \(T\)。记
\[
 L_H(T)=V\Pr(K\cap T\ne\varnothing),\qquad
 P_H(T)=F_T^\mathsf T G_{TT}^{-1}F_T .
\]
空靶时均为零。\(P\) 是在靶上观测自旋、线性预测 \(M_f\) 所能解释的未归一方差。已知 \(L\ge P\)，且在剩余平方边际，全红根 \(S\) 的 \(EP_H(S)/V\lesssim J_R/B_R\)。以下把差额写成每次揭露后**重新拟合**系数产生的平方和，并在三维格的相邻二点靶上估计其中的严格增益。[既有整根线性预测及真实命中差额，式 (1)、(3)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/root-magnetic-linear-prediction.md)

## 每次揭露后的精确增量

取另一份独立双真空。当前域为 \(D\)，剩余靶 \(A=T\cap D\)。只要 \(A\ne\varnothing\)，从中任选 \(z\)，揭出其双真空分量并整簇删去，余域为 \(D'\)，余靶 \(A'=T\cap D'\)。选择可依此前报告，未揭部分仍服从当前自由域的双真空律。记 \(F_D=G_D f\)，并令
\[
 \alpha_D=(G_D)_{AA}^{-1}(F_D)_A,\qquad
 \Delta_D=(\alpha_{D'}-\alpha_D|_{A'})^\mathsf T
             (G_{D'})_{A'A'}(\alpha_{D'}-\alpha_D|_{A'}).
\]
无剩余靶时 \(\Delta_D=0\)。矩阵严格正定来自有限耦合自旋测度的全支撑。则对任何这样的揭露次序，
\[
 L_H(T)-P_H(T)= E_{00}\sum_{\rm 步}\Delta_D .                        \tag{1}
\]
只累计可从报告中识别的一部分步，仍是严格意义上的下界。

证明用双真空的一站清除恒等式。在删去的坐标补零，有 \(E[G_{D'}\mid D,z]=G_D-vv^\mathsf T\)，\(v=G_D(\cdot,z)\)；全部靶清完时 \(L_H(T)=E\sum_{\rm 步} F_D(z)^2\)。这是在 \(z\) 一访换源并按其完整分量分解所得的既有秩一公式。[有序清除与命中矩阵，式 (8)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/reflected-root-contact.md)

对任意当前靶系数 \(\gamma\)，令 \(Q_D(\gamma)=2\gamma^\mathsf T(F_D)_A-\gamma^\mathsf T(G_D)_{AA}\gamma\)。其最大值为 \(P_D(A)\)，最优系数为 \(\alpha_D\)。在 \(D'\) 继续用旧系数在 \(A'\) 上的限制，最大值与这一读数之差恰为 \(\Delta_D\)。由秩一公式及 \(v_A^\mathsf T\alpha_D=F_D(z)\)，
\[
 E[Q_{D'}(\alpha_D|_{A'})\mid D,z]=P_D(A)-F_D(z)^2.
\]
条件求和直至空靶即得 (1)。因此只揭到一个停时 \(\tau\)，用已付出的 \(\sum_{i<\tau}F_{D_i}(z_i)^2\) 加上余域的 \(P_{D_\tau}(A_\tau)\)，其期望比初始预测高出恰好 \(E\sum_{i<\tau}\Delta_{D_i}\)。这使不同阶段的改进可以相加。

另有一个方便逐站检验的等价式。将初始 \(\alpha=\alpha_H\) 在 \(T\) 外补零，记 \(g=f-\alpha\)，则
\[
 L_H(T)-P_H(T)=E\sum_{\rm 步}[(G_D g)(z)]^2 .                       \tag{2}
\]
确实，矩阵 \(G-EG_{H-C(T)}\) 在 \(T\) 的行列等于原 \(G\)，其中 \(C(T)\) 为双真空所有触靶分量的并。将 \(f-\alpha\) 代入此矩阵的二次型，交叉项及 \(\alpha\) 项合并为 \(-P_H(T)\)，再用秩一公式即可。(1) 每次重新拟合，(2) 全程冻结初始系数。

在四点圈 \(0,1,2,3,0\) 上可直接枚举一次。取各边 \(\tanh\beta=3/5\)，\(T=\{0,1,2\}, f=\mathbf1_{\{3\}}\)。每色每边分零、正偶、奇三态，权比 \(4:1:3\)，只保留各站奇度为偶的记录。对两色记录枚举，得 \(P=225/353,\ L=84609/124609\)，总差 \(5184/124609\)。按 \(0,1,2\) 查询，全部差额都在第一步出现；按 \(1,0,2\) 查询，头两步分别给 \(46656/2118353,\ 41472/2118353\)，第三步为零。这也检验了 (1) 在跳过已删站时的计数。

## 相邻二点已出现与一访同阶的严格增益

取 \(T=\{y,z\},\,y\ne z,\ t=G(y,z)\)。先删 \(y\) 的双真空分量，余域为 \(D'\)。\(z\) 存活的概率为 \(1-t^2\)，且 \(E F_{D'}(z)=F(z)-tF(y)\)。故
\[
 \begin{aligned}
 L_H(T)&=F(y)^2+\frac{[F(z)-tF(y)]^2}{1-t^2}\\
       &\quad +(1-t^2)\operatorname{Var}\!\left(F_{D'}(z)\mid z\in D'\right).
 \end{aligned}                                                        \tag{3}
\]
第一行是 \(P_H(T)\)。在原三维最近邻格、精确临界温度，取内平台上的两枚最近邻 \(y,z\)，\(f(x)=\varphi(x/R)\) 为固定非负光滑宽窗，\(\chi_R=\sum_{Q_R}G\)。对充分大 \(R\) 有
\[
             c\,\chi_R^2\ \le\ L_H(T)-P_H(T)\ \le\ C\,\chi_R^2 .       \tag{4}
\]
这里 (4) 取全格自由态，亦可固定 \(R\) 后用充分大的自由盒逼近。

为证，在双真空中分别指定 \(C_y=\{y\}\) 和 \(C_y=Q_1(z)\setminus\{z\}\)。后一个集合最近邻连通、包含 \(z\) 的全部邻点。在两个事件上 \(z\) 都存活，余场 \(F_{D'}(z)\) 分别是 \(F_{H-y}(z)\) 与 \(f_z\)。每个事件均有与体积无关的正概率。具体地，对指定连通集 \(B\)，可在它的生成树上每边给第一色两个单位，其余接触 \(B\) 的边取零，第二色在所有接触边取零。外面仍是两份自由真空，其配分比平方至少为 \(\exp[-2\beta_c|E(B)|]\)，\(E(B)\) 为所有接触 \(B\) 的边。树边数固定，给出的概率下界严格为正。

由删区单调性及一访恒等式，\(F_{H-y}(z)\ge F(z)-tF(y)\)。在内平台 \(F(z)\asymp\chi_R\)，平移光滑窗给 \(|F(z)-F(y)|\le C\chi_R/R\)，\(f_z=O(1)\)，最近邻的 \(t<1\) 固定。因此两个存活事件上的余场差至少为 \(c\chi_R\)。用条件方差的两个独立副本可得 (4) 的下界；一访并界 \(L_H(T)\le F(y)^2+F(z)^2\) 给上界。除以宽窗方差 \(V\asymp R^3\chi_R\)，二点靶的确给出量级为 \(\chi_R/R^3\) 的额外命中。

## 一枚红根上能相加的部分

取宿主内部的有限靶 \(T\)，令 \(T_1\) 为其中在 \(Q_1(z)\setminus\{z\}\) 有另一个靶点的全部 \(z\)。有一个与 \(T\) 无关的 \(c>0\) 使
\[
           L_H(T)-P_H(T)\ \ge\
                    c\sum_{z\in T_1}(f_z-\alpha_z)^2 .                \tag{5}
\]
对每个 \(z\in T_1\) 事先选定一名邻靶 \(y\)，再把全部靶随机排序。在 \(y\) 先于 \(z\)、且 \(C_y=Q_1(z)\setminus\{z\}\) 时，\(z\) 在原双真空中就是孤点。轮到 \(z\) 时六个邻点全已删去，\(G_D(z,\cdot)=\mathbf 1_z\)。因此 (2) 中该步恰付 \((f_z-\alpha_z)^2\)。次序事件概率为一半，几何事件有上述统一正概率。逐靶求和即可，不要求各屏蔽事件独立。公式中的 \(\alpha\) 由整个 \(T\) 共同确定，因此不能把 (4) 的二点增益按红根边数直接相乘。

这一局部下界本身还付不起剩余平方泡。确实 \(G_{TT}\succeq c I\)：给定一个奇偶子格，另一个子格的自旋条件独立，每站条件方差至少为 \(\operatorname{sech}^2(6\beta_c)\)，选择系数平方和较大的子格即可。因此 \(\|\alpha\|_2^2\lesssim P_H(T)\)。若 \(T=S\) 是同窗抽取的普通本色根，\(S\) 包含于加真空后的根，而后一根的一访律为 \(F(z)^2/V\)。故 \(E\sum_{z\in S} f_z^2\lesssim\chi_R\)。在 \(q(r)=r^{-3/2+o(1)},\ J_R/B_R\to0\) 的剩余端点，由整根线性预测上盖，(5) 右侧除以 \(V\) 后，其期望至多为 \(C[J_R/B_R+R^{-3}]\)。

另一方面令 \(d_R=-\kappa_4(M_f)/V^2\)。原两根的直接相交与单侧增广比较给 \(d_R/3\le E_S L_H(S)/V\le d_R\)。结合 (1) 得
\[
 \frac{d_R}{3}-C\frac{J_R}{B_R}
     \ \le\ \frac1V E_{S,00}\sum_{\rm 步}\Delta_D\ \le\ d_R .          \tag{6}
\]
取全根时可先对 \(S\cap Q_N\) 应用有限靶恒等式，作自由耗尽并令 \(N\) 增大；命中概率和最优投影各自单调有界，(6) 中的期望和按此极限理解。于是剩余分支上，找到一列尺度使可辨认的若干揭露阶段在 (1) 中贡献正比例的 \(V\)，就足以得到原磁窗的非高斯子列。两点方差的局部下界已经严格为正，能否在多站相互屏蔽后留下宏观份额仍开放。[本色根的直接相交](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marginal-cell-fusion.md) · [单侧增广与整根投影的归一比较](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/root-magnetic-linear-prediction.md)

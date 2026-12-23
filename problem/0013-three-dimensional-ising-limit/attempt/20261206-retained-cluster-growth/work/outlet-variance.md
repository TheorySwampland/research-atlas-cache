# 出口线性投影控制删域方差

对任一有限、零场、有限耦合的铁磁 Ising 图 \(P\)，记 \(G\) 为所有自旋的协方差。对任意站集 \(T\)，写 \(U=P\setminus T\)，\(G_U^{\rm f}\) 为在诱导子图上**重新取自由热律**的协方差。矩阵序均指二次型序。有
\[
              G_{UU}-G_{UT}G_{TT}^{-1}G_{TU}\ \preceq\ G_U^{\rm f}.    \tag{1}
\]
特别地，对任意实质量向量 \(m\)，\(S=m\cdot\sigma\)，\(f=(Gm)_T\)，有
\[
 f^\mathsf T G_{TT}^{-1}f\ \ge\
   \operatorname{Var}_{P} S-\operatorname{Var}_{U}^{\rm f}(m_U\cdot\sigma).
                                                                         \tag{2}
\]
它把**线性**预报本身与真正删掉出口后的方差相比较。对三个及更多出口，给定出口自旋的条件均值可以含有非线性奇次项，所以直接使用全方差公式只会给所有函数的最优预报。

**证明。** 初始图保留 \(U\)、\(T\) 各自的内部耦合，暂不接通两组。将跨组耦合沿 \(J_0+tA\) 恢复，其中 \(A\) 对称、对角为零、逐项非负且 \(A_{UU}=0\)。在每个 \(t\)，对任何站对 \(i,j\) 和任意实向量 \(h\)，Ding–Song–Sun 给 \(\operatorname{Cov}_{uh}(\sigma_i,\sigma_j)\le G_{ij}\) 对所有实 \(u\) 成立。在 \(u=0\) 取二阶导数，得 \(\kappa_4(\sigma_i,\sigma_j,h\cdot\sigma,h\cdot\sigma)\le0\)。沿耦合求导时，两项交叉配对组成 \(G_t A G_t\)，故
\[
 \dot G_t\preceq G_t A G_t,\qquad
 \frac{d}{dt}(G_t^{-1}+tA)
       =G_t^{-1}(G_t A G_t-\dot G_t)G_t^{-1}\succeq0 .
\]
协方差正定，因为有限耦合给每种自旋赋值正概率。取逆矩阵的 \(UU\) 主块再积分，得到 \((G^{-1})_{UU}\succeq(G_U^{\rm f})^{-1}\)。反转正定矩阵的序并使用 Schur 补公式，即得 (1)。总量 \(S\) 在 \(T\) 上的部分已在所投影的线性空间内，于是剩余平方误差为 (1) 左边在 \(m_U\) 上的二次型，得 (2)。该推导不需对 \(G_0 A\) 的谱半径作限制。[Ding–Song–Sun，推论 1.3](https://arxiv.org/abs/2107.09243) · [有限图的四阶耦合导数，式 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/positive-coupling-transport.md)

对真正停时图的有限臂，令 \(D_{zz}=1/\sinh^2 j'_z\)，\(R^2=f^\mathsf T(G_{TT}+D)^{-1}f\)。可只用非空的一批 \(T_0\subset T\)，令 \(g_z=\sum_{y\in P} J_{zy}\)，\(d_z\) 为 \(z\) 在 \(T_0\) 诱导图中的普通邻居数，平行耦合先相加。设
\[
 e_0=\max_{z\in T_0}(d_z+1)\cosh^2(g_z)/\sinh^2 j'_z .
\]
有完全由真实停时决定的下界
\[
 R^2\ge
 \frac{\big[\operatorname{Var}_{P} S-
        \operatorname{Var}^{\rm f}_{P-T_0}(m_{P-T_0}\cdot\sigma)\big]_+}{1+e_0}.
                                                                         \tag{3}
\]
具体地，对 \(T_0\) 取随机均匀站序，每站优先于其全部 \(T_0\) 邻居时入选，得到一组独立站。给定独立集以外的自旋，集内各站条件独立，条件方差各至少为 \(\operatorname{sech}^2(g_z)\)。对站序平均得到 \(G_{T_0T_0}\succeq\operatorname{diag}(\operatorname{sech}^2(g_z)/(1+d_z))\)。于是 \(D_{T_0}\preceq e_0G_{T_0T_0}\)。只在 \(T_0\) 上作有限臂投影，反转矩阵序并用 (2) 得 (3)。实际商图中大簇的被动度数和耦合可能很大，不能将 \(e_0\) 一概当作尺度无关常数。

若仍读真实回接而不限于单个线性投影，关于同一份方差损失有与商图度数无关的版本。对非负 \(m\) 及非空 \(T_0\)，令 \(p=\min_{z\in T_0}\tanh j'_z\)，则
\[
 E[Z\mid\mathcal A]-m_0\ge
 p\,\sqrt{\big[\operatorname{Var}_{P} S-
        \operatorname{Var}^{\rm f}_{P-T_0}(m_{P-T_0}\cdot\sigma)\big]_+}. \tag{3a}
\]
为证，把 \(P\) 的目标正场写成随机钉正子集的混合。逐站用 \(e^{h\sigma}=e^{-h}[1+(e^{2h}-1)\mathbf1_{\sigma=+}]\)。给定其它针，站 \(z\) 成为一针的条件赔率为 \((e^{2j'_z}-1)\Pr_0(\sigma_z=+\mid\text{其它针为正})\)，至少为 \((e^{2j'_z}-1)/2\)。故真针集支配 \(T_0\) 上率 \(p\) 的独立硬针。硬针集 \(A\) 的读数 \(F(A)=E(S\mid\sigma_A\equiv+)\) 递增且次模，这是非负场 GHS 的硬场极限。将 \(T_0\) 固定排序，每个入选站的增量至少是全部在先站都入选时它的边际。对独立针取期望，得 \(E F(A)\ge p F(T_0)\)。最后硬钉响应至少是 (2) 左端的平方根，证明与上一轮的投影式相同。这就得到 (3a)，实测辅助逆温度的 \(p\) 可统一取 \(1/5\)。[旧普通壁针的子集表示](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/sparse-surface-seed.md)

还有一类可以按有限臂强度直接付费的普通删键。设对 \(T\) 内部的被动边减去非负耦合，减量为对称零对角矩阵 \(A\)，得到 \(P'\)。只要
\[
     B-A\succeq0,\qquad B=\operatorname{diag}_{z\in T}(\sinh^2 j'_z)
\]
（在 \(P\setminus T\) 补零），就有 \(R^2\ge\operatorname{Var}_{P} S-\operatorname{Var}_{P'} S\)。逐行 \(\sum_w A_{zw}\le B_{zz}\) 是一个便于核对的充分条件。事实上由同一逆矩阵导数 \(G_P^{-1}+B\succeq G_{P'}^{-1}\)，而矩阵求逆引理给 \(\operatorname{Var}_{P}S-R^2=m^\mathsf T(G_P^{-1}+B)^{-1}m\)。这一步直接针对原有限臂的线性投影。

在同一份原被动样本中还能直接给删域方差定价。对其每个物理分量 \(C\)，将 \(T_0\) 的顶点和入射从**已开**的 \(C\) 中拿去，剩下的真实连通部分以 \(D_i\) 表示。对非负质量置
\[
             d_C(T_0)=m_C^2-\sum_i m_{D_i}^2\ge0 .
\]
若 \(\xi\sim\nu_0\)，删除顶点后的保留边际支配 \(P-T_0\) 的自由 FK。因此 \(\operatorname{Var}_P S-\operatorname{Var}_{P-T_0}S_{\bar T_0}\ge E_0\sum_C d_C(T_0)\)。对具有实际内部开边记录的分量使用[局部改权价 \(L_C\)](outlet-feedback.md)，再用 (3) 和平方根凹性，得
\[
       R\ \ge\ (1+e_0)^{-1/2}\ E_j
                           \sqrt{\sum_C L_C\,d_C(T_0)}.                  \tag{3b}
\]
对真实回接增量可将前因子换成 (3a) 的 \(p\)。若 \(T_0\) 只有一个站 \(z\)，因为 \(G(z,z)=1\)，对线性投影也可直接用前因子 \(\tanh j'_z\)。除删去的顶点本身的质量外，\(d_C\) 还计入其删除使两个存活部分彼此失连的有序站对。这给实际余图的另一种长路证书。只碰 \(T_0\) 外的分量费用为零，所需内部开边可由[原星的稀疏查询](stopped-seam-budget.md)读清。当前归档的出口质量表没有保存这个内部切断量。

## 在原立方的一张完整分隔面上

给定镜面上的全部原自旋后，两个镜像半图条件独立。若 \(X,Y\) 为两半的镜像非负磁窗，则 \(\langle XY\rangle=E[E(X\mid\sigma_T)^2]\)。设 \(R_{\rm hard}(X)\) 为 \(X\) 向整张格点镜面自旋的线性投影范数。镜像使两窗的线性投影相同。将 (2) 用于 \(X+Y\)，删去整面后两半独立，各自自由方差由 GKS 至多为原图的 \(E X^2\)，从而
\[
          \tfrac12\langle XY\rangle
             \le R_{\rm hard}(X)^2\le\langle XY\rangle .              \tag{4}
\]
这个界允许镜面上有任意多个自旋。若需保持偶边长的自由立方而镜面穿键，可沿法向将中央的每条原键拆成两条，加入中点自旋并令两段的 \(\tanh\) 之积为原值。原格自旋的边际保持不变，删中点后仍是独立自由半图。给整张面各加不低于固定 \(j_*>0\) 的独立有限臂时，以 (3) 的局部条件方差比较也只损模型常数。结合[远窗的正密度下界](distant-leaf-return.md)，在适当四倍宽上，这张真实分隔面足以用线性读数收到与体窗标准差同阶的质量。例如取分处镜像半盒、在切向同一位置的两个内部窗口，用同一份 (2) 的近距比较与有限次中间访问即可。原三步根只保留部分出口，(4) 没有将它们自动升为完整分隔面。

## 面上的稀疏站为什么单靠原格两点还差一个幂

反向也有定量结论。将某份三步报告的出口还原为物理缝键的外端原站，去重为 \(T_{\rm site}\)。保留它们的几何位置，然后**只在无收缩的普通物理子图上**估同一个有界非负体窗 \(S\) 的线性投影，记作 \(R_{\rm site}\)。允许有限臂或全部硬钉、任意非负删弱键及依原记录选取子图。该子图须保持零场自由态且每站至多有六根单位耦合的临界格键。对任意这类报告都有
\[
 R_{\rm site}\le C\sqrt{|T_{\rm site}|}\,\chi_{Cs}.                   \tag{5}
\]
事实上在物理格二分染色上，给定一个颜色以外的自旋后，留出的自旋独立且方差至少为 \(\operatorname{sech}^2(6\beta_c)\)。对任一实向量取平方权至少一半的颜色，得 \(G_{T_{\rm site}T_{\rm site}}\succeq\frac12\operatorname{sech}^2(6\beta_c)I\)。各出口与 \(S\) 的零场协方差则由原无限格两点上盖于 \(C\chi_{Cs}\)。代入投影即得。全高斯反设下，真实出口数受[已探根的整簇面质量](stopped-seam-budget.md)上盖，\(E|T_{\rm site}|\le Cs^{5/4}B^{1/4}\)，\(B=B_{\lceil Cs^3\rceil}\)。因 \(\chi_{Cs}\le C s^{3/2}\sqrt B\)，有
\[
 E R_{\rm site}\le C s^{17/8}B^{5/8},\qquad
          E R_{\rm site}/m_s\le s^{-1/8+o(1)}.                        \tag{6}
\]
这是对普通格点替代的**上界**，其归一贡献沿四倍尺可和。即使把普通余盒的两点全部精确求出，这种替代提供的新增质量仍填不上一个固定比例的 \(m_s\)。真正商图中一个出口已和许多原站相连，\(m_z\) 大且图的条件协方差也会改变。式 (6) 恰说明为什么这些信息要保留。原停时投影的上下价格可直接在原图中按分量计算。[逐分量价格](outlet-feedback.md)

对实际商图，若所有辅助入射都至多为固定 \(J\)，则 \(G_{TT}+D\succeq (\sinh J)^{-2}I\) 同样给出 \(R\le \sinh J\sqrt{|T|}\max_z f_z\)。因此在 \(|T|\le s^{5/4+o(1)}\) 的报告上，若单靠该投影就要接回 \(s^{9/4-o(1)}\) 质量，至少一枚出口必须有 \(f_z\ge s^{13/8-o(1)}\)。这个需求比未收缩原格的一站易感率大一个固定幂。大裸质量、已收缩的其它实开路或无界强臂均可能改变这笔账。

写回原目标，令 \(s_j=4^j s_0\)。要把这一特定投影送入严格幂增长判据，还需要证明
\[
 \limsup_{n\to\infty}\frac1n\sum_{j=0}^{n-1}
           \log\frac{E[m_{0,s_j}+R_{s_j}]}{4^{9/4}m_{s_j}}>0 .
\]
式 (3) 或 (3b) 若能在真实停时报告的分布上支付这个缺口，就能用原盒递推排除全高斯。即使平均对数没有严格正下界，原盒递推还容许用累计乘积达到原泡图四分之一次幂的较细判据。本轮也未证明该幅度。正密度长程磁关联仍允许留在不接真正出口的余图中。[原盒间的递推](rank-transfer.md) · [原根与自由余图的二择一](distant-leaf-return.md#用原先的-64-枚第一名择根时)

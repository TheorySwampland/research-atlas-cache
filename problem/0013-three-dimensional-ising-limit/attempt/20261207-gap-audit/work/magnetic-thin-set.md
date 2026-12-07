# 含白噪接触项的原磁场怎样通过薄界面

考虑三维最近邻临界零场 Ising，取待解分支 \(p_*=3/2\) 的一条原宽列。设其归一二点谱趋于
\[
 {\cal F}(|\xi|^2)=b+\int_{[0,\infty)}\frac{\rho(dm)}{|\xi|^2+m},
                  \qquad {\cal F}(1)=1,\qquad b>0 .
\]
下面不需先假定场极限高斯。\(E\subset\mathbb R^3\) 为任意固定的闭 Lebesgue 零测集，可以无界。取任意 \(\delta_R\downarrow0\)，用 \(A_R=\{x\in\mathbb Z^3:\operatorname{dist}(x/R,E)\le\delta_R\}\) 中的**全部**原站自旋作线性预测，允许有号系数随宽度和站点任意变化。对每个固定 \(f\in C_c^\infty\)，在 \(X_R=(R^3 F(R^{-2}))^{-1/2}\sum_x f(x/R)\sigma_x\) 的原场单位中，
\[
              \big\|\mathsf P_{\operatorname{span}(\sigma_{A_R})}
                                    X_R\big\|_2\longrightarrow0 .       \tag{1}
\]
线性张成取闭包。尤其可用原格厚度趋于无穷且为 \(o(R)\) 的整层，或任意形状固定的分割曲面附近的全部站。闭集不能省去；稀疏站的重标加权统计也可能在体积中趋向光滑磁窗。

## 格谱的低频下界保留所有微观系数的支撑

令 \(S_R(\xi)=\widehat g(\xi/R)/F(R^{-2})\)，\(\mathcal Q_R=[-\pi R,\pi R]^3\)。[原格单轴谱表示及坐标单调性，命题 4.6–4.7](https://www.ihes.fr/~duminil/publi/20194dising.pdf)在任一坐标、固定横向动量，给非负混合的单轴核 \([4\sin^2(k/2)+a]^{-1}\)。故对 \(u,v\in[-\pi,\pi]\) 且 \(v\ne0\)，把该坐标的 \(v\) 改成 \(u\) 时，谱比至少为 \(\min(1,\sin^2(v/2)/\sin^2(u/2))\)；在 \(u=0\) 取一。先在 \(\beta<\beta_c\) 使用，再取临界极限。更精确地，亚临界谱由红外上界 \(C/|p|^2\) 局部一致可积，其极限为原临界两点谱；单调函数在坐标均不为零的连续点可由小长方体积分夹逼得到收敛。不用指定任何零测坐标面的值。为避固定角点的零测选择，也可以把各锚坐标在 \([1,2]/R\) 内平均。三次比较后用此盒中的归一谱质量趋向严格正数，得
\[
             S_R(\xi)\ge c\prod_{j=1}^3(1+|\xi_j|^2)^{-1}
                    \quad\text{对几乎处处 }\xi\in\mathcal Q_R .      \tag{2}
\]
这里及以下，原缩放谱依模糊拓扑收敛到 \({\cal F}(|\xi|^2)d\xi\)。其证明由[同格谱的绝对误差与原磁 Fourier 极限](magnetic-scale-curvature.md)：原核误差 \(C_\nu(1+|x|)^{-2+\nu}\) 对频率紧支光滑测试给 \(O(R^{1+\nu}/F(R^{-2}))=o(1)\)。参照的 Stieltjes 上盖 \(\max(1,v^{-1})\) 在原点局部可积。

对格上任意有限系数 \(a_x\)，把对应自旋统计写成 \((R^3/F(R^{-2}))^{1/2}\sum_x a_x\sigma_x\)。若其原方差至多一，则对 \(u_R=\sum_x a_x\delta_{x/R}\) 有
\[
        \int_{\mathcal Q_R}|\widehat u_R(\xi)|^2 S_R(\xi)
                            \frac{d\xi}{(2\pi)^3}\le1 .                  \tag{3}
\]
\(\widehat u_R\) 按 \(2\pi R\) 周期延拓。由 (2)，这些分布在全空间的 \(H^{-4}\) 范数一致有界。确实在主区的平方权 \((1+|\xi|^2)^{-4}\) 受 (2) 下盖控制，而其他周期块平移回主区的权之和至多 \(C R^{-8}\)，亦受该下盖控制。取一条弱收敛子列，记分布极限为 \(u\)。若系数来自 \(A_R\)，则每个紧支于 \(E^c\) 的光滑测试最终都取零，故 \(\operatorname{supp}u\subset E\)。

固定 \(L\ge1\)。坐标单调性把 \([-L,L]^3\) 内的全部归一谱从下方比较到 \([L,L+1]^3\) 上的平均。后者的极限至少 \(b\)。所以 (3) 给 \(\int_{[-L,L]^3}|\widehat u(\xi)|^2d\xi/(2\pi)^3\le 1/b\)，先在固定立方使用弱下半连续性，再令 \(L\uparrow\infty\)。于是 \(u\) 有 \(L^2(\mathbb R^3)\) 密度。因 \(E\) 为零测集，该密度为零。

要把这个弱零极限用回原磁协方差，写 \(\widehat f_R(\xi)=R^{-3}\sum f(x/R)e^{i\xi x/R}\)，在主区有任意阶一致快降。坐标单调性和[轴向谱比较，推论 4.8](https://www.ihes.fr/~duminil/publi/20194dising.pdf)给 \(S_R\le C_\varepsilon\) 在 \(\mathcal Q_R\cap\{|\xi|\ge\varepsilon\}\) 上：先留一枚绝对值不小于 \(\varepsilon/\sqrt3\) 的坐标，再把这枚固定轴频比到一个三坐标都非零、频率略低的小盒；比较的加性模型常数除以 \(F(R^{-2})\) 后有界。紧环带上，单调性与模糊收敛夹逼还给几乎处处 \(S_R(\xi)\to{\cal F}(|\xi|^2)\)。故 \(\widehat f_R S_R\) 在紧环带强 \(L^2\) 收敛，而 \(\widehat u_R\) 在那里弱趋零。小球 \(|\xi|\le\varepsilon\) 的交叉误差由 (3) 和归一谱测度的收敛，迭代上限至多 \(C(\int_{|\xi|\le\varepsilon}{\cal F}(|\xi|^2)d\xi)^{1/2}\to0\)。大频由 \(S_R\le C_1\)、快降和 (3) 统一截掉。这就证明对任何满足 (3) 的 \(A_R\) 系数，其同 \(X_R\) 的原协方差都趋零。若 (1) 失败，取有限线性组合逼近最佳投影便矛盾。

## 正权叠加的非线性局部读数

(1) 还能约束实际格上的单调非线性函数。固定整数 \(m\ge0\)，任取支撑在 \(B_i=Q_m(x_i)\)、\(x_i\in A_R\) 的逐坐标递增函数 \(Y_i\)，以及任意有限组非负系数 \(\alpha_i\)。允许每站选择不同函数。若 \(f\ge0\)，则
\[
  \sup_{\operatorname{Var}(\sum_i\alpha_iY_i)>0}
   \frac{\operatorname{Cov}(X_R,\sum_i\alpha_iY_i)}
        {\sqrt{\operatorname{Var}(\sum_i\alpha_iY_i)}}\longrightarrow0 .\tag{4}
\]
这里已含任意地点权重对局部多数票、非负局部权重磁场的 \(\tanh\) 和局部递增事件指示的叠加，只要求叠加权非负。任意有号光滑磁窗可由一枚非负光滑包络及 FKG 取绝对值上盖。

证明记 \(o_i=\operatorname{osc}(Y_i)\)，去掉常数函数。逐坐标比较 \(o_i\sum_{z\in B_i}\sigma_z-Y_i\) 递增；FKG 和 \(g(z-y)\le(\tanh\beta_c)^{-|z-x_i|_1}g(x_i-y)\) 给
\[
 0\le\operatorname{Cov}(X_R,Y_i)\le C_m o_i\operatorname{Cov}(X_R,\sigma_{x_i}).
\]
二点比较也可用 GKS 依次接最近邻路径得出。反方向需要每对局部读数的**原协方差**：
\[
              \operatorname{Cov}(Y_i,Y_j)\ge c_m o_i o_j g(x_i-x_j).   \tag{5}
\]
以下给出有限能常数的依据。在任一固定半径的连通格盒内，保留站 \(z\) 和所有外自旋，重新热浴内部其他站。对盒内非恒定递增的 \(Y\)，两种 \(\sigma_z\) 下的条件均值之差至少 \(c_m\operatorname{osc}(Y)\)，一致于所有外自旋。将两条件 Gibbs 律作单调耦合，以 \(z\) 为根按生成树的父先子后顺序各更新一次。每次同用一枚均匀随机数；若父站已经在上下配置分别为正负，则新站的两正自旋概率差至少 \(\epsilon(\beta_c)>0\)，由有限度、严格正的最近邻耦合和其余邻站有序得到。依次成功的事件上终态正好为全正和全负。每一步保持各自条件 Gibbs 边缘，故断言成立，常数可取 \(\epsilon^{|B|-1}\)。条件均值在所有保留自旋上递增；减去 \((c_m/2)\operatorname{osc}(Y)\sigma_z\) 后仍递增。

若 \(B_i,B_j\) 距离超过一个格步，同时分别保留 \(x_i,x_j\)，条件积分其余两盒内部。两块条件独立，因此原协方差等于两个条件均值的协方差；将刚证的正线性项在两侧扣出，其余项由 FKG 非负，得到 (5)。若两盒相贴或相交，在一枚半径 \(O(m+1)\) 的连通盒中同时容纳它们，只保留 \(z=x_i\) 与外自旋。条件协方差非负，两个条件均值仍各含 \(c'_m o_i\sigma_z\)、\(c'_m o_j\sigma_z\) 的正份额。由 \(\operatorname{Var}(\sigma_z)=1\) 和 \(g\le1\) 得 (5)。有限盒中条件运算后可直接取无限自由态；也可用 DLR 在给定有限盒的外自旋后运算。

令 \(Z=\sum_i\alpha_i o_i\sigma_{x_i}\)。非负权与 (5) 给 \(\operatorname{Var}(\sum\alpha_iY_i)\ge c_m\operatorname{Var}(Z)\)，而协方差分子至多 \(C_m\operatorname{Cov}(X_R,Z)\)，所以由 (1) 得 (4)。固定一次原宽列、薄集和 \(f\) 后，用对角取法，(4) 对某条 \(m_R\uparrow\infty\) 也成立；(4) 对任一预定固定 \(m\) 的陈述无需选择速率。

## 在非纯深谷上留下的真实预测

现在专取 \(H_RS_R\le K\) 的收敛原宽列，设极限非纯。由[原磁接触刚性](magnetic-contact-rigidity.md)，有 \(b>0\) 且 \({\cal F}(v)\ge a/v,\ a\ge c_K\)，后者来自正无质量原子。令 \(E=\{x_3=0\}\)，取支撑在一侧、同面有正距离的非零正光滑体窗 \(f\)，以 \(\vartheta f\) 为面反射。在原格，给定全部平面自旋的两半条件独立且互为反射，故
\[
  \big\|E[X_R\mid\sigma_{\{x_3=0\}}]\big\|_2^2
     =\langle X_R\,\vartheta X_R\rangle
     \ \longrightarrow\ \langle f, {\cal F}\,\vartheta f\rangle
     \ \ge a\,\langle f,(-\Delta)^{-1}\vartheta f\rangle>0 .
\]
最后一步按 Stieltjes 展开，各个正 Yukawa 核的实空间交叉积分都非负。临界无限态的两半分解见[原面预测的条件独立证明](magnetic-plane-residual.md)。把报告增加到厚度为任意 \(o(R)\) 的整层，全部条件均值的平方范数只会增大；同一整层的最佳线性预测却由 (1) 趋零。按 (4)，即使每个站都可读出其固定邻域的任意单调非线性响应，正权叠加也解释不了这个固定的方差份额。此处没有控制任意有号组合的局部非线性，或跨许多远站的单个非线性函数。原四阶正下界仍待证明。

## 用一张真实薄层判别纯 GFF

在同一深谷的某条整场已收敛的原宽列上，保持上一节的正体窗 \(f\)。令 \({\cal B}_{R,h}\) 是全部 \(|z_3|\le h\) 的格自旋信息，\(P_{R,h}\) 是这些自旋的最佳线性预测。存在某条整数厚度 \(h_R=o(R)\) 使 \(\limsup_R\|P_{R,h_R}X_R\|_2>0\)，**当且仅当**该列的极限为纯无质量 GFF。在纯的一侧还可选 \(h_R\to\infty\)，使
\[
 \|E[X_R\mid{\cal B}_{R,h_R}]-P_{R,h_R}X_R\|_2\to0,\qquad
 \|P_{R,h_R}X_R\|_2^2\to\langle f,(-\Delta)^{-1}\vartheta f\rangle>0 .
                                                                         \tag{6}
\]
所有更厚且仍为 \(o(R)\) 的层也满足 (6)。在非纯的一侧，(1) 则对每条这样的厚度都给零。

事实上对任何 \(h_R=o(R)\)，全层条件均值等于只给最近层面 \(z_3=h_R\) 的条件均值，因为大宽时窗完全位于其正侧。其平方范数等于 \(\langle X_R\,\vartheta_{h_R}X_R\rangle\)，其中 \(\vartheta_{h}\) 为过该面的反射。宏观反射面的位移趋零，原光滑窗的位移小量在方差范数也趋零（用平移后的测试一致趋零、固定支撑与二点正性），故该平方范数总趋向原极限的反射协方差。

现设极限纯 GFF。以切向 Fourier 变量 \(k\in\mathbb R^2\) 定义边界源
\[
        \widehat H(k)=\int_{z>0}e^{-|k|z}\widehat f(k,z)\,dz .
\]
对 \(Y=\Phi(H\otimes\delta_0)\)，单质量核在法向的 Green 为 \(e^{-|k||z|}/(2|k|)\)，故
\[
  \operatorname{Cov}(\Phi(f),Y)=\operatorname{Var}(Y)
    =\int\frac{|\widehat H(k)|^2}{2|k|}\frac{d^2k}{(2\pi)^2}
    =\langle f,(-\Delta)^{-1}\vartheta f\rangle .
\]
\(H\) 是各正深度测试的 Poisson 延拓之和，属于 \(L^1\cap L^2\)。先用紧支平滑切向函数在这两个范数近似 \(H\)；由于 \(1/|k|\) 在二维原点可积且在单位球外有界，其边界协方差误差趋零。再在法向用支撑于 \([-\eta,\eta]\) 的平滑单位质量非负核逼近 \(\delta_0\)，上式的 \(1/(2|k|)\) 积分给控制收敛。如此取得一列固定三维光滑窗 \(H_j\)，支撑在厚度 \(\eta_j\downarrow0\) 的层中，且 \(\Phi(H_j)\to Y\) 于均方。对每枚 \(H_j\) 先用原磁二点收敛，再慢对角取 \(j=j(R)\to\infty\)、\(h_R=\lceil\eta_{j(R)}R\rceil\to\infty\)。相应层内线性统计的方差、同 \(X_R\) 的协方差均趋于上述正常数，故投影方差下极限至少达该数；全层条件预测给同值上盖。两种投影的正交差即得 (6)。增加报告站只使线性解释方差上升，上述全条件的反射极限仍不变，遂有更厚层的断言。反向由 (1) 和深谷的接触刚性。这里的厚度可以依所取原宽列，未标定任何普适的微观速率。

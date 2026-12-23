# 把一枚普通源簇的磁损逐块传回

保留四个原磁窗，\(Y_i=M_i/\sqrt h\)，\(h=\chi_L/L^3\)。将稀疏端口 \(P\) 硬焊成一个号 \(v\) 得到 \(Q\)。下文记 \(m_i=\langle Y_i\rangle_{I,+P}\)，\(C^+_{ij}=\operatorname{Cov}_{I,+P}(Y_i,Y_j)\)，与 \(Q\) 中钉正 \(v\) 完全相同。窗遇到删点时仍使用原来的站权。修改端的固定四点和读取焊号后非负的剩余 \(R_Q\) 见[稀疏面网](seam-sparse-sheet.md#在同一张修改图上剔掉端口已经造出的全部贡献)。

## 一枚正钉三阶恰好测量什么

对任意有限铁磁零场图上的一枚指定站 \(v\)，独立抽取源在窗 \(c,d\) 的整数电流与一份真空。端点按两窗的原权重乘这张图自身的二点取样。\(C\) 是两源所在的完整并图分量。若 \(v\notin C\)，令 \(m_{Q-C}(b)=G_{Q-C}(Y_b,v)\)。有精确式
\[
 -\kappa_{3,Q,v+}(Y_b,Y_c,Y_d)
    =2 C^+_{cd}\,
       E^{cd,0}_Q[m_b-m_{Q-C}(b)\mid v\notin C].                    \tag{1}
\]
若 \(C^+_{cd}=0\)，取右边的未归一形式。证明先固定所有站。两源加真空的换源一访给
\(G_Q(c,d)\Pr(v\in C)=G_Q(c,v)G_Q(v,d)\)。另一方面，冻结整枚 \(C\) 上两个电流的整数及所有出边零值，得到
\[
 K_Q(v,b,c,d)/2
       =G_Q(c,d)\big[G_Q(v,b)-E_Q^{cd,0}G_{Q-C}(v,b)\big]
\]
（遇删点把相应二点置零）。在 \(v+\) 条件下展开三阶，左边的 \(K_Q(v,b,c,d)=2m_bm_cm_d-\kappa_{3,+}(b,c,d)\)。删去 \(v\in C\) 的份额恰好扣尽 \(2m_bm_cm_d\)。按窗积分即得 (1)。这使三阶成为一枚真实普通簇对另一窗磁化的损失，无须从三个接近的带场矩相减。[完整源簇的删图恒等式](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/first-order-current-diagonal.md#四端接通与原磁源的-hölder-不等式)

按[五标定位与余图比较](seam-ordinary-bridge.md)，对任一 \(a\) 和其余 \(b,c,d\)，该焊号模型满足
\[
 R_Q\ \ge\ E^{0,0}_Q K_{Q-C_v}(\mathbf Y)
             +2m_a C^+_{cd}\,E^{cd,0}_Q[m_b-m_{Q-C}(b)\mid v\notin C]. \tag{2}
\]
第一项中 \(C_v\) 是另一份双真空的焊点分量。在每个报告上，删掉 \(C_v\) 后剩的是原图子图，所以第一项至多为 \(K_I(\mathbf Y)\)。反方向却有 \(e^{-2H_P}(K_I(\mathbf Y)-Cnh)_+\)，\(H_P=\sum_{x<y\in P}G_I(x,y)\)。在同一列 \(3/2\) 好尺度这至少为 \(c_\lambda/\log L\)。完全避焊点的磁量保留了旧信号；增加下界有理由攻 (2) 的第二项。

固定足够小的 \(\lambda>0\)，取 \(n\sqrt h\to\lambda\) 且 \(H_P\le C\lambda^2\) 的分散面端。此时 \(m_a,m_b\ge c\lambda\)，而 \(C^+_{cd}\ge c'>0\)。后式源于焊图增强后的 \(G_Q(Y_c,Y_d)\ge G_I(Y_c,Y_d)\ge c\)，与 GHS 的 \(m_cm_d\le C\lambda^2\)。因此若普通 \(cd\) 簇的平均删除损失能保住原 \(m_b\) 的固定比例，就能得到修改模型中端口之外的固定余量。平均选站的余量由[有限尺度回传](seam-sparse-sheet.md#在同一张修改图上剔掉端口已经造出的全部贡献)控制。

## 每一层应读取的物理量

固定一份避开 \(v\) 的 \(C\)，用空间块把 \(C\) 的站分成不交的若干份，可以按已经得到的图决定次序。设第 \(j\) 份为 \(B_j\)，\(H_j=Q-\bigcup_{i<j} B_i\)，记 \(m(H)=G_H(Y_b,v)\)。逐份删除并粗粒化保留原窗及真实边界权，有
\[
             m_b-m_{Q-C}(b)=m_b\left[1-\prod_j(1-\ell_j)\right],
 \qquad \ell_j=1-\frac{m(H_j-B_j)}{m(H_j)}\in[0,1].                \tag{3}
\]
磁腿降到零后可以停止。块可含很多原站，整个比值在同一份真实前序余图计算；父块的生存比就是它各份的乘积。对不同层重复出现的格点，只在第一次删除时计入。

还有一个只看实际 FK 图的下盖。在 \(H_j\) 的普通自由 FK 中按 \(Y_b\) 的端权取点，并以其连接 \(v\) 为条件。设 \(\delta_j\) 为删去 \(B_j\) 后，这份已经抽好的构形失去全部 \(b\)-到-\(v\) 开路的概率。限制原 FK 到剩余键的边缘支配 \(H_j-B_j\) 上重新抽的自由 FK，故 \(\ell_j\ge\delta_j\)。删除端点本身也算成功截断。由 \(1-z\le e^{-z}\)，(3) 给 \(m_b[1-\exp(-\sum_j\delta_j)]\) 的下盖。它只需在当前余图更新这条原窗磁腿，不用再算四窗。若在 (1) 的同一删根律下，固定正份额的记录有 \(\sum_j\delta_j\ge c>0\)，即已给 (2) 中的第二项固定贡献。目前没有该累计风险的尺度一致下界。

## 同时开始读普通站时的初始贡献

仍用小固定 \(\lambda\)。另选与四窗和 \(P\) 相隔宏观距离的体盒 \(U\)，边长为 \(cL\)。给各站独立的均匀时钟，每到 \(p\in[0,1]\) 已揭本站双副本重叠的概率是 \(p\)。先揭 \(q_v\)，随后渐次读 \(U\)。记 \(A(p)\) 为到此已由普通站付出的期望协方差，以归一四点为单位；\(0\le A(p)\le R_Q\)。它是有限多项式，且导数恰为各站在其它钟所给真实报告后再揭一次的协方差增益之和。公式来自对独立 Bernoulli 子集逐坐标微分。给定任一部分重叠，域 FKG 仍在，所以每项都非负。这种加法在任意 \(p\) 都不对同一批候选站重复计价。

尤其在 \(p=0\)，用[第二次揭号的精确式](seam-sparse-sheet.md#焊号后的第一枚普通站实际付多少)可得
\[
                     A'(0)\ge c\,|U|h^2\asymp L^3h^2 .              \tag{4}
\]
为见此，对每个 \(x\in U\)，四条 \(r_i=\operatorname{Cov}_{I,+P}(Y_i,\sigma_x)\) 都至少为 \(c\sqrt h\)。全钉正展开的无窗分母至多 \(e^{C\lambda^2}\)，两磁端分子由 GKS 至少为 \(G_I(Y_i,x)\ge c\sqrt h\)。扣除 \(m_i m_x\) 时，第一项 \(m_i\le C\lambda\)，第二项 \(m_x\le\sum_{z\in P}G_I(x,z)\le C\lambda\sqrt h\)。固定足够小的 \(\lambda\) 即得四条下界。代入单站公式后对时钟求导即得 (4)。在临界下界 \(\chi_L\ge cL^{3/2}\) 的尺度这已是固定的初始速率。完整体积仍可能把这份速率挤到收缩的揭示时间内；只取初始斜率并不能证明 \(A(1)\) 有固定下界。原图白噪声重叠试验中也有初始速率与有限时间的区别。[零时曲率的早期研究](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-spde/work/overlap-time-curvature.md)

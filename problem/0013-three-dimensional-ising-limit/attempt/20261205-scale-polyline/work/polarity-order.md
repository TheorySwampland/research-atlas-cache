# 同号与反号外场的严格次序和相对误差

用 \(X_i=M_i/\sqrt V\) 表示四枚原格正磁窗，\(V=\tfrac14\sum_i\langle M_i^2\rangle_H\)。\(H\) 是任意有限零场铁磁二体 Ising 图，所有单位与窗在原图冻结。用 \(G_{14}=\langle X_1 X_4\rangle_H\)、\(K=-\kappa_{4,H}(X_1,X_2,X_3,X_4)\)。令 \(C_\pm(s)\) 表示在确定外场 \(s(X_2\pm X_3)\) 下 \(X_1,X_4\) 的连通二点。上轮六场公式给出了固定的绝对余项。本轮证明了两个外场的次序，且只用两个非零强度就有随信号本身缩小的回传界。

## 条件在一枚真实的原格源分量上

以 \(f_1(a)f_4(b)G_H(a,b)\) 为权取第一对端点，权和为 \(G_{14}\)，此处 \(f_i\) 已含磁窗归一化。在原零场 \(H\) 取一份 \(ab\) 源电流和一份无源电流，令 \(T\) 为并图中含 \(a,b\) 的整个分量，\(D=H\setminus T\)。对任意原外场 \(h\)，记 \(z_H(h)=Z_H(h)/Z_H(0)\)，删图的场限制在存活的顶点上。已有精确删簇式给

\[
 \operatorname{Cov}_{H,h}(X_1,X_4)
    =G_{14}\,\mathbb E_T\!\left[\frac{z_D(h)^2}{z_H(h)^2}\right].
\]

可将外场接到一枚固定号的辅助自旋。换源从带场连通二点中选出原端分量不接辅助点的那部分。给定原端分量后，其余两份电流给出删图配分函数的平方。外场含两种符号时，先保留展开中的耦合符号再求和，最后的删图配分函数仍为正。[原模型有场删簇式](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-lorentzian/work/conditional-arc-scale.md) · [随机电流换源](https://arxiv.org/html/1912.07973v4#S3)

对 \(G=H,D\)，写 \(z_G^\pm=z_G(s(X_2\pm X_3))\)、\(P_G=(z_G^++z_G^-)/2\)、\(Q_G=(z_G^+-z_G^-)/2\)。向 \(G\) 加两枚独立辅助自旋，分别以正耦合 \(s f_2,s f_3\) 接到原格，得到 \(\widehat G\)。对两枚辅助号求和可知 \(P_G\) 是新增配分函数比，\(t_G=Q_G/P_G\) 是这两个辅助自旋的真实二点。删顶点的铁磁比较给 \(t_H\ge t_D\)。所以对**每一个** \(T\) 都有 \(z_D^-/z_H^-\ge z_D^+/z_H^+\)。这证明 \(C_-(s)\ge C_+(s)\) 对任何 \(s\ge0\) 成立，允许两个场的正源重叠。它补上了仅知两种连通二点均被零场上盖时缺少的相互次序。[零场上盖，Ding–Song–Sun 推论 1.3](https://arxiv.org/html/2107.09243#S1)

## 差额是一个正的电流事件

定义 \(U_D(s)=Q_H P_D-P_H Q_D=P_H P_D(t_H-t_D)\)。可给它逐系数定号。令 \(\widehat H\) 带两辅助点的源，\(\widehat D\) 无源，各抽一份独立电流。保留两图共有的边，包括两辅助点到存活原站的边。令 \(E_s(T)\) 为两辅助点在两份电流的并图**限制到共有边后彼此断开**的事件。则

\[
 U_D(s)=Q_H P_D\ \mathbf P_{\widehat H,\widehat D}^{23,\varnothing}(E_s(T)).
\]

证明在未归一的两图电流和中，若共有边上存在辅助点间的路，就能沿该路换源。按总电流与不共有边上的电流分组，共有边上的颜色计数给一一等权的换源，右图带源的每个配置都在此事件的补集。剩下的权重正好是 \(Q_HP_D-P_HQ_D\)，两边有相同的原零场分母。每枚辅助点的总度为奇数，且每条新增边只接一枚辅助点。因此 \(U_D(s)\) 只有 \(s^{2m},m\ge1\) 项，各系数非负。最低项是 \(s^2(\langle X_2X_3\rangle_H-\langle X_2X_3\rangle_D)\)，可直接从上述 \(P,Q\) 展开。系数记录了真实的辅助边占用数。

用 \(u_i^2=\langle X_i^2\rangle_H\)、\(M_s=\exp[s^2(u_2+u_3)^2/2]\)。由 GKS、Wick 矩上界与整体翻号，四份配分比 \(z_H^\pm,z_D^\pm\) 都在 \([1,M_s]\) 内。写

\[
 F_s=\frac{C_-(s)-C_+(s)}{2s^2},\qquad
 B_s=\frac{2G_{14}}{s^2}\mathbb E_T U_D(s).
\]
逐 \(T\) 分解两个平方之差，得
\[
 M_s^{-3} B_s\le F_s\le M_s B_s,\qquad
 B_s=K+\sum_{j\ge1}b_j s^{2j},\quad b_j\ge0.                         \tag{1}
\]
具体地，把两份删图比记为 \(a=z_D^+,b=z_D^-\)，全图比记为 \(A=z_H^+,B=z_H^-\)。有 \(A b-B a=2U_D(s)\)，逐分量修正因子为 \((A b+B a)/(2 A^2B^2)\)，它落在 \([M_s^{-3},M_s]\)。\(B_0=K\) 来自零场二阶极化，等价于 \(K=2G_{14}\mathbb E_T[\langle X_2X_3\rangle_H-\langle X_2X_3\rangle_D]\)。[四窗极化的归一](field-response.md)

故固定一个真实场强，就有 \(F_s\ge M_s^{-3}K\)。在原无限格的已知好尺度上，**固定非零场的二点差本身**至少是 \(c_s/\log R\)（在原方差单位下）。先固定 \(R\)，对原源和紧支撑外场取自由盒耗尽，即可使用 (1)。[原无限格的对数下界](../../20261205-four-source-bubble/four-point.md)

若目的是从修改模型传回原四窗，取 \(0<s_1<s_2\)，\(r=(s_1/s_2)^2\)。正系数级数的线性外推及 (1) 给出

\[
 \boxed{\quad
 \frac{F_{s_1}/M_{s_1}-r M_{s_2}^3 F_{s_2}}{1-r}
 \ \le K\ \le\min_{i=1,2} M_{s_i}^3 F_{s_i}.\quad}                 \tag{2}
\]

这个下界没有固定的加法误差。它要求弱档已有足够信号，且更强一档的信号没有快到用完余量。原四窗从未送入测量。还可输入普通配分比 \(A,B\)，将逐分量修正因子夹在 \((A+B)/(2A^2B^2)\) 及 \(M_s(A+B)/(2A^2B^2)\) 之间。再将这两个界代回，可进一步缩紧回传区间。

几何上也能使用同一条件。设 \(p_s=\mathbb E_T\mathbf P(E_s(T))\)。有 \(s^2G_{23}\le Q_H\le s^2 G_{23} M_s\)，下界来自 \(\langle\sinh(sX_2)\sinh(sX_3)\rangle\) 的非负展开，上界来自其高斯 Wick 主控。因 \(1\le P_D\le M_s\)，得
\[
 2G_{14}G_{23}p_s\le B_s\le2M_s^2G_{14}G_{23}p_s .
\]
因此原四源的相遇概率 \(K/(2G_{14}G_{23})\) 至少是 \((p_{s_1}-r M_{s_2}^2 p_{s_2})/(1-r)\)。这里的改动正是两个宏观窗的铁磁辅助星。求断开概率时仍保留所有原格物理边。

## 有限图核验

在五站带环图上，用有理数列举原端分量的全部可能顶点集。删图普通场协方差、每个分量的两种场强次序和 \(U_D\) 至十阶的系数都与精确等式符合。自由 \(4^3\) 盒另取 \(\tanh s_1=1/25,\ s_2=2s_1\)，用原有整数夹持权计算四个带场连通二点，并用有理区间上盖 \(M_{s_i}\)。式 (2) 严格给 \(K\ge3409/20000000\)。这套输入只含普通二点。逆温度及四个固定格点与 [原整数校准](wick-transfer.md#自由小盒的整数证书) 相同。

取 \(s_1=0.025,s_2=0.05\)，独立自由盒样本给 (2) 的左端如下。场强按训练方差冻结，报告时转回原方差单位，误差为整条留出链的一个标准误。

| \(L\) | 两强度下界的估计 |
| --- | ---: |
| 8，独立长链 | \(0.001083\pm0.000117\) |
| 16，首批留出 | \(0.001832\pm0.000233\) |
| 16，另外四条长链 | \(0.000809\pm0.000291\) |
| 32 | \(0.001255\pm0.000111\) |

\(L=16\) 的两批直接读数有明显漂移，故两批均列出。[程序、条件分量精确核验](../script/polarity-return.py) · [有理数证书、全部留出数据](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/polarity-return-result.json)

也试过将每次删域造成的双辅助点有效耦合下降直接上盖于 \(s^2\) 乘原双源二点下降。一个连通小图已推翻这个更强的不等式。即使两窗各只放在一个不同的顶点，\(\operatorname{atanh}[\tanh^2(s)G_H(a,b)]\) 在强耦合区对 \(G_H(a,b)\) 的斜率也会大于 \(s^2\)。两次非零强度的 (2) 规避了这个问题。[小图解析反例与精确参数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/polarity-edge-result.json)

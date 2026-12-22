# 在一枚子盒的偶源律中直接读出四阶缺口

仍用[镜像接缝](mirror-face.md)的两枚真子盒 \(D,\theta D\) 和恢复了全部物理缝键的自由长方体 \(H\)。在左盒内取一枚非负光滑体窗的格点磁化 \(M=\sum_x a_x\sigma_x\)，\(\sum a_x=1\)；右盒取其镜像 \(\theta M\)。记 \(V=E_H M^2\)、\(C=E_H[M\theta M]\)、\(V_0=E_D M^2\)。用[面源律](face-source.md)抽一份偶集 \(A\)，并置
\[
 X(A)=\frac{\langle M^2\sigma_A\rangle_D}{\langle\sigma_A\rangle_D}.
\]
这是真实单盒相关函数之比。给定一份 \(A\)，下面需要的磁窗和源都在同一自由子盒中。

**精确方差。** 在接缝自旋展开中，\(M^2\) 为偶，故插入左边一份时仍只取偶集，在两边各插入一份时出现同一系数的平方。因此
\[
 E_A X=V,\qquad E_A X^2=E_H[M^2(\theta M)^2],\qquad
 -\kappa_H(M,M,\theta M,\theta M)=2C^2-\operatorname{Var}_A X .       \tag{1}
\]
Lebowitz 不等式给 \(0\le\operatorname{Var}_A X\le2C^2\)。右边的 \(C\) 是[单盒奇源平方和比](mirror-face.md#一枚子盒上的精确表达)。若可以在一列真实原盒上证明
\[
 C\ge c\,\operatorname{Var}_\infty M,\qquad
 \operatorname{Var}_A X\le(2-\epsilon)C^2,\quad c,\epsilon>0,         \tag{2}
\]
即能直接取得非高斯体场子列。这里实际使用两个固定形状、相距固定比例的平滑体窗，随尺度平移放缩即可。未归一的负四点增域，故无限格同一对窗也有该缺口。以题面平滑探针归一时，固定几何非负体窗的方差可比，紧性与四矩一致可积保留这项固定缺口。式 (2) 也可用于平方泡图缓慢增长的情形。[Camia–Jiang–Newman 的 Ursell 增键单调性](https://arxiv.org/abs/2207.12247) · [作者对证明的勘误](https://arxiv.org/abs/2611.09151) · [原场子列与共同矩](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

一枚普通单盒 FK 图即可表示 \(X\) 的两部分。对每枚内簇 \(K\)，令 \(m_K=\sum_{x\in K}a_x\)，\(\mathcal O_A\) 为在 \(A\) 中取奇数的内簇集合。在各簇上独立赋等概率自旋号，得到
\[
 X(A)=E_D^{\rm FK}\!\left[\sum_K m_K^2\ \middle|\ \mathcal O_A=\varnothing\right]
 +\frac{2\,E_D^{\rm FK}
    [\mathbf1_{\{|\mathcal O_A|=2\}}\,m_{K_1}m_{K_2}]}
       {\phi_D(\mathcal O_A=\varnothing)} .                             \tag{3}
\]
第二项只在恰有两枚奇簇时读取它们的质量。第一项至少为 \(V_0\)，因为所有内簇在 \(A\) 上均为偶的事件在合并后保留，FKG 可用于递增的 \(\sum m_K^2\)。于是 \(X(A)-V_0\ge0\) 且其均值为 \(V-V_0\)。式 (1) 需要它在整份偶源律下的方差。用普通自由内簇的方差代替，会漏掉第二项及第一项的取样偏差。

## 已有的方差余量

沿一条无界原格二幂尺度 \(R\)，可以取边长 \(L=M_0R\) 的子盒，其中整数 \(M_0\) 固定。把互为镜像的光滑窗各放在缝中点附近、距缝约 \(R/128\)，窗径取比此距离小的固定倍数。对这些盒子已有
\[
 C\asymp \operatorname{Var}_\infty M,\qquad
 \frac{\operatorname{Var}_A X}{C^2}\le2-\frac{c}{\log R}.             \tag{4}
\]
下面使用仓内的有限图四源换色不等式。取[四源选尺](../../20261205-four-source-bubble/four-point.md#选尺及证明)中的可用二幂 \(R=2^n\)，其 \(q(R2^{-j})\le6^j q(R)\)，且 \(R^3q(R)^2/B_R\ge c/n\)。这些尺度有 \(\chi_R\asymp R^3q(R)\)。六面反射与滑动红外界给两个窗及任何距它们约 \(R/4\) 的第三枚靶盒之间的二点截断误差至多 \(C_0\chi_R/(M_0R^3)\)。取固定 \(M_0\) 大到可用 \(q(R)/2\) 吸收。靶盒可取在公共面附近的切向一侧、半宽 \(R/128\)，各腿距在 \(cR\) 与 \(\ell^1\) 距 \(R\) 之间。上述比较和所选尺度的壳上界使四腿各与 \(q(R)\) 同阶。两窗间的真实协方差同阶，单窗体积二点的近距离求和由 \(6/8<1\) 的壳比上盖。

对四个窗中抽出的确定站点（每侧各两点）应用[有限图换色式 (14)](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-yang-mills-transfer/work/marked-arm-recoloring.md)。取靶盒的指示权，四腿一次访问和至少为 \(c R^3 q(R)^4\)，任一配对的两访平方费用至多 \(C R^3 B_R q(R)^4\)，因为靶盒内的平方二点逐站行和至多 \(B_R\)。因此负四点至少为 \(c R^3 q(R)^4/B_R\)。同侧两点重合时也可直接用 \(-U_4(a,a,c,d)=2G(a,c)G(a,d)\)。对窗权积分再除以 \(C^2\asymp q(R)^2\)，由 (1) 得 (4)。这里先在这张长方体上取得 (4)，再使用增域传递；仅有无限格负四点的下界不能反推自由子盒的上式。

原格的直接任务是将 (4) 中趋零的方差余量提高到一个固定正数，或在其它尺度得到 (2)。[面源位置判据](face-source.md)用二点增长支付信号；式 (1) 另保留了同一面源下可由四点直接付出的余量。

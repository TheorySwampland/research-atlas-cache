# 穿过上磁端的一整层四次分裂项

取[固定的两个正磁窗](flat-flux-calibration.md)，上端 \(y\) 在下端 \(z\) 的正 \(q=e_1\) 侧。法向为 \(n=e_3\) 的物理切口在两窗之间。本文取锚点 \(X\) 满足 \(X_q=y_q\)，即经过上磁端、垂直于**平移方向**的格层。在原半空间四次漂移 \(\mathcal V_R^+\) 中，取这一层上所有锚点的 \((3+1)(1+1)\) 分裂项，记为 \(S_{\Pi,R}^+\)。它按原权 \(R A_R^{-2}g(y/R)f(z/R)\) 求和。写
\[
 T_L=\sum_{s\cdot q=0,\ |s|_\infty\le L}G(s),\qquad
 D_X(z)=G(X-q-z)-G(X+q-z),\qquad G(v)=\langle\sigma_0\sigma_v\rangle.
\]
在接触 \(\mathcal C_R\ge c_0>0\) 的同一无穷尺度上，
\[
                 c T_R\le -S_{\Pi,R}^+\le C T_R,\qquad
                 T_R\ge\chi_R/(2R+1)\gtrsim R^{1/3}.                 \tag{1}
\]
此外，在这层内取随 \(y\) 移动的正方形 \(|X-y|_\infty\le L\)，其完整分裂项可以由一组三近点的原四点函数及**上磁端六键的奇偶记录**算到绝对 \(o(1)\)，适用于 \(1\ll L=o(R^{2/3})\)。磁端落在四次单项式的一个横向槽上时，还可逐项计算六点连通项与分裂项之间真正抵消的份额。

## 在格层上逐个三元组计算

记 \(I=\{\pm e_2,\pm e_3\}\)，\(P=\{a,b,c\}\subset I\)，\(i,j,k\) 在下式中遍历 \(i\in P,\ \{j,k\}=P\setminus\{i\}\)。设 \(s=y-X,\ h_i(s)=G(s-i),\ g_{jk}=G(j-k)\)，定义
\[
 U_P(s)=\kappa_4(\sigma_a,\sigma_b,\sigma_c,\sigma_s),\qquad
 \eta_{jk}(X,z)=g_{jk}-
 \frac{\langle d_X\sigma_z\sigma_{X+j}\sigma_{X+k}\rangle}{D_X(z)},
 \qquad d_X=\sigma_{X-q}-\sigma_{X+q}.
\]
只在 \(D_X(z)>0\) 时需要该比值。由[面上偶矩与外磁偶极的比较 (1)–(2)](reflected-split.md)，
\[
 0<\delta_{jk}\le\eta_{jk}(X,z)\le g_{jk}.
\]
具体地，给定异号域后，将固定面同号模型的 \(jk\) 二点函数按差侧从 \(X-q\) 接到远磁端的正核倾斜。所得均值即为上式分式。异号域 FKG 及强制 \(X-q\) 活跃给出下界
\(\delta_{jk}=\operatorname{Cov}(\sigma_{X+j}\sigma_{X+k},\sigma_{X-q}\sigma_{X+q})/(1-G(2q))>0\)。同一折叠给 \(D_X(z)=0\) 时所有含远差腿的项为零。

原 Wick 四次漂移为 \(d_X(e_3-g_3 W)\)，其中 \(W\) 是四个横邻自旋之和，\(g_3=G(2e_2)+2G(e_2+e_3)\)。对其一个 Wick 单项 \({:d_X\sigma_{X+a}\sigma_{X+b}\sigma_{X+c}:}\)，令 \(S_P(X;y,z)\) 为两外端接在不同累积量上的全部八项。反射面上有 \(\langle d_X\sigma_y\rangle=0\)，且含 \(d_X\) 和三个面上自旋的累积量为零。由[原六点分拆 (4)](source-crossing-drift.md) 得精确式
\[
 S_P(X;y,z)=D_X(z)\left[U_P(s)-\sum_{i\in P} h_i(s)\eta_{jk}(X,z)\right]. \tag{2}
\]
Lebowitz 与铁磁正性给 \(-\sum_i h_i g_{jk}\le U_P\le0\)。GKS 沿一键给 \(t G(s)\le h_i(s)\le t^{-1}G(s)\)，\(t=\tanh\beta_c\)。因而对任意横向位移，包括槽重合，
\[
        cD_X(z)G(s)\le-S_P(X;y,z)\le C D_X(z)G(s).                 \tag{3}
\]

为得 (1)，对每个 \(|s|\)（下文取最大范数）比较上窗 \(g((X+s)/R)\) 与 \(g(X/R)\)。在 \(|s|\le bR\) 内二者差由 \(C|s|/R\) 乘一固定紧支包络控制。包络可只扩大横向支撑，仍在下窗的正 \(q\) 侧。包络与 \(D_X(z)\) 按原权配对为 \(O(1)\)，因为 \(q\) 向格差可移到光滑磁窗，二点质量至多 \(C\chi_R\)。原上窗的配对恰为 \(2\mathcal C_R\)。沿 \(\mathcal C_R\ge c_0\) 取固定充分小 \(b>0\)，使这部分对每个 \(s\) 的配对一致有正下界，且方块始终在物理上半空间。其余层内项由 (3) 同号。坐标反射单调性给 \(T_{\lfloor bR\rfloor}\ge c_b T_R\)，例如将两维坐标按一个固定整数向原点缩小取整，每点前像有界。再沿 \(q\) 切开三维立方体即得 \(\chi_R\le(2R+1)T_R\)。此处使用此前的临界下界 \(\chi_R\gtrsim R^{4/3}\)。[磁二点输入与推导](reflected-split.md)

为证上界，在 \(|s|\le C_0 R\) 仍按位移逐项将 \(D_X\) 与光滑窗配对，花 \(O(T_{\lceil C_0R\rceil})=O(T_R)\)。取固定 \(C_0\) 大于两窗直径及间距若干倍。其外 \(X\) 到 \(z\) 的距离可与 \(|s|\) 比较，滑动红外界及原格梯度给 \(G(s)\le C\chi_R/(R^2|s|)\)、\(D_X(z)\le C\chi_R/(R^2 |s|^2)\)。对两窗至多 \(O(R^6)\) 个端点对及二维 \(|s|> C_0R\) 求和，乘 \(R/A_R^2\) 后至多为 \(C\chi_R/R\le C'T_R\)。这还给该层在每个 \(R\) 的绝对收敛，可从原半空间的迭代和中单独取出。[原格梯度与滑动估计 (3)](flat-flux-exhaustion.md)

## 将层内分裂项算到接触精度

令 \(\square_L=\{s:s\cdot q=0,\ |s|\le L\}\)，\(B_L=\sum_{s\in\square_L}U_P(s)\)，因方块对称该和与选哪个三元组无关。以
\[
 \overline{\eta}_{jk,R}=
 \frac{R}{2\mathcal C_RA_R^2}\sum_{X,z}g(X/R)f(z/R)D_X(z)\eta_{jk}(X,z),
 \qquad E_R=2\sum_{\{j,k\}\subset I}\overline{\eta}_{jk,R}.
\]
记 \(\mathcal C_R>0\)，式中的乘积也可在零接触时直接用分子定义。对 \(1\le L=o(R)\) 的层内方块，(2) 的四个三元组合计满足
\[
 S_{\Pi,L,R}=2\mathcal C_R\,\big[4B_L-E_R T_L\big]
     +O\!\left(\frac1L+\frac{T_L}{R}+\frac{L^2T_L}{R^2}\right).     \tag{4}
\]
证明时先在 (2) 中逐项代入实际磁权 \(g((X+s)/R)\)。将它在 \(X/R\) 泰勒展开至一次。对 \(\sum_P U_P(s)\)，一次矩由反演严格为零。每个 \(h_i(s)=G(s-i)\) 的横向一次矩至多 \(C T_L\)。沿 \(i\) 的分量可以把求和变量换成 \(s-i\)，完整对称方块的一次矩为零，只剩平移常数乘 \(T_L\) 和宽一格的边条。边条的绝对一次矩至多 \(CL\sum_{|v|\le L}G(Li+v e)\le C T_L\)，\(e\) 为面内另一坐标轴，用沿 \(i\) 的单调性。与 \(i\) 垂直的分量由反射为零。二阶余项的绝对矩至多 \(C L^2 T_L\)，因为 \(|U_P(s)|+\sum h_i(s)\le C G(s)\)。磁权中所有导数包络的偶极读数有统一界，且 \(0\le\eta_{jk}\le1\)，故两项误差均如 (4)。最后，
\(\sum_{s\in\square_L}G(s-i)-T_L=\sum_{|v|\le L}[G((L+1)i+v e)-G(Li+v e)]\)。原格梯度和红外上界逐项给 \(O(L^{-2})\)，故该替换的绝对费用为 \(O(1/L)\)。一个无序对 \(\{j,k\}\) 出现在两个三元组中，给出 \(E_R\) 中的二倍。红外上界另给 \(T_L\le C(1+L)\)，由此得到所述 \(o(1)\) 半径范围。

这个系数本身就在原磁端上。按[磁端奇键表示](four-odd-bond-balance.md)，令 \(b_i\) 为横向键的奇偶占据，\(\ell=\sum_{i\in I}b_i\)，\(m_X=b_{X-q,X}-b_{X,X+q}\)，\(d_0=t^{-1}-t\)。定义带符号磁端平均
\[
 \overline{F(\ell)}=
 \frac{R d_0}{2\mathcal C_RA_R^2}
 \sum_{X,z}g(X/R)f(z/R)G(X-z)\,\mathbb E^{Xz}[m_X F(\ell)]
\]
满足 \(\overline{1}=1\)。逐键换源使
\(\langle d_X\sigma_z\sigma_{X+j}\sigma_{X+k}\rangle\)
对应于 \(d_0G(X-z)\mathbb E^{Xz}[m_X(t+d_0b_j)(t+d_0b_k)]\)。两轴键和所乘的两根横键不同。把六对相加即得
\[
 E_R=4g_3-12t^2-6t d_0\bar\ell_R-2d_0^2\overline{\binom{\ell}{2}}. \tag{5}
\]
由 (2) 的逐对下界仍有 \(E_R\ge2\sum\delta_{jk}>0\)。式 (4) 保留了实际近端四点函数 \(B_L\)。若只取相对精度，单源临界电流局部极限另给 \(B_L/T_L\to\lambda_3-g_3\)，其中 \(\lambda_3=\lim_{|s|\to\infty}\langle\sigma_a\sigma_b\sigma_c\sigma_s\rangle/G(s)\)。事实上每条有限平移的 \(G(s-i)/G(s)\to1\)，而 \(T_L\to\infty\)，故可将各点的比值在正权下平均。这一替换目前的误差是 \(o(T_L)\)。[单磁腿局部极限](magnetic-source-neighborhood.md)

## 磁端与横槽重合时的六点项

固定 \(y=X+a\)，简记 \(h_b=G(a-b)\)、\(h_c=G(a-c)\)，\(D=D_X(z)>0\)，并省去 \(\eta\) 的参数。四次中包含该槽的三个三元组都可逐项求值。对 \(P=\{a,b,c\}\) 有
\[
 \begin{split}
 S_P/D&=-2h_bh_c-\eta_{bc}-h_b\eta_{ac}-h_c\eta_{ab},\\
 \kappa_6(d_X,\sigma_{X+a},\sigma_{X+b},\sigma_{X+c},\sigma_y,\sigma_z)/D
     &=2(h_b\eta_{ac}+h_c\eta_{ab}),\\
 (S_P+\kappa_6)/D&=-\eta_{bc}-h_b(h_c-\eta_{ac})-h_c(h_b-\eta_{ab}).
 \end{split}                                                        \tag{6}
\]
第一行用 \(\sigma_y^2=1\) 给 \(U_P(a)=-2h_bh_c\)。同一恒等式直接求完整 Wick 插入，得到第三行，二者相减即是六点全连通项。所有 \(h_j-\eta_{aj}\) 均为倾斜同号模型的非负二点函数。所以全部十二个带标签的重合放置上，分裂项严格负、六点项严格正，合计至多为 \(-\delta_{bc}D\)。恢复光滑上窗各花 \(O(R^{-1})\)，由 (3) 的同一磁权估计即得。沿有非零接触的尺度，两种项以及残余分别为阶一。对四个横邻位置中每个不含 \(y\) 的那个三元组，(2) 仍成立，其六点项需另算。

最后记 \(V_{\mathrm{rem},R}=\mathcal V_R^+-S_{\Pi,R}^+\)，含原六点项及该层外分裂项，保留半空间原来的求和次序。[穿源式 (8)](source-crossing-drift.md) 给平面 Ward 匹配的精确要求
\[
 V_{\mathrm{rem},R}=-S_{\Pi,R}^+
       -\frac{4}{r\gamma k}\big(\alpha\mathcal C_R-r\mathcal H_R\big)+o(1). \tag{7}
\]
其中 \(k=1-\operatorname{sech}(4\beta_c)\) 为穿源系数。式 (1) 使第一项在接触尺度上发散，括号则是有严格正下界的阶一量。式 (6) 给出了十二个重合放置中被六点项抵消的实际数值。式 (4) 将一块可随格距增长的分裂读数精确到绝对 \(o(1)\)；整层外和其余六点项能否按 (7) 留下所需有限差，仍待估计。对在上窗邻域等于一的紧支位移，(2)、(4)、(6) 对同一局部区域及权重成立，完整匹配另含[原侧向通量](source-crossing-drift.md)。

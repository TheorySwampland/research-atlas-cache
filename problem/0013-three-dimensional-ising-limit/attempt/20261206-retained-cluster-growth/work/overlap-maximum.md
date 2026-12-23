# 最大共同簇占多少平方质量

在两份独立的零场原 FK 图中，用同一个体窗 \(W\) 观察各对簇的交集。写 \(V=|W|=w^3\)，\(m_h=|C\cap C'\cap W|\)，\(K=\max_h m_h\)，\(H=\sum_h m_h^2\)，\(S=EH=\sum_{x,y\in W}G(x,y)^2\)。以下将平方质量份额定义为期望之比。\(A=EK^2/S\) 的分子可以在保留原开边的子图中读取，分母仍用完整原图。

**结论。** 若原磁化场所有方差归一子列极限均为高斯，则在无限原图以及包含 \(W\) 的任意自由宿主中，固定 \(j\) 个最大的交集占 \(S\) 的期望份额趋零。观察窗可以就是整个自由盒。沿一列无界宽度保住一个固定份额即能推出非高斯子列。该结论用到[反泡图下界在三维原模型上的推论](bulk-overlap.md)，以下有限尺度比较对任意零场温度成立。

## 在有限层内支付最大簇

把 \(W\) 分成 \(b^3\) 个等立方体 \(I\)，先令 \(b\mid w\)。计算各块质量始终沿用同一份宿主中的簇。记 \(m_{h,I}=|h\cap I|\)，\(K_*=\max_{h,I}m_{h,I}\)，\(S_I=E\sum_h m_{h,I}^2\)，\(F_b=1-\sum_I S_I/S\)。给定两张图，取质量最大的 \(h\)，则
\[
 K^2\ \le\ \sum_h\left(m_h^2-\sum_I m_{h,I}^2\right)+K K_* .
\]
理由是其余各簇对的跨块项非负，而所选簇在各孩子内的平方和至多为 \(K K_*\)。若 \(K\) 从裁图取得，先将所选交集嵌入完整图的一对簇，裁图的跨块项和 \(K_*\) 均能用完整图支付。由 Cauchy–Schwarz 及[单窗最大交集的偶矩估计](intersection-tail.md)，对整数 \(k\ge1\) 得
\[
 F_b\ \ge\ A-\sqrt{A\,e_{b,k}},\qquad
 e_{b,k}=\frac{[(2k-1)!!]^{2/k}}{S}\left(\sum_I S_I^k\right)^{1/k}.          \tag{1}
\]
这里用 \(EK_*^2\le(\sum_I EK_I^{2k})^{1/k}\)。在无限平移不变原图，各孩子的 \(S_I\) 相同且 \(\sum S_I\le S\)，故可取 \(e_{b,k}=[(2k-1)!!]^{2/k} b^{-3(1-1/k)}\)。例如 \(b=8,k=3\) 时至多 \(15^{2/3}/64<0.096\)。即使只在一个父块宽度有信息，(1) 也将 \(A\) 传到它与 \(w/b\) 之间的泡图增量。

全高斯反设使 \(S\sim VB_w\)，包括完全自由的 \(W\)。为见最后一点，对任意固定 \(0<\alpha<1/2\) 先只计边长 \((1-2\alpha)w+O(1)\) 的同心内窗。它有 \(\alpha w+O(1)\) 的外壁余量，故其平方和渐近于 \((1-2\alpha)^3VB_w\)。完整 \(W\) 的平方和不超过 \(VB_w\)，令 \(\alpha\downarrow0\) 即得。凡图的分区随机夹在该独立自由盒与无限原图的限制之间，同一个夹逼成立。本批保留中心盒内部全部原开边的裁图满足这个条件。[有外壁余量时的平方和归一化](bulk-overlap.md)

同理 \(S_I\sim(V/b^3)B_{w/b}\)，而 \(B_{w/b}/B_w\to1\)，先固定 \(b\)。因此 \(F_b\to0\)。由 (1)，\(\limsup A\le [(2k-1)!!]^{2/k} b^{-3(1-1/k)}\)。取 \(k=2\)，再令 \(b\to\infty\)，便得 \(A\to0\)。一般整数边长可按各边相差至多一格分块，各小长方体夹在边长 \(\lfloor w/b\rfloor,\lceil w/b\rceil\) 的立方体之间，同一结论成立。前 \(j\) 名之和至多 \(jK^2\)。最大交集的指数尾还给 \(K/\sqrt S\) 的每个固定正阶矩趋零。

## 从一个原簇下估

在单份原图中按任意同一规则选一枚簇，可使用独立的额外随机数。令 \(a\) 为其在 \(W\) 中的质量，\(p_x\) 为选中的簇含 \(x\) 的概率。两份单图独立，故
\[
 EK\ \ge\sum_{x\in W}p_x^2\ \ge\frac{(Ea)^2}{V},\qquad
 A\ \ge\left(\frac{(Ea)^2}{V\sqrt S}\right)^2 .                         \tag{2}
\]
选择各自最大的单簇即可使用。也可保留 \(\sum p_x^2\) 的空间分布。若只掌握单簇质量，要用 (2) 关闭反设，所需下界为 \(Ea\gtrsim w^{9/4}(S/V)^{1/4}\)。这和早先用最大磁簇推动易感率的路线相接，因为 \((Ea)^2\le E\sum_C|C\cap W|^2\)。优势在于能用同一批数据测出只保留单簇信息的实际损失。[单簇测量](../probe/overlap-single-result.md)

## 在同一尺度下估磁化四点缺口

先考虑单簇输入。记 \(M=\sum_{x\in W}\sigma_x\)，\(S_\sigma=EM^2\)，\(F_x=\sum_{y\in W}G_D(x,y)\)，\(d_{D,W}=-\kappa_4(M)/S_\sigma^2\)。在仓内的有限图反泡图式中同时取磁窗和试验权为 \(1_W\)，由 \(\sum_{x\in W}F_x^2\ge S_\sigma^2/V\)，精确得到
\[
 d_{D,W}\ \ge\ \frac{S_\sigma^2}{9V^2 S}
       \ \ge\ \frac{1}{9}\left(\frac{(Ea)^2}{V\sqrt S}\right)^2 .           \tag{5}
\]
这里 \((Ea)^2\le Ea^2\le S_\sigma\)，裁图中选出的原簇也可作 \(a\)。在 \(L=256,w=64\)，只用裁小图的最大单簇质量，(5) 最右端的估计为 \(0.0202\pm0.0072\)。这是有限盒指标磁窗的数值估计；其系数 \(1/9\) 是确定的。[有限图反泡图式 (1)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md) · [单簇分子与完整分母](../probe/overlap-single-result.md)

对两图中直接读出的 \(A\)，原无限格上固定一个非负、在小立方有正下界的光滑紧支撑检验函数 \(\varphi\)。令 \(d_\varphi(w)\) 为该尺度方差归一磁化的负四阶累积量。对所有充分大 \(w\)，有不需要全高斯反设的原临界下界
\[
                 d_\varphi(w)\ \ge\
                 c_\varphi\,\frac{A^2}{\log^2(e/A)} .                      \tag{6}
\]
\(A\) 的分母可用包含 \(W\) 的任意完整自由宿主，分子可裁边。该式没有更换物理尺度。常数 \(c_\varphi>0\) 没有数值校准。

写 \(u_w=\sum_{\|z\|_\infty\le w} G_\infty(0,z)\)，\(\lambda=u_w^2/(V B_w)\)。原格反泡图式给 \(d_\varphi(w)\ge c_\varphi\lambda\)，故只需考虑 \(\lambda\) 小于一个充分小的固定常数，因为 \(A\le1\)。此时 \(S\ge cVB_w\) 也有无条件证明。中心半宽子窗在无限图的平方和至少为 \(c V B_{\lfloor w/8\rfloor}\ge c'VB_w\)。后一比较来自 MMS，半径 \(w/8\) 以外的核不超过轴向 \(q(\lfloor w/8\rfloor)\)，半径 \(w/24-O(1)\) 的立方则处处至少为此值。对子窗中所有站对，孤立 \(W\) 的六面像点误差至多 \(Cq(\lfloor c w\rfloor)\le C'u_w/V\)，同样由 MMS。于是子窗内核矩阵的平方范数开方误差至多 \(C'u_w\)。当 \(\lambda\) 足够小时，这至多为完整无限平方范数开方的一半。增域给所有所述宿主相同的 \(S\) 下界。[六面比较式 (58)](https://arxiv.org/html/2011.02814#S3) · [平滑磁窗的反泡图式 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

取整数 \(2\le b\le w,\ r=\lceil w/b\rceil\)。把所选最大簇对的有序站对按 \(\ell^\infty\) 距离是否超过 \(r\) 分开。远站对总数 \(H_{>r}\) 在所有完整簇对上计。令 \(K_{\rm loc}\) 为任一半径 \(r\) 邻域在 \(W\) 中所含的最大完整交集质量，则逐样本
\[
 K^2\le H_{>r}+K K_{\rm loc},\qquad
 EK^2\le2 E H_{>r}+E K_{\rm loc}^2 .
\]
对远站对，单调性和 MMS 给 \(E H_{>r}\le V\sum_{r<\|z\|_\infty\le w}G_\infty(0,z)^2\le C V u_w^2/r^3\)。这是因为该段核逐点至多 \(C u_w/r^3\)。任一近邻域被网格上某枚宽 \(3r+O(1)\) 的盒罩住，候选盒至多 \(Cb^3\)。每个盒在 \(W\) 内的平方和至多 \(Cr^3B_w\)。由单盒指数尾、并界及尾积分，\(E K_{\rm loc}^2\le C r^3 B_w\log^2(eb)\)。因此
\[
                 A\le C\big[b^3\lambda+b^{-3}\log^2(eb)\big].             \tag{7}
\]
取 \(b\) 为 \(\lambda^{-1/6}\log^{1/3}(e/\lambda)\) 的向上取整，得到 \(A\le C\sqrt{\lambda}\log(e/\lambda)\)。因 \(\lambda\ge1/V\)，该选取在充分大的 \(w\) 满足 \(b\le w\)。反解得 \(\lambda\ge c A^2/\log^2(e/A)\)。例如当 \(A\) 充分小时，若 \(\sqrt\lambda<A^2\)，先前上界的单调性将强迫 \(A\le C'A^2\log(e/A)\)，矛盾。故 \(\log(e/\lambda)\le4\log(e/A)\)，代入即得。\(A\) 离开零则由连续性调常数。这样证得 (6)。

## 三站连通和样本间的涨落

令 \(T_3=E\sum_h m_h^3\)。它满足精确公式
\[
 T_3=\sum_{x,y,z\in W}\phi(x,y,z\hbox{ 同属一簇})^2,\qquad
 A^{3/2}\le T_3/S^{3/2}\le 3\sqrt A .                                   \tag{3}
\]
左界用 \(\sum m_h^3\ge K^3\)。右界用 \(\sum m_h^3\le KH\) 与 \(EH^2\le9S^2\)，后者来自给定两图的符号二矩和原 Ising 偶矩上盖。式 (3) 把最大交集判据等价地改成一份原图三站连通概率的平方和。它也说明按相同完整分母归一的裁图三矩趋零，因其中各簇对向完整图合并时三次幂和递增。

完整原图在全高斯反设下还满足
\[
                         \operatorname{Var}(H)/S^2\longrightarrow0 .        \tag{4}
\]
写 \(Q=\sum_{x\in W}\sigma_x\sigma'_x\)，给定双 FK 分区可写为 \(Q=\sum_{i,j}m_{ij}\varepsilon_i\eta_j\)，各行符号、列符号相互独立且对称。四次展开给出
\[
 E(Q^4\mid m)=3H^2-2\sum_{ij}m_{ij}^4
       +24\sum_{i<k,\ j<l}m_{ij}m_{il}m_{kj}m_{kl}.
\]
另一方面，原 Ising 的四点上盖于三个配对之和，两份独立后平方并求和，得到 \(E Q^4\le3S^2+6\operatorname{Tr}(G_W^4)\)，其中 \(G_W=(G(x,y))_{x,y\in W}\)。纯配对各给 \(S^2\)，交叉配对各给四边形迹。迹至多 \(\|G_W\|_{\rm op}^2 S\)。矩阵非负对称，其算子范数至多为最大行和。在固定 \(\eta w\) 之内求原格行和，由 Cauchy–Schwarz 至多 \(C(\eta w)^{3/2}\sqrt{B_{Cw}}\)，余下至多 \(C w^{3/2}\sqrt{B_{Cw}-B_{\lfloor\eta w\rfloor}}\)。泡图缓变与 \(S\sim VB_w\) 给 \(\|G_W\|_{\rm op}=o(\sqrt S)\)。又因 \(K/\sqrt S\to0\) 于四阶均值及 \(EH^2\le9S^2\)，有 \(E\sum m^4\le E[K^2H]=o(S^2)\)。代回并利用四边形项非负，得到 (4)。对上述夹在自由盒与无限原图之间的裁图，可在单调耦合下用两端的 \(H/(VB_w)\) 夹住裁图的同一读数。两端由 (4) 均在平方均值中趋于 1，故这类裁图的相对方差也趋零。

最大宿主 \(L=256,w=64\) 的完整 \(A=0.450\pm0.050\)，三矩比 \(0.567\pm0.099\)，总平方质量的相对方差 \(0.537\pm0.236\)。固定 \(L=4w\)，\(w=16,32,64\) 的裁小分子与完整分母给 \(A=0.357\pm0.080,0.341\pm0.083,0.387\pm0.051\)。这些值采用四条原链删一。只喂给 (2) 各自最大裁小单簇的平均质量，同三档给出的份额下界估计为 \(0.126\pm0.027,0.122\pm0.047,0.182\pm0.065\)。剩余工作是在无界尺度上证明一个正下限。[平方质量、三矩及方差](../probe/overlap-mark-result.md) · [无配准的单簇下界](../probe/overlap-single-result.md) · [自由盒已经能保证的质量](free-overlap.md)

# BFSS 保留 Gauss 约束的带荷有效算符

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 在固定广延 Fock 窗口内，用只作用于目标非 singlet 的有限罚项处理不对易投影，再作 Schur 消元，保留局部带荷、自能及内积修正。  
**状态：** 第十批解析推导完成；原题仍未解决，新证明尚未经独立复核。  
**当前结论：** 构造了正的带荷有效算符，获得保留重数、误差为能量密度二阶的低能谱比较；其低能子空间上的真正 Gauss 重建具有显式正 Gram 下界和能量上界。高阶单调算符铅笔可将谱误差降为几何秩可求和。结果仍是同一目标秩内的归约，尚未给出所需的跨秩能量／熵放大。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保持原 Hamiltonian、耦合 \(g_N^2=1/N\)、正标量质量、完整普通 singlet 迹、能量零点，以及先 \(N\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。目标仍为
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}.
\]
辅助罚项在原物理 singlet 空间上严格为零，不改变题面能量零点。它的 ambient 热迹没有被当作原题热迹。

本批起始读取缓存 main 为 `b8533c13a918ae3f9b629ea688f44d1ff957421c`，远端本尝试已推进至第九批；不从对话中较早的第七批重复开始。[第九批完整入口](https://github.com/ACACIA0047/research-cache/blob/b8533c13a918ae3f9b629ea688f44d1ff957421c/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留此前的常数、量词、来源与索引。提交前读取 `a8280b26460ecfacf949439fa66c53cbcd6ff647`，入口 blob 仍为 `55045fc720e0249b766aeb161be7b23f48cd078d`。源 main 再次核对为 `104716666422a5bb310d009b335baf713fea58a5`，保持只读。

直接接续第八批的 [局部 singlet 能隙](work/local-singlet-tensor-gap.md)、第九批的 [广延跨扇区耦合](work/local-singlet-offdiagonal.md) 和 [带荷／Gram 约束](work/charged-low-energy-gram.md)。完整谱传递仅另外采用第六批 [高玻色数谱尾](work/high-number-spectral-tail.md)。本批不修改题面、源仓库、其它问题或旧证明文件。

## 第十批：先保留真正 Gauss 约束，再消元

固定 \(M=qn\)、\(n,q\ge2\)，在 \(L=\lceil KM^2\rceil\) 的完整 ambient Fock 窗口内，写
\[
h=M^{-2}\mathsf P_L H_{M,m}^{\rm amb}\mathsf P_L,
\qquad \Pi=\Pi_M^s,
\qquad P=\text{局部源 singlet 的乘积投影},\quad Q=1-P.
\]
既有输入为 \(h\ge0\)、\([h,\Pi]=0\)、\(PhP\ge\kappa_qP\) 和 \(\|QhP\|\le\Lambda_{q,K}\)。其中 \(P\) 不必与 \(\Pi\) 对易。令
\[
h_\sharp=h+\kappa_q(1-\Pi).
\]
则 \([0,\kappa_q)\) 内的谱恰好是原物理有限窗口谱；全部目标非 singlet 谱被排除在该区间外。相对于 \(P\oplus Q\) 写
\[
h_\sharp=\begin{pmatrix}A&B^*\\B&C\end{pmatrix},\qquad A\ge\kappa_qI.
\]
因此低能物理本征问题与
\[
F(x)=C-xI-B(A-xI)^{-1}B^*
\]
的零空间精确等价，并可恢复真正的目标 singlet 本征向量。这一步没有给 \(Q\) 错加一个未经证明的目标 gauge action。

## 第十批：正的有效 Hamiltonian 与物理重建

记 \(\kappa=\kappa_q\)，定义
\[
D=C-BA^{-1}B^*,\qquad Z=I+BA^{-2}B^*,\qquad
h_{\rm eff}=Z^{-1/2}DZ^{-1/2}\ge0.
\]
\(Z\) 是内积修正，不是配分函数。由 \(\|Q\Pi P\|\le1/2\) 得到
\[
I\le Z\le\left[1+\frac{(\Lambda_{q,K}+\kappa/2)^2}{\kappa^2}\right]I.
\]
固定 \(q,K\) 后，该条件数不随 \(n,m\) 增长；但没有证明 \(Z\to I\)，不能删除它或自能项。

按重数排列物理有限窗口能级密度 \(e_j\) 与有效能级 \(t_j\)，对每个 \(e_j<\kappa\) 有
\[
\boxed{e_j\le t_j\le\frac{\kappa e_j}{\kappa-e_j},
\qquad0\le t_j-e_j\le\frac{e_j^2}{\kappa-e_j}.}
\]
该误差不乘低能态数，不要求低能级之间有谱隙，也不要求跨扇区耦合小。

令 \(E=\mathbf1_{[0,e]}(h_{\rm eff})\)、\(e<\kappa\)，并用静态图等距映射
\[
U_0=\begin{pmatrix}-A^{-1}B^*\\I\end{pmatrix}Z^{-1/2}.
\]
真正的 Gauss Gram 满足
\[
\boxed{G_E=EU_0^*\Pi U_0E\ge(1-e/\kappa)I_E.}
\]
因此无须丢弃核，即可构造物理等距映射
\[
V_E=\Pi U_0E G_E^{-1/2},\qquad
V_E^*hV_E\le h_{\rm eff}|_E+\frac{e^2}{\kappa-e}I_E.
\]
它严格保留任意源密度矩阵的熵。这里的源是带有自能修正的目标有效低能空间，并不是 \(q^2\) 个秩 \(n\) Gibbs 副本。故该上界与 Gram 下界没有解决原乘法扩秩的熵来源问题，也不声称旧局部 singlet 嵌入的 Gram 已获得下界。

完整推导见 [gauss-penalized-schur-reduction.md](work/gauss-penalized-schur-reduction.md)。

## 第十批：高阶谱精度与态数渐近的保持

取
\[
F_p(x)=C-xI-\sum_{r=0}^{p}x^rBA^{-(r+1)}B^*,\qquad p\ge1.
\]
其 \(Z\)-归一化形式严格单调下降。按重数排序的非负零点 \(t_j^{(p)}\) 满足
\[
\boxed{0\le t_j^{(p)}-e_j\le
\frac{e_j^2}{\kappa-e_j}\left(\frac{e_j}{\kappa}\right)^{p-1},
\qquad e_j<\kappa.}
\]
在固定 \(e_*<\kappa\) 的窗口，取 \(p=O(\log M)\) 可达到任意指定的 \(O(M^{-r})\) 能量密度误差，\(r>0\)；误差沿几何秩序列可求和。\(p>1\) 时这只是非线性谱证书，未将其冒充普通 Hamiltonian 的 Gibbs 态。

利用第六批固定正质量 Fock 谱逼近，以上比较进一步适用于原完整物理低能谱，另加 \(e^{-cM^{3/2}}\) 型误差。由保留重数的计数夹逼，证明了一个条件等价：沿 \(M=qn\) 先取秩、再去质量的累计态数熵，若具有共同渐近 \(D_0x^\alpha\)，则原模型与有效模型具有相同 \(\alpha,D_0\)，反向亦然。证明保留能量阈值的左右缓冲，不假设极限熵在固定能量处连续。

候选能量律的微正则指数为 \(9/14\)，候选态数系数为 \((14/9)C_{\rm target}^{5/14}\)。**本批只证明有效归约不会改变已建立的此类渐近，没有证明该渐近本身、系数数值或所需的系综极限。** 详见 [charged-effective-counting.md](work/charged-effective-counting.md)。

## 证据边界

本批为解析推导，未新增算例、数值校准、参数扫描或旧脚本重跑。Schur／Feshbach 方法为已有工具；正文注明 Griesemer–Hasler 及 Dusson–Sigal–Stamm 的 primary-source 文献，并自含给出所需块合同、余项、计数与极分解证明。第八、九批算符输入及第六批完整谱逼近保持其既有证据等级，未在本批重新认证。

新有限窗口结论允许 \(m=0\)；完整谱传递要求固定 \(0<m\le1\)，其 cutoff 不一致于零质量。全部新结论不需要长篇广延热覆盖或 dilute-block 下界。未使用子智能体独立复核，未作形式验证。

## 保留结果与剩余目标

前九批全部仍有效的结果、证明文件、量词及来源边界保留；完整旧索引见上方固定版本入口。本批从必要带荷概率与一侧 Gram 约束，推进到一个明确允许局部带荷、能重建真正 singlet 低能态的有效谱问题。

下一关键量是跨秩的联合比较：\(C-BA^{-1}B^*\)、\(I+BA^{-2}B^*\) 及更高逆矩，连同正确的熵放大。真正目标 Gauss 投影仍包含在这些块中，没有被计算出来。有效模型仍依赖目标秩的完整相互作用，其维数也未获高效算法界。

构造目前只在 \(M=qn\) 的固定倍数序列上使用 tensor 分解；不能把这种子序列的谱归约直接当作所有整数秩的极限证明。固定小正质量下完整序列的大秩能量极限、随后的零质量能量极限，以及 \(t^{14/5}\) 渐近和精确系数，均仍未闭合。

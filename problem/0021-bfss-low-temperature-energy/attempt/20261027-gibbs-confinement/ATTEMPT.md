# BFSS 正 Hermitian 逆矩层级与跨秩形式判据

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 将带荷 Schur 问题的高阶非线性谱证书改造成正的普通 Hamiltonian，控制真正 Gauss 重建，并将跨秩目标明确为逆矩的联合 Gram／能量形式比较。  
**状态：** 第十一批解析推导完成；原题仍未解决，新证明尚未经独立复核。  
**当前结论：** 构造了保留重数、误差随阶数几何衰减的正 Hermitian 层级；其低能子空间可近等距地重建为真正目标 singlet。对数阶数可达到任意指定的逆秩幂精度。结合明确列出的低温热输入后，得到普通物理 Gibbs 态、压力和能量的同精度传递。跨秩的联合形式判据已写明，但所需映射及其误差界尚未证明。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保持原 Hamiltonian、耦合 \(g_N^2=1/N\)、正标量质量、完整普通 singlet 迹、能量零点，以及先 \(N\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。目标仍为
\[
\lim_{t\downarrow0}\frac{e(t)}{t^{14/5}}
=\frac9{14}\,4^{13/5}15^{2/5}\left(\frac\pi7\right)^{14/5}.
\]

本批起始读取缓存 main 为 `8242446f6351a2e571ecd4fc3dfcfc15ee7820e1`；本尝试入口 blob 仍为 `80e1695a528ed136e054701f01ffb491f2038383`，即第十批 `41309854d46e81cc28431d5ef527080c491b550c` 的版本。源 main 再次核对为 `104716666422a5bb310d009b335baf713fea58a5`，保持只读。直接阅读第十批的 [Gauss／Schur 归约](work/gauss-penalized-schur-reduction.md) 与 [高阶计数](work/charged-effective-counting.md)，只修改本尝试目录。

[第十批完整入口](https://github.com/ACACIA0047/research-cache/blob/41309854d46e81cc28431d5ef527080c491b550c/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留此前常数、量词、来源、提交与证明索引；全部旧证明文件继续保留。

## 第十一批：从非线性谱方程到正 Hamiltonian

保留目标秩 \(M=qn\)、固定广延 Fock 窗口和真实 Gauss 投影 \(\Pi\)。第十批的辅助算符为
\[
h_\sharp=h+\kappa(1-\Pi)
=\begin{pmatrix}A&B^*\\B&C\end{pmatrix}\ge0,
\qquad A\ge\kappa I.
\]
罚项在原物理空间上严格为零。对 \(p\ge1\)，取
\[
\mathscr X_p=\operatorname{span}\{\operatorname{Ran}A^{-r}B^*:1\le r\le p\},
\qquad h_p=h_\sharp|_{\mathscr X_p\oplus Q}^{\rm compression}\ge0.
\]
这是与能量参数无关的普通 Hermitian 矩阵，不再把多项式铅笔的根视为 Gibbs Hamiltonian。

以正的 resolvent 变分误差证明：对固定 \(e_*<\kappa\)，充分大阶数下，按重数排列的每个物理有限窗口能级密度满足
\[
\boxed{0\le t_j^{(p)}-e_j\le
\frac{e_j^2}{\kappa-e_j}\left(\frac{e_j}{\kappa}\right)^{2p-2},
\qquad e_j\le e_*.}
\]
误差不乘低能态数，不要求低能级间隔，也不假设非对角耦合很小。文中保留了有理 Schur 函数不能跨越 \(\kappa\) 极点的缓冲条件。

这个 Hermitian 实现仅用 \(C\) 和前 \(2p\) 个逆矩
\(\mathcal M_r=BA^{-r}B^*\)：其 Gram 为块 Hankel 矩阵 \([\mathcal M_{r+s}]\)，能量块为 \([\mathcal M_{r+s-1}]\)。两者必须在同一个实际核的商空间上处理；没有将小 Gram 特征值自行删去，也没有假定这个冗余 Gram 条件良好。

## 第十一批：高阶真正 Gauss 重建

令 \(E_p=\mathbf1_{[0,e_1]}(h_p)\)、\(e_1<\kappa\)，\(U=J_pE_p\) 为普通 Ritz 嵌入。通过两个分离谱的 Sylvester 方程，对整个低能子空间证明
\[
\|(1-\Pi)U\|\le\zeta_p,
\qquad
\zeta_p=\frac{\|A\|\,\|B\|}{(\kappa-e_1)^2}
\left(\frac{e_1}{\kappa}\right)^p.
\]
因此真正 Gauss Gram 满足
\[
G_p^s=U^*\Pi U\ge(1-\zeta_p^2)I.
\]
固定 \(q,K\) 时 \(\|A\|=O(M)\)、\(\|B\|=O(1)\)。取 \(p=O(\log M)\) 即可使 Gram 与恒等阵之差达到任意逆秩幂精度。物理极分解映射
\[
\mathcal V_p=\Pi U(G_p^s)^{-1/2}
\]
严格保留每个输入态的熵，且在大阶数下接近原 Ritz 嵌入。它定义的普通物理压缩 \(\mathfrak h_p=\mathcal V_p^*h\mathcal V_p\) 有保留重数的夹逼
\[
e_j\le\mu_j^{(p)}\le t_j^{(p)}.
\]
这避免了在每次高阶重建中重新付出一个固定的 \(O(e_1^2)\) 谱误差。仍未声称重建子空间是原 Hamiltonian 的不变子空间。

以上有限窗口结果允许 \(m=0\)，且不依赖长篇热覆盖或 dilute-block 下界。完整证明见 [hermitian-inverse-moment-hierarchy.md](work/hermitian-inverse-moment-hierarchy.md)。

## 第十一批：普通 Gibbs 传递及跨秩判据

第六批固定正质量 Fock 谱逼近先把上述比较传回原完整谱。若指定低能密度窗口外的实际 Gibbs 概率为 \(e^{-aM^2}\) 型，则利用真实物理压缩的相对熵恒等式和温度凸割线，对任意 \(s>0\)，可选 \(p(M)=O_s(\log M)\)，在固定温度区间一致得到
\[
\begin{aligned}
0\le M^{-2}(\log Z_H-\log Z_{\mathfrak H})&\le C M^{-2s-2},\\
\|\rho_H-\rho_{\mathfrak H}\|_1&\le C M^{-s},\\
M^{-2}|\langle H\rangle-\langle\mathfrak H\rangle|&\le C M^{-s}.
\end{aligned}
\]
模型及其子空间在整个温度区间上固定。能量有单独证明，不由迹范数直接推出。

**热适用前提明确保留：** 将小密度窗口的尾概率落实到原 BFSS 的足够低温、固定小正质量区域，仍采用此前注明的广延热上界与 dilute-block 正压力下界。谱／Gram 结论不需要它们，但这项全 Gibbs 应用需要。质量零的有限窗口结论不能替代正质量全空间热迹。

此外，对目标矩形式 \(\mathbb G_p,\mathbb H_p\) 给出一个可核查的跨秩充分判据。若从 \(q^2\) 个源低能空间的张量积到目标逆矩系数空间的映射 \(L\) 满足
\[
(1-\epsilon_G)I\le L^*\mathbb G_pL\le(1+\epsilon_G)I,
\qquad L^*\mathbb H_pL\le R+\epsilon_HI,
\]
其中 \(R\le e_sI\) 为正确归一化的源和 Hamiltonian，则在
\[
\epsilon=\frac{e_s\epsilon_G+\epsilon_H}{1-\epsilon_G},
\qquad e_s+\epsilon<\kappa
\]
时，可重建严格保熵的目标 singlet 映射，能量密度增量不超过 \(\epsilon\)。这会给出正确的平方秩熵放大及
\[
p_{qn}\ge p_n-\beta\epsilon+rac{\log(1-\tau_n)}{n^2},
\]
其中 \(\tau_n\) 是源低能窗口的实际漏失概率。

**本批没有构造满足此判据的 \(L\)，也没有证明 \(\epsilon\to0\)。** 其 Gram 下界包含了仍未解决的源热空间核控制。二倍、三倍秩的可求和误差一旦获得，可与既有单侧相对秩连续模组合；目前这仍是条件推进。完整证明与来源边界见 [hermitian-thermal-transport.md](work/hermitian-thermal-transport.md)。

## 证据边界与剩余目标

本批为解析推导，未新增算例、数值校准、参数扫描或旧脚本重跑。逆 Krylov、Hermitian 双倍矩匹配及 Schur 方法为已有工具，正文注明 Freund 和 Dusson–Sigal–Stamm 的 primary-source 文献，并自含给出本批使用的误差、残差、Gram、计数和热力学推导。未使用子智能体独立复核，未作形式验证。

层级可能很快填满原高能块，不能据此声称矩阵维数降低或获得高效算法。真正目标 Gauss 投影与完整相互作用仍在逆矩中，未被计算出来。前十批全部仍有效的结论及其原有来源等级保留。

下一关键任务是对 \(C\) 与逆矩族构造实际跨秩映射，并在共同核商空间中证明相对 Gram／能量界，而不只比较裸矩条目。同秩高精度归约、可求和的逼近误差及一个充分判据，均不等于已完成跨秩放大。

固定小正质量的全序列大秩能量极限、随后的零质量能量极限，以及 \(t^{14/5}\) 渐近和精确系数仍未闭合。

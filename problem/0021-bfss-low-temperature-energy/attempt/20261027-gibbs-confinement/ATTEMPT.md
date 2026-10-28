# BFSS 最小熵筛选与全整数秩谱计数比较

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 将实际带荷恢复的控制量从 von Neumann 熵提升为最大本征值／最小熵，直接比较原 Hamiltonian 的累计态数，而不经由系综等价或微正则凹化。  
**状态：** 第十四批解析推导完成；原题仍未解决，新证明尚未经独立复核。  
**当前结论：** 趋零 Casimir 罚项模型可经次线性补秩恢复实际低能态数，能量密度偏移为 \(O(N^{-(1-5a)/14})\)，态数损失因子的对数为 \(O(N^{1+a}\log N)=o(N^2)\)。进而得到全整数秩的右正则化微正则上下包络相等，以及无需能量缓冲的基态能量密度上下极限相等。匹配低能态数渐近及固定参数热极限仍未证明。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保留原 Hamiltonian、\(g_N^2=1/N\)、完整普通 singlet 迹、正标量质量、未扣除的能量零点，以及先 \(N\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。目标仍为
\[
\frac{e(t)}{t^{14/5}}\longrightarrow
C_{\rm target}=\frac9{14}4^{13/5}15^{2/5}(\pi/7)^{14/5}.
\]
辅助罚项只用于受控比较，不改变原题定义。

本批起始读取的缓存 main 为 `57ace64969e6f33862352ec3d7a16ea15819d31a`；本尝试入口仍为第十三批 `23d4d5763d6eaf57cd69958485938ebbbb62cd42` 的版本，blob 为 `d27f22a76518fba8d4cdd66fa998a644c9bfbb66`。源 main 读取为 `104716666422a5bb310d009b335baf713fea58a5`，保持只读。直接接续第十三批的 [Casimir 筛选](work/vanishing-casimir-screening.md)，并读取源 [moment-screen recovery](https://github.com/ACACIA0047/bfss-matrix-model/blob/104716666422a5bb310d009b335baf713fea58a5/research/bfss-low-temperature-energy/work/moment-screen-recovery.md) 的实际分支、Gram 归一化及表示因子配对。

[第十三批完整入口](https://github.com/ACACIA0047/research-cache/blob/23d4d5763d6eaf57cd69958485938ebbbb62cd42/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留此前常数、量词、提交、依赖与证明索引。旧证明文件全部保留；本批只修改本入口并新增两篇证明。

## 第十四批：从平均熵恢复到谱容量恢复

固定有限电荷集 \(\mathscr L\)，将输入不变态写为
\[
\sigma=\bigoplus_{\lambda\in\mathscr L}
\frac{I_{V_\lambda}}{d_\lambda}\otimes\tau_\lambda.
\]
保持源构造的完整 flavor 平均，实际筛选过程可写成：对表示因子作偏迹，随后施加至多 \(J\) 个局域化收缩与各分支的精确等距映射。表示配对损失一个 \(d_\lambda\) 因子，而不损失第二个该因子；连续 flavor 平均不产生额外基数因子。因此
\[
\boxed{\|\Phi(\sigma)\|_\infty
\le J\left(\sum_{\lambda\in\mathscr L}d_\lambda\right)
\|\sigma\|_\infty.}
\]
这是对实际恢复构造的新算符范数估计，不能仅从此前的 von Neumann 熵下界推出。它允许控制一个指数大谱空间的均匀态，避免“少量高能权重承载大部分熵”的漏洞。

## 第十四批：真实跨秩态数不等式

令
\[
\widehat H_N=H_{N,m}^{\rm amb}+cN^{-a}\mathcal C_N,
\qquad0\le a<1/5,\quad c>0,
\]
其中 \(\mathcal C_N\) 是包含玻色和费米项的总 Gauss Casimir。固定 \(0<m\le1\) 和有限上能量密度 \(E_*\)。记 \(\widehat{\mathcal N}_N(x)\) 与 \(\mathcal N_N^s(x)\) 分别为两种实际算符在能量 \(xN^2\) 以下的累计态数。

可选定与 \(x\in[0,E_*]\) 无关的常数，使
\[
M_N=N+\lceil\sqrt{R+1}\,N^{(1+a)/2}\rceil,
\quad\Delta_N=CN^{-\gamma_a},\quad
\gamma_a=(1-5a)/14,
\]
并且
\[
\boxed{
\mathcal N_N^s(x)\le\widehat{\mathcal N}_N(x),\qquad
\mathcal N_{M_N}^s\!\left[
 (N/M_N)^2(x+2\Delta_N)\right]
\ge e^{-\ell_N}\widehat{\mathcal N}_N(x),
\quad\ell_N=O(N^{1+a}\log N).
}
\]
证明首先对实际谱投影的均匀态作径向局域化，再使用上述最大本征值预算和既有恢复能量界，最后由谱 Markov 不等式得到真正的目标本征态数下界。目标是未截断的完整物理 Hamiltonian，不是形式矩阵；源态数为空时不等式仍成立。

这项结论不要求温度、平面极限、低能级间隙、微正则熵凹性或系综等价，也不使用长篇广延热覆盖及 dilute-block 下界。它允许损失 \(e^{o(N^2)}\) 的态数因子，**不是逐能级保重数的等距映射**。完整证明及明确因子见 [min-entropy-screening.md](work/min-entropy-screening.md)。

## 第十四批：全整数秩的谱包络与基态

对物理源的均匀谱态使用同一构造，平凡电荷的范数损失仅为 \(J\le256N/r\)。这直接给出有界补秩 \(N\to N+r\) 的实际态数恢复，不从压力连续性反推态数。

利用 \(M_N\) 的相邻差最终至多二，对每个固定正质量和 \(h>0\)，得到
\[
S_\pm^s(x)\le\widehat S_\pm(x)\le S_\pm^s(x+h),
\]
其中 \(S_\pm\) 是 \(N^{-2}\log(1+\mathcal N_N(x))\) 的全整数秩上下极限。因此两模型的**右正则化**上下包络严格相等；固定质量下，除至多可数个阈值之外，未正则化包络也相等。任一模型若已有连续的固定参数态数熵极限，则另一模型具有相同极限。这里没有把上、下包络视为已经重合。

对规范化基态能量 \(g_N\) 与 \(\widehat g_N\)，无需阈值正则化即有
\[
\boxed{\liminf_N\widehat g_N=\liminf_Ng_N,
\qquad\limsup_N\widehat g_N=\limsup_Ng_N.}
\]
这是直接谱结论，没有交换零温与秩极限，也没有确定该基态能量密度的值。

## 第十四批：原题领先态数的明确替代目标

继续保持先秩、后质量的包络。对任意 \(\alpha>0\)、\(D>0\) 及有限残余熵 \(s_0\ge0\)，有条件等价
\[
\boxed{
s_{s,\pm}(x)=s_0+D x^\alpha+o(x^\alpha)
\quad\Longleftrightarrow\quad
s_{\widehat H,\pm}(x)=s_0+D x^\alpha+o(x^\alpha).
}
\]
这在 **全部整数秩** 上成立，且直接比较微正则计数，保留可能的非凹信息。因而匹配 \(\alpha=9/14\)、\(D=(14/9)C_{\rm target}^{5/14}\) 的目标可直接落在明确的完整 ambient 多项式 Hamiltonian \(\widehat H_N\) 上，不再需要事先构造逆矩的跨秩映射。其后传递到 canonical 领先能量系数时，第十二批桥接定理的暖温度热上界条件仍须保留。

**匹配态数渐近本身仍未得到。** 这些等价与恢复也没有证明所需固定温度的能量极限。阈值缓冲、各个包络方向、连续点及基态证明见 [casimir-spectral-counting.md](work/casimir-spectral-counting.md)。

## 证据边界与研究方向

关键上游输入仍是源 moment-screen 几何恢复和先前有限秩径向算符估计；其既有证据等级未升级。本批新增的是对该实际构造的最小熵控制、实际态数恢复、全秩微正则及基态包络比较。不是通过旧热迹等式直接推断微正则等价。

还考察了从群热核与扭曲迹正性绕过筛选的路线，但未获得所需正性，不作为输入。新正文注明 2026 年 BFSS Pfaffian 相位研究，并区分“路径被积函数有相位”与“已积分扭曲迹的符号尚未判定”，未采用 phase quenching。

本批没有新增算例、数值校准、参数扫描、旧脚本重跑、子智能体独立复核或形式验证。前十三批所有仍有效的结论和来源边界保留。所有谱计数均先固定正质量；未声称质量零全空间态数有限或任意对角质量路径有效。

下一关键任务是估计 \(H_{N,m}^{\rm amb}+cN^{-a}\mathcal C_N\) 的实际低能谱熵，或证明其连续的固定参数谱熵极限。完整原题所需的全序列能量极限、随后零质量能量极限及 \(t^{14/5}\) 精确系数仍未解决。

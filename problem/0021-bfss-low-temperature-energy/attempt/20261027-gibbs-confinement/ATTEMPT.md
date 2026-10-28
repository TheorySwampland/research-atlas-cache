# BFSS 有限环境相干筛选与可解码低能子码

**目标：** 判定 [题面](../../problem.md) 中完整 singlet 能量的顺序极限与 \(t^{14/5}\) 精确系数命题。  
**路线：** 将连续 flavor 筛选离散为有限 Kraus 通道，控制相干环境的大小，再推导有序谱比较与可恢复量子子码；不把仅有的熵界当作相干恢复。  
**状态：** 第十七批解析推导完成；原题仍未解决，新推导尚未经独立复核。  
**当前结论：** 连续平均可以用多项式个完整 flavor 赋值替代，同时保留整个源低能空间的能量形式界。所得通道的环境对数维数为次广延阶，给出带明确索引除数的有序谱比较；任意具有正广延态数率的源能量窗中，存在相同领先对数维数的可解码量子子码。降秩／补秩尺度仍未闭合，匹配低能态数与固定参数热极限尚未得到。

开始日期：2026-10-27（Asia/Shanghai）。本批日期：2026-10-28。

## 题面与接续

保持原 Hamiltonian、\(g_n^2=1/n\)、全部原费米模式、普通完整 singlet 迹、正标量质量、未扣除的能量零点，以及先 \(n\to\infty\)、再 \(m\downarrow0\)、最后 \(t\downarrow0\) 的顺序。目标仍为
\[
\frac{e(t)}{t^{14/5}}\longrightarrow
C_{\rm target}=\frac9{14}4^{13/5}15^{2/5}(\pi/7)^{14/5}.
\]

本批起始读取 main 为 `732f19d6164ea7f5e0e29046ac969123d0b6b1d1`，即第十六批；入口 blob 为 `2285c99dbb145c8580f07f64c7f68fd2fb383270`。准备提交时读取 `a45554581d009f8aefe8dfa4358499d362c9d39c`，入口仍未变化。源 main 再次读取为 `104716666422a5bb310d009b335baf713fea58a5`，保持只读。

[第十六批完整入口](https://github.com/ACACIA0047/research-cache/blob/732f19d6164ea7f5e0e29046ac969123d0b6b1d1/problem/0021-bfss-low-temperature-energy/attempt/20261027-gibbs-confinement/ATTEMPT.md) 保留此前结果、量词、提交、依赖及证明索引。直接接续第十五批 [统一谱筛选通道](work/uniform-spectral-screen-channel.md)，并读取源带荷恢复、未作 flavor 平均的角块导数上界，以及固定旁观块几何。第十六批的角块电荷估计与两向比较完整保留；没有将当前新通道冒充其逆映射。本批只新增两篇证明并更新入口。

## 第十七批：连续平均的有限分支化

固定 \(0<m\le1\)、\(0\le a<1/5\)、\(c>0\) 和有限源能量密度窗 \(E_*\)。设
\[
\widehat H_n=H_{n,m}^{\rm amb}+cn^{-a}\mathcal C_n,
\quad \mathscr E_n=\mathbf1_{[0,E_*n^2]}(\widehat H_n)\mathscr H_n^{\rm amb},
\]
\[
q_n=\left\lceil\sqrt{R+1}\,n^{(1+a)/2}\right\rceil,
\quad R=\max\{1,E_*/c\},\quad M_n=n+q_n,
\quad\gamma=(1-5a)/14.
\]
这里 \(\mathcal C_n\) 是总 Gauss Casimir，而非只含费米项的 Casimir。

将径向极分解、表示因子偏迹、局域化和各个实际 singlet 分支写成 Kraus 算符后，每个完整 flavor 赋值本身已是保迹通道。所需 Kraus 数至多
\[
\Gamma_n=J_n\sum_{\lambda\in\mathscr L_n}d_\lambda,
\qquad J_n\le\lceil256n/q_n\rceil,
\qquad \log\Gamma_n=O(n^{1+a}\log n).
\]
无需以另一个高维 Haar 离散化来实现颜色 twirl，也不额外损失第二个表示维数因子。

源逐 flavor 导数及完整轨道／势界给出保守估计
\[
\|\Xi_{\boldsymbol u}^{*}(H_{M_n,m}^s)\|\le Cn^4
\]
在整个有限源空间上一致成立。这一步使用未平均的算符界，不能只由旧平均能量界推出。另一方面，初等振子热上界给出 \(\log\dim\mathscr E_n=O(n^2)\)。因此用自含的有界矩阵浓缩论证，可选 \(s_n=O(n^7)\) 个完整赋值，使其有限平均 \(\widetilde\Psi_n\) 满足
\[
\boxed{
\widetilde\Psi_n(I)\le\Gamma_nI,
\qquad
\widetilde\Psi_n^*(H_{M_n,m}^s)
\le H_{n,m}^{\rm amb}|_{\mathscr E_n}+\epsilon_n n^2I,
\qquad \epsilon_n\le Cn^{-\gamma}.
}
\]
同一通道对窗口内所有输入态成立，与温度无关。有限选择由正概率论证保证存在；没有声称已数值选出或能够高效计算这些赋值。

其 Stinespring 环境维数可取
\[
D_n\le s_n\Gamma_n,
\qquad \boxed{\log D_n=O(n^{1+a}\log n)=o(n^2).}
\]
因而存在精确等距映射
\[
\mathcal V_n:\mathscr E_n\longrightarrow
\mathcal H_{M_n}^s\otimes\mathbb C^{D_n},
\qquad
\mathcal V_n^*(H_{M_n,m}^s\otimes I)\mathcal V_n
\le H_{n,m}^{\rm amb}|_{\mathscr E_n}+\epsilon_n n^2I.
\]
环境是数学上的分支记录，**不是原模型新增的零能量自由度**。有限平均也未被证明在 diamond norm 中逼近旧连续通道。完整推导见 [finite-flavor-coherent-screen.md](work/finite-flavor-coherent-screen.md)。

## 第十七批：有序谱而非仅平均能量

将上述精确等距映射用于 min--max，保留环境带来的重数，得到
\[
\boxed{
E^{s,(M_n)}_{\lceil j/D_n\rceil}
\le\widehat E^{(n)}_j+\epsilon_n n^2,
\qquad \widehat E_j^{(n)}\le E_*n^2.
}
\]
于是同一固定通道同时给出所有 \(0\le x\le E_*\) 的累计态数比较
\[
\mathcal N_{M_n}^s\!\left[(n/M_n)^2(x+\epsilon_n)\right]
\ge\left\lceil\widehat{\mathcal N}_n(x)/D_n\right\rceil.
\]
不再另付谱 Markov 步骤的窗口概率因子，也不需要在通道本身的误差之外再引入正能量松弛。但索引除数 \(D_n\) 不能删去；这不是直接进入原物理空间的逐能级保重数等距映射。

## 第十七批：保持领先维数的可解码量子子码

令 \(d_n(x)=\widehat{\mathcal N}_n(x)\)。对有限环境维数 \(D\)、恒等像预算 \(\Gamma\) 的通道，本批直接计算 Haar 随机 \(k\) 维子空间的二阶矩，得到记录与逻辑参考的解耦界
\[
\mathbb E\|\rho_{RE}-\pi_R\otimes\sigma_E\|_1
\le\sqrt{2kD\Gamma/d}.
\]
应用于同一筛选通道的任意较小源窗，对任意固定 \(s>0\)，只要该窗有正广延态数率，就存在编码和解码，使
\[
\log k_n\ge\log d_n(x)-\log D_n-\log\Gamma_n
-4s\log n-O(1),
\]
且一个 \(k_n\) 维最大纠缠态传输并解码后的迹范数误差不超过 \(2n^{-s}\)。因此
\[
\boxed{n^{-2}\log k_n=n^{-2}\log d_n(x)-o(1).}
\]
每个编码输入态的真实物理输出平均能量都不超过 \(n^2(x+\epsilon_n)\)，而非仅对平均码态成立。

这比“Rényi 熵损失次广延”多控制了实际量子相干信息；但仅对选出的子码给出纠缠传输结论，**没有**证明整个源空间的可逆恢复或 diamond-norm 接近恒等。输出具有平均能量预算，不被宣称严格支持于相应目标谱窗；解码器也没有低能量实现或高效算法保证。谱比较与量子码结论的精确区分见 [coherent-screen-spectrum-code.md](work/coherent-screen-spectrum-code.md)。

## 依赖、取舍与剩余目标

新的有限分支、相干环境、有序谱和解耦推导均在正文给出。矩阵浓缩及 one-shot decoupling 的标准 primary-source 背景已注明，未将它们当作 BFSS 热力学结论。筛选几何、径向整谱能量预算及未平均导数估计仍是固定源版本的继承输入。本批不使用长篇广延热覆盖或 dilute-block 下界，全部结论先固定严格正质量。

本轮没有改善第十六批的 \(O(rN^2)\) 角块电荷界，也未证明旁观块可以在原物理模型中无代价吸收这个环境。现有向下范围 \(r=o(N^a)\) 与向上缓冲 \(q_n\asymp n^{(1+a)/2}\) 仍失配。因此不能由本批的相干等距映射或子码推出同秩闭环、乘法扩秩或唯一热极限。

本批为解析探索，没有新增算例、数值抽样、参数扫描、旧脚本重跑、独立子智能体复核或形式验证。没有调用不可用的子智能体能力。前十六批仍有效的结论、来源等级及量词全部保留。

原题所需的固定小正质量全序列能量极限、随后零质量能量极限，以及匹配的 \(9/14\) 态数渐近和 \(t^{14/5}\) 精确系数仍未证明。下一实质目标仍是实际角块电荷／几何恢复的尺度改进，或对明确的罚项 Hamiltonian 取得匹配态数估计；本批提供了可用于后续相干跨秩论证的有限记录，而不是这些缺口的替代。

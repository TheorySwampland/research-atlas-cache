# 第一批研究进度

日期：2026-10-31（Asia/Shanghai）。尝试于 2026-10-30 开始。

本文件保留第一批结论及当时的未闭合处；后续加强和当前任务见 [第二批续研进度](continuation.md)。

## 目标校准

本尝试接续 `adjoint-qcd2` 当前修订后的题目。参考快照为 [`dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81`](https://github.com/TheorySwampland/adjoint-qcd2/tree/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81)，具体目标来自 `adjoint-qcd2-sine-law-2` 的 [修订题面](https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/input/66-adjoint-qcd2-sine-law.md)。

工作仓库 `problem.md` 仍是旧的 bare link-zero 参考约定；参考仓库旧单元已给出针对该约定的否定论证。新单元把参考改为

\[
p(r_0)=s_N+k,\qquad
s_N=0\ (N\text{ odd}),\quad s_N=N/2\ (N\text{ even}).
\]

Owner 要求继续参考仓库的目标，因此新尝试跟进这一修订，保留工作题面只读。没有把旧反例重新包装成修订问题的解答。

参考新单元记录了有序谱极限、非负张力、有限非负一阶质量系数及相应 tangent framework 的推导；这些长证明链仍带有其原有待复核状态。本批以明确列出的相关部分为输入，推导新的解析命题。**严格正的 bulk 系数及全秩正弦律仍未解决。**

## 主要推进

### 占据尺度

[mass-coherence.md](../work/mass-coherence.md) 用一个 Cartan 方向上的 \(R\) 个真实电流振子，保留整个旁观环境，经 \(2R\) 维向量值 Wigner–Hardy 不等式得到

\[
\mathcal Q_{I_R}^{H}(X)
\geq\frac{\kappa_N}{16}
\left\langle X,\frac{R^2}{\mathscr L+R^2}X\right\rangle,
\qquad \mathscr L=1+L_0^{\rm L}+L_0^{\rm R}.
\]

对不交叠 dyadic shell 求和，取 \(K\asymp gL\)，得到

\[
\boxed{
\left\langle\log\left(1+\frac{K^2}{\mathscr L}\right)\right\rangle
\leq\log32+\frac{16\log4}{\kappa_N}\mathcal Q_K(X).
}
\]

因此低于 \(K^{2-\epsilon}\) 的全部 grade 概率趋于零，而不只是已有平均占据数达到 \(K^2\)。结合一阶能量上界，归一化 grade 在 \((0,\infty)\) 上两端紧；并不声称集中在单一能级。

对 SU(2) 的实际 sign-reduced tangent 家族，该估计还给出未加逆权的反号 fermion pair measure 在同一尺度的 tightness。协变频率恒等式

\[
|u^2-v^2|=|\lambda|=O(K)
\]

进一步使 \((u/K,v/K)_*(\nu/K)\) 的所有子列极限落在正对角线上，可写作 \(\operatorname{diag}_*\mu_Q\)。这里 \(\mu_Q\) 允许为零，且可能依赖 tangent 家族与子列。

非零质量 affinity 现可精确等价为：存在固定 \(0<\eta<A<\infty\)，使

\[
\liminf_{L\to\infty}
K\int_{\eta K^2\leq u^2+v^2\leq AK^2}
\frac{d\nu_{Q,L}(u,v)}{(u+v)^2}>0.
\]

新结果补上了这里的未加权配对尺度控制，仍没有证明上述正下界。低端逆平方权的一致可积性也没有被偷换为已知结论。

### 辅助电流源

[source-electric.md](../work/source-electric.md) 给出仅用 Kac–Moody 交换关系与 Sugawara 正性的 Coulomb 高频尾估计：

\[
|\mathcal C_{R,S}[\psi]|
\leq C\left[R^{-2}\langle K\rangle_\psi
+R^{-1}\|\psi\|\langle K\rangle_\psi^{1/2}\right],
\qquad K=L_0+\overline L_0.
\]

非标量 holonomy kernel 在正常序时产生的 \(J_0\) 项被完整保留。该界不要求源表示具有普通自旋的整圆 CAR 延拓。

结合参考中已构造的有限 affine-module 源及零质量 current frame，可构造半有界闭的辅助 current/rotor form；固定圆周下具有 compact resolvent，并满足

\[
q_{\rm s}^{\rm cur}[V\psi]=q_{\rm i}[\psi],
\qquad H_{\rm s}^{\rm cur}V=VH_{\rm i}.
\]

这补上了源的一个分析步骤：精确保能转移及两侧 Hamiltonian 的时间演化相容性。仍须识别切口处的 canonical gauge-electric / full-CAR seam，构造真实端点群作用并完成物理 reclosure；辅助源定理本身不是已完成的 SU(4) 带电 tangent map。

### 正弦比例的选择缺口

[defect-response.md](../work/defect-response.md) 从参考给出的 SU(4) 八点局部 hypergroup 导出更严格的有限轨道结构。在具有正确通量分级的正 kernel 作用下，每个完整 orbit 有 \(4n\) 个 phase，每个通量恰有 \(n\) 个，且 \(1\leq n\leq6\)。joint mass-character eigenspace 的维数恰为 \(n-1\)。

对八点 orbit，如果校准后的中性块中一个条件 Haar 原子达到允许的最小权重 \((2-\sqrt2)/4\)，正性强迫相邻块等权，并确定 canonical SU(4) mass profile，差一个实振幅和方向。局部共形 hypergroup 的 Haar 原子并未被自动认定为相互作用 phase 的这个条件权重。

更直接地，若实际 normalized fundamental channel 已在整个 tangent class 上实现，记四扇区最小质量响应为 \((-A,-B,-C,-B)\)，\(r=\sqrt2-1\)，则该通道作用于第 0、1 扇区极小态后的非负 excess 分别为

\[
\delta_0=B-rA,\qquad\delta_1=C-rB.
\]

精确恒等式是

\[
\boxed{g(\alpha_{4,2}-\sqrt2\,\alpha_{4,1})=\delta_0-\delta_1.}
\]

所以证明正弦比例可以转为证明两个选择缺口相等；不必先完成全部真空分类。非零性另需 \(\delta_0<(1-r)A\)。文稿还给出 Ward 误差版，以及允许反向 canonical 分支的精确阈值 \(\kappa_-\leq(3-2\sqrt2)\kappa_+\)。这些物理应用均以仍待完成的实际带电 tangent lift 为前提。

### 自适应接合尺度

[adaptive-collar.md](../work/adaptive-collar.md) 分开了“固定 collar 要求一阶 Casimir 矩”和“bulk tangent 只需次广延能量”两个问题。若实际端点 isotypic instrument 保持受保护 core，并且完整物理接合允许每个分支选择宽度，则取

\[
\ell_r=\frac{\gamma}{g\sqrt{1+C_2(r)}}
\]

可以把动能 \(\ell_r^{-1}\) 与电场 \(g^2\ell_r C_2(r)\) 的平均预算降至 half-Casimir 矩。令

\[
Z_L=\langle\sqrt{1+C_{\rm endpoint}}\rangle,
\]

保留电场交叉项后有

\[
\Delta q_L\leq Cg\bigl[Z_L+\sqrt{(gL)Z_L}\bigr].
\]

故 \(Z_L=o(gL)\) 即足够保持 tangent 类。一个 trace-norm 局部化界同时控制固定物理 band 的质量密度，保持正确的极限顺序。该定理的端点作用、instrument 相容性和完整宽度可调接合界都被列为假设；本批没有声称这些已对 canonical SU(4) 源成立。

## 后续切口

最值得继续的两条路线现更明确：

1. **SU(2)：** 用真实 tangent/ground 方程或有控制的电流通道，为已经定位到占据尺度的正测度取得非零质量。具体目标是上述一个固定 annulus 的 conductance 下界；无需重做全局平均占据数或本批的配对 tightness。
2. **SU(4)：** 从已闭的辅助 current source 识别真实切口端点作用，建立完整接合估计，再研究极小态上的 \(\delta_0,\delta_1\)。全局 Sugawara 只给端点 half-Casimir 的边界量级 \(O(gL)\)，不等于所需的 \(o(gL)\)。

本批没有改动原题、参考单元或其他题目，也没有做格点对角化、DMRG、张力拟合。证明的范围、来源依赖和未闭合处均在各原稿中明确标出。

# 源端恢复与完整 jet 系统的四次分支排除

- **目标：** 沿“潜在无界序列受到约束”路线，推进 strict projective CY 三维簇的统一 Hodge 和上界；优先处理实际最小可动体积的源端恢复代价。
- **路线：** 从源端分歧恢复与局部 $1+3$ 分解出发，定位实际剩余 sheet，并用完整 $U$ 系统的残余基点交数排除它们。
- **状态：** 本次续算完成。在已审核的原子性、多点正性和完整 jet 输入下，指定点数的实际 quartic 分支已被排除；统一 $V$ 上界及全局目标仍开放。新证明经过本轮交叉检查，待外部独立数学复核。
- **一句话结论：** 实际完整 jet 系统 $U$ 必须双有理：非双有理映射要求至少 $27m^3$ 的伴随基点损失，但该系统的残余 nef cube 严格小于 $26m^3$。

## 任务与来源

题目为本目录所属的 [problem.md](../../problem.md)。本尝试只修改自己的目录。参考仓库固定于 `ACACIA0047/calabi-yau-threefold@535f63be490220aa2c32d32dcb444323f30d7892`；初始工作仓库为 `ACACIA0047/research-cache@00a653727ca9a942994dd60e4f560813fb56fb67`。开始日期为用户时区的 2026-10-28。

已阅读两个 Hodge 单元的入口、相关历史与当前交接，精读用户指定的三份原始证明及其相关后续。旧交接中的配额暂停属于此前批次；本轮用户明确指定在本仓库新建尝试并继续。

## 本次续算：实际 quartic 分支排除

第一批次已在 [5c8e7612ae57](https://github.com/ACACIA0047/research-cache/commit/5c8e7612ae57256b47d1f196c4d3ff921aa6dafe) 提交。本次用户要求继续，沿其标记点剩余三次因子推进；日期仍为用户时区的 2026-10-28。

完整新证明见 [marked-companion-volume-exclusion.md](work/marked-companion-volume-exclusion.md)。先证明一般三维判据：若 $h^0(H-D)\le1$ 对每个源端素除子成立，实际完整点系统 $U$ 满射到各点的 leading 和 next jets，且 $Q=\pi^*H-\sum_i m_iE_i$ nef，则

$$
\boxed{\deg\phi_U>1\ \Longrightarrow\
Q^3>\sum_i m_i^3,\quad\text{等价于}\quad H^3>2\sum_i m_i^3.}
$$

每个标记 Veronese 平面的额外 sheet 必须由实际残余基点的例外素除子提供。比较该素除子在光滑吹起中首次出现时的一般 ruling fibre／直线，证明其总基点系数至少为 $m_i$，而移动交数至少为 $m_i^2$，因此每点至少消耗 $m_i^3$。

对原构造的精确参数

$$
m=\lfloor V^{1/4}\rfloor\ge51,\qquad
N=\left\lfloor\frac{V-36}{m(m+1)(m+2)}\right\rfloor-21,
$$

已有输入给 $N\ge27$、完整 jets 和 $Q_m$ nef-big；直接计算给

$$Q_m^3=V-Nm^3<26m^3<Nm^3.$$

故 $U$ 的比值字段已是 $\mathbf C(X)$。原 adjoint $A$ 包含 $U$，其字段也必须是全字段；指定的四次真子字段不可能发生。该结论不需要正规闭包为 general type，也不需要估计原来的 $\tau$。

辅助 cube 仅用于同一系统的精确基点损失比较，未被当成新的 CY 源端最小体积；也未循环使用 $V^{3/4}$ 的 Chern、Hodge 或 canonical-cover 估计。

## 第一批次结果（保留条件计算）

以下是本次排除证明的历史背景；这里的假想无界 quartic 序列，在上述精确高体积 retained 构造中已经被本次结果排除。一般整 big 提取与精确恢复端点仍保留其各自适用范围。

1. **起点的准确范围。** $V=\mu_{\mathrm{mov}}$ 是实际完整体积的整最小值；$c_2H$ 在选择子的光滑 nef 模型计算。排除 fibred smooth flop 与 Hodge 和不超过 $42$ 的分支后，$V\ge27^4$ 给 $c_2H<48V^{3/4}$；$V\ge168^4$ 给 $h^{1,1}+h^{2,1}<36\,243\,581\,184V^{3/4}$。详见 [假设审核](work/assumption-audit.md)。
2. **另一实际源端除子。** 对原源端任何整 big 除子 $N$，统一整数 $m_{\mathrm{CY}}$ 使 $P_N=\operatorname{Mov}|m_{\mathrm{CY}}N|$ 成为整大可动除子，并有 $\operatorname{vol}(P_N)\le m_{\mathrm{CY}}^3\operatorname{vol}(N)$。对真正正规闭包的约化分歧 $B$，设 $t=\operatorname{lct}(X,B)$，则
   $$V\le\operatorname{vol}_X(P_B)\le8m_{\mathrm{CY}}^3t^{-3}b<45920m_{\mathrm{CY}}^3t^{-3}V^{3/4}.$$
   此处 $b=\operatorname{vol}(\mathscr L)/[\mathscr L:\mathbf C(X)]$。没有把辅助模型的 cube 当作源端体积。详见 [源端分歧恢复](work/source-branch-recovery.md)。
3. **具体必要奇性。** 实际四次分支若 $V\to\infty$，必有 $t=O(V^{-1/12})$，并在全有限光滑映射区域之外存在 $\operatorname{mult}_xB\gtrsim V^{1/12}$。因此只需在该坏区域证明 $\operatorname{mult}_xB\le CV^\gamma$、$\gamma<1/12$，就能关闭这个分支；该上界仍待证明。
4. **实际最小性强迫基点损失。** 四次惯性与目标预算给可见分歧 degree 小于 $130V^{3/4}$；最小性给源端交数至少 $V/m_{\mathrm{CY}}$。差额精确分解为
   $$\sum_i a_i^2\operatorname{mult}_{q_i}(B)+\mathfrak D_{\mathrm{rest}}\ge V/m_{\mathrm{CY}}-130V^{3/4},\qquad\mathfrak D_{\mathrm{rest}}\ge0.$$
   因而标记点重数必须达到 $V^{1/4}$ 量级，或其余基点带来线性的交损失。额外两阶 jet 满射给每个标记点例外赋值 $e=f=1$，定位出剩余三次因子。详见 [实际基点损失](work/branch-base-defect.md)。
5. **精确恢复端点。** 对旧 norm 源端类，定义了与进一步解消无关的 $\sigma_{\mathrm{sm}}$，证明其同时是完整环和完整体积恢复的精确端点，并在已构造的 point cleanup 下单调。固定 quotient 的另一个精确参数 $\sigma_{\mathrm q}$ 则满足 $\tau\le\sigma_{\mathrm q}$；两者未混同。详见 [内在恢复阈值](work/intrinsic-recovery-threshold.md)。

## 验证与下一步

本轮交叉检查了伴随赋值是否出现在实际主化模型上、源端素除子的原子性排除、标记平面的保持、首次出现的基点阶数及后续有效扣除的符号。[精确算术脚本](script/check_marked_companion_budget.py) 用平移后的多项式非负系数验证全部 $m\ge51$ 的常数，结果见 [marked-companion-check.json](output/marked-companion-check.json)。几何证明未被机器形式化。

下一步应梳理 degree-one $U/A$ 像及其他点数构造在全局分支中的位置，并处理其非 crepant 源端恢复。度数为一时不再有强制伴随 sheet，不能继续套用本次下界。原 [有限置换检查](script/check_quartic_inertia.py) 和 [历史障碍](work/recovery-barriers.md) 作为前一批次记录保留。

## 目前不能声称的结论

尚未证明原相对 MMP 的 $\tau\ge aV^{-\gamma}$，也尚未无条件构造体积小于 $CV^\theta$、$\theta<1$ 的源端整大可动除子。这些结论对排除本次具体 quartic 分支已非必需，但全局恢复问题仍在；第一批次的 $t$ 比较仍不能称为对 $\tau$ 的已证控制。

本次实际四次分支排除不等于全局分支穷尽。统一 Hodge 上界、双有理有界性、所有光滑模型的变形有限性均未在本次推出，分别需要相应的全局论证。

完整综合与下一步见 [结果](output/result.md)；版本、原始定理和证据地位见 [来源](SOURCES.md)。

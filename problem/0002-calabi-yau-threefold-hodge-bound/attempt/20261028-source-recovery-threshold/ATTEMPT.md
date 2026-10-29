# 源端恢复阈值与实际分歧重数

- **目标：** 沿“潜在无界序列受到约束”路线，推进 strict projective CY 三维簇的统一 Hodge 和上界；优先处理实际最小可动体积的源端恢复代价。
- **路线：** 审核最小选择子的次线性估计；把正规闭包的源端恢复改写成完整截面环的阈值；从实际源端约化分歧除子提取新的整大可动除子。
- **状态：** 本次自然批次完成，目标仍开放。已得到新的源端完整体积比较、精确恢复端点、实际基点损失与局部 $1+3$ 分解；尚未证明亚临界阈值下界或统一体积上界。新推导待独立数学复核。
- **一句话结论：** 源端恢复可绕开任意选取的 MMP；真正的四次无界候选必须出现原 CY 源端的低分歧阈值和高重数，不能只靠辅助模型的小体积存活。

## 任务与来源

题目为本目录所属的 [problem.md](../../problem.md)。本尝试只修改自己的目录。参考仓库固定于 `ACACIA0047/calabi-yau-threefold@535f63be490220aa2c32d32dcb444323f30d7892`；初始工作仓库为 `ACACIA0047/research-cache@00a653727ca9a942994dd60e4f560813fb56fb67`。开始日期为用户时区的 2026-10-28。

已阅读两个 Hodge 单元的入口、相关历史与当前交接，精读用户指定的三份原始证明及其相关后续。旧交接中的配额暂停属于此前批次；本轮用户明确指定在本仓库新建尝试并继续。

## 已取得的结果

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

已核对所用公开定理的原始范围；[有限置换脚本](script/check_quartic_inertia.py) 完整枚举 $S_4$ 的 $24$ 个元素，验证惯性比较和标量常数。它不替代独立数学复核。

下次优先研究标记点的剩余三次因子分歧与 $\mathfrak D_{\mathrm{rest}}$ 的联系。充分目标是标记重数 $O(V^\gamma)$、$\gamma<1/4$，同时残余交损失 $O(V^\theta)$、$\theta<1$；或直接获得上述某个恢复阈值的亚临界下界。已排除的误用与反例范围见 [历史障碍](work/recovery-barriers.md)。

## 目前不能声称的结论

尚未证明原相对 MMP 的 $\tau\ge aV^{-\gamma}$，也尚未无条件构造体积小于 $CV^\theta$、$\theta<1$ 的源端整大可动除子。上述 $t$ 的控制是另一条充分路线，不能称为对 $\tau$ 的已证控制。

关闭这一个实际四次 general-type 正规闭包分支，不等于穷尽全局所有分支。统一 Hodge 上界、双有理有界性、所有光滑模型的变形有限性分别需要相应的全局论证，不能相互替代。

完整综合与下一步见 [结果](output/result.md)；版本、原始定理和证据地位见 [来源](SOURCES.md)。

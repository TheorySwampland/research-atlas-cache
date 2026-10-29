# 源端恢复：双有理点系统的精确代价

- **目标：** 沿“潜在无界序列受到约束”路线，推进 strict projective CY 三维簇的统一 Hodge 和上界；优先处理实际最小可动体积的源端恢复代价。
- **路线：** 核对删点前后的实际字段；对完整 jet 双有理像作射影点平面收缩，并比较其完整环与原源端环。
- **状态：** 第三批次续算完成。已精确分离已知点条件与残余基点的恢复成本，并控制原第一正规像的逐次环缺口；统一 $V$ 上界及全局目标仍开放。新证明待外部独立数学复核。
- **一句话结论：** 当前双有理点系统的实际点清理补回 $Nm^3$，使极化体积变为 $V-O(V^{3/4})$；原 $|H|$ 的归一化缺口逐次数受该点系统的残余缺口控制。

## 任务与来源

题目为本目录所属的 [problem.md](../../problem.md)。本尝试只修改自己的目录。参考仓库固定于 `ACACIA0047/calabi-yau-threefold@535f63be490220aa2c32d32dcb444323f30d7892`；初始工作仓库为 `ACACIA0047/research-cache@00a653727ca9a942994dd60e4f560813fb56fb67`。开始日期为用户时区的 2026-10-28。

已阅读两个 Hodge 单元的入口、相关历史与当前交接，精读用户指定的三份原始证明及其相关后续。旧交接中的配额暂停属于此前批次；本轮用户明确指定在本仓库新建尝试并继续。

## 第三批次：degree-one 的实际源端恢复

续算日期：2026-10-29（UTC）；承接已提交的 [4ddb6e59a523](https://github.com/ACACIA0047/research-cache/commit/4ddb6e59a523466f18d997c8f6d445ea82c1bfa5)。本批次没有另换任意双有理模型，而是继续使用同一个最小选择子、同一个 retained 点组和完整 $U$。

**先修正历史衔接的范围。** 删除二十点前的 $R_{\rm old}$ 与删除后的 $R_{\rm new}$ 是两个字段。上次结果强迫 $R_{\rm new}=\mathbf C(X)$，也使新的完整 generic canonical map 双有理；它没有排除旧 proper 字段。$5740V^{3/4}$ 的正规闭包预算要求新字段仍为四次，不能在新字段已变全后改贴到旧字段上。完整衔接、实际标记曲线、曲面数值相容性及两层 adjoint jet 障碍见 [degree-one-field-transition.md](work/degree-one-field-transition.md)。其中的无界数值数据明确未被几何实现，不是 CY 反例。

**实际收缩了第一正规像上的全部标记平面。** 设 $B$ 是当前双有理 $U$-第一正规像的超平面极化。完整 next jets 和连通纤维证明它在标记平面附近光滑；随后用逐次加平面的精确序列证明 $B+m\sum T_i$ 半丰富，不额外假定目标 $\mathbf Q$-Gorenstein。得到射影收缩和整 ample Cartier 类 $L$，满足

$$
L^3=B^3+Nm^3=V-\delta_{\rm res},\qquad
0\le\delta_{\rm res}=Q_m^3-B^3<26V^{3/4}.
$$

全部残余基点仍由明确的源端理想族保留。对应的光滑完整体积恢复端点为

$$
\sigma_{\rm before}=\min\{2/m,\sigma_{\rm res}\},\qquad
\sigma_{\rm after}=\sigma_{\rm res}.
$$

清理已知点条件准确补回 $Nm^3$，所以端点改善时，辅助极化体积已经回到 $V-O(V^{3/4})$。这不是旧 quartic MMP 的 $\tau$，也未产生更小的 CY 源端体积。详见 [degree-one-point-unloading.md](work/degree-one-point-unloading.md)。

**完整环给出原系统的新约束。** 令 $R_H$ 为 $H$ 的完整环，$B_H$ 为原 $|H|$ 第一像的正规化环，$S_m=R(Q_m)$ 为完整点环，$B_U$ 为当前第一 $U$-像的正规化环。完整 jets 的乘积给每个 $n\ge1$ 的满射

$$S_{m,n}/B_{U,n}\twoheadrightarrow R_{H,n}/B_{H,n}.$$

因此原第一像的体积缺口也有上界 $0\le V-d_H<26V^{3/4}$。结合 Liu 的 $|4H|$ 自由性定理，得到有限次数的充分条件

$$B_{U,4}=S_{m,4}\quad\Longrightarrow\quad |H|\text{ 自由}.$$

目前没有证明左侧等式；即使得到 $|H|$ 自由，也仍需额外论证才能界定 $V$。同一文稿证明了点环的每次 Hilbert 函数、精确 $4/3$ 恢复尺度，以及所有非负完整 adjunction 的源端 trace 仍为 $pH$。详见 [degree-one-section-rings.md](work/degree-one-section-rings.md)。

[精确算术脚本](script/check_degree_one_recovery.py) 以平移多项式正系数验证全部 $m\ge51$ 的新体积常数，并检查未实现的曲面数值相容数据；[输出](output/degree-one-recovery-check.json) 全部通过。三个新证明已交叉核查，仍待外部独立数学复核。源端残余缺口的消失、$\tau$ 的亚临界下界和新的亚线性整源端类均未得到。

## 第二批次：实际 retained quartic 分支排除

第二批次承接 [5c8e7612ae57](https://github.com/ACACIA0047/research-cache/commit/5c8e7612ae57256b47d1f196c4d3ff921aa6dafe)，沿标记点剩余三次因子推进；该批次日期为用户时区的 2026-10-28，结果已提交于 [4ddb6e59a523](https://github.com/ACACIA0047/research-cache/commit/4ddb6e59a523466f18d997c8f6d445ea82c1bfa5)。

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

第三批次已完成 degree-one 字段衔接、实际点清理及环缺口比较。下一步应控制残余环在第 $4$ 次的差额或其几何来源，同时识别一个真正不同于 $pH$ 的整 big 源端类；仅继续已知点清理或非负 adjunction 不会给出亚线性源端体积。较早点数的旧 proper 字段另需自己的完整预算，不能借用已被排除的新 quartic 分支。原 [有限置换检查](script/check_quartic_inertia.py) 和 [历史障碍](work/recovery-barriers.md) 作为前一批次记录保留。

## 目前不能声称的结论

尚未证明原相对 MMP 的 $\tau\ge aV^{-\gamma}$，也尚未无条件构造体积小于 $CV^\theta$、$\theta<1$ 的源端整大可动除子。这些结论对排除本次具体 quartic 分支已非必需，但全局恢复问题仍在；第一批次的 $t$ 比较仍不能称为对 $\tau$ 的已证控制。

本次实际四次分支排除不等于全局分支穷尽。统一 Hodge 上界、双有理有界性、所有光滑模型的变形有限性均未在本次推出，分别需要相应的全局论证。

完整综合与下一步见 [结果](output/result.md)；版本、原始定理和证据地位见 [来源](SOURCES.md)。

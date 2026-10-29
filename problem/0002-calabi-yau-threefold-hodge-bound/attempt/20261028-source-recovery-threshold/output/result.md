# 源端恢复：新的实际除子、精确阈值与四次基点损失

日期：2026-10-28。状态：本次自然批次已形成完整推导；新结果待独立数学复核。**统一体积上界和原始全局 Hodge 上界仍未解决。**

工作目录为 `problem/0002-calabi-yau-threefold-hodge-bound/`，本次独立尝试为 `20261028-source-recovery-threshold`。参考仓库固定于 `535f63be490220aa2c32d32dcb444323f30d7892`。版本、原始证明和已采用输入的地位见 [SOURCES.md](../SOURCES.md)。

## 一、起点核查后的准确表述

设 $X$ 是光滑、连通、复射影 strict CY 三维簇：$K_X\simeq\mathcal O_X$ 且 $H^1(\mathcal O_X)=H^2(\mathcal O_X)=0$。$\mu_{\mathrm{mov}}$ 在整 big、closed movable cone 的类中取**完整体积**的最小值；不要求每个初始 $|D|$ 自由。取最小类的光滑 nef flop 代表，仍记为 $(X,H)$，才有

$$V=\mu_{\mathrm{mov}}(X)=H^3\in\mathbf Z_{>0},\qquad c=c_2(X)H.$$

$c$ 必须在这个同一 nef 模型计算。对非 nef 的原始 trace，不能直接将其三次交数或 $c_2$ 配对当成上述不变量。

已有证明链的结论为：

| 范围 | 已有结果 |
| --- | --- |
| 无 fibred smooth flop model、实际最小选择子、$V\ge27^4$ | $s(X)\le42$，或 $c+12h^1(X,H\otimes\mathcal I)<48V^{3/4}-36$ |
| 同一残余分支、$s(X)>42$、$V\ge168^4$ | 实际产生小 crepant Cartier ample model，且 $s(X)<36\,243\,581\,184V^{3/4}$ |

这里 $s=h^{1,1}+h^{2,1}$，$\mathcal I$ 是原证明的完整高阶点理想。没有新增 $|H|$ 自由、$\rho=1$、单连通、首像正规或 jet-surjectivity 假设。第二行经过实际小模型、Euler–Chern 比较和全部源端 $H^2$ 的控制，不能由第一行形式推得。

因此安全的序列结论是：若 $s(X_i)\to\infty$，排除已知 Hodge 有界替代后，$V_i\to\infty$ 且 $c_i/V_i\to0$。这不是对任意未排除替代的 $V_i\to\infty$ 序列的无条件陈述。详细假设、常数和证明位置见 [assumption-audit.md](../work/assumption-audit.md)。

## 二、原源端任意整 big 除子足以作为新的候选

本轮补入一个可直接用于源端的统一提取步骤。Birkar 的 *Geometry of polarised varieties*，Corollary 1.4，对 $(X,0)$ 给出仅依维数的整数 $m_{\mathrm{CY}}$：原 CY 上任何整 big 除子 $N$，即使不 nef，完整 $|m_{\mathrm{CY}}N|$ 仍为双有理系统。

去掉它的固定素除子，得到

$$P_N=\operatorname{Mov}|m_{\mathrm{CY}}N|,$$

这是原 $X$ 上真实的整大可动除子，其完整线性系双有理，并且

$$
\boxed{V\le\operatorname{vol}_X(P_N)
\le m_{\mathrm{CY}}^3\operatorname{vol}_X(N).}
$$

因而未来只需构造**原 CY 上完整体积**为亚线性的整 big 除子；movability 可用固定维数常数后处理。若 $\nu_{\mathrm{big}}$ 是所有源端整 big 类完整体积的下确界，则

$$\nu_{\mathrm{big}}\le\mu_{\mathrm{mov}}\le m_{\mathrm{CY}}^3\nu_{\mathrm{big}}.$$

这个陈述不要求下确界达到，也不将辅助吹起上的小 cube 纳入 $\nu_{\mathrm{big}}$。证明及原始发表版来源见 [source-branch-recovery.md](../work/source-branch-recovery.md)。

## 三、从实际正规闭包分歧生产另一源端类

严格保留 `ruled-height-repair.md` 的实际 quartic 构造：$m=\lfloor V^{1/4}\rfloor\ge51$，$N=\lfloor(V-36)/(m(m+1)(m+2))\rfloor-21$，同一个完整 $U$ 和 adjoint $A$，以及其真实字段

$$R\subset F=\mathbf C(X)\subset\mathscr L,\qquad[F:R]=4.$$

在 general-type 正规闭包分支，令 $h=[\mathscr L:F]\le6$、$b=\operatorname{vol}(\mathscr L)/h$，已有实际预算 $b<5740V^{3/4}$。

取正规化 $X$ 于 $\mathscr L$ 后在**原光滑源端**的约化分歧除子 $B_X$。已有完整赋值证明保证 $B_X$ big，并在 $t=\operatorname{lct}(X,B_X)$ 下给

$$\left(\frac t2\right)^3\operatorname{vol}_X(B_X)\le b.$$

应用上一节，得到另一实际源端整大可动除子 $P_B$，满足

$$
\boxed{
V\le\operatorname{vol}_X(P_B)
\le8m_{\mathrm{CY}}^3t^{-3}b
<45920m_{\mathrm{CY}}^3t^{-3}V^{3/4}.}
$$

该比较不依赖某条相对 MMP；也不声称 $t$ 已控制原来的 $\tau$。统一 birational multiple 与 $t$ 无关，没有把变动边界系数带来的未知常数藏进估计。

若另行证明 $t\ge aV^{-\gamma}$，$a>0$ 统一、$\gamma<1/12$，就实际得到

$$\operatorname{vol}_X(P_B)<CV^{3/4+3\gamma},\qquad3/4+3\gamma<1,$$

从而关闭这一分支。**该下界本身尚未证明。**

反向，目前已经证明每个假想无界实际 quartic 序列必须满足

$$t<2m_{\mathrm{CY}}5740^{1/3}V^{-1/12}.$$

由计算阈值的赋值及普通重数不等式，可在其中心一般点找到

$$\operatorname{mult}_xB_X>
\frac{V^{1/12}}{2m_{\mathrm{CY}}5740^{1/3}}.$$

已有有限光滑四次映射定理给该区域上的阈值至少 $1/16$，故 $V$ 足够大时，这个坏中心全部落在原实际映射的 full finite smooth locus 之外。这是原源端实际约化除子的奇性，不是任意选择的吹起参数。

## 四、最小性进一步迫使线性的实际基点交损失

这一部分将上述新整除子和原来的 quartic 几何直接结合，得到比抽象阈值更具体的账目。令 $M$ 是原 adjoint 系统完整解消后的生成移动除子，$\widetilde B_X$ 是分歧的严格变换。

四次惯性在四张 sheet 上只有五种 cycle type。逐项计算得到

$$g_*\widetilde B_X\le8\Delta,\qquad
d_B:=M^2\widetilde B_X<130V^{3/4}.$$

另一方面，实际最小性对 $P_B$ 给 $H^2P_B\ge V$，而 $m_{\mathrm{CY}}B_X-P_B$ 有效，故

$$H^2B_X\ge V/m_{\mathrm{CY}}.$$

把标记点吹起与其他基点解消分开，记 $a_i$ 为原 adjoint 在标记点 $q_i$ 的实际最小阶，$m-2\le a_i\le m$。完整交数分解为

$$
\boxed{
H^2B_X=d_B+
\sum_i a_i^2\operatorname{mult}_{q_i}(B_X)
+\mathfrak D_{\mathrm{rest}},\qquad
\mathfrak D_{\mathrm{rest}}\ge0.}
$$

残余项由有效例外除子、严格分歧变换与两个 nef 除子的交构成；它保留全部其他基点曲线、无限近点及进一步例外条件。因此

$$
\boxed{
\sum_i a_i^2\operatorname{mult}_{q_i}(B_X)
+\mathfrak D_{\mathrm{rest}}
\ge\frac V{m_{\mathrm{CY}}}-130V^{3/4}.}
$$

由 $N<m$ 和 $a_i\le m$，得到两个明确的必要替代：

- 若 $\mathfrak D_{\mathrm{rest}}=o(V)$，则某个标记点满足 $\operatorname{mult}_{q_i}(B_X)\ge(1/m_{\mathrm{CY}}-o(1))V^{1/4}$。
- 若所有标记点重数都是 $o(V^{1/4})$，则 $\mathfrak D_{\mathrm{rest}}\ge(1/m_{\mathrm{CY}}-o(1))V$。

于是另一个足够关闭本分支的目标是同时证明

$$\max_i\operatorname{mult}_{q_i}B_X\le CV^\gamma,
\quad\gamma<1/4,
\qquad
\mathfrak D_{\mathrm{rest}}\le C'V^\theta,
\quad\theta<1.$$

这比全局重数的 $1/12$ 要求宽，但必须另外控制真实残余交损失。这两个上界都未获得。标记点虽 very general，$B_X$ 却随所选点及其系统而变，不能因此假定这些点不在 $B_X$ 上。完整推导见 [branch-base-defect.md](../work/branch-base-defect.md)。

还有一个实际局部进展：原点数 reserve 足够使 $\pi^*H-(m+5)\sum E_i$ nef-big，故完整 $U$ 同时满射到 $m,m+1,m+2$ 阶 jets。由此每个标记点例外赋值在 $F/R$ 中都有 $e=f=1$，完成后的四次代数分裂为 $1+3$。潜在坏分歧必须涉及另外的三次因子；一张好的 sheet 尚不足以满足整个 finite-smooth cover 定理的假设。

## 五、源端完整环的精确恢复端点

对原 norm 构造的 $D_X$，先把它经 smooth flop 化为 nef-big $L$。共同光滑图上设

$$A=r^*D_W,\quad P=p^*L,\quad C=P-A\ge0,\quad E=K_T,$$

并定义

$$\sigma_{\mathrm{sm}}=\min_{c_Q>0}\frac{a_{X_+}(Q)}{c_Q}.$$

分子是普通 discrepancy，即 log discrepancy 减一。证明给出：

1. 此参数与进一步光滑解消无关。
2. $0<t\le\sigma_{\mathrm{sm}}$ 恰是 $K_T+tA$ 恢复源端完整截面环及 $t^3\operatorname{vol}(L)$ 的区间。
3. 跨过端点时，另有初等截面子空间构造证明损失正比例的渐近截面，故体积确实严格减小。
4. 真正的 normal-closure cover 比较仍给 $\operatorname{vol}_X(D_X)\le(\sigma_{\mathrm{sm}}^{-1}+hm_3)^3b$。
5. 已构造的 point-plane cleanup 增加 nef 转移除子、减小 $C$，因此弱增 $\sigma_{\mathrm{sm}}$；有限基点未被重新解消成一次系统移动部。

必须区别另一参数 $\sigma_{\mathrm q}$：将分子换成 $r^*K_W$ 后，它是固定 quotient adjoint 的精确端点，且任意旧 MMP 都有 $\tau\le\sigma_{\mathrm q}$。$W$ 可能非 canonical，故不能无条件把 $\sigma_{\mathrm q}$ 与 $\sigma_{\mathrm{sm}}$ 排序，也不能把前述 cleanup 单调性移植过去。完整证明见 [intrinsic-recovery-threshold.md](../work/intrinsic-recovery-threshold.md)。

## 六、验证、范围和明确交接

已核对 Birkar Corollary 1.4 的非 nef 原始范围、Mustaţă 的普通重数不等式，以及用于 nef chamber 与分次系列的原始结果。有限惯性账目用 [脚本](../script/check_quartic_inertia.py) 枚举了全部 $24$ 个四次置换，准确输出见 [inertia-check.json](inertia-check.json)。这些检查不等同于独立认证全部历史研究证明。

本次没有产生不满足实际分支的所谓反例。三份指定原文中的 cube-one 模型、精确 pencil trace 和固定源双覆盖分别保留其准确适用范围，详见 [历史障碍记录](../work/recovery-barriers.md)。也未循环使用 $V^{3/4}$ 估计：所有源端比较都应用于实际完整体积，原 cover 预算只使用一次。

下一步应集中研究**标记点上剩余三次因子的分歧**，以及它与 $\mathfrak D_{\mathrm{rest}}$ 的联系。任何声称消除了源端恢复代价的论证，都应给出这两项的实际控制，或证明某个上述精确阈值有亚临界下界。只给目标分歧 degree、辅助模型 cube 或固定 canonical index 仍不够。

目前获得的是实际四次分支的更强必要条件和两条明确的充分闭合目标。没有证明每个全局 Hodge 无界候选都必须进入这个分支，亦没有推出全局双有理有界性或所有光滑模型的变形有限性。

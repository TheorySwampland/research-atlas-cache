# SU(3) 高能逃逸框架与完整子块估计

**后续判决（续于 cache b8fd922）。** [完整三占据旋转井](occupied-rotating-well.md) 已构造任意指定阶的真实物理紧准模，支撑在 \(\rho/E\approx2/9\)。当本页吸收在该井上为零——特别是接口 \(R(E)=AE\)、\(A>2/9\)——下述 (F.4) 的全扇区固定多项式上界不成立。本页的子块/current 推导保留；以 (F.4) 为必要关口的所选充分路线停止。无点谱本身并未因此被否定，原 #69 仍未解决。

**实际补列的进一步结算（续于 cache aa6482b）。** [原有限高度补列](nonperturbative-kernel-audit.md) 保持主仓源、半径、高度及 admitted 列，证明其完整补响应范数趋于一；另选一个固定幂的高度不能恢复全空间小响应目标。下一路线必须允许超多项式长驻留，并判定实际泄漏是否精确为零。[完整共线屏障](rotating-well-crossing-barrier.md) 与 [正规四量子交叉](rotating-well-escape-crest.md) 分别给出同一实际齐次场的指数上界和首个可计算的正规逃逸交叉，均未声称已完成 (F.1)。

**目标：** 证明某个统一的 \(E_*<\infty\) 满足
\[
\sigma_{\rm p}(H_3)\cap(E_*,\infty)=\varnothing.
\tag{F.1}
\]
量词覆盖全部物理扇区和全部激发二聚体阈值，包括恰好落在更高阈值上的嵌入态；(F.1) 足以否定 #69。原 \((9,9,9,0),C+,\mathrm{even}\) 扇区及其固定无阈值窗口继续作为实际匹配的诊断对象，不以这个窗口代替 (F.1)。

**本轮实质增量：** 在完整 SU(2) 子算子上证明一个力项与 dilation 交换子的正下界，并用它关闭五阶端部模型中修正 current 的全部混合项。结果保留连续子空间、所有简并与跨能级相干项，不用内部能隙或有限窗时间平均。随后检查其实际运输：有限正点窗的源常数可以多项式化；完整实际场与 \(111\leftrightarrow21\) 重叠区仍有未付项。后者给出一个明确的尺度障碍，迫使框架改为共同物理 current 的联合拼接。

**状态：** (F.1) 未证明；没有新本征态或新无点谱能窗。下文区分已证明的子块／模型引理、继承的实际构造和未完成的父算子估计。全部计算为解析计算。

主仓输入固定于 [batch 108 提交](https://github.com/TheorySwampland/bfss-matrix-model/tree/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states)。本记录续于 cache 提交 `d8b77c49fd528647a881739715abb027399cc127`。此前的局部 occupation/jet 检查停止扩展；它没有缩小实际共同核。

## 框架

选择的充分路线是：**完整端部的统一逃逸估计，接实际增长核心的多项式吸收逆界，再在同一界面作有向拼接。** 目标是控制原算子的完整 resolvent；不先扣除尚未知的父点投影。

Christiansen–Datchev 的 [圆柱端定理](https://arxiv.org/pdf/1705.08969)，§3.1、(3.3)–(3.4)，提供一个有用模板：端部有适当排斥时，核心吸收后允许某个固定多项式损失，不必要求非陷获的 \(h^{-1}\)。其证明还要使用出射传播和重叠区的回返小量。该文的紧横截面、标量分离及端部几何假设没有在 BFSS 中自动成立，本文不直接应用其定理。

准确的三关如下。

| 关口 | 必须证明的实际命题 | 本轮位置 |
| --- | --- | --- |
| 完整端部 | 统一控制完整激发子谱及阈值块；\(111\) 与子连续谱的重叠通过同一物理场处理 | 证明了完整子块和局部模型 bulk；实际联合 current 尚未完成 |
| 增长核心 | 对原物理算子加外部吸收，得到全扇区共同的固定多项式逆界 | 后续已否决，准确吸收条件见页首及三占据旋转井 (W.42)–(W.44) |
| 出射拼接 | 同一界面、同一场的核心与端部响应满足有向回返估计，并构造完整实轴控制 | 未证明；范数上界与散射完备性都不能替代这一关 |

### 同一个界面

精确核心尺度为
\[
X=E^{1/4}x,\qquad h=E^{-3/4},\qquad
\mathcal D_E^*H_3\mathcal D_E=E P_h,
\quad P_h=-\frac{h^2}{2}\Delta_x+V_4(x)+hV_F(x).
\tag{F.2}
\]
选择物理接口 \(R(E)\) 为满足实际真空端构造的多项式尺度，至少须包含既有 \(R\gtrsim E\) 的起点。于是缩放核心半径
\[
R_h=E^{-1/4}R(E)\gtrsim h^{-1}.
\tag{F.3}
\]
这是真实增长核心，包含 \(E^{1/4}\ll|X|\ll R(E)\) 的 occupied regular 区和 occupied binary 区。后者需要带颜色的 child 与占据快模共同满足 Gauss 约束；不能只保留孤立的 SU(2) singlet 子空间。来源为主仓 [高能辐射尺度](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/high-energy-radiation-scale.md)、[occupied fast fiber](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/occupied-fast-fiber.md)。

若改用固定 \(|x|=O(1)\) 的核心，就必须先证明覆盖中间 occupied 区的完整桥接定理。不能把固定核心估计与仅在 (F.3) 外有效的真空端定理直接相接。本轮采用增长核心布局。

取物理对称不变的吸收乘子 \(0\le W_h\le1\)，在增长核心内为零，在更外部为一。需要的是
\[
\boxed{\|(P_h-iW_h-1)^{-1}\|\le C h^{-N}}
\quad\text{对某个固定 }N\text{ 及所有充分小 }h,
\tag{F.4}
\]
并保留完整物理空间。只有一个固定普通类型的 (F.4) 不足以完成全标签结论。

完整拼接若进一步给出保持物理空间的有界严格正空间乘子 \(0<w_h\le1\) 和
\[
\sup_{0<|\varepsilon|\le1}
\|w_h(P_h-1-i\varepsilon)^{-1}w_h\|
\le C h^{-M},
\tag{F.5}
\]
则直接排除 \(P_h\) 在 1 的本征值：若 \(P_hu=u\)、\(\|u\|=1\)，正虚部谱测度中的点原子给出至少
\(\varepsilon^{-1}\|w_hu\|^2\) 的算子范数，且 \(w_hu\ne0\)。这里 (F.5) 是待证目标，不是从 Qi 完备性取得的输入。证明应先在复能量上完成真实估计，再处理边界值；本轮的 current 引理没有使用 resolvent 虚部。

### 核心关口的否决检查

主仓的实际紧核心准模满足 \(\|(P_h-1)u_h\|=O(h^{4/3})\)，支持位于一个固定缩放紧集。因此当 \(W_hu_h=0\) 时，(F.4) 的左边至少为 \(c h^{-4/3}\)。这排除 \(h^{-1}\) 等更强目标，仍容许某个固定 \(h^{-N}\)。见 [实际核心 resolvent 下界](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/high-energy-core-resolvent-floor.md)。

若以后构造出完整物理算子的归一化准模，满足 \(\|(P_h-1)u_h\|+\|W_hu_h\|=O(h^L)\) 对每个 \(L\) 都成立，则 (F.4) 被否决，必须换框架。例如支持在 \(W_h=0\) 区的全阶紧准模满足这一条件；每个 \(h\) 下仅仅紧支撑还不够。此次复查的旋转膜来源尚未给出这种结果：[hep-th/0007198v2](https://arxiv.org/pdf/hep-th/0007198) §IV 末尾明确限定线性扰动分析，并保留高阶问题；[hep-th/0004113v2](https://arxiv.org/pdf/hep-th/0004113) 量化旋转 ansatz，并将能级联系到散射共振，没有完整 BFSS 算子残差估计。主仓 [完整旋转轨道约化](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/rotating-orbit-stability.md) 的真实零频 Jordan 块也不能当成非退化椭圆轨道。

上述旧检查当时未否决 (F.4)。后续 [三占据旋转井](occupied-rotating-well.md) 支付了这里要求的完整算子残差，并已在页首准确布局下否决它。其反证对任意指定固定阶分别构造序列已经足够，不要求同一条收敛的无限展开。(F.4) 不是无点谱的必要条件；某个轨道双曲、某个 ansatz 稳定或这里的任意精度准模都不能单独判定原正点谱。

## 完整子块的补方

在全部 \(27\) 个 child 笛卡尔坐标 \(Y\) 上写
\[
H_2=T+U+V_F,\qquad T=-\frac12\Delta_Y,\qquad
D_2=\frac12(Y\cdot p_Y+p_Y\cdot Y).
\tag{F.6}
\]
始终保留完整 child Clifford 空间及中心 Clifford 因子。以下恒等式先在 \(C_c^\infty\) 上作为形式成立，没有声称仅凭 \(D(H_2)\) 即可使用所有高阶词。

令十六个超荷为 \(Q_\alpha=K_\alpha+\mathcal P_\alpha\)，其中 \(K\) 是动量部分，\(\mathcal P\) 是二次坐标部分。继承的精确归一化为
\[
\frac1{16}\sum_\alpha K_\alpha^2=T,\qquad
\frac1{16}\sum_\alpha\mathcal P_\alpha^2=U,\qquad
\frac1{16}\sum_\alpha\{K_\alpha,\mathcal P_\alpha\}=V_F.
\tag{F.7}
\]
来源为主仓 [SU(2) 手稿](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/input/openai/positive-eigenvalues/positive-eigenvalues-relative-su2-bfss.tex) 的 `lem:form` 及其证明。该证明明确在取 gauge invariants 之前成立；混合的一阶导数项因 \(\operatorname{tr}((\gamma^i)^T\gamma^{jk})=0\) 消失。

定义正形式和 dilation 形式
\[
\mathscr S:=\frac1{16}\sum_\alpha(K_\alpha-2\mathcal P_\alpha)^2
=T+4U-2V_F\ge0,
\qquad
\mathfrak C:=i[H_2,D_2]=2T-4U-V_F.
\tag{F.8}
\]
直接相加得到两个关键恒等式：
\[
\boxed{9U=H_2-\mathfrak C+\mathscr S},\qquad
\boxed{2H_2+\mathscr S=3T+6U}.
\tag{F.9}
\]

实际五阶力乘子是
\[
F=\nabla U,\qquad
\mathcal M=\frac14\bigl(|F|^2+V_F(F)\bigr).
\tag{F.10}
\]
主仓 [完整 force–Yukawa 界](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-force-yukawa-bound.md) 给出
\[
|F|^2\ge8U^{3/2},\qquad
\|V_F(Z)\|\le\kappa_Y|Z|,\qquad
\kappa_Y=16\sqrt{2/3}.
\tag{F.11}
\]
这里 \(V_F(F)=F\cdot\nabla V_F\)，未选取一个有利的费米子分支。

**完整子块引理。** 在上述光滑核上，
\[
\boxed{
\mathcal M+\frac19\mathfrak C
\ \ge\
\frac{|F|^2}{16}+\frac{H_2}{18}
+\frac{T}{12}+\frac U6-\frac{592}{27}.
}
\tag{F.12}
\]

**证明。** 点态 Young 不等式和 (F.11) 给出
\[
\begin{aligned}
\mathcal M
&\ge\frac{|F|^2}{8}-\frac{\kappa_Y^2}{8}\\
&\ge\frac{|F|^2}{16}+\frac12U^{3/2}-\frac{64}{3}\\
&\ge\frac{|F|^2}{16}+U-\frac{592}{27}.
\end{aligned}
\tag{F.13}
\]
最后一步用 \(\frac12u^{3/2}-u\ge-16/27\)。由 (F.9)，
\[
U+\frac{\mathfrak C}{9}
=\frac{H_2+\mathscr S}{9}
=\frac{H_2}{18}+\frac{T}{12}+\frac U6+\frac{\mathscr S}{12}.
\tag{F.14}
\]
丢弃最后的正平方即可。证毕。

这不是单个 \(P_e\mathcal MP_e\) 的下界，也不是跨能级振荡的时间平均。所有算子留在同一个完整子空间中；没有删除 \(P_e\mathcal MP_{e'}\)、\(e\ne e'\) 的相干项。因而没有最小能隙分母。主仓已有的 [正子能级力符号](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-positive-child-force-sign.md) 与有限窗平均并不包含 (F.12) 的完整 current 结论。

还可先限制到任意 child color isotypic，再与快模颜色载体张量并取共同 singlet，常数不变。理由是十六项总平方 (F.7) 在未约束空间成立，且 (F.8)–(F.12) 与颜色作用对易。这里没有声称每个单独 \(Q_\alpha^2\) 在带电空间等于 \(H_2\)，也没有证明 occupied-fast 正常形的五阶系数仍然是 (F.10)。

## 修正端部 current

先研究明确指定的完整子块模型
\[
H_{\rm nf}=T_C+H_2+a(C)\mathcal M,
\quad T_C=-\frac12\Delta_C,
\quad r=|C|,
\quad a(C)=\bigl(\sqrt{3/2}\,r\bigr)^{-5},
\tag{F.15}
\]
其中 \(C\in\mathbb R^9\)。该模型的系数来自实际 [五阶正常形](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-fifth-order-normal-form.md) (15)；那一来源是有限 source graph 的定理，不能据此把 (F.15) 直接等同于完整物理 Feshbach 算子。

取
\[
D_C=\frac12(C\cdot p_C+p_C\cdot C),\qquad
\mathcal A=D_C+\frac59 aD_2.
\tag{F.16}
\]
对 \(f\in C_c^\infty(\{r>R,\ |Y|<\delta r\})\)，\(0<\delta\le1\)，所有配对均无界面边界项。直接计算
\[
\boxed{
i[H_{\rm nf},\mathcal A]
=2T_C+5a\left(\mathcal M+\frac19\mathfrak C\right)
+\frac59 i[T_C,a]D_2
+\frac59 a^2 i[\mathcal M,D_2].
}
\tag{F.17}
\]

### 力项的余量

写 \(\mathcal M_b=|F|^2/4\)、\(\mathcal M_f=V_F(F)/4\)。齐次性给出精确式
\[
i[\mathcal M,D_2]=-6\mathcal M_b-3\mathcal M_f.
\tag{F.18}
\]
由 \(|\mathcal M_f|\le\mathcal M_b+\kappa_Y^2/16\)，
\[
\frac59a^2i[\mathcal M,D_2]
\ge-5a^2\mathcal M_b-\frac{160}{9}a^2.
\tag{F.19}
\]
令 \(a_R=\sup_{r\ge R}a(r)\)。当 \(a_R\le1/8\) 时，(F.12) 留出的 \(5a|F|^2/16\) 吸收 (F.19) 的第一项后，仍留下 \(5a|F|^2/32\)。

### 混合项的余量

首槽反线性的约定下，混合项的精确形式是
\[
\langle f,i[T_C,a]D_2f\rangle
=\operatorname{Re}\langle p_Cf,(\nabla_Ca)D_2f\rangle.
\tag{F.20}
\]
由于 \(|\nabla a|=5a/r\) 且
\[
|D_2f|^2\le2|Y|^2|\nabla_Yf|^2+\frac{27^2}{2}|f|^2,
\]
锥内有
\[
\|\nabla a\,D_2f\|^2
\le100\delta^2a_R\langle f,aTf\rangle
+\frac{25\cdot27^2}{2}a_RR^{-2}\langle f,af\rangle.
\tag{F.21}
\]
Young 不等式把 (F.20) 的绝对值乘以 \(5/9\) 后控制于
\[
T_C[f]+C\delta^2a_R\langle f,aTf\rangle
+Ca_RR^{-2}\langle f,af\rangle.
\tag{F.22}
\]
先固定充分大的 \(R_0\)，第二项由 (F.12) 的 \(5aT/12\) 吸收。常数可对全部 \(\delta\le1\) 一致。

**完整子块 bulk 引理。** 存在固定 \(c,C>0\) 和 \(R_0\)，对以上全部 \(f\)、\(R\ge R_0\)，
\[
\boxed{
\langle f,i[H_{\rm nf},\mathcal A]f\rangle
\ge c\,\mathcal B[f]-C\langle f,af\rangle,
}
\tag{F.23}
\]
其中
\[
\mathcal B[f]:=T_C[f]
+\langle f,a(H_2+T+U+|F|^2)f\rangle.
\tag{F.24}
\]
所有组成项非负。这一估计对 child 能量、简并及颜色标签不取上界；它特别保留未加权的中心动能，后面的运输需要这项余量。

## 带源的能量控制

令 \(s=(H_{\rm nf}-E)f\)，\(E\in\mathbb R\)。加权能量恒等式为
\[
\operatorname{Re}\langle af,s\rangle
=\frac12\int a|\nabla_Cf|^2
+\langle f,aH_2f\rangle+\langle f,a^2\mathcal Mf\rangle
-E\langle f,af\rangle-\frac14\langle f,(\Delta_Ca)f\rangle.
\tag{F.25}
\]
在九维中心空间，\(\Delta_Ca=-10a/r^2\)。另外
\(\mathcal M\le2\mathcal M_b+\kappa_Y^2/16\)，故
\[
E\langle f,af\rangle
\le C\mathcal B[f]+C\langle f,af\rangle
+|\operatorname{Re}\langle af,s\rangle|.
\tag{F.26}
\]
再使用精确的 \(\langle i[H_{\rm nf},\mathcal A]\rangle_f
=2\operatorname{Im}\langle\mathcal Af,s\rangle\)，得到
\[
\boxed{
c(E-C)\langle f,af\rangle
\le2|\operatorname{Im}\langle\mathcal Af,s\rangle|
+C|\operatorname{Re}\langle af,s\rangle|.
}
\tag{F.27}
\]
这正是需要用于同一个实际核心候选的带源估计。它没有把实际源设成零，没有把闭渠道尾排除，也没有根据任意测试源能辐射来推断实际核单射。

### 同一核心的源账本

记 \(\Psi_E(c)\) 为原实际匹配数据 \(c\) 重建的同一物理场，\(s_0=(H_3-E)\Psi_E(c)\)。令 \(\mathcal J\) 为实际归一化 fast graph 加正常形变换；在构造已支付的完整测试图域上定义
\[
\mathcal E:=H_3\mathcal J-\mathcal JH_{\rm nf}.
\]
对 \(g=\mathcal J^*\Psi_E(c)\)、\(f=\chi g\)，弱形式的精确源是
\[
\boxed{
(H_{\rm nf}-E)f
=\chi\mathcal J^*s_0
-\chi\mathcal E^*\Psi_E(c)
+[H_{\rm nf},\chi]g.
}
\tag{F.28}
\]
其证明只是在测试函数上取 intertwining 恒等式的伴随，不预设 \(\mathcal E^*\Psi\in L^2\)。若要在 (F.27) 中使用，必须另证这些源的实际配对与截断极限存在。\(\mathcal E^*\Psi\) 包含完整补空间作用；将它换成仅在准备态上的对角期望会漏掉真实回返。

即使 \(c\) 满足全部匹配、因而 \(s_0=0\)，(F.28) 的后两项仍存在。若 \(c\) 只满足保守匹配，则原核心残差也必须保留。所有外部界面、能量滤波和子窗扩张都只允许改变同一物理场的表示。

## 实际运输的范围

### 有限点窗的源常数不是新缺口

比最早的固定 Schwartz 源声明更强的输入已经存在：[positive physical response graph](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-positive-physical-response-graph.md) (6)–(7)、(11)–(13) 使用普通中心导数，给出
\[
\|\widetilde{\mathcal E}_{6,R}g\|
\le CR^{-6}\mathfrak p_N(g),\qquad
\mathfrak p_N(g)=\sum_{|\mu|,|\nu|\le N}
\|\langle Y\rangle^N p_C^\mu\partial_Y^\nu g\|.
\tag{F.29}
\]
这里没有 \(R^{|\mu|}\) 的中心缩放损失。其实际 bounded graph 保留完整 child 输出与精确正 Gram。

物理 SU(2) gauge-singlet 正点窗 \(P^{\rm p,+}_{[0,\Lambda]}\) 的固定词预算已由 [全标签 point-band budget](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su2-point-band-energy-budget.md) 及 weighted elliptic 递推支付；此处不包括零模，也不把该预算扩展到带色 child。准确地取 \(g=T_RP^{\rm p,+}_{[0,\Lambda]}N_Rv\)，其中 \(T_R\) 是实际 proper child cutoff，\(N_R\) 是其有限正 Gram 的逆平方根，故 \(\|g\|=\|v\|\)。固定一个有加厚 collar 的中心环域 \(\mathcal A\subset\{c_0<|C|<c_1\}\)，要求 \(v\in C_c^\infty(R\mathcal A;\operatorname{Ran}P^{\rm p,+}_{[0,\Lambda]})\) 且 \(\operatorname{supp}_C g\subset R\mathcal A\)；literal 环域 cutoff 源保留。再要求 \(\Lambda\lesssim E\)，且 \(v\) 的整组固定中心导数满足
\(\|v\|_{H_C^{J+1}}\le C(1+E)^{(J+1)/2}\|v\|\)，阶数先取足以包含所有源词及一次 current。则 (F.29) 可写成
\[
\|\mathcal E g\|\le\epsilon_R\|g\|,
\qquad\epsilon_R=C(1+E)^B R^{-6},
\tag{F.30}
\]
加上可预付到更高阶的 literal cutoff 尾。这是继承预算的适用性核查，不能另算一个实际核心排除结果。

还应避免一个过粗的 current 估计：用 \(\|\mathcal Ag\|\sim R\sqrt E\|g\|\) 后直接与 \(Ea\) 比较会损失一个 \(R\)。保留 (F.23) 的未加权 \(T_C\) 即可修复。令 \(\mathcal J\) 在完整系数锥上精确等距，测试为 \(\mathcal J\mathcal Ag\)，不把 \(D_2g\) 再压回点窗。物理弱 current 与模型 current 的差仅为
\[
2\operatorname{Im}\langle\mathcal J\mathcal Ag,\mathcal E g\rangle.
\]
若 \(\|D_2g\|\le C(1+E)^{B_D}\|g\|\)，(F.30) 和 Young 给出，对任意固定 \(\eta>0\)，
\[
\begin{aligned}
\big|2\operatorname{Im}\langle\mathcal J\mathcal Ag,\mathcal E g\rangle\big|
\le{}&\eta T_C[g]\\
&+C_\eta\left[(1+E)^{2B}R^{-10}
+(1+E)^BR^{-6}
+(1+E)^{B+B_D}R^{-11}\right]\|g\|^2.
\end{aligned}
\tag{F.31}
\]
选择一个固定多项式 \(R(E)\) 可使后三项小于任意指定的 \(a\|g\|^2\) 倍数。因此不能把“大 current 吃掉一阶”本身列作不可修复障碍。

但实际 \(\mathcal J^*\Psi_E(c)\) 尚未被证明属于这个准备输入类。全扇区中的 child 连续部分没有正点窗的所有位置矩预算，且点窗方程含真实的同阶耦合
\[
a\,P^{\rm p,+}_{[0,\Lambda]}\mathcal M
Q_{\rm ac}\mathcal J^*\Psi_E(c).
\tag{F.32}
\]
(F.32) 是五阶主项，不是六阶误差。若消元，需要实际连续谱回返或 \(111\) 重叠区的控制；若保留，需要对完整系数场的相对 graph/current 定理。不能通过增大 \(R\) 或对准备点态再求一次预算消除它。

### 原诊断扇区也须支付完整回返

对 \(\lambda_3>4\) 的实际允许子空间，连续子谱缺口有所简化：该完整允许和具有紧 resolvent。即便如此，已有 smooth Schur 也不能直接把 (F.29) 变为新 current 的实际估计。

在 [growing energy smooth elimination](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/growing-energy-smooth-elimination.md) 的记号下，\(P=\phi(K_0)\)、\(E_z=(1-P^2)/(K_0-z)\)，精确相互作用是
\[
V_{{\rm eff},z}
=PW_zP-PW_zE_z(I+W_zE_z)^{-1}W_zP.
\tag{F.32a}
\]
该文 (20)、(21a) 支付第二项的五权增益，且明确不使用 unfiltered \(W_z\) 输出的更高正则性。恢复出的 raw 系数仍含 \((I+E_zW_z)^{-1}\)，其已有控制是原一阶加权图。因此有两个具体问题：

1. filtered 系数的全部普通中心导数预算，不自动成为 raw 系数的同一预算；
2. (F.32a) 的完整回返目前只有与目标第五阶相同的权阶控制，不能登记成六阶小量，亦不能和另一 normal-form frame 中的 \(a\mathcal M\) 直接相加。

这里不声称该回返真的含非零第五阶系数；现有上界尚未证明它更小。下一步需要在新归一化 fast graph／正常形的同一个 frame 中重新识别这一整项及其 current。选择完整 \(\Pi_\Lambda\) 并压缩 \(D_\Lambda=\Pi_\Lambda D_2\Pi_\Lambda\) 本身不破坏 (F.12) 的二次形式下界，因为 \(\Pi_\Lambda\) 与 \(H_2\) 对易；但这个代数事实不支付物理 (F.32a)。不能因为原扇区没有 \(111\) 就跳过回返关口。

### 重叠区迫使联合 current

取 binary/regular 分区 \(\theta=\chi(\langle Y\rangle/(\delta r))\)，其过渡支持在 \(\langle Y\rangle\asymp\delta r\)。对 (F.15)，全部势与 \(\theta\) 对易，因此 literal 源为
\[
[H_{\rm nf},\theta]g
=-\nabla_Y\theta\cdot\nabla_Yg
-\nabla_C\theta\cdot\nabla_Cg
-\frac12(\Delta_Y+\Delta_C)\theta\,g.
\tag{F.33}
\]
在 \(r\asymp R\) 上，一阶系数是 \(O_\delta(R^{-1})\)，二阶系数是 \(O_\delta(R^{-2})\)。逐块取范数后，child 导数项的平方预算为 \(R^{-2}\|\nabla_Yg\|^2\)，相对 (F.24) 的 \(R^{-5}\|\nabla_Yg\|^2\) 损失 \(R^3\)。平方分区的 IMS 项为 \(O_\delta(R^{-2})\|g\|^2\)；与阈值附近的 \(E R^{-5}\|g\|^2\) 比较，则损失 \(R^3/E\)。

这不是说实际源一定达到这些上界；它表明孤立 binary 引理不提供这种小扰动吸收。把 \(R(E)\) 推得更远不能修好这个步骤。中心动能、regular 正性或精确抵消仍可能支付它们，但必须在同一个场上证明。

主仓 [coupled escape current](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-coupled-escape.md) (9)–(12) 已经在共同十八维 scalar 表示中使用
\(\sum_j\theta_j[S_0,\theta_j]=0\)，并在 (22)–(25) 支付完整 Hamiltonian product remainder 与内层补空间。它要求各提取在 neck 上使用同一个 total Cartan current。新的 binary 主部 \(D_C+(5/9)aD_2\) 与 neck 上的 \(D_C+D_b\) 差一个 \(O(R)\) 的一阶主部，不能直接套入那条取消式。

同样，[regular occupation chart gluing](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/regular-occupation-chart-gluing.md) 支付 regular normal bundle 内的图与全 occupation 带，尚未给出当前新 current 的跨 cluster 有向回返界。child 连续谱描述的是 \(111\) 重叠内容，不能另当一组独立原子渠道重复相加。

据此调整第一关：构造一个共同的物理 escape generator，在深 binary 区取 (F.16)，在 regular neck 接上共同 Cartan current；先在实际提取中联合求和，再估计剩余项。一个可检验候选是平滑凸的 Graf 型二次半径：在共同 \((C,b)\) 坐标中平滑拼接 \(|C|^2/2\) 与 \(c(|C|^2+|b|^2)/2\)，\(0<c<1\)，将小力修正限制在已匹配的 binary 部分。凸性只支付 principal kinetic matrix；量子项 \(-\Delta^2\Phi/4\)、完整 child 势、normal bundle 与 source 都还要逐项核查。

## 共同半径的具体候选

下面把这个调整落实到共同十八维 Cartan 主部；它仍未建立实际父算子的正 current。

取偶的非负 \(\eta_\varepsilon\in C_c^\infty(-\varepsilon,\varepsilon)\)，积分为一，令
\[
\varphi_\varepsilon(t)=\int|t-s|\eta_\varepsilon(s)\,ds,
\qquad
M_\varepsilon(x,y)=\frac12\left[x+y+(x+y)
\varphi_\varepsilon\!\left(\frac{x-y}{x+y}\right)\right].
\tag{F.34}
\]
\(M_\varepsilon\) 是凸、一次齐次且对两个变量分别单调的 smooth max；当 \(|x-y|\ge\varepsilon(x+y)\) 时精确等于 \(\max(x,y)\)。凸性来自凸函数的 perspective，单调性还使用
\(\varphi-t\varphi'\ge0\) 与 \(|\varphi'|\le1\)。特别有 \(M_x+M_y\ge1\)。

设 \(C_a\) 为三个 mass-normalized binary Jacobi center，\(\rho^2=|C_a|^2+|b_a|^2\) 与 \(a\) 无关，且
\(\sum_{a=1}^3|C_a|^2=3\rho^2/2\)。记
\[
q_a=\frac12|C_a|^2,\qquad q_t=\frac c2\rho^2,
\qquad
\Phi=q_t+\sum_{a=1}^3\bigl(M_\varepsilon(q_a,q_t)-q_t\bigr).
\tag{F.35}
\]
取 \(3/4<c<1\)，并选充分小的 \(\varepsilon>0\)，使
\[
c\frac{1-\varepsilon}{1+\varepsilon}>\frac34,
\qquad \varepsilon<\frac{1-c}{1+c}.
\tag{F.36}
\]
第一条件保证任一点至多一个修正非零：两项同时非零会使对应两项 \(q_a\) 之和大于 \(3\rho^2/4=\sum_aq_a\)。第二条件保证每个 deep binary face 上有真正的 \(\Phi=q_a\) 平坦分支。

因此 \(\Phi\) 在原点之外光滑、凸、二次齐次，且 Weyl 与 Spin(9) 不变。每个 face 都接到同一个 regular 分支 \(q_t\)。在单个 active face 上，
\[
D^2\Phi
\ge(M_x+cM_y)I_C\oplus cM_yI_b
\ge cI_C\oplus cM_yI_b.
\tag{F.37}
\]
这给出共同的主部匹配，不把三个面当作三个独立物理副本。

在 deep binary scalar 部分加
\(\Psi_{\rm corr}=5a(r)|b|^2/18\)，其 child 梯度为 \((5/9)ab\)，中心梯度为
\(-25a|b|^2C/(18r^2)\)。Hessian 的 \(bb,Cb,CC\) 块分别是
\((5/9)aI\)、\(O(a\delta)\)、\(O(a\delta^2)\)。由 (F.37) 的中心余量可吸收混合项；若将 taper 放在 \(M_y\ge\nu>0\) 的 regular 半侧，其全部 Hessian 误差也是可吸收的 \(O_{\delta,\nu}(a)\)。该小修正的 bi-Laplacian 为 \(O_{\delta,\nu}(R^{-7})\)。这是 scalar 主部结论；将 \(D_b\) 提升为完整 \(D_2\) 时仍须保留内层 fast 部分。

### 两个不能删掉的零阶项

令 \(K_0=-\Delta_{18}/2\)、\(A_\Phi=(\nabla\Phi\cdot p+p\cdot\nabla\Phi)/2\)。精确式为
\[
B_\Phi:=i[K_0,A_\Phi]
=p\cdot Gp-\frac14\Delta^2\Phi,\qquad G=D^2\Phi.
\tag{F.38}
\]
\(-\Delta^2\Phi/4\) 一般是有符号的 \(O_\delta(R^{-2})\) 量子项。二次齐次性给出
\(\Delta^2\Phi=\rho^{-2}\Delta_{\mathbb S^{17}}(\Delta\Phi|_{\mathbb S^{17}})\)；其球面平均为零。若它恒为零，球谐分解迫使 \(\Phi\) 是全局二次多项式，不能实现这里不同的 quadratic branch。因此不能凭凸性把它删去。

此外，对任意同一个 scalar 场、同一个 \(A_\Phi\) 及 \(\sum_j\theta_j^2=1\)，
\[
\sum_j\theta_jA_\Phi\theta_j=A_\Phi,
\qquad
\sum_j\theta_jB_\Phi\theta_j
=B_\Phi+\sum_j(\nabla\theta_j)\cdot G(\nabla\theta_j).
\tag{F.39}
\]
若将共同 current 写成各局部 bulk 之和，必须减去一次右侧的非负 kinetic IMS；它也是 \(O_\delta(R^{-2})\)，没有额外 \(1/2\)。它与 (F.38) 的量子项不同。若直接使用未分区的共同 current，就不另加这项；若已经保留完整 Hamiltonian partition product，也不再重复扣除它。

(F.39) 允许先汇总完整 current，避免把 (F.33) 各项分别当作小扰动；它不等于所有 neck 余项为零。实际 \(111\) 与 \(21\) 系数之间的匹配、内层补空间和密度／Clifford 识别仍须付账。也不能直接把 \(b\) 换成完整 \(Y\)：那样 regular child dilation 会产生 \(-4cU-cV_F\)，凸性不控制其符号。应先作真实 inner scalar extraction，再用 (F.37)–(F.39)。

## 下一关与停止条件

以下为提出本框架时的端部任务记录。后续已触发本节末尾的核心停止条件，继续这些端部估计不再被声称可以补成原 (F.4) 路线。

接下来的验收目标不是继续求局部接触系数，而是：**把 (F.23) 的有效子能量正性运输到同一实际场，并在 \(111\leftrightarrow21\) neck 上建立联合 current／出射传输的多项式预算。** 最先计算原诊断扇区中的完整 (F.32a)，在同一个正常形 frame 内确认它对第五阶 current 的贡献；再使用 (F.35) 的共同半径处理有 \(111\) 的扇区。必须保留 (F.28)、(F.32)、(F.33) 及真实补空间，先解决一块完整物理覆盖，再进入增长核心估计。

即使得到端部 coercivity，仍需证明有向 no-return：圆柱端模板在 gluing collar 对近阈值模使用禁阻区控制，对其余模使用出射传播。一个正 bulk 形式不自动提供所需的回返产品小量。

若完整正常形余项不能被实际 graph 控制，或联合 current 仍留下比 \(aH_2\) 大的不可取消项，就调整端部框架；不以固定源的 \(O(R^{-6})\) 替代这一步。完整物理核心产生任意指定阶准模且 \(W_hu_h=0\) 的停止条件，现已由三占据旋转井在所述布局下实现：固定多项式 CAP 这条充分路线必须放弃。无论哪一项失败，都不能据此宣布原 #69 成立或不成立。

本轮已经证明 (F.12)、(F.23)、(F.27)，完成 (F.31) 与重叠区尺度的独立解析复核，并给出 (F.35) 的共同 Cartan 候选及其准确剩余项。它们提供一个针对高激发阈值的具体机制；它们尚未判定原实际共同核。旧尝试与主仓只读，没有运行数值验证、谱对角化或数值截断。

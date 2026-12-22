# 实际零辐射场的指数衰减与核心迹检验

后续的 [首闭渠道尾](closed-channel-tail.md) 保留本节的同一实际核心，
提取完整 \(e_2\) 尾系数，并将正指数矩细化为临界率二分；实际匹配核仍未判定。

## 增量与范围

本节接续 [完整渠道匹配](embedded-channel.md)，仍固定普通 Spin(9) 类型
\(\lambda=(9,9,9,0)\)、正颜色共轭号和偶费米子宇称，以及该文定义的
\(I\Subset(e_1,e_2)\setminus\mathcal T_3\)。开放能量值只有第一激发二聚体能量
\(e_1>0\)，但其完整重数空间始终保留。没有更换扇区、能窗或实际核心数据。

**新增结论。** 在一个充分远、随后固定的外部界面上，存在共同的
\(\gamma>0\)，使同一个实际候选场满足
\[
T_Ec=0
\quad\Longrightarrow\quad
e^{\gamma(\widetilde r-R)}\Psi_{{\rm ext},E}(c)\in L^2_{\rm phys},
\qquad E\in I .
\tag{E.1}
\]
这既适用于真正满足核心匹配的本征场，也适用于尚待检验核心 conormal 行的实际外部候选场。
证明使用完整非局域 Feshbach 形式的指数共轭小量，不从逐阶多项式矩直接推断指数矩。

同时构造一个作用于**同一实际有限核心坐标**的开放迹矩阵 \(Z_E\)，并证明精确因子化
\[
\boxed{
T_E=-S_E Z_E,\qquad
S_E\ {\rm 可逆},\qquad
\ker(H_{3,\lambda,+}-E)
\cong\ker A_E\cap\ker Z_E .
}
\tag{E.2}
\]
其中 \(S_E\) 的可逆性有明确的自由主项和 \(O(R^{-3/2})\) 误差。
仍未判定 \(Z_E|_{\ker A_E}\) 的核；(E.2) 是指数空间中的等价实际检验，不是一个无本征态结论。

沿用主仓 [全局外部 Feshbach 构造][feshbach] 的实际投影、补空间逆和径向分离支撑估计，
以及 [有限核心匹配][finite] 的精确高边界 lift 和内部极点增广。
它们的完整既有依赖链继续作为固定版本研究输入。本节从这些输入推导新的指数估计及其迹检验。

主仓 [全阶渠道除法][division] 明确仅得到逐个有限阶的多项式权重，且说明它们不自动控制指数矩；
[阈值渠道衰减][decay] 的非阈值结论是 Schwartz 衰减。本节的指数结论另用真实补空间谱隙产生的分离指数界。
它不假设整个外部物理扇区在 \(E\) 之上有谱隙：开放二聚体渠道仍然存在。

## 固定的实际算子

沿用原文的径向酉坐标 \(u=r^4f\) 和有限的完整保留渠道空间 \(\mathbb C^m\)：
\[
F_{0,a}(E)=
-\frac12\partial_r^2+
\frac{(\ell_a+3)(\ell_a+4)}{2r^2}+e_a-E,
\qquad r>R.
\tag{E.3}
\]
把其分为开放块 \({\rm o}\) 与闭合块 \({\rm c}\)。
开放块包含 \(e_1\) 的全部内部、Clifford、角动量及 Clebsch–Gordan 重数；
闭合块包含本次固定保留窗中的所有 \(e_a>E\)。
窗外态、快模和其余物理自由度由实际补空间逆精确保留。

记
\[
R_{\rm f}(E)=(L_{\rm f}-E)^{-1},\qquad
L_{\rm f}-E\ge\delta>0,\qquad
\mathcal T_E=\mathcal I-R_{\rm f}(E)B,
\tag{E.4}
\]
\[
F_E=F_0(E)+V_E,\qquad
V_E:X_q^0\longrightarrow Y_{q+\beta},\qquad \beta=\frac52 .
\tag{E.5}
\]
\(X_q,X_q^0,Y_q\) 保持原文的一阶图、零迹与形式源约定。
\(V_E\) 包含直接 retained 形式以及完整的 \(-B^*R_{\rm f}(E)B\)；
它不是一个局部乘法势，也不假设渠道对角。

所有常数只要求对固定扇区、有限保留窗和紧能窗 \(I\) 一致。
先满足原文所继承的复条带 Dirichlet 外部 LAP 构造，再增大一次 \(R\) 满足下文两项收缩。
随后所有算子、源和核心坐标都使用这同一个界面。

## 实际相互作用的指数共轭小量

取单位宽度径向分割 \(\{\chi_n\}_{n\ge0}\)，其平方和为一、重叠数及一阶导数一致有界，
且 \(\chi_n\) 支撑于 \(r=R+n+O(1)\)。
第一块仍在实际 Dirichlet 形式域内，不更换内边界。
把
\[
V_{nm}=\chi_nV_E\chi_m
\tag{E.6}
\]
视为局部一阶图到局部形式反对偶的算子。

主仓全局形式界 (26) 在 \(q=-\beta/2\) 给出
\[
\|V_{nm}\|
\le C_I(R+n)^{-\beta/2}(R+m)^{-\beta/2}
\le C_I R^{-\beta}.
\tag{E.7}
\]
这是对整个实际 \(V_E\) 的界，包含第一径向 Dirichlet 块。
单位分割的导数项由同样的一阶图支付。

另一方面，主仓的补空间 Combes–Thomas 形式估计给出
\[
\|\mathbf1_JR_{\rm f}(E)\mathbf1_K\|_{\mathcal D_{\rm f}^*\to\mathcal D_{\rm f}}
\le C_Ie^{-a_0\operatorname{dist}(J,K)}.
\tag{E.8}
\]
这里 \(\mathcal D_{\rm f}\) 是带实际补空间谱隙的物理形式图，局部化使用兼容光滑切断。
\(B\) 保持径向支撑，直接 retained 微分形式在分离区间之间为零。
因此缩小一次共同指数常数、并扩大相邻块常数，可固定 \(a>0\) 使
\[
\|V_{nm}\|\le C_Ie^{-a|n-m|}.
\tag{E.9}
\]
同一个 \(a\) 也取小到适用于 \(R_{\rm f}\) 和 \(\mathcal T_E\) 的径向分离支撑界。
该常数来自固定补空间谱隙及一致图界，可以对充分大的共同 \(R\) 保持正值。

两种独立界插值。对 \(0<\theta<1\)，
\[
\boxed{
\|V_{nm}\|
\le C_I R^{-\beta(1-\theta)}e^{-a\theta|n-m|}.
}
\tag{E.10}
\]
这个步骤必须使用单位区间。宽度与 \(R\) 同阶的 dyadic 区间内，
\(e^{\gamma r}\) 的比值并不一致有界。

定义
\[
\begin{aligned}
\mathscr X_\gamma
&=\{u:e^{\gamma(r-R)}u,\ e^{\gamma(r-R)}u'\in L^2\},\\
\mathscr X_\gamma^0
&=\{u\in\mathscr X_\gamma:u(R)=0\},\\
\mathscr Y_\gamma
&=(\mathscr X_{-\gamma}^0)^* .
\end{aligned}
\tag{E.11}
\]
源空间的范数等价于
\[
g=g_0+\partial_rg_1,\qquad
e^{\gamma(r-R)}g_0,\ e^{\gamma(r-R)}g_1\in L^2
\tag{E.12}
\]
各表示范数的下确界。权重求导产生的 \(\gamma g_1\) 项包含在固定 \(\gamma\) 的等价常数内。
这里的导数仍定义在开外部的零迹测试空间上，没有界面 delta。

指数重加权在第 \((n,m)\) 块至多产生 \(C_\gamma e^{\gamma|n-m|}\)。
对 (E.10) 作加权 Schur 求和，若 \(0<\gamma<a\theta\)，则
\[
\boxed{
\|V_E\|_{\mathscr X_\gamma^0\to\mathscr Y_\gamma}
\le C_{\gamma,\theta,I}R^{-\frac52(1-\theta)}.
}
\tag{E.13}
\]
有限重叠局部一阶图及其反对偶与全局图的平方和等价，故求和也适用于形式导数源。
例如取 \(\theta=1/2,\ 0<\gamma<a/2\)，得到 \(O(R^{-5/4})\)。
本节没有未经证明地在指数权重下保留原来的完整 \(R^{-5/2}\)。

## 开放终端逆与闭合 Dirichlet 逆

令
\[
k_*=\inf_{\substack{E\in I\\a\in{\rm o}}}\sqrt{2(E-e_a)}>0,\qquad
\kappa_*=\inf_{\substack{E\in I\\a\in{\rm c}}}\sqrt{2(e_a-E)}>0.
\tag{E.14}
\]
若固定保留窗没有闭块，约定 \(\kappa_*=\infty\)。
以下固定
\[
0<\gamma<\min(a,\kappa_*),\qquad \gamma/a<\theta<1.
\tag{E.15}
\]
这些是充分的共同范围，不宣称最优指数率，也不将常数延伸至阈值。

开放块采用从无穷远积分的终端 Green 逆 \(\mathcal D_{{\rm o},E}\)，
同时删除两条振荡齐次分支，**不另行规定其内边界迹**。
具体地，取
\[
h_a^\pm(r)=e^{\pm ik_ar}(1+O(r^{-1})),\qquad
W_a=W(h_a^-,h_a^+)=2ik_a,
\]
其核为
\[
K_a^{\rm term}(r,t)
=\mathbf1_{\{t>r\}}\frac{2}{W_a}
\left[h_a^+(r)h_a^-(t)-h_a^-(r)h_a^+(t)\right].
\tag{E.16}
\]
它满足 \(F_{0,a}K_a^{\rm term}=\delta\)。
在无离心项的情形，此核为
\(-2\mathbf1_{\{t>r\}}\sin(k_a(t-r))/k_a\)，符号与 (E.3) 一致。

有限个自由开放渠道离开对角的核及所需导数在远区一致有界。
混合导数中的对角 \(\delta\) 项作为下述局部 \(g_1(r)\) 乘子单独控制。
指数共轭在 \(t\ge r\) 给出 \(e^{-\gamma(t-r)}\)，从而支付积分范数。
对 (E.12) 的导数源按 \(t\) 分部积分；核在 \(t=r\) 为零。
对每个固定 \(r>R\)，作为源变量的核在 \(t=R\) 也有零迹，
所以它确实作用于上述形式反对偶，而不依赖某个源表示。
输出求导时出现的局部 \(g_1(r)\) 项直接由指数 \(L^2\) 范数控制。

闭块采用自由 massive Dirichlet 逆 \(G_{0,{\rm c}}^D(E)\)。
其离开对角的核及所需导数由
\(C_Ie^{-\kappa_a|r-t|}\) 及 Dirichlet 反射项控制；
相同结论也由正隙自由形式的指数共轭得到。
混合导数的对角项仍按局部 \(g_1\) 乘子计入。
\(\gamma<\kappa_*\) 保证其有界性。
定义对角混合逆
\[
\mathcal D_E=
\operatorname{diag}\bigl(\mathcal D_{{\rm o},E},G_{0,{\rm c}}^D(E)\bigr).
\]
则
\[
\boxed{
\mathcal D_E:\mathscr Y_\gamma\longrightarrow\mathscr X_\gamma,
\qquad \operatorname{tr}_{R,{\rm c}}\mathcal D_E=0.
}
\tag{E.17}
\]

还需要一个与实际解比较的普通空间。终端 Hardy 不等式
\[
\left\|\int_r^\infty |g(t)|\,dt\right\|_{L^2_r}
\le2\|t g(t)\|_{L^2_t}
\tag{E.18}
\]
及同样的导数源处理给出
\[
\mathcal D_E:Y_1\longrightarrow X_0
\tag{E.19}
\]
的一致界。闭块在这里更强，只需利用 \(Y_1\hookrightarrow Y_0\)。

不能把一般 outgoing Green 逆直接当成 (E.17) 的指数空间逆；
它通常保留振荡远场。也不能把 \(e^{\gamma r}\) 在任意 \(N\) 处截平，
再宣称终端逆有同一一致界：截平区域会失去 \(e^{-\gamma(t-r)}\)。
下文在真正的指数空间构造解，再以普通空间的唯一性识别它。

## 同一个核心源与零迹修正

取原文的实际有限增广坐标 \(c\)。其完整高边界 lift 给出 \(b_E(c)\)，
包括遇到内部 Dirichlet 极点时的全部增广坐标。
使用实际物理紧 collar extension \(e_{b_E(c)}\)，定义
\[
\begin{aligned}
s_E(c)&=(H_3-E)e_{b_E(c)},\\
j_E(c)&=\mathcal T_E^*s_E(c)
=\mathcal I^*s_E(c)-B^*R_{\rm f}(E)Q_{\rm f}s_E(c).
\end{aligned}
\tag{E.20}
\]
第一行只表示
\[
\langle v,s_E(c)\rangle
=q_{\rm ext}(v,e_{b_E(c)})-E\langle v,e_{b_E(c)}\rangle
\]
对实际外部零迹形式测试 \(v\) 的反对偶。
它没有把非零迹的 extension 延零到核心内部。
第二行完整保留 complementary 边界数据的回馈，不能改成只在 retained 纤维计算的 collar 源。

由 (E.8) 及 \(B\) 的径向支撑性质，
\[
j_E(c)\in\mathscr Y_\gamma,\qquad
\|j_E(c)\|_{\mathscr Y_\gamma}\le C_{R,I,\gamma}\|c\|
\quad(0<\gamma<a).
\tag{E.21}
\]
这是紧物理源经过实际补空间逆后形成的指数尾，不是重新指定的测试源。
有限核心图与线性 collar lift 固定后，右侧常数有限；这里不需要它随 \(R\) 一致。

记已有实际 Dirichlet outgoing 逆为 \(G_E^+\)，并取正号约定
\[
f_E(c)=G_E^+j_E(c),\qquad
F_Ef_E(c)=j_E(c),\qquad \operatorname{tr}_Rf_E(c)=0.
\tag{E.22}
\]
完整物理候选为
\[
\Psi_{{\rm ext},E}(c)
=e_{b_E(c)}-R_{\rm f}(E)Q_{\rm f}s_E(c)-\mathcal T_Ef_E(c).
\tag{E.23}
\]
其辐射幅等于 \(f_E(c)\) 出射幅的负值。
若 \(T_Ec=0\)，原文已经支付的终端 bootstrap 给出 \(f_E(c)\in X_0^0\)。
开放振荡两分支都消失，而闭块保持零迹和衰减分支，因此
\[
f_E(c)=\mathcal D_E\bigl(j_E(c)-V_Ef_E(c)\bigr).
\tag{E.24}
\]

这里有一个不可略过的边界问题：\(\mathcal D_E\) 的开放输出通常不为零迹，
而 (E.13) 的小量只对零迹输入成立。
取固定宽度的 retained 迹 lift
\[
\ell a=\eta(r-R)a,\qquad
\eta(0)=1,\quad\operatorname{supp}\eta\subset[0,1),
\]
在全部 retained 分量上逐分量作用，定义
\[
Q_0u=u-\ell\,\operatorname{tr}_Ru .
\tag{E.25}
\]
迹定理给出 \(Q_0:X_0\to X_0^0\) 和
\(Q_0:\mathscr X_\gamma\to\mathscr X_\gamma^0\) 的一致有界性。
这一个 \(\ell\) 是辅助的 retained 迹 lift；它与 (E.20) 的实际物理 \(e_b\) 不混同。
这里减去全部 retained 迹，所以 \(Q_0\) 可定义在整个 \(\mathscr X_\gamma\) 上；
后续固定点的闭迹则由 \(\mathcal D_E\) 自动为零。

只为构造有界算子，使用 \(V_EQ_0\)。它在实际零迹的 \(f_E(c)\) 上等于 \(V_E\)。
这没有替换实际物理 Hamiltonian。

## 两个空间中的同一收缩

在指数空间定义
\[
\mathscr K_{\gamma,E}=\mathcal D_EV_EQ_0,\qquad
\|\mathscr K_{\gamma,E}\|
\le C_{\gamma,\theta,I}R^{-\frac52(1-\theta)}
=:q_\gamma<1.
\tag{E.26}
\]
对任意同一核心的实际 \(j_E(c)\)，有唯一指数解
\[
\boxed{
f_{\gamma,E}(c)
=(1+\mathcal D_EV_EQ_0)^{-1}\mathcal D_Ej_E(c)
\in\mathscr X_\gamma.
}
\tag{E.27}
\]
此构造保持全部跨渠道作用；没有对角化或省略闭渠道。
闭迹由 (E.17) 自动为零，开放迹此时可以非零。

另一方面，由 (E.5) 在 \(q=0\) 及 \(Y_\beta\hookrightarrow Y_1\)，
\[
\|V_EQ_0\|_{X_0\to Y_1}
\le C_I R^{1-\beta}=C_I R^{-3/2}.
\]
结合 (E.19) 后，将同一个 \(R\) 选得足够大，使
\[
\|\mathcal D_EV_EQ_0\|_{X_0\to X_0}
\le C_I R^{-3/2}<1.
\tag{E.28}
\]
这是第二个收缩，不依赖未知核心辐射矩阵的秩。

若 \(T_Ec=0\)，实际 \(f_E(c)\in X_0^0\) 由 (E.24) 解同一固定点方程；
\(f_{\gamma,E}(c)\in\mathscr X_\gamma\subset X_0\) 也解该方程。
普通 \(X_0\) 唯一性于是给出
\[
\boxed{f_{\gamma,E}(c)=f_E(c).}
\tag{E.29}
\]
实际开放零迹在识别之后自动恢复，因而没有给终端逆强加一个一般不相容的边界条件。
并且
\[
\|f_E(c)\|_{\mathscr X_\gamma}
\le
\frac{\|\mathcal D_E\|_{\mathscr Y_\gamma\to\mathscr X_\gamma}}
{1-q_\gamma}
\|j_E(c)\|_{\mathscr Y_\gamma}.
\tag{E.30}
\]

最后重建 (E.23)。紧 extension 无尾部；
\(R_{\rm f}Q_{\rm f}s_E(c)\) 由实际互补谱隙指数衰减；
\(\mathcal T_E\) 的单位径向块具有一致 \(H^1\to L^2_{\rm phys}\) 界和分离指数界。
以 \(\gamma<a\) 加权求和，得到
\[
\boxed{
\|e^{\gamma(\widetilde r-R)}\Psi_{{\rm ext},E}(c)\|_{L^2_{\rm phys}}
\le C_{R,I,\gamma}\|c\|,
\qquad c\in\ker T_E .
}
\tag{E.31}
\]
这控制完整物理场。这里只陈述物理 \(L^2\) 指数矩和 retained 一阶指数图；
没有额外声称全物理 Cartesian 梯度具有同一全局权重。
对真正满足 \(A_Ec=0\) 的本征态，核心紧性使 (E.31) 成为全空间正指数矩。
\(\widetilde r\asymp|X|\) 时，换成 \(|X|\) 只需相应减小指数常数。

## 对实际核心的有限开放迹检验

令 \(d_{\rm o}=\dim\mathscr C_{e_1}\)，继续分离共同的 \(V_\lambda\) 因子。
对原来的同一有限核心坐标定义
\[
\boxed{
Z_Ec=
\operatorname{tr}_{R,{\rm o}}
(1+\mathcal D_EV_EQ_0)^{-1}\mathcal D_Ej_E(c)
\in\mathbb C^{d_{\rm o}}.
}
\tag{E.32}
\]
右侧使用已证明存在的指数空间逆。全部源列仍是 (E.20)，
所以这不是从任意源空间的辐射性质推断实际核心的核。

先给出直接等价性。由 (E.29)，\(T_Ec=0\) 推出 \(Z_Ec=0\)。
反之若 \(Z_Ec=0\)，则 (E.27) 的开放迹为零，闭迹也自动为零。
于是 \(Q_0f_{\gamma,E}=f_{\gamma,E}\)，且
\[
F_Ef_{\gamma,E}=j_E(c),\qquad
\operatorname{tr}_Rf_{\gamma,E}=0.
\]
这个指数解是 outgoing 解。原文实际 Dirichlet 外部逆的唯一性给出
\(f_{\gamma,E}=G_E^+j_E(c)\)，其全部出射幅为零。因此
\[
\boxed{T_Ec=0\quad\Longleftrightarrow\quad Z_Ec=0.}
\tag{E.33}
\]

还可精确比较两个矩阵，而不只比较其核。
记 \(\ell_{\rm o}\) 为 \(\ell\) 在开放迹上的限制，\(a=Z_Ec\)，
\[
u=f_{\gamma,E}(c)-\ell_{\rm o}a=Q_0f_{\gamma,E}(c).
\]
由于闭迹已经为零，\(u\) 全零迹且指数衰减。
从 (E.27) 得到
\[
F_Eu=j_E(c)-F_0(E)\ell_{\rm o}a,\qquad
G_E^+j_E(c)=u+G_E^+F_0(E)\ell_{\rm o}a.
\tag{E.34}
\]
\(F_0\ell_{\rm o}a\) 是零迹测试空间上的紧 collar 形式源；
这一步没有把非零迹 lift 当作 Dirichlet 算子域向量。

沿用原文的自由**源到幅度**映射
\[
(\Gamma_0g)_a=
\frac{\sqrt{2k_a}}{h_a^+(R)}\langle\phi_a,g\rangle,
\qquad \phi_a(R)=0,\quad\phi_a'(R)=1.
\]
不能把它误写成作用于解的 \(\Gamma_0G_E^+\)。
定义
\[
S_E=
\Gamma_0(1+V_EG_0^+)^{-1}F_0(E)\ell_{\rm o}.
\tag{E.35}
\]
式 (E.34) 的 \(u\) 无远场，且物理候选 (E.23) 带负号，所以
\[
\boxed{T_E=-S_EZ_E.}
\tag{E.36}
\]
所有跨渠道再注入及相干项仍在 \(S_E\)、\(Z_E\) 中。

自由 Green 恒等式给出
\[
\langle\phi_a,F_{0,a}\ell_{\rm o}a\rangle=-\frac12a_a,\qquad
S_{0,E}:=\Gamma_0F_0\ell_{\rm o}
=-\operatorname{diag}_{a\in{\rm o}}
\left(\frac{\sqrt{k_a/2}}{h_a^+(R)}\right).
\tag{E.37}
\]
因此 \(k_*>0\) 和远区 Hankel 归一化保证
\(\sigma_{\min}(S_{0,E})\ge c_I>0\)。
这个负号及 \(\sqrt{k_a/2}\) 对应原文的光学半通量约定。

为得到较强的误差界，使用精确自由 Poisson 恒等式
\[
G_0^+F_0\ell_{\rm o}=\ell_{\rm o}-P_0^+,\qquad
(P_0^+a)_a(r)=\frac{h_a^+(r)}{h_a^+(R)}a_a
\quad(a\in{\rm o}),
\]
闭分量为零。这个完整组合具有零迹，故可合法应用实际 \(V_E\)。
固定宽度 lift 及有界的开放 Hankel 解给出
\[
\|G_0^+F_0\ell_{\rm o}\|_{\mathbb C^{d_{\rm o}}\to X_{-s}^0}
\le C_I R^{1/2-s},\qquad 1<s<5/4.
\]
结合原文的
\(\|\Gamma_0\|\le C_IR^{1/2-s}\)、
\(\|V_E\|\le C_IR^{2s-5/2}\) 和一致 Neumann 逆，
\[
\begin{aligned}
S_E-S_{0,E}
&=-\Gamma_0(1+V_EG_0^+)^{-1}V_EG_0^+F_0\ell_{\rm o},\\
\|S_E-S_{0,E}\|&\le C_I R^{-3/2},\\
\sigma_{\min}(S_E)&\ge c_I-C_IR^{-3/2}>0.
\end{aligned}
\tag{E.38}
\]
因而 \(S_E\) 是一个有一致控制的可逆方阵。等价地，
\[
\begin{aligned}
\|T_Ec\|^2&=\langle Z_Ec,S_E^*S_E Z_Ec\rangle,\\
(c_I-C_IR^{-3/2})^2\|Z_Ec\|^2
&\le\|T_Ec\|^2\le C'_I\|Z_Ec\|^2 .
\end{aligned}
\tag{E.39}
\]
Gram 中的非对角项全部保留。

## 核判定与剩余缺口

实际有限匹配仍是主仓的
\[
M_E=A_E-iT_E^*T_E.
\]
代入本节的精确因子化，得到
\[
\boxed{
M_E=A_E-iZ_E^*S_E^*S_EZ_E,\qquad
\ker(H_{3,\lambda,+}-E)\cong
\{c:A_Ec=0,\ Z_Ec=0\}.
}
\tag{E.40}
\]
这是同一实际核心上的完整方程，包含高边界模与内部极点的既有精确 lift。
对非零 \(c\in\ker A_E\)，真正需要决定的仍是 \(Z_Ec\) 能否精确为零。
(E.38) 下界只控制开放迹与辐射幅之间的校准矩阵 \(S_E\)，
没有给出 \(Z_E|_{\ker A_E}\) 的正限制奇异值。
把这两种下界混同，会再次跳过所需核判定。

指数衰减也不使一个实际外部场必然为零。
上述指数证明对任意固定有限维光滑物理边界家族同样成立：
它只使用该家族的有界 collar 源映射，并未要求其满足核心匹配。
可在完整物理边界上直接检查这一点：
固定能量的开放输出维数为 \(d_{\rm o}<\infty\)；
选择 \(m>d_{\rm o}\) 个线性独立的实际闭渠道边界列，
并在需要时一次扩大固定保留窗。
这可以利用允许内部算子的无界紧预解式谱实现，实际 Gram 归一化保证远处这些列独立。
实际外部 Poisson 解的辐射映射限制在该 \(m\) 维边界空间上，必有至少
\(m-d_{\rm o}\) 维核。非零核向量的 Poisson 场满足完整外部齐次方程、
全部开放幅为零，并由本节指数衰减；其边界迹非零，场也非零。
这只是完整外部问题的检验，**没有证明其中任何边界向量满足核心 conormal 匹配**。
这个已由有限输出维数支持的事实不另记为新的本征态进展。

因此本节得到的是实际非辐射场的正则性提升，以及由指数空间收缩定义的等价有限迹方程。
没有构造 \(\ker A_E\cap\ker Z_E\) 的非零向量，也没有证明它平凡。
散射完备性、对任意测试源的辐射判断、辅助校准矩阵的可逆性均未被用来替代这个共同核。
增大界面仍只改善外部构造；原固定核心坐标下的真实出射 Gram 按原文保持不变。

本节没有数值计算，没有重做阈值以下结合能估计。
所有指数常数依赖当前扇区和无阈值能窗；没有给出 SU(3) 全物理空间的高能统一控制。
因此 #69 所需的无界正点谱判定及其可能的 SU(3) 上界反证仍未完成。

[feshbach]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/global-exterior-feshbach.md
[finite]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/finite-core-radiation-matrix.md
[division]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/all-order-channel-division.md
[decay]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/threshold-channel-decay.md

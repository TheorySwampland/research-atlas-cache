# 首个闭渠道尾与实际核心的相干抵消

## 结果与固定对象

本节续于 [指数场与核心迹检验](exponential-field.md)，继续使用普通 Spin(9) 类型
\(\lambda=(9,9,9,0)\)、正颜色共轭号、偶费米子宇称和原来的紧能窗
\(I\Subset(e_1,e_2)\setminus\mathcal T_3\)。
\(e_1<e_2<e_3\) 是完整允许 SU(2) 内部算子的前三个不同能量值；
每个能量的全部内部、Clifford、球谐及耦合重数均保留。
所有 retained 向量均采用前轮 \(u=r^4f_{\rm slow}\) 的径向酉坐标，
所以径向 \(L^2\) 的测度为 \(dr\)；共同的 \(V_\lambda\) 载体仍按原约定分离。

本节提取**同一个实际零辐射候选场**在首个闭能量 \(e_2\) 上的完整衰减尾。
设
\[
\kappa_j(E)=\sqrt{2(e_j-E)},\quad j=2,3,\qquad
\gamma_1(E)=\frac{\kappa_2(E)+\kappa_3(E)}2 .
\tag{C.1}
\]
在下面固定的完整内部基中，构造有限矩阵 \(\mathcal A_{2,R}(E)\)，使
\[
T_*(E)c=0
\quad\Longrightarrow\quad
\lim_{r\to\infty}
e^{\kappa_2(E)(r-R)}P_2f_E(c)(r)
=\mathcal A_{2,R}(E)c .
\tag{C.2}
\]
这里 \(f_E(c)\) 是实际外部 Dirichlet inverse correction，物理场的 retained 尾为 \(-f_E(c)\)。

以下精确二分均在 \(T_*(E)c=0\) 下成立：
\[
\begin{array}{ll}
\mathcal A_{2,R}c\ne0:
&
e^{\gamma(\widetilde r-R)}\Psi_E(c)\in L^2_{\rm ext}
\ \text{对所有 }0<\gamma<\kappa_2(E),\\
&
e^{\kappa_2(E)(\widetilde r-R)}\Psi_E(c)\notin L^2_{\rm ext};
\\[2mm]
\mathcal A_{2,R}c=0:
&
e^{\gamma_1(E)(\widetilde r-R)}\Psi_E(c)\in L^2_{\rm ext}.
\end{array}
\tag{C.3}
\]
闭尾非零是允许的；原嵌入本征态问题不要求 \(\mathcal A_{2,R}c=0\)。

进一步把原来全部开放幅为零的条件写成同一核心上的精确抵消：
\[
\boxed{
Z_{<,R}c=
Z_{\rm o}^{>}c-B_{{\rm o}2}C_2^{-1}Z_2^{>}c=0,
\qquad
\mathcal A_{2,R}c=-C_2^{-1}Z_2^{>}c .
}
\tag{C.4}
\]
这些算子都由实际 \(V_E\) 和实际源构造，定义及证明如下。
本节尚未判定 (C.4) 与完整核心方程的共同核。

## 保留原核心，只移动外界面

固定前轮的原界面 \(R_*\)、有限增广核心坐标 \(c\)、坐标范数及实际矩阵
\[
M_*(E)=A_*(E)-iT_*(E)^*T_*(E).
\tag{C.5}
\]
内部 Dirichlet 极点及高边界行的精确 lift 均保持在这个原核心中。
对任意 \(c\)，原重建场 \(\Psi_{*,E}(c)\) 的残差只支撑在原紧核心与界面。
因此即使 \(A_*(E)c\ne0\)，在更远界面 \(\Sigma_R\) 外它仍满足实际齐次方程。

选取更大的 \(R\)，只传输同一场的边界值
\[
b_{R,E}(c)=\operatorname{tr}_{\Sigma_R}\Psi_{*,E}(c).
\tag{C.6}
\]
使用同一 intrinsic \(r\)、开放原子基和相位，原文的界面唯一性给出
\[
\mathbb P_{{\rm ext},R}^+(E)b_{R,E}(c)
=\Psi_{*,E}(c)|_{\widetilde r>R},
\qquad
T_{\partial,R}(E)b_{R,E}(c)=T_*(E)c .
\tag{C.7}
\]
扩大内部保留窗也是对同一物理场的精确 Feshbach 表示变换，不重选核心候选。

以下 \(j_{R,E}(c)\) 总由这个实际边界值形成：
\[
\begin{aligned}
s_{R,E}(c)&=(H_3-E)e_{b_{R,E}(c)},\\
j_{R,E}(c)&=\mathcal I^*s_{R,E}(c)
-B^*R_{\rm f}(E)Q_{\rm f}s_{R,E}(c).
\end{aligned}
\tag{C.8}
\]
第一行是外部零迹形式测试空间上的紧 collar 源，保持前轮的定义域约定。
第二行保留全部物理补空间回馈。
这个源映射在固定 \(R\) 上有界；不假设其范数随界面移动一致。

## 支付足够大的分离指数

本节需要越过 \(\kappa_2\) 的指数率，不能只沿用一个可能过小的旧 Combes–Thomas 常数。
固定主仓 [全局外部构造][feshbach] 的同一 conic 几何与径向函数 \(\widetilde r\)，记
\[
L=\|\nabla\widetilde r\|_\infty .
\]
需要全空间权重时，将 \(\widetilde r\) 在紧核心内平滑延拓，并把该延拓的梯度界也计入 \(L\)。
几何先于有限内部谱窗选择；扩大谱窗只要求随后把 \(R\) 取远。

选定
\[
a>2\sup_{E\in I}\kappa_3(E),\qquad
\delta>a^2L^2 .
\tag{C.9}
\]
允许内部算子具有紧预解式，所以可以一次选取固定的完整有限谱窗，
包含 \(e_1,e_2,e_3\)，且使补空间内部底
\(e_*>\sup I+4\delta\)。
主仓真实补空间排除随后在足够远的外部给出
\(L_{\rm f}-E\ge\delta\)。

对有界截断的径向权重 \(e^\varphi\)，若
\(|\varphi'|\le a\)，实际补空间形式满足
\[
\begin{aligned}
\operatorname{Re}\mathfrak a_{E,\varphi}[u]
&=\mathfrak a_E[u]-\frac12\|\nabla\varphi\,u\|^2\\
&\ge
\left(1-\frac{a^2L^2}{2\delta}\right)\mathfrak a_E[u]
\ge\frac12\mathfrak a_E[u].
\end{aligned}
\tag{C.10}
\]
投影与这些径向权重对易。因此主仓的形式逆及局部化论证提供所选指数 \(a\)，
而不是额外假设这个指数存在。有限谱窗扩大改变常数，不改变实际物理算子。

取单位径向分割 \(\chi_n\)，\(r_n=R+n\)。
前轮已支付的双侧多项式形式界及分离指数界给出
\[
\|\chi_nV_E\chi_m\|
\le
\min\left\{
C_I(r_nr_m)^{-5/4},
\,C_Ie^{-a|n-m|}
\right\}.
\]
取平方根插值，令 \(\alpha=5/4>1\)，得到
\[
\boxed{
\|\chi_nV_E\chi_m\|
\le C_I(r_nr_m)^{-\alpha/2}
e^{-(a/2)|n-m|}.
}
\tag{C.11}
\]
这里保留了位置因子，而不只使用其较弱的 \(R^{-\alpha}\) 上界。
(C.9) 保证 \(a/2\) 大于本节所有临界及跨率权重。
所有估计对 \(E\in I\) 一致；\(\gamma_1(E)\) 可依赖 \(E\)，其与
\(\kappa_2(E),\kappa_3(E)\) 的距离在固定 \(I\) 上有共同正下界。
不需要为了选择一个常数指数而另缩能窗。

## 临界指数的局部一阶图

在单位区间的固定加宽版本 \(J_n\) 上，定义
\[
\|u\|_{\mathcal X_{\kappa,p}^{\infty}}
=
\sup_{n\ge0}
r_n^p e^{\kappa n}\|u\|_{H^1(J_n)}.
\tag{C.12}
\]
区间只有有限重叠。源空间 \(\mathcal Y_{\kappa,p}^{\infty}\)
使用 \(g=g_0+\partial_rg_1\) 的全局形式源表示，
取
\[
\inf_{g=g_0+\partial_rg_1}
\sup_{n\ge0}r_n^p e^{\kappa n}
\left(\|g_0\|_{L^2(J_n)}+\|g_1\|_{L^2(J_n)}\right).
\tag{C.13}
\]
等价地可用单位块 \(L^2+\partial L^2\) 原子分解；
有限重叠和切断导数由同一图范数支付。
第一块的导数仅对实际外部零迹测试作用，不包含界面 delta。

沿用对**全部** retained 迹的紧 lift
\[
Q_0u=u-\ell\,\operatorname{tr}_Ru,\qquad
\ell b=\eta(r-R)b,\quad \eta(0)=1.
\tag{C.14}
\]
它在本节所用空间上有界，并把输入送入实际零迹形式域。
\(\kappa=\kappa_2(E)>0\) 时，
\(\mathcal X_{\kappa,0}^{\infty}\subset X_0\)，
故这里的 \(V_EQ_0\) 仍是已有实际形式的作用，不需要另选算子延拓。

由 (C.11)，对单位块上的指数权重和位置权重求和，
\[
\boxed{
V_EQ_0:\mathcal X_{\kappa,0}^{\infty}
\longrightarrow\mathcal Y_{\kappa,\alpha}^{\infty}
\quad\text{一致有界}.
}
\tag{C.15}
\]
例如核和中的位置因子满足
\(r_m^{-\alpha/2}\le
C r_n^{-\alpha/2}(1+|n-m|)^{\alpha/2}\)，
余下的
\(e^{-(a/2-\kappa)|n-m|}(1+|n-m|)^{\alpha/2}\)
可求和。这支付了完整非局域相互作用，不要求它为乘法势。

## 临界终端逆与辅助稳定列

将固定保留渠道分为：

- \({\rm o}\)：\(e=e_1<E\)；
- \(2\)：完整能级 \(e=e_2\)，维数 \(d_2\)；
- \({\rm h}\)：所有更高保留能级 \(e\ge e_3\)。

记 \(\mathcal D_{{\rm cr},E}\) 为对角混合逆：
开放块取从无穷远积分的终端逆，\(e_2\) 块也取终端逆，
更高闭块取 Dirichlet 衰减逆。
终端块不附加内边界迹条件。

对 \(e_2\) 块，离开对角的终端核及所需导数满足
\(C_Ie^{\kappa(t-r)}\mathbf1_{\{t\ge r\}}\) 界。
无离心项时，核为
\(-2\mathbf1_{\{t>r\}}\sinh[\kappa(t-r)]/\kappa\)，
对应 \(F_0\mathcal D_{\rm cr}=I\) 的符号。
共轭临界权重后，这个增长正好被源的 \(e^{-\kappa(t-R)}\) 抵消。
于是对 \(p>1\)，关键估计是
\[
\sum_{m\ge n}r_m^{-p}\le C_p r_n^{1-p}.
\tag{C.16}
\]
开放核的振荡在临界权重下额外获得 \(e^{-\kappa(t-r)}\)；
更高闭核则保留至少
\(\kappa_3-\kappa_2>0\) 的指数余量。
因此
\[
\begin{aligned}
P_2\mathcal D_{{\rm cr},E}
&:\mathcal Y_{\kappa,p}^{\infty}
\longrightarrow\mathcal X_{\kappa,p-1}^{\infty},\\
(P_{\rm o}+P_{\rm h})\mathcal D_{{\rm cr},E}
&:\mathcal Y_{\kappa,p}^{\infty}
\longrightarrow\mathcal X_{\kappa,p}^{\infty}.
\end{aligned}
\tag{C.17}
\]
源的导数通过 Green 核分部积分处理；对角项是局部 \(g_1\) 乘子。
源变量的内迹为零。第一条真正损失一幂，不能用非临界逆的常数直接取极限。
增长测试与临界弱源的单位块配对按 \(\sum_n r_n^{-p}<\infty\) 绝对收敛；
先截断测试再取极限，截断导数项趋零，因而所得配对与源表示无关。

令 \(H_2(r,E):\mathbb C^{d_2}\to\mathbb C^m\) 为自由 \(e_2\) 衰减列，
只在完整 \(e_2\) 块非零，归一化为
\[
P_2H_2(r,E)
=e^{-\kappa(r-R)}(I+O(r^{-1})),\qquad
F_0(E)H_2=0.
\tag{C.18}
\]
其有限角动量修正及导数对固定 \(I\) 一致。
定义辅助列
\[
\boxed{
U_2=H_2-\mathcal D_{{\rm cr},E}V_EQ_0U_2 .
}
\tag{C.19}
\]
由 (C.15)–(C.17)，右侧扰动在
\(\mathcal X_{\kappa,0}^{\infty}\) 上的范数为
\(O(R^{1-\alpha})=O(R^{-1/4})\)。
足够远处存在唯一的完整列算子 \(U_2\)。

它满足
\[
F_0U_2+V_EQ_0U_2=0,\qquad
\operatorname{tr}_{R,{\rm h}}U_2=0.
\tag{C.20}
\]
\(U_2\) 是辅助固定点列。因为它一般不为零迹，
(C.20) 不把 \(U_2\) 本身认作实际 \(F_E\) 的齐次解；
实际场要在下面与同一源合成并恢复全部零迹。

再次使用 (C.17)，得到在局部 \(H^1\) 及其点迹意义下
\[
\begin{aligned}
P_2U_2(r,E)
&=e^{-\kappa(r-R)}
\left[I+O(r^{-1})+O(r^{1-\alpha})\right],\\
(P_{\rm o}+P_{\rm h})U_2(r,E)
&=O\left(r^{-\alpha}e^{-\kappa(r-R)}\right).
\end{aligned}
\tag{C.21}
\]
第二行保留了闭尾驱动的开放指数分量；它一般不为零。

定义两个有限迹矩阵
\[
C_2=\operatorname{tr}_{R,2}U_2,\qquad
B_{{\rm o}2}=\operatorname{tr}_{R,{\rm o}}U_2.
\]
则
\[
\boxed{
C_2=I+O(R^{-1})+O(R^{1-\alpha}),\quad
C_2^{-1}\ \text{存在且有界},\quad
B_{{\rm o}2}=O(R^{-\alpha}).
}
\tag{C.22}
\]
全部 \(d_2\) 重数都在 \(C_2\) 和 \(B_{{\rm o}2}\) 中，没有单独挑选一个二聚体态。

## 越过首闭阈值的同源解

令 \(\mathcal D_{>,E}\) 的块选择与临界逆相同：
开放和 \(e_2\) 块取终端逆，其余闭块取 Dirichlet 逆。
现在把它看作真正的指数空间之间的算子：
\[
\mathcal D_{>,E}:
\mathscr Y_{\gamma_1(E)}
\longrightarrow\mathscr X_{\gamma_1(E)}.
\tag{C.23}
\]
\(e_2\) 终端核的增长由
\(\gamma_1-\kappa_2>0\) 支付，更高闭核由
\(\kappa_3-\gamma_1>0\) 支付。
实际相互作用在该权重下的 \(O(R^{-\alpha})\) 小量来自 (C.11)。
由 (C.10) 及 coupling 的径向支撑性质，
(C.8) 的完整源属于 \(\mathscr Y_{\gamma_1(E)}\)；
其 complementary 回馈尾由 \(a>\gamma_1(E)\) 支付。

对 (C.8) 的同一个物理源构造
\[
h_E(c)=
(1+\mathcal D_{>,E}V_EQ_0)^{-1}
\mathcal D_{>,E}j_{R,E}(c).
\tag{C.24}
\]
它存在于 \(\mathscr X_{\gamma_1(E)}\)，并满足
\[
F_0h_E+V_EQ_0h_E=j_{R,E}(c),\qquad
\operatorname{tr}_{R,{\rm h}}h_E=0.
\tag{C.25}
\]
\(h_E\) 的开放迹和 \(e_2\) 迹仍可非零。记
\[
Z_{\rm o}^{>}c=\operatorname{tr}_{R,{\rm o}}h_E(c),\qquad
Z_2^{>}c=\operatorname{tr}_{R,2}h_E(c).
\tag{C.26}
\]

为识别它与前轮构造的关系，固定
\(0<\gamma_-<\inf_I\kappa_2\)，
令 \(f_{<,E}(c)\) 是原混合逆
“开放终端、全部闭块 Dirichlet”
在 \(\mathscr X_{\gamma_-}\) 中构造的辅助解。
其全部闭迹为零，开放迹为 \(Z_{<,R}c\)。
普通 \(X_0\) 上的
\(O(R^{-3/2})\) 收缩仍有效。

设置
\[
\mathcal A_{2,R}c=-C_2^{-1}Z_2^{>}c,\qquad
v_E(c)=h_E(c)+U_2\mathcal A_{2,R}c.
\tag{C.27}
\]
这个组合的 \(e_2\) 迹及更高闭迹全部为零，
且满足同一个辅助方程
\(F_0v_E+V_EQ_0v_E=j_{R,E}(c)\)。
它属于 \(X_0\)，没有振荡开放分支。
因此它解原低率混合逆的同一固定点方程。
普通 \(X_0\) 唯一性给出
\[
\boxed{
f_{<,E}(c)=h_E(c)+U_2\mathcal A_{2,R}c
}
\tag{C.28}
\]
对**全部原核心坐标 \(c\)** 成立。
取开放迹即得到
\[
\boxed{
Z_{<,R}
=Z_{\rm o}^{>}-B_{{\rm o}2}C_2^{-1}Z_2^{>}.
}
\tag{C.29}
\]
这是迹方程的精确 Schur 消元；没有对 \(V_E\) 作有限阶截断。

## 实际场的首闭尾二分

前轮已经证明
\[
T_*(E)c=-S_R(E)Z_{<,R}(E)c,\qquad S_R(E)\ \text{可逆}.
\tag{C.30}
\]
因此当 \(T_*(E)c=0\) 时，
\(f_{<,E}(c)\) 恢复全部零迹，并等于实际
\(f_E(c)=G_E^+j_{R,E}(c)\)。
只有在这个条件下，(C.28) 的系数才被识别为实际场的闭尾系数。

由 (C.21)、(C.24)，完整保留向量具有精确分解
\[
\boxed{
f_E(c)=U_2\mathcal A_{2,R}c+h_E(c),
\qquad h_E(c)\in\mathscr X_{\gamma_1(E)}.
}
\tag{C.31}
\]
局部一阶迹估计进一步给出
\[
\begin{aligned}
&\|P_2f_E(c)(r)-e^{-\kappa(r-R)}\mathcal A_{2,R}c\|\\
&\quad\le
C_I(r^{-1}+r^{1-\alpha})e^{-\kappa(r-R)}
\|\mathcal A_{2,R}c\|
+C_{R,I}e^{-\gamma_1(r-R)}
\|j_{R,E}(c)\|_{\mathscr Y_{\gamma_1}}.
\end{aligned}
\tag{C.32}
\]
故 (C.2) 的极限存在，整个简并子空间的向量极限均被控制。
开放及更高闭块的完整贡献则是
\(U_2\mathcal A_{2,R}c\) 的相应分量加 \(h_E(c)\)，
包括 \(O(r^{-\alpha}e^{-\kappa(r-R)})\) 的强制尾。

这个系数也有直接的实际源配对式。对每个完整 \(e_2\) 渠道，
令 \(h_a^-(r)=e^{-\kappa r}(1+O(r^{-1}))\)，
并令自由实解 \(\phi_a(R)=0,\ \phi_a'(R)=1\)。
Dirichlet Green 恒等式给出
\[
(\mathcal A_{2,R}c)_a
=
\frac{2e^{-\kappa R}}{h_a^-(R)}
\left\langle
\phi_a,\,[j_{R,E}(c)-V_Ef_E(c)]_a
\right\rangle .
\]
增长的 \(\phi_a,\phi_a'\) 与临界弱源的指数抵消，
剩下可求和的 \(r_n^{-\alpha}\)；配对依旧与弱源表示无关。
这里保留完整相干源 \(j-Vf\)，物理提取尾系数则带共同负号。

若 \(\mathcal A_{2,R}c\ne0\)，(C.32) 使临界权重下的
\(P_2f_E(c)\) 趋向非零常向量，因而不属于径向 \(L^2\)。
在实际物理 collar 外，
\[
\mathcal I^*\Psi_{*,E}(c)=-f_E(c),
\tag{C.33}
\]
因为独立补空间项和 \(\mathcal T_E-\mathcal I\) 都在 \(Q_{\rm f}\) 中。
取 \(R_{\rm col}>R\) 包含所选物理 extension 的整个 collar 支撑。
投影与径向权重对易，所以
\[
\|e^{\kappa(\widetilde r-R)}\Psi_{*,E}(c)\|_{\rm phys}
\ge
\|e^{\kappa(r-R)}P_2f_E(c)\|_{L^2(r>R_{\rm col})}=\infty.
\tag{C.34}
\]
这个下界不要求 complementary 重建比首闭尾更小。

对所有 \(\gamma<\kappa\)，(C.31) 给 retained 指数图；
实际 \(\mathcal T_E\) 和 \(R_{\rm f}\) 的分离指数界把它转成完整物理指数矩。
若 \(\mathcal A_{2,R}c=0\)，则 \(f_E(c)=h_E(c)\)，同一重建直接给出
\(\gamma_1(E)>\kappa_2(E)\) 的物理指数矩。这证明 (C.3)。
阈值率以 \(\widetilde r\) 计；改用 \(|X|\) 时需保留二者比较常数。

## 代回实际匹配核

用 (C.29)–(C.30)，原来同一核心的全部出射幅为
\[
\boxed{
T_*(E)c
=-S_R(E)
\left[Z_{\rm o}^{>}c-B_{{\rm o}2}C_2^{-1}Z_2^{>}c\right].
}
\tag{C.35}
\]
因此当前要判定的实际核是
\[
\boxed{
K_*(E)=
\left\{
c:\ A_*(E)c=0,\quad
Z_{\rm o}^{>}c-B_{{\rm o}2}C_2^{-1}Z_2^{>}c=0
\right\}.
}
\tag{C.36}
\]
这里没有额外加入 \(Z_2^{>}c=0\)。
该额外方程只刻画更快衰减的子空间。

具体令
\[
d(c)=Z_{\rm o}^{>}c,\quad
v(c)=B_{{\rm o}2}C_2^{-1}Z_2^{>}c,\quad
W_R=S_R^*S_R>0 .
\]
则完整光学形式为
\[
\|T_*c\|^2
=
\langle d,W_Rd\rangle+\langle v,W_Rv\rangle
-2\operatorname{Re}\langle d,W_Rv\rangle .
\tag{C.37}
\]
真实抵消是 \(d(c)=v(c)\)。
(C.22) 给出的
\(\|v(c)\|\le C_I R^{-\alpha}\|Z_2^{>}c\|\)
只是右侧上界；当前没有 \(d|_{\ker A_*}\) 的下界可与之比较。
实际源和原核心迹随 \(R\) 的传输保持在这些矩阵中，不能固定其中一项后单独把 \(R\) 取大。

在真正本征核上，定义
\[
K_{>,*}(E)=
\{c\in K_*(E):
e^{\gamma_1(E)(\widetilde r-R)}\Psi_{*,E}(c)\in L^2\}.
\]
上述二分给出精确过滤
\[
\boxed{
K_{>,*}=K_*\cap\ker\mathcal A_{2,R}
=K_*\cap\ker Z_2^{>},\qquad
\dim K_*-\dim K_{>,*}
=\operatorname{rank}(\mathcal A_{2,R}|_{K_*})\le d_2.
}
\tag{C.38}
\]
这没有推出 \(\dim K_*\le d_2\)，因为更快衰减核仍可能存在。
对 \(c,d\in\ker T_*\)，首闭尾的完整 Gram 为
\[
\lim_{r\to\infty}e^{2\kappa(r-R)}
\left\langle
P_2\mathcal I^*\Psi_{*,E}(c)(r),
P_2\mathcal I^*\Psi_{*,E}(d)(r)
\right\rangle
=
\langle\mathcal A_{2,R}c,\mathcal A_{2,R}d\rangle .
\tag{C.39}
\]
源列之间的相干项都留在
\((Z_2^{>})^*(C_2^{-1})^*C_2^{-1}Z_2^{>}\) 中。

## 超荷检验及剩余量

首闭衰减尾的径向 Schrödinger 流为零：
其主项给出
\(\operatorname{Im}\langle a_2,-\kappa_2a_2\rangle=0\)，
其余衰减项也没有无穷远通量。
因此 (C.39) 的正尾 Gram 不是辐射宽度，
不能把它加进 (C.5) 的虚部而额外要求 \(a_2=0\)。

在真正满足匹配的本征空间上，原 BFSS 超荷关系是
\(Q_\alpha^2=H_3\)，主符号满足
\(\sigma_\alpha(\xi)^2=|\xi|^2/2\)；
这些是 [实际超荷与核心缺陷][charge]、[超对称辐射矩阵][susy] 使用的同一物理约定。
对径向权重 \(w=e^{\gamma\widetilde r}\)，用有界 Lipschitz 指数截断和实际形式恒等式得到
\[
\|Q_\alpha(w\Psi)\|^2
=E\|w\Psi\|^2+\frac12\||\nabla w|\Psi\|^2.
\]
当 \(w\Psi\in L^2\) 时，截断极限及超荷 Leibniz 规则给出
\[
\boxed{
\|wQ_\alpha\Psi\|
\le
\left[
\sqrt{E+\gamma^2L^2/2}+\gamma L/\sqrt2
\right]\|w\Psi\|.
}
\tag{C.40}
\]
再对 \(Q_\alpha\Psi\) 使用 \(Q_\alpha^2\Psi=E\Psi\)，可知正能本征场具有该指数矩
当且仅当其每一个可逆超荷像具有该指数矩。

所以若真正的 \(K_*\) 中存在 \(\mathcal A_{2,R}c=0\) 的更快衰减态，
其整个超荷轨道仍具有更快衰减。超荷不会自动把它变成辐射态，也没有据此迫使
\(\mathcal A_{2,R}|_{K_*}\) 单射。
这个论证在完整物理超荷轨道上进行；单个普通 Spin(9) 扇区的保守候选空间
\(\ker A_*\) 尚不是本征空间，不能提前施加该 Clifford 结构。

本节新增了实际首闭尾的存在、其完整有限系数、临界指数二分及与原出射方程的精确相干 Schur 关系。
仍未获得 (C.36) 的非零解或平凡核证明。
即使以后逐级消去闭尾并提高所有线性指数率，BFSS 的增长势补空间仍要求单独的无穷远唯一性论证；
“所有正线性指数矩”本身不能替代它。
本节不产生 SU(3) 正点谱上界，且没有运行数值计算。

[feshbach]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/global-exterior-feshbach.md
[charge]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/core-radiation-normal-diagnostic.md
[susy]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/supersymmetric-radiation-matrix.md

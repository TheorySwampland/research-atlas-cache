# 三占据旋转井与增长核心的准模

续于 cache b8fd9229d5877bceaadcf6494bea422f1cfc321a。目标仍是 SU(3) 无界正点谱。本节检验 [原逃逸框架](escape-framework.md) (F.4) 的一个实质关口：在包含整个 occupied 区的增长核心上，能否有全扇区统一的固定多项式吸收逆界。

**结果。** 完整中性三占据快带具有标量主势“三条边长之和”。在空间旋转类型 \(\lambda_k=(k,k,0,0)\) 的高权极限，这个势和完整离心项形成严格非退化形状井。保留全部带内简并并递推完整带外修正后，对任意指定有限阶都能构造原物理 Hamiltonian 的紧支撑准模。因此，只要吸收在下述 \(\rho/E\approx2/9\) 的 regular tube 上为零，原先要求的全扇区统一多项式吸收逆界就不成立。

**没有得到的结论。** 这些向量是任意精度准模，没有被识别为本征态。没有给出原实际匹配共同核的非零向量，也没有排除它。快带间在同一点的间隙不是全算子的能隙；全部开放渠道仍然存在，实际泄漏可以小于任意固定幂而非精确为零。

## 1. 定量陈述

记
\[
j=\frac{\sqrt6}{27},\qquad
\epsilon_k=\frac jk,\qquad
L_k=\epsilon_k^{-2/3},\qquad
\lambda_k=(k,k,0,0).
\tag{W.1}
\]
令 \(\rho(X)^2=\sum_I\operatorname{Tr}X_I^2\)，沿用题面 \(H_3\) 的归一化和自伴闭包。

**准模命题。** 对任意整数 \(m\ge1\) 和充分小的固定 \(\delta>0\)，存在常数 \(C_m\)，使所有充分大的整数 \(k\) 都有
\[
\begin{gathered}
\Psi_{k,m}\in[C_c^\infty(\mathbb R^{72})\otimes\mathscr F_3]^{SU(3)},
\qquad \|\Psi_{k,m}\|=1,\\
\Psi_{k,m}\ \text{属于普通 Spin(9) 类型 }\lambda_k,\\
e_{k,m}=1+O_m(\epsilon_k),\qquad E_{k,m}=L_ke_{k,m},\\
\boxed{\|(H_3-E_{k,m})\Psi_{k,m}\|
\le C_m L_k\epsilon_k^m,}\\
\operatorname{supp}\Psi_{k,m}
\subset\left\{\,\left|\frac{\rho}{L_k}-\frac29\right|<\delta\,\right\}.
\end{gathered}
\tag{W.2}
\]
支撑还位于一个 regular commuting tube 内：三个 pair 长度均接近 \(2L_k/9\)，离任何 binary collision 有固定比例距离。快模横向宽度为 \(L_k^{-1/2}\) 乘一个缓慢增长的 cutoff；支撑并非放在精确交换层上。

阶数 \(m\) 固定后才令 \(k\to\infty\)，常数可以依赖 \(m\)。后面的吸收逆反例只需要这一量词顺序，不需要收敛的无限正常形或关于 \(m\) 的统一常数。亦可选择对角子列取得一条超出所有固定幂精度的准模序列。

这里的空间旋转标签随 \(E\) 增长，\(k\asymp E^{3/2}\)。它检验的是原路线为完成 #69 而要求的全扇区核心估计，不声称已计算原固定 \((9,9,9,0),C+,\mathrm{even}\) 诊断窗的匹配核，也没有把阈值附近的例外删去。

本节先证明 (W.2)，再给出它对吸收框架的准确后果。

## 2. 实际尺度与孤立的完整中性带

使用主仓 [high-energy occupation comparison](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/high-energy-occupation-comparison.md) 的物理尺度
\[
X=L b+L^{-1/2}t=L(b+\epsilon t),
\qquad \epsilon=L^{-3/2}.
\tag{W.3}
\]
\(b=(b^1,b^2,b^3)\) 是有序、去中心的三个 \(\mathbb R^9\) 向量，\(\sum_a b^a=0\)。\(t\) 是 regular commuting 流形的 48 维实法向快变量。SU(3) 规范重构、残余 \(T^2\) 约束、Weyl 识别和完整费米空间均保留。

该来源的精确快平方为
\[
H_f(b)=\sum_{a<b}\omega_{ab}(b)\mathcal N_{ab},
\qquad \omega_{ab}=|b^a-b^b|.
\tag{W.4}
\]
它作用于完整残余 \(T^2\)-neutral 纤维；不要求每根分别中性。Cartan Clifford 因子仍在纤维中。

沿有向根 \(12,23,31\)，令 \(N_e\) 为 particle/hole 总占据，\(q_e\) 为带符号的根电荷数。每个 Bose 或 Fermi 创建算子贡献一个占据和一个 \(\pm1\) 电荷，填充真空的 Cartan 电荷为零。因此
\[
q_e\equiv N_e\pmod2,\qquad |q_e|\le N_e.
\tag{W.5}
\]
总 \(T^2\) 中性给出 \(q_{12}=q_{23}=q_{31}\)。如果
\(\mathcal N=N_{12}+N_{23}+N_{31}=3\)，三个 \(N_e\) 必须同奇偶；总和为奇数便迫使
\[
\boxed{(N_{12},N_{23},N_{31})=(1,1,1),\qquad q_e=\pm1.}
\tag{W.6}
\]
这也直接证明该带非空：三个同向根上的纯玻色创建算子的乘积就是非零中性向量。

记 \(\Pi_3(b)\) 为完整中性 \(\mathcal N=3\) 投影，包含两种 circulation、全部 Bose/Fermi 装饰和 Cartan Clifford 因子。由 (W.6)，
\[
\boxed{H_f(b)\Pi_3(b)=W_\triangle(b)\Pi_3(b),\qquad
W_\triangle=\omega_{12}+\omega_{23}+\omega_{31}.}
\tag{W.7}
\]
不是从一个简并带中另挑有利标量分支，而是整个该带具有同一个主本征值。

在三条边都属于 \([(1-\eta)r_0,(1+\eta)r_0]\) 的邻域，取 \(0<\eta<1/14\)。\(\mathcal N\le2\) 的谱至多为 \(2(1+\eta)r_0\)，\(\mathcal N\ge4\) 的谱至少为 \(4(1-\eta)r_0\)，而 (W.7) 介于 \(3(1-\eta)r_0\) 与 \(3(1+\eta)r_0\)。故
\[
\operatorname{dist}\bigl(W_\triangle,
\sigma(H_f|_{1-\Pi_3})\bigr)\ge r_0/2.
\tag{W.8}
\]
这是全快补空间的间隙，不是截断后矩阵的间隙。定义完整纤维约化逆
\[
R_3(b)=(1-\Pi_3)(H_f-W_\triangle)^{-1}(1-\Pi_3).
\tag{W.9}
\]
它在该邻域光滑且一致有界。它不是原父算子在实能量的 resolvent，不需要先排除父本征极点。

## 3. 完整角动量约束产生的形状井

采用正交 Jacobi 坐标
\[
b^1=\frac{x}{\sqrt2}+\frac{y}{\sqrt6},\qquad
b^2=-\frac{x}{\sqrt2}+\frac{y}{\sqrt6},\qquad
b^3=-\frac{2y}{\sqrt6}.
\tag{W.10}
\]
令 \(Q=(x,y)\in\mathbb R^{9\times2}\)，\(G=Q^TQ>0\)。则
\[
W_\triangle(G)
=\sqrt{2G_{11}}
+\sqrt{\frac{G_{11}+3G_{22}-2\sqrt3G_{12}}2}
+\sqrt{\frac{G_{11}+3G_{22}+2\sqrt3G_{12}}2}.
\tag{W.11}
\]

固定完整空间角动量
\[
J=QP^T-PQ^T=jJ_0,
\tag{W.12}
\]
其中 \(J_0\) 在一个四维空间 \(\mathcal W\) 上为正交复结构，在其正交补上为零。这是两个相等非零旋转作用量，不是只固定两个互相对易的矩阵分量。

**约束动能。** (W.12) 迫使 \(Q,P\) 的列均在 \(\mathcal W\) 内，且 \(\operatorname{im}Q\) 是 \(J_0\)-Lagrangian 平面。给定 \(Q\)，动能最小的解是
\[
P_{\min}=-jJ_0QG^{-1},\qquad
\boxed{\min_{P:\,QP^T-PQ^T=J}\frac12\operatorname{tr}P^TP
=\frac{j^2}{2}\operatorname{tr}G^{-1}.}
\tag{W.13}
\]
先由 \(\operatorname{rank}J=4\) 得 \(\operatorname{rank}[Q\ P]=4\) 和 \(\operatorname{im}J=\operatorname{span}(Q,P)\)，故这些列全部在 \(\mathcal W\) 内。\(J_0\) 在 \((\operatorname{im}Q)^\perp\cap\mathcal W\) 上的压缩为零；结合 \(J_0^2=-I\) 即得 Lagrangian 条件。再取 \(\operatorname{im}Q\) 的正交框架 \(U\)，使
\((U,J_0U)\) 为 \(\mathcal W\) 的框架。角动量的交叉块唯一确定 \(P\) 的 \(J_0U\) 分量；其 \(U\) 分量只允许一个对称形状动量，动能另加非负平方。固定 \(J\) 的稳定群 \(U(2)\) 消去 Lagrangian 平面的取向后，剩余全部配置形状正是三个 \(G\) 坐标。因而 (W.13) 没有冻结额外形状方向。

完整 amended potential 为
\[
\mathcal U_j(G)=W_\triangle(G)+\frac{j^2}{2}\operatorname{tr}G^{-1}.
\tag{W.14}
\]
写
\[
G=gI+
\begin{pmatrix}u+v&w\\w&u-v\end{pmatrix},
\qquad r=\sqrt{2g}.
\]
平衡条件及完整二次展开为
\[
\frac{j^2}{g^2}=\frac3r,\qquad
\mathcal U_j(G)
=\frac92r+\frac{9}{2r^3}u^2
+\frac{21}{4r^3}(v^2+w^2)+O(|(u,v,w)|^3).
\tag{W.15}
\]
所有三个形状方向都严格正。取
\[
r_0=\frac29,\qquad G_0=\frac{2}{81}I,\qquad j^2=\frac2{243},
\tag{W.16}
\]
则 \(\mathcal U_j(G_0)=1\)。其中快带能量为 \(2/3\)，离心能量为 \(1/3\)，且 \(|b|=\sqrt{\operatorname{tr}G_0}=2/9\)。

还可直接验证这个形状极小值是全局的。设三边为 \(a,b,c\)，周长 \(P=a+b+c\)，面积为 \(\mathcal A\)，则
\[
\operatorname{tr}G=\frac{a^2+b^2+c^2}{3},\qquad
\det G=\frac{4\mathcal A^2}{3},\qquad
P^2\operatorname{tr}G^{-1}
=\frac{P^2(a^2+b^2+c^2)}{4\mathcal A^2}\ge36.
\tag{W.17}
\]
使用 \(a^2+b^2+c^2\ge P^2/3\) 和
\(\mathcal A\le P^2/(12\sqrt3)\)，等号仅在等边成立。沿 \(G\mapsto sG\) 最小化后，
\[
\min_{s>0}\mathcal U_j(sG)
=\frac32\bigl(j^2P^2\operatorname{tr}G^{-1}\bigr)^{1/3}.
\tag{W.18}
\]
不过后面的完整快带构造只在 (W.8) 的邻域使用，不把该局部带隙延拓到全部形状空间。

## 4. 精确高权量子约化

本节不用“同时固定完整 \(J\) 的全部矩阵元”进行量子化，而是限制到真正的 Spin(9) isotype \(\lambda_k\)。

### 4.1 标量部分的精确公式

取互正交复零向量 \(\ell_1=e_1+ie_2,\ell_2=e_3+ie_4\)，令
\[
D(Q)=(\ell_1\cdot x)(\ell_2\cdot y)
-(\ell_2\cdot x)(\ell_1\cdot y).
\tag{W.19}
\]
\(D^k\) 是普通类型 \((k,k,0,0)\) 的联合 harmonic 最高权向量；右侧 \(GL(2)\) 作用为 \(\det^k\)。

定义 \(\Delta_G^{(d)}\) 为 \(\Delta_Q\) 在 \(f(Q^TQ)\) 上诱导的形状算子。它关于
\((\det G)^{(d-3)/2}dG\) 对称。零向量条件和右侧 Euler 恒等式直接给出
\[
\Delta_Q[D^kf(G)]
=D^k\Delta_G^{(9+2k)}f(G).
\tag{W.20}
\]
具体而言，\(D^k\) 的全部联合二阶迹为零，交叉导数贡献恰为
\(4k(\partial_{G_{11}}+\partial_{G_{22}})f\)，即维数参数增加 \(2k\)。

角向积分中的 \(|D^k|^2\) 给出 \((\det G)^k\)。经
\(f=(\det G)^{-k/2}v\) 共轭回固定测度
\((\det G)^3dG\)，得到精确算子
\[
\boxed{
-\frac{\epsilon^2}{2}\Delta_G^{(9)}
+\frac{\epsilon^2 k(k+6)}2\operatorname{tr}G^{-1}
+W_\triangle(G).
}
\tag{W.21}
\]
因此 \(\epsilon k=j\) 时的主势正是 (W.14)，而非一个仅凭类比选出的离心项。

### 4.2 完整快带的有限重数与主离心矩阵

完整 \(\Pi_3\) 纤维在固定有向二平面的稳定群 Spin(7) 下只有有限多个类型。对一个整数类型 \(\tau=(a,b,c)\)，两次精确 interlacing
\[
\operatorname{Spin}(9)\downarrow\operatorname{Spin}(8)
\downarrow\operatorname{Spin}(7)
\]
给出
\[
V_{\lambda_k}\downarrow\operatorname{Spin}(8)
\supset V_{(k,\ell,0,0)},\qquad
\tau\subset V_{(k,\ell,0,0)}
\Longleftrightarrow c=0,\ b\le\ell\le a\le k.
\tag{W.22}
\]
故当 \(k\) 大于固定纤维权界后，相关重数为 \(a-b+1\)，不随 \(k\) 增长。与完整有限快带耦合后的形状纤维秩因而最终固定。半整数稳定群类型在该整数父类型中自动没有分量，并未被误当成可独立删除的动力学渠道。

主离心矩阵的统一性可以直接由 Casimir 核查。在正交框架 \(e_1,e_2\) 张成的配置平面上，记 \(M_{ij}\) 为父表示旋转生成元。其 Casimir 为
\[
C_9(\lambda_k)=2k^2+12k,\qquad
C_8(k,\ell,0,0)=k^2+6k+\ell(\ell+4).
\tag{W.23}
\]
在固定 \(\tau\) 块中，\(\ell\) 有统一界。面内任一方向的 Spin(8) 稳定子因此满足
\[
C_8(v)=k^2+6k+O_\tau(1).
\]
再用
\[
M_{12}^2=C_9-C_8(e_1)-C_8(e_2)+C_7
\tag{W.24}
\]
得 \(M_{12}=O_\tau(1)\)。对
\(K_{ij}=\frac12\sum_{\alpha=3}^9
(M_{i\alpha}M_{j\alpha}+M_{j\alpha}M_{i\alpha})\)
极化，得到
\[
K_{ij}=(k^2+6k)\delta_{ij}I+O_\tau(1).
\tag{W.25}
\]
全部余量在这个稳定的有限重数空间上取算子范数。

移动快框架的旋转生成元和 Berry 系数在固定占据图上有统一界。它们与父角生成元的交叉项至多为 \(O(k)\)，乘 \(\epsilon^2\) 后是 \(O(\epsilon)\)。形状导数的连接项在有界半经典动量图上亦为 \(O(\epsilon)\)。因此，保留完整简并后的主形状符号为
\[
\boxed{
p_j(G,\Xi)
=\left(2\operatorname{tr}(G\Xi^2)+\mathcal U_j(G)\right)I.
}
\tag{W.26}
\]
这里用 \(df=\operatorname{tr}(\Xi\,dG)\) 定义对称形状余动量。式 (W.23)–(W.25) 也说明矩形权位于 Weyl 壁上不会引入未经控制的新主阶矩阵。

### 4.3 非零物理类型与 Weyl 识别

该有限形状纤维确实非零。可在每根上取一个平面内、垂直于根向量的玻色极化，组成同向 circulation 的三创建态。Spin(7) 固定这些极化；快费米填充真空也是其 singlet。Cartan Clifford 模块为两份
\(\mathscr S=44\oplus84\oplus128\) 的张量积，包含 Spin(9) singlet。因此完整快带含稳定群 singlet，而 (W.22) 对 \(\tau=0\) 给出一个 \(\lambda_k\) 分量。

残余 Weyl 群是 \(S_3\)，在完整中性纤维及父类型重数上是真正的有限群作用。其识别不能用一个可能相消的平均略过。取 \(G_0\) 周围的小不变球，以不变连接沿径向平凡化纤维后，Weyl 作用成为一个固定有限维表示。形状偏离中的无迹部分 \((v,w)\) 携带忠实的二维标准表示；其多项式分别在次数 \(0,1,3\) 包含 trivial、standard、sign。故对纤维中任一非零 Weyl 不可约分量，都可取次数至多三的形状多项式与其配成 singlet。

这样构造的 Gaussian 井测试在正确 Weyl 空间中非零，形状宽度仍为 \(O(\sqrt\epsilon)\)，能量增加仍为 \(O(\epsilon)\)。这些多项式只依赖 \(G\)，不改变父 Spin(9) 类型。下文的辅助本征问题直接限制到这个非零物理 Weyl 空间，所有修正保持该空间。

## 5. 从实际算子到任意指定阶的完整带修正

仅有主仓的 \(O(\epsilon)\) 形式比较不足以证明 (W.2)。本节补上所需的任意固定阶算子残差。使用的是孤立的完整 \(\Pi_3\)，没有逐个分裂其简并。

[Panati–Spohn–Teufel, Space-Adiabatic Perturbation Theory](https://arxiv.org/pdf/math-ph/0201055) 提供这类递推的标准结构；其 §4.5 明确指出无界快算子及高动量需要另行处理。下述有限 Hermite 图和紧慢相空间论证用于支付本题这两点，不把有界算子版本的主定理直接套到 BFSS。

### 5.1 全局物理管及余项图

在 regular commuting 流形的一个紧形状邻域上取等变法向管。其紧角向轨道保留，规范方向通过实际关联丛重构；残余 \(T^2\) 中性和 \(S_3\) 识别始终实施。在该管内进行精确密度酉共轭，并选择对物理紧群不变的丛连接。

缩放后的实际算子记为 \(\mathscr H_\epsilon=H_3/L\)。在慢半经典动量 \(\xi=\epsilon p_b\) 有界的图上，它的首符号为
\[
h_0(b,\xi)=\frac12|\xi|^2I+H_f(b).
\tag{W.27}
\]
这可由主仓精确 charge 公式
\[
\mathcal Q_{v,\epsilon}
=E_v+\epsilon D_v^{\rm C}+\epsilon A_v
+\epsilon^2B_v\cdot p_b
\]
平方核对；该公式明确允许 \(\epsilon p_b=O(1)\)，因而覆盖当前 \(k\asymp\epsilon^{-1}\)。

也可直接从法向管验证各阶结构：
\[
L^{-1}U(X)=\epsilon^{-2}U(b+\epsilon t),\qquad
L^{-1}V_F(X)=V_F(b)+\epsilon V_F(t).
\tag{W.28}
\]
在交换流形上 \(U=dU=0\)。度规、密度及连接在管内光滑，任一固定 Taylor 阶的系数都是快变量 \(t,\partial_t\) 的有限多项式，以及慢变量和 \(\xi\) 的光滑系数。因此
\[
\mathscr H_\epsilon
=\operatorname{Op}_\epsilon
\left(h_0+\epsilon h_1+\cdots+\epsilon^N h_N\right)
+\epsilon^{N+1}\mathscr R_N
\tag{W.29}
\]
在快加权半经典图上具有真正 \(L^2\) 余项估计。具体地，在有限个局部平凡化中取
\[
\mathfrak q_{s,r}(u)=
\sum_{|\alpha|\le s,\,|\gamma|+|\delta|\le r}
\|t^\gamma\partial_t^\delta(\epsilon\nabla_b)^\alpha u\|.
\tag{W.29a}
\]
对每个固定 \(N\)，存在有限 \(s_N,r_N\)，使实际 Taylor 余项的范数被
\(C_N\epsilon^{N+1}\mathfrak q_{s_N,r_N}(u)\) 控制，输入须支撑于 \(\epsilon|t|<c\)。因为每个余项只多出有限个快权和有限个慢导数，这一结论并不要求一般输入逐点处于同一个有限 Hermite 层。不同平凡化的图范数在紧基底上等价。

后面的列将取有限阶微分实现，其输出确实由有限 Hermite jets 组成；它们的所有 \(\mathfrak q_{s,r}\) 均由输入的有限个慢半经典 Sobolev 范数控制。快频率在当前紧基底上有统一正下界，故这些有限 jets 及其参数导数具有统一 Schwartz 界。在 \(\epsilon|t|<c\) 内度规逆和系数有统一界，不必把快多项式权粗替换成 cutoff 半径而损失 \(\epsilon\) 幂。取 \(\chi(\epsilon^\beta|t|)\)，\(0<\beta<1\)，截断尾部给出任意幂小量，包括被实际二阶算子微分后的误差：例如在尾部用任意大的快权，得到 \(\epsilon^{\beta R}\mathfrak q_{s,r+R}\)，再令固定 \(R\) 足够大。

连接和 Taylor 系数是全局丛对象；有限坐标覆盖只用于估计。这一点避免把独立局部列乘分区后留下未经处理的一阶源。

### 5.2 完整带外递推

令 \(\#\) 为该丛上的半经典符号乘积。从 \(\pi_0=\Pi_3\) 开始，逐阶构造 Hermitian 符号
\[
\pi^{[N]}=\pi_0+\epsilon\pi_1+\cdots+\epsilon^N\pi_N,
\qquad
\pi^{[N]}\#\pi^{[N]}-\pi^{[N]}=O(\epsilon^{N+1}),
\]
\[
[h,\pi^{[N]}]_\#=O(\epsilon^{N+1}).
\tag{W.30}
\]
这是可以在本题的有限 Hermite 图中封闭的代数递推。具体地，设前 \(q-1\) 阶已完成，第 \(q\) 阶 idempotence defect 为 \(d_q\)。对角修正是
\[
(\pi_q)_{\rm diag}
=-\pi_0d_q\pi_0+(1-\pi_0)d_q(1-\pi_0).
\tag{W.31}
\]
加此项后，令剩余第 \(q\) 阶 commutator defect 为 \(c_q\)。低阶恒等式保证其对角块为零。带外块由
\[
(1-\pi_0)\pi_q\pi_0
=-R_3(1-\pi_0)c_q\pi_0,
\qquad
\pi_0\pi_q(1-\pi_0)
=\bigl((1-\pi_0)\pi_q\pi_0\bigr)^*
\tag{W.32}
\]
决定。因为 \(h_0\) 的动量项是标量，Sylvester 分母恰为 \(H_f-W_\triangle\)，即 (W.9)。

参数微分和每个 \(h_q\) 只把有限 Hermite 层提高有限次；(W.9) 在这些层上只作具有统一分母的谱除法，保持有限层。由归纳，每个 \(\pi_q\) 都是光滑有限 Hermite-rank 核，全部所需快权、慢导数和复合词均有统一界。所有 Bose/Fermi 分量和虚返回都包含在 (W.31)–(W.32)，没有把它们替换成对角期望。

**有限阶微分实现。** 实际 \(h_q\) 关于慢动量 \(\xi\) 是有限多项式，\(R_3\) 与 \(\xi\) 无关。每一指定阶的 \(\#\) 乘积只用有限次动量微分，故上述递推、下面的近恒等酉变换和有限 Gram 修正均保持有限多项式性质。因此每个固定 \(N\) 可把列及未截断的有效算子实现为全局不变连接上的有限阶微分算子；列不作慢动量截断。这同时避免了把“有限秩符号”误认成一般伪微分算子的逐点有限层输出，也使列严格保持慢支撑。

具体可在原有限秩丛 \(\operatorname{Ran}\Pi_3\) 上令
\[
a=\pi_0\#\pi^{[N]}\#\pi_0=I+O(\epsilon),\qquad
j=\pi^{[N]}\#\pi_0\#a_{\#}^{-1/2},\qquad
k=j^*\#h\#j,
\tag{W.32a}
\]
其中逆平方根和全部乘积只保留指定有限阶。由 (W.30) 得 \(j^*\#j=I+O(\epsilon^{N+1})\)、\(j\#j^*=\pi^{[N]}+O(\epsilon^{N+1})\) 及相应 intertwining 恒等式。以对称排序实现为有限阶微分列 \(\mathcal J_\epsilon^{[N]}\) 和 Hermitian 有效表达式 \(K_\epsilon^{[N]}\)，在上述图上有
\[
\begin{aligned}
(\mathcal J_\epsilon^{[N]})^*\mathcal J_\epsilon^{[N]}
&=I+O(\epsilon^{N+1}),\\
\|(\mathscr H_\epsilon\mathcal J_\epsilon^{[N]}
-\mathcal J_\epsilon^{[N]}K_\epsilon^{[N]})f\|
&\le C_N\epsilon^{N+1}
\sum_{|\alpha|\le s_N}\|(\epsilon\nabla_b)^\alpha f\|.
\end{aligned}
\tag{W.33}
\]
所有构造均由实际 \(h_q,\Pi_3,R_3\) 及不变连接确定，故在坐标重叠上兼容并保持 SU(3)、Spin(9)、宇称及 Weyl 作用。没有额外 chart 源留在 (W.33) 之外。

这里的近等距性和误差都指上述图上的估计，不是任意高慢频率上的一致 \(L^2\) 算子范数界。未截断 \(K_\epsilon^{[N]}\) 是对称的有限阶微分表达式；下节只对构造辅助低谱问题的延拓作高动量对称截断。实际列和实际残差仍用该微分表达式，并由辅助本征场的高动量椭圆小量支付两者差别。不需要在任意高动量上把有限阶截断声明为二阶自伴算子，也不需要对整个无界快补空间作相对有界性断言。

## 6. 完整简并井的本征场及物理重构

固定所需阶 \(N\)，再限制到 \(\lambda_k\) 和正确 Weyl 空间。第 4 节把参考带化为固定秩形状丛。在 \(G_0\) 的一个小球上，结合 (W.26) 和 (W.33)，其算子具有标量主部
\[
K_{\epsilon,k}^{[N]}
=-\frac{\epsilon^2}{2}\Delta_G^{(9)}I
+\mathcal U_j(G)I+\epsilon B_{\epsilon,k}^{[N]},
\qquad \epsilon k=j.
\tag{W.34}
\]
这里 \(B_{\epsilon,k}^{[N]}\) 在指定紧动量图上有各阶统一符号界，包含全部矩阵 Berry、Yukawa、带内相干项及带外返回。无需假设它可对角化，也不要求其矩阵条目有关于 \(1/k\) 的完整渐近级数。

这个一致性可以在本题直接支付，不能仅由全慢相空间图界声称“限制到表示后自动成立”。固定 \(N\) 时，上一节只有有限个协变微分词；在 \(SO(9)/SO(7)\) 的移动框架中，它们成为有限和
\[
a_{\alpha,\nu}(G)
(\epsilon D_G)^\alpha
(\epsilon\,d\rho_k(M))^{\nu}.
\tag{W.34a}
\]
所见的快 Hermite 层及稳定群类型集合均有限，允许依赖 \(N\)。在固定二平面中取平滑形状截面 \(Q(G)\)，父表示使用与 \(G\) 无关的正交模型；只对快带作 Spin(7) 等变径向平凡化，其参数导数由有限快图控制且与 \(k\) 无关。通过 (W.22)，对应的重数空间最终稳定，因而这个选择不会引入隐藏的高权基底导数。全表示上每个生成元满足 \(\|d\rho_k(M)\|\le Ck\)，故 \(\epsilon k=j\) 控制每一个固定词及其全部所需形状导数。主阶项再由 (W.23)–(W.25) 提取，余下确为 \(\epsilon B\)。在形状动量作紧截断后，所有指定阶符号半范数均独立于 \(k\)。这不需要在矩形权所在 Weyl 壁上调用另一个未验证的一般约化定理。

把 (W.34) 在井外延拓为一个自伴辅助矩阵算子：形状主势只在较大球外抬高；以实对称量化截断矩阵余项的高形状动量，使余项为一致有界的零阶算子；主二阶动能保留。延拓保持 Weyl 作用，在井的一个固定相空间邻域内与未截断表达式一致，在较大形状球外满足主能量严格大于 \(1+c\)。可在一个紧形状流形上延拓度规、纤维和抬高势，取得紧预解式。

第 4.3 节的物理 Gaussian–多项式测试给出 min–max 上界 \(1+C_N\epsilon\)；标量主井和矩阵余项的下界给出 \(1-C_N\epsilon\)。因此该辅助算子在正确物理空间有真实归一化低能本征场
\[
K_{\epsilon,k}^{\rm aux}f_{\epsilon,k}
=e_{\epsilon,k}f_{\epsilon,k},\qquad
e_{\epsilon,k}=1+O_N(\epsilon).
\tag{W.35}
\]
这是辅助算子的本征场，而非原 \(H_3\) 的本征态。

其半经典微支撑只能落在
\[
\{(G,\Xi):p_j(G,\Xi)=1\}=\{(G_0,0)\}.
\tag{W.36}
\]
完整理由是：在任一与该点保持固定距离的区域，
\(p_j-e_{\epsilon,k}\) 一致可逆；有限秩半经典椭圆 parametrix 逐阶迭代给出 \(O(\epsilon^M)\) 对每个 \(M\)，并同时控制任意固定阶半经典导数。高动量区域由一致二阶椭圆性处理。参数 \(k\) 不使这些常数失控，因为秩最终固定、\(\epsilon k=j\) 且余项符号界一致。

上述椭圆定位还给出所有指定阶的全局半经典 Sobolev 界。因此未截断 \(K_{\epsilon,k}^{[N]}\) 与辅助算子的差，虽可有较高的有限微分阶，其符号支持避开井的微支撑，作用于 \(f_{\epsilon,k}\) 后在任意固定图中均为 \(O(\epsilon^\infty)\)。这明确支付了高动量截断，未把两个不同算子的本征方程混用。

形状图也确实控制 (W.33) 中的整个慢图。把父表示的一个单位磁向量与重数场按角向 \(L^2\) 规范作等距提升，记该提升为 \(\mathcal E_k\)，则在紧形状邻域上
\[
\sum_{|\alpha|\le s}\|(\epsilon\nabla_b)^\alpha\mathcal E_k f\|
\le C_s\sum_{|\beta|\le s}\|(\epsilon\nabla_G)^\beta f\|.
\tag{W.36a}
\]
这是 (W.34a) 的同一有限词估计：角导数给出 \(\epsilon d\rho_k(M)=O(1)\)，移动快框架的导数在指定有限图中一致有界。没有把仅有的形状正则性直接冒充为全慢变量正则性。

给 \(f_{\epsilon,k}\) 乘一个支撑于实际井邻域、在更小邻域等于一的 Weyl 不变形状 cutoff；其与未截断有限阶 \(K\) 的全部交换子源也由井外椭圆小量控制。再代入 (W.33)。有限阶微分列严格保持这一慢支撑，故没有未处理的伪微分长尾。最后加快 cutoff，并作精确密度与规范重构，得到真实紧支撑物理向量。快 cutoff 的实际 Hamiltonian 源由 (W.29a) 的任意固定高权界支付。列的近等距性保证范数为 \(1+o(1)\)，标量归一化后仍有
\[
\|(\mathscr H_\epsilon-e_{\epsilon,k})\Psi_{\epsilon,k}^{[N]}\|
\le C_N\epsilon^{N+1}.
\tag{W.37}
\]
全部 cutoff 可取对 Spin(9)、Weyl 和规范群不变，故父类型严格保留。若需要固定颜色共轭号，可在辅助问题中进一步按该对称性分块，并取有上述低能测试的非零块；有限个符号允许取子列固定。

快变量在 \(|t|\lesssim\epsilon^{-\beta}\) 的支撑给出
\[
\frac{\rho(X)}L=|b+\epsilon t|
=|b|+o(1).
\tag{W.38}
\]
把形状球先选得充分小，(W.16) 和 (W.38) 给出 (W.2) 的支撑。乘回 \(L\)，并把构造阶取为所需 \(m\) 以上，即证明 (W.2)。

这条证明只用任意指定的有限递推阶。没有把主仓已有二阶近似直接改称全阶，也没有假设 Berry 输运的某个特殊本征相位消失；整个有限矩阵井的低谱已包含它。

## 7. 对所选增长核心吸收界的反例

在每个准模能量 \(E=E_{k,m}\) 上，用原框架的核心缩放
\[
X=E^{1/4}x,\qquad h=E^{-3/4},\qquad
\mathcal D_E^*(H_3-E)\mathcal D_E=E(P_h-1).
\tag{W.39}
\]
因为 \(E=L_ke_{k,m}\)，有
\[
h^2=\epsilon_k e_{k,m}^{-3/2}.
\tag{W.40}
\]
令 \(u_{k,m}\) 是对应的归一化缩放向量，则
\[
\|(P_h-1)u_{k,m}\|\le C_m h^{2m},
\qquad
h|x|\in
\left(\frac{2/9-\delta}{e_{k,m}},
\frac{2/9+\delta}{e_{k,m}}\right)
\ \text{在其支撑上}.
\tag{W.41}
\]

考虑任何非负吸收乘子 \(W_h\)，只要求它在这条准模支撑管上为零。例如
\[
W_h=0\quad\text{在 }|x|\le A/h,\qquad A>2/9
\tag{W.42}
\]
就满足条件，只需先取 \(\delta<A-2/9\)，再令 \(k\) 足够大。这包括原真空端起点取充分大常数的物理接口 \(R(E)=AE\)。

如果 \(P_h-1-iW_h\) 的逆存在，(W.41) 给出
\[
\boxed{\|(P_h-1-iW_h)^{-1}\|\ge c_m h^{-2m}}
\tag{W.43}
\]
沿该序列成立；若逆不存在，原假设的上界已失败。

假设原框架 (F.4) 存在某个固定 \(N_0,C\)，对所有充分小 \(h\) 满足
\(\|(P_h-1-iW_h)^{-1}\|\le Ch^{-N_0}\)。选择
\(2m>N_0\)，再令 \(k\to\infty\)，即与 (W.43) 矛盾。因此
\[
\boxed{\text{包含该 occupied 井的全扇区增长核心，不具有统一固定多项式吸收逆界。}}
\tag{W.44}
\]

该结论不声称所有满足某个未指定常数 \(R(E)\gtrsim E\) 的吸收布局都失败；准确条件是吸收在上述井上为零。把吸收移入井内会改变原拼接布局，必须另行处理这整个 occupied 区到实际真空端的传播，不能继续沿用仅在外端有效的定理。

## 8. 对原命题和下一框架的影响

上一轮的 [局部乘法约化分类](yukawa-reduction.md) 与这里相容。这里使用的是依赖半经典动量和能量尺度的近约化列，残差为任意指定高阶；它不是与 \(H_3\) 精确对易的局部乘法投影。

更关键的是，(W.8) 只在相同慢相空间点上分隔快本征值。不同快带配上不同慢动量仍可有同一个总能量。真空、激发二聚体以及其他允许渠道没有消失。构造把它们对井态的虚返回逐阶保留进有效算子，实际出射振幅仍可能是超出所有固定幂展开的小量。

因此 (W.44) 否决了当前路线中一个此前仅列为未知的充分关口。继续提高远端展开阶数，不能修复这一核心上界。下一种能完成 #69 否定的框架必须允许这种超多项式长寿命，再判定真实辐射幅是否严格非零；或者直接证明精确共同核为空，而不要求如此强的逆范数上界。

一个具体的新诊断对象是本节的完整三占据井：保留整个矩形类型重数及所有物理渠道，研究其超出有限阶展开的共同出射矩阵。其宽度非零、宽度的秩和是否可能存在精确零方向均未在本节证明。准模本身也不能作为原 #69 的肯定答案。

**结算：** 新增完整中性三占据孤立带、完整 rank-four 角动量下的严格形状井、真实高权量子约化、任意指定阶的完整物理准模，以及 (W.44) 对所选增长核心多项式估计的否定。没有新本征态或正点谱上界。全程为解析推导，旧尝试及主仓只读。

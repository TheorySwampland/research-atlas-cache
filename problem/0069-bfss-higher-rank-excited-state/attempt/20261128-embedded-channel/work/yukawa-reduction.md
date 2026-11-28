# 完整 Yukawa 代数与局部约化

续于 [完整物理色表示](color-reduction.md)。本节直接使用题面完整 SU(3) BFSS Hamiltonian 的系数，证明宇称以外不存在光滑局部费米纤维约化。所有 128 个实费米子、两个宇称和完整 Gauss 空间均保留；没有作占据数或能量截断。

**新增定理。** 实际 Yukawa 系数的一粒子实 Lie 闭包是 \(\mathfrak{so}(128)\)。进一步，设 \(P(X)\) 是配置空间上 \(C^2\) 的费米纤维正交投影，乘法算子 \(M_P\) 保持完整物理 Hilbert 空间并约化题面 \(H_3\)。则
\[
\boxed{P(X)\equiv0,\ I,\ \Pi_{\rm even}\ \text{或}\ \Pi_{\rm odd}.}
\tag{Y.1}
\]
这也排除坐标依赖的光滑费米子子丛成为额外精确动力学扇区。

**与原题的距离。** (Y.1) 是完整实际算子的结构结果，没有证明某个实际匹配解的出射幅非零。非局部的空间旋转投影、颜色共轭投影、谱投影以及某个本征态的相干零辐射均不被排除。原 \(\ker A_E\cap\ker T_E\) 仍未判定。

## 1. 实际系数与色对称平方

采用题面 \(\operatorname{Tr}(t_at_b)=\delta_{ab}\) 的归一化。令 \(A_a\) 为色伴随表示的实反对称矩阵，于是
\[
A_a\in\mathfrak{so}(8),\qquad
\sum_aA_a^2=-6I_8.
\tag{Y.2}
\]
九个 \(\Gamma_I\) 为题面实对称 Clifford 矩阵。实际 Yukawa 势为
\[
V_F(X)=\sum_{I=1}^9\sum_{a=1}^8X_I^aB_I^a,
\qquad B_I^a\ \text{为}\ \Gamma_I\otimes A_a
\text{的二次 Clifford lift}.
\tag{Y.3}
\]
固定的非零整体系数和 Hermitian／skew-Hermitian 约定不影响以下 Lie 闭包或共同 commutant。这里的 \(B_I^a\) 不是为证明另选的测试矩阵。

对实对称 \(8\times8\) 矩阵 \(Z\) 定义
\[
\mathscr S(Z)=\sum_{a,b}Z_{ab}A_aA_b.
\tag{Y.4}
\]
结构常数的全反对称性给出另一个逐项相同的表达
\[
\mathscr S(Z)=\sum_cA_cZA_c.
\tag{Y.5}
\]
色作用在对称矩阵上为 \(Z\mapsto[A_a,Z]\)，所以此空间上的正 Casimir 满足
\[
C_{\rm Sym^2}(Z)
=-\sum_a[A_a,[A_a,Z]]
=12Z+2\mathscr S(Z).
\tag{Y.6}
\]

对称平方有
\[
\operatorname{Sym}^2(\mathbf8)
=\mathbf1\oplus\mathbf8\oplus\mathbf{27}.
\tag{Y.7}
\]
可直接由不变内积、非零对称 \(d\)-张量和最高权 \((2,2)\) 的 Cartan product 构造这三个分量；维数 \(1+8+27=36\) 已占满。其 Casimir 值分别为 \(0,6,16\)。因此
\[
\mathscr S|_{\mathbf1}=-6,\qquad
\mathscr S|_{\mathbf8}=-3,\qquad
\mathscr S|_{\mathbf{27}}=2.
\tag{Y.8}
\]
三者均非零，故
\[
\boxed{
\operatorname{span}_{\mathbb R}\{\{A_a,A_b\}:1\le a,b\le8\}
=\operatorname{Sym}(8).
}
\tag{Y.9}
\]
这是下一步所需的实际色耦合性质，比仅知伴随张量积的支撑更强。

## 2. 全部一粒子 Yukawa 系数生成 \(\mathfrak{so}(128)\)

令
\[
\mathfrak l=\operatorname{Lie}_{\mathbb R}
\{\Gamma_I\otimes A_a\}\subset\mathfrak{so}(128).
\tag{Y.10}
\]
用 \(\Gamma_{i_1\cdots i_k}=\Gamma_{i_1}\cdots\Gamma_{i_k}\) 表示相异指标的乘积。以下括号均在完整一粒子空间上计算。

首先，对 \(i\ne j\)，
\[
[\Gamma_i\otimes A_a,\Gamma_j\otimes A_b]
=\Gamma_{ij}\otimes\{A_a,A_b\}.
\tag{Y.11}
\]
由 (Y.9)，每个 \(\Gamma_{ij}\otimes\operatorname{Sym}(8)\) 都在 \(\mathfrak l\) 中。

其次，对称矩阵 \(S,T\) 满足
\[
[\Gamma_{ij}\otimes S,\Gamma_{ij}\otimes T]
=-I\otimes[S,T].
\tag{Y.12}
\]
这些 \([S,T]\) 张成 \(\mathfrak{so}(8)\)，故
\[
I\otimes\mathfrak{so}(8)\subset\mathfrak l.
\tag{Y.13}
\]
对固定 \(i\)，使 \(\Gamma_i\otimes A\in\mathfrak l\) 的 \(A\in\mathfrak{so}(8)\) 构成一个非零 ad-\(\mathfrak{so}(8)\) 不变子空间。由 \(\mathfrak{so}(8)\) 的简单性，它就是整个 \(\mathfrak{so}(8)\)。于是
\[
\Gamma_i\otimes\mathfrak{so}(8)\subset\mathfrak l.
\tag{Y.14}
\]
此处用的是反复括号生成的理想，没有把一次括号的像直接认作全部空间。

对相异 \(i,j,k\)，有
\[
[\Gamma_{ij}\otimes S,\Gamma_k\otimes A]
=\Gamma_{ijk}\otimes[S,A].
\tag{Y.15}
\]
\([\operatorname{Sym}(8),\mathfrak{so}(8)]\) 张成全部无迹对称矩阵，故先得到
\(\Gamma_{ijk}\otimes\operatorname{Sym}_0(8)\)。这一步尚不含标量矩阵。

加入与前三个相异的 \(l\)，
\[
[\Gamma_{ijk}\otimes S_0,\Gamma_l\otimes A]
=\Gamma_{ijkl}\otimes\{S_0,A\}.
\tag{Y.16}
\]
\(\{\operatorname{Sym}_0(8),\mathfrak{so}(8)\}\) 张成全部 \(\mathfrak{so}(8)\)：对每个标准反对称基元 \(A_{rs}=E_{rs}-E_{sr}\)，可选无迹对角 \(S_0\)，使其第 \(r,s\) 个对角元之和非零。因此 (Y.16) 给出全部四阶 Clifford 块。

最后用一个重合指标补回三阶块的标量方向：
\[
[\Gamma_{ijkl}\otimes A,\Gamma_l\otimes A]
=2\Gamma_{ijk}\otimes A^2,\qquad
\sum_{r<s}A_{rs}^2=-7I_8.
\tag{Y.17}
\]
故 \(\Gamma_{ijk}\otimes I_8\in\mathfrak l\)，全部
\(\Gamma_{ijk}\otimes\operatorname{Sym}(8)\) 已齐备。

实 \(16\) 维 \(\mathrm{Cl}_9\) 表示的次数 \(0,\ldots,4\) 单项式构成 \(\operatorname{Mat}_{16}(\mathbb R)\) 的基。可用 Clifford 反对易直接证明其迹内积正交；共有
\(1+9+36+84+126=256\) 个。转置符号给出
\[
\begin{aligned}
\operatorname{Sym}(16)
&=\operatorname{span}\{\Gamma_\varnothing,\Gamma_i,\Gamma_{ijkl}\},\\
\mathfrak{so}(16)
&=\operatorname{span}\{\Gamma_{ij},\Gamma_{ijk}\}.
\end{aligned}
\tag{Y.18}
\]
因此上述括号已经生成
\[
\boxed{
\mathfrak l
=\operatorname{Sym}(16)\otimes\mathfrak{so}(8)
\ \oplus\
\mathfrak{so}(16)\otimes\operatorname{Sym}(8)
=\mathfrak{so}(128).
}
\tag{Y.19}
\]
维数为 \(136\cdot28+120\cdot36=8128\)，与 \(\mathfrak{so}(128)\) 相符。这里的维数只是完整生成后的校验，并未用随机矩阵秩替代证明。

## 3. 完整费米模块的共同 commutant

二次 Clifford lift 保持 Lie 括号。若复矩阵 \(P\) 与所有 \(B_I^a\) 对易，由 (Y.19)，它与全部二次 Clifford 元对易。这些元在结合代数意义下生成
\[
\mathrm{Cl}_{128}^{\rm even}(\mathbb C)
\simeq
\operatorname{End}(\mathscr F_3^{\rm even})
\oplus
\operatorname{End}(\mathscr F_3^{\rm odd}).
\tag{Y.20}
\]
从而
\[
\boxed{
\operatorname{Comm}\{B_I^a\}
=\mathbb CI\oplus\mathbb C(-1)^F.
}
\tag{Y.21}
\]
其正交投影正是 (Y.1) 的四种可能。

(Y.21) 是对所有实际坐标系数的共同交换代数；它并不说某个固定 \(V_F(X)\) 自身无简并。逐点 Yukawa 谱仍可以有很大简并，亦可有随 \(X\) 变化的本征子空间。

## 4. Gauss 空间允许的点值与一阶 jet

还须证明：物理约束下不存在绕过 (Y.21) 的坐标依赖局部投影。以下在完整物理空间进行，未预先投影到一个 Spin(9) 类型。

将实色空间记为 \(\mathfrak g\cong\mathfrak{su}(3)\)，采用与 Hermitian 矩阵对应的不变正内积。配置空间为
\[
Q=\mathfrak g^9,\qquad \dim_{\mathbb R}Q=72.
\]
在 regular 点，联合稳定子恰为中心 \(\mathbb Z_3\)。中心在完整 \(\mathscr F_3\) 上作用平凡，可由 [色 Fock 实现](color-reduction.md) (C.1) 直接看出。因此有效作用群为 \(PSU(3)\)，主轨道附近的物理函数是一个普通关联向量丛的截面。

由局部切片可知，在任何 regular 点 \(X_0\)，物理光滑紧支撑测试函数的值 \(\psi(X_0)\) 可以任取 \(\mathscr F_3\) 向量；所有水平一阶 jet 也可任意指定。局部构造用紧支撑 cutoff 后再等变延拓，因规范群紧而仍为紧支撑。若选择 \(\psi(X_0)=0\)，Gauss 等变性使其所有纵向一阶导数同时为零。

regular 集开且稠密。一个证明是机械惯量 \(\mathbb I\) 的行列式为非零多项式：取一个具有互异本征值的对角矩阵和一个连通全部三个色方向的 Hermitian 矩阵，其共同稳定子只有中心，故至少存在一个 \(\det\mathbb I>0\) 的配置。

若 \(M_P\) 保持物理空间，任意点值还给出
\[
P(gX)=U_F(g)P(X)U_F(g)^{-1}
\tag{Y.22}
\]
在主轨道型区域成立。此处仅记录它确实是物理纤维乘法，不把等变性误作动能对易。

## 5. 物理动能迫使局部投影沿水平方向常数

设 \(P\in C^2(Q;\operatorname{End}\mathscr F_3)\) 为正交投影，并令 \(M_P\) 约化物理 \(H_3\)。故在物理核心上
\[
[H_3,M_P]\psi=0.
\tag{Y.23}
\]
\(P\psi\) 紧支撑且局部 \(H^2\)，属于题面闭包的定义域；这一点也可通过紧支撑光滑逼近后作规范平均验证。因此 \(C^2\) 正则性足以合法使用下面的分布交换子。其右侧实际连续，可逐点求值：
\[
[H_3,M_P]\psi
=-\sum_{j=1}^{72}(\partial_jP)(\partial_j\psi)
-\frac12(\Delta P)\psi+[V_F,P]\psi.
\tag{Y.24}
\]
四次玻色势是标量，未贡献交换子。

固定一个 regular 点及水平单位向量 \(u\)。选物理测试满足
\[
\psi(X_0)=0,\qquad
\partial_u\psi(X_0)=\eta,
\]
其余水平一阶导数为零；纵向导数随点值一起为零。把它代入 (Y.24)，得到
\[
(\partial_uP)(X_0)\eta=0
\quad\text{对每个 }\eta\in\mathscr F_3.
\]
所以
\[
\boxed{dP|_{\rm Hor}=0.}
\tag{Y.25}
\]
只在固定 Spin(9) 子空间中任取测试一般不能指定上述全部 jet；本证明没有作这种替换。

## 6. \(9>8\) 的曲率机制补齐纵向约束

在色空间使用实 Lie 括号，定义
\[
\begin{aligned}
Y_a(X)&=([a,X_I])_{I=1}^9,\\
\alpha_X(v)&=\sum_I[X_I,v_I],\\
\mathbb I_X&=Y_X^*Y_X,\qquad
\omega_X(v)=\mathbb I_X^{-1}\alpha_X(v).
\end{aligned}
\tag{Y.26}
\]
\(\alpha_X(Y_a)=\mathbb I_Xa\)，故 \(\omega\) 是机械连接，水平空间为 \(\ker\alpha_X\)。

对水平 \(u,v\)，连接曲率在本 Lie 括号约定下为
\[
\Omega_X(u,v)
=d\omega_X(u,v)
=2\mathbb I_X^{-1}\sum_I[u_I,v_I].
\tag{Y.27}
\]
另一种 fundamental-vector 约定会改变整体符号，不影响下述张成性。\((d\mathbb I^{-1})\alpha\) 项在两个输入均水平时为零，连接二次项亦为零，故 (Y.27) 保留了全部曲率项。

由于九个 \(X_I\) 位于八维实色空间，存在非零 \(r\in\mathbb R^9\)，使
\[
\sum_Ir_IX_I=0.
\tag{Y.28}
\]
对任意 \(A,B\in\mathfrak g\)，置
\[
u_I=r_IA,\qquad v_I=r_IB.
\]
两者水平，且
\[
\Omega_X(u,v)
=2\|r\|^2\mathbb I_X^{-1}[A,B].
\tag{Y.29}
\]
\([\mathfrak g,\mathfrak g]=\mathfrak g\)，而 regular 点的 \(\mathbb I_X\) 可逆，因此曲率值的线性跨度恰为全部 \(\mathfrak g\)。\(r\) 只需在该点选取；这些水平切向量可延拓为局部水平向量场，不要求在整个配置空间选择光滑的同一个 \(r\)。

取这样的局部水平场 \(U,V\)。由 (Y.25)，
\[
UP=VP=0,\qquad [U,V]P=0.
\tag{Y.30}
\]
\([U,V]\) 的水平分量已湮灭 \(P\)，其纵向分量由 \(-\Omega(U,V)\) 给出。利用 (Y.29) 的张成性，得到全部纵向导数也为零。于是
\[
dP=0\quad\text{在 regular 集上}.
\tag{Y.31}
\]
regular 集稠密，\(P\in C^2(Q)\) 使 \(dP\) 连续，故 \(dP=0\) 延拓到整个 \(Q\)。因此 \(P\) 为常数。这里不需要另行假设全局 holonomy，也没有跨退化层使用一个统一的惯量逆界。

## 7. 闭合实际局部约化的判定

对所得常数 \(P\)，(Y.24) 简化为
\[
[H_3,P]\psi=[V_F(X),P]\psi.
\tag{Y.32}
\]
在 regular 点任取物理测试的值，得到
\([V_F(X),P]=0\)。左侧是 \(X\) 的线性矩阵多项式，在非空开集恒为零，故全部系数满足
\[
[B_I^a,P]=0.
\tag{Y.33}
\]
由 (Y.21)，\(P\) 必为 (Y.1) 的四种常数投影。反向包含显然成立：宇称保持 Gauss 约束，且与动能、四次势及二次费米 Yukawa 项对易。这完成了精确分类。

同一证明也适用于任意有界 \(C^2\) 纤维乘法矩阵 \(K(X)\)，只要它保持物理空间、保持 \(D(H_3)\) 并在该域上与 \(H_3\) 对易。其完整代数为
\[
\boxed{
\operatorname{Comm}_{\rm mult}^{C^2}(H_3|_{\rm phys})
=\mathbb CI\oplus\mathbb C(-1)^F.
}
\tag{Y.34}
\]
此处 commutant 只指所明确定义的局部乘法类，不是 \(H_3\) 的全部有界交换代数。

## 8. 对研究框架的实质约束

该证明完成了一个实际 Hamiltonian 问题：不存在额外光滑局部费米子子丛可被视为精确封闭动力学。对某个 \(X\) 对角化 \(V_F(X)\)，或在固定色表示的多重数中找到一个候选子空间，均不足以使它成为完整物理算子的约化空间；(Y.24) 和机械曲率把动能的约束也加了进来。

这不排除空间旋转保护。Spin(9) isotype 投影对坐标进行群平均，通常是非局部算子，颜色共轭亦包含坐标变换。实际子能量投影 \(P_{\rm p}(H_2)\mathbf1_{(-\infty,E)}(H_2)\) 也不属于 (Y.34) 的类。故激发二聚体、简并、闭渠道以及全部相干项没有被删掉。

也不能从 (Y.19) 推断实际辐射映射单射。Lie 生成允许组合不同坐标的系数，而一个本征候选沿同一个物理方程传播；这些组合未必能实现为该候选的独立可控传播。尤其不能在固定 \(\lambda\) 的 \(\ker A_E\) 上凭空赋予完整 \(\mathfrak{so}(128)\) 作用。

下一项有资格改变主框架的输入，应当控制真实谱切断后的全局传输，或证明该传输无法承载无界的共同零幅序列。若继续使用表示论，需处理空间旋转与径向重数相耦合的实际算子；若继续使用核心—端部估计，需支付同一物理场的完整回返。这里只缩减了可能的精确保护机制，尚未选出一个已经能闭合 #69 的新谱论框架。

**结算：** 本节新增 (Y.19)、(Y.21) 及包含 Gauss 动能的 (Y.1)/(Y.34) 分类；均为解析证明。没有新增 SU(3) 本征态、无点谱能窗或正点谱上界。主仓和旧尝试保持只读。

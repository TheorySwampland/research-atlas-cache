# 实际核心注入与相干二聚体力

## 本轮结果

固定原来的 \(\lambda=(9,9,9,0)\)、\(C=+\)、偶宇称和
\(I\Subset(e_1,e_2)\)，不改变原核心坐标 \(c,A_*,T_*\)。
本轮直接检验一个可能的排除论证：把实际高能二聚体的排斥系数
用于同一核心候选态，是否能迫使其总开放振幅非零？

计算得到同一候选场的精确相干 virial 缺陷和力下界。
缺陷中保留原核心注入，不能由远区小量消去。
另在原紧核心、同一物理扇区中构造解析检验序列，证明最直接的
全空间 force 交换子没有所需的高能正号。
这两项结果检验并阻断上述直接闭合；没有求出或排空实际共同核。

[前次的闭尾结果](closed-channel-tail.md) 仅用于保证实际零辐射场可作本节配对。
本轮没有继续增加衰减阶数，没有寻找新的渠道标签，也没有计算阈值以下结合能。

## 固定实际候选与定义域

沿用[完整渠道匹配](embedded-channel.md)的实际外部形式：
\[
(F_0(E)+V_E)f_E(c)=j_E(c),\qquad
j_E(c)=\mathcal I^*s_E(c)-B^*R_{\rm f}(E)Q_{\rm f}s_E(c).
\tag{F.1}
\]
这里 \(s_E(c)=(H_3-E)e_{b(c)}\) 是同一核心的完整 collar lift 源；
第二项是实际快模与高内部态的回馈。它既不是可自由挑选的测试源，
也不是只保留开放分量的源。

检验可能的本征态时取
\[
c\in K(E):=\ker A_*(E)\cap\ker T_*(E).
\tag{F.2}
\]
以下恒等式其实对整个 \(\ker T_*\) 的实际外部场成立，不预设核心方程已无核。
前次结果给出 \(f=f_E(c)\in X_0^0\)，甚至有正指数矩。
因此 (F.1) 可用普通 \(X_0^0,Y_0\) 的形式配对；没有使用
待判定父算子的全空间实轴 resolvent。

令 \(\Pi_\Lambda\) 为已经选定的完整有限内部窗，
\[
H_\Lambda=\Pi_\Lambda H_2\Pi_\Lambda,\qquad
D_\Lambda=\Pi_\Lambda D_{\rm child}\Pi_\Lambda,\qquad
D_{\rm child}=\tfrac12(B\cdot p_B+p_B\cdot B).
\tag{F.3}
\]
能级简并、内部类型、相对 Clifford 和允许球谐全部保留。
先在完整内部载体上定义这些算子，再限制到固定总物理类型。
内部 dilation 是旋转、规范、共轭和宇称标量；
\(D_\Lambda\) 因而保持该总类型，并与相对角动量及径向导数对易。
它在耦合后的有限渠道空间是常数 Hermitian 矩阵，保持 \(X_0^0\) 的零迹。

内部本征函数的 Schwartz 性是[实际 child 力下界][child]所用的既有输入。
这里只在有限窗上使用它，故所有内部多项式及 dilation 配对有限。
超荷输出始终在完整 child Hilbert 空间中计算，不在中间再次投影。

## 同一核心的精确 virial 缺陷

内积首槽反线性。记
\[
q_V[g,f]=\langle g,V_Ef\rangle,\qquad
\mathfrak C_V[f]
=i\{q_V[f,D_\Lambda f]-q_V[D_\Lambda f,f]\}.
\tag{F.4}
\]
\(V_E\) 是实际 Hermitian 非局域形式，所以 \(\mathfrak C_V[f]\) 为实数。
这里没有假定 \(V_ED_\Lambda\) 是 Hilbert 空间上的算子乘积。

用 \(D_\Lambda f\in X_0^0\) 测试 (F.1)。
径向动能、离心项及 \(-E\) 与 \(D_\Lambda\) 对易，它们的二次配对为实数。
Hermitian 形式的共轭对称性给出
\[
\boxed{
\mathfrak B_E(c):=
2\operatorname{Im}\langle D_\Lambda f,j_E(c)\rangle
-\mathfrak C_V[f]
=
\langle f,i[H_\Lambda,D_\Lambda]f\rangle .
}
\tag{F.5}
\]
两侧均是同一核心 \(c\) 的实际二次量。
\(D_\Lambda f\) 仍有内边界零迹，因此此推导没有遗漏内边界项；
原核心影响恰在 \(j_E(c)\) 中，并未因零迹测试而消失。

设
\[
n=\|f\|^2>0,\qquad m=\langle f,H_\Lambda f\rangle>0,\qquad
\mathfrak B=\mathfrak B_E(c).
\tag{F.6}
\]
若 \(f=0\)，本节的归一化不适用；完整核心与补空间重建仍需检验，
不能由 \(f=0\) 推断 \(c=0\)。

在径向、相对角和 Clifford 变量上同时积分，记内部能量三部分为
\[
t=\langle f,T_2f\rangle,\quad
u=\langle f,Uf\rangle,\quad
v=\langle f,V_Ff\rangle,\qquad H_2=T_2+U+V_F .
\tag{F.7}
\]
由于 \(\Pi_\Lambda\) 与 \(H_2\) 对易，完整 child virial 形式给出
\[
m=t+u+v,\qquad
\mathfrak B=2t-4u-v .
\tag{F.8}
\]
这是任意相干有限窗向量的恒等式；没有把它当作单能级驻定态。

完整十六个超荷的动能与势能部分满足[来源][child]中的平方和恒等式，
故对这一完整输出有
\[
|v|\le2\sqrt{tu},\qquad
t=u+\frac{m+\mathfrak B}{3},\qquad
v=\frac{2m-\mathfrak B}{3}-2u .
\tag{F.9}
\]
展开 Cauchy 不等式后，\(u\) 的系数恰为 \(m>0\)，得到
\[
\boxed{
u\ge\frac{(2m-\mathfrak B)^2}{36m}.
}
\tag{F.10}
\]
式中 \(\mathfrak B\) 包括全部不同内部能量之间的相干项。
若它确实为零，才恢复单能级所用的 \(u\ge m/9\)。

## 实际相干力下界与未支付项

实际第五阶正常形中的 child 力系数为
\[
\mathcal M=\tfrac14\bigl(|F|^2+V_F(F)\bigr),\qquad F=\nabla_B U .
\tag{F.11}
\]
这是[完整正常形][normal]及[单能级符号定理][child]中的具体系数，
本节仅把这个明确的内部乘法算子作为辅助观测量作用于当前的 Feshbach 坐标 \(f\)。
尚未将该 \(f\) 识别为正常形 \(H_{\rm can}\) 的系数，也没有证明
\(\mathcal M\) 就是当前 \(V_E\) 中一个可独立估计的项。
用于完整相互作用前，必须同步运输 Gram 与能量归一化、正常形变换、
实际源和核心方程，并保留导数、非局域项及正常形余项。
这里没有把有限源正常形的余项界延伸到任意实际场。
这个内部算子的已证点态界是[力与 Yukawa 界][force]
\[
|F|^2\ge8U^{3/2},\qquad
\|V_F(F)\|\le16\sqrt{2/3}\,|F|.
\tag{F.12}
\]
对归一化密度 \(|f|^2/n\) 使用 Jensen 和 Cauchy，定义
\[
e_{\rm eff}(c)=\frac{(2m-\mathfrak B_E(c))^2}{4mn}.
\tag{F.13}
\]
(F.10) 给出 \(u/n\ge e_{\rm eff}/9\)，从而
\[
\boxed{
\langle f,\mathcal Mf\rangle\ge n\,b(e_{\rm eff}(c)),\qquad
b(x)=
\begin{cases}
-32/3,&0\le x\le12^{4/3},\\[2mm]
\frac2{27}x^{3/4}(x^{3/4}-24),&x\ge12^{4/3}.
\end{cases}
}
\tag{F.14}
\]
证明所用的一变量函数为
\((S-16\sqrt{2/3}\sqrt S)/4\)，其中
\(S=\|Ff\|^2/n\ge8e_{\rm eff}^{3/2}/27\)。
在允许的半直线上取最小值即得 (F.14)。
特别地，\(e_{\rm eff}>24^{4/3}\) 足以使这一实际场上的内部二次量严格为正。

这一式子直接作用于原匹配候选，未作时间平均，也未除以任意能级差。
但总 parent 能量 \(E\) 没有取代 \(e_{\rm eff}\)。
即使 \(m/n\) 很高，也必须实际控制 \(\mathfrak B_E(c)\)。

令 \(v_R=\|V_E\|_{X_0^0\to Y_0}\)。
既有形式界给出 \(v_R\le C_{\Lambda,I}R^{-5/2}\)，而 (F.5) 只给
\[
|\mathfrak B_E(c)|
\le
2\|D_\Lambda f\|_{X_0}
\left(\|j_E(c)\|_{Y_0}+v_R\|f\|_{X_0}\right).
\tag{F.15}
\]
第一项没有 \(R^{-5/2}\) 因子。
在原 \(c\) 固定时移动界面，\(j_E(c)\) 与 \(f_E(c)\) 都由同一物理场重新得到；
当前没有给出覆盖完整实际候选空间的归一化核心注入小界。
只有 \(\ker A_*\) 的实际附加估计才可能支付这一项，
单独的外部收缩或指数衰减不能支付。

若另挑完整高 child 谱子窗 \(P_W\le\Pi_\Lambda\)，使其与
\(H_\Lambda\) 及相对离心块对易，其真实方程是
\[
(F_{0,W}+P_WV_EP_W)f_W
=
P_Wj_E(c)-P_WV_E(1-P_W)f,\qquad f_W=P_Wf .
\tag{F.16}
\]
因此不能为了使用高能正号而删除右侧最后一项。
全部开放态、低闭态和高闭态的相干驱动都必须保留。

即便另行证明 (F.14) 的右侧为正，它也只控制 (F.11) 这一内部观测量。
完整外部回馈、原紧核心和全部匹配行仍在。
本轮没有从此式获得 \(A_*\) 的正号或 \(T_*|_{\ker A_*}\) 的单射性。

## 原紧核心的 force 交换子检验

检查能否把同一个 force 思路直接变成完整 \(H_3\) 的高能正交换子。
使用题面规定的归一化，置
\[
H_3=-\tfrac12\Delta_X+U_3(X)+W_3(X),\qquad
F_3=\nabla U_3,\qquad
\mathcal A_{F_3}=\tfrac12(F_3\cdot p+p\cdot F_3).
\tag{F.17}
\]
\(U_3\) 是四次玻色势，\(W_3\) 是线性矩阵 Yukawa 势。
在物理 \(C_c^\infty\) 核上逐项交换，得到精确形式
\[
\boxed{
i[H_3,-\mathcal A_{F_3}]
=
|F_3|^2+W_3(F_3)
-\sum_{A,B}p_A(U_3)_{AB}p_B
+\tfrac14\Delta^2U_3 .
}
\tag{F.18}
\]
首两项的正 force-square 不能与第三项分开使用。
这一计算与[child 双交换子][force]的排序一致，
这里直接计算完整 SU(3) 算子。

在 \(\operatorname{Tr}(t^at^b)=\delta_{ab}\) 下，
结构常数满足 \(\sum_{a,c}f^{abc}f^{ab'c}=6\delta_{bb'}\)。
每对空间方向的势为
\(\frac12\sum_c(f^{abc}x_I^ax_J^b)^2\)，
因此在 \(72=9(3^2-1)\) 个实坐标上
\[
\Delta U_3=48\rho^2,\qquad
\Delta^2U_3=6912,\qquad
\tfrac14\Delta^2U_3=1728 .
\tag{F.19}
\]
这给出完整排序常数，不是经典替代计算。

取单位物理场 \(\phi\)，属于原固定扇区并紧支撑于原核心内部的
\(0<\rho,\ U_3>0\) 区域。
这种场存在：该扇区的物理光滑核心非零，\(U_3=0\) 为零测度代数集；
对非零场施加不变 cutoff，再以 dilation 缩入核心即可，
这些操作保持全部指定对称性。
令
\[
\phi_k=e^{ik\rho}\phi,\qquad k\longrightarrow+\infty .
\tag{F.20}
\]
径向相位保留规范单态、普通 Spin(9) 类型、共轭号与宇称。
它只改变径向动量，没有提高角动量标签。

四次齐次性给出
\[
(\nabla\rho)^{\!T}\operatorname{Hess}U_3\,\nabla\rho
=\frac{12U_3}{\rho^2}.
\tag{F.21}
\]
把 \(p\phi_k=e^{ik\rho}(p+k\nabla\rho)\phi\) 代入完整形式，得到
\[
\begin{aligned}
\langle\phi_k,H_3\phi_k\rangle
&=\tfrac12k^2+O_\phi(k),\\
\langle\phi_k,i[H_3,-\mathcal A_{F_3}]\phi_k\rangle
&=-12k^2\int\frac{U_3}{\rho^2}|\phi|^2\,dX+O_\phi(k).
\end{aligned}
\tag{F.22}
\]
积分严格正。因此这个具体 force 交换子不可能在原扇区满足
\(i[H_3,-\mathcal A_{F_3}]\ge aH_3-b\)，\(a>0\)，
也不能由一个固定有界修正得到全局非负形式界。
这里没有另行分析在任意能量谱投影后的 Mourre 形式。

\(\phi_k\) 是检验该算子不等式的真实物理测试场，**不是**
满足实际匹配方程的本征候选；本节没有用它推断
\(K(E)\) 非零，也没有以“测试源能否辐射”替代核判定。
它只说明，不能用这个全空间正号来绕过 (F.5) 的真实核心项。

## 原命题还缺哪一步

在原能窗里，所需判定仍是同一候选的
\[
A_*c=0,\qquad
T_*c=-S_R\left(Z_{\rm o}^{>}-
B_{{\rm o}2}C_2^{-1}Z_2^{>}\right)c=0 .
\tag{F.23}
\]
(F.5) 把“child 驻定”与“parent 实际匹配”之间的差额明确算出。
本轮没有证明 \(\mathfrak B_E(c)\) 在这个实际核上的所需界，
也没有计算出 (F.23) 的非零解。

已有角动量排除同样不能补这一项。
[完整 SU(3) 排除][angular]要求
\(\lambda_1\ge96+2^{7260}(1+M)^{3/2}\)，不适用于 \(\lambda_1=9\)。
它也不能转成固定标签的能量上界。
内部高能排斥、足够多的开放渠道及散射完备性均没有改变这一事实。

结论保持为：**没有新增 SU(3) 本征态，没有窗口无点谱定理，
没有 SU(3) 正点谱上界。**
本轮新增的是保留原核心注入的实际相干力估计，以及对一条直接高能正号路线的否定检验；
它们不计为 #69 的谱结论。

[child]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-positive-child-force-sign.md
[normal]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-fifth-order-normal-form.md
[force]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-force-yukawa-bound.md
[angular]: https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/su3-complete-angular-exclusion.md


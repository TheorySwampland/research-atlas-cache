# 至多一个复坐标双向变化的对角环面刚性

## 命题

设 \(X\) 为三个椭圆曲线之积，取平坦坐标 \(z_j=s_j+i t_j\)。在每个因子上取变量为一个实周期坐标 \(s_j\) 或完整的 \((s_j,t_j)\)，并设**至多一个因子取完整坐标**。只取实周期坐标时假定所用实投影确实定义到圆周。三个变量块依次记为 \(x,y,z\)，其取值空间为紧致实环面 \(T_x,T_y,T_z\)，维数各为一或二。设光滑度量

\[
\omega=i\sum_{i=1}^3 g_i(x,y,z)\,dz_i\wedge d\bar z_i,\qquad g_i>0
\]

满足共形平衡和原题的 Chern 反常方程，\(\alpha'>0\)。则 \(g_i\) 全是常数。无需振幅、曲率、实解析性或 Fourier 支撑假设。固定调和投影随即选中参考度量。

以下为本次尝试的纸面推导，未作 Lean 核验。目标仍为[原题](../../../problem.md)，本命题只覆盖上述环面度量。旧单元的[对角分量](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/torus-diagonal.md)和[环面覆盖](https://github.com/TheorySwampland/heterotic-hull-strominger/blob/main/research/hull-strominger-global-uniqueness/work/torus-covering.md)给出了起点。这里同时使用三个纯分量和三个混合分量。

## 实变量方程

原题的环面上 \(c_2(E)=0\)，参考 HYM 方程及 Kähler 能量恒等式给出 \(F_{h_0}=0\)。稳定性意味着酉平坦表示不可约，环面基本群交换，所以秩为一。行列式条件给出平凡丛和零曲率。令

\[
q_i=\sqrt{g_1g_2g_3}/g_i,\qquad
A=\log q_1,\quad B=\log q_2,\quad C=\log q_3,\quad U=A+B+C .
\]

共形平衡为 \(\partial_{z_i}q_i=0\)，故 \(A=A(y,z), B=B(x,z), C=C(x,y)\)，且 \(g_i=q_j q_k\)（互异指标）。下标 \(x\) 等表示对应的实列梯度，\(C_{xy}\) 的行标为 \(x\) 的实分量，列标为 \(y\) 的实分量。用 \(\Delta_x=\operatorname{div}_x\nabla_x\) 记平坦实 Laplacian，\(|C_{xy}|^2\) 为所有矩阵元平方之和。取 \(\lambda=\alpha'/2>0\)。反常方程给出

\[
q_2\Delta_y q_3+q_1\Delta_x q_3
+\lambda\big((\Delta_x U)(\Delta_y U)+(\Delta_x C)(\Delta_y C)-2|C_{xy}|^2\big)=0 ,
\tag{1}
\]

\[
\lambda\big((\Delta_z U) C_{xy}-B_{xz} A_{yz}^{\,T}\big)
=-(q_2)_x(q_1)_y^{\,T}.
\tag{2}
\]

另四式由循环置换给出。交换 \(x,y\) 对应转置 (2)，所以以下论证允许任意置换。

为核对符号，写 \(D=i\partial\bar\partial\)。对角 Chern 曲率给出 \(D\omega+\alpha'((DU)^2+(DA)^2+(DB)^2+(DC)^2)=0\)，因为 \(\log g_i=U-\log q_i\)。纯分量中 \(DU\) 和 \(DC\) 的二阶子式各贡献一项。每个 \(\partial_{z_j}\bar\partial_{z_j}\) 为对应实 Laplacian 的 \(1/4\)，且 \(16|\partial_{z_1}\bar\partial_{z_2} C|^2=|C_{xy}|^2\)，这里使用了 \(x,y\) 至少有一个一维。混合分量为

\[
\partial_{z_1}\bar\partial_{z_2}(q_1 q_2)
+2\alpha'\left[
(\partial_{z_3}\bar\partial_{z_3}U)(\partial_{z_1}\bar\partial_{z_2} C)
-(\partial_{z_1}\bar\partial_{z_3} B)(\partial_{z_3}\bar\partial_{z_2} A)\right]=0.
\]

若 \(z\) 二维，取实部后两个复一阶导数的配对给出实内积。若 \(x\) 或 \(y\) 二维，分别读出实部和带相应符号的虚部，给出 (2) 的两个实分量。因此 (1)–(2) 是所需的必要条件，未假定它们在所有情形下足以恢复原系统。

## 传输与标量方程

**传输引理。** 紧致平坦环面上的光滑实函数 \(f,g\) 满足 \(\nabla f\cdot\nabla g=w f g\)，其中 \(w\) 连续且严格正，则 \(fg=0\)。事实上沿 \(\nabla f\) 的完备流有 \(\dot f=|\nabla f|^2\ge0,\ \dot g=w f g\)。若某点 \(fg\ne0\)，按 \(f\) 的正负选择正向或负向时间，\(|g|\) 至少指数增长，与紧性矛盾。

固定 \((x,y)\) 使 \(C_{xy}=0\)，由 (2) 在 \(T_z\) 上将引理用于 \(B_x,A_y\) 的每一对实分量，得到

\[
C_{xy}(x,y)=0\ \Longrightarrow\ B_x(x,z) A_y(y,z)^T=0\quad\text{对所有 }z. \tag{3}
\]

例如 \(B_{xz}=0\) 蕴含 \(C_x A_z^T=0\) 对所有 \(y\) 成立。外积为零只是一条逐点结论。为使两个因子之一恒零，以下会排除偏导数在开矩形上消失的情形。开矩形指两个变量块中非空连通开集的乘积，整带指其中一边为整个环面。

**标量引理。** 对 \(T_s\times T_t\) 上的光滑实函数 \(a\)，若 \(p,q\) 为光滑正函数且

\[
p\Delta_s e^a+q\Delta_t e^a+
2\lambda\big((\Delta_s a)(\Delta_t a)-|a_{st}|^2\big)=0,
\]

则 \(a\) 为常数。在最小点，实 Hessian 半正定，最后的括号是跨两个变量块的二阶主子式之和，非负。方程迫使 Hessian 为零。把每个主子式写成 \(\tfrac12\operatorname{cof}(P):P\)，其中 \(P\) 是对应二阶主子矩阵。再将梯度平方写为给定梯度与一阶导数的内积。这样得到关于 \(a\) 的线性无零阶项方程，系数取自给定光滑解，在最小点附近一致椭圆。强最小值原理说明最小点集开闭。

下文还会用该标量方程的局部性质。若它在连通开集上成立，且 \(a\) 在非空开子集上等于常数 \(c\)，则 \(a\equiv c\)。事实上令 \(V\) 为局部等于 \(c\) 的点集。对任一 \(V\) 的相对闭包点，\(a-c\) 的每阶导数都为零，上述线性算子在其小球上一致椭圆、系数光滑。由 [Aronszajn 的二阶椭圆唯一延拓定理，第 235–236 页](https://sites.math.washington.edu/~blwilson/Nodal/Aronszajn.pdf)，\(a-c\) 在该球为零。故 \(V\) 相对闭。在此仅使用常值区域边界附近的椭圆性。

## 退化情形

若 \(C_{xy}\equiv0\)，写 \(C=c(x)+d(y)\)。对 (1) 在 \(x\) 上积分，包含 \(\Delta_x U\) 和 \(\Delta_x C\) 的项均为零，因为 \(\Delta_y U,\Delta_y C\) 与 \(x\) 无关。剩下正因子乘 \(\Delta_y e^d=0\)。交换 \(x,y\) 得 \(C\) 常数。此时 (3) 给出 \(B_x A_y^T=0\)。

将 \(xz\) 纯分量对 \(x\) 积分，得到

\[
\Delta_z
\left(q_3\int q_2\,dx-\lambda\int |B_x|^2\,dx\right)=0 .
\]

这是因为 \(\int(\Delta_x B)(\Delta_z A)\,dx=0\)，且由分部积分

\[
2\int \big((\Delta_x B)(\Delta_z B)-|B_{xz}|^2\big)\,dx
=-\Delta_z\int |B_x|^2\,dx .
\]

括号内的调和函数为常数。在开集

\[
\mathcal Z=\{z:A_y(\cdot,z)\not\equiv0\}
\]

上，\(B_x\) 对所有 \(x\) 为零，故 \(q_2\) 在这里等于同一个常数，\(\Delta_z B=0\)。在其余 \(z\) 处 \(\Delta_y A=0\)。因此 \((\Delta_z B)(\Delta_y A)=0\) 到处成立。对固定 \(x\)，\(yz\) 纯分量化为

\[
q_3\Delta_z q_1+q_2\Delta_y q_1
       +2\lambda\big((\Delta_y A)(\Delta_z A)-|A_{yz}|^2\big)=0 .
\]

由标量引理得 \(A\) 常数，再由 \(xz\) 纯方程得 \(B\) 常数。

以下反设解非常数，遂有 \(A_{yz},B_{xz},C_{xy}\) 均不恒零。

## 开带排除

先证 \(C_y\) 不可能在一条整带 \(I\times T_y\) 上为零，其中 \(I\subset T_x\) 为非空连通开集。若有，取极大的此类 \(I\)。整个环面的情形已由退化情形排除。由 \(C_{xy}=0\) 和 (3)，在 \(I\times\mathcal Z\) 上 \(B_x=B_{xz}=0\)。再由 (3) 的 \(xz\) 式，\(C_x A_z^T=0\) 对所有 \(y\) 成立。因 \(A_{yz}\not\equiv0\)，存在 \(z\in\mathcal Z\) 使 \(A_z(\cdot,z)\) 非平凡，而 \(C_x\) 在带内与 \(y\) 无关。于是 \(C\) 在带内为常数。

此时 \(xz\) 纯分量在 \(I\times\mathcal Z\) 化为 \(\Delta_z q_2=0\)。取 \(x_*\in\partial I\)，有 \(x_j\to x_*\) 和点 \(y_j\) 使 \(C_y(x_j,y_j)\ne0\)，否则存在 \(x_*\) 的一个小球可并入 \(I\)。对每个 \(z\in\operatorname{int}(T_z\setminus\mathcal Z)\)，有 \(A_{yz}(y_j,z)=0\)，由 (3) 的 \(yz\) 式得 \(B_z(x_j,z)=0\)。取极限知 \(B_z(x_*,z)=0\) 在此开集成立。另一方面由连续性，\(\Delta_z q_2(x_*,z)=0\) 在 \(\mathcal Z\) 成立。两个开集的并稠密，故 \(q_2(x_*,\cdot)\) 在全环面调和，因而为常数。由于 \(B_x\) 在 \(I\times\mathcal Z\) 上为零，带内 \(q_2\) 在 \(\mathcal Z\) 上也是同一常数。

于是固定 \(x\in I\)，如同退化情形，\((\Delta_z B)(\Delta_y A)=0\) 到处成立。\(yz\) 纯分量的标量引理给出 \(A\) 为常数，矛盾。这证明了开带排除，也适用于任意置换。

其次，\(C_{xy}\) 不可能在整条 \(x\) 开带上为零。否则 \(\mathcal Z\) 由开带排除是稠密的，故 (3) 迫使 \(B_x=0\) 在该 \(x\) 带上对所有 \(z\) 成立。因而 \(B_{xz}=0\)，再次用 (3) 和开带排除得 \(C_x=0\) 在此带上对所有 \(y\) 成立。这里 \(B\) 只依赖 \(z\)，\(C\) 只依赖 \(y\)。\(yz\) 混合分量的左端为零，给出 \(C_y B_z^T=0\) 对全部 \(y,z\) 成立。于是至少一个块梯度在整带恒零，矛盾。

## 开矩形排除

假定 \(B_x\) 在非空开矩形 \(I\times K\) 上为零。则 \(B_{xz}=0\)，故

\[
C_x(x,y) A_z(y,z)^T=0\qquad (x\in I,\ z\in K,\ \text{任意 }y).
\]

按上节 \(C_{xy}\) 在整带非平凡，可在 \(I\times T_y\) 中取一点使 \(C_{xy}\ne0,\ C_x\ne0\) 同时成立。在该点附近及所有 \(z\in K\) 有 \(A_z=0\)，从而 (2) 给出 \(\Delta_z B=0\)。因 \(B\) 在矩形上只依赖 \(z\)，它在该矩形处处满足 \(\Delta_z B=0\)。在所选点及全部 \(z\in K\)，\(xz\) 纯分量再给出 \(\Delta_z q_2=0\)，故 \(B_z=0\)。这说明任一块梯度的开矩形零集都是相应函数的常值区域。

先固定 \(I\)，将 \(K\) 扩至使 \(B\) 在矩形上仍为同一常数的极大连通开集。再固定 \(K\) 同样扩大 \(I\)。\(K\) 在扩大 \(I\) 后仍为极大。开带排除保证二者都是真子集。令

\[
Y_C=\{y:\exists x\in I,\ C_x(x,y)\ne0\},\qquad
Y_A=\{y:\exists z\in K,\ A_z(y,z)\ne0\}.
\]

由混合导数的开带排除，这两个开集都非空，且由上面的外积式知它们不相交。

在 \(Y_C\times K\) 上 \(A_z=0\)。此时 \(yz\) 纯分量给出 \(\Delta_y q_1=0\)，因为在此 \(\Delta_z U=\Delta_z B+\Delta_z A=0\)。取 \(z_*\in\partial K\)。存在 \(z_j\to z_*\) 及 \(x_j\in I\) 使 \(B_x(x_j,z_j)\ne0\)，否则 \(B_x\) 在 \(I\) 与 \(z_*\) 的小球之积上为零，由本节第一段 \(B\) 在扩大后的矩形仍为常数。对每个 \(y\in\operatorname{int}(T_y\setminus Y_C)\)，有 \(C_{xy}(x_j,y)=0\)，所以 (3) 给出 \(A_y(y,z_j)=0\)，从而 \(A_y(y,z_*)=0\)。故 \(q_1(\cdot,z_*)\) 如上节一样在全环面调和而为常数。由 \(A_z=0\) 可知 \(A_y=0\) 在 \(Y_C\times K\) 上。同理 \(C_y=0\) 在 \(I\times Y_A\) 上。

现在固定 \(z\in K\)。在 \(I\times T_y\) 中，\((\Delta_y A)(\Delta_x C)=0\)，因为 \(y\in Y_C\) 时前者为零，\(y\notin Y_C\) 时后者为零。故 (1) 化为

\[
q_2\Delta_y q_3+q_1\Delta_x q_3+
2\lambda\big((\Delta_x C)(\Delta_y C)-|C_{xy}|^2\big)=0 .
\]

在 \(I\times Y_A\) 内 \(C_x=C_y=0\)。标量引理的局部唯一延拓性质给出 \(C\) 在整个连通的带中为常数，与开带排除矛盾。至此，三个函数在各自两个变量块上的任一块梯度都不在非空开矩形上恒零。

## 驻面

若固定 \(x\) 时 \(B_x(x,z)\) 在一片 \(z\) 开集上为零，则 \(B_{xz}=0\) 在此处成立，故 \(C_x A_z^T=0\) 对所有 \(y\) 成立。开矩形排除迫使 \(C_x(x,\cdot)\equiv0\)。交换 \(B,C\) 重复此推理，得 \(B_x(x,\cdot)\equiv0\)。

称满足这两个恒等式的 \(x\) 所在的坐标平面为驻面，记其参数集为 \(S_x\)，并轮换定义 \(S_y,S_z\)。若 \(C_{xy}(x,y)=0\)，由 (3) 可知 \(B_x(x,z)\) 与 \(A_y(y,z)\) 的外积关于 \(z\) 恒为零。其中一个梯度至少在某一开集上为零。因此

\[
C_{xy}(x,y)=0\iff x\in S_x\ \text{或}\ y\in S_y. \tag{4}
\]

三组驻面参数集都闭且无内点。为证 \(S_x\) 非空，交换 \(y,z\) 后可令 \(y\) 一维。固定 \(y\notin S_y\)，取实函数 \(x\mapsto C_y(x,y)\) 的极值点即得 \(S_x\) 非空。其它坐标相同。

## 驻面上的严格符号

固定 \(x_0\in S_x\)。记 \(u(z)=q_2(x_0,z),v(y)=q_3(x_0,y)\)，\(E(z)=\Delta_x B(x_0,z),F(y)=\Delta_x C(x_0,y)\)。在该面，(2) 的 \(yz\) 式以及 \(xy,xz\) 式关于 \(x\) 取散度给出

\[
\begin{aligned}
\lambda(E+F) A_{yz}&=-v_y u_z^T,\\
\lambda((\Delta_z U)F_y-A_{yz} E_z)&=-u(q_1)_y E,\\
\lambda((\Delta_y U)E_z-A_{yz}^T F_y)&=-v(q_1)_z F .
\end{aligned}\tag{5}
\]

**梯度的零点。** 若 \(E_z(z)=0\)，第三式沿 \(y\) 化为

\[
A_{yz}^T F_y=\lambda^{-1}v q_1 F A_z.
\]

传输引理给出 \(A_z(y,z)F(y)=0\) 对所有 \(y\) 成立。若 \(E_z\) 在非空开集上恒零，开矩形排除就给出 \(F\equiv0\)。第二式继而给出 \((q_1)_y E=0\)，同理 \(E\equiv0\)。此时 \(xy,xz\) 纯分量在 \(x_0\) 处给出 \(\Delta_y v=\Delta_z u=0\)，所以 \(v,u\) 均为常数。\(yz\) 纯分量的标量引理迫使 \(A\) 为常数，矛盾。因此 \(E_z\) 不在任何非空开集上恒零。同理 \(F_y\) 也有此性质。

回到单个 \(E_z(z)=0\)，由 \(A_z(y,z)F(y)=0\) 和 \(\{F\ne0\}\) 稠密知 \(A_z(\cdot,z)\equiv0\)，所以 \(z\in S_z\)。反之 \(z\in S_z\) 给出 \(B_z(\cdot,z)\equiv0\)，从而 \(E_z(z)=0\)。再由 (5) 第一式，若 \(u_z(z)=0\)，则 \(A_{yz}(\cdot,z)\equiv0\)，因为 \(F(y)\) 在任何非空开集上都不是常数。由 (4) 知 \(z\in S_z\)。反向显然。综上及其轮换给出

\[
\{E_z=0\}=\{u_z=0\}=S_z,\qquad
\{F_y=0\}=\{v_y=0\}=S_y .
\]

**交集上的非退化性。** 若 \(z_0\in S_z\) 且 \(E(z_0)=0\)，则 \(E_z(z_0)=0\)，由 (5) 第二式，\((\Delta_z U)(x_0,y,z_0)F_y(y)=0\) 对所有 \(y\) 成立。故 \(\Delta_z U(x_0,\cdot,z_0)\equiv0\)。于是 \(\Delta_z A(y,z_0)=-\Delta_z B(x_0,z_0)\) 与 \(y\) 无关，这与在驻面 \(z=z_0\) 上已证的 Laplacian 非常值性质矛盾。所以 \(\Delta_x B(x_0,z_0)\ne0\)。交换 \(x,z\) 也得 \(\Delta_z B(x_0,z_0)\ne0\)。特别地 \(\Delta_z u(z_0)=u(z_0)\Delta_z B(x_0,z_0)\ne0\)，同理 \(\Delta_y v(y_0)\ne0\) 对每个 \(y_0\in S_y\) 成立。

**严格定号。** 若 \(E(z_0)+F(y_0)=0\)，则 (5) 第一式给出 \(v_y(y_0)u_z(z_0)^T=0\)。不妨设 \(z_0\in S_z\)，故 \(E_z(z_0)=0\) 且 \(A_{yz}(y_0,z_0)=0\)。将该式对列标取 \(z\) 散度并代入，得 \(v_y(y_0)\Delta_z u(z_0)=0\)，从而 \(y_0\in S_y\) 且 \(F_y(y_0)=0\)。再对原式取 \(y,z\) 双散度，左边的每一项都为零，右边为 \(-(\Delta_z u)(z_0)(\Delta_y v)(y_0)\ne0\)。矛盾说明 \(\Delta_x U=E+F\) 在 \(x=x_0\) 上严格定号。\(x_0\) 任意，另两方向同理。称相应 Laplacian 处处为正的驻面为正驻面。

## 两个正驻面

取 \(A\) 在紧集 \(S_y\times S_z\) 上的最小值点。沿其中任一固定坐标，另一坐标上的所有驻点均在该集合中，故 \(\Delta_y A,\Delta_z A\ge0\)。此处 \(A_y=A_z=A_{yz}=0\)。由 \(yz\) 纯分量

\[
\lambda(\Delta_y U)(\Delta_z U)
=-q_3 q_1\Delta_z A-q_2 q_1\Delta_y A-\lambda(\Delta_y A)(\Delta_z A)\le0.
\]

两因子均严格定号，故乘积严格为负。于是 \(y,z\) 两个方向至少有一个方向存在正驻面。对另两对方向同理。三个方向中至少两个方向各有一个正驻面。

## 交集上的矛盾

重新标记使 \(x=x_0\) 与 \(z=z_0\) 是正驻面。在交集上 \(y\) 为一维或二维，现令

\[
\begin{gathered}
u=q_2(x_0,z_0),\qquad v(y)=q_3(x_0,y),\qquad w(y)=q_1(y,z_0),\\
E=\lambda\Delta_x B/u,\qquad D=\lambda\Delta_z B/u,\qquad
M=\lambda\Delta_x U/u>0,\qquad N=\lambda\Delta_z U/u>0.
\end{gathered}
\]

上节证明了 \(v,w\) 有同一个临界集 \(S_y\)，它们都非常数，在该集上 \(\Delta_y v,\Delta_y w\) 均不为零。由 \(xz\) 纯方程、\(xy\) 混合方程对 \(x\) 取散度以及 \(yz\) 混合方程对 \(z\) 取散度，分别得到

\[
MN+ED+wE+vD=0,\qquad N\,dM=-E\,dw,\qquad M\,dN=-D\,dv.
\]

另外两个纯方程中，\(\lambda\Delta_x C/u=M-E\)，\(\lambda\Delta_z A/u=N-D\)，\(C=\log v,A=\log w\)。记 \(t=wv/\lambda\)。除以 \(u\) 后整理为

\[
\begin{pmatrix}v+2M-E&M\\N&w+2N-D\end{pmatrix}
\binom{\Delta_y C}{\Delta_y A}=
-\binom{t(M-E)+v|\nabla_y C|^2}{t(N-D)+w|\nabla_y A|^2}.
\]

这恰是[正驻面交集引理](intersection.md)证明无解的系统 (I)–(III)。该引理不要求临界点孤立。矛盾证毕。

## 适用边界

本证明把[三实变量证明](diagonal.md)中依赖一维 Rolle 定理的排除步骤换成了最大开集边界上的调和性，将交线上的微分不等式换成了交集上两个函数梯度的全局比例关系。若至少两个变量块同时完整变化，复偏导乘积不能直接给出 (2) 所需的全部实矩阵元。非对角或非常数标架也有额外分量。这里没有排除全部环面度量，也没有解决一般固定数据上的全局唯一性。

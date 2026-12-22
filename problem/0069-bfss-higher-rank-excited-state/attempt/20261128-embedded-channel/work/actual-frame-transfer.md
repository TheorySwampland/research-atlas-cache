# 同一实际场的正常形运输

续于 cache 提交 `db2cf9611793eddbf604a083ba95289ca07c8e3f`。沿用原 \(\lambda=(9,9,9,0)\)、正颜色共轭、偶宇称扇区和同一核心候选 \(c\)。全部开放激发二聚体、完整有限窗、high child、fast 补空间及其相干返回均保留。

**新增结论：** 可以把第五阶正常形及其带源 current 用到同一个实际零辐射候选场。方法是保持旧物理正交分解，将完整新列仅作为可逆坐标变换；辅助列无需再作 Gram 归一化。完整五阶 off-window 源经原实际消元后进入六权形式源，随后可吸收到端部 bulk，留下原实际内界面源。

**谱状态：** 仍未判定原核心共同核，未排除一个完整正能区间，也未证明 SU(3) 正点谱有上界。这里关闭的是原诊断扇区的实际正常形运输关口；跨 cluster 拼接、其余扇区和增长核心仍须继续。

## 1. 陈述与固定数据

令 \(\Psi_E(c)\) 为同一个满足全部实际匹配且所有开放振幅为零的候选场。使用该条件作必要估计，不假定非零共同核已经存在。取一次固定的物理内截断 \(\zeta\)，令 \(\Psi_{\rm ext}=\zeta\Psi_E(c)\)；其字面源 \([H,\zeta]\Psi_E(c)\) 始终保留。

每次计算先固定一段避开散射阈值的紧正能窗，再固定其中的 \(E\)；下面跟踪能量和窗口的多项式费用，以便在同一扇区的其他高能窗调用。原首两阈值之间的诊断窗口并未被假定已经高于第 8 节的 \(E_*\)。

只使用旧等距列 \(I_0\) 的正交分解
\[
P_0=I_0I_0^*,\qquad Q_0=1-P_0,\qquad
R_0(E)=(Q_0HQ_0-E)^{-1}.
\tag{1}
\]
完整 child 窗取 \(\Pi=\mathbf1_{[0,\Lambda]}(H_2|_{\mu_2>2})\)，\(\Lambda\ge E+4\delta\)。原方程为
\[
F_Eu=(K_0-E+W_E)u=s_0,\qquad u=I_0^*\Psi_{\rm ext}.
\tag{2}
\]
这里明确使用原 [global exterior Feshbach](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/global-exterior-feshbach.md) (6) 的裸有限窗识别：\(I_0=\tau J_{\rm cov}\Pi(\Pi J_{\rm cov}^*\tau^2J_{\rm cov}\Pi)^{-1/2}\)。它没有另带一个未写出的 retained 正常形酉变换；所有提取、PM 图及后面的 \(D=V_1-I_0\) 均使用此同一坐标。

\(s_0\) 包含原物理内截断和完整补空间消元后的尾。记
\[
H_\Lambda=\Pi H_2\Pi,\quad
M_\Lambda=\Pi\mathcal M\Pi,\quad
D_\Lambda=\Pi D_2\Pi,
\quad
K_{\rm nf}=K_0+aM_\Lambda,\quad a=m^{-5}.
\tag{3}
\]
完整矩阵 \(M_\Lambda\) 保留不同 child 能级间的相干项。\(X_b=H^1_{0,b}\)、\(Y_b=(X_{-b})^*\) 采用原实际 Dirichlet form 图。

以下权重和导数阶数均预先固定，常数对 \(E,1+\Lambda,1+\ell_{\max},\delta^{-1}\) 有固定多项式预算。所有远端小量的常数可独立于随后增大的外部起点选取；内 collar 的实际源另记为 \(\mathfrak S\)，不声称它随起点变小。

本节构造一个可逆系数变换 \(f=S^{-1}u\)，并证明同一场的精确方程
\[
\boxed{
(K_{\rm nf}-E)f=s_{\rm nf},\qquad
\|s_{\rm nf}\|_{Y_{b+6}}
\le C_{\rm pol}\bigl(\|f\|_{X_b}+\mathfrak S_{b,K}\bigr).
}
\tag{4}
\]
这里是**形式对偶源**，不是未经证明的 \(L^2\) 源。\(\mathfrak S_{b,K}\) 是同一候选的有限阶内 collar 源及其完整返回的 seminorm；它不引入新的自由匹配数据。

所需的旧输入已在 [实际源图](actual-source-graph.md) 证明：精确高能余部的两幂改善、完整有限源 jet 的六权预算，以及
\[
B_0^*R_0(E):L^2_b(Q_0)\longrightarrow Y_{b+1}.
\tag{5}
\]
其中 \(B_0u=Q_0HI_0u\) 按实际 form-dual 源定义。新证明是下面的完整列运输、五阶源返回和 \(H^{-1}\) current 配对。

## 2. 一个全局新列与完整列差

先构造已有正常形的全局等距列
\[
V_1=J\mathcal U^*T\Pi N,
\qquad N=(\Pi T^*T\Pi)^{-1/2},\qquad V_1^*V_1=1.
\tag{6}
\]
此式先定义在含有旧外部域的较大物理 chart 上；系数从旧径向半线作零延拓，\(I_0\) 也视为进入这一较大物理空间。旧半径与新 true-normal 半径的微小差不保证 \(V_1\) 独自保持旧 Dirichlet 边界。因而 (6)、后面的 (23) 在较大 chart 中使用，只有第 3 节带物理左 buffer 的 \(V_0\) 进入旧外部 Feshbach。近旧内界面的所有延拓源留在 \(s_{\rm in}\)；没有把跨边界的小尾悄悄截掉。

这里原有 exact fast Gram 已包含在 \(J\) 内；\(N\) 是已有的有限 child Gram。\(T\) 只是在每个中心点作用于 child 变量的 proper taper，可含 child 动量 cap，但不含删除任意中心高频的输入投影。中心 cap 仅进入 fast graph／生成元的有界实现和第 3 节的完整列差；故 \(\Pi T^*T\Pi\) 在整个中心系数空间上仍可逆。采用单一移动尺度
\[
K(r)=r^{1/4},\qquad \Lambda_B(r)=\Lambda_C(r)=r^{3/4}.
\tag{7}
\]
[global ground column](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-global-ground-column.md) 的 GGC11–GGC13 是一套全局 moving-symbol／proper-kernel 构造。此处将最后的 ground 输入换成完整 \(\Pi\)，不引入连续响应旋转。完整窗口的任意固定阶 child 词界支付 moving cutoff、其实际导数和有限 Gram；ground 有限矩所要求的 \(\alpha>8/9\) 因而不适用于这里。

四个递归比率为 \(r^{-3/4},r^{-5/4},r^{-1/2},r^{-1}\)。固定深度 256 的 bounded graph／Gram 余项为 \(O(r^{-124})\)，固定 Taylor 阶数与 proper-kernel 尾按所需源阶数一次选定。所有窗口词均以算子范数估计，没有维数或能级间距因子。正常形的合法全局 cutoff flow 原样保留；下文只在受 cap 的输入上估计其与恒等的差。

### 真实 chart 差的估计

令 \(D=V_1-I_0\)。不能从有限源 polar jet 推断 \(D\) 在任意中心频率上小。对其完整输入作 proper 中心 cap 后，可以直接估计真实坐标变换。

[normal chart transfer](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/binary-normal-chart-transfer.md) 的 (2)–(5) 使用 \((mJ+K_e)^{-1}\)。在 \(|B|\lesssim K\)、\(K/m\ll1\) 上，该逆的收敛 Neumann 展开和隐函数方程的 \(cm\) 下界给统一导数界；不将其中的固定 \(O_K\) 直接当成移动尺度结论。

以 \(t=\sqrt m\,z\) 表示规范化 fast 变量，实际位移满足
\[
\delta(C,B)=O(Km^{-3}|t|^2),\qquad
\delta t=O(K^2m^{-2}|t|)+O(Km^{-4}|t|^3),
\tag{8}
\]
Clifford gauge rotation 为 \(O(Km^{-5/2}|t|)\)。半密度由同一个 Jacobian 控制。沿真实 chart 的微分同胚路径用基本微积分公式，保留运输、半散度及 Clifford 三项。固定 small cone 的 separated quadratic band 和 Kato 映射给沿路径一致的有限 fast 加权 Sobolev 矩；这里估计的是实际源列，不假设未知 parent fast 分量为 Gaussian。

在 \(p_{C,B}\) 的 \(r^{3/4}\) cap 上，得到

| 完整列中的项 | 远端算子大小 |
| --- | --- |
| slow-base 位移乘 slow 动量 | \(K m^{-3}\Lambda=r^{-2}\) |
| fast 坐标运输和半密度 | \(K^2m^{-2}=r^{-3/2}\) |
| Clifford gauge rotation | \(Km^{-5/2}=r^{-9/4}\) |
| leading fast graph \(m^{-2}p\) | \(r^{-5/4}\) |
| 正常形纯中心生成元 \(m^{-2}p_C\) | \(r^{-5/4}\) |

旧 covariant fast 线与新 quadratic fast 线也不能等同。两者在 commuting child tuple 上一致；[covariant fast moment](https://github.com/TheorySwampland/bfss-matrix-model/blob/5394bf6c33dceef59993e4a8b5145716daa3bcfa/research/bfss-higher-rank-excited-states/work/covariant-fast-moment.md) 的 Banach 值二阶／commutator-ideal 论证给其有限 oscillator 图差 \(O(K^2m^{-2})\)。对同一个 scalar section 取正 overlap 固定相位。旧 conic cutoff 与新 sublinear cutoff 的差，则由完整 \(\Pi\) 的任意固定阶尾支付。

每个固定普通中心交换子另增一幂 \(r^{-1}\)。这些导数先在几何系数空间定义，再限制到原物理扇区；不要求单个中心导数保持普通旋转标签。

## 3. 保持旧正交分解的坐标变换

取带 nested plateau、proper kernel 和双侧内 buffer 的中心 cap \(\chi\)。使用实 Weyl symbol 和对称 proper-kernel cutoff，使 \(\chi\) 及下文更宽的 \(\chi_+\) 自伴。另取旧物理半径上的实乘子 \(\Phi(\widetilde r)\)，近旧 Dirichlet 边界为零、远端为一。

各内径向 buffer 均由固定的 \(r/R_0\) 或 \(\widetilde r/R_0\) profile 选取，过渡宽度与 \(R_0\) 可比，故其第 \(j\) 阶导数为 \(O(R_0^{-j})\)；下列远端图常数不借用会随起点增长的固定宽度 collar 界。旧构造精确给
\[
\Phi I_0=I_0\phi(r),\qquad [\Phi,P_0]=0.
\tag{9}
\]
定义
\[
\boxed{
V_0=I_0+\Phi D\chi,\qquad
S=I_0^*V_0,\qquad G=Q_0V_0.
}
\tag{10}
\]
\(V_0\) 不要求等距，也不用于定义新正交投影。全部 Feshbach 运算继续使用 (1)。因此本次没有新增 \((V_0^*V_0)^{-1/2}\) 或它的 Hamiltonian 源。

第 2 节的完整列差、proper-kernel Schur 界，以及原 exact Gram 的收敛级数给
\[
S-I:H^j_b\longrightarrow H^j_{b+5/4},
\qquad
\operatorname{ad}_{p_C}^{\alpha}(S-I):L^2_b\longrightarrow
L^2_{b+5/4+|\alpha|}.
\tag{11}
\]
取更宽的 nested cap，右侧 cap 从 \(H^{-1}\) 到 \(L^2\) 费用至多为 \(r^{3/4}\)，故
\[
\boxed{G:Y_b\longrightarrow L^2_{{\rm phys},b+1/2}.}
\tag{12}
\]
式 (11)、(12) 的常数是固定多项式。\(\Phi\) 保证输出在旧边界邻域严格为零，\(\chi\) 的双侧 buffer 保证伴随的相同性质；所用 \(S,S^*\) 及其逆均保持实际零迹。不是把跨边界的小尾直接截掉。

式 (11) 也对伴随 \((S-I)^*\) 的 \(X_q\) 图成立。以 \(X_{-(b+5/4)}\to X_{-b}\) 的伴随界作对偶，得到后面实际使用的 \(S-I:Y_b\to Y_{b+5/4}\)；负阶延拓不依赖正阶 Sobolev 界的形式外推。

还需把列送入实际物理 form 域。对 capped 完整列差，实际 charge 中的 slow 动量至多费用 \(r^{3/4}\)，fast 导数与 \([C,Y_f]\) 至多费用 \(r^{1/2}\)，child 的二次乘子至多费用 \(K^2=r^{1/2}\)。将这些作用逐项放在第 2 节的列差上，最坏为 \(r^{3/4}r^{-5/4}=r^{-1/2}\)；系数导数及固定深度余项更小。\([Q_\alpha,\Phi]\) 的实际 collar 项另保留。因此 \(\Phi D\chi:L^2_b\to\mathcal D_{{\rm phys},b+1/2}\)，从旧 \(I_0:X_b\to\mathcal D_{{\rm phys},b}\) 得 \(V_0:X_b\to\mathcal D_{{\rm phys},b}\)。反向抽取 \(I_0^*:\mathcal D_{{\rm phys},q}\to X_q\) 的既有界给 \(I_0:Y_b\to\mathcal D^*_{{\rm phys},b}\)；再以精确 \(V_0=I_0S+G\) 和 (12) 得 \(V_0:Y_b\to\mathcal D^*_{{\rm phys},b}\)。这支付后面 \(HV_0\) 与 \(V_0K_{\rm nf}\) 的形式域，而不从小 \(L^2\) 范数猜测域保存。

外部起点满足 \(C_{\rm pol}R_0^{-5/4}<1/2\) 后，\(S\) 在全部预定有限图上由 Neumann 级数求逆。令
\[
f=S^{-1}u.
\tag{13}
\]
它仍在原完整有限 child 窗和原对称扇区。物理重建精确为
\[
\boxed{\Psi_{\rm ext}=V_0f+\bigl[Q_0\Psi_{\rm ext}-Gf\bigr].}
\tag{14}
\]
方括号属于旧完整补空间；一般 \(f\ne V_0^*\Psi_{\rm ext}\)。原 \(c\)、保守匹配矩阵与完整出射振幅均未改变。

## 4. 完整列修补的实际 Hamiltonian 源

以 \(\Delta_j=HV_j-V_jK_{\rm nf}\)、\(\Delta_I=HI_0-I_0K_{\rm nf}\) 记源。所有式子先在共同光滑源核上使用，再用以下实际图界延拓。由 (10) 得精确乘积公式
\[
\boxed{
\Delta_0
=\Delta_I+\Phi(\Delta_1-\Delta_I)\chi
+\Phi D[K_{\rm nf},\chi]+[H,\Phi]D\chi.
}
\tag{15}
\]
在远端 \(\Phi=1\) 时，还可写成
\[
(\Delta_0-\Delta_1)f
=-HD(1-\chi)f+D(1-\chi)K_{\rm nf}f.
\tag{16}
\]
第二项直接对 \(K_{\rm nf}f\) 使用高频尾，不把 \(\chi\) 与 \(K_{\rm nf}\) 交换后删除其交换子。

同一 \(f\) 从 (11)、(13) 继承旧实际 PM 图，以及精确分解
\[
f=S^{-1}P^2u+S^{-1}(1-P^2)u.
\tag{17}
\]
其两部分分别保留 [前节 (12)–(17)](actual-source-graph.md) 的低滤波预算和两幂改善。于是新列中的有限 post-five jet 在这个实际 \(f\) 上具有六权 \(L^2\) 源预算。

高频修补还需要 Hamiltonian 图，不能由 \(D\) 的小 \(L^2\) 范数推出。实际列构造的 crude capped Hamiltonian 界及裸中心二阶项给某个固定 \(J_0\)：
\[
\|r^bHDg\|\le C_{\rm pol}
\sum_{j\le J_0}\|r^{b+4}p_C^jg\|.
\tag{18}
\]
这是对完整 finite-window 列的 tame 界。正常形 flow、有限 fast 源扩张、物理密度和已有 exact Gram 均在其中。

在远环域，PM 图与严格 cap \(r^{3/4}\) 给
\[
\|p_C^j(1-\chi)f\|_{\mathcal A_R}
\le C_{j,m,\rm pol}R^{j/2-m/4}\mathcal N_R.
\tag{19}
\]
\(\mathcal N_R\) 的平方和由同一个旧实际重建和内 collar 源控制。每个预定源阶数 \(L\)，一次取 \(m>4(L+4+J_0/2)\) 即可支付 (16) 第一项；第二项只增加两个中心导数和固定 child 词。非局域 proper-kernel 尾用相同固定权重的 Schur 界支付。

内 buffer 上 \(1-\chi\) 不是高通；这部分、\([H,\Phi]D\chi\)、原内截断及原 exact kernels 返回的尾均保留在 \(\mathfrak S\) 中。较大固定 collar 外的深 kernel 返回可取所需更高阶，计入远端余项。所有 inner 项都是同一场的实际线性像，不是新自由源。

因此，完整物理缺陷在该实际 \(f\) 上可分为
\[
\Delta_0f=\Phi\Delta_5f+e_6(f)+s_{\rm in}(f),
\qquad
\|e_6(f)\|_{L^2_{{\rm phys},b+6}}
\le C_{\rm pol}(\|f\|_{X_b}+\mathfrak S),
\tag{20}
\]
其中完整五阶列定义为
\[
\boxed{\Delta_5=J\mathcal U^*T\,a(1-\Pi)\mathcal M\Pi N.}
\tag{21}
\]
将 \(a\) 放在 \(J\) 之后的输入侧，避免无说明地穿过中心非局域 kernel。\(s_{\rm in}\) 的完整返回纳入同一个 \(\mathfrak S\)。

## 5. 五阶激发二聚体源的完整返回

首先，(21) 是全输出的五阶列：
\[
\Delta_5:L^2_b\longrightarrow L^2_{{\rm phys},b+5}.
\tag{22}
\]
它不因选择 \(\Pi\) 而消失。由原有等距性，仅在原 \(V_1\) 上有
\[
V_1^*\Delta_5
=N\Pi(T^*T-1)\,a(1-\Pi)\mathcal M\Pi N.
\tag{23}
\]
右侧由完整窗口的固定词尾估到任意预定更高阶，所有简并及跨能级项都还在乘积内。

要转回旧 retained 分量，使用
\[
I_0^*\Delta_5=V_1^*\Delta_5-D^*\Delta_5.
\tag{24}
\]
取更宽的自伴 \(\chi_+\)，分解第二项的输出。低频部分 \(\chi_+D^*\Delta_5=(D\chi_+)^*\Delta_5\) 由完整列差多得 \(5/4\) 权，故实际落在 \(L^2_{b+25/4}\)。

对高频部分，记 \(k=D^*\Delta_5f\)、\(\mathcal P_{b,J}(f)=\sum_{j\le J}\|r^{b-j/2}p_C^jf\|\)。实际复合提取有输出图
\[
\boxed{
\sum_{j\le J}\|r^{b+5-j/2}p_C^jk\|
\le C_{J,\rm pol}\mathcal P_{b,J}(f).
}
\]
此处中心微分保持同阶；增加的是 child／fast 的固定词阶，已在 \(C_{J,\rm pol}\) 中支付。复合列在中心是零阶的 capped graph／proper-kernel／真实 chart 运输，不能一面额外花费固定中心导数，一面保留同一径向权重。证明逐项通过真实 chart 链式法则、fast bra 的有限矩、\(T\)、正常形 flow 和已有 exact Gram。一次中心微分至多增加一次总输入微分；kernel 的输入／输出相位导数抵消，留下的 coefficient 导数增加 \(r^{-1}\)。child 源 \((1-\Pi)\mathcal M\Pi\) 的全部固定词有完整窗口预算，\(a\) 的导数也只改善逆半径。因而没有将第 \(j\) 阶输出付成第 \(2j\) 阶输入。

再用 (19) 的严格高频增益，\((1-\chi_+)k\) 可取得任意预定的更高权，内 buffer 部分仍单列到 \(\mathfrak S\)。这支付所需六权，而不假设 \(D\) 在未 cap 的任意高频上小。

故对同一个实际 \(f\)，
\[
\|I_0^*\Delta_5f\|_{L^2_{b+6}}
\le C_{\rm pol}(\|f\|_{X_b}+\mathfrak S).
\tag{25}
\]
物理 \(\Phi\) 通过 (9) 精确传到左侧旧系数空间；其 inner 部分保留。另一条完整返回由旧实际一权界 (5) 直接支付：
\[
\|B_0^*R_0Q_0\Phi\Delta_5f\|_{Y_{b+6}}
\le C_{\rm pol}\|f\|_{L^2_b}.
\tag{26}
\]
这里使用的是同一个完整 \(Q_0\) 逆，不是孤立 fast 或某个选定 child block 的逆。五阶源没有被删掉，而是其实际 retained 反馈获得了额外衰减。

## 6. 同一候选的精确正常形方程

定义运输因子与完整源映射
\[
\mathcal C_E=S-B_0^*R_0G,
\qquad
\mathcal D_E=I_0^*-B_0^*R_0Q_0.
\tag{27}
\]
旧块分解给 \(\mathcal D_E(H-E)=F_EI_0^*\)。它不要求新列等距，因此精确有
\[
F_ES=\mathcal C_E(K_{\rm nf}-E)+\mathcal D_E\Delta_0.
\tag{28}
\]
由 (5)、(12)，\(B_0^*R_0G:Y_b\to Y_{b+3/2}\)；再结合 (11)，可取多项式起点使
\[
\|\mathcal C_E-I\|_{Y_b\to Y_b}
\le C_{\rm pol}(R_0^{-5/4}+R_0^{-3/2})<\tfrac12.
\tag{29}
\]
这在所需全部有限权重上给 \(\mathcal C_E^{-1}\)，不需要新补空间 gap 或新的指数加权逆。

将 (2)、(13) 代入 (28)：
\[
\boxed{
(K_{\rm nf}-E)f
=\mathcal C_E^{-1}\bigl(s_0-\mathcal D_E\Delta_0f\bigr)
=s_{\rm nf}.
}
\tag{30}
\]
式 (20)、(25)、(26) 及原内源的完整返回证明 (4)。这一顺序先独立支付实际源，尚未使用新的 current 正性；没有循环论证。原补空间场始终由 (14) 保留。

## 7. 形式源的 current 配对

现在才对同一个 \(f\) 再用平滑滤子 \(P=\phi(K_0)\)。令 \(h_f=(1-P^2)f\)，由 (30) 得
\[
h_f=\frac{1-P^2}{K_0-E}
\bigl(s_{\rm nf}-aM_\Lambda f\bigr).
\tag{31}
\]
六权形式源和有限窗零阶势给 \(h_f\in H^1_{b+5}\)。与已运输的实际 PM 图 \(H^3_{b-3/2}\) 插值，得到
\[
\boxed{h_f\in H^2_{b+7/4}.}
\tag{32}
\]
这一步发生在完整源预算之后，不要求 \(S^{-1}P^2u\) 仍是某个谱低频向量。

### 低频的实际 Dirichlet 预算

在径向 half-density 中，
\[
K_0=H_\Lambda+T,
\quad T=-\tfrac12\partial_r^2+\frac{D_{\rm ang}}{2r^2},
\quad D_{\rm ang}|_\ell=(\ell+3)(\ell+4)\ge12.
\tag{33}
\]
\(T\) 与 \(H_\Lambda\) 强对易。设 \(\phi\) 的谱支撑上界为 \(L\)，\(|\phi|\le1\)，\(v=P^2f\)。联合谱演算直接给
\[
\|Tv\|\le\sqrt L\,\|T^{1/2}f\|,
\qquad \|v'\|\le\sqrt2\,\|T^{1/2}f\|.
\tag{34}
\]
这里没有交换 \(p_C\) 与滤子。原 Dirichlet 波传播的有限速度函数演算还给 \(\|r^{-5/2}v\|\le C_{\rm pol}\|r^{-5/2}f\|\)。再用实际方程 \(v''=D_{\rm ang}r^{-2}v-2Tv\)，有
\[
\|r^{-5/2}v''\|
\le 2\sqrt L R_0^{-5/2}\sqrt{T_C[f]}
+C_{\rm pol}R_0^{-2}\|r^{-5/2}f\|.
\tag{35}
\]

取
\[
\mathscr A=D_C+\tfrac59 aD_\Lambda.
\tag{36}
\]
径向 \(D_C=-i(r\partial_r+1/2)\)，九维中心表示则为 \(-i(C\cdot\partial_C+9/2)\)，二者酉等价。一般 \(\mathscr A P^2f\) 不满足零 Dirichlet 迹，因此用 \(\mathscr A_\eta=\eta\mathscr A\eta\)，\(\eta\) 在内边界附近为零。选择原 \(\zeta\) 和 (10) 的左 buffer，使整个 \(f\) 在该过渡区域为零；于是 \(\mathscr A_\eta f=\mathscr A f\)，但低、高频各部分均以合法零迹测试处理。若另取外部场截断，则完整保留其 \([T_C,\eta]\) 源。

令 \(N_f=\|f\|_{X_{-5/2}}\)、\(W_f=\|r^{-5/2}f\|^2\)。由 (32)、(34)、(35)，
\[
\|\mathscr A_\eta f\|_{X_{-7/2}}
\le C_{\rm pol}\left[
R_0^{-5/2}\sqrt{T_C[f]}+R_0^{-1}(N_f+\mathfrak S)\right].
\tag{37}
\]
结合 (4) 的 \(b=-5/2\)、\(N_f^2\le C(W_f+R_0^{-5}T_C[f])\) 及 Young，不论 \(s_{\rm nf}\) 是否具有 \(L^2\) 表示，都有
\[
\boxed{
2|\operatorname{Im}\langle\mathscr A_\eta f,s_{\rm nf}\rangle|
+C|\operatorname{Re}\langle af,s_{\rm nf}\rangle|
\le\varepsilon T_C[f]
+C_{\rm pol,\varepsilon}(R_0^{-1}+R_0^{-5}+R_0^{-6})W_f
+C_{\rm coll}\mathfrak S^2.
}
\tag{38}
\]
其中 \(\|af\|_{X_{-7/2}}\le CR_0^{-6}N_f\)。整个证明只使用 \(\mathcal C_E^{-1}\) 在 \(Y_{7/2}\) 上有界，没有微分这个逆，也没有将它升级成 \(L^2\) 算子。

## 8. 实际端部 bulk 与停止线

[完整 child 正下界](escape-framework.md) 的 F.12 压缩到整个 \(\Pi\) 后仍给
\[
M_\Lambda+\tfrac19i[H_\Lambda,D_\Lambda]
\ge \tfrac1{18}H_\Lambda-\tfrac{592}{27}I
+\Pi\left(\tfrac1{16}|\nabla U|^2+\tfrac1{12}T_B+\tfrac16U\right)\Pi.
\tag{39}
\]
有限窗的 \(D_\Lambda\) 有固定词范数。混合项 \(i[T_C,a]D_\Lambda\) 用未加权 \(T_C\) 吸收，剩下 \(C_{\rm pol}r^{-12}|f|^2\)。\(a^2i[M_\Lambda,D_\Lambda]\) 用完整有限矩阵范数控制；其中明确包含
\[
i[M_\Lambda,D_\Lambda]
=\Pi i[\mathcal M,D_2]\Pi
-i\Pi\mathcal M(1-\Pi)D_2\Pi
+i\Pi D_2(1-\Pi)\mathcal M\Pi.
\tag{40}
\]
两个跨窗项没有被齐次公式删掉。

选择多项式起点后，实际 \(f\) 的模型 bulk 因而满足
\[
\mathcal J[f]:=\langle f,i[K_{\rm nf},\mathscr A]f\rangle
\ge\alpha T_C[f]+\beta\langle f,aH_\Lambda f\rangle
-C_0\langle f,af\rangle,
\quad\alpha\ge\tfrac32,\quad\beta=\tfrac5{18}.
\tag{41}
\]
混合项从对称反对易形式 \(i[T_C,a]=\tfrac12\{p_C,\nabla a\}\) 作 Young，其零阶导数已包含在内。加权能量在径向 half-density 中的精确实部是
\[
E\mathcal W_a
=\frac12\int a\bigl(|f'|^2+D_{\rm ang}r^{-2}|f|^2\bigr)
-\frac14\int a''|f|^2
+\mathcal H_a+\langle f,a^2M_\Lambda f\rangle
-\operatorname{Re}\langle af,s_{\rm nf}\rangle,
\]
其中 \(\mathcal W_a=\langle f,af\rangle\)、\(\mathcal H_a=\langle f,aH_\Lambda f\rangle\)。还原九维中心表示时，同一式子的加权动能为 \(\frac12\int a|\nabla_C f|^2\)，其量子项相应为 \(-\frac14\int\Delta_Ca|f|^2\)；不能将这两种表示混用。

令 \(a_{R_0}=\sup_{r\ge R_0}a(r)\)。在 \(a_{R_0}\|M_\Lambda\|\le1\)、\(|a''|\le4a\) 后，某个固定 \(C_1\) 给
\[
E\mathcal W_a\le a_{R_0}T_C[f]+\mathcal H_a+C_1\mathcal W_a
+|\operatorname{Re}\langle af,s_{\rm nf}\rangle|.
\]
故 (41) 给
\[
\mathcal J[f]+\beta|\operatorname{Re}\langle af,s_{\rm nf}\rangle|
\ge (\alpha-\beta a_{R_0})T_C[f]
+\beta(E-C_1-C_0/\beta)\mathcal W_a.
\]
再代入精确带源 current 与 (38)，将其 bulk 小量取到至多 \(\beta\mathcal W_a\)，即可保持固定门槛；不用让外部起点依赖 \((E-E_*)^{-1}\)。因此存在固定 \(E_*,c>0\)，对 \(E>E_*\) 及充分大的多项式起点，
\[
\boxed{
T_C[f]+c(E-E_*)\langle f,af\rangle
\le C_{\rm coll}(E,\Lambda,R_0)\,\mathfrak S^2.
}
\tag{42}
\]
这是一条作用于**同一个实际匹配候选**的带源端部估计。所有 current 恒等式可先用同一场的外截断，再用已有物理矩、运输后的导数图取极限。没有把任意测试源的辐射性质当成候选态的结论。

式 (42) 的右侧没有消失：它是原候选的实际核心／内界面注入及完整返回。把它设为零会错删真实匹配问题。因此本次完成的是“完整第五阶模型能够用于原实际场”的子关口，**不是**实际共同核单射。

下一步应把这个已支付的 binary current 接到同一界面的其余 cluster 与核心返回上。原固定扇区仅是第一处实际运输检验；SU(3) 正点谱上界还需所有物理标签、高 child 阈值及增长核心的一致控制。单独提高远端余项阶数已不再是当前优先缺口。

本次全程为解析推导，未运行数值验证；旧尝试和 BFSS 主仓保持只读。未使用新的物理 resolvent 虚部边界值，散射完备性也未被用来替代核判定。

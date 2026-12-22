# 固定近根下四次全连通项与分裂项的抵消

沿用[完整余项 (2)](folded-bulk.md) 的系数、两个分离磁源和 Ward 权重。令 \(D_{4,+}=C_{4,+}+S_+\) 为[四次系数 (3)](reflected-split.md) 中含中心点一族的完整读数，\(D_{4,-}=C_{4,-}+S_-\) 为三个横向点一族的完整读数。\(C_{4,\pm}\) 只收本族取向加权的六点全连通累积量。在原临界自由态有
\[
 D_{4,+}=o(\chi_R),\qquad D_{4,-}=o(\chi_R),\qquad
 D_{6,\mathrm{native}}=o(\chi_R),\qquad Q_{\mathrm{div}}=o(\chi_R).
 \tag{1}
\]
这四个结论沿全部尺度成立。特别是在前次构造的同一非零接触检验和同一列尺度上，
\[
 \frac{C_{4,+}}{S_+}\longrightarrow-1,\qquad
 \frac{C_{4,-}}{S_-}\longrightarrow-1 .
 \tag{2}
\]
两项的分母分别为正、负 \(\Theta(\chi_R)\)。这在每个四次族内找到了付清该发散量级的六点贡献。(1) 使用下述 Ising cache 的固定近根结果；该结果的使用范围限于有界程局部插入。

## 从两根的避让率到有界程偶算符

取相邻格点 \(u,v\)，两条独立原生电流带源 \((u,y)\) 与 \((v,z)\)。令 \(\epsilon(L)\) 为其并图中 \(u,v\) 不通的概率上确界，对键的方向和满足 \(\operatorname{dist}_\infty(\{y,z\},\{u,v\})\ge L\) 的端点取上确界。根距始终为一。Ising cache 在临界无限自由态得到 \(\epsilon(L)\to0\)。在 \(rG(re_1)\to0\) 分支，该推导在两份单源向无穷延伸的电流并图中证明两根由一条有限路径接通，再对固定见证盒取有限远端极限。在其余分支，轴向二点和发散，径向分块给出同一结论。Panis 定理 3.1 提供有源电流的局部极限；近根的接通结论另依赖仓库中的论证。[固定近根结果 (2)](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/current-ergodic-intersection.md) · [轴向分支](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/native-ray-recurrence.md) · [Panis 定理 3.1](https://arxiv.org/html/2406.15243v2#S3.SS1)

写 \(E_e=\sigma_u\sigma_v\)。精确 switching 将 \(\operatorname{Cov}(E_e,\sigma_y\sigma_z)\) 分成两项。一项为 \(G(u-y)G(v-z)\) 乘上述并图避让率，另一项交换 \(y,z\)。两项均非负。可由四点累积量恒等式验证：每个配对的二点积乘接通率都等于 \(-\kappa_4/2\)。因此固定根的结论正好乘在真实的两个交叉配对上。

对任何固定有界程偶算符 \(T\)，存在有限集中的非负权 \(w_e(T)\)，使
\[
 |\operatorname{Cov}(T,\sigma_y\sigma_z)|
 \le \sum_e w_e(T)\operatorname{Cov}(E_e,\sigma_y\sigma_z).
 \tag{3}
\]
简述其有限图证明。在 FK 边变量中令 \(p=1-e^{-2\beta_c},L_e=2\omega_e/p-1\)。以若干内部路径实现任一局部偶单项式的奇边界 \(A\)，路径边集按模二计为 \(E_A\)。给定自旋，\(L_A=\prod_{e\in E_A}L_e\) 的均值为 \(\sigma_A\)；给定 FK 图，\(\sigma_y\sigma_z\) 的均值为递增事件 \(\mathbf1_{y\leftrightarrow z}\)。两次条件化将原协方差写成 \(\operatorname{Cov}_{FK}(L_A,\mathbf1_{y\leftrightarrow z})\)。把 \(L_A\) 的各边振幅记为 \(v_e\)，则 \(\sum_e v_e\omega_e\pm L_A\) 均递增。FK 正关联及单边恒等式 \(\operatorname{Cov}_{FK}(\omega_e,\mathbf1_{y\leftrightarrow z})=(p/2)\operatorname{Cov}(E_e,\sigma_y\sigma_z)\) 给出 (3)，再对 \(T\) 的 Walsh 系数求和。支撑可以和源区重叠。[固定窗口的逐系数估计 EC6–EC15](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-conformal-limit-phase-2-session-9/work/even-core-thermal-envelope.md)

因此对位于固定宏观紧集的锚点 \(x\) 及 \(1\ll L\le R\)，有
\[
 |\operatorname{Cov}(T_x,F_fF_g)|
 \le C u_R^2\left[\epsilon(L)+\frac{\chi_{L+c}}{\chi_R}\right].
 \tag{4}
\]
若两端离所有局部键都至少 \(L\)，用 \(\epsilon(L)\) 乘两条质量各至多 \(C\chi_R\) 的腿。若任一端进入局部键的 \(L\) 邻域，该腿的质量至多 \(C\chi_{L+c}\)，另一腿仍至多 \(C\chi_R\)。\(c\) 只取决于插入半径。这里 \(u_R=\chi_R/A_R,\ A_R^2=R^3\chi_R\)，光滑源可以有符号。在相距至少 \(\rho R\) 的应变区与源区之间，只需 (4) 第一项，取 \(L=\lfloor\rho R/2\rfloor\)。一般情形先固定 \(L\) 送 \(R\to\infty\)，再送 \(L\to\infty\)。这给任何固定有界程偶通量的两源反应 \(o(u_R^2)\)，并对所用锚点一致。

## 在各自的四次族内取散度

固定一个四次族，或取完整的原六次项。记 \(p_x=\sigma_x\)，\(c=(\sigma_{x+i}:i\in T_\perp),\ T_\perp=\{\pm e_2,\pm e_3\}\)，\(d=d_x\)。在原态 Wick 排序后，每一族仍是
\[
 d\,[p_x A(c)+B(c)] .
\]
\(A\) 自旋翻转偶、\(B\) 奇，二者在横向正方形的二面体群下不变。记 \(e_j(c)\) 为横向四个自旋的初等对称多项式。当 \(d\ne0\)，一自旋条件均值 \(m_x=\tanh(\beta_c\sum_{z\sim x}\sigma_z)\) 等于 \(m_T=\tanh(\beta_c e_1(c))=a_1e_1(c)+a_3e_3(c)\)，其中 \(a_3=[\tanh(4\beta_c)-2\tanh(2\beta_c)]/8<0\)。横向群在单点和三点子集上分别传递；任何奇且群不变的 Walsh 多项式均落在 \(e_1,e_3\) 的张成空间。将 \(m_T A+B=\lambda e_1+\gamma e_3\) 作精确展开，取 \(k=\gamma/a_3,\ l=\lambda-k a_1\)，逐配置得到
\[
 d[p_x A+B]= k\, d p_x+l\, d e_1(c)+d(p_x-m_x)(A-k).
 \tag{5}
\]
\(d=0\) 时两边均为零。这是七点局部算符分解在每个 Wick 族上的单独应用。[七点星分解](https://github.com/TheorySwampland/ising-model/blob/36e3c9e22d37d20ee714ba5ce6797b92056a3e5d/research/critical-3d-ising-conformal-limit-gpt-6-astra-pro-3.3.10/work/virial-transfer.md)

前两项是固定双线性通量的后向散度；显式分量见[各方向的通量 (1)](shear-projection.md)。对 \(h\) 分部求和后，系数为有界的格上应变，锚点数为 \(O(R^3)\)。每个通量可减去原态均值，因为差分权重之和为零。(4) 给其 Ward 读数 \(o(R^3u_R^2)=o(\chi_R)\)，两项 \(Q^{(4)},Q^{(6)}\) 的有界程偶通量也分别服从此界。

(5) 的最后一项有自己的接触。对分离的两个磁源做一次单点条件期望，它在原 Ward 归一化下等于
\[
 \frac{R}{2A_R}\sum_x h(ax) f(ax)
   \langle d_x(1-m_T^2)(A-k)F_g\rangle+(f\leftrightarrow g).
 \tag{6}
\]
\(d_x\) 乘一个有界的面上偶记录，单外腿的反射差估计给 \(O(a u_R)\)：用反射核 \(G(y-x-e_1)-G(y-x+e_1)\) 乘磁源的奇部再求和即可，详见[折叠估计](folded-bulk.md)。因此 (6) 至多 \(C R^4 a u_R/A_R=O(1)\)，其锚点若在源外则为零。这个中间接触属于局部代数分解；完整得分的平移接触始终按此前的精确归一化计算。

由此，每一族有同一个可核查尺度预算
\[
 |D_{\rm family}|
 \le C[1+\chi_R\epsilon(L)+\chi_{L+c}],
 \qquad
 |D_{\rm family}|\le C_\rho[1+\chi_R\epsilon(\lfloor\rho R/2\rfloor)]
 \quad\text{（应变区有宏观缓冲时）}.
 \tag{7}
\]
(7) 证明 (1)。四次 Wick 期望只含本族的 \(\kappa_6\) 及 \(3|1\) 分裂，故用上次的 \(\Theta(\chi_R)\) 下界除 (1) 即得 (2)。同理，在六次族内，八点全连通与 \(5|1\)、\(3|3\) 分裂的**合计**为 \(o(\chi_R)\)。这里没有确定它们各自在 \(\chi_R\) 单位下的极限。

## 剩下的绝对精度

一般固定两源检验现在有 \({\cal D}_R/\chi_R\to0\)。固定近根输入给出 \(\epsilon(L)\to0\)，在一般临界情形没有给此证明可用的、足以恢复 \(O(1)\) 通量系数的速率或符号。对非零相对平移，通量还必须复现接触的**值**。例如在前次有宏观缓冲的非零检验上，若沿那些尺度竟有 \(\chi_R\epsilon(\lfloor\rho R/2\rfloor)\to0\)，(4) 将迫使完整通量趋零，和有下界的接触失配。精确目标是带符号的通量与接触之差 \(o(1)\)。[标量与剪切的分别估计](shear-projection.md)

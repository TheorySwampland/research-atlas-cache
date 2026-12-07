# 两个磁源下的完整带符号余项

沿用[点态比较和归一化](reflected-split.md)。取光滑紧支撑的 \(h,f,g\)，\(\operatorname{dist}(\operatorname{supp}f,\operatorname{supp}g)>0\)。体插入与源的支撑允许重叠。所有 Wick 积均按原无限体积自由态的累积量定义。下面在同一原态中折叠；有限自由盒用其自身的 Wick 系数，先取热力学极限，再取 \(R\to\infty\)。

## 同一通量约定下的目标

记 \(I\) 为三枚或五枚不同的面上相对位置。写 \(W_I(x)=:\prod_{i\in I}\sigma_{x+i}:\)。未加多极修正的余项为
\[
 B_x=d_x\sum_I b_I W_I(x). \tag{1}
\]
\(|I|=3\) 时 \(b_I\) 如[两族系数 (3)](reflected-split.md)，\(|I|=5\) 时 \(I=\{0,\pm e_2,\pm e_3\}\) 且 \(b_I=S^4/2\)。式 (1) 用到了平面反射：任何只含局部槽且含一次 \(d_x\) 的累积量都为零，所以 \(:d_x\prod_{i\in I}\sigma_{x+i}:=d_xW_I(x)\)。

按指定旧 attempt 的修正，令 \(Q_x^{(4)}\) 为四个横向邻点的 Wick 积，\(Q_x^{(6)}\) 为全部六个邻点的 Wick 积。将 (1) 的次数 \(m\) 部分（展开 \(d_x\)）写为 \(\sum_V b_V:\sigma_{x+V}:\)，设 \(t_m=(2m)^{-1}e_1\cdot\sum_V b_V\sum_{v\in V}v\)。使用的完整读数为
\[
 {\cal D}_R=\frac R2\sum_x h(ax)\,
 \left\langle\left[B_x+\sum_{m=4,6}t_m(Q_{x-e_1}^{(m)}-Q_{x+e_1}^{(m)})\right]F_fF_g\right\rangle . \tag{2}
\]
在两个分离磁源下，条件方差归一化的单点得分给出的接触恰为
\(\langle F_{D_a(hf)}F_g\rangle+\langle F_f F_{D_a(hg)}\rangle\)，其中
\(D_a k(u)=[k(u+ae_1)-k(u-ae_1)]/(2a)\)。通量的 Ward 误差就是 (2)，按得分减通量的约定取号。

四次部分的原态分拆包括 \(\kappa_6\) 和 \(3|1\) 两组局部槽各接一个外源的乘积。六次部分包括 \(\kappa_8\)、\(5|1\) 和 \(3|3\)。局部 Wick 排序排除了纯局部块，零场自旋翻转排除了奇总阶块。两个磁源可以按两种顺序分配，没有绝对值替换。

## 合并各阶的条件响应

对每个 \(x\)，关于过 \(x\) 的面作[反射折叠](reflected-split.md)。记 \(H\) 为开正半空间，\(A=(H\setminus J)\cup\mathrm{plane}\)，\(r=x+e_1\)。写 \(\langle\cdot\rangle_D,\langle\cdot\rangle_A\) 表示给定 \(J\) 后两个独立模型的期望。对任一磁源分解 \(F_f=F_f^-+F_f^+\)，其中
\[
 \begin{aligned}
 F_f^-&=A_R^{-1}\sum_{y\in H}[f(ay)-f(a\theta y)]D_y,\\
 F_f^+&=A_R^{-1}\left(\sum_{y\in H}[f(ay)+f(a\theta y)]S_y+
                              \sum_{y\in\mathrm{plane}} f(ay)\sigma_y\right).
 \end{aligned}
\]
单个体自旋差在反射下为奇，所以两个外源中恰有一个使用负分量。定义
\[
 P_x(f;J)=\langle D_r F_f^-\rangle_D,\qquad
 H_{I,x}(g;J)=\langle W_I(x) F_g^+\rangle_A .
\]
在第二式中，\(W_I\) 的系数始终取自原态。独立性和分部求和给出精确公式
\[
 \begin{split}
 {\cal D}_R={}&-R\sum_x h(ax)\sum_I b_I\,
    \mathbb E_J[ P_x(f;J) H_{I,x}(g;J)+P_x(g;J) H_{I,x}(f;J)]\\
 &+\sum_{m=4,6}t_m\sum_x D_a h(ax)\,\langle Q_x^{(m)} F_fF_g\rangle .
 \end{split}\tag{3}
\]
\(-R\) 来自 \(d_x=-2D_r\)。第二行取正号，因为 \(Q_{x-e_1}-Q_{x+e_1}\) 的移位落在 \(h\) 上。反射面随 \(x\) 移动。

对局部标签省略 \(x\)。记 \(K_A(U;g)=\kappa_A((\sigma_{x+i})_{i\in U},F_g^+)\)，\(\Delta_2(ij)=G_A(i,j)-G(i-j)\)，\(\Delta_4(U)=\kappa_A(U)-\kappa_{\rm orig}(U)\)，其中 \(G_A\) 的点位实际为 \(x+i,x+j\)。则
\[
 \begin{aligned}
 H_{I,x}&=K_A(I;g)+\sum_{\substack{P\subset I\\|P|=2}}\Delta_2(P)\,K_A(I\setminus P;g)
 &&(|I|=3),\\
 H_{I,x}&=K_A(I;g)+\sum_{\substack{P\subset I\\|P|=2}}\Delta_2(P)\,K_A(I\setminus P;g)\\
 &\quad+\sum_{\substack{U\subset I\\|U|=4}}
 \left(\Delta_4(U)+\sum_{\{P,P'\}\ {\rm pairing\ of}\ U}\Delta_2(P)\Delta_2(P')\right)K_A(I\setminus U;g)
 &&(|I|=5).
 \end{aligned}\tag{4}
\]
每个无序配对只计一次。令 \(M_A(t,s)\) 为面上局部槽和 \(F_g^+\) 在条件律下的矩母函数。取
\([M_A(t,0)/M_{\rm orig}(t,0)]\,\partial_s\log M_A(t,s)|_{s=0}\)
的多线性系数即得 (4)，外源与面上局部点重合时也适用。因此原态的全连通八点项及其全部分裂项，在 (3) 第一行中只需最高六阶条件累积量。第二行保留原有的有界程散度修正。

例如，单独取四次全连通项的一种折叠外腿 \(D_y,S_z\)，平面三点为 \(p,q,s\)。令 \(\alpha=\langle D_rD_y\rangle_D,\ b_{pq}=\langle\sigma_p\sigma_q\rangle_A,\ c_s=\langle\sigma_s S_z\rangle_A,\ k=\kappa_A(\sigma_p,\sigma_q,\sigma_s,S_z)\)。若 \(z\) 在面上令 \(S_z=\sigma_z\)。对真实联合律有
\[
 \kappa(D_r,D_y,\sigma_p,\sigma_q,\sigma_s,S_z)
   =\operatorname{Cov}_J(\alpha,k)
     +\sum_{\{i,j\}\subset\{p,q,s\}}\kappa_J(\alpha,b_{ij},c_{\{p,q,s\}\setminus\{i,j\}}).
 \tag{5}
\]
最后一个下标代表唯一剩余点。对给定 \(J\) 的累积量分拆可直接验证 (5)：两个 \(D\) 必须同块，四个其余槽或同块，或成两对。这也指出 (3) 中的难点。反射三点比较控制了 \(\operatorname{Cov}_J(\alpha,b_{pq})\) 的符号及大小，第三累积量和 \(\operatorname{Cov}_J(\alpha,k)\) 仍需联合估计。

## 在原归一化下可支付的误差

在固定宏观紧集上一致有
\[
 |\langle d_xW_I(x)F_fF_g\rangle|\le C_{I,f,g}a u_R^2,\qquad
 |{\cal D}_R|\le C_{h,f,g}\chi_R . \tag{6}
\]
给出第一式的局部证明。将 \(W_I\) 展成有限个奇次面上单项式 \(U\)。给定 \(J\)，\(|\langle\sigma_U S_z\rangle_A|\) 由
\(C_U\sum_{i\in U}\langle\sigma_i S_z\rangle_A\) 控制；这是零场铁磁偶矩的配对上界，将指定槽 \(z\) 与某个 \(i\) 配对，其余二点函数各至多一。面外不活跃的 \(S_z\) 取零。每个右侧二点函数随 \(J\) 减，非负的 \(\langle D_rD_y\rangle_D\) 随 \(J\) 增。由 FKG，乘积的期望至多为期望的乘积。后者的 \(A\) 腿涂抹后为 \(O(u_R)\)，因为面上 \(i\) 满足 \(\mathbb E_J\langle\sigma_i S_z\rangle_A=G(i-z)\)（这里 \(i\) 表示实际位置），固定大小的宏观盒的二点质量为 \(O(\chi_R)\)。此盒估计也直接来自 MMS 及固定倍率的 \(\chi_{CR}\lesssim_C\chi_R\)。

另一腿的正核为 \(K(y-x)/2\)。若 \(y-x=(n,w)\)，则反射源权差绝对值至多 \(2a n\|\partial_1 f\|_\infty\)。在 \(1\le n\le N=O(R)\)，
\[
 \sum_{n=1}^N n\,[G(n-1,w)-G(n+1,w)]\le 2\sum_{n=0}^N G(n,w).
\]
再对 \(|w|=O(R)\) 求和除以 \(A_R\)，得到 \(O(a u_R)\)。两腿给出第一式，无需 \(x\) 离开源区。

同一上界适用于每个次数内部按 \(d_x\) 两个取向合并后的原态全连通项和每一类分裂项。展开累积量为矩：含 \(d_x\) 而无外源的块因反射为零；含两个外源的块用刚证的局部界；若含一个外源，面上剩余因子有界，折叠的负腿给 \(O(a u_R)\)，另一块的外源必须配上一枚局部自旋，给 \(O(u_R)\)。其余纯局部矩有界。尤其 \(|I|=5\) 中的 \(3|3\) 分裂也在此界内。

对修正用如下有界程二腿估计。若 \(Q\) 是固定有界程、中心化的偶自旋多项式，则 \(|\langle Q_x F_fF_g\rangle|\le C_Q u_R^2\)。对偶单项式 \(\sigma_E\)，Switching 将 \(\operatorname{Cov}(\sigma_E,\sigma_y\sigma_z)\) 写成 \((E\triangle\{y,z\},\varnothing)\) 电流对中 \(y\not\leftrightarrow z\) 的归一化权重（\(y=z\) 时协方差为零）。此事件上 \(y\) 与某个 \(i\in E\) 相连；若 \(y\in E\)，可取 \(i=y\)。对这些选择取和并 switching \(y,i\)，得到上界 \(\sum_{i\in E}G(y-i)\langle\sigma_{E\setminus\{i\}}\sigma_z\rangle\)。对 \(z\) 作一次配对给出 \(\sum_{i\ne j\in E}G(y-i)G(z-j)\) 的固定常数倍，上界允许重复的外部与内部标签。线性组合、涂抹并使用固定宏观盒估计即得结论。(3) 第二行至多花 \(CR^3 u_R^2=C\chi_R\)。这证明 (6)。

还可在 **绝对的 Ward 精度** 去掉一项误差。在原四次 \(3|1\) 或六次 \(5|1\) 分裂中，若 \(d_x\) 在大块内，另一块为真实位置 \(x+s\) 的单点协方差。令 \(V_f(x)=\langle\sigma_xF_f\rangle\)，通过平移测试函数定义其实偏移插值：
\[
 V_f(x+t)=A_R^{-1}\sum_z G(z-x) f(a(z+t)).
\]
在有界的 \(t\) 上，\(k\) 阶导数为 \(O_f(a^k u_R)\)。将 \(V_f(x+s)\) 换成 \(t=0\) 处关于 \(s\) 的二次 Taylor 多项式，另一条带 \(d_x\) 的单外源累积量为 \(O(a u_R)\)。连同 Ward 权重，有限多个这类替换的总误差为
\[
 O(R^4a^3u_R\cdot a u_R)=O(\chi_R/R^3)=O(R^{-1}). \tag{7}
\]
这里保留一次和二次 Taylor 项；只冻结 singleton 会留下 \(O(\chi_R/R)\) 的误差。(7) 不涉及对三点或五点局部形状的连续插值。

## 精确缺口

令 \(S_\pm\) 是[同一检验上估出的两族四次分裂](reflected-split.md)。记 \(C_4\) 为原四次的六点全连通读数，\(C_6,S_{51},S_{33}\) 为原六次的八点全连通及两种分裂读数，\(Q_{\rm div}\) 为 (3) 第二行，全部含原系数和 Ward 权重。则需要的仍是
\[
 C_4+C_6+S_{51}+S_{33}+Q_{\rm div}
       =-(S_++S_-)+o(1).
 \tag{8}
\]
(3)–(4) 给出了可在同一 \(J\) 上估计 (8) 的条件期望。对构造的固定检验，两个分裂族分别为正、负 \(\Theta(\chi_R)\)；它们可能先互消，现有界并未确定 \(S_++S_-\) 的量级。(6) 只将完整和控制在 \(O(\chi_R)\)，(7) 支付了单点位置展开的误差。在 \(\chi_R\) 归一到一的单位中，(8) 的误差需要达到 \(o(1/\chi_R)\)。这仍是两磁源的平移 Ward 问题。

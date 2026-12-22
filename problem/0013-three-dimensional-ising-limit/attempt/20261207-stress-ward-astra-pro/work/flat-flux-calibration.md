# 平面切口的固定系数与真实磁源态

取 \(q=e_1\) 作平移方向，\(n=e_3\) 作切口法向。把同一个原生通量放在横截面为 \(N\times N\) 偶边长环面的无限圆柱中，沿 \(n\) 取转移。位移在切口上从 \(0\) 跳到 \(q\)。下、上两源光滑、紧支，各与切口隔开固定宏观距离。这个平面检验中，标准四、六次通量修正的权 \(D_{q,a}v_q\) 严格为零。仍有一个非平凡问题：原四、六次体项留下的有向键通量能否抵消接触。

## 不作拟合的剪切系数

记 \(S_0=\sinh(2\beta_c)\)，以 \(c_1,\ldots,c_4\) 记垂直于 \(q\) 的四个邻点自旋，\(p_x=\sigma_x\)。[原通量 (1)](shear-projection.md)的横向双线性系数 \(B\) 来自 \(p_xH(c)+K(c)\) 留下一个横向槽的 Walsh 系数，其中
\[
 H=\tfrac12[1+\cosh(2\beta_c\textstyle\sum c_i)],\qquad
 K=-\tfrac12\sinh(2\beta_c\textstyle\sum c_i).
\]
固定与正法向对应的槽 \(l\)，令 \(W=\sum_{i\ne l}c_i\)。对槽 \(l\) 取两种自旋值之差的一半，给出
\[
 B=\langle p_x\partial_{c_l}H+\partial_{c_l}K\rangle
    =-\tfrac12 S_0 r,\qquad
 r=\langle e^{-2\beta_c p_xW}\rangle,\qquad 0<r<1.                 \tag{1}
\]
这里 \(r\) 是翻转三根指定邻键的耦合符号后的配分函数比的自由体积极限。它在原模型中与格距无关。写 \(t=\tanh\beta_c,\ \xi=(1-t^4)/(1+t^4)<1\)，则 \(e^{-6\beta_c}\le r\le\xi\)。事实上，在真空高温子图中，该比值等于三键占用总数奇偶的符号均值。选一个恰含一条翻号键的单位方格，另一个方向可取 \(q\)。翻转方格四边保持源集、反转此符号，成对权重之比在 \([t^4,t^{-4}]\)。逐对比较并耗尽即得上界。正下界直接来自 (1)。

约定上半部向 \(+q\) 移一格的切口核是 \(KS\)，其中 \(S\) 为一步平移，\(K_{\sigma,\tau}=\exp(\beta_c\sum_x\sigma_x\tau_x)\)。原键通量在完整横截面精确给
\[
 \frac{B}{2a}\sum_x\sigma_{x,\mathrm{lo}}
       (\sigma_{x+q,\mathrm{hi}}-\sigma_{x-q,\mathrm{hi}}).
\]
这由原 \(J_n^q(x)=B(\sigma_{x-q}-\sigma_{x+q})\sigma_{x+n}\) 横向换元得到，正号沿用 \(\mathcal D=\mathcal C+\) 通量。可先在上半部远端把位移截为零，再送该截面至无穷：固定横宽的正转移有谱隙，远端剪切的真空均值因反射为零。

写 \(T=DKD,\ V=T^{-1/2}DK^{1/2}\)，其中 \(D\) 含同层配分权的一半，\(V\) 幺正且与 \(S\) 对易。以下保留无限自由态的 \(B\)，在圆柱上测同一局部通量。端点平移算符为 \(J_{\rm end}=(S-S^{-1})/2\)。在 \(V\) 坐标中记 \(J_1\) 为按单个 Pauli \(X\) 翻转校准的最近邻行电流。线性重接核 \((\beta_c/2)\sum_x(Z_x K Z_{x+q}-Z_{x+q}K Z_x)\) 在该坐标、除去两侧转移后为 \((2\beta_c/S_0)J_1\)。可在一个翻转位于 \(x\) 的向量上检查常数，向 \(x-q\) 和 \(x+q\) 跃迁的系数分别为 \(\pm\beta_c/\sinh(2\beta_c)\)。在一般翻转数上同一个反对称最近邻跳跃只交换异号相邻对。故原生通量是 \(-rJ_1/a\)，而精确接触是 \(J_{\rm end}/a\) 的矩阵元。[转移核和取向](https://github.com/TheorySwampland/research-atlas-cache/blob/65ed54f372525e14fe401972f762388e156bd37e/problem/0013-three-dimensional-ising-limit/attempt/20261202-comparator-b-d/work/flat-shear-transfer-current.md) · [行电流的占据基](https://github.com/TheorySwampland/ising-model-cache/blob/e75310ddb82db2f9cbb4cd447a27ee8d23995091/research/critical-3d-ising-stress-renormalization/work/planar-momentum.md)

## 在同一份正磁源谱测度中比较

令 \(p\) 为 \(S\) 的总动量，令 \(j\) 为 \(J_1/i\) 的本征值，再以 \(m_X\) 记切口 \(X\) 基中负自旋的总数。三者对易。若用行 Fourier 占据数 \(n(k)\)，则 \(j=\sum_k n(k)\sin k\)，而 \(e^{ip}=\exp(i\sum_k k n(k))\)，各行采用其翻转数决定的边界条件。

先用一个正的下磁源及其法向镜像制备同一个中点态 \(\psi\)，在切口两侧各含相应的半步转移。再把上源沿 \(+q\) 平移 \(m\) 格，其坐标态为 \(S^{-m}\psi\)。以 \(d\mu=\|d\Pi_{p,j,m_X} V^*\psi\|^2\) 记共同谱测度，保留磁源的 \(A_R^{-1}\) 归一化。取实部即有精确式
\[
 \mathcal C_{\rm flat}=R\int\sin p\,\sin(mp)\,d\mu,\qquad
 \mathcal D_{\rm flat}=\mathcal C_{\rm flat}-
                       rR\int j\,\sin(mp)\,d\mu .                    \tag{2}
\]
这保留两枚磁源制备出的原态谱权。单翻转扇区有 \(j=\sin p\)，其中留下接触的固定比例 \(1-r\)。下面直接估计真实磁源给这个扇区多少权重。

取切口中横坐标 \(x_2\) 为偶的全部 \(M=N^2/2\) 个站，记为 \(L\)。任取 \(A\subseteq L\)，则
\[
 \big|\langle V^*\psi,\prod_{x\in A}X_x\,V^*\psi\rangle\big|
                                  \le \xi^{|A|}\|\psi\|^2.           \tag{3}
\]
确实 \(K_x^{1/2}X_xK_x^{1/2}\) 与 \(K_x\) 的逐元比为 \(e^{-2\beta_c\sigma_{x,\mathrm{lo}}\sigma_{x,\mathrm{hi}}}\)。每条翻号竖键配向 \(+e_2\) 的一个竖直方格；各方格无公共边，而且只含自己的翻号键。在固定两磁源端点的高温展开上，逐个翻这批方格给一个超立方轨道。不交边使各翻转权重相乘，每个符号偏差至多 \(\xi\)。取绝对值后减去所有符号所得正权正是原来的双磁端权。对非负源及其镜像求和即得 (3)。这是将[原格翻键估计 (3)](https://github.com/TheorySwampland/ising-model-cache/blob/e75310ddb82db2f9cbb4cd447a27ee8d23995091/research/critical-3d-ising-stress-renormalization/work/planar-momentum.md)用于真实制备态的占据权。

写 \(N_L=\sum_{x\in L}(1-X_x)/2,\ p_*=(1-\xi)/2>0\)。由 (3) 对 \(e^{-sN_L}\) 展开乘积，在归一化态中得到
\[
 \mathbb E_\psi e^{-sN_L}\le(1-p_*+p_*e^{-s})^M,\quad s>0 .
\]
对 \(M-N_L\) 同样成立。因此存在仅依赖 \(\beta_c\) 的 \(\epsilon,c>0\)，使
\[
 \mu\{m_X<\epsilon N^2\ \text{或}\ m_X>(1-\epsilon)N^2\}
                       \le 2e^{-cN^2}\|\psi\|^2.                    \tag{4}
\]
取 \(\epsilon=p_*/4\) 即可。估计的是切口坐标的翻转数；这些坐标的本征态一般混合不同的物理转移能量。由于 \(|j|\le N^2,\ \|\psi\|\le C R^3/A_R\)，(4) 中两端的扇区在 (2) 的两个 Ward 读数中都是 \(o(1)\)，对 \(N\ge 8R\) 一致。

## 带符号行电流的谱尾

令 \(C=J_1/i=\sum_b C_b\)，其中 \(b\) 遍历沿 \(q\) 的水平键。每个 \(C_b\) 是纯虚自伴矩阵，\(B_0=\sup_b\|C_b\|\) 为固定常数。全切面的键数为 \(A=N^2\)；若仅取连续 \(2W+1\) 行的行电流，则 \(A=N(2W+1)\)。对同一真实磁源态，在相应电流的谱测度下有
\[
 \mu\{|j|>L\}\le 2p_f\exp[-c\min(L^2/A,L)],
 \qquad p_f=\mathbb E_0|F_f\,\theta F_f| .                         \tag{4a}
\]
这里 \(\theta\) 为切口反射，\(\mathbb E_0\) 是原圆柱真空自旋期望。

固定切口上下自旋 \(\sigma,\tau\)，写 \(\omega(O)=(K^{1/2}OK^{1/2})_{\sigma\tau}/K_{\sigma\tau}\)。它在不交点集上因式分解，单点泛函范数至多 \(\kappa=e^{2\beta_c}\)。在 \(\omega(e^{sC})\) 中按实际出现的键集归并指数级数。其连通分量是同一行上的区间 \(I\)（含整行环）；不碰顶点的分量对易，交错排列的阶乘恰好消去。因此此和等于互不碰顶点的区间活度之积求和。长度 \(l\) 的区间活度满足 \(|a_I|\le\kappa^{l+1}(e^{B_0|s|}-1)^l\)：对各键出现的次数 \(n_b\ge1\) 求和，每项含 \(\prod_b1/n_b!\)。

记限于键集 \(T\) 的上述和为 \(Z_T\)，\(Z_\varnothing=1\)。对 \(b\in T\)，按占用 \(b\) 的区间分拆，得 \(Z_T=Z_{T\setminus b}+\sum_{I\subset T,\,I\ni b}a_I Z_{T\setminus N[I]}\)，其中 \(N[I]\) 含区间及邻键，大小至多 \(l+2\)。含 \(b\) 的长度 \(l\) 区间至多 \(l\) 个。若较小键集的逐键比值距一至多 \(1/2\)，则
\[
 \left|Z_T/Z_{T\setminus b}-1\right|
 \le\sum_{l\ge1} l\,2^{l+1}\kappa^{l+1}(e^{B_0|s|}-1)^l\le\tfrac12
\]
在某固定复圆盘 \(|s|\le s_0\) 成立。归纳并逐键加对数，得到从零取支的解析 \(\log\omega(e^{sC})\)，模至多 \(c_1A\)。Cauchy 估计给 \(\log\omega(e^{sC})=s\omega(C)+O(A|s|^2)\) 于半径 \(s_0/2\) 内。因 \(\omega(C)\) 纯虚，对实 \(s\) 可将每组边界的核比之模控制在 \(e^{c_2As^2}\)。

代回切口的自旋和并对源端取绝对值，得 \(\int e^{sj}\,d\mu\le p_f e^{c_2As^2}\)。对两种符号优化 \(s\) 即得 (4a)。由反射及 Cauchy–Schwarz，\(p_f\le\mathbb E_0 F_f^2\le C(R^3/A_R)^2\)，故即使用此多项式粗界，取足够大的固定 \(K_0\)，式 (2) 中 \(|j|>K_0\sqrt{A\log A}\) 的贡献也是 \(o(1)\)：裸 Ward 因子为 \(R\)，且 \(|j|\le B_0A\)、\(N\ge 8R\)。此谱尾尚未给出余下电流与 \(\sin(mp)\) 的乘积符号。

## 固定正磁源给出的阶一差额

可选择两个固定的非负光滑测试，使 (2) 的接触在无穷多个尺度上有同一个正下界。以下取整数 \(R=2^d+2\)（\(d\ge2\)），把切口放在物理坐标 \(z_3=1/4\)，它恰在两个格层中间。下源中心为 \((0,0,1/4-0.045)\)，对前两坐标反射对称。沿 \(z_1\) 取支撑于 \((-0.56,0.56)\) 且在 \([-0.54,0.54]\) 严格正的平滑形状；另外两坐标取半径 \(0.01\) 的正 bump。上源为它关于切口的镜像再平移 \(1.5e_1\)，故 \(m=3R/2\) 严格为整数。两磁源及其距离均固定。

在无限自由态，将上磁源的中心差分移到二点函数。对位移 \((l,w_2,w_3)\)，切向差核 \(G(l-1,w)-G(l+1,w)\) 在所有实际出现的 \(l>0\) 非负。当 \(0.6R\le l\le2.2R\)，\(|w_2|/R\le0.003,\ |w_3/R-0.09|\le0.003\)，产生每种位移的源乘积权之和至少为 \(cR^3\)：两测试在切向重叠的正区长度一致有下界，另外两向仍各有正长度。对这些 \(l\) 求和，近端的 \(\ell^1\) 距离小于 \(2^d\)，远端的 \(\ell^\infty\) 距离大于 \(2^{d+1}\)。逐列望远镜相消，MMS 给至少 \(2[q(2^d)-q(2^{d+1})]\)，其中 \(q(l)=G(le_1)\)。横向有 \(cR^2\) 列；再乘 \(R/(2A_R^2)\)，用[二进选尺度 (6)](reflected-split.md)及 \(\chi_R\le C\chi_{2^d}\)，得到接触 \(\ge c_0>0\)。

每个这样的 \(R\) 可取充分大的偶数 \(N_R\ge8R\)，使同一对磁源的圆柱接触也 \(\ge c_0/2\)。这里只传递有限距二点读数：固定 \(R\) 后源位置有限，横宽趋无穷的局部 Gibbs 极限由临界唯一性确定。零场最近邻三维临界自发磁化为零及铁磁正负态夹逼给出这个唯一性。[临界磁化连续性](https://doi.org/10.1007/s00220-014-2093-y)

令 \(\mathcal B=\{\epsilon N^2\le m_X\le(1-\epsilon)N^2,\ |j|\le K_0\sqrt{N^2\log(N^2)}\}\)。在上述同一对磁源和圆柱上，(2)–(4a) 给出
\[
 H_R=R\int_{\mathcal B}(j-\sin p)\sin(mp)\,d\mu,\qquad
 \mathcal D_{\rm flat}=(1-r)\mathcal C_{\rm flat}-rH_R+o(1).        \tag{5}
\]
故 \(|\mathcal D_{\rm flat}|+r|H_R|\ge (1-r)c_0/2-o(1)\)。若原生平面通量匹配 Ward 接触，该原磁源态中的占据动量修正必须满足 \(H_R=(r^{-1}-1)\mathcal C_{\rm flat}+o(1)\)，符号为正且量级为一。式 (4)、(4a) 将低翻转数、近饱和以及大行电流的谱尾消去到绝对精度。尚未确定保留谱区中 \(j-\sin p\) 的带符号平均。[矩形圆柱耗尽](flat-flux-exhaustion.md)把这个数值检验传回无限格的整个平面。无限格上固定紧支应变的估计另见[介观六点分解 (6)–(7)](mesoscopic-six-point.md)。

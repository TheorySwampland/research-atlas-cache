# 六点连通剪切的介观分解

取精确临界、零场、三维最近邻 Ising 的无限自由态。记 \(a=1/R\)，\(A_R^2=R^3\chi_R\)，\(u_R=\chi_R/A_R\)，\(F_f=A_R^{-1}\sum_y f(ay)\sigma_y\)。考虑[标准通量式 (5)](double-reflection-split.md)的六点全连通项，记为 \(D_6\)。四个局部槽来自 \(I_q=\{\pm e_i:i\ne q\}\)，两个外槽为原磁源 \(F_f,F_g\)。应变权 \(w_q(ax)=t_4E_{qq}(ax)\) 满足 \(\sum_qw_q=0\)，一致有界且支撑在固定宏观紧集。以下保留同一检验及其 Ward 归一化。

在全部尺度上，\(D_6\) 可由四个局部槽中**至少两个**取 \(\sigma-P_b\sigma\) 的项恢复，绝对误差至多
\[
                        C\chi_R\chi_{Cb}/b^5,\qquad 1\le b\le R .       \tag{1}
\]
\(P_b\) 是半径 \(O(b)\) 的平滑平均。取 \(b=\lceil\chi_R^{1/3}\log(2+R)\rceil\)，误差为 \(O((\log R)^{-3})\)，且 \(b/R\to0\)。留下的各项仍用原 Ising 场的联合累积量计算。

## 六点界中必须保留的局部二点函数

对位于同一固定宏观紧集的四个格点 \(z_1,\ldots,z_4\)，允许重合，有
\[
 \left|\kappa_6(\sigma_{z_1},\ldots,\sigma_{z_4},F_f,F_g)\right|
             \le C_{f,g}u_R^2\sum_{i<j}G(z_i-z_j).                    \tag{2}
\]
常数对固定支撑及一致有界的一族磁测试相同。先对两个外槽取格点自旋。四枚局部自旋之积与两枚外部自旋之积的协方差受含两条跨组配对的配对和控制。可直接核查[原态的两条跨组配对界](https://github.com/TheorySwampland/ising-model-cache/blob/e75310ddb82db2f9cbb4cd447a27ee8d23995091/research/critical-3d-ising-stress-renormalization/work/two-cross-contact.md)在此处的使用。取两个独立副本，协方差等于两个单项式的副本差之积的均值除以二。按同号、异号两色展开后，两种颜色均从每组领到奇数个槽。给定不同号点集，两色在互补诱导图上分别服从独立零场铁磁律。不同号点集满足 FKG，两侧条件偶矩非负，随各自可用点集增，因此其乘积均值至多为两个均值之积。每色偶矩的均值由原单副本同槽偶矩控制，因为展开原单副本矩时所有同、异号分配的均值均非负。逐色应用 Ising 配对上界，每色恰有一个外槽，均须配上一枚局部槽，余下两枚局部槽彼此配对。

按矩与累积量分拆此协方差。仅含外部两槽的块已由协方差减去。除全六点块外，偶块分拆只余 \(4+2\) 与 \(2+2+2\)。若四点块含一个外槽，其绝对值由三种配对之和上盖（四点累积量非正，四点矩非负）。若四点块含两个外槽，switching 给 \(-\kappa_4(i,j,y,z)\le2G(i-y)G(j-z)\)，另有独立的一条局部二点线。三对分拆也要有两条跨组线。故每项上界均保留同一种配对结构，包括标签重合时的分拆。对两枚外源取绝对权求和，每条跨组线花 \(C\chi_R/A_R\)，得 (2)。有限自由盒恒等式先对固定标签耗尽，再在无限自由态应用盒质量界。

## 同时平滑三个或四个局部槽

取非负径向 \(\rho\in C_c^\infty(B(0,1))\)，在原点附近严格正。对实数 \(b\ge1\) 令
\[
 k_b(z)=\rho(z/b)\big/\sum_{n\in\mathbb Z^3}\rho(n/b),\qquad
 (P_b\sigma)_x=\sum_z k_b(z-x)\sigma_z .
\]
于是 \(P_1\sigma=\sigma\)。用同一分母将 \(k_b\) 延拓到实偏移。记 \(D_6^{[4]}(b)\) 为四个局部槽全用 \(P_b\sigma\) 的读数，\(D_6^{[3]}(b)\) 为恰有一槽用原自旋、其余三槽用 \(P_b\sigma\) 的四种读数之和。所有替换直接在六阶累积量的各槽中作线性运算。对 \(m=3,4\) 有
\[
 |D_6^{[m]}(b)|+b|\partial_b D_6^{[m]}(b)|
                         \le C\chi_R\chi_{Cb}/b^5 .                   \tag{3}
\]

固定锚点 \(x\)，将 \(I_q\) 的四个偏移写为 \(s_j\)，对全部排列平均。\(m=3\) 时可固定第一槽为原自旋，再乘四。全平滑时把核写作 \(k_b(z_j-x-t s_j)\)，\(0\le t\le1\)。有一个原槽时，先在 \(t=1\) 利用平移不变性将此槽从 \(x+s_1\) 移至 \(x\)。其余三核为 \(k_b(z_j-x-(s_j-s_1))\)，外测试为 \(f(\,\cdot+a s_1),g(\,\cdot+a s_1)\)。用 \(t(s_j-s_1)\)、\(at s_1\) 插值这两处偏移。锚点 \(x\) 及应变权不动。两种插值在 \(t=0\) 均与 \(q\) 无关，因 \(\sum_qw_q=0\) 在带符号和中消失。各 \(I_q\) 在反演下不变，平均后的插值为 \(t\) 的偶函数，故一次导数在零处消失。

对余下的二次 Taylor 误差，每次偏移微分若打在核上，代价为 \(C/b\)，若打在磁测试上则为 \(Ca\le C/b\)。具体地，对于 \(|\alpha|\le2\)、\(j=0,1\)，
\[
 |\partial_z^\alpha\partial_b^j k_b(z-v)|
 \le C_{\alpha,j} b^{-|\alpha|-j}\, b^{-3}\mathbf1_{|z|\le Cb},
 \qquad |v|\le2 .
\]
这来自尺度微分及分母与 \(b^3\) 可比。核的非负上盖 \(b^{-3}\mathbf1_{|z-x|\le Cb}\) 有一致有界的总质量。只要局部配对的一端用此上盖积分，其二点质量至多 \(C\chi_{Cb}/b^3\)。另一端无论是 \(x\) 或来自以 \(x\) 为心的另一个核，都有此界，可增大固定 \(C\)。在三核或四核情形，(2) 的每条局部线至少有一端平滑。因此每个锚点的二次误差为 \(Cb^{-2}u_R^2\chi_{Cb}/b^3\)。再对插值作一次 \(b\) 微分，常数项仍与 \(q\) 无关，一次项仍因反演消失，核的上盖再多 \(b^{-1}\)。至多 \(O(R^3)\) 个锚点，\(R^3u_R^2=\chi_R\)，得到 (3)。

## 代回原通量

将四槽中的每个原自旋写为 \(P_b\sigma+(\sigma-P_b\sigma)\)。记 \(H_6(b)\) 为含至少两个括号项的所有读数按原符号求和。多线性给出
\[
  D_6=H_6(b)+L_6(b),\qquad L_6(b)=D_6^{[3]}(b)-3D_6^{[4]}(b).       \tag{4}
\]
式 (3) 给 (1)。粗红外界 \(\chi_{Cb}\le C'b^2\) 将误差减为 \(C\chi_R/b^3\)。取题首的 \(b\)，由 \(\chi_R\lesssim R^2\) 得 \(b\le R\) 对全部充分大 \(R\) 成立。亦有 \(L_6(1)=D_6\)，从而
\[
 D_6=-\int_1^b \partial_s L_6(s)\,ds+L_6(b),\qquad
 \int_{b_0}^b|\partial_sL_6(s)|\,ds\le C\chi_R/b_0^3
 \quad(1\le b_0\le b\le R).
\]
这给短尺度贡献的另一种表示。积分保留尺度导数的符号，小半径部分的值仍待估计。

## 同一半径下的完整 Ward 余项

记 \(X_{b,x}=\sigma_x-(P_b\sigma)_x\)。对[标准通量式 (5)](double-reflection-split.md)中的双线性全连通项 \(D_4\)，定义 \(D_4^{[2]}(b)\) 为两个局部槽均平滑的读数，\(D_4^{[1]}(b)\) 为一槽保留原自旋、另一槽平滑的两种读数之和。则
\[
 \begin{aligned}
 H_4(b)&=\sum_{x,i,q}E_{iq}(ax)\sum_{s,t}\ell_{iq}(s,t)
                 \kappa_4(X_{b,x+s},X_{b,x+t},F_f,F_g),\\
 D_4&=H_4(b)+L_4(b),\qquad L_4(b)=D_4^{[1]}(b)-D_4^{[2]}(b),\\
 |D_4^{[m]}(b)|+b|\partial_bD_4^{[m]}(b)|
        &\le C\chi_R/b^2,\qquad m=1,2 .
 \end{aligned}                    \tag{5}
\]
最后一行只用原四点 switching 界 \(|\kappa_4(\sigma_{z_1},\sigma_{z_2},F_f,F_g)|\le C u_R^2\)。在双核情形插值两个偏移，遇到原槽 \(\sigma_{x+s}\) 时，先按平移不变性移到 \(\sigma_x\)，再同时插值唯一平滑核的偏移 \(t-s\) 和两磁测试的平移 \(as\)。另一种原槽选择同理。插值参数为零时，对于固定的槽选择，所有偏移对应同一个累积量。系数 \(\sum_{s,t}\ell_{iq}(s,t)\) 是标量矩阵，故与点态无迹的 \(E_{iq}\) 收缩为零。中心化模板满足 \(\ell_{iq}(-s,-t)=\ell_{iq}(s,t)\)，允许先对交换两个自旋槽作系数对称化。因此每一项与反演项成对，一次导数在零处消失。两次微分打到一个核、两个核或平移后的测试上，均付至多 \(C/b^2\)。再对 \(b\) 微分增加 \(C/b\)，求和即得 (5)。两个局部槽各接一条外腿，此处没有式 (2) 的额外局部二点因子。这一估计和[热核两槽面元估计](https://github.com/TheorySwampland/ising-model-cache/blob/e75310ddb82db2f9cbb4cd447a27ee8d23995091/research/critical-3d-ising-stress-scale-path/work/plaquette-shear.md)有相同的半径依赖。

取固定紧支光滑无散度速度场，或[单方向双翼检验](shear-projection.md)中的 \(v=h e_1\)，写 \(\delta_R=\chi_R/R^2\)。将 (4)、(5) 代入同一个紧支 Ward 读数，得到
\[
 \boxed{\displaystyle
 \mathcal D_R[v]=\mathcal C_R[v]+H_4(b)+H_6(b)
       +O\!\left(\delta_R+\frac{\chi_R}{b^2}
                    +\frac{\chi_R\chi_{Cb}}{b^5}\right).}         \tag{6}
\]
\(H_6(b)\) 精确包含每个 \(I_q\) 的全部子集 \(\Lambda\subseteq I_q\)、\(|\Lambda|\ge2\) 的读数，集合内用 \(X_{b,x+s}\)，集合外用 \((P_b\sigma)_{x+s}\)，保留 \(\kappa_6\)、磁源和权 \(t_4E_{qq}(ax)\)。\(\mathcal C_R\) 是原中心差分接触。原体项改写成标准通量后的四次 \((3+1)(1+1)\) 分裂与双线性交叉配对合计的误差为 \(O(\delta_R)\)，由[双反射估计 (1)](double-reflection-split.md)给出。从精确格应变到中心化无迹通量的误差也为 \(O(\delta_R)\)。具体地，梯形公式及中心差分的系数误差均为 \(O(R^{-2})\)，固定有界程偶通量的两源协方差由两条跨组配对界一致上盖为 \(Cu_R^2\)。求和后为 \(O(R^3R^{-2}u_R^2)=O(\delta_R)\)。上述两类检验的共同标量主项分别由零散度或交换反对称性消去。[固定近根估计](fixed-root-cancellation.md)还将这一中心化误差改进为 \(o(\delta_R)\)。

沿 \(\delta_R\to0\) 的尺度，两个通量共取同一实半径
\[
 b=(R\sqrt{\chi_R})^{1/2}=R\delta_R^{1/4},\qquad
 \frac{\chi_R}{b^2}=\sqrt{\delta_R},\qquad
 \frac{\chi_R}{b^3}=\frac{\delta_R^{1/4}}{R}.
\]
因 \(\chi_R\ge1\)，有 \(b\to\infty\) 且 \(b/R\to0\)。粗红外界将六点误差控制为 \(C\chi_R/b^3\)，由 (6) 遂得
\[
         \mathcal D_R[v]=\mathcal C_R[v]+H_4(b)+H_6(b)
                       +O(\sqrt{\delta_R}).                         \tag{7}
\]
采用 cache 中[标为待独立复核的伸缩对数估计](double-reflection-split.md)可将这一尺度条件应用于全序列。每个留在 (7) 的通量项均有至少两个局部自旋减去同半径平均。对非零相对平移检验，所缺的是这些项的带符号和等于 \(-\mathcal C_R[v]+o(1)\)。式 (7) 保留了待辨认的阶一系数。

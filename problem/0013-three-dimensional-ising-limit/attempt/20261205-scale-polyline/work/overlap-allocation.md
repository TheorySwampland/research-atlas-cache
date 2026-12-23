# 双份原格怎样分配同一次四点响应

取两份独立的相同零场铁磁 Ising 自旋 \(\sigma,\tau\)。记 \(A=\{x:\sigma_x=\tau_x\}\)、\(D=A^c\)。在 \(A\) 上 \(S_x=(\sigma_x+\tau_x)/2\) 等于原自旋，在 \(D\) 上 \(B_x=(\sigma_x-\tau_x)/2\) 等于原自旋。另一变量分别为零。四个原磁窗的系数保持不动，写 \(S_i,B_i\) 为这两份线性磁窗。给定 \(A\)，两域独立，每份都是真实的双耦合 \(2J\) 零场 Ising 模型。早期单元已经用了这个分域表示。[原双份分域磁矩](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-conformal-limit-phase-2-session-1/work/overlap-source-16.md)

## 同一四窗的无符号分解

设 \(F(D)=\langle B_1B_4\rangle_{2J,D}\)、\(G(A)=\langle S_2S_3\rangle_{2J,A}\)，均用原方差单位。独立副本展开给
\[
 E F=\tfrac12 C_{14},\quad E G=\tfrac12 C_{23},\qquad
 K=-8\operatorname{Cov}(B_1B_4,S_2S_3)=-8\operatorname{Cov}(F(D),G(A)).
\]
这里 \(K=-\kappa_4(X_1,X_2,X_3,X_4)\)。给定 \(A\) 后两个读数独立，故最后一步精确。

\(A\) 本身的律与 \(Z_{2J,A}(0)Z_{2J,D}(0)\) 成正比，固定统一的孤站归一。这个律满足 FKG 的格条件。确实，作为边强度的函数，\(\log Z\) 由 GKS 非减且超模。两顶点集取交正好给内部边集的交，取并至少包含两内部边集之并。对 \(D=A^c\) 的第二因子同理。给定任意一组站的分域号后，余下站的格条件仍成立。\(F(D)\) 随 \(A\) 扩大而下降，\(G(A)\) 随之增加。

由此可以按任意次序只计一次每个站的响应。已揭示一部分归属时，选一个未定站 \(x\)，其属于 \(A\) 的条件概率记 \(p_x\)。令 \(\Delta_x F\) 为给 \(x\) 指定不属于 \(A\) 时的条件均值减去指定属于 \(A\) 的均值，\(\Delta_x G\) 取相反的相减次序。条件 FKG 给两者非负。逐个揭示到全部站的鞅协方差恒等式为
\[
 K=8\sum_{\rm steps}\mathbb E[p_x(1-p_x)\,\Delta_xF\,\Delta_xG].
\]
次序可按此前实际读出的信息选择，也可先按粗块再在每块中细分。任意前缀给原四窗的严格下界。将一整批站只记成一个多数号后，条件格性质需另行验证。

也能不用内层磁矩的减法。给定 \(A\)，在 \(D,A\) 中各取独立的真实双耦合 FK 图。令 \(U=\sum_{C\subset D}m_1(C)m_4(C)\)、\(W=\sum_{C\subset A}m_2(C)m_3(C)\)，其中 \(m_i(C)\) 为第 \(i\) 窗落在该簇的总权。其条件均值就是 \(F,G\)。对两份 FK 读数的**任何各自单调增函数**，它们仍负相关，因条件独立，且条件期望分别随 \(A\) 减小与增大。特别地，截断函数 \(u\mapsto u\wedge c\) 和剩余 \((u-c)_+\) 均非减，得到
\[
 K\ge8\big[E(U\wedge c)E(W\wedge d)-E((U\wedge c)(W\wedge d))\big]\ge0 .
\]
这是给只看一部分簇质量的真估计，不需要猜测被截去的尾项。对指定 \(14\mid23\) 配对，各自在训练组选 \(8\) 倍均值截断。周期 \(L=8,16,32\) 下界估为 \(0.291\pm0.003,0.301\pm0.007,0.283\pm0.011\)，自由盒为 \(0.000218\pm0.000015,0.000136\pm0.000019,0.000087\pm0.000017\)。所有数都按原窗方差平方归一。只记簇是否非空会丢掉很多原磁窗质量。[抽样及精确小图核验](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/overlap-domain-result.json)

## 先揭示末层共号的归属

对原格加一枚耦合 \(s\eta Y\) 的铁磁共号，令 \(m_i(s)=\langle X_i\eta\rangle_{\rm star}=\langle X_i\rangle_{I,sY}\)。先在两份修改模型上只揭示 \(\eta^{(1)}\eta^{(2)}\)。这是一枚公平的符号。直接展开两副本给
\[
 E[B_1B_4\,\eta^{(1)}\eta^{(2)}]=-\tfrac12 m_1m_4,\qquad
 E[S_2S_3\,\eta^{(1)}\eta^{(2)}]=\tfrac12 m_2m_3 .
\]
因而第一步已经**恰好**支付 \(2\prod_i m_i\)。剩余量
\[
 R_{\rm hub}(s)=K_{\rm star}(s)-2\prod_i m_i(s)\ \ge0
\]
是此后普通站的非负鞅增量之和。这个比 [切开子盒](common-hub.md) 更强的下界只要完整原格在一个均匀正场下的四个单窗均值。并且
\[
 2\prod_i m_i(s)\ \ge\ 2s^4 e^{-2s^2}\prod_i\langle X_iY\rangle_I
 \qquad (\langle Y^2\rangle_I=1).
\]
各磁窗的正平台及全盒均匀源给 \(\langle X_iY\rangle_I\gtrsim1\)。自由盒见 (1) 的子盒比较。周期格只需平移不变性，若原窗的系数和为一、每站权至多 \(C/L^3\)，则 \(\operatorname{Cov}(M_i,\bar\sigma)=\operatorname{Var}(\bar\sigma)\) 且 \(V\le C\operatorname{Var}(\bar\sigma)\)。所以这个修改端常数下界也在真正的周期格上成立，无须额外的周期磁化率标度假设。把先前所有铁磁粗层键加回，CJN 仍保住未归一的下界。

对有同一原二点的高斯基准，共号恰好只平移均值。此时 \(R_{\rm hub}(s)=0\) 对所有 \(s\) 精确成立。对有限多枚以正键连到宏观线性量的辅助自旋同样可以一次剔出全部辅助号的效应。高斯积分给辅助号一张零场铁磁图，任一对辅助号的有效边为裸边加上相应两个线性场的高斯协方差。给定两份辅助号在哪些点相同、不同，辅助自旋在两个分域独立。原高斯场的和、差中的随机均值也分别只依赖一侧辅助号，剩余和、差高斯噪声独立。故在高斯基准中，揭示全部辅助归属后的条件跨域协方差精确为零。在实体铁磁图中，它有原分域鞅保证的非正符号。若能在无界尺度上用这种剩余量证出固定正值，就可排除原场的联合高斯极限。对固定数目的宏观星、固定强度，线性指数读数的一致可积性来自原磁矩的 Wick 界。

指定原来这四个窗的结论还需回传。例如前三个标签在同一枚无偏自旋上，第四个在另一枚独立自旋上，两枚自旋相加为共号的 \(Y\)，取这里的裸单位。原混合 \(K=0\)，而 \(m_i=\tanh s=m\)，\(K_{\rm star}=2m^2\)，余量 \(2m^2(1-m^2)>0\)。这能检出原联合律中的非高斯性，但不能单凭余量把它定位在原四个标签上。[同四窗的相对回传](polarity-order.md)

## 两枚分域星的另一条返回比较

也可以在同一块上分别加一枚只接和场 \(S_Y\)、一枚只接差场 \(B_Y\) 的二元星。条件于 \(A\) 后，两图各自只新增了一枚正辅助星，分域 FKG 仍成立。原双副本的权重改动为
\[
 \cosh(sS_Y)\cosh(sB_Y)
 =\tfrac12\big[\cosh(sY^{(1)})+\cosh(sY^{(2)})\big].
\]
它等价于等概率选择哪一份原副本加单共号，其余一份保持原律。设 \(\delta C_{ij}=C_{ij,{\rm star}}-C_{ij,I}\)。对 \(B_1 B_4,S_2 S_3\) 直接展开，分域协方差的非正号给
\[
 K_I\ \ge\ \delta C_{12}\delta C_{34}
             +\delta C_{13}\delta C_{24}-K_{\rm star}.
\]
这个定理把实际模型的两点增量与四点放在同一式中。高斯原律加单共号恰使右边为零。右侧要传回正数，仍须有真实的二点与四点差额。[普通场读数与三类份额对照](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/common-hub-result.json)

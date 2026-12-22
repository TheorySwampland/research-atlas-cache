# 原磁场在轴向卷积较小的宽度定量趋近 Coulomb 场

在零场、各向同性、最近邻三维临界无限自由态，记
\[
 q(k)=g(ke_1),\quad \chi_R=\sum_{Q_R}g,\quad B_R=\sum_{Q_R}g^2,\quad
 H_R=R^{-3/2}\chi_R,\quad P_R=R^{-1/2}\sum_{k=0}^R(1+k)q(k),\quad
 S_R=2+P_R,\quad D_R=1+\log B_R.
\]
允许半径取整。用[同格磁谱参照](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/lattice-magnetic-markov-reference.md)中的正谱 \(F(\mathcal L)\)、逆谱 \(p=1/F\)，\(\mathcal L\) 为最近邻格 Laplacian，其二次主符号取为 \(|\xi|^2\)（固定扩散常数也可一并保留）。对每个充分大整数 \(R\)，
\[
 0\le \Delta_R:=1-\frac{R^{-2}p'(R^{-2})}{p(R^{-2})}
       \le C\min\{1,\, S_R^4 D_R^{-1/65}\}.                         \tag{1}
\]
特别是沿 \(S_R^{260}=o(D_R)\) 的任何无界列，方差归一的原格磁化场沿整列趋于同一无质量三维高斯自由场。原场所有固定光滑混合矩也收敛。这里的 \(P_R\) 可趋于无穷，不要求截断加权泡 \(L_1(R)\) 有界。旧的[单尺度折叠壳结论](https://github.com/TheorySwampland/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/marginal-shell-scale.md)在 \(P_R\) 有界时给定性 Coulomb 极限及低谷的定性间距。本页还估计低谷的间距随原宽和阈值如何增长。这里的 \(P_R\) 是轴向卷积，不同于[低磁化率判据](bubble-scale.md)中的 \(H_R B_R^{1/4}\)。

## 单个实际频带的费用

轴向单调、MMS 及滑动红外、Duminil-Copin–Panis 的轴向折叠下界给
\[
 c\le H_s P_s,\qquad H_s\le C P_s,\qquad
 S_{vR}\le C S_R \max\{\sqrt v,1/\sqrt v\},\qquad
 \chi_{vR}/(vR)^2\le C\chi_R/R^2\quad (v\ge1).                      \tag{2}
\]
前两式来自 \(g(se_1)s\sum_{l\le s}(1+l)q(l)\ge c\)、\(H_s\gtrsim s^{3/2}q(s)\)、\(\chi_s\lesssim s\sum_{l\le s}(1+l)q(l)\)。\(v\le1\) 时第三式由求和范围嵌套，\(v\ge1\) 时将 \([R,vR]\) 按二幂壳分割，由 \(q(l)\lesssim\chi_l/l^3\lesssim \chi_R/(R^2 l)\) 得 \(P_{vR}\le C(P_R/\sqrt v+H_R\sqrt v)\)。这些估计也给 \(R\le s\) 时 \(B_s/B_R\le C (s/R)^C\)；事实上只用固定倍数泡图倍增并迭代已足够。[同宽四点上盖与原轴向不等式](window-bubble-bound.md)

以下取 \(D=D_R,\ S=S_R\)。三维红外给 \(D\le C\log(2+R)\)，临界泡图下界给 \(D\to\infty\)。若 \(S^4D^{-1/65}\ge c_0\)，(1) 由 \(0\le t p'(t)/p(t)\le1\) 即得。余下可设 \(S\le D^{1/260}\)。工作在 \(RD^{-1/65}/C\le s\le C RD^{1/65}\)；由 (2)、泡图固定倍数比较，\(\log B_s=\log B_R+O(1+\log D)\)，\(S_s\le C D^{1/260+1/130}\)。在本文实际截取的工作区 \(R\sqrt{u_0}/C\le s\le C R/\sqrt{u_0}\), \(u_0=S^4D^{-2/65}\)，更有 \(S_s\le C D^{1/130}\)。在任一区间，\(s\ge R^{1-o(1)}\)，(2) 给 \(\chi_s\gtrsim s^{3/2}/S_s\gg s^{1+1/8}\)。原磁二点与同格谱参照在该盒的绝对行和之差 \(O(s^{1+1/8})\) 可吸收，因而 \(F(s^{-2})\asymp\chi_s\)，是游走各质量盒内行和 \(\asymp(\lambda+s^{-2})^{-1}\) 按谱积分的结果。

令 \(I_s=\chi_s\kappa([s^{-2},4s^{-2}])\)，其中
\[
 p(t)=a+bt+\int_0^\infty t/(t+\lambda)\,\kappa(d\lambda).
\]
在上述工作区内有
\[
                I_s\le C\min(1,S_s^{130/14}D^{-1/14}).                \tag{3}
\]
常数项由 \(\kappa([u,4u])\le5p(u)\)、\(\chi_s p(s^{-2})\asymp1\) 给出。为证明另一项，只须处理 \(I_s>D^{-1}\)。将真实六面自由折叠出口平移到 \(s\) 尺度的内核，取壳内半径比 \(\delta=c S_s^{-2}\)。远面总量至多 \(C q(cs)\chi_{Cs}\lesssim H_s^2\)，落入短核的代价至多
\(C q(cs)\chi_{C\delta s}\lesssim H_sP_s\delta\)，用了 \(\chi_l\lesssim l\sum_{k\le l}(1+k)q(k)\)。近面总量至多 \(C H_s s^{-1/2}\sum_{l\le Cs}(1+l)q(l)\le C H_sP_s\)，近面没有内核落点。于是总出口质量 \(\le CS_s^2\)，而短核质量可取 \(\le1/2\)。可选择一个含根的确定记录，或取条件于含根记录的确定平均；逐删域的 Simon–Lieb 上盖及内核迭代保持。记 \(\mathcal A_T\) 为每站强度 \(T/\chi_s\) 的真实双真空清除后的混合余协方差，仍用两个无钟球中的质量一内外源 \(f_-,f_+\)。停止后的壳源格胞 \(L^2\) 范数至多 \(C S_s^2\delta^{-3/2}\le C S_s^5\)，故
\[
 \mathcal A_T(f_-,f_+)\le C S_s^5/\sqrt T,\qquad
 B_T(f_-,f_+)\ge c I_s \chi_{c\delta s}/\chi_s\ge c I_s S_s^{-4}.   \tag{4}
\]
第二式是同格参照岭在两球间保留一次实跳，所有剂量成立。滑动红外给所需的内外磁量比 \(\gtrsim\delta^2\)。为用单球驻留，\(\chi_{c\delta s}\asymp F((c\delta s)^{-2})\) 的相对误差也可吸收，因为仅再乘了 \(D\) 的固定幂。[同格单跳与真实出口的逐项比较](averaged-exit.md)

冻结终端的 \(g^{3/2}\) 行和系数 \(\mathcal E\le C(P_s/H_s)^{3/2}\le C S_s^3\)。确实在 \(s=2^j\)，各内壳在 \(s^{3/4}\) 单位的贡献至多 \(C[2^{-(j-i)/2} A_i]^{3/2}\)，其 \(2/3\) 次方和至多 \(CP_s\)。最后一项轴值用相邻的内层收费；固定倍数扩大盒只改变常数。两源 \(L^2\) 范数之积至多 \(CS_s^3\)；普通岭 \(A_T\) 与真实清除之间的混合误差遂至多 \(C S_s^6 T^3\sqrt{d_s}\)，其中 \(d_s\) 为固定的宽磁窗负四阶。[逐窗正误差公式及有限体积极限](past-bubble.md)

取 \(T=C S_s^{18}I_s^{-2}\)，使 (4) 真实项至多为参照项的一半。参照岭与原二点岭的确定误差至多 \(C(1+T)^2 S_s^4 s^{-3/8}\)。由于 \(I_s>D^{-1}\)、\(S_s\le D^{O(1)}\)、\(s\ge R^{1-o(1)}\)，它一致为 \(o(I_s S_s^{-4})\)。于是
\[
 d_s\ge c I_s^{14}S_s^{-128}.
\]
同宽原上盖 \(d_s\le C H_s^2/D_s\le C S_s^2/D\) 得 (3)。使用非整数 \(s\) 时可在实际测试窗取最近整数；其比值误差趋零，单跳下盖对 \(\lambda s^2\) 在固定紧内部区间统一，故亦覆盖这里按任意指定实带端读取的 \(\kappa\)。所有有限图步骤在固定窗、开钟时间和确定几何下先耗尽宿主。

## 将全部内部频带加回到实际宽度

写 \(P(t)=p(t/R^2)/p(R^{-2})\)，令 \(\kappa_R\) 为这个归一表示中的内部谱。低频由 (2) 有
\[
 P(t)\le C S^2\sqrt t,\qquad u_0\le t\le1.
\]
事实上令 \(s=R/\sqrt t\)，\(\chi_s\gtrsim s^{3/2}/S_s\gtrsim R^{3/2}t^{-1/2}/S\)，而 \(\chi_R\lesssim SR^{3/2}\)。又有 \(P(t)\le1\ (0<t\le1)\) 及 \(P(t)\le t\ (t\ge1)\)。对任一段 \([u,4u)\) 在上述工作区读谱，由 (3)
\[
 \kappa_R([u,4u))\le CP(u)\min\{1,A\max(u,u^{-1})^\beta\},
 \qquad A=S^{130/14}D^{-1/14},\quad\beta=65/28 .
\]
这里用了 \(S_{R/\sqrt u}\le CS\max(u,u^{-1})^{1/4}\)。在这个归一下有恒等式
\(\Delta_R=a_R+\int(1+\lambda)^{-2}\kappa_R(d\lambda)\)，\(a_R\) 为归一常数项。令 \(u_0=A^{1/\beta}=S^4D^{-2/65}<1\)。\([0,u_0]\) 连同常数项至多 \(2P(u_0)\le CS^2\sqrt{u_0}\)。在 \(u_0\le u\le1\)，一枚四倍带付 \(CS^2 A u^{1/2-\beta}\)，故几何和至多 \(CS^2\sqrt{u_0}\)。在 \(1\le u\le u_0^{-1}\) 每带至多 \(CA u^{\beta-1}\)，总和至多 \(C u_0\)。更高频段无条件用 \(\kappa_R([u,4u))\le5P(u)\le5u\)，尾和至多 \(C u_0\)。四倍网格的最末截段可单独计或向外延一带，前面的固定倍数缓冲已覆盖。相加得到 \(\Delta_R\le C S^2\sqrt{u_0}+Cu_0\)，即 (1)。

## 固定观测的误差与低谷的间距

归一表示给
\[
 |P(t)-t|\le |1-t|\max(1,t)\Delta_R .
\]
具体地，常数项的差为 \(a_R(1-t)\)，每个内部核的差为 \(t(1-t)/[(t+\lambda)(1+\lambda)]\)。对 \(t\le1\) 有 \(P(t)\ge t\)，故 \(|1/P(t)-1/t|\le\min(1/t,\Delta_R/t^2)\)。对 \(t\ge1\) 则至多 \(\Delta_R t\)。给固定的实光滑紧支撑测试 \(f,h\)，将两枚实际磁窗配对除以 \(R^3 F(R^{-2})\)。在 \(S^{260}\le D\) 时，与 Coulomb 协方差
\[
        \int_{\mathbb R^3}\overline{\widehat f(\xi)}\widehat h(\xi)
                  |\xi|^{-2}\,\frac{d^3\xi}{(2\pi)^3}
\]
相差至多 \(C_{f,h}(S^2 D^{-1/130}+S R^{-3/8})\)。证明在主 Brillouin 区用 \(t=R^2\mathcal L(\xi/R)\asymp|\xi|^2\)，在 \(|\xi|=\sqrt{\Delta_R}\) 分割低频积分，得到 \(O(\sqrt{\Delta_R})\)；高频用测试 Fourier 的快降。离散 Coulomb 与连续的乘子差 \(O(R^{-2})\)，由格符号四阶余项得出；采样的 Fourier 别名误差对任意固定幂快降。用回原格 \(g\) 的归一行和差是 \(O(S R^{-3/8})\)。

当 \(S^{260}=o(D)\)，一枚固定非负非零窗的真实方差单位因此趋于对应 Coulomb 范数，且 \(d_R\le CS^2/D=o(1)\)。给任意有限组非负光滑窗及其正线性组合，应用 Lee–Yang 的单窗特征函数界，得到这些方向的极限均为相应的 Coulomb 高斯。混合矩由正组合的多项式恒等式确定，再对有号测试以紧支撑非负光滑函数的差表示。场紧性及固定窗矩的一致可积性由原有[紧性和矩传递](window-bubble-bound.md)给出。因此整列取同一 GFF，只有固定归一测试的幅度约定。

还有只用原格量的间距结论。存在固定 \(C,c>0\)，若 \(P_R\le K,\ P_{R'}\le K,\ R'\ge R\) 且 \(R\) 大，则
\[
 \frac{R'}R\ \notin\
    \left[C(2+K)^4,\, c D_R^{1/130}/(2+K)^2\right].                  \tag{5}
\]
空区间按通常约定。若非空，必有 \(S^{260}\ll D\)。对 \(1\le v\le c D_R^{1/130}S^{-2}\)，(1) 给 \(v^2\Delta_R\le1\)。于是 \(P(v^{-2})\le v^{-2}+\Delta_R\le2v^{-2}\)，\(\chi_{vR}\gtrsim v^2\chi_R\)，其中 \(F\) 与磁化率的固定倍数比较在这段半径内有效。由 (2) 得 \(P_{vR}\ge cH_R\sqrt v\ge c\sqrt v/P_R\)，这证明 (5)。

例如在 \([J/2,J]\) 中计二幂宽 \(R=2^j\)。令 \(K=K_J\ge1\)，若 \(\log(2+K)=o(\log\log J)\)，则 \(P_{2^j}\le K\) 的指标数至多
\[
                    C J\,\frac{1+\log(2+K)}{\log\log J}.             \tag{6}
\]
确实 \(D_{2^j}\ge c\log J\)。将全段分成长度 \(c_1\log\log J\) 的整数区间，选小 \(c_1\) 使同区间两半径的比不会超过 (5) 的右端。则每区间内低指标的直径至多 \(C(1+\log(2+K))\)。这也适用于趋于无穷的阈值 \(K=(\log J)^{o(1)}\)。即使所有这些原窗都趋向 Coulomb，高振幅窗的四阶是否存在正常数子列仍未判定。

## 保留同一频率的真实磁化率

上面的频带开销还可直接在原宽回收。以下加强 (1)，并可直接替代其原场极限条件：
\[
  \boxed{\quad\Delta_R\le C\min\!\left\{1,\
          H_R S_R^{16/15}D_R^{-1/60}\right\}.\quad}                    \tag{7}
\]
特别是沿 \(H_R^{60}S_R^{64}=o(D_R)\) 的任意序列，前述方差归一的原磁化场整列趋于同一无质量 GFF。若只检查轴向卷积，\(S_R^{124}=o(D_R)\) 足够；若 \(H_RS_R\) 有界，\(S_R^4=o(D_R)\) 足够。

**保留磁量的单带账。** 设 \(H=H_s,\ S'=S_s,\ M=HS'\)。由 (2) 有 \(M\ge c\)、\(1\le C S'/H\)。短核实际费用至多 \(CM\delta\)，总折叠费用至多 \(CM\)，故取 \(\delta=c_0/M\) 即有 (4) 的两项分别上盖 \(CM^{5/2}/\sqrt T\)、下盖 \(c I_sM^{-2}\)。固定小 \(c_0\) 使内外两球几何始终分离。行费 \(\mathcal E\le C(S'/H)^{3/2}\)，两源格胞 \(L^2\) 范数乘积至多 \(C M^{3/2}\)。取 \(T=C M^9 I_s^{-2}\)，冻结平方跳噪声至多
\[
 C (S'/H)^{3/2} M^{3/2+27} I_s^{-6}\sqrt{d_s}.
\]
因此 \(d_s\ge c I_s^{14}(H/S')^3 M^{-61}\)。由 \(d_s\le C H^2/D_s\)，得到
\[
             I_s^{14}\le C H_s^{60} S_s^{64}/D_s .                    \tag{8}
\]
如上，只对 \(I_s>D_R^{-10}\) 使用 (8)，更小的带质量单独计费。为核对全部误差，令 (7) 右边的非平凡项小于一，由 \(H_R S_R\ge c\) 得 \(S_R\le C D_R^{1/4}\)。在 \(D_R^{-10}/4\le u\le 4D_R^{10}\)、\(s=R/\sqrt u\) 的整个频带，\(S_s\le C D_R^{11/4}\)，\(D_s\asymp D_R\)，且 \(s=R^{1-o(1)}\) 或 \(R^{1+o(1)}\)。\(\delta^{-1}\)、\(T\)、两源的平方范数、\(H_s^{-1}\) 都是 \(D_R\) 的固定幂以内。确定岭误差至多 \(D_R^C s^{-3/8}\)，小于跨球下界 \(cI_sM^{-2}\) 的四分之一。所需各半径及内球 \(c\delta s\) 的行和相对比较亦成立，原因仍是 \(\chi_l\ge c l^{3/2}/S_l\gg l^{1+1/8}\)。因此 (8) 在上述所有需要的带上同时有效，常数与参考宽及带号无关。

**各频带的积分。** 对每个 \(u\)，在上述工作区有 \(H_s\asymp H_R u^{3/4}/P(u)\)，因为 \(F(s^{-2})/F(R^{-2})=1/P(u)\)。归一化谱中由 \(I_s>D_R^{-10}\) 的四倍带质量至多
\[
 \begin{split}
  \kappa_R([u,4u))&
   \le CP(u)\min\{1,H_s^{60/14}S_s^{64/14}D_R^{-1/14}\}\\
   &\le C H_R\,u^{3/4}\, S_s^{16/15} D_R^{-1/60}.
 \end{split}
\]
这里用了 \(\min(1,x)\le x^{14/60}\)，正好消去实际的 \(P(u)\)。低频按 \(S_s\le CS_R u^{-1/4}\)，因此可积费用指数为 \(3/4-4/15=29/60>0\)。高频再乘 \(\Delta_R\) 的 \((1+\lambda)^{-2}\) 权，其指数为 \(3/4+4/15-2=-59/60<0\)。两个四倍几何级数的总和至多 \(C H_R S_R^{16/15}D_R^{-1/60}\)。\(I_s\le D_R^{-10}\) 的其余带总共只付 \(O(D_R^{-10}(1+\log D_R))\)，用了 \(P(u)\le\max(1,u)\)。更低频连同常数项由 \(2P(D_R^{-10})\le C S_R^2D_R^{-5}\le C D_R^{-9/2}\) 上盖，更高频由凹性付 \(O(D_R^{-10})\)。这些均被目标吸收，因为 \(H_R S_R^{16/15}\ge c\)。这就证明 (7)。

**用回固定归一磁窗。** (7) 非平凡时已知 \(S_R\le C D_R^{1/4}\)，故前文的 \(g-F(\mathcal L)\) 行和相对估计与 Fourier 比较继续成立，不需早先的 \(S_R^{260}\le D_R\)。对任意固定实光滑紧支撑 \(f,h\)，在谱幅度 \(R^3F(R^{-2})\) 单位下，两真实磁窗与 Coulomb 配对的误差至多
\[
 C_{f,h}\!\left[ (H_RS_R^{16/15})^{1/2} D_R^{-1/120}
                        +S_R R^{-3/8}\right].                         \tag{9}
\]
固定一枚非零非负参考窗 \(\varphi\)。其真实方差除以 \(R^3F(R^{-2})\) 由 (9) 趋于严格正的 Coulomb 能量 \(V_C(\varphi)\)。在真实方差单位中，任意配对因此趋于 \(C(f,h)/V_C(\varphi)\)。此时 \(H_R^2/D_R\to0\)：由 \(H_R\le CS_R\) 与 \(S_R\le C D_R^{1/4}\) 即得。故每个固定非负窗及其正线性组合的原场负四阶均趋零；套用上节的紧性和矩识别给同一 GFF。对参考窗单独以其原方差归一，单窗 Lee–Yang 特征函数与标准正态之差至多 \(C_\varphi t^4 H_R^2/D_R\)。这项一维估计本身不足以确定跨窗协方差，其 Coulomb 形状由 (7) 与 (9) 支付。

(5) 也可相应加强：若两端 \(P_R,P_{R'}\le K\)，则两宽比不能落在
\[
 [C(2+K)^4,\ cD_R^{1/120}/(2+K)^{31/30}].
\]
这是因为 (7) 给 \(v^2\Delta_R\le1\) 直到上述右端，且非空性保证 \(S_R\le C D_R^{1/4}\)。上节的原易感率增长与指标计数证明原样适用。

## 原格离对角二点与轴向历史的轮廓

实际二点也能逐站读出 (7)。令 \(G_0=\mathcal L^{-1}\) 为无质量简单游走格 Green，记 \(c_{\rm rw}>0\) 为 \(G_0(z)\sim c_{\rm rw}/|z|_2\) 的常数，
\(c_Q=c_{\rm rw}/\int_{[-1,1]^3} c_{\rm rw}|x|_2^{-1}\,dx\)。在 (7) 非平凡的范围，\(0<a<b<\infty\) 固定时，
\[
 \begin{split}
 \sup_{a R\le |z|_2\le bR}
 \left|\frac{R^3g(z)}{F(R^{-2})}-R G_0(z)\right|
    &\le C_{a,b}(\sqrt{\Delta_R}+S_R R^{-3/8}),\\
 \frac{q(\lfloor tR\rfloor)}{\chi_R/R^3}
    &=\frac{c_Q}{t}+O_{a,b}(\sqrt{\Delta_R}+S_R R^{-3/8}+R^{-1}),
                      \qquad a\le t\le b .                             \tag{10}
 \end{split}
\]
为证，写 \(F(s)=c_\infty+\int_{[0,\infty)}(\lambda+s)^{-1}\rho(d\lambda)\)，无质量谱可归入 \(\lambda=0\)。在 \(v=R^2\lambda\) 上取概率
\(\nu_R(dv)=R^2\rho(d(v/R^2))/[(1+v)F(R^{-2})]\)，再将 \(c_\infty/F(R^{-2})\) 放在 \(+\infty\)。由 \(p=1/F\) 逐项微分得
\[
                   \Delta_R=\int \frac{v}{1+v}\,\nu_R(dv).
\]
离对角的归一参照核是 \(R(1+v)G_{v/R^2}(z)\) 对 \(\nu_R\) 的积分，常值端在此贡献为零。对 \(v\le1\)，热核积分中 \(1-e^{-t v/R^2}\le\min(1,t v/R^2)\) 给 \(0\le G_0-G_{v/R^2}\le C\sqrt v/R\)。当 \(1\le v\le R^2\)，有 \(G_{v/R^2}(z)\le C_{a,b} R^{-1}e^{-c_a\sqrt v}\)；这是在时间 \(t\ge c|z|\) 积分 \(Ct^{-3/2}e^{-c |z|^2/t-tv/R^2}\)，小于该时间以 Poisson 步数大偏差上盖。对 \(v>R^2\) 写 \(\lambda=v/R^2>1\)。格 Yukawa 乘 \(\lambda\) 是杀死前最后位置分布；到 \(z\) 需至少 \(c_a R\) 步，机会至多 \((6/(6+\lambda))^{c_a R}\)，故 \(R(1+v)G_{v/R^2}(z)\le C_a\)。因此单核与 \(R G_0(z)\) 的差在小 \(v\) 至多 \(C_a\sqrt v\)、其余至多 \(C_a\)。积分为 \(O_{a,b}(\sqrt{\Delta_R})\)。原格逐点误差 \(O(R^{-2+1/8})\) 在所需单位下为 \(O(S_R R^{-3/8})\)。

对 \(Q_R\) 内整行求和同样有 \(|\chi_R/F(R^{-2})-R^{-2}\sum_{Q_R}G_0|\le C(\sqrt{\Delta_R}+S_RR^{-3/8})\)。小 \(v\) 时用全空间逐点差 \(C\sqrt v/R\)，其余时用 \(R^{-2}(1+v)\sum_{Q_R}G_{v/R^2}\le C\)，常值端包括在内。最后用三维简单游走标准势核渐近 \(G_0(z)=c_{\rm rw}|z|_2^{-1}+O((1+|z|)^{-2})\) 及单位立方求和误差，得 (10) 第二式；\(\chi_R/F(R^{-2})\) 本身有双侧固定常数界。

对 (10) 的轴值在 \(R\) 与 \(tR\) 间求和可读出原轴卷积，
\[
 \frac{\sqrt{t}\, P_{\lfloor tR\rfloor}-P_R}{H_R}
     =c_Q(t-1)+O_{a,b}(\sqrt{\Delta_R}+S_R R^{-3/8}+S_R^2/R).
\]
若 \(t<1\) 则反向求和。整格取整的归一误差以 \(P_R/H_R\le C S_R^2\) 支付。这里两项保留真实的 \(H_R,P_R\)，即使原幅度本身没有统一上下常数也可检验。

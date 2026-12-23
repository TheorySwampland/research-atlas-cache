# 最大中面簇与四点缺口

设 \(D_{4s}\) 是临界零场自由盒，\(L=4s\)。在三个坐标方向各取中缝两端的格面，共六张 \(L\times L\) 的面。记 \(K\) 为某个完整 FK 簇在其中一张面上的最大站数，同时对簇和面取最大。记 \(O\) 为同一枚簇、同一张中缝的最大实际开跨键数。每条键有不同的面端站，故 \(O\le K\)。只在同时到达一侧远叶层的簇上取最大也给合法下界。这些最大值每份原构型只计一次。[达到远端的旧直方](../probe/frontier-stopped-face-hist-result.md)

## 一个少见的簇也足够

写 \(V_*=\max_\Pi \operatorname{Var}_D S_\Pi\)，\(S_\Pi=\sum_{u\in\Pi}\sigma_u\)，原模型没有外场。对 \(t\ge0\) 有
\[
 E e^{tK}\le 12 e^{t^2 V_*/2},\qquad
 \Pr(K\ge m)\le 12\exp[-m^2/(2V_*)].                                 \tag{1}
\]
固定一张面，Edwards–Sokal 给 \(E[e^{tS_\Pi}\mid\omega]=\prod_C\cosh(t|C\cap\Pi|)\)，至少为 \(\tfrac12\exp(t\max_C|C\cap\Pi|)\)。在这张面上施非负场，GHS 将全段的二阶对数导数上盖于零场方差。积分两次，再对六张面求和得到 (1)。对无限自由态中的有限面也成立。对任意图律 \(Q\ll P_{\rm FK}\)，熵变分不等式及 (1) 还给
\[
 (E_Q K)^2\le 2V_*[D(Q\Vert P_{\rm FK})+\ln 12].                     \tag{2}
\]
这里相对熵用自然对数。以任意额外随机资料挑选真实分量仍受最大值约束。[磁化与簇的有限窗尾](fractional-mass.md) · [零场与非负场的相关不等式](https://arxiv.org/html/2510.23423v2#S2.SS1)

令 \(q(k)=G_\infty(0,ke_1)\)，\(B_N=\sum_{\|x\|_\infty\le N}G_\infty(0,x)^2\)，\(N\) 为不小于 \(L\) 的最小二幂。MMS 与增域给 \(V_*\le C L^2\sum_{k=0}^L(k+1)q(k)\)。每个 \(\ell^1\) 半径为 \(k\) 的壳有 \(\asymp(k+1)^2\) 个站，逐个站的两点至少为 \(q(k)\)。因此 \(V_*\le C L^{5/2}\sqrt{B_N}\)。更精细地，任给固定 \(0<\eta<1/2\)，对 \(k\le \eta N\) 与 \(k>\eta N\) 分开用 Cauchy–Schwarz，得到
\[
 \frac{V_*}{N^{5/2}\sqrt{B_N}}\le
 C\left(\sqrt{\eta+N^{-1}}+
       \sqrt{1-B_{\lfloor\eta N/3\rfloor}/B_N}\right).                \tag{3}
\]
后一段的 \(\ell^1\) 壳全在所扣小立方外。仓内反泡图式给 \(d_R\ge c(B_{2R}-B_R)/B_{2R}\)，且所有方差归一子列均高斯时 \(B_N=N^{o(1)}\)、\(B_{\lfloor aN\rfloor}/B_N\to1\) 对每个固定 \(a>0\) 成立。先令 \(N\to\infty\) 再令 \(\eta\downarrow0\)，(3) 左边必须趋零。[反泡图、泡图壳与场紧性](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

因此有两个原格判据。

* 若一列无界宽度上 \(p_s=\Pr(O\ge c s^{4/3})\) 满足 \(-\ln p_s\le s^{1/6-\epsilon}\)，其中 \(c,\epsilon>0\) 固定，则有非高斯子列。全高斯时，由 (1) 得 \(p_s\le 12\exp[-c' s^{1/6}/\sqrt{B_N}]\)。任意固定的多项式小概率都足够。将 \(4/3\) 改成 \(5/4+\delta\) 时，相应的概率代价幂次为 \(2\delta\)。用 \(K\) 本身或其任何真实下界同样成立。
* 更接近端点时，设 \(\Pr(K\ge m_s)\ge p_s\)。若 \(a_s=m_s^2/[N^{5/2}\sqrt{B_N}\ln(12/p_s)]\) 有正上极限，也有非高斯子列。在 \(a_s\ge a>0\) 的充分大宽度上，(1)、(3) 令 \(\eta\) 为充分小的常数倍 \(\min(a^2,1)\)，给 \(B_N-B_{\lfloor\eta N/3\rfloor}\ge c_a B_N\)。覆盖这段区间的有限个二幂壳中至少一个满足 \(d_R\ge c'_a>0\)，且 \(R\) 与 \(s\) 的比有只依赖 \(a\) 的正上下界。式 (2) 也可用 \(E_QK,D(Q\Vert P_{\rm FK})+\ln12\) 代替 \(m_s,\ln(12/p_s)\)。

原先的[均匀标记判据](surface-bulk.md)度量全部面到远端连通站对中的份额。这里可以直接证明一次局部事件，以其发生概率的对数支付代价。此前已证明，全高斯时，在一张指定接缝上有一枚簇实际穿过 \(s^{5/4-\epsilon}\) 条键的概率趋于一，失败概率有拉伸指数上盖。结合 (1)，全簇最大开键数的典型幂次在该反设下恰被夹在 \(5/4\) 两侧。这个既有下界的簇可贴近所选接缝，额外要求到达相距 \(s\) 的远叶时要另作论证。[指定接缝的既有下界](balanced-seam.md)

## 由三步报告给一个原图的见证

固定仅揭 FK 边的停时报表 \(\mathcal F\)。收缩已知开边，合并尚未揭晓的平行物理键。令 \(c_h^\Pi\) 为已知组 \(h\) 已经拥有的真实面站数。对报告确定的一棵零场森林 \(\mathcal T\)，定义
\[
 M_0=\max_{h,\Pi} c_h^\Pi,\qquad
 M_{\mathcal T}=\max_{g,\Pi}\sum_h c_h^\Pi
                   \prod_{e\in[g,h]_{\mathcal T}}\tanh J_e .
\]
不通的路径取零，空路径取一。原条件图中 \(g\) 所在簇面站数的条件均值，是以完整条件图二点给 \(c_h^\Pi\) 加权的和。删到森林后每项由 GKS 单调下降，故逐份报告有
\[
 M_0\le M_{\mathcal T}\le E[K\mid\mathcal F],\qquad M_0\le K .         \tag{4}
\]
由凸性，\(M_{\mathcal T}\) 自身继承 (1) 的指数矩上界。另可直接从 \(K\le L^2\) 推出
\[
 \Pr(K\ge m/2)\ \ge\ \frac{m}{2L^2}\Pr(M_{\mathcal T}\ge m).
\]
因此一份报告可以选最有利的根、面、子图。数值比较 \(M_{\mathcal T}\) 和一次完图中的 \(K\) 时，(4) 给的是条件平均关系。[已知组与树二点的重放](../probe/face-maximum-result.md)

还可逐根选它自己的最短路树，边长取 \(-\ln\tanh J_e\)。设 \(d(g,h)\) 是完整报告图这个度量下的最短路长，\(W_g^\Pi(t)=\sum_{d(g,h)\le t} c_h^\Pi\)。于是
\[
 E[K\mid\mathcal F]\ \ge\ \max_{g,\Pi}\sum_h c_h^\Pi e^{-d(g,h)}
 \ \ge\ \max_{g,\Pi,t\ge0} e^{-t}W_g^\Pi(t).                         \tag{5}
\]
有相同距离的路径按一致规则取树，只需对已知根通到的点取最短路。反向至多损失对数。对任意一根和一面，左侧的路径和等于 \(\int_0^\infty e^{-t}W_g^\Pi(t)\,dt\)。在 \(t>3\ln L\) 的尾至多 \(L^{-1}\)，余下部分至多 \(3\ln L\) 乘以最大的 \(e^{-t}W_g^\Pi(t)\)。故在严格幂次的层面，只需在一份报告内找到一个根和一个半径，使折价后的真实面站数超过 \(s^{5/4+\delta}\)。事后选取这个已知图上的根与半径无需对选择次数作并界。相同的球估计可只在固定森林上工作。当前的森林探针读固定 Kruskal 树上的全根最大路径和。[原停时森林](surface-bulk.md)

从相邻小块独立拼接必须计入概率。举例，若把边长 \(L\) 的面划成边长 \(r\) 的方片，从 \(k\le (L/r)^2\) 个方片各取量级 \(r^{5/4}\) 的见证，且构造只能以 \(e^{-Ck}\) 的概率担保它们同簇，那么代入 (1) 所得的质量除以概率代价平方根仅为 \(O(\sqrt{k}\,r^{5/4})\le O(L r^{1/4})\)。要在 \(r\ll L\) 时越过门槛，仍需让多块共享真实的连接，或提高每块本身可认证的质量。

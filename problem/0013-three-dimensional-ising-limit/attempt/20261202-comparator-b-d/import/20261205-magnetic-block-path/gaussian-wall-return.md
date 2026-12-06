# 把全高斯反设用于拆壁

考虑原最近邻临界无限体积自由态。反设为方差归一化场的所有子列极限均高斯。取已有的无界二点好尺度，四个对称体窗的权重各自和为一，窗间二点记 \(C_R\)，单窗方差记 \(V_R\)。记 \(K_H=-\kappa_{4,H}(M_1,M_2,M_3,M_4)\)。壁是八房间构造中的有限层格点，包括内部隔面与外壁。壁键的增强与入口键的削弱分开计量。[拆壁时保持六个二点的路径](../../../20261205-calibrated-spin-tree/matched-path.md) · [全高斯下的两点分支及可用记录](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/ENTRY.md)

## 一个普通二点就能反驳全高斯

已有硬壁模型把入口调到 \(m_R^2=C_R\)，其中 \(m_R\) 是壁全部取正时一个房间的窗磁化。保留一个房间的这批入口，另外七个房间的入口全恢复原值，壁键也全恢复原值。这个只削弱了原键的真实模型记为 \(H\)。以 \(A,B\) 标记弱入口房间和一个外房间的窗，令 \(y_R=\langle AB\rangle_H/C_R\)。已有混合实场饱和界和四阶增键单调性给
\[
    \frac{-\kappa_{4,I}(A,B,B,B)}{C_R^2}\ \ge\ \frac32 y_R^3 .
\]
在 \(C_R\asymp V_R\) 的相同尺度上，全高斯反设使左端趋零，因此 \(y_R\to0\)。在另加全尾 \(w(R)=R^{3/2}q(R)\asymp(\log R)^\alpha\) 且适用仓内 \(O(1/\log R)\) 四阶上盖时，还有 \(y_R=O((\log R)^{-1/3})\)。一般全高斯反设只使用趋零结论。旧入口试验在 \(R=4,8,16\) 得到 \(8.26\%,3.12\%,1.33\%\)，采用临界估计温度和有限宿主。[原判据及混合探针的量词](../../../20261205-calibrated-spin-tree/reverse.md) · [对数上盖和两侧磁簇的独立下界](../../../20261205-calibrated-spin-tree/bridge.md) · [有限盒数据](../../../20261205-calibrated-spin-tree/measurement.md)

故独立证明某一组匹配入口使 \(\limsup y_R>0\)，已经推出非高斯子列。这首先给一个 \(A\) 和三个 \(B\) 的混合缺口，可再抽取分离子窗。若坚持原先那四个指定窗，另一个直接判据在八个房间都保持校准入口、去掉壁键增强的图上取 \(c_{\rm all}\)。只要 \(c_{\rm all}/C_R\ge1/\sqrt3+\eta\) 沿同一列成立，\(\eta>0\) 固定，便由 \(K_I\ge3c_{\rm all}^2-C_R^2\) 得证。这里取的是两种不同的弱图。

## 高斯反设还能管到原格一侧多远

以下把原格尖锐面迹和已有的正加键四阶输运用于匹配拆壁路径。选旧 SQ 尺度，写 \(h_R\asymp q(R)\asymp C_R\asymp V_R\)。这些尺度的二点内包络为 \(G(z)\le C h_R(R/(1+|z|_\infty))^{3/2}\)，适用于盒内固定倍径，外面固定比例壳用轴向单调性。各窗预先紧支撑于相应房间，几何取固定比例。令 \(j_R=\max_{u\in S}\sum_v(J_{uv}-\beta_c)_+\)，增强只发生于壁内。入口可任意减弱。则存在只依几何的 \(c_0>0\)，在全高斯反设下有
\[
 j_R R^2h_R\le c_0
 \quad\Longrightarrow\quad
 \sup_{H}\frac{-\kappa_{4,H}(M_{i_1},M_{i_2},M_{i_3},M_{i_4})}{V_R^2}
       \longrightarrow0 .                                             \tag{1}
\]
上确界遍历此范围内的零场铁磁加壁、弱入口图，窗可重复；两点配准也允许。这里 \(j_R\) 是每个壁站额外键强之和的最大值。覆盖的强度量级为 \(1/(\sqrt R\,w(R))\)。[好尺度的对角包络](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/ordered-packet-supply.md) · [尖锐面上的联合矩](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-lorentzian/work/sharp-time-trace.md)

证明时，用一个质量 \(O(1)\) 的固定光滑体窗上盖四个窗，另在壁所在的有限张坐标平面上各加一个非负切向光滑窗，其站权为 \(R^{-2}\psi\)，在相关面片上 \(\psi\ge1\)。它们的和记为 \(b\)。原全格中 \(K_I(b,b,b,b)=o(h_R^2)\)。固定宏观厚度时，将各面窗沿法向抹平，所得是普通体测试；让厚度再趋零，尖锐面迹的均方与高矩界给联合四矩及其 Wick 值的传递。这一步只针对原态。对壁站 \(u\)，有 \((G_I b)(u)\le C h_R\)。体项由三维内壳求和给出。单张面在半径 \(t\) 的二幂壳贡献至多 \(C R^{-2}t^2h_R(R/t)^{3/2}\)，求和后为 \(O(h_R)\)，对附近平移面同样成立。

把壁上所有正的增强写成非负对称矩阵 \(P\)，因此 \(P G_I b\le Cj_Rh_R{\bf1}_S\le Cj_RR^2 h_R b\)。选 \(c_0\) 使右侧至多 \(\rho b,\ \rho<1\) 固定。四阶输运给 \(K_{I+P}(b^4)\le (1-\rho)^{-4}K_I(b^4)\)，其中 \(b^4\) 指四槽均为 \(b\)。入口减弱及各窗上盖再由铁磁负四阶的逐槽非负和增键单调性处理。可先在有限自由宿主中使用全格二点作为上盖，再固定 \(R\) 作自由耗尽。这证明 (1)。[正加键的四阶输运式 (1)](https://github.com/ACACIA0047/ising-model-cache/blob/244bb21a1e93d457b4c6a6d99f50937e4f6cfc77/research/critical-3d-ising-yang-mills-transfer/work/positive-coupling-transport.md) · [增键单调性及勘误](https://arxiv.org/html/2611.09151v1)

第一节的单房间判据因此允许剩下这笔壁增强。即使其它房间全开，给定真实壁号后 \(A\) 的磁化仍不超过同入口全正壁值 \(m_R\)。已知实场饱和界直接用于 \(H\)，给 \(-\kappa_{4,H}(A,B,B,B)\ge 3\langle AB\rangle_H^3/(2m_R^2)\)。在 \(m_R^2=C_R\) 时，(1) 迫使 \(\langle AB\rangle_H/C_R\to0\)，统一于这段增强量。在六个二点已匹配的路径上则有 \(\langle AB\rangle_H=C_R\)，于是全正壁读数须满足 \(m_R(\lambda)^2/C_R\to\infty\) 才能进入 (1) 的区间。两式测量的入口条件不同。

## 大部分损失必须落在两端之间

强端也有直接的相对估计。设实际壁内有一棵生成树，其每条键强至少 \(J\)。整壁不同号的概率 \(\epsilon_R\le C R^2e^{-2J}\)，由单键比较和并集界得到。给定全部壁自旋，四个房间独立，每窗条件均值的绝对值至多 \(m_R(\lambda)\)。在整壁同号事件上这四个均值同为 \(+m_R(\lambda)\) 或 \(-m_R(\lambda)\)。所以匹配路径上有 \((1-2\epsilon_R)m_R(\lambda)^2\le C_R\le m_R(\lambda)^2\)，并有 \((1-2\epsilon_R)m_R(\lambda)^4\le F_H\le m_R(\lambda)^4\)。若 \(J-\log R\to+\infty\)，便有 \(K_H/C_R^2=2+o(1)\)。

原有匹配公式按原格至硬壁的方向给 \(K_I/C_R^2=2-6\int(e_h-e_\lambda)\,dB/C_R\)。因此在全高斯反设下，总的带号积分除以 \(C_R\) 必须趋于 \(1/3\)；这是端点恒等式的后果。(1) 和强端估计另将净变化定位到中间区间：在上述强端与任一满足 (1) 的匹配状态之间，四点必须净损失 \((2+o(1))C_R^2\)。不主张损失沿途单调。尚缺该中间段的独立严格上盖，或第一节所需的跨入口二点下界。原场的 Wick 公式不能直接代入中间图。

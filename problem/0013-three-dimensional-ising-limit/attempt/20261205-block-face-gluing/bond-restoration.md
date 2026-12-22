# 恢复原格时，哪一部分方差增量产生四阶缺口

继续用固定非负宽窗 \(M=M_R\)。完整无限体积临界自由态的方差记作 \(V_*=E_*M^2\)，缺口记作 \(D_*=3V_*^2-E_*M^4\)，初始稀疏接合图的对应量记作 \(V_0,D_0\)。以下可用任意确定次序接回缺失的最近邻键。一条键一次从零接回至 \(\beta_c\)，中间各步仍是零场铁磁 Ising 测度。

## 单键的有限增量

在即将接回 \(e=\{u,v\}\) 的图上取期望。写 \(B=\sigma_u\sigma_v\)、\(V=EM^2\)，并记
\[
 a=\operatorname{Cov}(M^2,B),\qquad b=\operatorname{Cov}(M^4,B),
 \qquad s=\frac{\tanh\beta_c}{1+\tanh\beta_c\,EB}.
\]
接键后的密度相对于接键前恰是 \(1+s(B-EB)\)，故
\[
 \Delta V=s a,\qquad \Delta EM^4=s b,\qquad
 \Delta D=s(6Va-b)+3(\Delta V)^2 .                                  \tag{1}
\]
GKS 逐项给 \(a,b\ge0\)。把该条键的耦合视为变量，其在零处的 \(D\) 导数就是 \(6Va-b\)。Camia–Jiang–Newman 的 Ursell 单调性允许其它耦合任意非负和磁源标签重复，故
\[
              0\le b\le 6Va .                                        \tag{2}
\]
这使 (1) 成为两个非负项的精确分解。\(a=0\) 时两项都为零。\(a>0\) 时，\(b/a\) 也等于在接键前条件 \(B=1\) 与 \(B=-1\) 的四阶矩之差除以同两条件的二阶矩之差，两种条件用同一背景图。[Camia–Jiang–Newman，修正证明，定理 1](https://arxiv.org/abs/2611.09151)

这些公式先在有限自由图成立。固定窗与单键时，涉及的期望都是有限自旋多项式，可取自由耗尽。也可从无限稀疏接合自由态起依次恢复可数多条缺键。加入有限多条键的自由态正是对应密度的重加权。所有原键最终都会出现；取任意有限子盒，某一步之后该盒内键已全，GKS 夹逼使各偶矩趋于完整原格自由态的对应值。故每个 \(R\) 的无限求和可先在恢复步数上取极限，然后才送 \(R\to\infty\)。

## 任意一键能恢复的方差

令 \(F_*(u)=E_*[M\sigma_u]\)。Lebowitz 四点界与 GKS 给
\[
          0\le \Delta V\le 2\tanh\beta_c\,F_*(u)F_*(v).
\]
这里 \(F_*\) 有一个对所有格站都有效的估计 \(\sup_u F_*(u)\le C_\varphi V_*/R^3\)。为证，取边长 \(C_\varphi R\) 的格点立方 \(Q\)，使自相关帐篷 \(T(z)=|Q\cap(Q-z)|/|Q|\) 的一个平移乘常数后逐点支配 \(w_z\)。\((G_c*T)(z)\) 是两个平移整块磁化的协方差除以 \(|Q|\)，由 Cauchy–Schwarz 在零位移取最大值。把 \(Q\) 分成常数个可放入 \(w\) 正平台的子立方，它们的磁化各有方差至多 \(C_\varphi V_*\)；再用三角不等式即证。三维逐点红外界还给 \(V_*\le C_\varphi R^5\)。由此得到对恢复次序和无限外体积都一致的上盖
\[
  \sup_e\frac{\Delta V_e}{V_*}\le C_\varphi R^{-1},\qquad
  \frac{\sum_e(\Delta V_e)^2}{V_*^2}
     \le \sup_e\frac{\Delta V_e}{V_*}\,
                  \frac{V_*-V_0}{V_*}\le C_\varphi R^{-1}.           \tag{3}
\]
在 \(G_c(x)=|x|^{-3/2+o(1)}\) 情形，同一推导把右端改进为 \(R^{-3/2+o(1)}\)。

初始状态可以选成几乎不带最终方差的**连通**稀疏接合图。由[跨面估计 (2)–(4)](block-transfer.md)，
\[
        V_0\le C\sum_i v_i\le C_\varphi R^3\ell^2,\qquad
        D_0/V_*^2\le C_\varphi (\ell/R)^3 .                           \tag{4}
\]
第一式用单块的逐点红外上盖 \(v_i\le C\ell^5\)。完整临界态磁化率发散，正平台内求和给 \(V_*/R^3\to\infty\)。故对所有充分大的 \(R\) 可选 \(\ell=\max\{2,\lfloor(V_*/R^3)^{1/4}\rfloor\}\)，同时得到 \(\ell\to\infty,\ \ell/R\to0,\ V_0/V_*\to0\)。几乎全部方差在接回原格密度 \(O(1/\ell)\) 的缺键时恢复。这一点本身只用二点估计。[临界磁化率与 Simon 有限尺度判据](https://www.ihes.fr/~duminil/publi/Courspeccot2.pdf#page=89) · [逐点红外界 (1.6)](https://arxiv.org/html/2404.05700v2#S1.SS1)

## 带原方差权重的检验

对每步 \(a_e>0\)，在接键前的图上计算
\[
      q_e=\frac{6V_e-b_e/a_e}{V_*}\in[0,6],
      \qquad \pi_e=\Delta V_e/V_* .
\]
这里 \(V_e\) 是当步接键前的方差。联立 (1)、(3)、(4) 得
\[
  0\le\frac{D_*}{V_*^2}-\sum_e\pi_e q_e
      =\frac{D_0+3\sum_e(\Delta V_e)^2}{V_*^2}
      \le C_\varphi\big[(\ell/R)^3+R^{-1}\big].                      \tag{5}
\]
于是，在上述选择下，沿一列无界 \(R\) 得到同一宽窗的常数四阶缺口，当且仅当能找到固定的 \(\epsilon,\delta>0\)，在一列无界 \(R\) 上证明
\[
     \sum_{e:\ b_e/a_e\ \le\ 6V_e-\epsilon V_*}
                \Delta V_e\ \ge\ \delta V_* .                        \tag{6}
\]
充分性直接给 \(D_*/V_*^2\ge\epsilon\delta\)；必要性用 \(q_e\le6\)、\(\sum\pi_e\le1\) 丢去 \(q_e<\epsilon\) 的部分。早期 \(V_e<\epsilon V_*/6\) 的任何一步都不能通过此检验。可选择恢复次序以利估计，各步实际耦合、实际窗权与方差权重均保留。固定窗的这个常数缺口结合已有紧性与矩传递产生非高斯场子列。[方差归一化场的传递](https://github.com/TheorySwampland/ising-model-cache/blob/9a720dfd265c815926af4cfa63e39b0d7bb00520/research/critical-3d-ising-conformal-limit-phase-2-session-3/work/field-interface.md)

(6) 给出可直接在不同恢复阶段读取的预言。将 \([0,1]\) 按方差划分，初始段为 \([0,V_0/V_*]\)，键 \(e\) 占据长度 \(\pi_e\) 的区间，其左端为 \(V_e/V_*\)。均匀抽 \(U\in[0,1]\)，初始段令 \(Z=U\)，抽中某键则令 \(Z=b_e/(6a_e V_*)\)。逐键有 \(0\le Z\le U\)，而且积分 (1) 恰得
\[
             6E(U-Z)=(D_*-D_0)/V_*^2 .                              \tag{7}
\]
特别地，若此宽窗趋于高斯，则 \(Z-U\to0\) 于 \(L^1\)。在恢复了最终方差约一半的阶段，按方差抽到的典型键须有 \(b_e/a_e\) 接近 \(3V_*\)（先固定一个正宽度的方差区间，再令其收窄）。

目前已能在原模型中证明 (3)、(4) 的方差恢复量，也能排除稀疏接合图独自提供见证。目前没有使 (6) 成立的界面几何估计。仅对一条键取得严格不等式，或仅看到恢复方差达到固定比例，都还差 (6) 所要求的那部分四阶响应。

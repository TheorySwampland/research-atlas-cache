# 接线单臂、均匀外场与零场原窗四阶

在原三维最近邻临界 Ising 模型，记 \(w(r)\) 为 \(Q_r=[-r,r]^3\cap\mathbb Z^3\) 的外邻层全正时中心的零场磁化，亦即该有限盒中接至外邻层的接线 FK 单臂概率。写 \(\chi_r=\sum_{Q_r}g\)、\(B_r=\sum_{Q_r}g^2\)、\(D_r=1+\log B_r\)，均取自零场无限自由态。对全部充分大半径，
\[
           w(r)^2\chi_r\ge cD_r,\qquad
           r w(r)\ge c'\sqrt{\log\log r}.                               \tag{1}
\]
另有一个保留原窗缺口的读数。固定一枚非零光滑正窗，归一负四阶为 \(d_R\)。当 \(\chi_R\ge K\chi_r\) 时，取一个仅依窗的充分大常数 \(K\)，有
\[
               d_R\ge \frac{c\chi_R}{R^3w(r)^2}
                    \ge \frac{c' D_r}{R^3w(r)^4}.                      \tag{2}
\]
特别地，在剩余 \(p_*=3/2\) 分支，每个固定比例 \(\alpha<3/4\) 都有一个固定 \(\epsilon>0\)，使 (2) 可在每个二幂指标区间 \([\theta J,J]\) 中渐近下比例至少 \(\alpha\) 的原宽 \(R=2^j\) 上取 \(r=\lfloor\epsilon R\rfloor\)（\(0<\theta<1\) 固定）。于是若这些宽度中沿无界子列有
\(w(r)\le C R^{-3/4}D_R^{1/4}\)，同一宽度、同一原窗即有正常数四阶缺口。在全部原宽的 \(d_R\to0\) 假设下，这批宽度上反须有 \(R^{3/4}w(r)/D_R^{1/4}\ge c d_R^{-1/4}\to\infty\)。

## 在磁化率增长以前选外场

取无量纲均匀外场 \(h>0\)，记全格每站均值为 \(m(h)\)。在 \(Q_r\) 条件于外邻层，以全正边界上盖中心均值。从零到 \(h\) 微分该有限盒正边界磁化，所得各站截断二点由 GHS 上盖于零场自由盒二点，再逐项放大到全格，故
\[
                        m(h)\le w(r)+h\chi_r .                          \tag{3}
\]
这一步适用于每个 \(r,h\)。[接线单臂与有符号磁源的空间比较](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-uniqueness-fk-geometry/work/wired-window-pressure.md)

在无限自由态取 \(F_R=\sum f(x/R)\sigma_x\)，一次性缩放至 \(0\le f\le1\)。设 \(V_R=\langle F_R^2\rangle\asymp R^3\chi_R\)，\(A_R=\sum f(x/R)\asymp R^3\)。正窗实轴的 Lee–Yang 下界与增场单调性给
\[
         m(h)\ge \frac{hV_R/A_R}{1+h^2 V_R d_R/6}.
\]
取 \(h=(V_Rd_R)^{-1/2}\) 即有 \(m(h)\ge c_0h\chi_R\)。每个有限支撑窗都有 \(d_R>0\)，例如逐站四点核非负且同站四次严格正。由 (3)，在 \(\chi_R\ge (2/c_0)\chi_r\) 时，\(w(r)\ge c_0 h\chi_R/2\)，得到 (2) 第一式。此前在截去短对后的正窗压强已给此种四阶下界；下面把一份更宽的实际泡图接入同一个单臂。[实场的原窗不等式](bulk-critical-isotherm.md)

给每个充分大的 \(r\)，取首个 \(S=2^j\ge r\) 使 \(\chi_S\ge K\chi_r\)。临界易感率发散确保存在；固定倍径比较给 \(K\chi_r\le\chi_S\le C K\chi_r\)，增大 \(K\) 可使首个覆盖 \(r\) 的二幂仍未越过门槛。对 \(R=S\) 用刚证的第一式，再用
\(d_S\le C\chi_S^2/(S^3D_S)\)，得到
\[
                   w(r)^2\chi_r\ge c D_{S}\ge cD_r .                  \tag{4}
\]
因此这项全半径结论允许磁化率在很长的倍径区间内几乎停住。由 \(\chi_r\le Cr^2\)、\(B_r\ge c\log r\) 即得 (1)。在任意已知 \(\chi_R\ge K\chi_r\) 的另一原宽 \(R\) 上，将 (4) 代回 (2) 第一式，得其第二式。[原窗同宽泡图上盖](window-bubble-bound.md)

最后，在 \(p_*=3/2\) 时按二点前缀记录选宽。对于固定 \(0<\gamma<3/2\)，一段固定幂次区间内渐近下比例至少 \((3/2-\gamma)/(2-\gamma)\) 的原宽满足所有 \(1\le s\le R\) 的 \(\chi_s/\chi_R\le C_\gamma(s/R)^\gamma\)。一次性选小 \(\epsilon\) 使 \(C_\gamma\epsilon^\gamma\le1/K\)。固定倍径又给 \(D_{\lfloor\epsilon R\rfloor}\asymp_\epsilon D_R\)，所以 (2) 有开头的结论。这里 \(w\) 始终取有限接线边界；临界无限自由 FK 单臂需要另一项几何比较。[记录宽的下密度证明](magnetic-port-moment.md)

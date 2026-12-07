# 一段真实磁宽上的 Coulomb 极限

在三维临界最近邻零场原格的平方边际分支 \(p_*=3/2\)，沿用
\(H_R=\chi_R/R^{3/2},\ S_R=2+R^{-1/2}\sum_{j\le R}(1+j)q(j),\
D_R=1+\log B_R\)，置
\[
          \Lambda_R=S_R/H_R,\qquad M_R=1+H_R S_R .
\]
如果某条原宽列有 \(\Lambda_R\to\infty,\ \log M_R=o(\log\Lambda_R)\)，则区间 \([R,\Lambda_R R]\) 内对数占比趋一的原宽给纯无质量 GFF。更精确地，有确定集合 \(G_R\subset[1,\Lambda_R]\)，使 \(\int_{G_R}dw/w=(1-o(1))\log\Lambda_R\)，对任意 \(w_R\in G_R\) 都有经固定参考窗真实方差归一的原磁场在 \(\lfloor w_RR\rfloor\) 趋于同一 GFF。这里允许 \(H_R S_R\to\infty\)，也不要求与泡图的增长速度比较。

由[原轴向比较](coulomb-rate.md)，对 \(1\le w\le\Lambda_R\) 有
\[
 S_{wR}\le C(2+S_R/\sqrt w+H_R\sqrt w)
                   \le C'S_R/\sqrt w .
\]
最后一步使用 \(S_R/\sqrt w\ge\sqrt{H_RS_R}\ge c\)。因此 \(H_{wR}\ge c/S_{wR}\ge c\sqrt w/S_R\)，且 \(H_{wR}\le C H_R\sqrt w\)。对 \(F_r=F(r^{-2})\asymp\chi_r\) 和 \(\Delta_r=1-tp'(t)/p(t)|_{t=r^{-2}},\ p=1/F\)，得到
\[
 \frac{F_{wR}}{w^2 F_R}\ge c/M_R,\qquad
 \int_1^{\Lambda_R}\Delta_{wR}\frac{dw}{w}
       =-\frac12\log\!\left(\frac{F_{\Lambda_R R}}
                                    {\Lambda_R^2 F_R}\right)
       \le C+\tfrac12\log M_R .                                         \tag{1}
\]
因此可删去对数占比 \(o(1)\) 的宽度，使 \(\Delta_{wR}\) 在余集一致趋零，例如取阈值 \(\sqrt{(C+\log M_R)/\log\Lambda_R}\)。再删 \(w>\Lambda_R/M_R\) 的部分，只损 \(\log M_R\) 对数长度；其余 \(H_{wR}^2\le C H_R^2\Lambda_R/M_R\le C\)，对每枚固定非负原窗均有 \(d_{wR}\le C_f/D_R\to0\)。

\(\Delta_{wR}\to0\) 使每个固定频率比的归一逆谱趋线性；Stieltjes 乘子上盖 \(\max(1,|\xi|^{-2})\) 允许对有限光滑测试取极限。平方边际的同格行和相对误差对所有充分大宽一致 \(o(1)\)，原四阶小量对正窗及其正线性组合给联合高斯。[谱到原整场](coulomb-rate.md) 故上述余集满足所称结论。取整只改 \(o(1)\) 的频率比，可直接从原格的定尺度矩估计应用于最近整数。此结论识别该区间多数原宽的磁场分布；它不自行确定最初那枚宽度的场极限。

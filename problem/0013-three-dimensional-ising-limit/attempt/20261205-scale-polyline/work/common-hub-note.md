# 末层铁磁共号和删键树

在原周期格和自由盒的全图上只加入末层的一枚共号 \(\eta=\pm1\)，作用为 \(s\eta Y\)。\(Y\) 是用原训练样本的全盒平均自旋标准差归一化的全盒平均。给定 \(\eta=+\) 时，原格承受空间均匀正外场。冻结 \(s=.25,.5,1,2\)，用 \(\cosh(sY)\) 在原构形上作精确玻尔兹曼变换。自由盒对原 FK 组的反号轨道精确平均，\(L=8,16\) 用此前独立长链，\(L=32\) 用另留的原 FK 验证链。所有四阶结果都用原四窗平均单窗方差 \(V_0\) 的平方归一化。

## 删键树与 Gaussian

删除八个顶层子盒之间的所有原键后，固定 \(\eta\) 下八盒独立。四个窗各位于不同的同型自由子盒，边长 \(b=L/2\)，沿每轴的窗中心为 \(b/2\)、支撑半宽为 \(b/3\)，权重是原乘积 bump。令 \(Y_B=\sum_{x\in B}\sigma_x/(L^3\,\mathrm{sd}_{\rm train})\)。四窗在 \(\eta=+\) 时的共同均值为

\[
m(s)=\frac{\langle M_B\sinh(sY_B)\rangle_{B,\mathrm{free}}}
{\sqrt{V_0}\,\langle \cosh(sY_B)\rangle_{B,\mathrm{free}}}.
\]

因此树的混合二点是 \(m(s)^2\)，四窗四点是 \(m(s)^4\)，负连通四点为 \(K_{\rm tree}=2m(s)^4\)。在各个 \(b\) 上，八条自由子盒 SW 链每条保留 16384 步。每个 FK 簇大小 \(n_C\) 和窗质量 \(m_C\) 给定以后，统一正场 \(k\) 的配分比为 \(\prod_C\cosh(kn_C)\)，有场窗均值为 \(\sum_Cm_C\tanh(kn_C)\)。同一批小盒链给周期和自由两种原单位的读数。

对于与原观测有同一协方差的 Gaussian，给定共号后的均值位移是 \(\eta s\,\operatorname{Cov}(X_i,Y)\)，条件协方差固定。因此

\[
K_{\rm G}=2s^4\prod_{i=1}^4\operatorname{Cov}(X_i,Y),\qquad
X_i=M_i/\sqrt{V_0}.
\]

同一组原链删除时一起重算 \(K_\star\) 和 \(K_{\rm G}\)。涉及树的差和比值另计入独立子盒链的误差。\(s=0\) 项保存原格四点核验。

## 读数

| 边界 | \(L\) | \(K_\star\) | \(K_{\rm G}\) | \(K_{\rm tree}\) | 同链 \(K_\star-K_{\rm G}\) |
| --- | --- | --- | --- | --- | --- |
| 周期 | 8 | .353296 | .0296181 | \(9.2340\cdot10^{-7}\) | \(.32368\pm.00444\) |
| 周期 | 16 | .368295 | .0285328 | \(5.0603\cdot10^{-7}\) | \(.33976\pm.01427\) |
| 周期 | 32 | .354863 | .0270100 | \(2.9731\cdot10^{-7}\) | \(.32785\pm.01833\) |
| 自由 | 8 | .00421721 | .00183819 | \(5.4456\cdot10^{-5}\) | \(.002379\pm.000139\) |
| 自由 | 16 | .00367563 | .00190779 | \(5.6798\cdot10^{-5}\) | \(.001768\pm.000395\) |
| 自由 | 32 | .00438305 | .00189566 | \(5.4119\cdot10^{-5}\) | \(.002487\pm.000270\) |

表中 \(s=.5\)。自由盒的树下界约为 Gaussian 星端的 \(2.85\%\) 至 \(2.98\%\)，周期格约为 \(1.10\cdot10^{-5}\) 至 \(3.12\cdot10^{-5}\)。四个预定强度的树下界在六个盒中都低于 Gaussian 星端。实际自由盒的星端在 \(s=.25,.5\) 均高于 Gaussian 对照。在 \(s=1\) 时三点估计都偏低，其中 \(L=32\) 的差小于一个标准误。在 \(s=2\) 时三个自由盒都明显偏低。自由盒最后一档的权重 ESS 比例为 \(0.135\) 至 \(0.164\)。

在无共号的删键模型中，不同子盒之间的窗二点为零。混合二点 \(\operatorname{Cov}_{\rm cut}(X_i,Y)\) 保留本盒的项，等于 \(\langle M_B\sum_{x\in B}\sigma_x\rangle/(L^3\,\mathrm{sd}_{\rm train}\sqrt{V_0})\)。自由三盒的该下盖分别为 \(.14463,.14612,.14434\)，约占各盒原 \(C_{iY}\) 平均的 \(41\%\)。这里的树信号和 Gaussian 扣除是末层有限盒的读数。

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 uv run script/common-hub-run.py
~~~

零耦合小盒核查精确复现 \(Z_B(k)=\cosh(k)^{b^3}\) 和窗均值 \(\tanh k\)。原子盒分箱存在 <code>output/raw/common-hub/</code>，六种边界与尺寸、各强度、成对误差和二点均在结果文件中。

[程序](../script/common-hub-run.py) · [自由子盒采样器](../script/common-hub-small.cpp) · [完整数据](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/common-hub-result.json)

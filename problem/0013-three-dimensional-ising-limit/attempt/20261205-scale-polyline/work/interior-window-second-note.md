# 第二个窗尺度的八倍宿主盒检验

主窗尺度为 \(R=16\)，宿主 \(L=128\)，原最近邻耦合 \(\beta=0.221654626\)。保持原四面体中心及 \(R/6\) 的逐轴窗宽。使用同一宿主图同时记录中央 \(R=8,16,32\) 的窗。目标 \(R=16\) 另外作精确图自同构平均，自由盒用八个坐标反射，周期格用三个轴步长 32 的 64 个平移。每个平均仍估计同一中央四窗的有限图期望。同一原构形的多个空间像作为一组，误差按整条独立链删除。

## 开工基准

先用三个并发进程各做 192 步预热和 256 步计时采样。每步包括真正的 Swendsen–Wang 更新、中央三组窗及目标窗的空间像。保留步用时为 \(0.07696\) 至 \(0.07804\) 秒。三个进程的峰值 RSS 分别约 \(125.64,126.47,125.64\) MiB。基准只记录耗时和内存。

据此在正式抽样前冻结自由五链、周期四链，每链预热 1024 步、保留 2304 步，三进程并发。名义墙钟为 13.0 分钟，计入 \(8\%\) 余量为 14.0 分钟。正式种子在 <code>output/raw/interior-window-second/interior-window-second-plan.json</code>。正式链种子与基准和此前其他宿主的链独立。

## 回传

从完整原 FK 构形逐簇条件平均原四窗二点及普通四点。\(W\) 是三种二点配对乘积之和，\(F\) 是普通四点。精确有限图矩给
\[
W_{\rm free}-F_{\rm tor}\le K_{\rm free}\le K_\infty.
\]
用先前独立周期 \(R=L=16\) 样本的原窗方差 \(V_{\rm ref}\) 作共同单位，自由、周期、分母三组分别删除整链重算并合成标准误。正下界要求 \(W_{\rm free}/W_{\rm tor}>F_{\rm tor}/W_{\rm tor}\)。中心窗与空间像平均的差用同链删法另核对。

## 读数

九条链实际用时 786.98 秒（13 分 07 秒），按冻结设计一次完成。空间平均的回传估计为

\[
\frac{W_{\rm free}-F_{\rm tor}}{V_{\rm ref}^2}
=0.002368\pm0.004353,
\qquad
\frac{W_{\rm free}}{W_{\rm tor}}=0.6837\pm0.0638,
\qquad
\frac{F_{\rm tor}}{W_{\rm tor}}=0.6500\pm0.0070.
\]

| 原量 | 估计 |
| --- | --- |
| 自由 \(W_{\rm free}\) | \(.00153385\pm.00013659\) |
| 周期 \(W_{\rm tor}\) | \(.00224350\pm.00006333\) |
| 自由 \(F_{\rm free}\) | \(.00105430\pm.00010751\) |
| 周期 \(F_{\rm tor}\) | \(.00145822\pm.00002606\) |
| 共同原方差 \(V_{\rm ref}\) | \(.178724\pm.000311\) |

回传点估计为正，约为 \(0.54\) 个合并标准误，符号尚未分辨。中央原窗估计 \(0.002326\pm0.007781\)。自由组的标准误贡献是 \(0.004276\)，占总方差约 \(96.5\%\)，分别删任一自由链后的回传从 \(-0.000862\) 到 \(0.004570\)。原四窗直接给出自由 \(K/V^2=0.020808\pm0.001732\)，周期 \(0.033238\pm0.001514\)。两边界自己的窗方差分别为 \(.151808\pm.001005\) 与 \(.153707\pm.000195\)。所有样本构成冻结的单次试验。

## 复现

~~~sh
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 uv run script/interior-window-second.py --host 128 --benchmark
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 uv run script/interior-window-second.py --host 128 --freeze 2304
OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 uv run script/interior-window-second.py --host 128 --run 2304
~~~

[采样器](../script/interior-window-second-sampler.cpp) · [驱动](../script/interior-window-second.py) · [数据](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-magnetic-block-path/interior-window-second-result.json)

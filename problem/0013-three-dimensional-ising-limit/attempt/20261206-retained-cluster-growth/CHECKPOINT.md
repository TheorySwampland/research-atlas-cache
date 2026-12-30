# 受控近似重整化的路线判断

2026-12-06（洛杉矶），新尝试启动前。这里的目标是精确临界、零场、三维最近邻 Ising 的方差归一磁化场具有一个非高斯子列。仓库基线为 `f8549ec`。本页保留启动时的判断。本轮检验另记在 [尝试入口](ATTEMPT.md)。

Owner 的[近似重整化思想](https://github.com/ACACIA0047/research-discussion/blob/main/topic/approximate-renormalization/README.md)允许修改后的相互作用保留到终点。评价一个调节，要看它在同一条实际路径上能给原模型的哪些观测量提供比较，以及调节后哪一步变得可算。

## 优先判断

第一位是保留每个父盒内评分前 75% 的接触簇对，按上一层留下的实际分量接合下一层。把读数换成均匀选一站所见簇的平均大小，等于每单位体积的簇大小平方和。删键使这个量逐构形减小，故其下界直接传给原格。如果它在一列边长上超过 \(L^{3/2}\) 一个固定幂，仓内[原格反泡图判据](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)即给非高斯子列。两枚不同簇合并时平方和增加 \(2ab\)，其中 \(a,b\) 为合并前的大小。这使实际大簇跨接缝的贡献可以单独检验。

从旧自由盒原始链（`20261205-scale-polyline/output/raw/fk-parent-fraction-deep/`）按完整链复算下表。这些原始链已于 2026-12-23 清理，`probe/` 中的脚本直接读取它们与同一尝试的 `split-seam/`，或经 `layer-probe.py`、`separator-spin.py`、`terminal-transfer.py` 间接读取，重跑前先在 `20261205-scale-polyline/` 重新采样：

~~~sh
uv run script/fk-parent-prune.py --fraction --deep
uv run script/fk-parent-prune.py --fraction --deep --sides 256 --output output/fk-parent-fraction-deep-256-result.json
uv run script/split-seam-sample.py --mode total-orbit --sides 16
~~~

最细块边长为 8，数值逆温度为 0.221654626。先对每档的 `P75_second` 或 `P90_second` 求样本平均，再除以该档盒体积，比较相邻两档。误差为分别删一整链后按独立盒长合并的一标准误。每档四条链，最大盒每链只有 96 份记录。

| 每层保留的接触簇对 | 32 到 64 | 64 到 128 | 128 到 256 |
| --- | ---: | ---: | ---: |
| 75% | 3.36 ± 0.11 | 3.87 ± 0.23 | 3.41 ± 0.60 |
| 90% | 3.39 ± 0.12 | 3.95 ± 0.23 | 3.52 ± 0.62 |

门槛为 \(2^{3/2}\simeq2.828\)，长期几何平均须越过一个固定比例。上表是不同自由宿主之间的比较。同一盒内各次接合如何贡献，还要在同一份构形上记录。固定叶长后逐层独立重抽八份自由子盒的特定方法已有[亚临界障碍](../20261205-fk-overlap-growth/work/local-deficit.md)。

第二位是四副本 \(s-p\) 路径的两点下界。在 \(16^3\) 周期格上，用实际前层再做末层，以完整物理关系读取的远端两点除以原格近端两点为 0.516，只做末层为 0.500，配对增量为 \(0.0156\pm0.0015\)。这里只测了格距 2 到 4。尚须在能传回无限格的尺度上控制最近邻磁路的历史依赖。[同起点对照](../20261205-scale-polyline/work/signed-rank-continuation.md)

## 其它尝试

* [末层辅助自旋](../20261205-scale-polyline/work/terminal-response.md)允许保留全部正辅助作用。自由盒 \(L=8,16,32\) 的响应约为 0.84、0.86、0.86，高斯基准为 1。缺少无界尺度上的固定余量。
* [双正端柱](../20261207-gap-audit/work/positive-cylinder-displacement.md)把固定窗的原格判据归结为倍尺费用。宽 64 的[两链复测](../20261202-comparator-b-d/work/free-sided-column-check.md)在 1152 次测量中有 1140 次没有分歧簇贯通。其无界宽度估计仍开放。
* [保方差随机森林](../20261205-scale-polyline/work/seam-balanced-arm.md)使标量原四阶精确等于森林中两条磁路距离的函数的平均，缺少两路在同一森林中足够接近的概率下界。[四强四弱](../20261205-scale-polyline/work/native-block-amplification.md)给出了真正的多层放大。产生放大的粗层改动对原四窗的净影响仍待控制。
* [原双热桥](../20261205-fk-overlap-growth/probe/thermal-hit-result.md)在 \(32^3\) 解释约一半的真实四窗接通，重复站逐渐集中于较少样本。将它留作几何检验，[绕路补偿](../20261205-fk-overlap-growth/work/cavity-path-erasure.md)可用于分析两点路径的记忆费用。

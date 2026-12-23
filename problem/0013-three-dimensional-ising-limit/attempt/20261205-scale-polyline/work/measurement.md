# 周期格实验

## 四个原始区域

取 \((0,0,0),(0,L/2,L/2),(L/2,0,L/2),(L/2,L/2,0)\) 四个中心。在每一轴上，以到该中心的周期位移 \(d\) 取权 \(\exp[1-1/(1-(6d/L)^2)]\) 当 \(|d|<L/6\)，其余位置取零。三轴权重相乘后按窗归一化，总和为 1。四个窗互离，\(M_i\) 为窗内原格自旋的加权平均。每次粗粒化同时保存各窗乘积以及四个单窗平方的条件加权和。这使末端仍能读出原格的 \(C,F,V\)。

## 同时加强两类键

各尺寸单独从最近邻临界数值 \(\beta_*=0.221654626\) 起步。先对原格所有键统一调弱，再重复粗粒化和全格调节。确定调幅的读数是位于末端四面体上的点二点 \(C^{\rm pt}\)。先使其预期下降约 \(20\%\)，再把少掉的 \(20\%\) 分配给每个粗格层。调幅只使用点二点，四个原格宽窗的 \(F\) 留作验证。各层读数来自已带全部历史相互作用的样本。在相邻调幅很小时，使用同一批构形的重加权差估算二点增量，并另行测量各层实际达到的二点。

| 原格 \(L\) | 细格 \(J_-\) | 各粗格依次添加的 \(\lambda(N+H)\) 系数 |
| ---: | ---: | --- |
| 8 | 0.2193808011 | 0.002231688，0.003198792 |
| 16 | 0.2209069713 | 0.000561275，0.001927640，0.001467743 |
| 32 | 0.2214145576 | 0.000148450，0.000702538，0.001687540，0.000709692 |

各尺寸分别用 8 条训练链，原格每链保留 4096 次更新，其余层保留 2048 次。冻结所有参数后，在原格、弱图、最终图分别独立运行 10 条 Swendsen–Wang 链，每条预热 512 次后保留 4096 次。原图使用原来的自旋与最近邻键。最终图使用式 (2) 的全部键。磁窗读数对 FK 簇着色精确平均。以每条链为一个独立组，删除整链估计误差。表中的调幅视为已固定。混合多个模型和原方差的读数在每一组分别重算，保留各组内部的协方差。[每条验证链的均值](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow/replica-mean.tsv) · [各层读数、校准和小格核对](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow/lift-result.json)

独立验证得到的点二点 \(C^{\rm pt}_J/C^{\rm pt}_I\) 依次为 \(0.993\pm0.016,\ 1.014\pm0.026,\ 0.992\pm0.033\)，宽窗二点 \(C_J/C_I\) 为 \(0.912\pm0.012,\ 0.926\pm0.022,\ 0.904\pm0.022\)。点二点配准以后，宽窗二点仍有约一成差异。\(L=32\) 的 \(8^3\) 中间层最初 4 条验证链读数较低，增加 16 条独立链后得到 \(0.03365\pm0.00108\)，预定目标为 \(0.03506\)。本次追加没有更改参数。[归一化结果](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow/measurement.json)

## 只读上一层文件的复算

用另一套实现对每种弱图独立运行 8 条链，每条留下 4096 个样本。只保留每次样本的第一层粗格自旋和原窗标记。把这一层文件重新读入，乘以当前格的 \(\exp[\lambda(N+H)]\)，对下一次保留映射取值相同的状态合并，再存盘。以后每次只读上一层。终点的 256 种构形在各尺寸均有直接观测，轨道对称合并后可以写出整张经验有效作用量表。权重的有效样本量为 \(32068,32030,31892\)，各自满额为 \(32768\)。链内时间相关由整链误差处理。[终点权重、全部 Walsh 系数、四面体与磁窗标记](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow/terminal-table.zip) · [逐层复算检验](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow/coarse-result.json)

从初始粗样本直接把所有权重相乘，可在 \(6\times10^{-14}\) 以内重现各层逐态合并得到的加权矩和。在各个最终图上，两种独立实现的点 \(C,F\) 及宽窗 \(C,F,K,K/V^2\) 相差至多 1.75 个合并标准误。\(L=32\) 的弱图两种实现间，宽窗 \(C\) 和 \(K\) 原先相差约 2.6 至 2.7 个合并标准误。另起 12 条弱图链，每条预热 2048 次、保留 4096 次，得到 \(C=0.03038\pm0.00059,\ K=0.001330\pm0.000053\)，相对前两批的 \(V,C,F,K\) 均相差小于 1.57 个合并标准误。入口表沿用预先固定的主验证组。[额外弱图验证](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow/weak-check.json)

## 每层选择键的方向

在独立的粗格样本中，用前四条链选方向和幅度，写出全序列，后四条链比较最终四窗读数。各层先在上一步选出的模型上试加基本的 \(\lambda(N+H)\)。用这一步产生的宽窗 \(C\) 当目标，分别调整其它候选方向的幅度到同一个 \(C\)，再选 \(F\) 最小的候选。下一层接收所选的加权粗格样本。参考组从头到尾使用固定混合方向。

第一轮候选为 \(N,H,N+H\)。第二轮事先固定再加入 \(N-H/4,\ H-N/4\)，仍按原规则运行。第二轮是在看过第一轮后作的探索，复用了原留出链。\(H\) 已经含有面对角线和的 \(1/2\)。两轮全部候选在训练组匹配 \(C\) 的残差小于 \(10^{-12}\)。在同一留出链成对比较时，原方差归一化取自独立主验证组的点估计，表中标准误条件于该归一化和已选的整套参数。

| \(L\) | 三个候选选出的方向，从大格到小格 | 相对固定混合的 \(\Delta K/V_0^2\) | 五个候选的 \(\Delta K/V_0^2\) |
| ---: | --- | ---: | ---: |
| 8 | \(N,N\) | \(+0.00164\pm0.00041\) | \(+0.00301\pm0.00074\) |
| 16 | \(N,H,N\) | \(+0.00070\pm0.00029\) | \(+0.00131\pm0.00048\) |
| 32 | \(N,H,N,N\) | \(+0.00016\pm0.00023\) | \(+0.00022\pm0.00039\) |

第五个候选加入后，原来选 \(N\) 的各层均选 \(N-H/4\)，原来选 \(H\) 的各层均选 \(H-N/4\)。使用正负调节时，留出组 \((\Delta C,\Delta F)\) 在 \(L=8,16,32\) 分别为 \((1.32,-2.85)\,10^{-4}, (9.10,-0.193)\,10^{-5}, (-3.19,-0.849)\,10^{-5}\)。相对于参考组，\(L=8\) 的 \(K\) 增量主要由 \(F\) 降低给出，\(L=16\) 主要由留出组的 \(C\) 漂移给出。每组四对独立链，近似 95% 区间用 \(t_3\)。两批试验都只有 \(L=8\) 的区间完全高于零。正负调节下，留出组的权重有效样本量依次为 \(15848,15929,15857\)，满额为 \(16384\)。[第一轮读数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow/bond-profile-result.json) · [正负调节的冻结参数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow/bond-profile-signed-schedule.json) · [留出组读数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow/bond-profile-signed-result.json)

## 本机复算

在本尝试根目录运行。以下两步只使用已保存的整数计数、状态表和每链均值。

~~~sh
uv run --python 3.11 script/exact-flow.py
uv run --python 3.11 script/evaluation.py
~~~

若需从头产生整数计数、训练和采样输出，可按下列顺序运行。原始大型检查点已于 2026-12-23 清理，入口表、冻结参数、终点概率表、汇总统计和精确计数见[提交 `38bcfd5`](https://github.com/TheorySwampland/research-atlas-cache/tree/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-periodic-block-flow)。

~~~sh
uv run --python 3.11 script/exact-decimation.py --rebuild
uv run --python 3.11 script/exact-flow.py
clang++ -std=c++20 -O3 -DNDEBUG script/lift-flow.cpp -o /tmp/ising-periodic-block-flow
uv run --python 3.11 script/lift-flow.py /tmp/ising-periodic-block-flow --length 4 --phase validation --kept 16384
uv run --python 3.11 script/lift-flow.py /tmp/ising-periodic-block-flow --length 8 16 32
uv run --python 3.11 script/lift-flow.py /tmp/ising-periodic-block-flow --length 32 --phase extend --extend-layer 2
uv run --python 3.11 script/coarse-replay.py sample 4 0.215 --label sanity --replicas 4 --kept 1024
uv run --python 3.11 script/coarse-replay.py replay 4 --label sanity --add 2=0.05
for side in 8 16 32
do
    uv run --python 3.11 script/coarse-replay.py sample "$side" --freeze "output/raw/lift/$side/pilot.json"
    uv run --python 3.11 script/coarse-replay.py replay "$side" --freeze "output/raw/lift/$side/pilot.json"
done
uv run --python 3.11 script/coarse-check.py
uv run --python 3.11 script/bond-profile-selection.py fit
uv run --python 3.11 script/bond-profile-selection.py test
uv run --python 3.11 script/bond-profile-selection.py fit --signed
uv run --python 3.11 script/bond-profile-selection.py test --signed
uv run --python 3.11 script/evaluation.py --from-raw
~~~

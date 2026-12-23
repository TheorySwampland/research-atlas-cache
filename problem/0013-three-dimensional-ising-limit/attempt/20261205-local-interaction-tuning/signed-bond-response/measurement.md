# 原立方格的双向调键试验

沿用自由边界 \(48^3\) 盒、\(R=8\)、四面体布局的四个正磁窗和 \(\beta=0.221654626\)。各档同时存在于同一个哈密顿量，全部比较固定原格方差。四窗面向立方体八角中的四角，中心反演把它们送到另外四角。在每一个尺度，向这两组方向的物理键分别加 \(a_j\) 和减 \(a_j\)，始终保持铁磁性。符号由训练选定。转回原格的选模标准是[四臂下界所覆盖的实际四点份额](response.md)。

## 两种实际相互作用

* **离散键组。** 在半径 \(k=1,2,4\) 的八个对角格站上取三条径向出键，每档两个方向各 12 条，共 72 条。每一档候选为 \(\pm0.045/j,\ \pm0.0225/j\)，\(j=1,2,3\)。
* **连续路径。** 各八分体沿对角方向把 7 枚单位格立方顶角相接，通入相应磁窗或它的中心反演位置。每枚立方取全部 12 条最近邻边。三个尺度依次包含第 1 枚、第 2 至 3 枚、第 4 至 7 枚立方，两个方向在各档分别有 48、96、192 条键，合计 672 条。每档候选改成 \(\pm a/j,\ \pm a/(2j)\)，\(a=0.01882485\)。这样两族最大允许的 \(\sum_e\delta_e^2\) 同为 0.06615。两族各用独立随机数。[实际格键位置](signed-geometry.hpp) · [离散键组方案](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-signed-bond-response/protocol.json) · [路径方案](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-signed-bond-response/corridor-protocol.json)

每族的训练和验证分别有 5 组、12 组独立重复，每组有三种相互独立的数据。四臂从四条不同的 FK 链抽样，每组 48 个中心共同站、每臂每站 48 次扫描，预热 384 次。源质量加权的蓄水池给一份保留的奇电流，再在偶键上独立补正偶电流。两电流相遇的样本每组取两份独立的 64 块蓄水池，每块 32 次扫描，预热 768 次，使用 12 种配对平移，需要在完整电流支撑的并图上接通。普通配分比单独用 1536 次自旋扫描计算。每份样本直接记录改动键的奇占据、正偶占据或自旋键能。依照真实 Boltzmann 权从同一原格样本重加权，各候选两种符号与有限强度的所有阶数都保留。[四臂采样](witness.cpp) · [实际相遇与自旋采样](meeting-sample.cpp)

从中心往外，每次保留已选各档，只让新档在四个候选中选一个。所用标准是 \(B=(S_J/S_0)/(K_J/K_0)\)。\(S\) 是四臂下界，\(K\) 是实际负连通四点。验证时还计算只依赖修改图相遇对数权和普通配分比的 Jensen 下界。每档都必须改动。各族收齐训练数据、写出并冻结键强后，分析程序才读该族的新验证数据。区间是按整组独立重复删一得到的逐项近似 95% 区间，组内不同站及不同平移保留相关性。有限预热与有限有效样本均限制精度。

## 离散键组的独立结果

三个尺度依次选择 \(+0.045,-0.0225,-0.015\)，正号表示增强向四个磁窗方向的键，负号表示增强向另一组方向的键。训练时相对原证书的净倍率为 1.351，独立验证为 0.846 [0.708, 1.011]。下表各项都以相同读数的原格值为 1。

| 开启的档 | 四路抵达 | 倒数回访 | 修改图四臂下界 | 实际四点 | 精确比值传回的四臂下界 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 第一档 | 0.882 | 1.070 | 0.944 | 1.034 | 0.913 |
| 前两档 | 0.817 | 1.094 | 0.894 | 1.009 | 0.886 |
| 三档 | 0.784 | 1.081 | 0.847 | 1.001 | 0.846 |

三档的四路抵达区间为 [0.661, 0.929]，倒数回访为 [0.959, 1.218]，实际四点为 [0.941, 1.065]。只用 Jensen 传回时，相对原证书的下界为 0.714 [0.595, 0.857]，保住精确比值传回的 84.4%。全部反转的事先指定对照给 1.204 [0.724, 2.004]。本次不能据此稳定划分三个尺度的优化方向。[冻结的键强](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-signed-bond-response/choice.json) · [独立验证及逐档导数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-signed-bond-response/result.json)

作为后续诊断，又在冻结布局上估计了[二点加法费用](transfer.md)。两个只收费加强方向的界给 5.75 和 4.19 个原四臂下界单位，两个区间都很宽。原四臂下界点估计只占实际四点的 2.51%，单一小盒中的加法估计无法确认正的回传余量。[二点费用](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-signed-bond-response/envelope.json)

## 连续路径的独立结果

重新训练后，三档对面向磁窗路径的绝对键强改变量依次为 \(-0.018825,-0.009412,+0.006275\)，反向路径取其相反数。即中心两档增强背向磁窗的那组，接近窗的一档增强面向窗的那组。训练批净倍率依次为 1.091、1.457、1.634。下面是参数冻结后的全新样本。

| 开启的档 | 四路抵达 | 倒数回访 | 修改图四臂下界 | 实际四点 | 精确比值传回的四臂下界 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 第一档 | 1.033 | 1.000 | 1.032 | 1.009 | 1.023 |
| 前两档 | 1.083 | 1.036 | 1.122 | 1.013 | 1.108 |
| 三档 | 1.106 | 1.054 | 1.165 | 1.052 | **1.107 [0.862, 1.423]** |

用完全反转的符号，净倍率为 0.977 [0.792, 1.204]。三档打开时，四路抵达区间为 [0.882, 1.386]，倒数回访为 [0.915, 1.214]，实际四点为 [0.925, 1.198]。只用修改图相遇时的平均对数权作 Jensen 回传，净倍率降为 0.885 [0.673, 1.163]。独立样本上，在各档开启前，面向磁窗方向的净对数响应点估计依次为 −2.55、−4.95、+3.09，与训练锁定的三个符号一致。各档的区间分别为 [−9.82, 4.73]、[−19.80, 9.90]、[−15.74, 21.91]，都跨零。这组三尺度的点估计同时改善了四路抵达和回访修正，独立样本还不能确认其真实收益。[冻结方案与训练数据摘要](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-signed-bond-response/corridor-choice.json) · [独立验证及逐档导数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-signed-bond-response/corridor-result.json)

## 复现

[压缩样本](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-signed-bond-response/sample.tar.gz) 包含两族全部原始 CSV 和四臂种子记录，两个选择文件和两个结果文件按样本文件保存了 SHA-256。解包到本目录后，可直接重算训练、验证和小图精确检验。

~~~sh
tar -xzf sample.tar.gz
uv run response.py fit
uv run response.py confirm
uv run response.py fit --protocol corridor-protocol.json --raw raw/corridor --choice corridor-choice.json
uv run response.py confirm --protocol corridor-protocol.json --raw raw/corridor --choice corridor-choice.json --result corridor-result.json
uv run envelope.py
uv run check.py
~~~

从新检出的本目录重新生成采样时，先用两种采样器的 pilot 阶段，再分别运行四臂采样器的 validation 阶段和相遇采样器的 holdout 阶段。四条命令各加一次 --corridor 就会使用路径几何及另一套种子。小图以有理数枚举 \(3\times2\times2\) 盒的 \(4096\) 份自旋构形，检验四条改动键的全部 16 种方向配置，并核对二、四、六个有标号磁端的键响应上界。[四臂采样命令](witness-run.py) · [相遇采样命令](launch-meeting.py) · [误差精确校核](check.py)

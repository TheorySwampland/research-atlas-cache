# 带源奇偶图的相遇

在 \(L=6R\) 的自由盒，仍用原来的四个正四面体磁窗。格键模型沿用上一轮冻结的键强，对照采用原最近邻模型。数值用 \(\beta=0.221654626\)。每份观测分别抽两份带源奇偶图，先测四个端点是否已在并图的同一分量，再算所有能直接连结两个源分量的单边补入概率。下表按原格方差平方归一，均为原格非高斯信号下界的点估计。概率按端点真实磁权计算。标出的区间是逐档近似 95% 抽样区间。[窗形及冻结参数](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-critical-quartic-family/running-setting.json) · [条件补边恒等式](contact.md)

| \(R\) | 模型 | 已经接通的概率 \(E g_0\) | 加入单边机会后的概率 \(E g_1\) | 单靠已接通返回的信号 | 包含单边机会的信号 |
| ---: | --- | ---: | ---: | ---: | ---: |
| 4 | 原格 | 0.3355 | 0.3671 | 0.01333 [0.01211, 0.01455] | 0.01458 [0.01299, 0.01618] |
| 4 | 逐层调键 | 0.2710 | 0.2992 | 0.00712 [0.00539, 0.00885] | 0.00786 [0.00597, 0.00976] |
| 8 | 原格 | 0.3922 | 0.4177 | 0.01539 [0.00768, 0.02309] | 0.01639 [0.00843, 0.02434] |
| 8 | 逐层调键 | 0.2564 | 0.2839 | 0.00423 [0.00176, 0.00671] | 0.00469 [0.00227, 0.00711] |
| 16 | 逐层调键，独立分块估计 | 0.2467 | 0.2660 | 0.00523 [0.00376, 0.00671] | 0.00564 [0.00408, 0.00720] |

在三档调键模型中，按点估计，单靠奇偶并图的连通分别占这个下界的 91%、90%、93%。这里取的是补一条边就能见证的信号作分母。真实四点还含允许多步补边的贡献。\(R=8\) 的补边增量估计为 0.0275，区间为 [−0.0023, 0.0572]，该增量在这一档的精度较差。\(R=16\) 的增量为 0.0193 [0.0148, 0.0237]。各次测量均保留了全部无源奇边环，所以已经接通可以由环传递。[直接配对统计](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-forced-magnetic-contact/meeting-estimate.csv) · [独立分块统计](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-forced-magnetic-contact/meeting-bank-estimate.csv)

## 数值方法

每个模型与尺度有六个相互独立的重复，每个重复有两条独立的 Swendsen–Wang 链，另外使用独立种子抽端点和奇偶图。\(R=4\) 每条先预热 384 次，再留 4096 次，\(R=8\) 依次为 512、3072 次。每次对两个源窗计算 \(w\)，并按条件窗权从同一 FK 簇抽两个端点。固定 FK 生成森林，在其余开边独立抽公平位，再逐叶恢复唯一满足源奇偶的树边。估计原格信号的分母用新原格链的单窗方差。误差以整个重复为单位作删一估计，并在有两个独立模型输入时合并方差。[采样器](meeting.cpp) · [运行与误差](meeting-study.py)

为减少两个稀疏源权直接相乘的波动，另作一次独立试验。对每种源分别把一条链的 1536 次扫数分成 64 个块。每块按各次 \(w\) 的比例抽取一份构形，保留块内平均 \(w\) 与所抽的带源奇偶图，再将两套独立样本按事先给定的 16 个循环位移配对。条件于各自的轨迹，加权入选使每块对分子平均的估计无偏。每个重复中的 1024 个块配对共享样本，误差按六个独立重复计算。分母采用上一轮六条独立原格对照链的方差并传播其误差。\(R=4\) 的交叉检查给 \(E g_0=0.297\) [0.238, 0.356]，与直接配对结果相容。\(R=16\) 用 1536 次预热后的六个重复，给 \(E g_0=0.247\) [0.194, 0.299]。[分块采样](meeting-bank.cpp) · [分块配置与统计](meeting-bank-study.py) · [分块结果](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-forced-magnetic-contact/meeting-bank-estimate.csv)

## 复现与校核

从本目录运行以下命令可重建两个估计表。脚本复用相邻研究尝试的同一套窗权和格键实现。[基础格键实现](../critical-quartic-family/running-seam.cpp) · 原始观测与运行参数（`raw/current-contact.tar.gz`）

~~~sh
uv run meeting-study.py /tmp/ising-contact-repeat --sizes 4 8 --output /tmp/ising-contact-repeat.csv
uv run meeting-bank-study.py /tmp/ising-contact-bank-repeat --sizes 4 16 --output /tmp/ising-contact-bank-repeat.csv
uv run check.py
~~~

小图的有限状态求和用有理数比较直接 Ising 磁矩与完整奇偶图加独立补边所得的四点。单桥、两桥串联、四边形及带两条对角线的图均满足换源等式，并对各有序端口对核对了局部桥量的上界。加权平面扇形的二点型为 \(71749/465960\)，独立的 Kac–Ward 逆矩阵计算复现此数。四窗的平滑对数密度差分在三个不同的二次改键强度下也保持原值。[有限图检查](check.py)

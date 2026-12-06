# Apple M2 上的 FK 更新与逐层读数

自由边界三维立方盒，逆温度 `0.221654626`，单链。Metal 负责原模型的一步 Swendsen–Wang 更新，包括抽开键、求连通分量、给每个分量重新赋符号。读取 P75、P90 时，CPU 从这份真实开键构形重建边长 8 的叶块，逐层使用上一层生成的分量选取接触对。每帧包含两条路径的接触计数、原模型和两条路径的团质量平方和及各自最大的 256 个团质量。

## 计时

下表为第一轮九次测量的中位数，单位毫秒。每对数字按单线程 CPU、Metal 或混合程序的顺序排列。

| 边长 | 给定同一构形求分量和质量 | 原生更新一步 | 更新一步并读取 P75、P90 |
| ---: | ---: | ---: | ---: |
| 32 | 0.462 / 0.246 | 1.13 / 0.100 | 2.67 / 2.40 |
| 64 | 3.12 / 0.545 | 9.05 / 0.271 | 22.95 / 17.41 |
| 128 | 25.13 / 1.77 | 74.08 / 2.10 | 198.28 / 150.04 |

原生更新每四步提交并等待一次，按每步摊分。构形读入计时包括向 Metal 共享缓冲区复制开键、求解并等到共享内存上的标签与质量可用。整帧计时包括 GPU 提交与等待、CPU 整理并写完整一行至内存流。两个程序均使用已预热的链，端到端用时取各自独立构形。第一轮三种边长合计 21.08 秒，混合测试进程峰值 RSS 为 139.0 MiB，包含 CPU 对照与 Metal 缓冲区。第二轮重复时，边长 128 的整帧为 199.44 / 152.82 毫秒。

边长 128 另测每八次更新读取一次 P75、P90。连续五帧的中位用时从单线程 CPU 的 729.40 毫秒降至混合程序的 169.87 毫秒，同一采样间隔下吞吐量为 4.29 倍。五帧的测时范围分别为 722.97 至 733.37 毫秒、167.01 至 176.25 毫秒。每次都读数的三轮完整测量仅提升至 1.31 至 1.33 倍，留下的主要开销在 CPU 上重建叶块、给接触对排序并记录团质量。

## 核对

* 每种边长在 GPU 链预热 128 步后取九份构形。CPU 按相同 Philox4x32-10 计数器重算每条键和每个点的候选符号，逐点核对。另用原 CPU 并查集核对每个点的团标签、团质量和实际赋予的符号。每种边长的九份构形全部吻合。
* 从原 CPU 更新中同时取出开键构形和完整记录，由混合程序读入这份构形，原模型、P75、P90 的整行记录逐字节相同。以边长 32、种子 5031、预热 8 步进行回归检查，修改前后的正式 CPU 采样器连续三份记录逐字节相同。
* CPU 原生采样器保持 mt19937_64 和 53 位开键阈值。GPU 使用 Philox 和 32 位开键阈值，两者的开键概率差小于 $2^{-32}$。逐键核对使用相同的 Philox 随机数和 32 位阈值。这里的速度表示每帧耗时，平衡性质与有效样本量另需统计。

## 重现

在尝试目录运行以下命令。需要能访问本机 Metal 设备。

```sh
mkdir -p output/raw/metal-label
clang++ -std=c++20 -O3 -fobjc-arc -Wall -Wextra -framework Foundation -framework Metal script/metal-fk-pilot.mm -o output/raw/metal-label/pilot
/usr/bin/time -l output/raw/metal-label/pilot output/metal-fk-pilot-cadence.csv
```

[Metal 测试程序](../script/metal-fk-pilot.mm) · [CPU 逐层读数](../script/fk-parent-prune.cpp) · [首次计时](../output/metal-fk-pilot.csv) · [重复计时](../output/metal-fk-pilot-repeat.csv) · [八步读取一帧](../output/metal-fk-pilot-cadence.csv)

## 在边长 256 上测接缝四阶

GPU 跑原格的零场更新，每隔八步交出整盒自旋。CPU 给定这份自旋，重新抽取八个子块内部的 FK 键，按原接缝程序生成报告。每个查询阶段都求保留零、二、四枚枢纽的森林矩，并对真实条件图做 16 次更新。生产用的 Metal 核支持每条链独立的 Philox 密钥，开边概率使用与原 CPU 相同的 53 位阈值。小盒验证对同一份自旋和随机数逐项比较了原程序与新入口的接缝报告，也逐键核验了新阈值。[生产入口与验证](../script/metal-seam-forest.mm)

单链短测每份记录约 1.24 秒。正式第一组四链并行，每链先预热 1024 步，再取 64 份，整组 256 份约 2 分 43 秒。四条链预热后，每条取得一份记录约需 1.6 秒，其中 GPU 推进原格约 0.16 秒，CPU 重抽子块约 0.54 秒，计算三个接缝阶段约 0.88 秒。第二组用四个新种子增加第四个查询阶段。两组的第 0、2 条链由独立随机自旋起步，第 1、3 条链由全正起步。输出的外部磁化单位均为 1048576，在统计时再用实测原二点归一。[接缝结果与误差](seam-forest.md)

第二组查到 512 对，整组约 2 分 57 秒。随后使用同一可执行文件和八个新种子，按相同设置分两批复测，各约 2 分 31 秒。16 条链共 1024 份报告，各批计算时间合计约 10 分 42 秒。三份初始计时报告单独存放。[两组计时与原始文件摘要](../output/raw/metal-seam/study-provenance.json) · [独立复测的计时与摘要](../output/raw/metal-seam/confirm-provenance.json)

从尝试目录编译。命令中的输出路径应为新文件。原始样本的每条种子与计时写在同名前缀的 `.log` 中。

~~~sh
mkdir -p output/raw/metal-seam
clang++ -std=c++20 -O3 -fobjc-arc -framework Foundation -framework Metal script/metal-seam-forest.mm -o output/raw/metal-seam/sample
output/raw/metal-seam/sample --verify-metal
output/raw/metal-seam/sample 256 8043276157720291001 1024 64 8 1048576 random output/raw/metal-seam/replay-baseline.csv 128
output/raw/metal-seam/sample 256 4389209364221082130 1024 64 8 1048576 random output/raw/metal-seam/replay-area.csv 512
~~~

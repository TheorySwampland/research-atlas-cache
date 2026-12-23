# 原立方格的四个分离磁窗

在 Apple M2、24 GiB 内存的 Mac 上测量简单立方格、零场、最近邻 Ising。主数据采用自由边界和 \(\beta=0.221654626\)，文献给这一数值临界点的误差为 \(5\times10^{-9}\)。每一档用八条独立链。原模型和修改模型读同四个符号磁窗。[临界温度的 Monte Carlo 来源](https://journals.aps.org/pre/abstract/10.1103/PhysRevE.97.043301)

## 原格结果

四个窗是边长 \(R\) 的小立方，中心取一枚边长 \(3R/2\) 的立方的交替四角。这使四个中心构成正四面体，各窗之间留有正比例间距。窗内用可分的光滑权，各轴以中点 \(t=(2i+1-R)/R\) 取 \(\exp[(1-1/(1-t^2))/4]\)，在 \(|t|\ge1\) 延拓为零，每窗归一到总权一。量

\[
 D=\frac{\langle M_1 M_2\rangle\langle M_3 M_4\rangle+
              \langle M_1 M_3\rangle\langle M_2 M_4\rangle+
              \langle M_1 M_4\rangle\langle M_2 M_3\rangle-
              \langle M_1 M_2 M_3 M_4\rangle}
             {\sqrt{\prod_i\langle M_i^2\rangle}}
\]

在高斯场中为零。自由盒在中心测量并合并两枚互补四面体。主序列取外盒边长 \(L=6R\)。表中区间是按独立链删一重算的近似 95% 区间。

| \(R\) | 自由盒 \(L\) | 原模型 \(D\) | 95% 区间 | 窗间相关 \(C/V\) | 电流相遇率 |
| ---: | ---: | ---: | ---: | ---: | ---: |
| 4 | 24 | 0.01553 | [0.01306, 0.01799] | 0.145 | 0.368 |
| 8 | 48 | 0.01402 | [0.01064, 0.01740] | 0.135 | 0.387 |
| 12 | 72 | 0.01342 | [0.01028, 0.01656] | 0.132 | 0.384 |
| 16 | 96 | 0.01037 | [0.00608, 0.01467] | 0.124 | 0.336 |

将四个原模型的下端点一起检验，以 \(t_{7,1-0.05/4}=2.8412\) 作 Bonferroni 校正，每个尺度再取独立链与连续分块两种标准误中的较大者，四档最小的单侧近似 95% 下界是 **0.00490**。这个数字的范围是表中四档。最大尺度的点估计比最小尺度低，有限数据仍容许缓慢衰减。电流相遇率由 \(D/[2(C/V)^2]\) 反推，四档标准误依次为 0.025、0.033、0.029、0.043。单窗方差从 0.15016 降到 0.03738，两端间有效幂约为 1.003，仍是这段尺度内的读数。[自由盒判据和相遇率恒等式](aggregate-star.md#如何传到原无限格)

固定 \(R=8\)，将自由盒边长由 32 改到 48 和 64，\(D\) 依次为 0.00516、0.01402、0.01963。相应周期盒得到 0.28050、0.16439、0.11412。几何和外盒比例要同时固定。解析上，若在无界尺度列能给固定比例自由盒的 \(D\) 一个正下界，那一列可传到原无限格。现有统计下界还不满足这个量词。

![原模型自由盒的四档尺度及边界对照](https://github.com/TheorySwampland/research-atlas-cache/raw/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-critical-quartic-family/four-window-size.png)

误差棒为各档近似 95% 区间。\(R=8\) 处的两个外盒对照在横向略微错开以便阅读。

## 接入整批局部作用

先用每个 \(2^3\) 格胞中的两枚不交星，在全部格胞同时打开 \(h=0.00055725393\)。这等价于在全格四分之一的边上接入满强度半正态振幅作用，再调整两类二体计数使其期望恢复基准值。周期格由对称性匹配每枚星的六个二点。自由盒匹配两类总和。确定性铺格保留坐标置换与中心反演，四个窗有两个方差类、两个配对类，分别用于归一和 Wick 扣除。

| \(R\)，\(L=6R\) | 修改后 \(D\) | 配对估计的变化 \(\Delta D\) | \(\Delta D\) 的 95% 区间 |
| ---: | ---: | ---: | ---: |
| 4 | 0.01552 | −0.000005 | [−0.000022, 0.000012] |
| 8 | 0.01401 | −0.000012 | [−0.000074, 0.000051] |
| 12 | 0.01344 | 0.000021 | [−0.000107, 0.000149] |
| 16 | 0.01009 | −0.000284 | [−0.000725, 0.000158] |

这四档中，局部改变对分离磁窗的净影响小于原信号，数据尚未定出一致方向。把原模型与这份修改版的八个端点一并作单侧近似 95% 校正，最小下界为 0.00392 左右。按单位体积计的局部星积均值变化则约为 \(1.1\times10^{-4}\)。在周期格上，校准使这笔变化精确等于加权局部负连通四点的下降量。解析上它有与体积无关的每站正下界。分离四窗读到的量只取决于星给定外部后的低阶部分。[总响应的推导](aggregate-star.md#四个宏观区域)

## 共用格点与振幅

将体内每个中心的 20 个星全部打开，每项系数仍取 \(h\)。原链到新律的权重有效比例在 \(L=72\) 只剩 0.0016，故对 \(R=8,12,16\) 用独立的含四体耦合的链直接采样，再校准二点。三档最终补偿的权重有效比例为 0.998、0.998、0.992。所得 \(D\) 依次为 0.0112 [−0.0029, 0.0253]、0.0146 [0.0011, 0.0281] 和 −0.0039 [−0.0529, 0.0450]。最大档尚未分辨符号。原链的大权差结果在数据表中保留了低重叠标记。

对于真正的全网振幅作用，所有最近邻键共用同一站上的振幅。取半强度 \(z=1/12\) 并直接采样。三档的归一化信号及近似 95% 区间如下。各档按实际原模型的最近邻、面对角和轴向两步三个能量均值重调，权重有效比例分别为 0.963、0.821、0.548。

| \(R\) | \(L\) | 全网振幅模型 \(D\) | 95% 区间 |
| ---: | ---: | ---: | ---: |
| 4 | 24 | 0.0154 | [0.0069, 0.0240] |
| 8 | 48 | 0.0469 | [0.0155, 0.0783] |
| 12 | 72 | −0.0146 | [−0.1042, 0.0749] |

\(R=8\) 第一批的点估计偏高，故保留首批结果，另在其校准点附近启动八条新链，每链保留 3072 次扫描，并重新匹配同一份原模型二点。复跑得 **0.00911 [−0.02612, 0.04434]**，权重有效比例为 0.998。相对原模型的变化从首批的 \(+0.03287\) 改为复跑的 \(-0.00491\)，复跑差值区间为 [−0.03945, 0.02963]。第一次的升高未能复现。完整网络在这次预算下尚未给出有把握的跨尺度正下界。

在 \(2^3\) 自由盒还能直接积分所有振幅。使用交替四角的四个单站，原信号为 0.00773223。在满强度 \(z=1/6\)，全模型的信号减少 0.00029820。只把八个独立计算的星系数按正确密度相加，减少 0.00003376。前者是后者的 8.83 倍。把强度减半，相应变化为 −0.00000353 和 −0.00000395。由此，单星系数在整格打开后的误差需要实测，即使一个小立方也已看得出。半正态积分核查了尾部和求积阶数，另有纯符号 \(2^3,3^3\) 自由盒的有限状态求和与直接枚举交叉检验。[完整振幅的小盒结果](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-critical-quartic-family/four-window-radial.csv) · [纯符号小盒结果](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-critical-quartic-family/four-window-exact.csv)

## 数值方法与复现

* 原模型使用 Swendsen–Wang 更新。给簇独立赋号的二点、四点条件均值用于基准，直接自旋矩作交叉核验。强度 \(h\) 的变化由同一条链成对重加权。每个留一链样本分别重做耦合拟合。自由盒不交星另在同一批种子上计算能量与四窗矩的**联合** FK 条件期望，替换线性响应估计，二阶及以上仍由直接重加权给出。
* 自由盒主序列的原始能量分链 \(\widehat R\) 均小于 1.002。将输入 \(\beta\) 各移 \(5\times10^{-9}\)，在原链上重加权估得这四档的 \(D\) 移动均小于 \(5\times10^{-7}\)。每条主链先丢弃 512 次扫描。各档每链保留的次数、种子与修改模型的起始参数记在运行脚本及设置表。完整统计还给出每条链分成四段的误差诊断。权重有效比例是重要性权重的 Kish 量，链的时间相关性另由独立链与分块处理。
* 完整振幅模型每站只有一个被六条边共享的 \(r_i\)，先验为单位半正态。全格同时用 \(z r_i r_j s_i s_j\)，另调符号的最近邻、面对角和轴向两步耦合。选 \(z=1/12\)，即满强度 \(1/6\) 的一半。振幅用截断正态条件抽样，符号用允许有号耦合的簇翻转。裸参考先验取弱四次先验的高斯极限。这些修改版匹配同体积的原格局部二点总和，未另行识别它们各自的无限体积临界点。
* 重叠星模型每站打开所有可用的三邻点组合，体内有 20 个。每项的 Gibbs 系数是 \(h\)。当原链与新律的重加权重叠很小时，在新律中直接模拟含四体键的簇更新，再以小的二体参数修正匹配基准。直接模拟的各链与原模型链使用独立种子，对两边同时删链，因而差值区间包含目标二点本身的统计误差。

编译时使用 Apple clang 21。共享的 [FK 工具](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-current-numerics/work/fk.hpp) 的 Git blob 为 \(\mathtt{454713e5999f0ab484c1d97865aafd2954fc030d}\)。以下命令从本尝试目录运行。

~~~sh
FK_INCLUDE=/Users/Reiko/Project/Research/Topic/ising-model-cache/research/critical-3d-ising-current-numerics/work
RUN_DIR=$(mktemp -d /tmp/ising-window.XXXXXXXX)
for sampler in mc fk-response radial-mc hyper; do
    clang++ -std=c++17 -O3 -DNDEBUG -I "$FK_INCLUDE" "four-window-$sampler.cpp" -o "$RUN_DIR/$sampler"
done
python3 four-window-run.py "$RUN_DIR/data" --binary "$RUN_DIR/mc"
python3 four-window-run.py "$RUN_DIR/fk" --mode fk --binary "$RUN_DIR/fk-response"
python3 four-window-run.py "$RUN_DIR/radial" --mode radial --settings four-window-settings.csv --binary "$RUN_DIR/radial-mc"
python3 four-window-run.py "$RUN_DIR/repeat" --mode radial_repeat --settings four-window-settings.csv --binary "$RUN_DIR/radial-mc"
python3 four-window-run.py "$RUN_DIR/hyper" --mode hyper --settings four-window-settings.csv --binary "$RUN_DIR/hyper"
uv run four-window-analysis.py "$RUN_DIR/data" > "$RUN_DIR/main.json"
uv run four-window-slope.py "$RUN_DIR/fk" --main-dir "$RUN_DIR/data" > "$RUN_DIR/joint.json"
for model in radial repeat hyper; do
    uv run four-window-radial-analysis.py "$RUN_DIR/data" "$RUN_DIR/$model" > "$RUN_DIR/$model.json"
done
uv run four-window-export.py "$RUN_DIR" "$RUN_DIR"
~~~

逐扫描原始记录分为两包，已于 2026-12-23 清理。原模型包包含 96 份主链和 32 份相同种子的辅助 FK 记录，后者复用了原样本。修改模型包包含 24 份全网振幅链、8 份复跑链和 24 份重叠四体模型链。Git 历史中保留全部主统计、耦合、误差、诊断和复现代码。[估计表](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-critical-quartic-family/four-window-estimate.csv) · [完整统计](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-critical-quartic-family/four-window-statistics.json.gz) · 原模型原始链（`raw/original-chains.tar.gz`） · 修改模型原始链（`raw/modified-chains.tar.gz`）

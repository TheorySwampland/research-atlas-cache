# 从可计算端向原格调入口

解析构造用精确 \(\beta_c\) 和原无限格方差。本机试验用 \(\beta=0.221654626\)、边长 \(6R\) 的自由立方盒、相同四个归一化四面体磁窗。每个房间每个面的切向格键按到窗中心投影的距离分为三组。分界为 \(R/4\) 与 \(R/2\)。在 \(R=4,8\) 时，每个房间的三组分别有 \(24,72,504\) 和 \(96,288,2520\) 条实际出键。每条入口键强是 \(\beta t_j\)。[几何](room-geometry.hpp) · [最初试验方案](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-calibrated-spin-tree/protocol.json)

记 \(C\) 为本尺寸普通原格的两窗磁关联，\(V\) 为本尺寸原格的单窗方差。\(m\) 用单房间固定正壁 FK 测。\(c_{\rm all}\) 在全部房间入口软化且壁号恢复普通的图上测。\(c_1\) 只软化低坐标房间并在其余七个房间接回全部原键，测这个房间到三个其余窗的平均二点，三对在所用对称布局中有相同的期望。写 \(x=m^2/C,\ y=c_1/C\)。给定 \(x=1\)，在单房间普通图保住任何固定的 \(y>0\)，就能由[混合四点界](reverse.md#拆掉共号约束后的两个判据)传回原格。

## 先匹配六个两点，再拆掉共号

首轮三种选法是统一开全部入口，按近、中、远顺序逐档开，以及倒序逐档开。在每一条路径上从零起步，只用原格训练二点选择位置，使 \(m^2\) 接近 \(C\)。\(R=4,8\) 各有 5 条普通训练链，独立验证各用 10 条普通链及每方案 12 条正壁链。普通链预热 512、保留 2048 扫，正壁验证链预热 768、保留 4096 扫，每条保存前后两半。近优先和远优先均在第一档已达到训练目标，其余两档在这两组确为零。\(R=8\) 的三个冻结向量分别为 \((.050947,.050947,.050947),(.358735,0,0),(0,0,.100405)\)。

| \(R=8\)，独立验证 | \(m^2/C\) | \(c_{\rm all}/C\) | \(c_1/C\) | 共号四点 \(2m^4/V^2\) |
| --- | ---: | ---: | ---: | ---: |
| 统一 | 0.940 | 0.0000572 | 0.0286 | 0.0323 |
| 近优先 | 0.997 | 0.0000264 | 0.0376 | 0.0363 |
| 远优先 | 0.956 | 0.0000332 | 0.0204 | 0.0334 |

三种共号模型都有强四点，一次把全部入口还给普通壁时的跨窗传导极少。这些全房间软化链中，\(R=8\) 三种方案的普通四矩 FK 估计均没有录到非零项，不能把零次记录当成精确的零。放开另外七个房间后可以清楚分辨跨窗传导。此处的 \(c_{\rm all}/C\) 和 \(c_1/C\) 是不同物理模型的两点比。单房间验证的 \(R=8\) 预热和采样长度与普通链相同。[完整比较及逐项近似 95% 区间](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-calibrated-spin-tree/comparison.json)

## 三档同时调强度

为让每一档在实际匹配时均工作，另冻结近、中、远三档的强度曲线
\(t=(\min(1,4s),\min(1,s),\min(1,s/4))\)。依旧在各个尺度重新按 \(m^2=C\) 拟合 \(s\)。\(R=16\) 的训练目标沿用六条既有原格链，验证用本轮六条全新原格链（预热 768、保留 1536），并另开六条单房间普通链。较小尺寸的单房间验证各为八条新链，三个尺寸的正壁验证各为八条。参数冻结后才对相应的普通模型取数。下表的误差按各类独立完整链分别删一、再合并方差，用逐项近似 95% 区间表示。

| \(R\) | \(s\) | 独立验证 \(x=m^2/C\) | 独立验证 \(y=c_1/C\) | \(y^3/x\) |
| ---: | ---: | ---: | ---: | ---: |
| 4 | 0.07384 | 0.887 | 8.26% [7.42%, 9.11%] | \(6.36\times10^{-4}\) |
| 8 | 0.04874 | 1.013 | 3.12% [2.54%, 3.70%] | \(2.99\times10^{-5}\) |
| 16 | 0.03265 | 1.076 | 1.33% [0.84%, 1.83%] | \(2.21\times10^{-6}\) |

对应的共号四点除以原格方差平方为 0.0343、0.0375、0.0421。\(R=4\) 的拟合达到预定试剂量上限，正壁验证前后两半的 \(m^2\) 为 0.02053 和 0.01911，实际 \(x\) 低于一。数表使用实测 \(x\)。这是有限盒上的比较。无界尺度的固定下界来自共号模型的精确校准，而普通端尚无这样的估计。[独立原格 R16](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-calibrated-spin-tree/graded-native-R16.json) · [独立单房间 R16](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-calibrated-spin-tree/graded-one-R16.json) · [训练时引用的原格资料](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-critical-quartic-family/running-estimate.json)

也实测了两个不追求 \(x=1\) 的折中，在 \(R=8\) 取 \((.60,.83,1.00)\) 或 \((1.00,.83,.60)\)。单房间可保留原两点的 74.5% 或 59.1%，但正壁 \(x\) 为 22.0 或 22.4。混合四点公式中的 \(y^3/x\) 为 0.0188 或 0.00922。完全保留原边的方案有 \(y=1,\ x=23.9,\ y^3/x=0.0419\)，这两个折中在该盒上都没有改善原有正壁判据。较近组更弱的 \(R=8\) 普通链，前后半段的 \(c_1\) 相差 2.52 个配对标准误。[R8 五个单房间方案](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-calibrated-spin-tree/ordinary-one-R8.json)

## 一条普通入口能传多少

在完全开缝的原图独立抽房间簇与外部簇，直接数两边实际到达同一条入口的构形，再以该键的 \(\tanh J_e\) 独立补通。另采样全原格两点，逐入口给出 Simon–Lieb 上界。上下式都先在精确期望上成立，以下数字分别是其有限样本估计。每个尺寸用八组独立链，每组两张宿主，分别预热 512 次、保留 2048 次。[上下式及簇的选法](bridge.md#可以在普通边界上独立测量的下界)

| \(R=8\) | 直接一键下界 | 允许所有绕行的实测 \(c_1\) | Simon–Lieb 上界 |
| --- | ---: | ---: | ---: |
| 统一 | 0.000271 | 0.000292 | 0.000923 |
| 近优先 | 0.000352 | 0.000383 | 0.001284 |
| 远优先 | 0.000197 | 0.000208 | 0.000725 |

直接一键下界点估计占普通实际值的 92% 至 95%。独立样本不能把这个占比定到百分点精度。作为量级检查，即使上界也只到原 \(C=0.01019\) 的 7% 至 13%。两个温和折中中，一键下界则只占实测值约四至五成。对本批严格匹配的方案，两岸同时到达实际入口的供给已经很小。R4 入口样本（`raw/supply/summary-R4.json`） · R8 入口样本（`raw/supply/summary-R8.json`）

## 按普通外侧磁腿重新选键

最后一次选择使用开缝样本中每一条入口的外侧磁腿 \(G_E^f(v,B)\)，即固定共号磁化增量时的普通传导导数。三个外窗取平均。先在低坐标房间内按坐标置换的对称轨道合并，再在近、中、远各档内分别按外侧磁腿排序。预先取最高约四分之一、中间约一半、最低约四分之一，精确并列和对称轨道完整保留。在每档中给这三组分别加 \(4s,s,s/4\) 的入口比例，上限为一。为每个 \(R\) 独立匹配 \(m^2=C\)，选择和剂量锁定后重开八条正壁和八条单房间普通链。\(R=8\) 的最远档有 891 条键的训练外腿估计同为零，这只表示训练样本中未录得抵达。冻结的选法（`raw/ranked/selector.json`）

\(R=4\) 的三组入口比例为 \((.151663,.037916,.009479)\)，实测 \(x=0.999,\ y=7.16\%\) [5.87%, 8.45%]。\(R=8\) 的比例为 \((.079720,.019930,.004982)\)，实测 \(x=0.998,\ y=4.13\%\) [3.53%, 4.72%]。相同尺寸只按三个几何档调强度的 \(y\) 为 8.26% 和 3.12%。按外腿选择后 \(R=8\) 的点估计上升，\(R=4\) 的点估计下降。依然缺少无界尺度的保留率下界。[选键程序](ranked-gate.py) · [独立核算](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-calibrated-spin-tree/comparison.json)

## 复现

[复算包](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-calibrated-spin-tree/sample.tar.gz)保留冻结的全部入口、正壁原始读数、逐键供给、种子与按键排序的资料。普通 FK 的逐链及前后半链统计在同一提交的结果 JSON 中，全部普通逐扫记录原在完整样本包（`raw/full-sample.tar.gz`）中，已于 2026-12-23 清理。解开复算包后可在本目录重算总表和树图精确例子。

~~~sh
tar -xzf sample.tar.gz
uv run compare.py
uv run check.py
~~~

完整的再采样入口见[普通图采样](ordinary-run.py)、[正壁校准与独立验证](wired-room.py)、[普通两侧的入口测量](contact-supply.py)、[按外腿选择和冻结](ranked-gate.py)。普通图和逐入口采样器编译时把本工作区内已有的 FK 头文件加入包含目录。下列命令可重放 \(R=8\) 的三档同时调节。

~~~sh
WORK_DIR=$(mktemp -d /tmp/ising-reverse.XXXXXXXX)
FK_INCLUDE=../../../../../../Topic/ising-model-cache/research/critical-3d-ising-current-numerics/work
clang++ -std=c++17 -O3 -DNDEBUG wired-room.cpp -o "$WORK_DIR/wired-room"
clang++ -std=c++17 -O3 -DNDEBUG -I "$FK_INCLUDE" ordinary.cpp -o "$WORK_DIR/ordinary"
clang++ -std=c++17 -O3 -DNDEBUG -I "$FK_INCLUDE" contact-supply.cpp -o "$WORK_DIR/supply"
uv run wired-room.py graded-fit 8 --binary "$WORK_DIR/wired-room"
uv run wired-room.py graded-validate 8 --binary "$WORK_DIR/wired-room"
uv run contact-supply.py "$WORK_DIR/supply"
uv run ranked-gate.py prepare
clang++ -std=c++17 -O3 -DNDEBUG -DROOM_SUPPLY_RANKED -I raw/ranked wired-room.cpp -o "$WORK_DIR/wired-ranked"
clang++ -std=c++17 -O3 -DNDEBUG -DROOM_SUPPLY_RANKED -I raw/ranked -I "$FK_INCLUDE" ordinary.cpp -o "$WORK_DIR/ordinary-ranked"
uv run ranked-gate.py run "$WORK_DIR/wired-ranked" "$WORK_DIR/ordinary-ranked"
~~~

普通图每项的半链均值、随机种子和实际键强保存在结果 JSON 与样本包中。区间使用整个链为误差单位，不含有限预热的系统偏差。上表的 \(x,y\) 都用独立原格验证二点归一。

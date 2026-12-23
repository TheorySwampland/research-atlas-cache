# 原格多尺度调节的独立验证

四窗、窗口方差单位和 \(\beta=0.221654626\) 沿用前次原格实验。训练目标取自[12.1 的四源不等式与删簇公式](design.md)。下列 \(Q\) 是由二点量算出的四点下界，原格与修改版均用同一个原格方差归一。理论不等式适用于精确期望，数表是有限体积 Monte Carlo 估计。区间均为逐项近似 95% 区间。

## 从原四源下界选择真实格键

在每个物理层同时调整其全部格键，其余原格键保持原强度。各层本身的键强、总削弱量及所有候选见[配置](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/core-setting.csv)。固定总削弱量时，训练按 \(Q\) 选择一个真正多档的配置。统一对照把同一总量均摊给中心内部所有键。原始立方格也单独抽样。全部四点验证数据在参数确定后才用于比较。

| \(R\) 与总量 | 细到粗的最终键强 | \(Q_{\rm 分档}/Q_{\rm 统一}\)，95% 区间 | \(Q_{\rm 分档}/Q_{\rm 原}\) |
| --- | --- | ---: | ---: |
| 8，平均削弱 \(0.12\beta\) | 0.207690，0.169787 | 1.015 [0.683, 1.347] | 0.336 |
| 16，平均削弱 \(0.12\beta\) | 0.200708，0.179762，0.203036 | 0.955 [0.470, 1.439] | 0.090 |
| 16，按易感率缩放总量 | 0.216434，0.211214，0.217014 | 0.901 [0.419, 1.384] | 0.439 |
| 16，缩放总量并继承小尺度配比 | 0.218174，0.208728，0.215026 | 0.874 [0.562, 1.187] | 0.426 |

\(R=8\) 在两种总量下相同。第一轮训练中分档比统一有约 64% 的表观优势，独立验证缩小至 1.5%。\(R=16\) 的平均削弱量从固定总量的 0.026599 降到按易感率缩放的 0.006629。若小尺度两档的绝对键强原样复制到更大的中央块，哪怕新档一条键也不弱化，前两档已耗平均 0.022799，故最后一行保留小尺度的配比并随总量伸缩。其余三行各用六条新链，每模型 \(R=8\) 每链留 2048 次、\(R=16\) 留 1536 次。最后一行用四条新链。误差由独立链删一估计并对共同分母作相应处理。[全部估计](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/core-estimate.csv) · [各站磁腿](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/core-profile.csv) · [种子与前后半段诊断](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/core-audit.json.gz)

以 \(R=16\) 为例，原格四腿到达供给为 \(T_I=6.06\times10^{-6}\)，由两访平方核算出的回访因子 \(P_I=D_\pi/(4T_I)=4.27\)。按易感率缩放并重新拟合后，四腿供给为 \(1.79\times10^{-6}\)，剩下 29.5%，而回访因子降为 2.87。由 \(Q=T/(16V_I^2P)\)，最后只保住原证书的 43.9%。固定较大削弱量时，回访因子降至 1.65，但四腿供给只剩 3.5%。留出的直接四点读数也没有分辨出胜过统一调键的效果。较温和总量下，分档减统一为 −0.00405 [−0.01154, 0.00345]。

另把 \(F_i\) 全部取走，只测中央块内 \(|D|^{-1}\sum_{x,y\in D}G_H(x,y)^2\)。用不同链的二点乘积估计平方，\(R=16\) 依次得到原格 4.197、按易感率缩放的统一调键 2.981、分档调键 2.926、继承小尺度配比 2.915。[体积平均平方泡及各距离的份额](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/bubble-profile.json)

## 逐环调真实删簇模型

在 \(R=8,L=48\) 的同一自由盒中按距中心的最大坐标距离划四个环，外半径依次是 1、2、4、8，包含 8、56、448、3584 个站。将有标记的双无源分量整个删除。训练时每档保留之前的剂量，下一档使四腿中一条的平均生存率 \(A\) 依次为 .9875、.975、.9625、.95。另把所有环用同一个站剂量，或在训练中同时选择各环的非均匀剂量。由外部标记哪些环有命中，可以将四源下界分为 16 项相加，并把完全没有标记的构形单独剔除。[估计式与分环条件](design.md#把真正发生的修改单独计算)

| 训练后冻结的方案 | 验证单臂生存 \(A\) | 平方二点分母保留率 \(B\) | 普通证书 / 原证书 | 分环证书 / 原证书 | 确有标记时的分环证书 / 原证书 |
| --- | ---: | ---: | ---: | ---: | ---: |
| 统一站剂量 | 0.9490 | 0.9844 | 0.644 | 0.667 | 0.556 |
| 同时选四档，偏重最内环 | 0.9455 | 0.9471 | 0.646 | 0.740 | 0.104 |
| 由细到粗逐环反馈 | 0.9482 | 0.9672 | 0.649 | 0.712 | 0.463 |

逐环冻结的四个站剂量为 0.009428、0.001589、0.000404、0.000119。独立样本上，依次开四环所得的普通证书相对原模型由 1 变为 0.905、0.820、0.733、0.649。要在 \(A=.95\) 时胜过原证书，需要 \(B<.64\)。逐环反馈确实消去了一部分平方二点费用，远未达到这个目标。

偏重最内环、统一、逐环方案的无标记概率分别为 0.710、0.249、0.462。无标记时原模型原封不动。偏重内环的表观增益有很大一部分来自这个差别。再作一项每个尺度实际动一次的对照，在四环各均匀选一站标记，独立验证的累计单臂生存率为 0.814、0.711、0.664、0.645。到第二档时，用 \(4A-3\) 给四腿作保守下界已经只能取零，不能据此判断实际四点消失。[首次冻结的训练及验证](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/clock-summary.json) · [只看真正改动的核算](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/clock-active.json)

为控制空改动，另做整图每次恰好一枚标记的试验。统一模型在四环合并的 4096 个站中均匀选择。分档方案把选环概率固定为 0.041513、0.001367、0.010938、0.946182，再在该环均匀选站。在原训练批中配平单臂损失，所有概率、模型与比较固定后另开八条新链，并用六条独立原格链重新估计 \(F_i\) 及其误差。确认批的单臂损失为分档 3.91%、统一 3.84%，差 0.070 个百分点 [−0.007, 0.147]。知道标记落在哪一环、逐环结算下界时，分档对统一的比值为 **1.00546 [1.00222, 1.00870]**，对应两者占原证书的 0.7327 与 0.7287。不分环结算时，比值为 0.99655 [0.98937, 1.00373]。这体现了一个很小的可复现收益，适用于所列分项证书。首次比较和后来的始终改动设计有先后，新确认批在选法全部锁定后才开始采样。[新样本、六份磁腿估计与联合误差](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/clock-confirm.json)

## 直接读 12.1 的中位回访

在相同的三张 \(R=8\) 物理图上，还实际读取了[四臂中位回访下界](bubble.md#可以继续瞄准的量)。四个独立有源整数电流从同一中央站出发，每种配对的两个完整分量都在全盒中计算，再数它们在 \(D\) 中的共同站。令 \(N_{\rm med}\) 是同一份四流记录的三个计数的中位数。六组独立重复，每组 24 个均匀共同站，每站每条臂用 64 次 FK 扫描作带权抽样。整条曲线使用原先锁定的物理键强。带磁权的倒数在逐次记录中计算。先平均回访数再取倒数会得到另一项。

| 模型 | \(E_*[1/N_{\rm med}]\) | 中位回访下界，配独立 \(T\) | 在同图上相对平方二点下界的倍率，95% 区间 |
| --- | ---: | ---: | ---: |
| 原格 | 0.426 | 0.000351 [0.000169, 0.000532] | 5.51 [2.70, 8.33] |
| 中央键统一 \(0.88\beta\) | 0.511 | 0.0000954 [0.0000682, 0.000123] | 4.54 [3.63, 5.44] |
| 中央键分两档 | 0.419 | 0.0000784 [0.0000550, 0.000102] | 3.67 [2.99, 4.35] |

最后一列先消去共同原格方差，再从独立样本估 \((4D_\pi/3T)E_*[1/N_{\rm med}]\)，从而避免不同有限样本方差估计造成表观差异。三图各自保住了已有较强方法的收益。分档减统一的中位回访下界为 \(-1.70\times10^{-5}\)，区间 \([-5.05,1.65]\times10^{-5}\)。四臂证书所用倒数分子的名义权重有效样本量为 17 至 28（每模型 144 个站块），误差按独立重复估计。[四臂样本与独立归一](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/median-summary.json) · [同图倍率及其不确定度](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/comparison.json)

### 直接用四臂下界重新选择键强

另开一轮，在采样前固定五个候选。把总削弱量的 20%、35%、50%、65%、80% 分给细档，其余给粗档。每个候选先用四组新的四臂电流和四条独立的磁腿链训练，按 \(T_HE_{*,H}[1/N_{\rm med}]\) 最大者锁定。训练选择细档 80%、粗档 20%，键强分别为 0.189736、0.205695。其训练得分为 \(2.1133\times10^{-6}\)，次高的细档 35% 为 \(2.0629\times10^{-6}\)，相差约 2.4%。同总量统一模型两档都是 0.195056。两种模型在确定选法后各开八组全新四臂电流及六条新磁腿链，四臂抽样在两种模型间配对共同站。原格描述性比较沿用上一项试验的独立原始对照。

验证批使用两种对同一下界的估计。预定训练标准把单独的磁腿链所得的 \(T_H\) 乘以四臂链所得的平均倒数。直接估计则在同一份四臂样本上同时计算到达权与倒数。下表的倍数按各自抽样组联合估计，两个模型的原格归一因子相消。

| 独立验证，\(R=8\) | 细档占 80% | 统一调键 | 分档 / 统一及近似 95% 区间 |
| --- | ---: | ---: | ---: |
| 四条磁腿的供给 \(T_H\) | \(3.05\times10^{-6}\) | \(2.49\times10^{-6}\) | 1.225 [0.826, 1.624] |
| 真实回访数的平均倒数 | 0.4400 | 0.4341 | 1.014 [0.703, 1.325] |
| 四臂下界，配独立磁腿 | \(7.91\times10^{-5}\) | \(6.37\times10^{-5}\) | **1.242 [0.730, 1.754]** |
| 四臂下界，全由四臂样本估计 | \(6.04\times10^{-5}\) | \(8.34\times10^{-5}\) | **0.724 [0.382, 1.065]** |

以平方二点下界选键时训练曾给细档 35%，改以四臂下界选键时选到 80%。新样本上，倒数回访数在两组的点估计接近，两种下界估计对分档收益的符号也不一致。与此前未修改原格对照比较，配独立磁腿的下界为其 0.226 [0.085, 0.366]，直接四臂估计为其 0.183 [0.034, 0.333]。因此当前剂量的到达损失有明显读数，把剂量偏给细档的收益尚无定论。每模型留出 192 个共同站块，按倒数分子算的名义有效样本量约 38 至 43。[训练、锁定与全新验证](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/median-fit.json) · [紧凑数表](https://github.com/TheorySwampland/research-atlas-cache/blob/38bcfd5dc07b7a8e7f153d3b09f2730ff4bddd3e/problem/0013-three-dimensional-ising-limit/attempt/20261205-multiscale-return/median-fit.csv)

## 在本机复现

全部 108 条不同的核心二点链、22 条删簇试验与确认链、18 组四臂重复及参数的原始记录（`raw/multiscale-return.tar.gz`）已于 2026-12-23 清理。复用的原格对照只保存一份。随后直接以四臂下界选键的 36 组四臂重复、32 条独立磁腿链、冻结方案及全部种子原在第二个原始包（`raw/median-fit.tar.gz`）中，也已清理。以下命令从本目录运行，输出放入新的临时目录。核心二点文件存有每条链前后半段的 \(G,F_i,V,C,W\)。对被选中候选，统计区间描述冻结参数下独立验证的抽样误差，不能解释为选中配置在连续参数空间是最优的概率。

~~~sh
WORK_DIR=$(mktemp -d /tmp/ising-multiscale.XXXXXXXX)
FK_INCLUDE=../../../../../../Topic/ising-model-cache/research/critical-3d-ising-current-numerics/work
for sampler in core clock median; do
    clang++ -std=c++17 -O3 -DNDEBUG -I "$FK_INCLUDE" "$sampler.cpp" -o "$WORK_DIR/$sampler"
done
uv run check.py
uv run core-study.py "$WORK_DIR/core" "$WORK_DIR/fixed"
uv run core-study.py "$WORK_DIR/core" "$WORK_DIR/matched" --scales 16 --shared-original "$WORK_DIR/fixed" --running-reference ../critical-quartic-family/running-estimate.json
uv run clock-study.py --binary "$WORK_DIR/clock" --scratch "$WORK_DIR/clock-study" --f-pilot "$WORK_DIR"/fixed/chains/R8-pilot-original-c*.bin --output "$WORK_DIR/clock-summary.json"
uv run clock-active.py --summary "$WORK_DIR/clock-summary.json" --chains "$WORK_DIR/clock-study" --output "$WORK_DIR/clock-active.json"
uv run clock-confirm.py --binary "$WORK_DIR/clock" --scratch "$WORK_DIR/clock-confirm" --profile-dir "$WORK_DIR/fixed/chains" --summary "$WORK_DIR/clock-summary.json" --one-mark "$WORK_DIR/clock-active.json" --output "$WORK_DIR/clock-confirm.json"
uv run median-study.py "$WORK_DIR/median" "$WORK_DIR/four-arm" --core "$WORK_DIR/fixed"
uv run compare.py "$WORK_DIR/fixed" "$WORK_DIR/four-arm/median-summary.json" "$WORK_DIR/comparison.json"
uv run median-fit.py "$WORK_DIR/median" "$WORK_DIR/core" "$WORK_DIR/median-fit" --old-median "$WORK_DIR/four-arm/median-summary.json" --old-core "$WORK_DIR/fixed"
uv run bubble-profile.py "$WORK_DIR/fixed" "$WORK_DIR/matched" "$WORK_DIR/bubble-profile.json"
~~~

有理数小图校核了 15 对不同站的删簇一次及二次恒等式，逐份删域的四窗下界，以及按两个环的四种激活状态分别结算后的下界。[小图校核](check.py) · [核心二点采样](core.cpp) · [删簇采样](clock.cpp) · [四臂采样](median.cpp)

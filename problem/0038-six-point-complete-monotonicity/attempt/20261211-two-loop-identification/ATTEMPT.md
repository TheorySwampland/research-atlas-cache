# Atlas 38 六点振幅的二圈恒等式

* 端名为 atlas-38，由 Lacia 在 2026-12-11（太平洋时间）开始。
* 目标是从 Comparator 的实根式本身证明 `TwoLoop`，精确对接本机二圈原稿，再研究更高圈的振幅。
* 路线是固定两个根的比值，把三阶多对数组合与六边形参数积分沿同一条实曲线比较。正方形参数域在奇角处有一个非零通量。由此计算梯度并直接证明导数符号，再用一元延拓固定完整恒等式的常数。
* 状态为二圈已完成 [独立纸面证明](two-loop.md)、[原稿恒等式](identification.md) 及 [Wilson 圈参数积分核验](wilson.md)。正在研究四、五圈的完整函数。本轮只做数学与题面核对，不改动 Lean。
* 当前结论是 $P$ 上 $E_2>\pi^4/72$，所有非零阶独立混合导数严格交错。原稿延拓还在整个正单纯形严格完全单调。全圈仍开放。

## 依据

[来源与题面逐项核对](source.md) 包含文献版本、式号、本地文件校验和与证据等级。二圈初稿已由同端子代理独立检算，采用其简化的三重导数截角积分。后两篇也经过同端子代理检算并核对引文。协调端另有独立纸面复核，见 `research-discussion/zoo/lean/review/six-point-update.md`。已采纳其中关于两处可去商的建议。三篇尚未经人类或形式核验。

* [原题](../../problem.md) 固定正判别式、有限常数与耦合。Comparator 在 `72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b`，`TwoLoop` 的最近题面复核指纹为 `7759824bfe8d603a`。
* `Topic/planar-n4-amplitude` 在 `f0025b4e1f427ea012444cb6f6b25a3431650585`，单元为 `research/six-point-complete-monotonicity`。其中 `work/two-loop.md` 最后改动于 `affdcbf66813ae772b4474650983a6cde3fa4d64`。原稿及 `work/two-loop-log.md` 是待复核的候选推导。另参照 `research-discussion/zoo/lean/review/partial-field.md` 中 #38 的风险分析。

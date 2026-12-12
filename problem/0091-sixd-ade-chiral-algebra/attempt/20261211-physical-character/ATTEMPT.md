# ADE chiral algebra identification · atlas-91

* 目标　证明 [Atlas 91](../../problem.md) 的单主 W 代数共形同构及实际半 BPS Casimir 像的强生成。
* 路线　复用 `30f74d7`。在光滑圆帽的平直尖端保留题定超荷组合，检验真空配对能否给出低能局域算符的维数上界。另有独立的热响应路线。
* 状态　在研。Lacia，hc 端 `atlas-91`，2026-12-11 18:41 PST 启动。
* 结论　等变圆帽上的真空模给出局域单射定理，平直主极点给出所需级数。仍须核实无穿孔端的局域低能模型和源匹配，属条件进展。

## 入口

* [题面版本与查重](work/source.md)　官方 `a722fedb` 与缓存逐字节一致，未核定完整外部解答。另见[物理输入核对](work/input.md)和[中心荷的独立 Ward 论证](work/central.md)。
* [以真空模传递非退化配对](work/contour.md)　主线。用任意大圈的同一真空系数排除低能映射的核。[有限阶检验](work/scale.md)和[尺度估计](work/shell.md)明确所需的 Wilson 局域性。
* [平直尖端的等变圆帽](work/omega.md)　刚性超荷由完全平直的管延到渐近平直小圆。[纯主极点的边界局域微分](work/boundary.md)给出一条平移 Koszul 计算。[另一组一阶源](work/rotation.md)在同一平直圆帽上直接检验 R 混合。
* [一次普通热态的 R 流上界](work/moment.md)　只需归一化荷矩上界和已知正规模式的热权下界。两者均可从[局域响应](work/current.md)和正则模代数检验。
* [符号判据](work/sign.md)和[有限秩检验](work/koszul.md)　不使用统一热尾，允许未知的[额外单态](work/singlet.md)。
* [固定底空间的两步极限](work/fixed-ball.md)　几何与动力学主线。用[光滑锥背景](work/cone.md)和[双帽异常](work/cap.md)，在[匹配误差](work/matching.md)所列条件下得到[五维谱比较](work/spectrum.md)与 [AdS 全谱](work/ads.md)。

## 其它可复用结果

[单超荷分级与最低层判据](work/edge.md) · [有限窗口的模引理](work/window.md) · [热迹比值](work/ratio.md) · [热迹匹配条件](work/thermal.md) · [变半径过渡区估计](work/layer.md)

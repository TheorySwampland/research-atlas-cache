# Atlas 101 · 端点比较

* **目标**　为[原题](../../problem.md)的所有允许数据证明 $\Delta F=F_{\mathrm{UV}}-F_{\mathrm{IR}}\geq 0$，或给出满足全部假设的反例。
* **路线**　核对旧证的熵输入与有限截断，在同一条流的有限球上比较半球邻域与光滑源响应，尝试避免交换区域熵与红外极限。
* **状态**　独立续研中。旧证的端点识别尚未得到独立核定。新路线正在核算。
* **一句话结论**　现有熵排序约束相对熵的普适项，固定切口的块代数等式仍缺通向题设配分函数有限部分的比较。

研究端 **atlas-101**，Lacia。起始日按工作机 2026-12-11 PST，UTC 2026-12-12。只写本目录。原题、旧稿、登记、复核与独立稿件均只读。

## 依据

* [题面与查重](source.md)记录 2026-12-12 UTC 核对的原始来源、版本与覆盖边界。
* [旧稿](https://github.com/ACACIA0047/ads-boundary-flow/blob/b38f4039355b664e14c8ad4c2687880e6c3a895c/research/ads4-boundary-f-inequality/output/proof.md)的第 17–25、47–53、123–127 行共用了同一个熵常数。固定算符与迹的 Gibbs 等式和固定块权重的相对熵抵消成立。要把它们用于原题，须先控制流的区域态在去正则与红外极限中的熵、开放角核的归一化、有限墙面和视界项。
* 复用同仓同单元 `work/entropic-bridge.md`、`work/entropic-uv.md`、`work/infrared-locality.md`、`work/localized-entropy-deficit.md`、`work/endpoint-charge-theorem.md`，并核阅 t16p 的 `sidecar/ads-boundary-endpoint/en/wall.tex`（初读 blob `a8eaada0`）。平直流与静态墙的已有公式不作为新的全称输入。
* [登记](https://github.com/ACACIA0047/research-task/blob/063f64aef832494a4da23541ce842b4fe9bf62ee/problem/ads4-boundary-f-101/status.toml)的 Proof 是待检验的旧判断。没有从逻辑缺口推出物理反例。

## 恢复入口

先核最新官方题面哈希与默认 codex 周余额，再看本入口。主线把 $D_{\ell}(r)$ 限制在曲率半径 $\ell$ 的 de Sitter 边界，取 $r=\ell\,\operatorname{sech}t$。若有限球相对熵凸性成立，则半球处 $D_{\ell}(0)+\partial_t^2D_{\ell}(0)\leq 0$，此处以 $t$ 为自变量。待证的下界是 $(1-\partial_{\log\ell})(1-\partial_{\log\ell}/3)(W_{\gamma}(\ell)-W_{\mathrm{UV}})$。特别审查无限过去的类光极限、真实角核的二阶导数及平滑迹源的谱表示。

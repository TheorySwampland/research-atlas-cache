# Atlas 101 · 端点比较

* **目标**　为[原题](../../problem.md)的所有允许数据证明 $\Delta F=F_{\mathrm{UV}}-F_{\mathrm{IR}}\geq 0$，或给出满足全部假设的反例。
* **路线**　核对旧证的熵输入与有限截断，在同一条流的有限球上比较半球邻域与光滑源响应，尝试避免交换区域熵与红外极限。
* **状态**　独立续研中。旧证的端点识别尚未得到独立核定。有限球路线给出条件比较、体剖面恒等式和反射正谱核定理，仍须核对连续极限和物理接口。
* **一句话结论**　在同一减除下，有限球半球投影分为球自由能的二阶线性组合与非负谱余项，尚未从题设推出全部接口。

研究端 **atlas-101**，Lacia。起始日按工作机 2026-12-11 PST，UTC 2026-12-12。只写本目录。原题、旧稿、登记、复核与独立稿件均只读。

## 依据

* [题面与查重](source.md)记录 2026-12-12 UTC 核对的原始来源、版本与覆盖边界。
* [旧稿](https://github.com/ACACIA0047/ads-boundary-flow/blob/b38f4039355b664e14c8ad4c2687880e6c3a895c/research/ads4-boundary-f-inequality/output/proof.md)的第 17–25、47–53、123–127 行共用了同一个熵常数。固定算符与迹的 Gibbs 等式和固定块权重的相对熵抵消成立。要把它们用于原题，须先控制流的区域态在去正则与红外极限中的熵、开放角核的归一化、有限墙面和视界项。
* 复用同仓同单元 `work/entropic-bridge.md`、`work/entropic-uv.md`、`work/infrared-locality.md`、`work/localized-entropy-deficit.md`、`work/endpoint-charge-theorem.md`，并核阅 t16p 的 `sidecar/ads-boundary-endpoint/en/wall.tex`（初读 blob `a8eaada0`）。平直流与静态墙的已有公式不作为新的全称输入。
* [登记](https://github.com/ACACIA0047/research-task/blob/063f64aef832494a4da23541ce842b4fe9bf62ee/problem/ads4-boundary-f-101/status.toml)的 Proof 是待检验的旧判断。没有从逻辑缺口推出物理反例。

## 主线结果

令 $D=\partial_{\log\ell}$，$W=-\log|Z_\gamma(S^3_\ell)/Z_{\mathrm{UV}}(S^3_\ell)|$，$\ell$ 为边界球半径。将帽半径写成 $r=\ell\operatorname{sech}t$。以 $\Pi f=f(0^+)+f''(0^+)$ 消掉 $r$ 的一次项。待核的组合为

$
0\ \geq\ \Pi\left[\mathcal D_\ell(\ell\operatorname{sech}t)\right]
\ \geq\ (1-D)(1-D/3)W ,
$

其中 $\mathcal D_\ell$ 是同一流在 dS 边界的 null 相对熵组合。这条路线只需固定 $\ell$ 时半球附近的二阶变化，最后对光滑球的 $W$ 取红外极限。

* [几何](work/geometry.md)直接证明流态的两种体应力积分之差在任意有限墙上无径向积分余项。该式没有把墙边的应力剖面替换为不变态的常数。
* [半球响应](work/response.md)给出固定迹引理、上式的条件推导和免扰动余项求导的分布极限。所用二阶线性组合此前已见 [Scardino](https://arxiv.org/abs/2603.09799)，此处只需相对 UV 的单侧界。
* [反射正谱核](work/spectral.md)由本端子代理 spectral 给出。对旋转不变、半球反射正、标度次数小于六的标量二点分布，非负余项有直接球面证明，含常数核与导数接触。尚须识别物理角响应的联合减除。
* [墙面](work/cap-wall.md)和[偏心角](work/wall.md)由子代理 wall 核算。在同一跳面源约定下，混合导数的剩余量降为 $O(C^{-4})$。一个局域面基底的例子说明裸角导数为何不足。
* [光锥凸性](work/convex.md)由子代理 convex 完成几何化归。核心为对角缩放度小于五的判据，或固定墙处先重整、再在单片控制形变核。局域 QNEC 与 SSA 未自动提供全部条件。
* [实时变分](work/pulse.md)把半球熵导数替换为任意小正 $t$ 的下界。热试态选在 $r$，经酉脉冲修正后，误差在加权谱范数中趋零。当前缺连续场论的源功及熵弦不等式在同一切口上的实现。
* [球谐插值](work/harmonic.md)只用有限多个光滑球谐给出带任意固定阶局部接触的谱下界。二次接触只需检验 $j=0,1,2$。

## 旁线结果

* 子代理 sphere 的[球面计算](work/sphere.md)证明了正高斯双迹行列式在完整 $0<\nu<1$ 窗口的全尺度单侧界。已知[精确分类](https://arxiv.org/html/2608.02447v3#S6.SS1)给出较小窗口上的单调性及完整窗口的端点排序。全尺度单侧界允许中间回升。该文件末节也推导了带角向源导数的协变 lapse 公式。
* 子代理 sector 的[有限拓扑规范体](work/sector.md)在列明的背景与缝合条件下归约到普通有限群求和，保持球振幅之比与径向真空投影。[慢流](work/slow.md)给出体参数提升整族边界条件的首阶梯度式。两者均有额外结构条件。
* 子代理 split 的[环带比较](work/split.md)给出带误差的条件互信息下界和有限矩阵探针的传递条件。其嵌套纯态检验排除了若干从正间隔互信息直接推断区域熵的逻辑，未实现题设的空间对称性。

## 恢复入口

先核最新官方题面哈希与默认 codex 周余额，再看[实时变分](work/pulse.md)末段及[半球响应](work/response.md)的不同极限要求。优先处理有限球的光锥凸性、开放角核与源响应的同一化、极限下二阶组合的保持。没有把三项分别视为已知。

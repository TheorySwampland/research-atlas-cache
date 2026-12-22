# 题面与来源

核对时间为 2026-12-12 UTC，起始本地日期为 2026-12-11。

## 题面

* 以 [chimingchang/Theoretical Physics Research Atlas 的 #70](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/70-bfss-finite-mass-point-spectrum.md) 为准。查询时主分支为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`（2026-11-16 UTC），该路径最后变更为 `56822bf8fe13e9d92d914d7c75507fa7cf489705`。在官方树、路径历史、README 的 #70 记录和针对 BFSS、finite-mass-point-spectrum 的 issue 搜索中，未见改变命题的后续勘误。
* 官方 blob 和本仓[只读题面](../../problem.md) 的 Git 对象均为 `e2e71b5f58e4c80b57ecb7781a020a2715dadac0`，逐字节比较相同，SHA-256 为 `e51f8e85c1cf378c22cd4a0e437c963adf2f90c1d249ef717a38464b5a6a0c3b`。旧单元的来源快照为 `56822bf8`，comparator 的来源快照为 `c239c9dc470205da00724fa3d3b5600855714993`。三份文字去掉 Markdown 链接目标后 SHA-256 均为 `c7200cbeaf3434dfcd3e0e223d38e9d2ccd26058230c2c68237a5faa9acc803e`。差异限于链接本地化和指向的仓库提交。
* [Comparator](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0070-bfss-finite-mass-point-spectrum) 的两条 2026-11-26 AI 复核针对题面翻译。已读 Main 和共享 BFSS 定义。它直接以正实数命名质量平方，逐秩给定合法矩阵框架，用连通群的无穷小方程实现光滑紧支撑单态，在环境空间取图闭包。导数项、对易子平方项、费米项系数依次为 $-1/2,-1/4,-1/2$。题面标为 Drafted，声明仍有占位，复核不证明命题。此处只做数学研究。

## 精确判据

所有秩均取 $g=1$ 的无中心相对 SU$(N)$ 单态，保留两个费米宇称及所有旋转类型。记 $h_N$ 为题面算符，$P_N=\sigma_{\rm p}(h_N)\cap(0,\infty)$。正答等价于存在 $0<a<b<\infty$ 使无穷多个不同秩满足
\[
 P_N\cap [a/(2N),b/(2N)]\ne\varnothing .
\]
有收敛支即可取包围极限的窗口。反之在这些秩上选点并对质量平方取紧子列即可。否答等价于每个这样的窗口最终为空。用 $(0,b/(2N)]$ 排除的是更强结论。准模、截断能级、连续谱中的点、任意固定秩的结论均不足以推出正答。

## 本机材料

* `research-task` 的 `04c8d54a0360cb69a1a367f75580c1c4d5343076` 中，[登记与复核](https://github.com/ACACIA0047/research-task/tree/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/bfss-70) 区分了 8.1 的定性间隙和 8.2 的局部构型排除。2026-10-26 的 20% 是主观进度估计，复核明确未独立重证整条推导。
* [旧单元](https://github.com/TheorySwampland/bfss-matrix-model/tree/e183d93f5b60f477ef7af815b2f73da62a4ea64a/research/bfss-finite-mass-point-spectrum) 读 ENTRY、STATUS、input 来源及相关批次。第 84 批报告每个固定秩的定性正点谱间隙，第 100 批对一族四酉矩阵的旋转邻域给出局部 Dirichlet 估计。原作者标注了待独立复核的范围。即使接受二者，随秩的间隙下界及其它区域都还需要论证。
* 本仓该题此前最后一笔为 `f6d78d1b50b038870c717a2a617c6b940d15be7b`。已查 15 份旧入口。以 [coherent bundle](../20261028-coherent-bundle-source/ATTEMPT.md) 为例，$R\gg N^8$ 的快基态投影控制外区已有质量，不能推出原本征态有非消失外区质量。旧稿只作为线索，使用时逐项标明依赖。
* `research-task/task/research-swarm/atlas/STATUS.state.md` 的本题条目指出固定秩不覆盖严格增秩和 $2N\varepsilon$ 极限，分配给 `t14v` / `atlas-70`。启动时 `task/research-swarm/lean/screen/spectral-b.md` 尚未落盘。

* 随后已读 `research-task/task/research-swarm/lean/screen/spectral-b.md` 中本题的证据与来源（SHA-256 `82974f4189a199c5339cb4ac3669c6e0d2a3353b5418d68261ecac08fac54c6d`）。它将本题放行，特别提醒检验 $1/N$ 量级、精确点谱及跨秩一致性。

## 论文边界

以下记录的是作者主张和本次核对的适用范围，不赋予未审查的证明独立认证。没有以任何固定秩间隙为先验的跨秩下界。

* [OpenAI 第 270 组](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md#L6806-L6830) 的 [SU$(N)$ 阈值态](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/The-unique-threshold-bound-state-of-the-SU-N-BFSS-model-September-24-2026) 主张每个固定 $N$ 恰有一个相对零模。[SU$(2)$ 正能态](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68/preprints/Positive-eigenvalues-of-the-relative-SU-2-BFSS-Hamiltonian-October-5-2026) 主张该秩有无界正点谱。当前入口 TeX 与旧单元 input 的对应 blob 相同（分别为 `5916ad47`、`12c5fffb`），未由此推断所有子文件相同。两条结论均未给出本题的序列。[同仓 BFSS 基础文件](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/lean/OAI/MathematicalPhysics/BFSS/Main.lean) 不等于完成了本题的形式证明。
* [Bajaj–Lin v2](https://arxiv.org/html/2611.14512v2) 更新至 2026-12-06，研究秩二的数值谱和散射。[Sanjurjo–Zikopoulos v2，§IV](https://arxiv.org/html/2611.17325v2#S4) 提出 $N\ge5$ 时旋转表示的保护机制消失。散射空间中一个类型出现，只说明同一类型可以散射，不能排除该类型内另有束缚态。
* [Qi v1，定理 3.1、式 (4.20)–(4.21)、附录 F](https://arxiv.org/html/2611.31649v1) 处理固定有限秩的散射完备性。Mourre 下界包含紧误差，本征值局部有限性适用于递归阈值集之外，阈值包括零。完备性容许任意已有的束缚碎片。文中的常数依赖秩，未给出本题所需的阈值窗。其[后续工作](https://arxiv.org/html/2612.15944v1) 讨论二体受激解离及特定三体散射振幅。
* [Muramatsu v1，式 (3.2)、(3.6)、§5](https://arxiv.org/html/2612.00884v1) 对低能物理向量给出小半径和高相对非对易性的概率界，构造允许有能量展宽。其[响应论文，式 (3.1)](https://arxiv.org/html/2612.14822v1) 对 BPS 态激发的谱测度建立超对称关系，测度包含连续部分，结论不保证有原子。
* 交叉检索了 [INSPIRE](https://inspirehep.net/)、arXiv 的 BFSS、Matrix theory、D0-brane、positive bound state 和 point spectrum 等相关条目。[Hexagon](https://hexagonmath.org/search?q=BFSS) 的 BFSS 查询当时返回 0 条。复用了上述 spectral-b 的检索，核对 [Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b)、[AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/tree/0647711a71183c1ea492ad60860776617ce1ea88)、[Superhuman](https://github.com/google-deepmind/superhuman/tree/cec5818b73529a492d37c2cdc09e45d21dd368a0)、[Formal Conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec)、[Formal Papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) 及其 [2026 仓](https://github.com/google-deepmind/formal-papers-2026/tree/704d409a167f1834d9c4b31e8c03bba27373ed83) 的主分支版本。后两个仓的递归树 API 有截断，结合筛查记录的定点路径结果使用。未检出决定原命题的解答，这一检索范围不能证明不存在未收录成果。

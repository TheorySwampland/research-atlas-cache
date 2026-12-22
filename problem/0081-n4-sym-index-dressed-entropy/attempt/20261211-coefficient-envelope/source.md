# 版本和证据

## 题面

2026-12-12 02:41 UTC 由 GitHub 元数据、文件内容和路径历史核对 [chimingchang 官方 main](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/81-n4-sym-index-dressed-entropy.md)。HEAD 为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`，提交日期 2026-11-16 UTC。题目路径唯一一次修改为 [d38e858](https://github.com/chimingchang/theoretical-physics-research-atlas/commit/d38e858fb68056ed712263d6cab1f0763a585568)（2026-10-16）。官方 blob 为 `9a1a8cea5bc3221d1a27c8170e46b4f55ba96c7b`。与 [缓存](../../problem.md) 的 `git hash-object` 相同，解码后 `diff -u` 亦为空。缓存 SHA-256 为 `f1438644197898b9c6e4b393b32373bb961dd0de6a8e26425f896dcd082c7088`。在官方树的勘误相关路径和 GitHub issue/PR 关键词 `dressed`、`superconformal`、`problem 81` 未发现另行修订。

* [旧单元输入](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/52682116529fa2d10911e69b66db04c980c50883/research/n4-sym-index-dressed-entropy-2/input/81-n4-sym-index-dressed-entropy.md) 指向 `d38e858`，comparator 题面指向 `c239c9dc470205da00724fa3d3b5600855714993`。这两个本机副本与缓存的差异均限于第 3 行导航和末行交叉引用的绝对链接。原题没有数学版本冲突。
* [comparator](https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0081-n4-sym-index-dressed-entropy) 状态 Drafted，主命题 `dressed_index_entropy` 的证明仍为空。核对该题的 `Challenge.lean`、`Definition.lean`、`N4Index.lean`、`N4BlackHole.lean` 后，各项量词一致。使用归一化 $U(N)$ Weyl 积分是因被积函数对共同中心相位不变，字符仍减一。提取半径 $|x_i|=|p|=1/2,\ |q|=1/4$ 在合法室内。比较域用正则面投影加非负着装后取内部，熵用闭包，窗口逐项取模。2026-11-26、11-29 的三次 pass 是题意审阅，最近指纹 `86061b361fe66b45`。
* [调度记录](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/atlas/STATUS.state.md) 本题为 spectral-b，端名 `atlas-81`。启动时 [查重文件](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/lean/screen/spectral-b.md#n4-sym-81) 正在生成，02:42 UTC 已读本题段，文件当时 SHA-256 为 `65dd152c9aa5d6b331ca80096b7663f175873b6ea586ab75ba97bbfdc035428b`。该记录允许继续研究，要求本机局部定理按条件使用。

02:42 UTC 后查重文件有过文字更新。03:04 UTC 复看 #81 段，进一步明确相邻系数结论的量词，结论范围未变。更新后 SHA-256 为 `82974f4189a199c5339cb4ac3669c6e0d2a3353b5418d68261ecac08fac54c6d`。

## 本机基线

[登记](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/n4-sym-81/status.toml) 为 Partial。[复核](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/n4-sym-81/review.md) 截至 2026-10-29 23:43 做了增量评估、抽查及部分证书核对，未独立复核全链条。

* [第一单元](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/output/report.md#local-coefficient-theorem) 报告包含充分大 $(u,u,u,0)$ 的四维普通开域及其标量着装起始边界。其 [标量着装稿](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/33376a4b3bda68de4b436852ad561b9177514cca/research/n4-sym-index-dressed-entropy/work/scalar-dressed-region.md) 给出充分大 $s$ 时从 $(s^3/2,(s^3-s)/2,(s^3-s)/2,0)$ 起沿第一电荷正向的射线及邻域等式。两项作为有待独立复核的局部结论，不重复主张。
* [缓存旧尝试](../20261027-common-moment-obstruction/ATTEMPT.md) 给出同一矩分布的取模方法障碍及精确删项。估计器的下界不能当作带符号系数下界。
* [第二单元](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/52682116529fa2d10911e69b66db04c980c50883/research/n4-sym-index-dressed-entropy-2/output/report.md) 仍有非标准 Bethe 贡献、非线性法向因子及原四荷提取缺口。将完整源的局部率上界与引力值并列可见 $(5,3,3,0)$ 处为 $8.133312$ 对 $\pi\sqrt{15}/2$，$(1,544/3375,544/3375,0)$ 处为 $0.732$ 对 $8\pi\sqrt2/75$。后者的 $7/15$ 只约束被删部分。旧稿同时给出 Gaussian 范数等价、最大核的正性和电荷均衡不等式。若调用，仅按记录的证据范围使用。

## 公开结果

核对日期同上。结合 spectral-b 的上游检索，复查 [OpenAI math](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md)、[Anthropic formal-math](https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md)、Google DeepMind 的 [AlphaProof Nexus](https://github.com/google-deepmind/alphaproof-nexus-results/tree/0647711a71183c1ea492ad60860776617ce1ea88)、[superhuman](https://github.com/google-deepmind/superhuman/tree/cec5818b73529a492d37c2cdc09e45d21dd368a0)、[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec)、[formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) 和 [2026 目录](https://github.com/google-deepmind/formal-papers-2026/tree/704d409a167f1834d9c4b31e8c03bba27373ed83)，HEAD 与该记录所列一致。按题名、superconformal index、dressed black holes 和主文编号在对应入口未检出完整解答。[Anthropic 公告](https://www.anthropic.com/research/claude-black-hole-physics) 的热跃迁与二维模自举没有给出这里的保护指数。[Hexagon 检索一](https://hexagonmath.org/search?q=superconformal+index) 和 [检索二](https://hexagonmath.org/search?q=dressed+black+holes) 当时均为 0 项。

用 [INSPIRE](https://inspirehep.net/literature/2873848) 追溯主文引文并核对论文范围。以下是论文内容的范围说明，不代表已认证论文所有推导。

* [Choi 等 v2](https://arxiv.org/abs/2501.17217v2) 提出指标线主导猜想。窗口正则化来自 Atlas。[Deddo 等 v2](https://arxiv.org/abs/2502.01614v2) 给出小秩 $U(N)$ 的有限荷证据。[Cabo-Bizet v2 §3.3](https://arxiv.org/html/2512.19946v2#S3.SS3) 的额外鞍点及渐近局域化仍留下着装相识别问题。
* [Holden v2](https://arxiv.org/abs/2604.00095v2) 给出等荷小黑洞不稳定性证据。完整 Fourier 核、原始积分环上的贡献与全四荷窗口还须处理。[Kolanowski 等](https://arxiv.org/abs/2608.07660) 给出低温约束与引力鞍点选择，未控制这里的微正则全域。[Tierz](https://arxiv.org/abs/2607.03735v1) 的多引力子等荷投影及 $U(3)$ 提取和 [Kim 等](https://arxiv.org/abs/2610.20340) 的小秩上同调也不满足本题联合尺度。
* [三维推广](https://arxiv.org/abs/2611.08618v1) 对应不同理论。[De Marco 等](https://arxiv.org/abs/2612.14135v1) 的多项式 Bethe 方程及低秩分支结构没有给出全部有限秩积分的统一渐近。

* 06:15 UTC 后另核对 [Huang, 2610.18452v1](https://arxiv.org/pdf/2610.18452#page=16) 的完整指标单和变换及 Schur 指标双和，和 [Dowd、Murthy 与 Nedelin, 2612.04522v1](https://arxiv.org/abs/2612.04522v1) 的半 BPS 指标展开。前者 §2 的一般秩变换在 [分拆边界](rim.md) 中使用，后者讨论半 BPS 展开的膜解释。两者都没有给出原题的全秩缩窗估计。[Atai、Hallnäs 与 Langmann](https://research.chalmers.se/publication/525449/file/525449_Fulltext.pdf#page=13) 的超 Macdonald 正交定理用于 [双和积分](pair.md)。

检索结果只说明在上述覆盖范围内未找到精确同题解答。若新证据改变这一判断，先核对量词再更新。

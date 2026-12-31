# Source check

## Atlas

2026-12-12 02:41 UTC，通过 Git 和 GitHub API 读取 [chimingchang/theoretical-physics-research-atlas 的 main](https://github.com/chimingchang/theoretical-physics-research-atlas/tree/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5)。[第 93 题](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/93-cft-weak-charge-superadditivity.md) 最近路径提交为 `9f811886c696525c472ce3a4f9b37a9a16d9c777`，2026-10-22。该文件的 Git blob 为 `2a49c49f40782fff9b7d47f5e644ecf34c831f34`，解码内容 SHA-256 为 `c705169a947c5d4ceccc57635cb439dd5276ecf79d5b56acd1fbce4d5d910814`，与[缓存题面](../../problem.md)相同。核对完整目录树、[公布的解答](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/announced-resolutions.md)、11 月 15 和 16 日两份文献状态记录及公开 issue 和 PR 的题名与正文，未发现针对 #93 的勘误或解答。

旧单元和 comparator 的副本均为 `cd910574e3817b500030335c9acfb10c52f9072a86634be6673b825a98a1c883`（SHA-256），只在第 3 和 79 行把相对链接改为指向 CAMELLYA8000 分支 `c239c9dc470205da00724fa3d3b5600855714993` 的链接。假设、量词和不等式无差异。

## Local record

* [登记](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/charge-superadditivity-93/status.toml) 标为部分结果。[11 月 16 日评估](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/charge-superadditivity-93/review.md) 针对 `d0f7643`，只读记录，未核验各证明。
* [旧单元的归档记录](https://github.com/TheorySwampland/cft-charge-convexity/blob/31d7ca168067b994ddb8f9cbd3a9fa31449b59de/research/cft-weak-charge-superadditivity/output/status.md) 给出扇区占据、自由混合和部分投影、带谱条件的比较及四维 $\mathcal N=4$ $SU(N)$ 杨–米尔斯的 R 圆周子类。后者用到完整超共形表示与半 BPS 塔。三维 charged-flip 和四维矩阵阈值只给出候选机制，尚无固定有限 $N$ 的合格 CFT 及相应全谱最小性结论。
* [Comparator](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0093-cft-weak-charge-superadditivity/statement.md) 的 [11 月 26 日复核](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0093-cft-weak-charge-superadditivity/review.toml) 核对形式化范围。主陈述因分级局域理论、同一径向空间的范数收敛 OPE、Ward 恒等式和内部圆周接口不齐而受阻。另加负截距展开的数列引理已移除。
* 启动时 `research-task/task/research-swarm/atlas/STATUS.state.md` 的 #93 由 field 组查重，已分派给本端。`task/research-swarm/lean/review/partial-field.md` 的 #93 段 单列加权下确界卷积。启动时 `task/research-swarm/lean/screen/field.md` 尚未出现。
* 02:44 UTC 已读新增 `research-task/task/research-swarm/lean/screen/field.md` 的 #93 段，记录为放行。此处的两份 zoo 文件为本地忽略文件，首读时 `partial-field.md` 和 `field.md` 的 SHA-256 分别为 `b28494bb97a1571afa743bba1423cbec08b0ea2efd9b634c4fc1c2cbd37e73b0`、`b5439619aada5ee652d8405ff297cb6373f709a160ade37157d9563bdda104b5`。

## External result

检索截止 2026-12-12 02:44 UTC。本端用 #93 的题名、荷凸性、超加性、大荷谱等检索词核对公开资料，并复用 field 组对论文、题录和形式化的筛查。未检出精确覆盖，索引与关键词检索有遗漏的可能。

* 核对 [OpenAI 题录](https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md)、[Anthropic](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b)、Google DeepMind [formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) 与 [formal-conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec) 的版本。OpenAI 和 formal-papers 的递归树返回不完整，另用题录及 field 组的比对记录。有限模式 Fock 算符、顶点代数和二维模 bootstrap 未提供所需的高维跨扇区结论。
* [Hexagon](https://hexagonmath.org/api/v1) 的 works 接口，`charge convexity`、`large charge`、`charged operators`、`charge spectrum`、`charge superadditivity` 均为零条，`superadditivity` 唯一命中为两量子比特纠缠代价。另查 `weak gravity`、`CFTs`、`charge`、`conformal field theory`，未见本题解答。
* [Sharon–Watanabe v3](https://arxiv.org/abs/2301.08262v3) 排除强版。[Cuomo–Rastelli–Sharon v2 §3.6](https://arxiv.org/html/2406.19441v2#S3.SS6) 保留弱版。[Cohen 等 v1](https://arxiv.org/abs/2503.16603v1) 的 CFT 有可用子格，逆向机制限于 EFT。[Popov–Sharon v1](https://arxiv.org/abs/2607.28726v1) 的三维模空间 EFT 在只固定一个荷时给出非正截距，严格负时在受控展开下充分。截距为零时尚需进一步信息。版本已对照 arXiv，以上为论文结果的范围。
* INSPIRE，`refersto:recid:` 分别接 3185141、2902802、2803119、2625207、1903086，命中总数分别为 2、4、29、16、63。近期相关项有 [Yu v3](https://arxiv.org/abs/2610.40371v3) 的经典探针全息超流极小化、[Cuomo–Sharon v1](https://arxiv.org/abs/2611.13092v1) 的模空间涡旋缺陷、[Orlando–Petri v1](https://arxiv.org/abs/2612.08194v1) 的全息玻色星及 Goldstone 稳定性。其假设和研究对象均未覆盖一般原题。

# 题面与查重

Lacia，`atlas-107`。首次核对时间 2026-12-12 02:40–02:45 UTC（洛杉矶 12-11），只跟踪 #107。下列“未见”限于所查来源。

## 版本

* [官方 #107](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/107-three-dimensional-ct-sphere-free-energy-bound.md) 取自 `chimingchang/theoretical-physics-research-atlas` 的 `main`，HEAD `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`，提交时间 2026-11-16 00:24:23 UTC。通过 `git ls-remote` 及 GitHub API 的 commit、contents、按路径历史交叉核对。文件 Git blob 为 `9d4b8f41153e9985c1bd52610ee0e92fd7a79c61`，12,962 字节，SHA-256 为 `d8b87ed76ff7070bf844a5582683ec00188ab01178705058b33076f670f9990c`。该路径只查到 2026-10-26 的首个提交 `9f02d640540885f540e920559bab8e689f8b3e2d`。检查目录中的勘误路径、README 的本题记录，并按 `107` 及 `sphere-free-energy` 在该仓 issue、PR 和评论中搜索，未见另行修订。
* 本仓起始 HEAD `8bd752fb9e3d8bf1e4ae340f6e92db88c65a26c3`，本地 [problem.md](../../problem.md) 与所取官方原件字节相同。Comparator [source/entry.md](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0107-three-dimensional-ct-sphere-free-energy-bound/source/entry.md) 及旧单元 input 指向 `CAMELLYA8000` 镜像 `c239c9dc470205da00724fa3d3b5600855714993`，两者 SHA-256 均为 `ea8c5926d59e125ecd56573d6c32812dcb2677439fed576fcbdcc5cd245a201c`。逐行差异只在第 3、11、93 行的相对链接改写。命题、归一、允许理论、反例标准和评估均无差异。

## 研究目标

设 $F=-\log|Z^{\mathrm{ren}}(S^3)|$，$C_T$ 是同一完整理论按平移 Ward 恒等式归一化的总应力张量在分离点的系数。须对题面全部理论判定

$$
D=F-k_s C_T\ge 0,\qquad
k_s=\frac{4\pi^2\log 2-6\zeta(3)}3
=\frac{F_s}{C_{T,s}},
\qquad C_{T,s}=\frac3{32\pi^2}.
$$

包括 $C_T=0$。唯一真空、聚类、幂次发散的协变局域减除、球面非零有限振幅、完整酉缝合和全局扇区都保留。不得给球面加独立常数。有限零形式规范化与不变代数的互信息对扇区计数不同，任何熵表示须单独核对。无需证明饱和唯一性或任意区域不等式。

## 本机材料

* [登记](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/cft3-free-energy-107/status.toml) 为 Partial。[复核记录](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/cft3-free-energy-107/review.md) 明示只读评估，未检查证明。旧单元 [报告](https://github.com/TheorySwampland/three-dimensional-cft/blob/cf4c3355716977d5ae02b51f6b88f945d62e413c/research/three-dimensional-ct-sphere-free-energy-bound/output/report.md) 和 [交接](https://github.com/TheorySwampland/three-dimensional-cft/blob/cf4c3355716977d5ae02b51f6b88f945d62e413c/research/three-dimensional-ct-sphere-free-energy-bound/output/checkpoint.md) 从该评估版本至本机 `3c23a3c07f5af0373ed489972e6394544f32bced` 无单元差异。定域化的 Wess–Zumino、平衡尾链、ADHM、部分好 quiver 与 SQCD 等带有各自物理输入。大秩的受控范围、未完成的系数、无余项的外推及候选固定点另计。这里均不当作独立复核过的定理。
* [Comparator](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0107-three-dimensional-ct-sphere-free-energy-bound/review.toml) 2026-11-26 复核形式化范围和给定常数的自由标量恒等式。后者已撤下。将同一理论的度量响应和缝合振幅联系起来仍为 Blocked。此处只做数学研究。
* 已读 `research-task/task/research-swarm/atlas/STATUS.state.md` 的 #107（启动时 blob `04b48f10417f4aef51f4c28166fe8f859195c5eb` 的相应行），以及 `task/research-swarm/lean/review/partial-field.md` 对该题的评估。启动时 `task/research-swarm/lean/screen/field.md` 尚未出现，02:43 UTC 再查已读其 #107、来源和结论（工作区 blob `e8867762153ebafff1ac0eafb4f01308d8533fb7`）。查重判断为未见普遍解。

## 外部材料

已与分组查重使用的上游版本核对。下列五个公开仓的 HEAD 均与查重记录一致，沿用其筛查结果。[OpenAI Math](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68)、[Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b)、Google DeepMind 的 [formal-papers](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819)、[formal-conjectures](https://github.com/google-deepmind/formal-conjectures/tree/9c07ad104a66d835e6318480010d5c17f940adec)、[superhuman](https://github.com/google-deepmind/superhuman/tree/cec5818b73529a492d37c2cdc09e45d21dd368a0)。重查 Hexagon 的 [sphere free energy](https://hexagonmath.org/search?q=sphere+free+energy)、[stress tensor](https://hexagonmath.org/search?q=stress+tensor)、[conformal field theory](https://hexagonmath.org/search?q=conformal+field+theory)，分别 0、4、8 条，未见本题解答。题录查重不构成对所有证明的审计。

| 论文及状态 | 对本题的有效范围 |
| --- | --- |
| [Bueno 等 2307.05164v2](https://arxiv.org/abs/2307.05164v2)，式 (2)、(16) | 猜想及例证，题面取三维球面子命题。[2604.01436v1](https://arxiv.org/abs/2604.01436v1) 式 (48) 保留该猜想。五维任意形状的反例不适用。 |
| [2611.41674v1](https://arxiv.org/abs/2611.41674v1) §3，已核对论文的推理范围 | 假设真空满足整族二面体全息熵不等式，论文得到 $F\ge(\pi^3/3) C_T$，物理解读限于大 $N$ 主阶。一般真空不具此前提，自由标量已不满足这个更强的结论。 |
| [2610.33179v2](https://arxiv.org/abs/2610.33179v2)、[2610.37449v2](https://arxiv.org/abs/2610.37449v2) | 前者的猜想涉及热熵和高温侧双曲热容。后者式 (9) 把本题取作假设。均不推出一般球面常数。 |
| [2606.30716](https://arxiv.org/abs/2606.30716) 与 [2604.15420v1](https://arxiv.org/abs/2604.15420v1) | 度量变分的局域 Hessian、非局域模型分支的极值各有用处。都不能直接固定每一局域理论的常数项。 |

### Ising

[Chang 等 2411.15300v2](https://arxiv.org/abs/2411.15300v2) 给出数值 $C_T/C_{T,s}=0.946538675(42)$，按中心值原题所需的阈值为 $F_s\times0.946538675=0.06039584508\ldots$。[Hu、Zhu、He 2401.17362v1](https://arxiv.org/abs/2401.17362v1) 的模糊球纠缠估计 $0.0612(5)$ 高约 $0.000804$。引用误差没有严格包住全部外推和全局匹配误差。[2512.18392v1](https://arxiv.org/abs/2512.18392v1) 的高维边界流结论依赖单调性猜想。[2611.35090v1](https://arxiv.org/abs/2611.35090v1) 的热谱资料本身没有给出圆球归一化。上述均不足以严格判定 Ising 特例。没有另开数值研究。

另查 [Liivand 2610.17797v1](https://arxiv.org/html/2610.17797v1)。该文声称给出短程关联长度指数精确值。式 (3) 从下界改为代换后的表达式时没有给出等式根据，且把 $(1-\eta/2)^{-2}$ 换成 $1+\eta$ 会遗漏 $3\eta^2/4+\cdots$，下一段明确只保留线性项。有限阶省略不能用来认证所声称的精确值，也不提供长程分支上的能量维数控制。[2610.21326v1](https://arxiv.org/abs/2610.21326v1) 同样没有认证本题所需的连续谱区间。

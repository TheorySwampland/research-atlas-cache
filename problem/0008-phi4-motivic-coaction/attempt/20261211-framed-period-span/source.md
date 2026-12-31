# 题面与基线

## 版本核对

2026-12-12 UTC 用只读 Git 引用和 GitHub API 核对 [官方主分支快照](https://github.com/chimingchang/theoretical-physics-research-atlas/tree/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5)（2026-11-16 00:24:23 UTC）。[题面](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/08-phi4-motivic-coaction.md)最后改动为 [2488fbb](https://github.com/chimingchang/theoretical-physics-research-atlas/commit/2488fbb697a7dd542e85dccd35baa1ad87614cc2)，2026-10-08。官方 blob 为 `a6b01edc8c4007f8b44813342f75140e6f4dea80`，与 [cache 题面](../../problem.md) 相同，解码逐字节比较无差异。

[九月修订记录](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/a-grade-review-2026-09-29.md)明确了完整实现范畴、常数群、振幅张成和 Tate 约定。[十月复评](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/full-current-significance-review-2026-10-08.md#problem-8)保留该问题。检查官方该文件提交史、十一月两次文献审计及公开 issue 和 PR 的标题与正文，未发现另改 #8 的勘误。

[Comparator](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0008-phi4-motivic-coaction/source/entry.md) 与[旧单元输入](https://github.com/TheorySwampland/phi4-period/blob/57a549629788cb534299abb5bd03a0473756a24b/research/phi4-motivic-coaction/input/08-phi4-motivic-coaction.md) 的 SHA-256 同为 `57e164670f457405898fad01292466c7d6770c06ebc2843ee50d059a8806db5c`。二者把相对链接展开到 CAMELLYA8000 镜像的 `c239c9dc470205da00724fa3d3b5600855714993`，数学内容无差异。

## 命题

图为有限连通无质量 $(0,0)$ 图，有边，顶点度不超过四，可有平行边。要求 $N_G=2h_G$ 且每个非空真边子图 $\gamma$ 满足 $N_\gamma>2h_\gamma$，$h$ 为第一 Betti 数。取 [Brown v3](https://arxiv.org/abs/1512.06409v3) 定义 7.2、9.1、式 (9.2) 的实现范畴相对上同调、正单纯形 Betti 泛函 $\sigma_G$ 和 de Rham 类 $\omega_G=[\Omega_G/\Psi_G^2]$。定义 9.6 与猜想 2 对 $V=\sum_G\mathbb Q[M_G,\sigma_G,\omega_G]^{\mathfrak m}$ 使用 §7.3 式 (7.4) 的 $C_{0,0}$。把 Brown 右余作用翻转得到本题 $\Delta_L$。一圈双边图给出单位。无需降圈，无权以任意 de Rham 类、代数闭包或预先取轨道的空间替换 $V$。

## 证据层次

* [登记](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/phi4-coaction-8/status.toml)为部分进展。[旧稿](https://github.com/TheorySwampland/phi4-period/blob/57a549629788cb534299abb5bd03a0473756a24b/research/phi4-motivic-coaction/output/research-report.md)记录 $K_4,W_4$ 的规范值为 $6\zeta^{\mathfrak m}(3),20\zeta^{\mathfrak m}(5)$，以及二和乘积、四圈为止及两者生成的子代数稳定性。[评估](https://github.com/ACACIA0047/research-task/blob/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/phi4-coaction-8/review.md)仅对 `61b68b0` 与当时工作稿作记录，明确未复核证明。旧单元关于 zigzag、六圈、模图、低权的局部计算各有未闭合步骤。图的 Henneberg 归约缺少规范标架传递。
* [Comparator 复核](https://github.com/ACACIA0047/research-atlas-comparator/blob/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0008-phi4-motivic-coaction/review.toml)于 2026-11-26 两次确认形式化阻塞的描述。完整实现范畴内的相对对象、标架和余作用尚缺定义。未给出解答的 Lean 核验。
* 本机 `research-task/task/research-swarm/atlas/STATUS.state.md` 的 #8 记录认为全题有缺口，图论补全有文献。启动时 `task/research-swarm/lean/screen/field.md` 尚未出现。`task/research-swarm/lean/review/partial-field.md` 的 #8 段把图论归约与规范提升分开。
* 论文基线为 Brown §9.3 的 $W_2\mathcal H^{\mathfrak m}_{0,0}=\mathbb Q$ 以及一般图周期空间的稳定性。权为 Hodge 权。见 [Panzer–Schnetz](https://arxiv.org/abs/1603.04289v2) 猜想 1.3 和注 4.1 对计算性提升的限制。

## 上游查重

2026-12-12 02:44 UTC 复查时，本机 §8 场论查重稿已出现，文件 `research-task/task/research-swarm/lean/screen/field.md` 当时 SHA-256 为 `b5439619aada5ee652d8405ff297cb6373f709a160ade37157d9563bdda104b5`。其结论为放行，特别指出原始补全图判据已有 [Schnetz，定义 2.4 至命题 2.6](https://arxiv.org/abs/0801.2856v2)。本次不把补全判据列为新的进展。

* [OpenAI math](https://github.com/openai/math/tree/231fff3d84657fd4e36282e32c099d048bbe6b68) 检查目录、形式化清单及 preprints 子树（全仓递归树有截断，另查未截断的论文子树）。[Anthropic formal-math](https://github.com/anthropics/formal-math/tree/6bb031d7ecd6f25331359cd20e5d4333f389da9b) 检查源文件路径。结合场论查重记录及定向检索，未发现覆盖。
* [Google DeepMind](https://github.com/google-deepmind/formal-papers/tree/6fbdced1be1cb1154052f19f5ca64052e32dc819) 另查未截断的 PaperLib 子树和清单。[MotivicDescent](https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/NumberTheory/MultipleZeta/MotivicDescent.lean#L594-L609) 以 `megatheorem` 引入选定混合 Tate 欧拉和代数的存在，未涵盖一般图相对实现。
* [Hexagon works](https://hexagonmath.org/api/v1/works?q=motivic+coaction) 搜索 `motivic coaction`、`cosmic Galois`、`Schnetz`、`Feynman periods`、`graph hypersurface` 的总数各为零。`coaction` 单独检索命中一篇量子置换论文。检索无命中不证明尚未解决。
* [Portner，2607.25595v1](https://arxiv.org/html/2607.25595v1#S1.SS3) 式 (4) 允许多项式分子、任意分母幂和一般图。定理 1.8 把单值多重 zeta 数表为此类数值周期的线性组合。例 1.10 显示文中典范不变微分形式与物理积分形式的区别。[Tapušković，2303.17534](https://arxiv.org/abs/2303.17534) 的边细分脱离本题图类。[Borinsky–Schnetz，2105.05015v3](https://arxiv.org/abs/2105.05015v3) 处理图函数，保留从解析关系到双标架等式的缺口。
* [Brown–Doryn，1301.3056](https://arxiv.org/pdf/1301.3056#page=4) 定理 5 得到八圈模图绝对补空间上同调中的 $(13,11)$ 分量。紧接该定理的说明明确区分相对对象。使用前还需验证相对提升在单纯形最小商中的非零性，并处理跨图线性组合。

## 系数空间的约定

2026-12-12 04:04 UTC，收到 paper-8 对 [Brown v3 §7.3](https://arxiv.org/abs/1512.06409v3) 定义 7.5 与式 (7.4) 的提示后复核。本文的“完整常数群稳定”直接检验式 (7.2) 翻转后的全部矩阵系数。记 $B=\mathcal{FP}^{\rm dR}_{0,0}$ 为定义中有效图实现的矩阵系数张成，$A$ 为它在 $\mathcal O(G_{\rm dR}^{\mathcal H})$ 内生成的最小 Hopf 子代数，即图实现生成的刚性张量子范畴所给坐标环。若 $P=\mathcal{FP}^{\mathfrak m}_{0,0}$，则
\[
 (B\otimes P)\cap(A\otimes V)=B\otimes V
\]
在 $A\otimes P$ 中成立，因在域上可取线性补空间。原始余作用已落在 $B\otimes P$ 中，故以 $A$ 或全实现群检验同一个 $V$ 的闭性完全等价。所有正面结论同时给出 $B\otimes V$ 的包含。

字面有效系数与刚性化之间确有区别。由[四面体的权与标架](weight-seven.md)，$\mathbb Q(-3)$ 出现为子商，其群状系数 $(\mathbb L^{\rm dR})^3$ 在 $B$ 中。在复数上取权过滤的张量分裂（可由混合 Hodge 结构的 Deligne 分裂经比较输运），使权 $k$ 按 $t^k$ 作用。图对象有效，故 $B$ 在该一参数群上的限制只含非负次幂，逆群状系数却限制为 $t^{-6}$。因此不能假设字面 $B$ 关于 Hopf 代数的对极映射封闭。常数情形下乘法可由[直和公式](toric.md)的图分支在一点相接实现，额外尺度取紧支撑一次的单位。这个术语问题没有消除原题中的任何数学要求。

## 本次复核

2026-12-12 04:41 UTC 收到协调端对提交 `7bb1d65c`、`977977c7` 的独立纸面核对。记录为本机 `research-task/task/research-swarm/lean/review/phi4-visibility.md`，读到版本的 SHA-256 为 `a4f2a8bbad89a41aa168aae55ee95cbb044c86563334d7a7305452bcc4868b61`。按记录，两份 SymPy 证书已离线逐字节复核，八圈 K3 可见性、八圈截断不稳定、单素数条件和所需的无权删点交换获书面支持。这不是形式化核验，亦未核对一般图的全圈结论。末节提出同一张图必须满足的合并条件，补录于[权二十四障碍](obstruction.md)。

2026-12-12 05:12 UTC 读到同一核对文件的增补版，SHA-256 为 `cf718a9b9c1735c9a753bc4d3fa0bc6db6d77c5efa0110db8a53269ac6cef7cf`。第 `Finite Truncation` 节核对了 `1b3f5c48` 中关于每个 $h\ge8$ 的截断不稳定性。对 `eeb72335` 只核对判据的使用范围，未作详细审定。

2026-12-12 08:00 UTC 核对两个专项记录的当前版本。

* `research-task/task/research-swarm/lean/review/phi4-update.md`，SHA-256 为 `bdefa1e1e5ab1edd40ca8bb2a5c0a25382223658b5bc863b73d4c10261c41572`。对 `1e3d7446c79e71860adb8d74793af4e043fea199` 的独立纸面审读支持全圈低权等式，建议补明两种面过滤的比较及动机截段的方向。详见[相对比较图](face.md#比较图)和[截段](small.md#截段的方向)。三边香蕉图的整个对象与 Brown §9.3 括注有分歧，见[环面模型](toric.md)，两边对单纯形的值相同。
* `research-task/task/research-swarm/lean/review/martin-update.md`，SHA-256 为 `5ec864019e76e89930b2ee7986c08ead46bd0e6564808b5a627bbfa27e51a8d5`。原审对 `7684761b` 所指两处风险为非适当管的 Tate 归一化及移动边界的同一标架问题。增补审读支持 `98f1a561` 的[第二证明](comparison.md)足以给出所需识别。普通实值恢复和尾项结论已有本机工作，所主张的加强仅在带标架动机方向。对原解消法的一般版本及后续关于所有幂矩的论证，不能据此视为已独立复核。

以上均未作首创认定或 Lean 核验，也未证明全圈规范张成的余作用闭性。

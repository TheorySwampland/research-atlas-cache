# 题面与证据

2026-12-12 UTC。此处的核对限于题面、版本、文献范围及明确写出的推导。将本机声称、AI 复核和定理证明分列。

## 版本

* 上游 [chimingchang 主分支题面][up] 由 `git ls-remote` 核对为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`。GitHub 树与本机 `TopicRef/theoretical-physics--problem-atlas--chimingchang` 的同一提交给出题面 blob `0c210b20f2f31c0158c6274034c281d8c22675da` 和 [勘误、复核记录][review] blob `7fc685e58e276e01e4ebca6cb94257bfea483201`。题面 SHA-256 为 `17bcb4025219cad977b21a37abf0f2ce643cd8fcacd8e8596271d883a109fa2f`。
* 题面路径最近变更为 `4d6e859aab4cba3611afec312d6fb643a829ba1d`，日期 2026-10-29。[PR #2][pr] 于 2026-10-30 合并，合并提交 `54ed0b5ea7b814d1ed75e6d6a4271c2b9e517ca1`。在所核实主分支中未见后续本题勘误。
* [比较仓][rac] `72201c4d` 的 `source/entry.md` 引用镜像 `c239c9dc`，[第三单元输入][unit] 引用 `4d6e859a`。将各自的固定提交链接还原为相对链接后，两份全文均与上游相同。比较仓 `review.toml` 两项通过均审查**陈述**，`Challenge.lean` 仍以 `sorry` 结尾。已对照 `Definition.lean` 的中心作用、Gauss 律、能量和极限顺序，本次不实施 Lean。
* [当前缓存](../../problem.md) 是 2026-10-09 版。它以链路 0 的裸 $p=0$ 为参考。现版以 $s_N=N(N-1)/2\bmod N$ 为参考，令 $p=s_N+k$。这保留奇秩，在偶秩同时平移被减数和减数，正弦自变量为 $k$。现版还明写了 Haar、两种费米宇称、Clifford 维数、左右电场、Gauss 约束、无截断的形式域和每个 $L$ 上的有限差值极限。跃迁质量符号、规范群、格距和极限次序未改。现版把开放性标为不确定。

## 原题

固定 $N\geq 2$，先在每个 $L>0$ 上取偶数 $M\to\infty$、$a=L/M$，令 $D_k$ 为同一哈密顿量裸 $s_N+k$ 与 $s_N$ 谱底差的极限。其后令 $T_k=\lim_{L\to\infty}D_k/L$。需给出 $\delta_N,c_N>0$，使每个 $g>0$、$0<m<\delta_Ng$ 的上述极限有限，每个 $k\ne0$ 有 $T_k>0$，且固定 $g$ 后

$$
\lim_{m/g\downarrow0}\frac{T_k}{gm}=c_N\sin(\pi k/N).
$$

无须证明固定周长的真空唯一，也不能交换热力学极限与质量求导。相同光滑试探波上 $H(L;m,g)=gH(gL;m/g,1)$，因为格距变为 $ga$，电项与跃迁项逐项相等，扇区不变。取下确界并依次取已有极限给出 $D_k(L;m,g)=gD_k(gL;m/g,1)$ 和 $T_k(m,g)=g^2T_k(m/g,1)$。故若证得 $g=1$ 时有限的所需极限与严格正的目标斜率，由有限多个 $k$ 的右极限取最小区间即可推出共同 $\delta_N$。

## 本地覆盖

* [登记及评价][task] 在 `04c8d54a` 标注 Partial。对旧题 [旧报告][old] 的独立 AI 复核接受 $N=2$ 旧差值的连续上极限非正，并要求补正证明中若干局部表述，详见 [复核记录][review]。现版改号后这只给非负下极限，不能推出存在或严格性。端点 $m=a^{-1}$ 校准扇区，不提供小质量的连续性。
* [第二单元][second] `dfc0a454` 声称有序谱极限、有限非负右斜率及切线质量变分等式。[同题缓存前次尝试][prior] 研究电场和质量源。第三单元的 [结果][n2] 与 [交接][handoff] 在 `95bbc2ab`。在继承的连续、切线与局域流代数前提下，以 $\beta_k$ 记中心化质量响应的扇区最小值，$A=-\beta_0$，有
    $$
    \alpha_k=\frac{\beta_k-\beta_0}{g},\qquad
    0\le \alpha_k\le \frac{2A}{g}\tan\!\frac{\pi}{2N}\sin\!\frac{\pi k}{N}.
    $$
    旧稿对 $N=2$ 声称 $A/g\le\alpha_1\le2A/g$ 且 $A>0$。两次研究评估均未复核整链。对 $N>2$，既缺非零性，又缺正弦等式。即使饱和上述试探上界是充分条件，原题也未指定常数取该值。
* [早期红外计算][ir] 在所假定的红外模型内求出了全秩极小值。模型与物理谱的匹配、系数非零及极限交换均不能从这项计算推断。

## 查重

* 核对 `research-task/task/research-swarm/atlas/STATUS.state.md` 本题条目和 `task/research-swarm/lean/screen/lattice.md` 的 Adjoint QCD2 节，后者启动过程中到达，本地 SHA-256 为 `f5953aae32bfe9d7e14beb271745f74d57f2d35bf7d3376fc518a1eaf09e0b8d`。同组的 `task/research-swarm/lean/review/partial-lattice.md` 指明缩放、有限 CAR 与条件推论的适用范围。
* 复查远端 HEAD 与查重记录吻合的 [OpenAI][oai]、[Anthropic][ant]、[DeepMind PaperLib][gdm] 和 [Nexus][nexus]。未检出修订谱命题的解答。[DeepMind 的有限 Majorana 构造][jw] 可用作 CAR 的底层材料。查重记录中的 [OpenAI 质量 QCD][qcd4] 为四维基本表示模型，[Hexagon 2612.00919v1][hx] 为三维纯规范场。Hexagon 本端直接请求返回 403，该项采用查重组核实的范围，并用公开检索补查。
* [Komargodski 等][law] §6.4 给出物理猜想及至 $N=5$ 的红外计算。[Dempsey 等格点工作][ham] 与 [无限格研究][inf] 是调节器来源、强耦合或数值证据。另查 arXiv 及 INSPIRE 中 `2008.07567`、`2311.09334`、`2409.19164`、`2601.16262` 的 2026 年引文，含 [2610.25567][par] 的激发谱参数依赖。未定位到覆盖所定两次谱极限与全部首阶系数的公开证明或反例。此结论限于可查范围。

[up]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/66-adjoint-qcd2-sine-law.md
[review]: https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/records/66-adjoint-qcd2-sine-law-review-2026-10-29.md
[pr]: https://github.com/chimingchang/theoretical-physics-research-atlas/pull/2
[rac]: https://github.com/ACACIA0047/research-atlas-comparator/tree/72201c4d1bb22ac9b06ba920b9ca0e5daf6e3c9b/problem/0066-adjoint-qcd2-sine-law
[unit]: https://github.com/TheorySwampland/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/input/66-adjoint-qcd2-sine-law.md
[task]: https://github.com/ACACIA0047/research-task/tree/04c8d54a0360cb69a1a367f75580c1c4d5343076/problem/qcd2-66
[old]: https://github.com/TheorySwampland/adjoint-qcd2/blob/c8a053f53a12750a1249e44a520a13295f7ec73f/research/adjoint-qcd2-sine-law/output/counterexample.md
[second]: https://github.com/TheorySwampland/adjoint-qcd2/blob/dfc0a454b0ffb72f71e16c5ee8c69c46c926ff81/research/adjoint-qcd2-sine-law-2/STATUS.md
[prior]: ../20261030-source-electric-response/ATTEMPT.md
[n2]: https://github.com/TheorySwampland/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/output/n2-result.md
[handoff]: https://github.com/TheorySwampland/adjoint-qcd2/blob/95bbc2ab0f62e7bbd0a2071cc5280ea8706d84c2/research/adjoint-qcd2-sine-law-3/work/batch-handoff.md
[ir]: https://github.com/TheorySwampland/adjoint-qcd2/blob/c8a053f53a12750a1249e44a520a13295f7ec73f/research/adjoint-qcd2-sine-law/output/infrared-result.md
[oai]: https://github.com/openai/math/blob/231fff3d84657fd4e36282e32c099d048bbe6b68/CONTENTS.md
[ant]: https://github.com/anthropics/formal-math/blob/6bb031d7ecd6f25331359cd20e5d4333f389da9b/README.md
[gdm]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/README.md
[nexus]: https://github.com/google-deepmind/alphaproof-nexus-results/blob/0647711a71183c1ea492ad60860776617ce1ea88/README.md
[jw]: https://github.com/google-deepmind/formal-papers/blob/6fbdced1be1cb1154052f19f5ca64052e32dc819/PaperLib/LinearAlgebra/QuantumInformation/JordanWignerExt.lean
[qcd4]: https://github.com/yang-mills-group/QCD/blob/9b2971888b9d525431bdb398ae2cb3ac33bf28e5/README.md
[hx]: https://hexagonmath.org/2612.00919v1
[law]: https://arxiv.org/html/2008.07567v2#S6.SS4
[ham]: https://arxiv.org/abs/2409.19164v2
[inf]: https://arxiv.org/abs/2601.16262v1
[par]: https://arxiv.org/abs/2610.25567

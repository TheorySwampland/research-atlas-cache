# Atlas #92 · 三点 Ward 恒等式与诱导模下降

* 目标　对[最新题面](../../problem.md)的每个单 ADE 相互作用 $(2,0)$ 理论，在指定的真空局域算符物理上同调上构造保宇称、湮灭真空、逐向量 Taylor 光滑、限制为原残余作用的 $E(3|6)$ 表示。
* 路线　只取一个应力多重态插入的三点矩阵元，检验残余模中的全部关系是否在一级奇元下稳定。用 PBW 诱导模下降，最后在原代数直和上延拓。
* 状态　独立续研端 **atlas-92**，2026-12-11 晚（洛杉矶，UTC 已为 12 日）启动。[全题候选证明](proof.md)已写出，正在进行独立反向审查，并补记来源和缝合分析。
* 一句话结论　表示存在性可以只检验常数奇元和线性奇元的混合括号，无需构造两次残数的乘积。因而即使暂不接受原来使用的四点缝合，仍有一条通往原命题的路线。

## 当前进展

Atlas 上游与镜像均核到 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`，#92 题面与本机 Git blob 同为 `9c2d169059e1b130880148bb6e93362c416ecc0d`。11 月 25 日 Saberi–Williams 作者稿、OpenAI、Anthropic、Google DeepMind 与 Hexagon 目录及相关作者检索未发现同范围的外部解答。查重只限所读版本与检索范围。

Lacia 主端与只读子审阅 `minimal` 独立得到相同的核心归纳。设最低物理 $D$ 次数为 $d$ 的残余原初空间为 $F_d$，令 $L(d)=U(\mathfrak s_{<0})F_d$。在自然的残余模满射 $\pi:\operatorname{Ind}_{E_{\ge0}}^{E_{\mathrm{pol}}}F_d\to L(d)$ 上，要对线性奇元 $y$ 证明

$$
\langle l,\pi(ym)\rangle=B_y(l,\pi(m)).
$$

这里 $B_y$ 只取一次球面积分的三点数值，在 $L(d)$ 的最低层输入上为零。对常数奇元 $q$ 作字长归纳，只用 $\{q,y\}\in\mathfrak s_0$ 和相应的三点 Ward 等式。于是 $\ker\pi$ 对 $y$ 稳定。所有 $y$ 连同残余代数生成多项式例外代数。此法不要求把 $B_y$ 在不同最低层之间的矩阵元实现为最终作用，也不向完备化中插入一组中间态。

## 复用与边界

* 旧单元 [ba5abea](https://github.com/ACACIA0047/sixd-chiral-algebra/tree/ba5abeafa97e73d44df94899c013d0d6796f4dd6/research/sixd-exceptional-cohomology-symmetry) 的 `work/algebra-extension.md` 给共用负部的诱导模，`work/topology-reduction.md` 给正性和光滑性。原报告的自由实现跨理论转移未作前提。
* 独立审阅稿 [cc9f507](https://github.com/ACACIA0047/sixd-chiral-algebra/tree/cc9f50773060efcb7ea2f7845cab4495b26e9ac3/sidecar/regular-exceptional-symmetry) 的 `tex/ward.tex`、`tex/sphere.tex` 和 `tex/reconstruction.tex` 提供总流定标、一次下降积分及混合括号的关键计算。本端在三点矩阵元层次重证了所用部分。
* 复核问题见 `research-discussion/zoo/lean/review/exceptional-update.md`。有限能量不蕴含有限重数，径向反射正性本身也不蕴含中心局域态完备。两者均须明确处理。
* 本端仅处理 #92。未修改登记、其他研究单元或题面。

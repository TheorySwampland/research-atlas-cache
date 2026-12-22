# Actual Pfaffian four-shadow continuation

- **目标：** 沿实际 Pfaffian 复形路线继续压缩二阶 compound 的系数秩至少二剩余；优先目标仍为所有奇数 $q\ge11$、$N=3q+3$ 的 $H_C^{q+1}=0$。
- **路线：** 完整 common-annihilator 的实际 binary 模型、四维联合 quadratic shadow、非约化四点 factor scheme，以及同一实际 net 的零配对割线压缩。
- **状态：** 本批完成并通过独立分析核查；2026-10-28。完整二阶单射、第一壁与全参数 generic RC 尚未解决。
- **一句话结论：** 已将 $c(K)=8$ 层化为 $b=2$ 的 constant-rank-four 系数铅笔，并通过完整四点结构分类闭合这一层；同时统一排除所有所需 compounds 的共同 body annihilator 源，以及 $q\ge11$ 的零配对 Pfaffian 割线铅笔。

## Starting point

承接 [pfaffian-response-nine](../20261028-pfaffian-response-nine/ATTEMPT.md)，
固定提交
[bf50d591](https://github.com/TheorySwampland/research-atlas-cache/commit/bf50d591f52cd0561075ba9e33ed627af9542b52)。
本轮首次读取工作仓库 head 为
`0e10d31773c6b3252586fef3b2957719eb6d0769`；参考仓库仍为
`41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`。
只写本新尝试目录，保留题面和既有尝试。

上一批已经证明完整 scalar first-interior 实际单射和全部
$c(K)=9$ rank-two raw-source 排除。本批不重做这些结果。
已有 $k=1$ 单射仍为奇数 $q\ge7$、body degree 至多 $q$；
完整 cubic target primitive 和 rank-one raw-source 排除仍为
奇数 $q\ge9$。

## Proofs

- [完整 common-annihilator 与高标签排除](work/quadratic-shadow-four.md)：
  给出每个实际 body 模块的精确自由窗口，并证明所有所需
  $1\le k\le h$ compounds 在共同 body annihilator 上单射，
  保留 spectator、完整 multiplicities 和任意系数秩。
- [scalar 四维 shadow 排除](work/scalar-four-shadow.md)：
  对全部 $s\ge3$ 的 scalar 通道，任意系数二平面的联合二次 image
  至少五维。结合上一批 first-interior 单射，$c(K)=8$ 不含 scalar 成分。
- [实际 rank-three member 排除](work/response-eight-geometry.md)：
  完整计算 middle-degree quadratic-hyperplane obstruction；
  以原有 bare-channel determinant 排除其唯一残留，迫使
  $c(K)=8$ 的每个非零系数都具有二次秩四。
- [完整四点结构与 response-eight 闭合](work/four-point-orbits.md)：
  保留四点 scheme 的全部 nilpotents，分类为两个实际
  $\operatorname{SL}_2$ 轨道；其内部没有非恒定完整参数曲线，
  从而排除 constant-rank-four、fixed-target 系数铅笔。
- [零配对割线排除](work/zero-pairing-secant.md)：
  对全部奇数 $q\ge11$，闭合
  $K=\langle P(t_1)\wedge P(t_2),B\rangle$、
  $(P(t_1)\wedge P(t_2))\wedge B=0$ 的零配对分支；
  $q=11$ 边界保留真实 minor 条件与完整标记参数。

证明链及精确范围见 [RESULT.md](output/RESULT.md)，剩余任务见
[HANDOFF.md](work/HANDOFF.md)，历史输入与核查见
[source-audit.md](source-audit.md)。

本批的主结论是实际 rank-two raw source 必须满足 $c(K)\le7$。
这不自动把其联合 quadratic shadow 提升为至少五维；四维 shadow
在较小 response 层仍需处理。完整 $\eta$-incidence、incoming
images、boundaries、primitive corrections 和 higher corrected
differential 均保留，不能由这些局部排除推出完整 RC。

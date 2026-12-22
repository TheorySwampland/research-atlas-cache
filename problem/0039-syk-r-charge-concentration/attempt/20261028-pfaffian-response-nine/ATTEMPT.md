# Actual Pfaffian response-nine closure

- **目标：** 沿实际 Pfaffian 复形与首个统一缺口路线，继续解决二阶 compound 的系数秩至少二部分；优先目标仍为所有奇数 $q\ge11$、$N=3q+3$ 的 $H_C^{q+1}=0$。
- **路线：** 完整 first-interior body 通道的实际 spin-net 变形、quadratic annihilator 分类、固定 coefficient-span 的束次数，以及保留同一 net 的切向/割线铅笔 incidence。
- **状态：** 本批完成，2026-10-28；完整二阶 compound 单射、第一壁和全奇数 $q$、全 $N$ 的 generic RC 仍未解决。
- **一句话结论：** 对所有奇数 $q\ge9$，证明完整 scalar first-interior 通道实际单射并闭合 rank-two raw source 的全部 $c(K)=9$ 层；对所有奇数 $q\ge11$，进一步排除切向及非零配对割线 decomposable 成员所在的指定非可分解辅助铅笔族。

## Starting point

本批承接 [pfaffian-pencil-closure](../20261028-pfaffian-pencil-closure/ATTEMPT.md)，
其固定提交为
[2949babe](https://github.com/TheorySwampland/research-atlas-cache/commit/2949babeffe8f7d80e7b64fabb8377d6279d1a1d)，
也是本批首次读取的工作仓库 head。参考证明仍固定于
`syk-r-concentration@41e72e3ce8b1713e56ea117ba3e3da4ea839ecea`，
单元为 `research/syk-r-charge-concentration-3/work/`。
只写当前新尝试目录；原题面与既有尝试保持只读。

已完成的 $k=1$ 单射范围为奇数 $q\ge7$、body degree 至多 $q$；
完整 cubic target primitive 排除及 actual rank-one raw-source 排除为
奇数 $q\ge9$。上一批已排除全部 Grassmann auxiliary pencils，并证明
实际 rank-two source 的线性 body shadow 至少四维。这些均为输入。

## New proved statements

1. [完整 first-interior 实际单射](work/first-interior-compound.md)：
   对每个奇数 $q\ge9$，整个
   $V_{\operatorname{Sp}(E)}(2^{r-2})\otimes S_1$ 通道从实际 raw kernel
   消失，包括任意系数秩及混合 body source 在该通道的投影。证明保留
   同一实际矩阵的全部二阶 compound 系数，并统一处理 spin-net 的
   共振，未使用有限物理参数验秩。
2. [实际 quadratic annihilator 分类](work/quadratic-net-reduction.md)
   与 [joint quadratic shadow 分类](work/rank-nine-body.md)：
   正 body ideal 中联合二次 shadow 为三维的二平面，恰为同一固定
   symplectic 系数乘 first-interior 中的二平面。结合第一项，实际
   rank-two raw source 必须满足
   $\dim S_2\mathcal S\ge4$、$c(K)\le8$。
3. [切向与非零配对割线成员排除](work/decomposable-member.md)：
   对 $q\ge11$，排除 $K=\langle A_0,B\rangle$、
   $A_0\wedge B=0$ 且 $A_0$ 为 Pfaffian tangent bivector，或为
   非零 pairing 的 Pfaffian secant bivector 的全部 rank-two raw sources。
   $q=11$ 的零余维边界由实际三点 minor ideal 与完整 body annihilator
   排除，没有把零余维计数误写为正余维。

完整陈述与证明链见 [RESULT.md](output/RESULT.md)，精确剩余问题见
[HANDOFF.md](work/HANDOFF.md)，历史输入与独立核查见
[source-audit.md](source-audit.md)。

本批闭合的是实际 raw-source 的明确层与通道。$\eta$ 的完整 incoming
image、boundaries、primitive corrections、实际 coefficient-span
incidence 及 higher corrected differential 全部保留；尚未满足它们
导向第一壁核等式所需的完整假设。

# 题面与复核

## 固定版本

2026-12-12 02:41 UTC 读取 [chimingchang 主仓 #99](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/problems/99-hull-strominger-global-uniqueness.md)。主分支 HEAD 为 `a722fedb9ed234a86b93970e30ffcc32a6a0c9f5`（2026-11-16 UTC），该文件历史只见 [2026-10-22 UTC 提交](https://github.com/chimingchang/theoretical-physics-research-atlas/commit/eb4ebec9ae173e165f84626d1c5d55e6ce439015)。[主表 #99](https://github.com/chimingchang/theoretical-physics-research-atlas/blob/a722fedb9ed234a86b93970e30ffcc32a6a0c9f5/research/hep-th-open-problems-significance-2026-09-28.md#problem-99)仍列 Supported open。检查了仓库目录中的勘误文件名、该题文件的历史、说明和主表中有关本题的记录，并以 Strominger、Aeppli、99 筛查官方 issues 和 PR，未见适用于本题的勘误。

* 官方文件 blob `247ee20a00c3216fbd89ad6063e3f40d509cb9a0`，与[本机题面](../../problem.md)的 SHA-256 均为 `3ac56ddcbd45655d916d0c7433066e652b072d10c714058b574b9ca28b290fbc`。
* 逐行差分仅见页首第 3、7 行中的相对链接改为固定提交的绝对链接。Comparator 的 [source/entry.md](../../../../../research-atlas-comparator/problem/0099-hull-strominger-global-uniqueness/source/entry.md) 指向 yuriever 镜像 `c239c9dc470205da00724fa3d3b5600855714993`，旧单元 [input](../../../../../Topic/heterotic-hull-strominger/research/hull-strominger-global-uniqueness/input/README.md) 指向 `8de03b0e1cfa5d3eea3c967a032385b5aec6e49d`。数学内容无差异。
* [Comparator 复核](../../../../../research-atlas-comparator/problem/0099-hull-strominger-global-uniqueness/review.toml)（2026-11-26 两项 pass）核对了题意、量词、Chern 曲率、符号和背景算子。[形式化状态](../../../../../research-atlas-comparator/problem/0099-hull-strominger-global-uniqueness/status.toml)为 Blocked。复核对象没有包含原题证明。

## 范围

令 \(D=(X,J,\Omega,\kappa,E,s,\omega_0,h_0)\) 如原题，\(A=i\partial\bar\partial\)，\(a=\alpha'>0\)。两曲率都取未知度量的 Chern 曲率，\(R\) 无 HYM 约束。所有解都要满足

\[
d(\|\Omega\|_\omega\omega^2)=0,\quad
F_h\wedge\omega^2=0,\quad
A\omega=a(\operatorname{Tr}R_\omega^2-\operatorname{Tr}F_h^2),
\quad |s|_{\det h}=1,\quad [\omega-B_0A\omega]_A=[\omega_0]_A.
\]

最后一式只在已用反常方程后写成此形，保留固定的背景算子。由 \(AB_0=1\) 在实恰当的 \((2,2)\) 形式上成立、\(B_0\) 的像垂直于 \(\ker A\)，以及 Kähler 背景上的 Aeppli 调和理论，该条件等价于 \(H_{\omega_0}\omega=\omega_0\)。这也可直接用调和 \((2,2)\) 形式配对验证。轨道群保持 \(\Omega,\omega_0,s,h_0\)。否证要求同一 \(D\) 及 \(a_j\downarrow 0\)，每一 \(a_j\) 有至少两个不同轨道（使用局部存在）。

## 旧结果

[任务登记](../../../../../research-task/problem/hull-strominger-99/status.toml)与[旧单元总结](../../../../../Topic/heterotic-hull-strominger/research/hull-strominger-global-uniqueness/STATUS.md)（该单元末次提交 `40e91567579efe7f94cd92fe01f39ab50d7dee23`）均标未决。旧单元声明没有独立复核。以下只复用适用范围内的推导。

* [有界集唯一性](../../../../../Topic/heterotic-hull-strominger/research/hull-strominger-global-uniqueness/work/local-boundary.md)用扭率能量、零耦合刚性、HYM 相对度量的最大值原理及局部逆算子。阈值依赖统一正下界与 \(C^{2,\beta}\) 界。该依赖正是原题不提供的条件。
* [环面覆盖](../../../../../Topic/heterotic-hull-strominger/research/hull-strominger-global-uniqueness/work/torus-covering.md)把一例非平坦环面解变为固定数据反例序列。旧单元的受限族排除与失败的离散搜索没有排除一般的非平坦解。
* [K3 乘积约化](../../../../../Topic/heterotic-hull-strominger/research/hull-strominger-global-uniqueness/work/elliptic-k3.md)与[局部管形构造](../../../../../Topic/heterotic-hull-strominger/research/hull-strominger-global-uniqueness/work/curved-fixed-source-tube.md)尚缺同一几何源在紧流形上的整体匹配。

## 查重记录

启动时[总表](../../../../../research-discussion/zoo/atlas/STATUS.state.md)中本题属 algebra 组，可派发。2026-12-12 02:41 UTC 分组文件 `zoo/lean/screen/algebra.md` 尚未落盘。

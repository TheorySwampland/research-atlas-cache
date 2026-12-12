# Atlas 59 · 离散模谱的尖锐斜率

* **研究端**　Lacia，`atlas-59`，2026-12-11（洛杉矶）开始。
* **目标**　确定[原题](../../problem.md)的正整数重数最优斜率，并判断保持离散性、只放宽至正实重数时斜率是否改变。
* **路线**　将每个实重数谱送入普适热上界，将 Lewis 的整数自旋、整数重数见证还原为题面的环面谱。
* **状态**　数学对应和证书复跑已完成。上游预印本给出计算机辅助解答，当前 Lean 下界仍有两组显式前提。本端未实施 Lean。
* **结论**　采用上游计算机辅助结果时，实重数放宽不改变斜率，按每手征中心荷 $c$ 归一化有

$$
\boxed{\gamma_{\mathbb Z}=\gamma_{\mathbb R}=s
=\frac1{12}+\frac{\operatorname{arsinh}^2(1)}{3\pi^2}
=0.10956942035792\ldots}.
$$

[对应证明与候选陈述](proof.md)逐条处理原题量词、支撑、重数、热可和性及 $S,T$。同一输入还给出两类普通极限和 $G_{\mathbb R}(c)-G_{\mathbb Z}(c)=o((c-1)^{1/3})$。不使用整数自旋的区间估计，仍有 $\gamma_{\mathbb Z}\le\gamma_{\mathbb R}\le s$。

[来源与证书核对](audit.md)区分预印本定理、程序断言和 Lean 输入。核心来源为 Antony Lewis 的 [Hexagon 2612.00849v1](https://hexagonmath.org/2612.00849v1) 定理 A.3、推论 C.2 和[补充定理 S21.5](https://github.com/cmbant/airy-edge-companion/blob/1512aebcedd81d6e2c02aa3f0d0bf015a6ada8db/modular_bootstrap/paper/integrality_lattice.tex#L172-L226)。S21.5 的首项和 Airy 项都用到定理 L.1 的区间估计。本端在固定提交 `1512aeb` 上重跑五个相关验证程序，均正常退出，另核对了切口余量、20 段覆盖与两组共十二个字段。可用 [check.py](check.py) 核对[复跑摘要](replay.tsv)。

精确斜率及其上下界归于上游，本端交付的是对 Atlas 定义的推论与证据审查。未独立重证整篇预印本，未消去核内前提。结论限于亏格一谱，不涉及完整 CFT 的存在或两类有限荷最优值相等。

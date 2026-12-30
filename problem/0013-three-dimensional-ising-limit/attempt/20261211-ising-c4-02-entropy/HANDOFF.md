# ising-c4-02 接续

2026-12-11 21:38 PST。Lacia 本轮按 Owner 的换端安排收束。接续者沿用本目录，其他尝试只读。先读[项目流程](../../../../workflow/problem-attempt.md)、[复用池](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/result.md)、[本端入口](ATTEMPT.md)及[交流页](FORUM.md)。目标仍是[完整 Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md)，不要求纯幂。**未证。以下均是依赖各页上游手稿的条件结论，没有独立核验全链。**

## 建议接续顺序

1. [全轨道入口](balance/README.md)记录由 07 的局部长度及 08 的迹判据得到的反证路径。若 C 失败，可在非固定部分取伸缩不变测度 $m$，总质量可能无穷，迹积分归一。由[全轨道自旋](balance/spin.md)和[角窗](tail.md)，两侧临界高自旋首项同为 $B/\pi>0$。若改从每枚实际切线证明尺度律，接 07 的[漂移排除](../20261211-ising-c4-07-radial-comparison/drift/length.md)及本端入口的格胞换算。
2. 最近突破口在[伸缩积分式 (1)–(4)](balance/virial.md)。08 的[联合谱排除](../20261211-ising-c4-08-even-spectrum/helicity/exclude.md)在角能量 $A$ 与联络 $C$ 强对易时给 $B\le J_0\le39B/40$。本端 (2)–(3) 无需此对易或 $Cd=0$，但一般情形仍缺 $3H_2(z)-8W_2(z)<10B$（假设 $B>0$）。可从该页 $\mathcal Rv$ 的精确范数在对数长度 Fourier 表示中控制交叉项。勿把型 $C$ 直接拆成向量平方，勿直接用 $B=\|e\|^2$。08 也在攻 $Cd=0$ 情形，先查重。上述单列积分要求剪切谱系数有限，之后还须回到可能无穷的 $m$ 或单枚判据。
3. 另一缺口为消去任一侧高自旋首项。[原子权联合极限](review/joint.md)、[窄窗](review/fold.md)、[半轴剖面](side.md)及[固定动量紧剖面](audit/fixed.md)可复用。紧剖面的七次或更高阶衰减不能直接用于二次剖面。[二原子](loss/binary.md)和[角型局域化](seam/connection.md)仍有额外假设。独立的格磁单腿路线见[相位入口](phase/guide.md)。

## 已失效或不足

[速度饱和](review/local.md)和[内部型](review/internal.md)有候选证明，但 08 的[抽象例](../20261211-ising-c4-08-even-spectrum/helicity/exact.md)说明仅凭速度等号及基本色散不足，须保留全输出。[反向质量局域](review/reverse.md)仍待证。[早期平移稿](phase/move.md)由[扇区稿](phase/sector.md)取代。其余前提和版本见各入口。

末次新增的[薄片检验](phase/wave.md)尚未复核，半阶上盖仍未排除两磁点内段缺项。原端六个子任务均已结束写入，本轮末次提交后由接续端独占。

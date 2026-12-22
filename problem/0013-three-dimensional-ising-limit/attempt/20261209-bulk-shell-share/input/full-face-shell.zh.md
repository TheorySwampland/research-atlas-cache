# 用整张接合面估计外壳的两点函数

对三维临界最近邻 Ising，记 $G(z)=\langle\sigma_0\sigma_z\rangle$，$Q_R=[-R,R]^3\cap\mathbb Z^3$，$B_R=\sum_{z\in Q_R}G(z)^2$。若一列无界半径上的外壳平方和 $B_{2R}-B_R$ 至少为 $cB_R$，其中 $c>0$ 固定，已有反泡下界便给出非高斯磁化场子列。t123 先前在整个体相加入快衰减尾。固定尾与近邻的强度比，尾长与观察半径同阶时，调后临界模型的内盒平方和一致有界，原模型的 $B_R$ 随半径增长而发散。这次保留内盒的全部临界近邻键，在相邻的外盒中计算原自旋能把多少关联送进外壳。[体相调节](t123.md) · [反泡下界](https://github.com/TheorySwampland/ising-model-cache/blob/main/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)

## 为什么要保留面上的其他磁簇

两枚宽度与 $R$ 同阶的立方盒沿整面相接。先各自按自由边界独立抽取 FK 磁簇。在这种表示里，两枚自旋的关联等于相应格点在同一个簇里的概率。设两枚自旋分别在两盒深处。如果只准它们各自所在的簇在一条面对面的原键上直接接通，成功率至多为这样一对相邻面站的期望数。

按短程 Ising 的物理标度，体内自旋和自由表面自旋的标度维数分别约为 $0.518$ 和 $1.275$。一枚深处自旋连到指定面站的概率按 $R^{-(0.518+1.275)}$ 缩小。面上有 $O(R^2)$ 个可接合的位置，两侧各需一次这样的连接。于是直接接触的贡献按幂计数至多为 $R^{2-2(0.518+1.275)}\approx R^{-1.59}$，而物理预期的体相两点约为 $R^{-1.04}$。切开整面产生了两张自由表面，它们各自的磁响应都比体内弱。这是筛选近似方法的物理依据。[体到表面的两点标度](https://arxiv.org/html/2407.15914v2) · [普通自由表面的数值指数](https://doi.org/10.1103/PhysRevB.83.134425) · [体内自旋的数值维数](https://doi.org/10.1007/JHEP08(2016)036)

旧簇稿提供了可复用的计算。将两边各自连通的格点缩成一个顶点，记录每对簇之间有几条原近邻键。若有 $n$ 条，簇自旋间的无量纲耦合就是 $n\beta_c$，其中 $\beta_c$ 是原模型的临界逆温。这张图保留了经其他簇接通两端的全部路径。先用两盒独立自由磁簇，再在图上按此耦合求关联，给出接合盒的下界。理由是恢复接缝后，盒内边的分布在 FK 随机序下增大，给定盒内边时的端点接通率也随盒内连通增长。旧稿还给出了把接触次数足够多的簇对先合并的相对误差界，沿倍径尺度可求和。[整面接合的比较](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/face-registration.md) · [多条路径与强接触合并](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/heavy-network.md)

旧稿在宽度 $128$ 的盒子里，逐层保留评分前 $75\%$ 的簇间接触。在最后一层，大簇之间直接接通的站对只占实际大簇新增站对的 $31.8\%$。容许任意多个小簇及至多两个其他大簇居间，这一比例升至 $66.9\%$。这个分母把盒内各个位置都算在内。要检验外壳，须读出两端各自的位置。[原测量的路径和分母](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/probe/heavy-path-result.md)

## 两个远窗给原模型多少关联

取 $R$ 为 $16$ 的倍数。左盒为 $Q_{R/2}$，右盒向第一坐标方向平移 $R+1$ 个格距。左窗取 $U=Q_{R/16}$，右窗取 $V=(5R/4)e_1+Q_{R/16}$，其中 $e_1$ 是第一坐标单位向量。两窗各有与 $R^3$ 同阶的格点。任取 $a\in U,b\in V$，位移 $b-a$ 都落在 $Q_{2R}\setminus Q_R$。

用上面的接合方法，记 $T_R$ 为从 $U$ 均匀取一站后，与它同簇的 $V$ 中站数的期望。若 $C$ 遍历接合后的磁簇，则

$$
T_R=\frac{1}{|U|}\,\mathbb E\sum_C |C\cap U|\,|C\cap V|,
\qquad
\frac{B_{2R}-B_R}{B_R}\ \ge\ \frac{T_R^2}{|V|B_R}.
$$

对每个 $a$，期望接通站数至多为 $\sum_{b\in V}G(b-a)$。由 Cauchy–Schwarz，其平方至多为 $|V|(B_{2R}-B_R)$，再对 $a$ 平均即得比较。因此，若沿一列无界的 $R$ 能从接合图自身证明 $T_R\ge c R^{3/2}\sqrt{B_R}$，就得到所需的外壳份额。[自由盒远窗](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/distant-leaf-return.md) · [远窗与外壳的已有比较](https://github.com/TheorySwampland/research-atlas-cache/blob/main/problem/0013-three-dimensional-ising-limit/attempt/20261206-retained-cluster-growth/work/overlap-window.md)

## 与原两点下界的比较

在本轮选取的同一列半径上，直接用完整临界盒，从 $U$ 中一站接到的 $V$ 中站数的均值已有下界 $cR^{3/2}\sqrt{B_R/\log R}$。独立取两盒再接合，证明得到 $T_R\ge c\sqrt R/[\sqrt{B_R}(\log R)^2]$。两者都能从下方估计原外壳份额 $(B_{2R}-B_R)/B_R$。旧证明给 $c/\log R$，独立接合的一般估计给 $c/[R^2 B_R^2(\log R)^4]$。后者连远窗站数的 $R^{3/2}$ 幂次都尚未收回。[同尺度的旧界 (F8) 与接合下界 (F12)](https://github.com/TheorySwampland/research-atlas-cache/blob/a4691c4/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/face-window.md)

两种模型在给定盒内磁簇后，面上原键的接通规则完全相同。真实整盒中，那些能借接缝形成回路的盒内构形有更大的统计权重。先独立取簇就丢掉了这项反馈。新估计的幂次已经由两端簇直接接触给出，局部中继取得的严格增益还不能在各尺度相乘。Lacia 建议暂缓迭代独立接合，以完整盒已经达到的 $c/\log R$ 为下一次比较的起点。[两种盒内分布之差 (F17)–(F18)](https://github.com/TheorySwampland/research-atlas-cache/blob/a4691c4/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/face-bias.md) · [第二次接合 (F29)](https://github.com/TheorySwampland/research-atlas-cache/blob/a4691c4/problem/0013-three-dimensional-ising-limit/attempt/20261209-bulk-shell-share/face-step.md)

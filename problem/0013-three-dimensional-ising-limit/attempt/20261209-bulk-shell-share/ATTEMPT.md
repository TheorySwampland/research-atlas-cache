# 调节体相作用后的最外壳

* **目标**　在三维最近邻零场 Ising 精确临界无限自由态中，记 $Q_r=[-r,r]^3\cap\mathbb Z^3$，$B_r=\sum_{x\in Q_r}\langle\sigma_0\sigma_x\rangle^2$。寻找无界半径列使 $(B_{2R}-B_R)/B_{2R}$ 有固定正下界。仓内反泡图估计可把这个下界送入同一磁窗的四阶累积量。[原反泡图下界 (2) 及其壳推论](../../../../../Topic/ising-model-cache/research/critical-3d-ising-yang-mills-transfer/work/bubble-four-point-bound.md)
* **路线**　在整个自由盒内加入由一枚质量 $m$ 生成的铁磁远键，沿固定形状的温度射线选取磁化率阈值。每次都测同一批原自旋 $0,x$，包括粗粒化时消去的 $x$。
* **状态**　已验证 Sol 的弱尾判别，并在体相真阈值及高温侧去掉了加尾响应的强度限制。正在核算有符号回传与第二步。
* **一句话结论**　尾长与 $R$ 同阶时，若原场全高斯，任意强度的真临界补偿都只给 $S_F=o(B_R)$，要在调后模型取得固定壳份额就必须损失几乎全部原内泡。[首层模型和两盒下界](bulk.md) · [调后泡图与温差 (5)–(14)](shell.md)

这里 $S$ 表示 $Q_{2R}\setminus Q_R$ 上的平方和，$I$ 表示 $Q_R$ 上的平方和，内盒包括值为一的自相关。若 $S/I\ge c>0$，则所求份额至少为 $c/(1+c)$。此前沿单轴消元时需要偿还原格距的换算项，此处两个模型的格点标签完全相同。历史内泡在弱化后可以占据接近全部的平方质量，故须单独核算 $I$ 的变化。[快衰减作用的研究顺序](../../../../../research-discussion/zoo/ising/fast-decaying-interaction.zh.md) · [前次补偿 (13)–(17)](../20261208-fast-decaying-interaction/compensation.md) · [多尺度历史泡 (1)–(3)](../20261205-local-interaction-tuning/multiscale-return/bubble.md)

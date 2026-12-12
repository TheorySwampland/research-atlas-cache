# 弱局部性推出跨切线强局部性

**候选结论。** 用[移去一个孔 (1)–(6)](hole.md)、[两时刻远投影 (1)](../stationary/exterior.md)、[位置恢复 (1)](tail.md)、[远记录矩阵 (1)](../../harnack/rotation/exterior.md)及[平方尾 (2)](../../harnack/rotation/count.md)。在实际切线 $X_j\to X$ 上，取中心化、递增、二次有界的真面读数 $G_j$，假设
$$
 \begin{gathered}
  \lim_{t\downarrow0}\limsup_j \|(1-P_{j,t})G_j\|_2=0,\qquad
   \sup_j\int\operatorname{dist}(y,U)^2 |D G_j|^2d\mu_j<\infty ,
                                                             \tag{1}\\
  G_j\rightharpoonup G,\qquad G\in L^2(\xi_{S_0}).
 \end{gathered}
$$
每个 $G_j$ 在其物理型域内，$U$ 是固定有界圆盘，$S_0$ 固定闭方片。弱收敛意义同单孔稿。则
$$
          \boxed{\qquad G_j\longrightarrow G\quad\text{二次强收敛}.\qquad}
                                                                    \tag{2}
$$
这里不要求变化切线上的整个二次位置能量球已有统一紧性。关键是弱极限已知局部，且输入逐个递增。

## 外部与平方尾

固定 $t>0$，由位置恢复，$P_{j,t}G_j$ 的二次位置能量有共同上盖。故由平方尾 (2) 它们平方一致可积。按 (1) 先择 $t$ 充分小，再用二次差控制大值尾，得到 $G_j$ 平方一致可积。记 $O_R=Q_R^c$ 为面上半宽 $R$ 方片外部，$\Pi$ 带区域下标表示条件投影。再有
$$
         \lim_{R\to\infty}\limsup_j\|\Pi_{O_R}G_j\|_2=0 .           \tag{3}
$$
确实对 $u=(1,P_{j,t}G_j)$ 取远记录矩阵的非对角项，给固定 $t$ 时投影的一次范数一致趋零。用平方尾和条件收缩先截断再去截断得到二次版本，最后用 (1)。

## 在有限片上取回范数

将 $S_0$ 固定加宽为 $S$。由单孔稿 (6)，对每个固定大 $R$，
$\|G_j-\Pi_{S\cup O_R}G_j\|_2\to0$。两时刻远投影 (1) 给
$$
  \limsup_j\|G_j-\Pi_S G_j\|_2^2
        \le 2\limsup_j\langle G_j,(1-P_{j,t})G_j\rangle
        \quad(t>0),
$$
这里先在固定 $t$ 下用 (3) 送 $R\to\infty$。由 (1) 右边可任意小。

对 $Z_j=\Pi_S G_j$，固定 $t>0$ 时，
$$
     \langle Z_j,P_{j,t}Z_j\rangle\longrightarrow
                                    \langle G,P_tG\rangle .         \tag{4}
$$
理由是在两张相隔 $t$ 的面上，固定有界片 $S$ 与其副本的联合密度在独立边际下强收敛。取 $L$ 大于片的直径、各点到原点的距离及 $t$。以 $(0,0,-L)$ 为心，半宽 $L+t/3$ 和 $L+2t/3$ 的两枚立方把两端放在内开域和外开域中。直接使用[整张核 (1)](../../box/kernel.md)与[片迹核 (3)](../../fk/projection.md)，后者的条件化在各端自己所在的平面上作即可。固定 $t$ 的密度上盖允许很大。对变化切线，先各由原格逼近再对角选取。用有限个积函数在独立边际下逼近极限核，因 $Z_j$ 二次有界而 $Z_j\otimes Z_j$ 在该积律下二次有界，误差可统一压小。$Z_j$ 弱趋 $G$，故得到 (4)。

先在 (4) 用 $G_j$ 代 $Z_j$，再以 (1) 令 $t\downarrow0$，即得 $\|G_j\|_2\to\|G\|_2$。弱收敛加范数收敛给 (2)。全程没有在同一条切线上把变化的向量当作固定测试。

# 在任意混合记录下逐格比较预测范数

固定临界三维立方最近邻 Ising 零场自由态的一枚切线。用[临界密度网格](grid.md)的 $D,a,h,A_j,E_a,c_h$，轴距一二点为一。采用 t16x [任意有序壁的相对首项 (1)][order]、t16v [白报告 (2)–(5) 及观测梯度估计][noise]、[片迹 (1)–(2)][trace]、[远端磁荷 (2)–(3)][charge]及其候选输入。这里证明
$$
 \boxed{\quad
       E|E[F\mid \xi_{E_a}]|^2 \longrightarrow E|E[F\mid Y]|^2,
           \qquad Y=\sqrt t\,\xi|_D+W . \quad}                     \tag{1}
$$
$F$ 只需是离面有固定正距的有界连续体磁柱，取 $|F|\le1$。推广到任意二次目标见[网格稿](grid.md)。关键在于逐次替换后其余全部记录仍只生成逐站实场。

## 格上的归一化

沿实现 $X$ 的原格列，单位长度 $R$ 格，$g_R^2=G(0,R e_1)$，$X_i=\sigma_i/g_R$。离面目标记 $F_R$，其格站支撑距真面至少 $dR$，$d>0$，$|F_R|\le1$。以下先固定 $a,h$，送 $R\to\infty$，格上网格中心取最近站 $i_j$，$Q_h$ 的边取同一定规则。允许先对足够大的有限自由盒使用条件计算再作自由耗尽。统一的全格清洁盒估计在无限自由态上使用。

记 $U$ 为一枚 $A_j$ 的原格片，$Z$ 为其自旋表，$\pi_0$ 为零场边际。读数
$$
          L(Z)=g_R\lim_{|o|\to\infty}
                       \frac{E[\sigma_o\mid Z]}{G(i_j,o)},\qquad
          c_{h,R}=E_0 L(Z)^2
$$
不依赖中心，且
$$
        |L|\le C e,\qquad c_{h,R}\asymp e^2,\qquad
        c_{h,R}\to c_h,\qquad e=g_R/g_{\lfloor h R\rfloor}.         \tag{2}
$$
上盖为[远荷稿 (2)][charge]。收敛由同一式先用物理距离很大的固定正体概率窗除以二点，格预测在固定 $h$ 上由[片迹 (2)][trace]强收敛，再将远窗送远。下盖先在极限对片内概率磁窗应用[追加稿 (1)](../traceprobe/addition.md)，再用 $e\to1/g(h)$。下文只要求 $R$ 对固定 $a,h$ 充分大，特别是 $e\asymp_t a$。

## 精确片的一步增益

条件于其它小格的已知表 $\mathcal E$，每格允许读整枚精确小片，或在该格中心半宽 $\delta a$ 的小方片上逐站读高斯信号，$0<\delta<1/16$。后者的具体强度稍后指定。给出这些记录等价于原格的共同实场和部分固定自旋，中心半宽 $aR/4$ 内清洁。记 $C_i=\operatorname{Cov}(F_R,X_i\mid\mathcal E)$，$m=E[F_R\mid\mathcal E]$。按[白报告 (4)][noise]，$|C_i|\le C_d$ 对面站一致。

对壁外目标 $F_R$ 有逐表的估计，写 $M=E[F_R\mid\mathcal E,Z]$，
$$
   M-m=L(Z)C_{i_j}+O_d(e(h/a)^\gamma),\qquad
   E[(M-m)^2\mid\mathcal E]
          =c_{h,R}\big(C_{i_j}^2+O_d((h/a)^\gamma)\big).           \tag{3}
$$
$\gamma>0$ 可随处缩小。具体地，在 $aR/4$ 壁内对每张表 $z$ 取
$$
                 H_z={\bf1}_{Z=z}/\pi_0(z).
$$
两个有序壁的条件期望差满足
$$
     |\Delta H_z-L(z)\Delta X_{i_j}|
                    \le C e(h/a)^\gamma\Delta X_{i_j}             \tag{4}
$$
由[有序投影 (1)][order]。现在给定目标支撑自旋的任意图样和极大全正图样。其对上述壁的条件律在共同背景下有序，故耦合后仍满足 (4)。两端中心自旋的平均差除 $g_R$ 至多 $C_d$，这是[白报告 (4) 证明中的极端边界振幅][noise]。所以 $E[H_z-L(z)X_{i_j}\mid\mathcal E,\text{目标支撑}]$ 随目标图样的振幅至多 $C_d e(h/a)^\gamma$。与 $F_R$ 取条件协方差，主项就是 $L(z)C_{i_j}$。另外 $E[H_z\mid\mathcal E]=1+O((h/a)^\gamma)$，由清洁盒壁的[相对混合][mix]及 Markov 性。除以该数得到 (3) 第一式，按同一密度估计及 (2) 即得第二式。$F_R$ 可以有任意符号，无需它递增。

对邻近站 $i$ 要先在清洁内盒磨光。令 $s=\lfloor\delta aR\rfloor$，先取 $\delta$ 充分小。用给出 $i$ 周围半宽 $s$ 的完整壁时 $\sigma_i$ 的条件均值 $P_i$，该预测振幅由正边界臂给出 $\|P_i\|_\infty\le C g_s$。给定外壁的均值差以及原格磁荷都不因替换改变，后者为一，因为所有足够远的点均在小壁外。将[有序投影 (1)][order]用于 $P_i$，内端半宽 $3s$，$E_0|P_i|\le Cg_s$ 抵消该式的 $1/g_{3s}$。对有序壁故有 $|\Delta\sigma_i-\Delta\sigma_{i_j}|\le C\delta^\gamma\Delta\sigma_{i_j}$。除以 $g_R$ 再按 (4) 的目标图样耦合得到下式。其余 $\delta<1/16$ 用 $|C_i|\le C_d$ 放大常数即可。
$$
             |C_i-C_{i_j}|\le C_d\delta^\gamma
              \qquad (|i-i_j|_\infty\le\delta a R).                \tag{5}
$$
常数不随 $\delta$ 变化。对任意清洁半宽 $uR$ 的盒，同样有相对间距为 $\ell/u$ 时 $C_d(\ell/u)^\gamma$ 的上盖。

## 白报告的一步增益

在小格中间取 $B_j$ 为半宽 $\delta a$ 的格片。让各站 $i\in B_j$ 独立报告 $\sqrt{b_i}X_i+N_i$，其中 $N_i$ 为独立标准正态，$b_i=c_{h,R}/|B_j|$。其余小格保持不变。令精度从零到 $b_i$ 同步按参数 $s\in[0,1]$ 增加。记 $C_i(s)$ 为当前条件协方差，时刻零即上一节的 $C_i$。则对 $i\in B_j$，
$$
   E[|C_i(s)-C_i|^2\mid\mathcal E]^{1/2}
                  \le C_{d,t,\delta} a^{1-\beta}.                 \tag{6}
$$
确实按[白报告 (4) 后的 Itô 公式][noise]，鞅部分的条件二次变差至多
$$
   C_d\sum_{k\in B_j} b_k
        (g_{1\vee|i-k|}/g_R)^2\le C_{d,t,\delta} a^{2-2\beta}.
$$
这里对 $\kappa(F_R,X_i,X_k)$ 用 (4) 的第三累积量上盖。漂移由 $|C_k(s)|\le C_d$ 和共同实场下的零场二点上盖支付，同样至多 $C_{d,t,\delta}a^{2-2\beta}$。面内求和只用 $2\beta<2$。因此新增预测的条件平方增益为
$$
     \sum_{i\in B_j} b_i\int_0^1 E[C_i(s)^2\mid\mathcal E]\,ds
         = c_{h,R}\left(C_{i_j}^2+O_d(\delta^\gamma)
                                   +O_{d,t,\delta}(a^{1-\beta})\right).
                                                                    \tag{7}
$$
这是后验均值鞅等距和 (5)–(6)。逐格以 (7) 替换 (3)，每一次都在该对实验共用的不变部分条件化。令 $\mathcal B$ 表完成后的全部中心高斯记录，$\mathcal H$ 表原精确表的并，平方预测的两份期望之差的绝对值至多
$$
        C_{d,t}\big((h/a)^\gamma+\delta^\gamma\big)
                                + C_{d,t,\delta} a^{1-\beta}.      \tag{8}
$$
这里不需要两种报告的未条件化边际接近。

## 从中心小块摊到整个面

剩下只有逐站高斯报告。在每格 $j$ 中比较当前分配和总量同为 $c_{h,R}$ 的全格均摊。令 $b(s)$ 为两种分配间的线性插值，$\mathcal Y_s$ 为该精度的报告，$C_i^s=\operatorname{Cov}(F_R,X_i\mid\mathcal Y_s)$。有
$$
        \frac{d}{ds} E|E[F_R\mid\mathcal Y_s]|^2
                      =\sum_i b_i'(s) E[(C_i^s)^2].                \tag{9}
$$
每一坐标的偏导数仍是 (7) 的鞅增益，随后用链式法则。负号只在确定权 $b_i'$ 中，两个端点用连续性。原格有限个读站，因而也可以用高斯密度微分。

每份精度至多 $C_{t,\delta}/R^2$。在任一格中心半宽 $u=\sqrt a$ 的盒内同时撤去白报告，按 (6) 的同一计算，距中心至多 $2a$ 的各 $C_i^s$ 在二次范数的代价至多 $C_{d,t,\delta} u^{1-\beta}$，这里初始记录为盒外报告。清洁后由 (5) 的最后一句，各站与中心的差至多 $C_d(a/u)^\gamma$。因此 $E[(C_i^s)^2]$ 在每个小格上的振幅至多
$$
                 C_{d,t,\delta}u^{1-\beta}+C_d(a/u)^\gamma .
$$
而 $\sum_{i\in j} b_i'=0$，$\sum_i|b_i'|\le 2 c_{h,R}/a^2$。故 (9) 积分后付 $o_{a\downarrow0}(1)$，$\delta$ 固定。将均摊改为每站 $t/R^2$ 再按 (9) 付 $C_d(|c_{h,R}/a^2-t|+o_{R\to\infty}(1))$，后项只是小格取整。

先取 $R\to\infty$，左边用固定有限片的[精确预测][trace]，右边用[白报告 (3)][noise]。再取 $a\downarrow0$，$h/a\to0$，(8) 只剩 $O_{d,t}(\delta^\gamma)$。最后送 $\delta\downarrow0$ 即得 (1)。这一路径只在有序壁步和报告鞅步使用微观结构，不要求连续场的点值有密度。

[order]: ../../20261211-ising-kac-fold/extremal/order.md
[noise]: ../../20261211-tangent-uniqueness/fk/trace.md
[trace]: ../../20261211-tangent-uniqueness/fk/subplane.md
[mix]: ../../20261211-tangent-uniqueness/fk/mixing.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md

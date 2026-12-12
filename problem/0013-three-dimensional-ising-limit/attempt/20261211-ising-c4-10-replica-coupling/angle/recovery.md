# 逐位置停止与两层终端波动的局部恢复

取[终端稿](terminal.md)的两条场、配平记录与标记律 $Q$。本页保留相同的候选输入。用 $Q_X,Q_Y$ 表未归一子概率 $rQ,(1-r)Q$。定义
$$
 P_t(z)=\int_0^t p_s(z)^2ds,\quad
 Q_t'(z)=\int_0^t q_s(z)^2ds,\quad
 C_t(z)=\int_0^t p_s(z)q_s(z)\,ds .
$$
$P_t$ 是观测第一层的累计精度，不指记录密度。$p_s=(1-r_s)/\sqrt{r_s^2+(1-r_s)^2}$，$q_s=r_s/\sqrt{r_s^2+(1-r_s)^2}$。有限表直接用原过程。连续极限可在位置与记录的联合空间用[标记鞅 (3)](terminal.md)的右连续版本，有限时段的联合标记律与真实记录乘体积互相绝对连续，来自[下尾和空间连续模](../limit/space.md)。因此可对 $Q$ 几乎处处的轨道使用 $r_s\to r$，各个时间积分与原来的 $ds\,dP\,dz$ 版本相容。

## 随机测试的含义

$\overline X(k)$ 表终端中心化 $X(k)-E_\infty X(k)$，先对连续确定测试定义。由核的非负性，
$$
 E_\infty\overline X(k)^2\le\int k^2\,da_\infty ,
$$
故在终端记录与位置上的 $L^2(a_\infty dP)$ 中作连续延拓。对矩形简单函数 $\mathbf1_E(\omega)f(z)$ 的定义为 $\mathbf1_E\overline X(f)$，$E$ 由终端记录决定。第二层用 $b_\infty$。这样只定义随机测试下的条件波动，无需定义原粗糙场乘随机系数的未中心化值。

任意可预测 $k_s(z)$ 支撑在有限时间段 $[0,T]$，并且一致有界。记
$$
 U(z)=\int_0^T k_s(z)p_s(z)\,ds,\qquad
 V(z)=\int_0^T k_s(z)q_s(z)\,ds .
$$
则
$$
 \boxed{\quad E\big[\overline X(U)-\overline Y(V)\big]^2
                   \le E\int_0^T\!\|k_s\|_2^2\,ds .\quad}          \tag{1}
$$
在有限表，记录所定的 $\int_0^T\langle k_s,dZ_s\rangle$ 等于 $X(U)-Y(V)+\int_0^T\langle k_s,dW_s\rangle$。给定记录后取条件方差，最后用给定信号时的布朗等距。这也给出只条件到 $T$ 的版本。

下面补出极限论证。对 $k$ 取有界可预测阶梯形式、空间连续，在有限表用相同的参考路径函数和格胞空间投影。条件到 $T$ 的方差可用 $T$ 的协方差核和 $U,V$ 求出。[固定时间张量 (8)–(9)](../limit/transport.md)给核密度在 $L^2$ 中依概率收敛，$p,q$ 有界且在时空 $L^2$ 中依概率收敛，故方差在参考律下依概率收敛。乘真记录密度，用 Fatou 保留上盖。条件到终端只使均方更小，$U,V$ 均已在 $T$ 时确定。这步先用记录事件乘连续测试的有限和，再在 $E m_T(dz)$ 的联合测度下作 $L^2$ 逼近，对 $E m_\infty(dz)$ 同时有效。一般有界可预测 $k$ 用同一界下的阶梯逼近。因为 $Q$ 只读到 $s$ 时的密度为 $m_s/A$，可在 $ds\,(dP\,dz+dQ)$ 下同时逼近，右侧及两层终端波动均收敛。证得 (1)。

## 在第一层精度上停止

取 $R>0$，定义
$$
 \tau_R(z)=\inf\{s:P_s(z)\ge R\},\quad
 A_{R,T}=P_{T\wedge\tau_R}/R,\qquad
 B_{R,T}=C_{T\wedge\tau_R}/R .
$$
停时取逐位置的停时。令 $f$ 为有界确定实测试。在 (1) 取 $k_s=f p_s\mathbf1_{s\le\tau_R}/R$，有
$$
 \boxed{\quad
 \|\overline X(f A_{R,T})-\overline Y(f B_{R,T})\|_2
                                   \le R^{-1/2}\|f\|_2 .\quad}      \tag{2}
$$
$A_{R,T},B_{R,T}$ 同时随 $T$ 非减。它们对两种标记的积分存在精确等式
$$
                E_{Q_Y} B_{R,T}=E_{Q_X} A_{R,T}.                    \tag{3}
$$
这是把时间积分中的终端 $r,1-r$ 条件回当时，使用 $r_s p_s^2=(1-r_s)p_s q_s$。允许两侧再乘任一有界非负确定位置权。对 $T\to\infty$ 作单调收敛，写 $A_R=\min(P_\infty/R,1)$，$B_R=C_{\tau_R}/R$。$B_R$ 在 $Q_Y$ 下几乎处处有限，因为 $Q_Y$ 几乎处处 $r<1$，故 $p_s$ 趋于严格正值。

虽未证明 $B_R\in L^2(Q_Y)$，(2) 对 $T=\infty$ 仍成立。对 $f\ge0$，$E\overline Y(f B_{R,T})^2$ 是相应条件协方差核的二次型，非减且由 (2) 与 $A_{R,T}\le1$ 一致有界。两个时刻之间差的平方均值至多为该二次型的增量，由核非负即得。故 $\overline Y(f B_{R,T})$ 在 $L^2$ 中收敛，以该极限定义 $\overline Y(f B_R)$。有号 $f$ 作两部分。由支配收敛，随 $R\to\infty$，
$$
      \overline Y(f B_R)\longrightarrow
                  \overline X(f\mathbf1_{P_\infty=\infty})
                               \qquad\text{在 }L^2\text{ 中}.         \tag{4}
$$
右侧因而只用终端记录和 $f$ 支撑邻域的第二层场就可测。为核对局部性，可对每个 $T$ 将 $f B_{R,T}$ 用位置支撑在同一邻域内的连续测试乘记录事件来逼近，再用 $L^2$ 闭性。完全相同的结论在两层交换后成立。若 $P_\infty=\infty$ 在 $Q_X$ 下几乎处处且 $Q'_\infty=\infty$ 在 $Q_Y$ 下几乎处处，则给出终端记录后，两层在任一开集的局部资料相同，均以紧内窗生成。这是给出完整记录后的陈述，撤去记录不能直接得到[双向局部算子](../../20261211-ising-kac-fold/modular/local.md)。

## 极化时的集中量

由逐路径极限及 Cesàro 平均，在 $Q_Y$ 下几乎处处
$$
             B_R \longrightarrow \frac r{1-r} .
$$
(3) 给出缺失的一次质量的精确值
$$
 \boxed{\quad
 \lim_{R\to\infty} E_{Q_Y} B_R-E_{Q_Y}\frac r{1-r}
                   =Q_X(r=1,\ P_\infty=\infty).\quad}              \tag{5}
$$
确实，$r<1$ 时 $P_\infty=\infty$，左侧两项分别为 $Q_X(P_\infty=\infty)$ 与 $Q_X(r<1)$。因此一侧在极端标签上积累无穷的本层精度，当且仅当另一侧的这些乘子在一次均值中不能一致可积。

同样的集中现象可对[有序端点 (2)](terminal.md)逐样本读取。记其两层正差为 $H,K$，则
$$
 E_{\rm cpl}|H(f A_R)-K(f B_R)|
                 \le \frac{\sqrt A}{h\sqrt R}\|f\|_2 .              \tag{6}
$$
先取有限 $T$。给定记录后，(2) 中波动的两端之差即左侧被积式的带号部分。用两端条件密度、三角不等式，再撤去条件化，其绝对值均值至多是 $h^{-1}E[|F|\,|\overline X(f A_{R,T})-\overline Y(f B_{R,T})|]$。Cauchy 给所述上界。(3) 和[条件均值 (5)](terminal.md)保证 $T\to\infty$ 时左端有一次均值极限。若 $J(\infty)=0$，则 $B_R\to0$ 于 $K$ 几乎处处，但 $B_R K$ 在固定连续测试上的一次均值极限恰为 $\mathbf1_{P_\infty=\infty}H$，可与零不同。不能将逐点极限无条件地带入 (4) 或 (6)。

## 尚需的输入

对 $Q_X$ 下的极端标签 $r=1$，$p_s\to0$。它可能平方可积，也可能如 (5) 产生另一侧乘子的集中。现在既未排除平方可积，也没有证明另一侧的一致可积性。单有 (4) 的二次范数界只涉及条件协方差核，它不控制 $E_{Q_Y}B_R^2$。

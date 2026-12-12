# 只控制远端能量时的远表投影

采用 c4-07 的[递增类与贴壁 (2)、(5)][strict]、[正速率极限 (1)][speed]、[内外时钟比较 (1)–(2)][clock]及其上游，另用[实场赔率 (3)][odds]、[滑动幂 (2)][upper]、[外表投影 (2)][patch]。目标是给[两时刻稿 (1)、(6)](exterior.md)所需的远端小量。以下估计不使用每条切线的尺度律。

## 结论

$G$ 在真面二次空间的递增类闭包内，$E G=0$，$\|G\|_2\le M$，$G\in\operatorname{Dom}\sqrt A$。设对某个 $R_0\ge1$ 有
$$
                  \int_{|y|>R_0}|y|^2 |DG|^2\,d\mu\le M^2 .
$$
这里按[贴壁稿][strict]用 $\mu=\pi(d\xi)M_\xi(dy)$ 表标记测度。下文不需要 $|y|\le R_0$ 的能量有一致上盖。令 $O_L$ 为半宽 $L$ 的原点方片外部。则对固定 $R_0$ 有 $\eta>0$，使
$$
 \boxed{\qquad
        \|P_T G\|_2\le C_{R_0} M T^{-\eta},\qquad
        \|\Pi_{O_L}G\|_2\le C_{R_0} M L^{-\eta}
                    \qquad(T,L\ge1) .
         \qquad}                                                   \tag{1}
$$
常数对实际切线统一。若 $\int\operatorname{dist}(y,S)^2 |DG|^2 d\mu$ 有一致上盖，$S$ 为固定有界集，则在包含 $S$ 的充分大固定圆外满足所需条件。

## 大时间的物理传递

先取 $0\le V$ 为递增类闭包内有界函数，具有 $G$ 的二次和外部能量上盖，允许非零均值。置 $F(t)=\langle V,P_tV\rangle$。对 $1\le s\ll t$ 且 $s>R_0$，由[贴壁稿 (2)、(5)][strict]，
$$
 \begin{aligned}
  -F'(t)&=\int D V\,D P_t V\,d\mu\\
         &\le C(s/t)^p s^{-1} F(t)
                         +M s^{-1}\sqrt{-F'(2t)},\qquad p>1 .     \tag{2}
 \end{aligned}
$$
具体地，内片上 $|D P_tV|\le C(s/t)^p(P_tV)D h_s$，$h_s$ 是该稿的尺度 $s$ 正磁体窗预测。用 $D V,D P_t V,D h_s\ge0$，可补一项 $V D P_tV$，从而
$$
             \int(P_t V)D V\,D h_s\,d\mu
              \le E[V(P_t V)A h_s]\le C s^{-1} F(t).
$$
外片直接用 Cauchy。取 $s=t^{3/4}$，用谱上盖 $-F'(2t)\le C M^2/t$，得
$$
         -F'(t)\le C M^2
              \left(t^{-1-(p-1)/4}+t^{-5/4}\right)
                          \qquad(t\ge C_{R_0}).
$$
积分到无穷，真实半群零能量只有常数，于是
$$
               \|P_T(V-EV)\|_2^2
                    \le C_{R_0} M^2 T^{-\min(p-1,1)/4}.             \tag{3}
$$
对一般 $G$，将正部截在有限高度，负部用 $-G(-\xi)$ 的正部截断。翻号与物理传递对易且保持局部能量，截断按链式法则不增任一位置区域的能量。两份均在递增类闭包内且具有所需上盖。分别用 (3) 再在二次空间撤去截断，得 (1) 首式。该论证对 $G$ 内部的能量没有统一性要求。

## 冻结内片与只读远表

取 $R>2R_0$，$L>8R$，$0<\delta<1$。取连续位置速度 $c$，在 $|y|\le R$ 为 $\delta$，在 $|y|\ge2R$ 为一，其余在 $[\delta,1]$ 内。令 $Q_T=e^{-T A^c}$ 为[正速率稿][speed]的真实面热演化。对只读 $O_L$ 的递增读数 $J$，只需它可用仅读相应外表的递增格函数二次强逼近或为这种读数的二次极限。则
$$
             \boxed{\quad
             \|(Q_T-P_T)J\|_2^2
                              \le C(R/L)^\alpha\|J\|_2^2 .
                         \quad}                                    \tag{4}
$$
此界对 $T,\delta$ 一致。关键是[时钟比较 (1)][clock]的同一耦合也给**二次输入**的估计，不必假定各切线上的上确界一致。

先在原格，从真实平稳记录启动两份演化，在半宽 $3R$ 的方片外用同一更新，长度按物理单位书写。另取该方片内全正及全负、外部从这两种条件平衡出发的演化，内片始终固定。按[时钟稿首节][clock]可将初态和每次更新同时夹住，外部两极端各自在其条件平衡下平稳。对外表递增有界 $J$，设极端两个终值为 $a\ge b$。两份中间演化的读数差的平方至多
$$
                        (a-b)^2\le2(a|a|-b|b|).
$$
条件 Jensen 后取期望，右侧只需计算两份条件平衡的 $J|J|$ 之差。由[实场赔率][odds]和[滑动幂][upper]，其在 $O_L$ 上对真实外表边际的密度均与一相差至多 $C(R/L)^\alpha$。于是得 (4) 的格上版本。可先将更新限于有限集，固定内片的条件律在有限更新下也不变。再按[时钟稿][clock]的单调闭型极限穷尽。内片的两个极端条件在每份固定原格上只涉及有限个站。

固定 $\delta,T,R,L$，按[正速率极限][speed]和同速极限传给真面。特别 $J=\Pi_{O_L}G$ 满足所述外表逼近条件。先用有界递增格读数强逼近 $G$ 的一份有界递增近似，再条件到格上 $O_L$。格条件投影保序，按[外表投影][patch]及压缩传给真实 $\Pi_{O_L}$，最后在二次空间取闭包。

## 两次时间比较

由 $Q_T$ 的自伴性及 (4)，
$$
 \begin{aligned}
  |\langle G,J\rangle|
   &\le\left(\|(1-Q_T)G\|_2+\|P_TG\|_2
                 +C(R/L)^{\alpha/2}M\right)\|J\|_2 ,\\
  \|(1-Q_T)G\|_2^2
   &\le T\int c(y)|DG|^2\,d\mu
          \le T\left(\delta\|\sqrt A G\|_2^2+M^2/R^2\right).
 \end{aligned}
$$
在这两行合并后对每一份固定 $G$ 送 $\delta\downarrow0$，不用证明速度取零时的型核是什么。取 $J=\Pi_{O_L}G$ 并消去其范数，得
$$
         \|\Pi_{O_L}G\|_2
           \le M\sqrt T/R+\|P_T G\|_2+C(R/L)^{\alpha/2}M .
$$
令 $R=L^{1/2}$、$T=R^{3/2}$ 并用 (3)，缩小幂即得 (1) 第二式。有限小的 $L$ 可增大 $C_{R_0}$。

与[两时刻稿](exterior.md)合并可知，对一列变化切线，若远端位置二次能量如上有界，短物理时间的二次误差一致趋零，且可用固定内片与任意远表联合逼近，则该列强预紧。此结论仍需核查每个具体序列的短时间和联合逼近条件。

[strict]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/strict.md
[speed]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/speed.md
[clock]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/clock.md
[odds]: ../../box/posterior.md
[upper]: ../../rigidity/upper.md
[patch]: ../../fk/subplane.md

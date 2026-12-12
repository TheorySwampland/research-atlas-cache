# 无源点磁化每翻倍一次，任一外方向也要增长

Lacia，ising-max-09。候选。用[单站加角 (1)–(4)](lift.md)、01 [混合一次式 (1)][mixed]（a233316e）及 t13s [偶融合 (1)][even]（176765b9）。以下在题定三维临界最近邻单位耦合零场无限自由原格使用，包含[单站加角 (3)](lift.md)里明确的切线正则性前提。相较[各站计时 (1)](clock.md)，这里没有例外站，也不用总磁荷的上界。

## 一点的任意两时刻

设 $Q_R(o)$ 内没有虚源，$u_0\le u_1$ 为非负有限角表，$F(u_1)<1$。$y$ 是同样支在盒外的任一非零非负有限表，也可取远磁标。用格单位，记
$$
    q_i(u)=-D_i\log M(u),\qquad
    p_i(u)=\Gamma_{iy}(u),\qquad p_i(0)=G_{iy}.
$$
取远标时 $p_i=D_iJ$，$p_i(0)=1$。存在模型常数 $A>1,\ a,\epsilon>0$，对所有满足
$$
      A g_R\le b\le a,\qquad q_o(u_0)=b,\quad q_o(u_1)=2b
$$
的输入，有
$$
 \boxed{\qquad p_o(u_1)\ge (1+\epsilon)p_o(u_0) .\qquad}           \tag{1}
$$
两份表只需逐坐标有序。因而存在 $\xi>0$ 使对 $A g_R\le q_o(u_0)\le q_o(u_1)\le a$，
$$
 \boxed{\quad
   \frac{p_o(u_1)}{p_o(u_0)}
       \ge c\left(\frac{q_o(u_1)}{q_o(u_0)}\right)^\xi,\qquad
   \frac{p_o(u_1)}{G_{oy}}
       \ge c\left(\frac{q_o(u_1)}{g_R}\right)^\xi .
 \quad}                                                             \tag{2}
$$
第二式只需终点条件。沿线段插值，在相继翻倍的时刻用 (1)，余下用单调性即可，$\xi$ 可取 $\log_2(1+\epsilon)$。若终点超过 $a$，把 (2) 的终点磁化截在 $a$ 仍成立。

## 小盒上截断二点的必需增量

取二幂 $L\le R/6$ 满足 $2b\le d g_L$ 且 $g_L\asymp b$，$d$ 见[单站加角](lift.md)。$A$ 足够大，$a$ 足够小，按滑动幂与固定倍比较即可选到，并可使 $L$ 大于后文所需的任意预定常数。取充分小的固定 $\rho>0$，$l=\lfloor\rho L\rfloor$，$f$ 为 $Q_l(o)$ 上的均匀概率表。在两端及连结它们的线段上，
$$
 \begin{aligned}
    q_f&=(1+O(\rho^\eta))q_o,\qquad
    \Gamma_{if}\le C g_l^2\quad (i\in Q_l(o)),\\
    \Gamma_{ff}&=G_{ff}+q_f^2+O(\rho^\gamma g_L^2).
 \end{aligned}                                                      \tag{3}
$$
首行用[局部 (1)](local.md)、$\Gamma\le G+q q^\top$ 和 $2\beta<3$。次行是未截断的二点作偶投影。由[启动 (1)](../rank/start.md)与 05 [复鞅差][mart]，在 $Q_L(o)$ 内壁读取的 $A_{Q_L}(u)$ 上确界有界。$\sigma(f)^2$ 非负且翻号不变。依[偶融合 (1)][even]，它给定该内壁的条件期望与 $G_{ff}$ 之差，逐图样至多
$$
        C G_{ff}\rho^\gamma (g_L/g_l)^2\le C'\rho^\gamma g_L^2 .
$$
取外侧壁时可缩小分隔半径固定倍。对 $A_{Q_L}$ 积分并用 $E A_{Q_L}=1$ 即得 (3)。故可先减小 $\rho$，使
$$
            \Gamma_{ff}(u_1)-\Gamma_{ff}(u_0)\ge b^2.            \tag{4}
$$

## 控制对称平均的误差

沿线段用点号记方向导数。各时刻 $p_i\asymp p_o$ 于 $Q_l(o)$，由[加角 (1)](lift.md)可使比值始终在 $[1/2,2]$。01 [混合一次式 (1)][mixed]给
$$
     \dot\Gamma_{ff}\le C_{\epsilon_1}\sum_i f_i\Gamma_{if}
                    \frac{\dot p_i}{p_i}+\epsilon_1 q_f\dot q_f
                                                                    \tag{5}
$$
对每个固定 $0<\epsilon_1\le1/2$ 成立。对原格用有限耗尽；固定格输入有正的首根余量，式中二幂档数只需用一个固定常数。积分并先选 $\epsilon_1$ 充分小，末项至多贡献 $b^2/2$。由 (3)、(4) 得
$$
     \sum_i f_i\log\frac{p_i(u_1)}{p_i(u_0)}
                  \ge c b^2/g_l^2\ge c'\rho^{2\beta}.             \tag{6}
$$
各比值都至少一。因此用 $\log x\le x-1$ 和 $p_i(u_0)\ge p_o(u_0)/2$，有
$$
         p_f(u_1)-p_f(u_0)\ge c''\rho^{2\beta}p_o(u_0).
$$
现用[加角 (3)](lift.md)分别把两个端点的 $p_f$ 换回 $p_o$。若 $p_o(u_1)>2p_o(u_0)$ 则结论已得，否则代价至多 $(C\rho^2+o_{L\to\infty;\rho}(1))p_o(u_0)$。因 $\beta<1$，固定充分小的 $\rho$ 再取 $L$ 充分大，代价小于增量的一半，得 (1)。先选 $\rho$ 后才定最小 $L$，最后由此定 $a$。上述估计不依赖 $y$，故以单站除以到原点二点后送远也成立。

## 格胞极限

在同一条实际磁切线上，取非负有界紧支体窗 $u_0\le u_1$，$F(u_1)<1$，与点 $o$ 距离大于 $R$。$y$ 为同样远离 $o$ 的非负有界紧支体窗或远磁标，$g(R)$ 是该场的距离 $R$ 二点根。则 (1)、(2) 适用，$A$ 可固定增大，**不需要上截顶 $a$**。具体地，先固定所有连续输入，以对应的格胞积分表作逼近。按[加角稿 (4) 中的单站替换](lift.md)及[远标传递][charge]，在无源点的磁化与上述方向读数在相应单位下收敛。也可先用光滑平均及[加角 (1)](lift.md)再缩回到点，剂量线段先取有限网并用单调性。每行未换单位的格磁化趋零。若连续两端恰为二倍关系，在 (4) 的证明可把两端关系放宽到 $q_o(u_1)/q_o(u_0)\in[1.9,2.1]$，仍有固定余量。用略小的无源半径及略大的 $A$ 即可传递。没有对随格距变化的连续试验要求逼近速率一致。

(1) 控制的是同一场上一枚探针随角表增长的读数。它与 $D_oJ\le1+J q_o$ 仍有空隙，特别 $\xi$ 未达到一。未由 (2) 推出外壁相位上盖或全格距唯一性。

[mixed]: ../../20261211-c4-01-dilation-order/rank/mixed.md
[even]: ../../20261211-tangent-uniqueness/fk/fusion.md
[mart]: ../../20261211-ising-c4-05/zero/martingale.md
[charge]: ../../20261211-tangent-uniqueness/transport/charge.md

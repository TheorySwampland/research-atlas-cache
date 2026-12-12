# 分离团的三次门槛

ising-01 · Lacia。候选。沿用[分离团稿](packet.md)的全部假设、记号和上游输入。以逐步缩小的误差作中间放大，去掉 (1) 与 (10) 的对数。这里用到 05 端[清环 (1)–(2)](../../20261211-ising-c4-05/zero/barrier.md#结论)的定量版本。

## 结论

记 $d$ 为按最近距铺开的原质量最大单球值，$d_p$ 为以 $p_i=J_Z(a A_i)$ 作同样铺开后的值，准确地取[分离团稿开头](packet.md#结论)的 $d(m),d(p)$。若
$$
            \boxed{\qquad d_p^2 d\le c\kappa,\qquad}               \tag{1}
$$
则[该稿 (2)](packet.md#结论)成立。仍假定 $F_W(f)\le1,\ F_Z(A_i)\le1-\kappa$、两场二点一致可比、首根前磁荷序及同窗三次一致严格差。$c>0$ 只依赖这些共同常数及 $\Theta$ 的选取。特别在[总质量谱端](../rank/mass.md#量词与结论)的范围，令 $r(\kappa)\to0$ 为满足
$$
       \kappa J_Z(a u)\le r(\kappa)|u|
                   \quad(F_Z(u)\le1-\kappa,\ F_W(u)\le1)
$$
的一致上盖，则只需 $d\le c'\kappa/r(\kappa)^{2/3}$。对给定试验也可只用各团自身的实际读数检验 (1)。

## 一次低比例的放大

用[分离团稿 (7)](packet.md#量化放大次数)的首次接触，$B$ 现取一个充分大的固定数。设 $P_i=p_i+\rho m_i/\kappa$，$0<\rho\le1$，$\Delta=C_1 B d(P)$。在接触表的全部子表上，除 $q_E\le\Theta w_E$ 及 $q_E\le B P(E)$ 外，假设
$$
                w_E\ge t(q_E-R P(E)),\qquad R\ge1 .
                                                                    \tag{2}
$$
下列常数只依赖共同数据。若 $0<\epsilon\le\epsilon_0$，$\tau=\epsilon t\ge1/\Theta$，且
$$
                   \tau\Delta\le\exp(-C\epsilon^{-C}),             \tag{3}
$$
则在全部子表上 (2) 可更新为
$$
        t'=\tfrac12\Gamma\,(\epsilon t)^3,\qquad
                   R'=(1+C_2\epsilon) R,\qquad \Gamma=1/\gamma .
                                                                    \tag{4}
$$
相对误差所需的 (3) 并不要求用于最后一次大幅放大。

取任一子表，仍写 $I$，$Q=q_I$。自顶向下保留组，底盒 $D$ 一旦满足
$$
                         q_D\le (1+4\epsilon)R P(D)
$$
即提前停下。物理叶也满足此式。故最终叶总磁荷期望 $P_q\le(1+4\epsilon)RP(I)$。某枚**没有停下**的底盒若出现供给不足 $w_{D^-}<\tau t_D$，其中 $t_D=q_{D^-}$，则 (2) 施于内核给
$$
        t_D\le\frac{R P(D)}{1-\epsilon}
                    \le \frac{q_D}{(1-\epsilon)(1+4\epsilon)}
                    \le (1-\epsilon)q_D .
$$
所以丢掉其整个内核至多把原先的单腿损失 $q_D-t_D$ 放大为 $\epsilon^{-1}$ 倍。准确地说，$W$ 代理窗由 $v_B$ 减到 $v'_B$，在上述底盒及供给充足的底盒上，逐点所减的密度至多为 $\epsilon^{-1}$ 倍的 $v_B-v_B^-$。展开三次损失时，其余两腿用 $v_B$，故[薄条稿 (1) 的证明](trimming.md#分开两种损失)给出上盖
$$
             C\epsilon^{-1}\delta S+
                  C_{m,\delta}\epsilon^{-1}\Delta^2 Q .
$$
提前停下且供给不足的底盒另外用固定一腿上盖，总费用至多 $C_m\Delta^2 P_q$。以上三项均已除掉 $\tau^3$。这是把提前停止门槛中固定且很大的倍数改为 $1+4\epsilon$ 的步骤。

## 常数的依赖

说明为何 (3) 足以把[分离团稿 (5)](packet.md#两侧的组估计)中 $\xi+C\theta$ 的费用换成 $C_3\epsilon$，同时把提前停止的额外费用上盖到 $\epsilon Q$。

* [单盒上盖 (6)](packet.md#两侧的组估计)用于 $\omega=c\delta$。完整环半径为固定倍 $\delta r_D$，每片的 $g$ 损失至多 $C\delta^{-\beta}$，所需片数至多 $C\delta^{-3}$，可按整个盒的体积覆盖。故常数及小量门槛的倒数至多为 $C\delta^{-C}$。物理叶上的 $\omega$ 固定。格距可逐个试验充分小，不参与这些常数。
* [组内归纳](amplification.md#组内估计)中 $A_1$ 取底盒常数的固定倍再加固定常数，$A_2$ 取 $C(1+A_1^2)$ 加底盒偶部常数的固定倍。合并分母保持至少 $1/2$ 时，精确递推及相减中的各常数仅取上述数的固定次乘积。至多 $m$ 代按儿子权之和计费只损失 $C^m$，投影矩阵只用到固定次幂。因此 $C_\delta/m$ 的分子至多 $C\delta^{-C}$，含 $m$ 的其余常数及小量门槛的倒数可以上盖到 $\exp(C(m+1)(1+|\log\delta|))$。物理叶临时取零的改动也只逐层相减至多 $m$ 次。每层至多固定倍损失，因为真实消息满足共同小上盖，若需对临时取零后的消息从底部再归纳，取 $\Delta\le c C^{-m}$ 即足够。
* [薄条稿](trimming.md)中 $k(\delta)\le C(1+|\log\delta|)$。底盒代理密度上盖只需 $3^{3m}$ 乘固定常数，固定一腿估计、几何层数和该处的 $C_{m,\delta}$ 均满足上一项的指数上盖。[辅助网格](packet.md#以原中心作锚点)与 (3) 的加权三次和常数不依赖 $m,\delta$。

据此取 $\delta=\epsilon^2$，$m=\lceil C_4\epsilon^{-C_4}\rceil$，$C_4$ 充分大，则所有需除以 $m$ 的误差至多 $C\epsilon S$，薄条首项也至多 $C\epsilon S$。其余含 $\Delta^2$ 或 $(\tau\Delta)^2$ 的项由 (3) 控制。这里对 $Z$ 侧先用[分离团稿 (5) 的证明](packet.md#两侧的组估计)得 $S\le C Q$，常数固定。去掉 $W$ 在最终叶上的非负项，得到
$$
          w_I\ge \tau^3\big[\Gamma(Q-P_q)-C_3\epsilon Q\big]
             \ge \tau^3\big[(\Gamma-C_3\epsilon)Q
                              -\Gamma(1+4\epsilon)R P(I)\big].
$$
取 $\epsilon_0$ 充分小、$C_2$ 充分大，若 $Q>(1+C_2\epsilon)RP(I)$，右端至少为 $t'(Q-R'P(I))$，否则只用 $w_I\ge0$。证得 (4)。

## 中间步骤与最后两步

选定[分离团稿 (9)](packet.md#量化放大次数)的固定精度放大规则，记作
$$
            t'=H_0 t^3,\qquad R'=C_5(1+R).
$$
这条规则在 $t\Delta\le c_5$ 时适用，$H_0(1/\Theta)^2>1$。按该稿先排除 $Q=\Theta w_I$ 的接触，故 $Q=B P(I)$。由 $t=1/\Theta,R=0$ 开始作固定有限次上述放大，使起始 $t_0$ 充分大，$R_0\ge1$ 为固定常数。这个次数及所需 $\Delta$ 小量只依赖共同数据。

令 $t_*=K_0\rho^{-1/3}$，其中 $K_0$ 固定充分大。只要求 $\Delta\le c_6/t_*$。在 $t_j<\sqrt{t_*}$ 时使用 (4)，取
$$
             \epsilon_j=\frac{\epsilon_0}{(j+1)^2},
                \qquad t_{j+1}=\tfrac12\Gamma(\epsilon_j t_j)^3 .
$$
因
$$
       3^{-j}\log t_j
          =\log t_0+\sum_{i<j}3^{-i-1}
                            \log(\Gamma\epsilon_i^3/2),
$$
且级数绝对收敛，起始 $t_0$ 充分大即可保证 $\epsilon_j t_j\ge1/\Theta$、$t_j\ge\exp(3^j)$，序列递增。此时 $\epsilon_j t_j\Delta\le c_6/t_j$。因 $3^j$ 最终大于 $C\epsilon_j^{-C}$，$c_6$ 可取成一个与 $\rho$ 无关的正数，使所有这些中间步骤均满足 (3)。同时
$$
                 R_j\le R_0\prod_{i\ge0}(1+C_2\epsilon_i)<\infty .
$$
这是加法误差不再积出对数的原因。

首次 $t_j\ge\sqrt{t_*}$ 时，把 (2) 的系数降至 $\sqrt{t_*}$，仍成立，因为 $w_E\ge0$。用固定精度再放大一次，所得 $H_0 t_*^{3/2}\ge t_*$。把系数降回 $t_*$，最后一次固定精度放大得 $H_0 K_0^3/\rho$。两次均只需 $c_6\le c_5$，$K_0$ 可预先取大使第一次的参数也高于固定精度规则的起用门槛。两次的 $R$ 增长仍只需固定倍。取 $B$ 大于最后 $R$ 的两倍，代入接触表 $Q=B P(I)$ 即与 $w_I\le C_b P(I)/\rho$ 矛盾，预取 $H_0K_0^3>2 C_b$。

因 $B$ 固定，所需条件只是 $d(P)\le c'\rho^{1/3}$。由 $p_i\le C m_i/\kappa$，取 $\rho=\min(1,\kappa d_p/d)$。若第二项不超过一，$d(P)\le2d_p$，(1) 即足够。若第二项大于一，$d(P)\le2d_p$ 仍成立，且 $d_p^2 d\gtrsim\kappa d_p^3$，所以 (1) 同样足够。至此证明完成。

## 尚未排除的过渡

结论 (1) 不要求 $d_p$ 自身有额外幂和或三点能量上盖。若 $d_p\to0$ 但 $d_p^2 d/\kappa\to\infty$，对此处的最后一次放大，所需 $\tau$ 可能已经大于 $c/\Delta$。尚不能只以 $d_p$ 一致小代替 (1)。

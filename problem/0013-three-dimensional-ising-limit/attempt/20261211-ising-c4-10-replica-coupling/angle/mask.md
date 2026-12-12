# 每位置只给一层、选小响应的成本与混合报告

ising-10（t17r）内部 angle，Lacia。用[单层末值 (1)–(6)](marginal.md)的全部记号。$P_i=\int p_i^2$、$Q_i=\int q_i^2$、$J_i=\int p_i q_i$ 分别是原时钟到 $T$ 的第一层、第二层已给精度及竖键，$P_i+Q_i=T$，$J_i^2\le P_i Q_i$。$f_i=\sqrt v$，$a_i,b_i$ 为格胞正交坐标对 $F$ 的响应，$A_0=E F^2$。另记
$$
    j(t)=A_0^{-1} E \sum_i f_i\min(a_i(t),b_i(t)),\qquad
    \bar j(T)=T^{-1}\int_0^T j(t)\,dt .
$$
这里 $j$ 为[原时钟的共同响应](../clock/window.md)，避免与逐点竖键混用。凡称可选的量，均只用第一段记录 $\mathcal Z$ 和位置，允许非局部、非适应地使用这份已给记录。补充噪声独立于第一段及信号。

## 任意遮罩

在每个 $i$ 任选 $X$ 或 $Y$ 层，记为 $e_i$。追加资料只用[普通末值](../clock/completion.md) $R_i^{e_i}(T)$，还允许在给出前叠加一份独立的该层报告 $u_i\Xi_{i,e_i}+\sqrt{u_i}\,N'_i$，$u_i\ge0$ 可选，只给相加的结果。若 $e_i=Y$，给定 $\mathcal Z$ 后，扣除已知平移 $B_{Y,i}$ 再除以 $\sqrt{P_i+u_i}$，恰为
$$
     z_i=D_{X,i}X_i+D_{Y,i}Y_i+N_i,\qquad
     D_{X,i}=\frac{J_i}{\sqrt{P_i+u_i}},\quad D_{Y,i}=\sqrt{P_i+u_i}.
                                                                    \tag{1}
$$
若 $e_i=X$，交换 $X,Y$ 和 $P,Q$。各位置的 $N_i$ 条件于 $(\mathcal Z,\Xi)$ 仍是独立标准高斯，$D_XD_Y=J$，故两层条件独立。注意混合选层后整份末值的无条件律一般已改变，本页不使用它是某一固定层的普通报告。实际配平下 $P_i,Q_i,J_i>0$。

对 $\mathcal G=\sigma(\mathcal Z,z)$ 写 $K_X=\operatorname{Cov}(X\mid\mathcal G)$，类似定义 $K_Y$。对 $0<l\le T/2$、$0<B\le l$，有
$$
 \boxed{\quad
 E[f^\mathsf T K_X f]\le C\left\{l^{-1}
     + E\sum_{\{P_i<l,\ J_i\ge B\}} v D_{X,i}^{-2}
     + E\left(\sum_{J_i<B}v\right)^{2-2b/3}\right\}.
 \quad}                                                            \tag{2}
$$
$Y$ 层交换 $P,Q$。证明是[单末值 (3)–(6)](marginal.md)原样使用两种噪声。在 $P_i\ge l$ 上对第一段真实噪声按 $P_t=l$ 停止，在第二组对 (1) 的新噪声用对应随机测试，最后一组按单层实场的二点上盖。对 $|g_i|\le f_i$，$g$ 可用 $\mathcal G$，$g^\mathsf T K_X g\le f^\mathsf T K_X f$ 由核正性。特别在 (2) 的第二组上
$$
    D_{X,i}^{-2} =
       \begin{cases}
          1/(Q_i+u_i)\le 2/T,&e_i=X,\\
          (P_i+u_i)/J_i^2,&e_i=Y.
       \end{cases}                                                 \tag{3}
$$

以下全用[单末值 (1)](marginal.md)的原格时段、三维输入和任意正整数倍率。任取 $0<\nu<(4-4b/3)/(5-4b/3)$，例如 $\nu=3/4$。取 $L\ge1$，若 $0\le u_i\le J_i^2/L$，则对每种遮罩都有
$$
 \boxed{\qquad
 E[f^\mathsf T(K_X+K_Y)f]\le C_\nu(\log T)^{-\nu}+C/L .
 \qquad}                                                          \tag{4}
$$
因为在 $e_i=Y$ 时 (3) 比 $P_i/J_i^2$ 至多多出 $1/L$，其余照[原优化 (6)](marginal.md)取 $l,B$，充分大 $T$ 时 $l\le T/2$。小 $T$ 按固定先验上盖。$u_i=0$ 时不需要 $C/L$。在 $Q_i\ge P_i$ 处选 $X$、其余选 $Y$，两层各自 $P_i<T/2$ 或 $Q_i<T/2$ 的位置一定取到 (3) 第一行或其对称式。直接取 $l=T/2$，不切 $J$，得 $C/T$。后一结论对任意 $u_i\ge0$ 都成立，不用临界估计。

## 专选响应较小的一层

现在比较 $\mathcal Z$ 后只补一层时，带磁源的响应大小。每位置令 $e_i$ 选 $a_i(T),b_i(T)$ 较小的一层，相等任取。设 $u_i=0$。仍把 $\mathcal Z$ 固定时，未标准化末值 $r_i=R_i^{e_i}(T)$ 在 $e_i=Y$ 处的响应为 $J_i a_i(T)+P_i b_i(T)$。由响应鞅，
$$
 E\sum_i f_i J_i a_i(T)
    = \int_0^T E\sum_i f_i p_i q_i a_i(t)\,dt
    \le A_0 T \bar j(T) ,                                         \tag{5}
$$
因为 $p q a=q^2 b$ 且不超过 $a,b$。对 $b$ 同样。于是
$$
      \frac{E\sum_i f_i\operatorname{Cov}(F,r_i\mid\mathcal Z)}{T A_0}
                      \le j(T)+2\bar j(T)\le 3\bar j(T).
$$
但 $r_i/T$ 的未用噪声方差在选到 $Y$ 处只有 $P_i/T^2$。$P_i/T$ 很小时，直接把它当作方差 $1/T$ 的新噪声会高估其代价。

为此令 $u_i=\min(T,J_i^2/L)$，观察 (1) 的 $z_i/\sqrt T$。这也是在原配平试验上新加的一组独立高斯报告，给定 $\mathcal Z$ 以后选两层系数，噪声方差每处恰为 $1/T$。若 $Y$ 被选，
$$
    \frac{D_{Y,i}}{\sqrt T}\le\sqrt2,\qquad
    \frac{D_{X,i}}{\sqrt T}
         \le\max\{\sqrt{L/T},\,J_i/T\}.
$$
若 $X$ 被选，两式交换。于是
$$
 \boxed{\quad
    \frac1{A_0}E\sum_i f_i
             \operatorname{Cov}(F,z_i/\sqrt T\mid\mathcal Z)
             \le \sqrt{L/T}+(2+\sqrt2)\bar j(T).
 \quad}                                                            \tag{6}
$$
这只用 (5) 及 $E\sum f_i(a_i+b_i)=A_0$，而 (4) 仍成立。可取 $L=\max(1,(\log T)^{3/4})$。所以若 $\bar j(T)\to0$，则一组按层响应选出的新独立报告能同时使 (6) 右侧和两层宏观条件方差趋零。

还有精确的有序耦合读法。在第一段记录下按 $F_+/h,F_-/h$ 两种密度取条件有序耦合，$h=E F_+$，再共用 (1) 的同一组独立噪声。对 $z_i/\sqrt T$ 任一坐标的两端位移均非负，按 $f_i$ 加权后总位移的期望即为 (6) 左侧乘 $A_0/h$，由[补全稿 (3)–(4)](../clock/completion.md)的条件均值计算直接得到。这仅是一次绝对位移，不是给定记录后的熵或平方平移代价。

## 有足够正信号的一个通道

以下先只用有限表。考虑给定 $\mathcal Z$ 后的新报告
$$
             z_i=\alpha_i X_i+\beta_i Y_i+\sqrt{s_i}\,N_i ,
 \qquad \alpha_i,\beta_i\ge0,\quad
             \alpha_i\beta_i/s_i\ge J_i,\qquad s_i>0 .
$$
假定 $0<\epsilon\le1$，$\alpha_i,\beta_i\le1$，$s_i\le C_0/T$，且在 $Q_i\ge T/2$ 上 $\alpha_i\ge\epsilon$，在 $P_i\ge T/2$ 上 $\beta_i\ge\epsilon$，等号时满足任一侧的系数要求即可。则
$$
 \boxed{\qquad
       E[f^\mathsf T(K_X+K_Y)f]\le C(1+C_0)\epsilon^{-2}/T .
 \qquad}                                                          \tag{7}
$$
这里用 $\|f\|_2=1$，一般确定非负 $f$ 补上 $\|f\|_2^2$。无须两层同律，也不用原方向已配平。

给出 $z$ 后竖键变成 $J_i-\alpha_i\beta_i/s_i\le0$，翻转整个 $Y$ 层即得 FKG。因此 $K_X,K_Y$ 均逐项非负，$K_{XY}$ 逐项非正。原噪声 $\int p\,dW=B_X-PX+JY$ 的条件协方差在非负测试下至少为 $P K_X P$ 的对应值，另一条 $\int q\,dW$ 同理。故
$$
          E[f^\mathsf T P K_X P f],\quad
          E[f^\mathsf T Q K_Y Q f]\le T .
$$
这同时给出 $P\ge T/2$ 上的 $X$ 和 $Q\ge T/2$ 上的 $Y$ 的条件方差上盖 $4/T$，测试可用 $f$ 支配的任意随机有号量。对 $P<T/2$ 的 $X$，取 $h_i=f_i\mathbf1_{P_i<T/2}/\alpha_i$。给定 $\mathcal Z$ 后 $h$ 已定，故由新噪声的全协方差公式，
$$
    E\operatorname{Var}(h\cdot(\alpha X+\beta Y)\mid\mathcal G)
                                     \le C_0/(\epsilon^2 T).
$$
其中 $h\beta$ 支撑在 $Q>T/2$，其 $Y$ 均方误差按刚才的估计至多 $4/(\epsilon^2 T)$。相减即得缺少的部分。交换两层即可。

例如独立加噪的 $X+Y$，方差 $2/T$，总满足这些条件。还可以只给一份末值 $c_i R^X_i(T)+d_i R^Y_i(T)$，$0\le c_i,d_i\le1$ 可随 $\mathcal Z$ 与位置变化。扣掉已知平移后除以 $T$，于是
$$
 \alpha=(Qc+Jd)/T,\quad\beta=(Jc+Pd)/T,\quad
 s=(Qc^2+2Jcd+P d^2)/T^2,\qquad
 \alpha\beta-J s=(PQ-J^2)cd/T^2\ge0.
$$
两系数上盖为 $2$，噪声方差至多 $2/T$，同时除以二再用 (7)。只须 $c_i$ 在 $Q_i>T/2$、$d_i$ 在 $P_i>T/2$ 有固定正下界，等号处取任一侧即可。若 $c_i,d_i$ 都可趋零但不同时为零，实际配平下仍有 (4) 中 $u=0$ 的上盖。为此给报告再加独立噪声，使新方差恰为 $\alpha\beta/J$，两层遂条件独立，且新 $D_X^2=J\alpha/\beta\ge J^2/P$，$D_Y^2=J\beta/\alpha\ge J^2/Q$。按 (2)–(3) 估算，再用增添观测的平均条件方差比较回原报告。原条件协方差在各层内逐项非负，故以 $f$ 一次控制所有测试仍有效。

## 允许一点较大响应

令 $0<\delta\le1$。若 $b_i(T)\le a_i(T)$，则用下列两种之一，否则交换 $X,Y$。

* 新独立报告 $Y_i+\max(\delta,J_i/T)X_i+N_i/\sqrt T$。
* 普通末值的混合 $(R_i^Y(T)+\delta R_i^X(T))/T$。

同一份第一记录后，各位置也可在这两种之间再任选。写 $r_i$ 为实际给出的读数。若仍取配平总源，两种均有
$$
 \boxed{\quad
   E[f^\mathsf T(K_X+K_Y)f]\le \frac{C}{T\delta^2},
   \qquad \frac1{A_0} E\sum_i f_i
       \operatorname{Cov}(F,r_i\mid\mathcal Z)
                  \le\delta+3\bar j(T).
 \quad}                                                            \tag{8}
$$
此式不需要临界估计。第一种的剩余竖键非正，两种均可用 (7)，混合末值可先扣已知平移再除以二。响应方面，第一种用 $\max(\delta,J_i/T)\le\delta+J_i/T$。第二种响应为 $[(P_i+\delta J_i)b_i+(J_i+\delta Q_i)a_i]/T$。两种均至多
$$
      \delta(a_i+b_i)+\min(a_i,b_i)+(J_i/T)(a_i+b_i)
$$
于选定规则下，故 (5) 给 (8)。在 $0<\epsilon<1/2$ 时取 $\delta=T^{-1/2+\epsilon}$，恢复误差上盖成为 $C T^{-2\epsilon}$，仍只损失消失的一次响应项。若已知 $\sqrt T\,\bar j(T)\to\infty$，还可直接取 $\delta=\bar j(T)$。

## 界限

(6) 的选择允许已标响应较大层的系数很小，故 (7) 不直接给相同选择的 $1/T$ 上盖。(4)–(6)、(8) 给出若共同质量趋零就有小响应、仍能恢复宏观读数的新报告。按[整格拉伸对照](stretch.md)，仅靠本组所用局部比较，从一次响应小推出预测增益小的普适推断失效。一次位移也不能直接当作高斯二次代价。

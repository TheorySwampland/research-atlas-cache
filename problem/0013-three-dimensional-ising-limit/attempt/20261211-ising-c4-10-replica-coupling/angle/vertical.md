# 每份磁标下的累积竖键发散

ising-10（t17r）内部 angle，Lacia。此处只取固定整数倍率 $k$，原格 $S=kR$，按同一高斯探针标准差定单位。两层先各取原时钟在任意一列 $R\to\infty$ 上的场律极限，后送观测时间趋于无穷。用[有序包络 (1)–(3)](envelope.md)、[局部磁首项 (1)](projection.md)、[正交补全](../clock/completion.md)、[时段传递](../limit/transport.md)、[空间连续模](../limit/space.md)、[终端层标 (3)](terminal.md)及其候选输入。关键是对强层的信号也取一次正传递，不从普通体积测度向可能奇异的层标直接转移零集。

## 结论

$Q_X,Q_Y$ 是[三个终值稿](atom.md)中的两份未归一正标记测度。改用物理密度 $a_t,b_t$，即有限表中除以 $\sqrt v$ 后的响应，$A_0=E F^2$。在位置与截至 $t$ 的记录上，$Q_X$ 的密度为 $a_t/A_0$，$Q_Y$ 的为 $b_t/A_0$。定义
$$
 \begin{gathered}
 p_t=b_t/(a_t^2+b_t^2)^{1/2},\qquad
 q_t=a_t/(a_t^2+b_t^2)^{1/2},\\
 P_T=\int_0^T p_t^2dt,\qquad Q_T'=\int_0^T q_t^2dt,\qquad
 J_T=\int_0^T p_tq_tdt .
 \end{gathered}
$$
$J_T$ 是逐点的竖键，不是取小之后的共同质量。则
$$
 \boxed{\qquad
      J_\infty=\infty\quad (Q_X+Q_Y)\text{ 几乎处处}.
 \qquad}                                                          \tag{1}
$$
尤其在 $Q_X$ 下的独占部分仍须有 $\int_1^\infty b_t/a_t\,dt=\infty$，在 $Q_Y$ 下交换两层。本式不排除这两种独占。比如只在正数函数层面，$b_t/a_t$ 可以趋零、不可积而平方可积。对比[逐位置恢复](recovery.md)所需的 $P_\infty$。

## 固定早期空间权

取 $0\le w\le1$ 由位置与时间 $s$ 的整段记录决定，$s$ 固定。以下先用 $w=\psi(J_s)$，$\psi$ 是 $[0,\infty)$ 上任一取值在 $[0,1]$ 的 Lipschitz 函数。给定任意 $\eta>0$，存在 $c_\eta>0$，与 $s,\psi,T$ 无关，使
$$
 \boxed{\quad
 \liminf_{T\to\infty}
 \left[
  E_{Q_X}\!\left(w\min(1,T b_T/a_T)\right)
  -c_\eta E_{Q_X}\!\left(w\min(Q'_T/T,J_T)\right)
 \right]\ \ge - c_\eta\eta .
 \quad}                                                            \tag{2}
$$
若 $T$ 在任一发散列上取值也成立。以下只在证明时回到原格，将位置平均写成细胞上的体积积分。与空间连续模相连时，$Q'_T$ 始终指时间积分。

## 两端的同一补全

固定第一段整个 $\mathcal Z_T$，置 $h_T=E[F_+\mid\mathcal Z_T]=E[F_-\mid\mathcal Z_T]$。按[补全稿 (2)–(3)](../clock/completion.md)取两份 $F_\pm$ 条件倾斜的有序端点，再共用互补噪声。以 $E_{\rm c}$ 表给定第一段的这一条件耦合期望。两层正差按物理密度写作 $H,K$，完整报告末值的细胞质量写作 $y_i^X,y_i^Y$。于是
$$
 \begin{aligned}
 h_T E_{\rm c}H_i&=a_T(i),\qquad h_T E_{\rm c}K_i=b_T(i),\\
 \Delta y_i^X&=v[Q'_T(i)H_i+J_T(i)K_i],\\
 \Delta y_i^Y&=v[J_T(i)H_i+P_T(i)K_i] .
 \end{aligned}                                                      \tag{3}
$$
第一行及下文带 $h_T$ 的期望在 $h_T=0$ 时按零处理。$M_i^X(y^X)$ 表给定完整末值的第一层单点后验均值，单位为物理密度。则
$$
        a_T(z)\ \ge\ h_T E_{\rm c}\Delta M_z^X,\qquad
        b_T(z)\ \ge\ h_T E_{\rm c}\Delta M_z^Y .                   \tag{4}
$$
确实给定 $\mathcal Z_T$ 及两份完整报告后，后验为两个独立单层实场，$F$ 与该单点的条件协方差非负。剩下的 $E[F M_z^X\mid\mathcal Z_T]$ 就是右侧。这里 $M_z^X$ 在两端均用同一份未倾斜后验规则。用到的只是两端边际，报告间的序由 (3) 保证。

## 从源块到邻块

固定小 $\epsilon>0$。取 $L_h=u_R g_{1\vee\lfloor Rh\rfloor}$，$\lambda_h=h^3L_h^2$。在原格上取 $h=m/R$ 为满足 $T\lambda_h\le\epsilon$ 的最后一档二幂正整数 $m$ 所给的宽度。对 $T$ 足够大、再取 $R$ 充分大时有 $c\epsilon\le T\lambda_h\le\epsilon$，且 $h\le C(\epsilon/T)^{1/(3-2a_*)}$，$a_*>1/2$ 为滑动下指数。另一层的振幅与 $L_h$ 可比，常数允许依赖固定 $k$。

以边长 $h$ 的完整粗胞立方 $B$ 分割单位盒，最外不足一块的边条先舍去。给每块选一块同样大小的 $I=I(B)$，沿第一轴向内移动五个块宽。各目标重数至多二，$T$ 大时可全部留在盒内。边条上的初始响应均值有一致上盖，故所舍的标记质量至多 $C h$。令 $\mathcal D_B$ 表[有序包络](envelope.md)的两端都好事件，按 $B,I$ 选用该稿的局部好集。对每个 $z\in I$，由 (3)–(4)、[包络 (3)](envelope.md)及各个非负增量，有
$$
 \min(a_T(z),T b_T(z))
 \ \ge\ c T L_h^2 h_T E_{\rm c}\!\left[
   \mathbf1_{\mathcal D_B}\sum_{i\in B}v H_i
                           \min(Q'_T(i)/T,J_T(i))\right] .          \tag{5}
$$
两支下盖都使用同一端点差 $H_i$。给定记录后先取期望再取小，只会加强下盖。

坏端点满足对每个 $\eta_0>0$，$\epsilon$ 选得足够小即可有
$$
 E\sum_B h_T E_{\rm c}\!\left[
           \mathbf1_{\mathcal D_B^c}\sum_{i\in B} v H_i\right]
                                      \le C_k\eta_0 .               \tag{6}
$$
事实上[包络 (1)–(2)](envelope.md)用真实块读数
$U=(M_B^X+M_B^Y)/L_h$，其中 $M_B^e$ 是块平均。其递增包络 $G_B$ 满足 $\|G_B\|_4\le\eta_0$，而坏端点上的 $H$ 块积分至多 $h^3L_h\Delta G_B$。撤去第一段的条件后
$$
                E[h_T E_{\rm c}\Delta G_B]=E[F G_B].
$$
右侧 $G_B$ 只用原信号与局部普通末值，未定权律正是[局部首项 (1)](projection.md)的情形。取该式 $s=0$，$E[F M_B^e]\le C_k$，因此 $|E[F G_B]|\le C_k\eta_0/L_h$。$G_B$ 的支撑倍数在 $\eta_0$ 前已固定，故常数不依赖 $\eta_0$。对所有块求和即得 (6)。此步若直接在原信号上用 Cauchy，可能多出 $L_h$。

将 (5) 乘目标块的 $w$ 再积分求和，左端重数至多二。右端可把每块 $w$ 的平均换回任意 $i\in B$ 上的值，误差在括号内至多 $E\sum_i v a_T(i)\operatorname{osc}_{C h} w$。因 $w$ 只读至 $s$，这里可换成 $a_s$。由[空间连续模 (6)](../limit/space.md)，对固定 $s$，$\operatorname{osc}_{C h} w$ 在二次均值趋零。具体地，$p_t q_t$ 由两份正响应与倒数在 $[0,s]$ 的统一空间模控制，积分后代入 Lipschitz 函数；粗胞重复坐标的误差按 $h+1/R$ 计。$E(\sum_i v a_s)^2\le E F^4$。最后用 (3) 第一行和 (6)，得
$$
 \begin{split}
 E\sum_i v w(i)\min(a_T(i),T b_T(i))
 \ge c_k\epsilon\Big[
 E\sum_i v w(i)a_T(i)\min(Q'_T(i)/T,J_T(i))
                       -C_k\eta_0-o_{s,\psi}(1)\Big].
 \end{split}                                                       \tag{7}
$$
可先把 (6) 及振荡误差从目标权的右端去掉，再用 $T\lambda_h\ge c\epsilon$；若括号为负，左侧非负。误差在先取 $R\to\infty$ 再取 $T\to\infty$ 时消失。

对每个固定 $T\ge s$，两项平均由[有限时间张量](../limit/transport.md)传到相应两条场。具体地，未归一的一阶响应在时间与空间二次范数下依概率收敛，在 $T$ 时也在空间二次范数下收敛。比值只用正分母且有界，时间积分依概率收敛。以未归一密度和参考律写带单点标记的两式，总积分的一致可积性由真实 $F^2$ 的高矩与记录密度二阶界给出，如[固定时段 (9)](../limit/transport.md)。$A_0$ 沿列收敛且有统一正下盖。取 $\eta_0$ 足够小再选 $\epsilon$ 得 (2)。

## 竖键不可能有有限终值

在 $Q_X$ 下，$r_t=a_t/(a_t+b_t)$ 收敛且 $r_\infty>0$ 几乎处处，由[层标鞅](terminal.md)。在 $J_\infty<\infty$ 上只可能 $r_\infty=1$，否则 $p_t q_t$ 有正极限。于是此处 $q_t\to1$，$Q'_T/T\to1$，最终 $b_T/a_T\le1$。另外 $J_1>0$ 几乎处处，因有限时两份响应都正。

若 $Q_X(J_\infty<\infty)>0$，取紧支 Lipschitz 函数 $\psi\in[0,1]$，使
$$
        d=E_{Q_X}[\psi(J_\infty)\min(1,J_\infty)]>0 ,
$$
并令 $\psi(\infty)=0$。在 (2) 取 $\eta<d/2$。$w=\psi(J_s)$ 可换为 $\psi(J_\infty)$，因为括号中的两个测试都有界，误差按 $Q_X$ 的一次均值计，在 $s\to\infty$ 时一致于 $T$ 消失。对右端在有限终值上用支配收敛，得
$$
         \liminf_{T\to\infty} E_{Q_X}\!\left[
              \psi(J_\infty)\min(1,T b_T/a_T)\right]>0 .
$$
在 $b_T/a_T\le1$ 时 $T p_Tq_T\ge\frac12\min(1,T b_T/a_T)$，其余位置对最后一个带界期望的贡献趋零。故 $E_{Q_X}[\psi(J_\infty)p_Tq_T]\ge c/T$ 对一切充分大的 $T$ 成立。对 $T$ 积分，与 $E_{Q_X}[\psi(J_\infty)J_\infty]<\infty$ 矛盾。交换两层得 (1)。

## 适用范围

这一步只需固定 $k$ 时局部两份物理振幅可比。若两份所取网格在每个固定物理观测时段的检验尺度上有同一个倍率无关的可比常数，同一证明也适用。一般两条不同网格上的切线未必满足这个条件，不能只因各自满足滑动幂便使用 (1)。结论是乘积 $p q$ 的时间积分发散，仍未给 $P_\infty,Q_\infty'$ 在各自层标下同时发散，亦未给[对数响应比二次变差](endpoint.md)有限。

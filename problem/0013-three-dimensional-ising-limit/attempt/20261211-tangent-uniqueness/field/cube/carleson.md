# 一阶响应测度的平方势有指数矩

使用[分配稿 (2)–(4)](supply.md)、[法向稿 (2)](odd-shell.md)和 10 端[端点稿 (2)–(4)](../../../20261211-ising-c4-10-replica-coupling/tilt/marginal.md)、[双包 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md)等候选输入。沿用[逐剂量稿](dose.md)的任意实际切线、正单位、有界紧支正面源。以 $s_f$ 为一阶密度，$\omega_f=f s_f\,d^2x$，$U_f$ 为[环带整盘平方势](supply.md#全平面的势比较)。则存在模型常数 $\epsilon,\eta>0$ 使
$$
    \boxed{\quad
     \int(e^{\epsilon U_f}-1)\,d\omega_f
       +\int f\, s_f^{\,1-\eta}(1-s_f)\,d^2x
                               \le C H(f).
        \quad}                                                      \tag{1}
$$
第一项的证明用 10 端的递推，增加局部求和后再按嵌套链迭代。第二项还要用平面外的空锥。

## 全局和局部的盒估计

固定一套通常的平面二幂网格。对每个半开格盒 $I$，边长 $r_I$，以同心半径 $M r_I,M' r_I$ 的盘分别记为 $P_I,C_I$。先固定 $M$ 充分大，再取 $M'=10M$。写
$$
     \Delta_A=q(f)-q(f\mathbf1_{A^c}),\qquad
     w_I=K(r_I)q(f\mathbf1_{P_I})^2,\qquad
     d_I=\Delta_{C_I}.
$$
有 $0\le w_I\le C_M$，由球容量上盖。对不相交各集的并，$\Delta$ 至少为各个 $\Delta$ 之和，用 GHS。并有 $\omega_f(I)\le\Delta_I\le d_I$。下文用
$$
    \boxed{\quad
       \sum_I w_I d_I\le C H(f),\qquad
       \sum_{I\subseteq Q} w_I d_I\le C d_Q
                                      \quad(Q\text{ 任意格盒}).
         \quad}                                                     \tag{2}
$$

为核对局部版本，给出递推。对 10 端[九套放移网格](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#有限网格和求和)中的一盒 $A$，令
$$
       E_{A,m}=\Delta_A-\sum_{J\in A^{(m)}}\Delta_J
$$
减去的是深 $m$ 层全部子盒的费用。则 $E_{A,m}\ge0$。每套网格上总和至多 $m H(f)$，由[望远镜 (8)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#删除源的树上增量)。而在任一有界集 $S$ 内取所有 $A\subset S$ 的和，至多 $m\Delta_S$。这是先取每一剩余层类中极大的盒，它们不交，向下望远镜后利用 $\Delta$ 的并集性质。

对每个 $I$，取放移网格中一盒 $A\supset C_I$，边长 $Lr_I$，其中 $L$ 为固定足够大的二幂。写 $r=r_I$，$\rho=2^{-d}r$，$d$ 为后取的充分大整数。分 $A$ 至边长 $\rho$ 的子盒 $J$，其深度为 $m_0=d+\log_2 L$。于是
$$
        w_I d_I\le C_M E_{A,m_0}+\sum_J w_I\Delta_J .
$$
对每个 $J$ 选通常网格中边长也为 $\rho$、含 $J$ 中心的盒 $I'$。于是 $J\subset C_{I'}$。

若 $q(f\mathbf1_{P_I})\le 2q(f\mathbf1_{P_{I'}})$，则
$$
           w_I\Delta_J\le C 2^{-2a d} w_{I'} d_{I'} ,
$$
其中 $a>0$ 为滑动幂的下端。每个 $I'$ 在这类项中出现次数至多 $C_L$，独立于 $d$。确实父格盒 $I$ 只能在 $I'$ 中心的 $C L r$ 内，每个 $I$ 对应的一份分割中落到同一 $I'$ 的 $J$ 数也有固定上盖。

否则 $q(f\mathbf1_{P_I\setminus P_{I'}})\ge q(f\mathbf1_{P_I})/2$。切分该差集成固定个直径至多 $\rho$ 的小片，选一份源 $B$ 使 $q(B)\ge c_{M,d} q(f\mathbf1_{P_I})$。两包 $F=f\mathbf1_J,B$ 相距在 $[(M-3)\rho,C_Lr]$，中心距写作 $R$。另选放移网格中的一盒 $A'$ 包住 $A$，并在各向留足够大固定倍 $Lr$ 的缓冲，边长为固定倍 $r$。置 $G=f\mathbf1_{(A')^c}$，$x$ 为 $J$ 中心。则由 GHS 和[空腔投影](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md#分子分母的估计)，
$$
             \Delta_J\le q(G+F)-q(G)\le C s_G(x)q(F).
$$
两包在背景 $G$ 下的合并损失由[双包 (1)](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md#结论)至少为
$$
             c s_G(x) K(R) q(F)q(B)^2
                      \ge c_{M,L,d} w_I\Delta_J .
$$
取固定 $m_1$ 足够大，使深 $m_1$ 的单个子盒不同时碰到两包。则该损失至多为 $E_{A',m_1}$，见[删源树 (7)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md#删除源的树上增量)。

合计得到
$$
    w_I d_I\le b_I+\sum_{I'}p_{I I'}w_{I'}d_{I'},\qquad
       p_{I I'}\ge0,\quad \sum_I p_{I I'}\le1/2 .                  \tag{3}
$$
最后一步把 $d$ 固定得充分大。$b_I$ 是上述两类 $E$ 的固定倍数之和，每枚 $E$ 重数有固定上盖，所有相关 $A,A'$ 及 $I'$ 距 $I$ 中心不超过 $C_* r_I$，且 $p_{I I'}>0$ 时 $r_{I'}=2^{-d}r_I$。$C_*$ 可依赖已经固定的参数。

迭代 (3)。从任一有限组起始盒出发，在第 $n$ 次余项中各终点的总系数至多 $2^{-n}$，且层数至多为原始层数。每一固定层 $\sum w_I d_I\le C q(f)$，因为 $C_I$ 有有界重数并可分有限组使各组内不交。故余项趋零。对 $b_I$ 用全局望远镜并对 $2^{-n}$ 求和，得到 (2) 首式。

在 $I\subseteq Q$ 且 $r_I\le c_* r_Q$ 的起始盒中，取 $c_*$ 充分小，使所有迭代可达的 $b$ 中的 $A,A'$ 均包含在 $C_Q$ 内。只须用 $C_* r_I\sum_{n\ge0}2^{-nd}$ 的位移上盖。于是全部这些费用改用 $C\Delta_{C_Q}$ 支付。其余较粗的起始盒只有固定层数、固定个数，均有 $C_I\subseteq C_Q$，故每个不超过 $C d_Q$。给出 (2) 次式。

## 指数矩

若 $x\in I$，$B(x,r_I)\subset P_I$，所以 $U_f(x)\le\sum_{I\ni x} w_I$。对整数 $k\ge1$，按包含次序排列各盒，有
$$
 \begin{aligned}
       \int U_f^k\,d\omega_f
          &\le k!\sum_{I_1\supseteq\cdots\supseteq I_k}
                w_{I_1}\cdots w_{I_k}\,d_{I_k}\\
          &\le k! C^k H(f).
 \end{aligned}
$$
末步从最小盒开始反复用 (2) 次式，最后一层全局用 (2) 首式。故 $\epsilon$ 充分小给 (1) 第一项。由[空锥 (2)](odd-shell.md#结论)，$s_f^{-\eta}\le e^{C\eta U_f}$ 且 $1-s_f\le C\min(1,U_f)$，取 $C\eta\le\epsilon/2$ 即得 (1) 第二项。

该矩界只把 $d\omega_f=f s_f\,d^2x$ 作为权。一般分配的差测度 $\mu_f-\omega_f$ 恰好承担总损失 $H(f)$，没有得到它的相应指数矩。

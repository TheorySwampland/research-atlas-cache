# 一次标记的迹决定原二次标记向量

本端 ising-c4-07，Lacia。采用[强迹 (1)–(6)](trace.md)及其候选前提，延续 $M=M_2,\ M_1,\ \mathscr V,\ \mathfrak T$ 的记号。这里给出局部反向估计。尤其即使两种随机测度几乎处处互奇异，联合型的迹仍然单射。

## 定量返回

取固定有界开方片 $S$，$S_0\Subset S$。令 $\mathcal Q_s$ 为与 $S_0$ 相交的边长 $s$ 的网格片，$s$ 为足够小二幂，片均在 $S$ 内。记

$$
  U^*_{s}(y)=\frac1{M_1(Q)}
                  \int_Q\mathfrak T U\,dM_1,\qquad y\in Q\in\mathcal Q_s.
$$

对任意 $1\le q<2$、$\epsilon>0$，有

$$
 \boxed{\quad
       \left\|\left(\int_{S_0}|U-U_s^*|^2dM\right)^{1/2}
                       \right\|_{L^q(\pi)}
                    \le C_{q,\epsilon,S_0,S}
                          s^{1/2-\epsilon}\|U\|_{\mathscr V}.
       \quad}                                                        \tag{1}
$$

特别若 $\mathfrak T U=0$ 于 $\mathbf1_S\mu_1$，则 $U=0$ 于 $\mathbf1_S\mu_2$。正、负两种序也可检出，例如 $\mathfrak T U\ge0$ 于 $S$ 已使 $U\ge0$ 于 $S$。量词均为任意实际切线及任意 $U\in\mathscr V$。同一证明把右端的范数换成 $S\times S$ 内的跳能量平方根。

令 $I=\iint_{S^2} k|U_y-U_z|^2 M_y M_z$，$I_Q$ 如[强迹 (4)](trace.md)。可取一个依赖 $S,\epsilon$ 的随机变量 $Y\ge1$，每阶正矩一致，使所有用到的小网格片 $P$ 同时满足

$$
     Z_{1,P}+Z_{2,P}+Z_{1,P}^{-1}+Z_{2,P}^{-1}
                                      \le Y\,s_P^{-\epsilon_0} .
$$

这里 $s_P$ 是边长，$\epsilon_0>0$ 稍后取充分小。确实每档片数至多 $C_S s_P^{-2}$，用[强迹 (3)](trace.md)的任意高矩在一切档求和即可。先比较 $U$ 与 $\mathcal P_sU$。逐片方差公式及该稿 (3) 给

$$
      \int_Q|U-U_Q|^2dM
                     \le C\,\frac{a_Q^2}{M(Q)} I_Q
                     \le C Y s^{1-\epsilon_0} I_Q.
$$

相加即够。再固定 $Q\in\mathcal Q_s$。在 $Q$ 的边长 $l\le s$ 的子网格上，有至多 $C(s/l)^2$ 片。将[强迹 (4)](trace.md)在该子网格求和，用位置 Cauchy 和 $\sum_{P\subset Q:\,s_P=l} I_P\le I_Q$，得到

$$
  \int_Q|\mathcal P_{l/2}U-\mathcal P_l U|dM_1
             \le C Y^C l^{-C\epsilon_0} s l g(l) \sqrt{I_Q}.
$$

取 $\epsilon_0$ 使 $C\epsilon_0<1-\beta$。从 $l=s$ 向小档求和，得到
$$
    \int_Q|\mathfrak T U-U_Q| dM_1
                \le C Y^C s^{-C\epsilon_0} s^2g(s)\sqrt{I_Q}.
$$
求和对几乎每张面成立，用[强迹 (1)](trace.md)识别所得极限。乘 $\sqrt{M(Q)}/M_1(Q)\le C Y^C s^{-C\epsilon_0}s^{-3/2}/g(s)$，得到

$$
           \sqrt{M(Q)}|U_Q-U_s^*|_{Q}
                     \le C Y^C s^{1/2-C\epsilon_0}\sqrt{I_Q},
$$

其中 $|\cdot|_{Q}$ 指该常数在 $Q$ 上的绝对值。平方相加，缩小 $\epsilon_0$ 使总损失不超过 $\epsilon$。因 $\sqrt I$ 在 $L^2(\pi)$ 有上盖，用 $Y$ 的高矩得 (1)。该证明给几乎每一记录上的 $C Y^C s^{1/2-\epsilon}\sqrt I$ 上盖。局部零集与序结论由 $S_0$ 的穷尽得到。

## 对标量算子域的含义

对 $u\in\operatorname{Dom} A$，有

$$
 \boxed{\quad
   Du|_S=0
      \ \Longleftrightarrow\quad
   \mathcal T_u(f;P)=0\quad
    \text{对每个 } f\in C_c^\infty(S)
         \text{ 及每个原始面磁多项式 }P .
       \quad}                                                        \tag{2}
$$

事实上 (5) 的记录密度 $\int f\mathfrak T(Du)dM_1$ 属于 $L^q(\pi)$，$1<q<2$。原始面磁多项式在任一有限 $L^{q'}$ 中稠密，可用固定有限组磁坐标的指数函数及其 Taylor 逼近，再穷尽坐标。Wick 上盖使级数在每个所需空间绝对可和。故全体配对为零使该密度几乎处处为零。用可数稠密位置权和 (1) 即得逆向。正向由迹定义直接成立。

还有单边版本。对所有 $f\ge0$、$P$ 任意实面磁多项式，若 $\mathcal T_u(f;P^2)\ge0$，则 $Du\ge0$ 于 $S$，反向也成立。确实对有界非负面函数的平方根作 $L^{2q'}$ 逼近，然后对可数稠密的非负位置权和前段同理。此处 $\mathcal T_u$ 全部由[单插槽反演 (1)](slot.md)的有限和给出，无须读取某个特定版本的条件梯度。

若另用本端[条件谱隙 (7)](../exterior/gap.md)，在方片 $S$ 上 (2) 等价于 $u$ 只读方片以外的真面资料。由零梯度得到外可测性直接用该谱隙。反之以 $f$ 支撑外的有界 $J$ 逼近 $u$，按 03 [混合分部 (1)](../../20261211-ising-c4-03-even-channel/boundary.md)右侧两份空和，有 $\langle u,L_f u_H\rangle=0$。将 $H$ 换成任意有界正高度紧支预测，得到 $D u$ 在固定位置权乘预测梯度方向的零配对。要得逐记录结论，还可将左边改为 $\langle u,\delta(f b D u_H)\rangle$，$b$ 为任意有界正高度紧支预测。03 式中 $P=b$ 的梯度项恰好抵消乘积法则中的另一项，因此同样为零。固定参考 $D u_H=1$，这些测试已在 $L^2(\mathbf1_S\mu_2)$ 稠密，故 $Du|_S=0$。

# 秩二无限 flop 端的墙体积与 Chern 交数

2026-12-11，atlas-56。本次推导以 [Frobenius 判据](birational.md#criterion) 为输入。归一化后的估计允许墙 Chern 交数无界。下面先给不含行列式的结果，再证明带局部量的较强版本。尚待独立复核。

## 结论

取[题定](../../../problem.md)的 Picard 数二的三维簇。假设存在一条有序无限端，由相邻的、两两不同的带标记 ample 室组成，每堵内部公共墙对应实际 flop。在同一个整除子格上，记 $X_i$ 的室为 $(w_i,w_{i+1})$，$w_i$ 为正向原始整墙向量。可以丢掉一个初段，使所用的墙都是内部公共墙。记 $F_i$ 为 $X_i$ 的三次交数，$c_i=c_2(X_i)\cdot(-)$。设

$$
 t_i=c_i(w_i),\qquad v_i=F_i(w_i),\qquad T_i=\max(t_i,t_{i+1}).
$$

在墙两侧的模型上计算 $t_i,v_i$ 结果相同，均为正整数。墙类大且 nef，故 $v_i>0$；$t_i$ 的正性见下文。

**定理。** 在上述无限端上有

$$
 \liminf_{i\to\infty}\frac{v_{i+1}}{t_{i+1}^3 T_i}<\infty .                 \tag{1}
$$

特别地，某一无限子列上 $v_{i+1}=O(T_i^4)$。若一端满足 $t_i=O(1)$ 或更一般地 $t_{i+1}^3 T_i\le C(1+v_{i+1})^{1-\epsilon}$，其中 $C>0,\ 0<\epsilon<1$ 固定，则该双有理类的全部光滑射影极小模型只有有限个通常同构类。若有无限多个通常同构类，任一无限端都必须有 $v_i\to\infty$，且沿某一无限子列有 $T_i\ge c\,v_{i+1}^{1/4}$，其中 $c>0$ 可依赖此端。

最后的有限性推论用 [birational.md 的有界墙体积论证](birational.md#bounded-chern-degree-on-an-infinite-rank-two-tail)。具体地，若一子列有界，则 nef-big Cartier 体积的有界性给出代数有界族，故在这条子列的每个模型上能选立方一致有界的 ample 整类。[Szendrői, Corollary 4.4](https://people.maths.ox.ac.uk/szendroi/finite_JLMS.pdf#page=10) 限制这些模型为有限个通常同构类，于是一个模型在无限多标记下重现。复合两个同向的标记变换，得到在射影化可动区间上非恒等、保向、移动一个室到另一个室的双有理自同构。它固定两端，内部无不动点。其平移一个紧基本区间的所有像覆盖整个开区间，由 [Kawamata, Theorem 2.6](https://arxiv.org/pdf/alg-geom/9701006#page=8) 在 big 部分的局部有限性可得两端全部室只有有限个通常同构类。

## 归一化

定向使 $d_i=\det(w_i,w_{i+1})>0$，行列式取整格的幺模归一化，令 $\beta_i(E)=\det(E,w_{i+1})$。沿用 [birational.md 的 flop 公式与曲线事实](birational.md#application-to-the-formal-fan)，也参看 [Xu, Appendix C.5](https://arxiv.org/html/2611.30618v1)。取 $a_i,b_i$ 满足

$$
 F_{i+1}-F_i=-a_i\beta_i^3,\qquad
 c_{i+1}-c_i=2b_i\beta_i,\qquad
 1\le a_i\le b_i^3,\qquad b_i\in\mathbf Z_{>0}.                    \tag{2}
$$

前向收缩有光滑有理分量 $C_i$，其数值泛函为 $m_i\beta_i$，$1\le m_i\le b_i$。$c_i$ 非负于整条端的锥上，因每个室上自身的 $c$ 非负，移向别的模型时按 (2) 其在这个室上的值只会增加。它不能恒零，否则 $c_{i+1}$ 在下一室内为负。内部墙因此有 $t_i>0$。

取 $X_0$ 上固定 ample 整类 $H$，令 $\alpha$ 为前向极限射线上的向量，$\det(H,\alpha)=1$。对 $i\ge1$ 写

$$
 w_i=g_iH+h_i\alpha,\qquad g_i,h_i>0 .
$$

$h_i=\det(H,w_i)$ 为正整数，$g_i/h_i$ 严格下降至零。由 (2)，

$$
 c_i(H)=c_0(H)+2\sum_{k<i} b_k h_{k+1}\to\infty,\qquad
 0<2b_i g_{i+1}\le c_i(\alpha)\le c_0(\alpha).                  \tag{3}
$$

今后只用 $i\ge1$。取随室变化的基

$$
 p_i=g_i/t_i,\quad q_i=h_{i+1}/t_{i+1},\quad
 Z_i=p_i H,\quad V_i=q_i\alpha,\quad \ell_i=p_iq_i.
$$

因为 $t_i,t_{i+1}$ 都可用 $c_i$ 计算，且 $c_i(H),c_i(\alpha)>0$，有

$$
 \frac{w_i}{t_i}=Z_i+r_iV_i,\qquad
 \frac{w_{i+1}}{t_{i+1}}=e_iZ_i+V_i,\qquad
 r_i=\frac{h_i/t_i}{q_i},\quad e_i=\frac{g_{i+1}/t_{i+1}}{p_i},
 \qquad 0<r_i,e_i<1.
$$

特别地 $0<c_i(Z_i),c_i(V_i)\le1$，$p_i\to0$。另有

$$
 d_i=t_it_{i+1}\ell_i(1-r_i e_i),\qquad
 2b_i t_{i+1}\ell_i e_i=2b_i q_i g_{i+1}\le1,\qquad
 e_i b_i d_i/t_i\le1/2 .                                      \tag{4}
$$

定义

$$
 \tau_i=\min(t_i,t_{i+1}),\qquad
 K_i^*=\min\left(T_i,\ \max\left(\frac{T_i}{\tau_i},
                  \frac{d_i}{1-r_i e_i}\right)\right),\qquad
 P_i=\max_{0\le k\le i} b_k t_{k+1}.
$$

这里 $1\le K_i^*\le T_i$。下文证明更强的逐室估计

$$
 \frac{v_{i+1}}{t_{i+1}^3}
   =O\left(K_i^*+\frac{P_i}{b_i t_{i+1}}\right).               \tag{5}
$$

若 $P_i$ 无界，取 $P_i=b_i t_{i+1}$ 的创纪录子列即可得到 (1)。若 $P_i$ 有界，分母至少为一，(1) 也成立。例如相邻 $t_i$ 的比及其倒数、$d_i$ 和 $(1-r_i e_i)^{-1}$ 都有界时，(5) 在某一无限子列上给出 $v_{i+1}=O(t_{i+1}^3)$，即便 $t_i$ 本身未设上界。

## 三次型

用 $F_i$ 兼记对称三线性形式。$F_i(Z_i)$ 一致有界，因为

$$
 F_i(Z_i)=p_i^3\left(F_0(H)-\sum_{k<i}a_k h_{k+1}^3\right),
 \qquad p_i\sum_{k<i} b_k h_{k+1}\le1/2 .
$$

前向极限 $\alpha$ 的体积为零，否则违背 big 部分的局部有限性。对后面任一室上的 nef 类 $u$，沿从 $i$ 到该室的墙求和，得

$$
 0\le\operatorname{vol}(u)-F_i(u)
 =\sum_k a_k(-\beta_k(u))^3
 \le\left(\sum_k b_k(-\beta_k(u))\right)^3
 \le(c_i(u)/2)^3.
$$

故先固定 $i$，再令 $u\to V_i$，得 $-1/8\le F_i(V_i)\le0$。

另一项利用 $2b_k g_{k+1}\le c_k(\alpha)\le t_{k+1}/h_{k+1}$。由 (2)、(3)，

$$
\begin{aligned}
 |F_i(Z_i,Z_i,V_i)|
 &\le p_i^2 q_i\left(|F_0(H,H,\alpha)|
            +\sum_{k<i}a_k h_{k+1}^2 g_{k+1}\right)\\
 &\le p_i\ell_i\left(O(1)+\tfrac12 P_i\sum_{k<i}b_k h_{k+1}\right)
   =O(\ell_i P_i).
\end{aligned}                                                  \tag{6}
$$

若 (5) 不成立，取一条子列，左边除以右边括号内的量趋于无穷。由 (4)、(6)，

$$
 e_i^2 |F_i(Z_i,Z_i,V_i)|=O(P_i/(b_i t_{i+1})).
$$

展开 $F_i(e_i Z_i+V_i)=v_{i+1}/t_{i+1}^3$。除 $3e_i F_i(Z_i,V_i,V_i)$ 外的三项之和为 $o(v_{i+1}/t_{i+1}^3)$。因而在该子列充分大的指标上有

$$
 s_i=3F_i(Z_i,V_i,V_i)>0,\qquad
 \frac{s_i e_i}{K_i^*+P_i/(b_i t_{i+1})}\longrightarrow\infty .
$$

此时 $s_i\to\infty$，且 $\ell_i P_i/s_i\le P_i/(2b_i t_{i+1}e_i s_i)\to0$。以 $yZ_i+xV_i$ 为坐标，得系数收敛

$$
 s_i^{-1}F_i\longrightarrow x^2 y .                            \tag{7}
$$

## 两侧测试与格点

仍在上述子列上，坐标范数取 $\|(y,x)\|_\infty$。对每个固定 $i$，有测试泛函的射线任意接近 $y$。事实上取 $J$ 为 $X_i$ 上 ample 类，$f(t)=\operatorname{vol}(V_i+tJ)$。小正 $t$ 时 $f>0$ 且 $f(0)=0$。在各室内部 $f$ 为相应模型上的立方。若 $f'/f$ 在靠近零处所有室内有统一上界，逐段积分将使 $\log f$ 有下界，因为每个远离零的紧子区间只遇到有限多个室。这与 $f(t)\to0$ 矛盾。故沿某列 $t\downarrow0$，$f'/f\to+\infty$。令 $L$ 为相应模型上的 $V_i+tJ$ 的平方泛函，得

$$
 L(V_i)/L(J)=3f/f'-t\longrightarrow0 .
$$

$L(J)>0$，而 $J$ 在 $Z_i$ 上的坐标为正，故 $L/L(J)$ 趋于正倍的 $y$。用该模型上的有理 ample 类逼近并清分母即可。对每个 $i$ 需要的测试数有限，逼近精度允许随 $i$ 变化。

选定初始测试 $F_0(H,H,-)$。它在 $(Z_i,V_i)$ 上的两分量之比为

$$
 \frac{p_iF_0(H)}{q_iF_0(H,H,\alpha)}
 \ <\ \frac{p_i c_i(H)}{q_i c_i(\alpha)}
 =\frac{c_i(Z_i)}{c_i(V_i)}
$$

对充分大 $i$ 成立。这里用 (3) 和 $F_0(H,H,\alpha)>0$。后者由 $H$ ample、$\alpha$ 非零伪有效得出，若为零，取基向量 $B$ 和充分小的 $\epsilon>0$，则 $H(H\pm\epsilon B)\alpha\ge0$ 迫使 $HB\alpha=0$，与 Hodge 指标定理矛盾。因而可取前向测试充分接近 $y$，既使其射线趋于 $y$，又使 $c_i$ 严格位于它和初始测试张成的锥内。

令 $\mathcal K_i$ 为这些测试非负的锥，允许再加测试。任意非零整点 $E\in\mathcal K_i$ 满足 $c_i(E)\ge1$，故 $\|E\|_\infty\ge1/2$。另取 $w_i,w_{i+1}$ 中对应 $\tau_i$ 的一个 $w$。若 $E$ 与之共线，则由原始性 $\|E\|_\infty\ge\tau_i$。否则

$$
 1\le |\det(E,w)|\le 2\ell_i\tau_i\|E\|_\infty .
$$

以 (4) 代入 $T_i\tau_i\ell_i=d_i/(1-r_i e_i)$，两种下界合并为

$$
 \|E\|_\infty\ \ge\ \frac{T_i}{2K_i^*}.                         \tag{8}
$$

## 施用 Frobenius 判据

令 $a=\lceil T_i/t_i\rceil$，$a'=\lceil T_i/t_{i+1}\rceil$，取

$$
 A_i=U_{1,i}=10(a w_i+a'w_{i+1}),\qquad
 U_{2,i}=10(a w_i+2a'w_{i+1}).
$$

它们独立且 very ample，使用 [Wilson, §1 所引 Oguiso–Peternell 倍数](https://arxiv.org/html/1706.01268v8#S1)。$A_i/T_i$ 与 $U_{2,i}/T_i$ 各坐标介于 $10$ 与 $60$ 之间。传到子列使二者各自收敛，记 $A_i/T_i\to A_\infty$，$R_i=8A_i+U_{1,i}+U_{2,i}$。由 (4)，

$$
 M_i=1+c_i(A_i)+A_i C_i
 \le 1+O(T_i)+O(T_i b_i d_i/t_i)=O(T_i/e_i).
$$

取充分小的固定 $\delta>0$，令 $D_i=\delta V_i-\epsilon_i Z_i$，其中 $0<\epsilon_i=o(1/s_i)$。由于前向测试可任意接近 $y$，有额外测试严格负于 $D_i$。并且 $D_i C_i<0$。由纯立方界和 (7)，

$$
 c_i(D_i)-F_i(D_i)/2-|c_3(X_i)|/2
 \le \delta+\delta^3/16+o(1)<1/64.                             \tag{9}
$$

将 $A_i^2$ 加入测试。用 (7) 中极限三次型的极化，$A_\infty^2(-)$ 的 $y,x$ 系数比是 $x(A_\infty)/(2y(A_\infty))$，$A_\infty V(-)$ 的该比是其两倍，其中 $V=(0,1)$。故后者严格落在前者与 $y$ 张成的锥内。且 $A_\infty^2 V>0$，$A_\infty V^2>0$。因此取足够小的固定 $\theta_0\in(0,1/4)$，对全部 $0\le t\le\theta_i=\theta_0/T_i$，设 $P_{i,t}=D_i-tR_i$，有

$$
 A_i^2P_{i,t}>0,\quad A_iP_{i,t}^2\ge c T_i s_i,\quad
 A_iP_{i,t} E\ge c T_i s_i\|E\|_\infty \quad(E\in\mathcal K_i)
$$

且这些线性泛函属于 $\operatorname{int}\mathcal K_i^\vee$，在 $\mathcal K_i$ 上两两相差至多因子二。确实，除以 $T_i s_i$ 的线性泛函在 $\theta_0$ 足够小时一致接近 $\delta A_\infty V(-)$，后者在两项极限测试非负的单位向量集上有严格正的最小值。增加初始测试只缩小这个集合。

由 $s_i e_i/K_i^*\to\infty$ 及 (8)，有 $A_i P_{i,t}^2/M_i\to\infty$，且对全部非零整点 $E\in\mathcal K_i$，

$$
 \frac{\theta_i A_i P_{i,t}E}{M_i}
 \ \ge\ c'\frac{s_i e_i}{K_i^*}\ \longrightarrow\infty .
$$

这给出 [Frobenius 判据](birational.md#criterion) 的全部前提，与 (9) 矛盾。判据中每次先固定一个 $i$，再取特征趋于无穷的约化，不需不同模型上的一致大素数。于是 (5) 及 (1) 成立。

## 边界

以上只对具有实际无限 flop 端的光滑射影秩二模型给出迫使某些墙的 Chern 交数增长的条件。若 $t_i$ 随 $v_i$ 增长得足够快，(1) 与 (5) 均可在数值上允许体积逃逸。也没有从一个双有理类上模型有限推出全体双有理类有界。

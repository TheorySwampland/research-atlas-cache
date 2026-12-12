# 除去裸二点后，后验均值的空间导数也可局部化

取[单腿稿](../information/residual.md)及[近点稿](../information/cusp.md)的候选输入。记 $D_L=(-L,L)^3$，$M_L$ 是 $Y=W+\sqrt t X$ 在 $D_L$ 的真后验均值。令 $K$ 为裸二点，$J=\chi K$，$A=\sqrt t\,Y(J)$ 表示相应平移卷积，$R_L=M_L-A$。$t$ 位于给定紧正区间。

## 梯度比较

对固定有界开立方 $Q$、$L$ 充分大且 $L\le L'\le 2L$，对任意 $j$ 有
$$
         \|R_L-R_{L'}\|_{L^2(\mathrm{真报告};H^1(Q))}
                        \le C_{Q,j} L^{-j}.                       \tag{1}
$$
本节不要求尺度律。两份报告由同一真信号和噪声给出。下面的分隔面插入取自 t13t [局部导数 (2)–(3)](../../20261211-conformal-locality/stress/local.md)，要估的核改为本端[单腿 (2)](../information/residual.md) 的 $B_n$。

取边长 $b$ 的小盒 $U$，$x$ 在同心半盒 $U_0$，以 $\pi$ 表示 $D_{L'}\setminus U$ 的真报告边际。比较分别给定 $D_L\setminus U$ 和 $D_{L'}\setminus U$ 报告后的条件矩 $m_I^{(1)},m_I^{(2)}$。先在原格操作，固定一张距 $U$ 至少一、包含 $U$ 的小立方分隔面 $S$，半宽可取三。给定 $S$ 自旋 $\xi$ 后，内区条件核共同，因为差别只在 $D_L$ 外。两份 $S$ 的后验律记为 $\nu_i$，由 [t13s 错配屏蔽 (3)](../../20261211-tangent-uniqueness/box/mismatch.md) 用 $D_L$ 内的固定比例厚壳得
$$
    |d\nu_2/d\nu_1-1|\le C\delta_L,\qquad
     0\le\delta_L\le C,\qquad \|\delta_L\|_{L^q(\pi)}
                                     \le C_{q,j}L^{-j} .            \tag{2}
$$
这里 $q$ 任意固定有限，$\delta_L$ 只读厚壳，(2) 在格上先用真连续报告投影到格胞的单位信号方向。投影保留小盒密度二阶上盖，可略缩壳以容纳格胞误差。

记 $B_n^{(i)}$ 为对应给定外报告的单腿剩余核。固定图样的核记为 $B_n^\xi$。由于减去的 $K$ 与条件无关，$B_n$ 对所有条件矩的组合是线性的，有
$$
 B_n^{(2)}-B_n^{(1)}
       =\int (d\nu_2/d\nu_1-1) B_n^\xi\,d\nu_1 .                  \tag{3}
$$
对 $x$ 作中心差分时同一式成立。$S$ 不随 $x$ 移动。每个固定 $\xi$ 的条件矩在 $U$ 内满足同稿用到的 [t13t 碰撞 (1)、(5)](../../20261211-conformal-locality/field/collision.md) 及其非孤立三点段。改变固定面图样对任一 $z\in U$ 的均值影响为 $O(1)$，由实场差比较、正臂与距离至少一得到。故碰撞稿的随机因子 $m_i$ 一律可换成第一后验均值的绝对值加常数，仍满足该稿 (6)。最近距离因子独立于图样。于是对 (3) 先积分 $\xi$，再对 $\delta_L$ 用 Hölder，得到任一固定 $l\ge2$ 下
$$
 \begin{split}
 \big\|\|B_n^{(2)}-B_n^{(1)}\|_{H^1_x(U_0;L^2(U^n))}\big\|_{L^l(\pi)}
 &\le C_{l,j} L^{-j} C_l^{n+1}\sqrt{(n+1)!}
                     \,b^{(3/2-\beta)(n+1)-1},\\
 \big\|\|m_n^{(2)}-m_n^{(1)}\|_{L^2(U^n)}\big\|_{L^l(\pi)}
 &\le C_{l,j} L^{-j} C_l^n\sqrt{n!}\,b^{(3/2-\beta)n}.             \tag{4}
 \end{split}
$$
第二式的 $m_n$ 是无额外腿的 $n$ 点矩。说明第一式的常数。单腿的孤立对先用 $d^{-1}s^{-2\beta}$ 的中心化界，其余减项用同稿的第三点限制。平方积分依次作近对、余腿，余腿用碰撞稿 (7) 取 $2l$，而 $\delta_L$ 用 $2l$。任意幂代价只取一次，$C_l$ 与 $j$ 无关。原格的差商估计先限在分离紧集。固定 $n,L,L'$ 后，给定外报告的两个条件矩由[t13t 混沌 (5)](../../20261211-conformal-locality/field/base.md) 在 $\pi$ 下依测度识别。弱下半连续及碰撞截断，如[单腿稿](../information/residual.md)所述，给出连续式 (4)。不用让 (2) 中的原格面记录取极限。

令 $P_i$ 为给定各自外报告后 $U$ 的条件密度，令
$$
       F_i(x)=\sum_{n\ge0}\frac{t^{n/2}}{n!} I_n(B_n^{(i)}(x,\cdot)).
$$
在 $\pi\otimes\gamma_U$ 下用 (4) 及 Hermite 超压缩，先固定 $l=16$ 再把 $b$ 取得充分小，得到 $\|P_2-P_1\|_{16}+\|F_2-F_1\|_{16;H^1(U_0)}=O_j(L^{-j})$。单项的相应范数及 $\|1/P_i\|_{16}$ 一致有界。负矩用[t13t 条件密度 (5)](../../20261211-conformal-locality/field/density.md) 末节，指数 $8$ 改为 $16$ 时把指数鞅参数改为 $-32$，余下需要的固定指数矩可由再缩小 $b$ 支付。两项分别只需对应的外报告边际。真联合律对 $\pi\otimes\gamma_U$ 的密度为 $P_2$。因 $P_i$ 与 $x$ 无关，
$$
 \frac{F_2}{P_2}-\frac{F_1}{P_1}
   =\frac{F_2-F_1}{P_2}+\frac{F_1(P_1-P_2)}{P_1 P_2}
$$
在真联合律下的 $L^2(H^1(U_0))$ 范数由 Hölder 为 $O_j(L^{-j})$。最后由[单腿 (3)](../information/residual.md) 还需减去 $t\int_U K(x-z)(M_{L'}-M_L)(z)dz$。核及一阶导数均局部可积，用 [完整壳](../information/input.md#完整观测壳) 和 Young 即得同样的界。两侧从 $\mathbf1_U K$ 改为 $J$ 的差项完全相消。有限覆盖 $Q$ 得 (1)。

## 两次连续可微

现在取[近点稿](../information/cusp.md)的全部假设，特别是齐次场与恰三次的外响应。则 $D_t\in C^2(\mathbb R^3)$，且某个实数 $d_t$ 使
$$
 \boxed{\begin{aligned}
           D_t(v)&=d_t|v|^2+o(|v|^2),\\
           V_t(v)&=c_H|v|^p-d_t|v|^2+o(|v|^2),
                    \qquad p=3-2\Delta\in(3/2,2).
 \end{aligned}}                                                    \tag{5}
$$
特别地 $V_t-h$ 两次连续可微。这里未证明 $V_t$ 自身二阶可微。

取 $\psi\in C_c^\infty$ 且积分一，在任意给定紧的 $v$ 区间上令
$$
          T_L(v)=H\int \psi(x)R_L(x)R_L(x+v)dx .
$$
对固定 $L$ 足够大，$T_L$ 有连续二阶导数。事实上
$$
 \partial_i\partial_j T_L(v)=
   -H\int \partial_i(\psi R_L)(x)\,\partial_j R_L(x+v)dx             \tag{6}
$$
在分布意义下由分部积分得到，右端由局部 $L^2$ 平移连续性为连续函数。计算 $H$ 用固定大盒的有界密度，与 $x,v$ 无关。比较相邻盒时由 (1)、[单腿 (1)](../information/residual.md) 及 Cauchy，(6) 及零、一阶式在所取紧集的差至多 $C_j A_H L^{3-j}$，$A_H$ 是三次局域常数。倍宽求和得 $T_L\to T$ 在任意紧集的 $C^2$ 范数成立。

局部极限平移不变，$\psi$ 与单位立方给相同单位体积值，见[原函数稿](../information/primitive.md#外层缓冲与体积极限)。由[近点 (3)](../information/cusp.md) 得
$$
          D_t=T+2t J*h-t^2 J*J*h,\qquad h(v)=c_H|v|^p .
$$
$J$ 有紧支撑且平方可积，$\partial_i\partial_jh$ 局部平方可积，故两卷积均属 $C^2$。$D_t(0)=0$ 由[原函数 (2)](../information/primitive.md)，正交不变性给 (5)，其中 $d_t=\Delta_v D_t(0)/6$，$\Delta_v$ 表空间 Laplace 算子。缩放 $D_t(v)=r^p D_{tr^p}(v/r)$，故 $d_t=t^{2/p-1}d_1$。这一步只是给出余项的精确二阶形式，未由有号平方的消失推出无符号正性。

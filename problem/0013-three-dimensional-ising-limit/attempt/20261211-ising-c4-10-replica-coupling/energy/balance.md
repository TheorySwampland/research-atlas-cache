# 三个平均严格为一且两种总梯度方差趋零的单面判据

**结论与输入。** 沿用[单面局部系数](plane.md)、[总梯度的乘法](moment.md)及主端[首次退出步骤](../plane/ratio.md#退出段只需一个负向聚点固定)。最后一步另依赖 07 端的局部长度估计与本端[退出稿](../hinge/exit.md)，均保留候选核验状态。以下不假定任一实际切线已有尺度律。

令 $\mathcal K$ 为高斯体窗方差一的实际切线紧集。每个 $X\in\mathcal K$ 都按自己的面迹定义 $p,d,u,b,J_V,\pi_{i,X}$，其中 $i=0,1$ 是普通律和贴面磁标。$\mathcal V$ 沿用主端的非负组合和全实递增奇多项式复合类。定义
$$
 \mathcal E_X(V)= E_{0,X}(J_V-1)^2+E_{1,X}(J_V-1)^2 .
$$
则下列条件与 Comparator C 等价，
$$
 \boxed{\quad
 \forall X\in\mathcal K\ \exists\,\epsilon_X>0,\ C_X<\infty
    \quad
    b_X(V)\le C_X
    \quad\text{若 }V\in\mathcal V,\quad p_X(V)=d_X(V)=u_X(V)=1,\quad
                    \mathcal E_X(V)<\epsilon_X .
 \quad}                                                            \tag{1}
$$
只要求同一枚切线内部的一侧上界。可再要求读数及空间梯度任意接近同一个正线性窗，见 (6)。尚未证明这些上界。

## 闭包上的复合

记 $\mathscr T_X$ 为[总梯度稿 (1)](moment.md)的五元组取遍 $V\in\mathcal V,\ p_X(V)>0$ 后在 $\mathbb R^5$ 的闭包。写
$$
            A=(r,q,\beta,m_1,m_0),
  \qquad (1,1,0,1,1)\in\mathscr T_X .
$$
后一个点来自任一质量一的非负线性窗。沿主端的对数尺度轨道 $T_sX$，$\mathscr T_X$ 不变。具体地，若 $Z=X(t\cdot)/a$，其中 $a$ 为该伸缩的正单位，则把 $Z$ 上的 $V(W)$ 换成 $X$ 上的 $a V(W(t\cdot)/a)$。$p,d,u,b$ 均不变。位置梯度只需将窗换成 $t^{-2}g(\cdot/t)$，故平移后的总梯度换元后也有相同分布，标记的单位抵消见[总梯度稿](moment.md)。

以 $\alpha(X),\omega(X)$ 表 $s$ 趋于负、正无穷的聚点集。按[复合式 (2)](moment.md)的顺序，
$$
 \boxed{\begin{array}{ll}
  \mathscr T_X\star\mathscr T_P\subset\mathscr T_X,& P\in\alpha(X),\\
  \mathscr T_Z\star\mathscr T_X\subset\mathscr T_X,& Z\in\omega(X).
 \end{array}}                                                      \tag{2}
$$
第一行以 $X$ 为宏观律，选微观宽度使重标后趋于 $P$。第二行取 $s_j\to\infty$ 使 $T_{s_j}X\to Z$，以 $T_{s_j}X$ 为宏观律、$h_j=e^{-s_j}$ 为微观宽度，故微观律恰为 $X$。此时使用轨道不变性。先对给定的两枚固定读数作复合，再分别逼近闭包中的点。所以 (2) 不使用任何次数上的一致误差估计。

## 三个平均的精确校准

若 $(1,1,B,1,1)\in\mathscr T_X$，则有一列 $\mathcal V$ 读数满足
$$
       p=d=u=1,\qquad \mathcal E_X(V_j)\to0,\qquad b_X(V_j)\to B.   \tag{3}
$$
先取逼近列并除以各自的 $p$，使 $p=1$。由[递增读数的局部校准](plane.md#局部精确校准)，在 $X$ 中固定四枚 $p=1$ 的递增读数，其 $(d,u)$ 分别为 $(1\pm a,1),(1,1\pm a)$，$a>0$ 固定很小。新读数取原读数和这四枚的凸组合。具体地，若当前偏差为 $(x,y)$，给原读数权 $1/(1+(|x|+|y|)/a)$，给两个相反方向的模板分别配上该权乘 $|x|/a,|y|/a$。这样 $p,d,u$ 恰为一。模板总权趋零，故不改变 $b$ 的极限，也不改变两种总梯度的强二次极限，因为 $J$ 对读数线性。

## 非固定聚点与固定点的两种运算

若 $Y$ 没有尺度律，则由[四系数独立性](plane.md#局部精确校准)，对充分小 $\epsilon>0$ 有一条读数曲线，给
$$
       A_\epsilon=(1,1,\epsilon,1+O(\epsilon^2),1+O(\epsilon^2))
                          \in\mathscr T_Y .                         \tag{4}
$$
事实上起始是质量一线性窗，$J\equiv1$，系数改变 $O(\epsilon)$，故在两种固定测度下 $J-1$ 的二范数均为 $O(\epsilon)$。因两个均值一直为一，二次矩之差是方差。

现在若 $Y\in\alpha(X)\cup\omega(X)$，由 (2) 反复在恒等元的相应一侧乘 $A_\epsilon$，得到 $\mathscr T_X$ 中的 $n$ 次乘积。取 $\epsilon=B/n$，固定任意 $B>0$，二次矩乘积为 $1+O_B(1/n)$，速度恰为 $B$。送 $n\to\infty$ 得 $(1,1,B,1,1)\in\mathscr T_X$。若 (1) 在 $X$ 上成立，(3) 排除这个情形。故 $X$ 的正向与负向聚点全部是固定点。

若 $P$ 是维数 $\Delta_P$ 的固定点，则对任意 $r,q>0$，
$$
              (r,q,\Delta_P(1-r),r^2,q^2)\in\mathscr T_P .
$$
在 $P$ 的三系数局部校准中取 $p=1,d=r^{1/n},u=q^{1/n}$，可在质量一线性读数的 $O_{r,q}(1/n)$ 邻域实现。$b=\Delta_P(1-d)$ 由[单面比例公式](../plane/charge.md)给出。二次矩为各自均值平方加 $O_{r,q}(n^{-2})$。固定点允许由 (2) 作 $n$ 次乘积，前两项及速度恰好相合，后二项送 $n\to\infty$ 即得。

## 一条非固定轨道必须严格升维

若 (1) 在 $X$ 上成立，取任意 $P\in\alpha(X),Z\in\omega(X)$。已知两者固定。若 $X$ 本身不固定，取 (4) 于 $X$。在其左侧乘 $Z$ 的 $(r,q)=(L,1)$ 固定点元，右侧乘 $P$ 的 $(r,q)=(1/L,1)$ 固定点元，$L>0$。由 (2) 得到 $\mathscr T_X$ 中的点
$$
  \left(1,1,\,
      \Delta_Z-\Delta_P+L(\epsilon+\Delta_P-\Delta_Z),\
         1+O(\epsilon^2),1+O(\epsilon^2)\right).
$$
二次矩中两个大、小因子恰好抵消，误差常数与 $L$ 无关。若 $\Delta_Z\le\Delta_P$，令
$$
                L=\frac{B+\Delta_P-\Delta_Z}{\epsilon+\Delta_P-\Delta_Z}
$$
对任意固定 $B>0$ 成立。再送 $\epsilon\downarrow0$，由 (3) 矛盾。因此
$$
             X\text{ 非固定}\quad\Longrightarrow\quad
          \Delta_P<\Delta_Z
                 \quad(P\in\alpha(X),\ Z\in\omega(X)).              \tag{5}
$$

若 (1) 对每条实际切线成立，则 (5) 可以直接代替主端[单向比值稿 (5)](../plane/ratio.md#一个负向固定点的约束)。明确地，取维数最大的固定点 $P$。若 C 失败，按所引首次退出与记忆比较，有一条非固定轨道的一枚负向固定聚点为 $P$。这与 (5) 矛盾。故只剩唯一归一化切线。按[量词归约](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/README.md)得到同一临界自由态、全正格距弱收敛和全部混合矩收敛，方差一保证非零，任何正归一化下的非零弱切线仅差正常数。反向若 C 成立，唯一切线为尺度固定点，$p=d$ 就给 $b=0$。这证明 (1) 的等价性。

## 还可以把读数限制到线性窗的邻域

任取一枚非负光滑紧支面概率窗 $g$，及一个含其支撑于内部的紧片 $K$。在 (1) 中还能增加以下要求。对每个允许的 $V$，存在 $t>0$，所用窗都支于 $tK$，且
$$
 \boxed{\quad
  \frac{\|V-D(g_t)\|_2}{a_X(t)}
    +t\sum_{i=0,1}\|\nabla V-g_t\|_{L^2(\mu_{i,X})}
                    <\epsilon_X,\qquad g_t(z)=t^{-2}g(z/t).
 \quad}                                                            \tag{6}
$$
$a_X(t)$ 是原体场伸缩的高斯体窗单位。此式始终与 $p=d=u=1$ 同时要求。为了使 $\mathcal E_X(V)$ 与 $b$ 也都能照原判据使用，说明如何在每次使用 (3) 时再满足 (6)。

在 $X$ 上取 (3) 中已经精确校准的模板 $V$，先固定它。取 $h\downarrow0$，以 $X_h=T_{-\log h}X$ 为宏观律，在它上面用[总梯度稿](moment.md)所定义的微观代入，微观律恰为 $X$，外读数取 $D(g)$。新读数是
$$
           U_h(W)=a\int g(y)V\big(W(y+h\cdot)/a\big)\,d^2y,
$$
其中 $a$ 为 $X_h$ 在宽度 $h$ 的高斯体窗标准差。它的 $p,d,u,b$ 精确等于原模板的四个数，因为这些泛函线性，且每个平移、相应伸缩与换单位后的模板都有相同四数。对 $b$，平移带来的两层额外反向平移不贡献导数，由 $\mathcal L_X$ 和普通律各自的平移不变性即得。故在固定 $h$ 下将积分换成任一总权为一的正 Riemann 和时，三项校准仍然精确成立。

按[主端复合逼近 (2)](../plane/compose.md)和[总梯度稿 (3)](moment.md)，
$$
 \|U_h-D(g)\|_2=o(1),\qquad
 \|\nabla U_h-g\|_{L^2(\mu_{i,X_h})}
       \le \|g\|_{L^2(d^2z)}
                 \big(E_{i,X}(J_V-1)^2\big)^{1/2}+o(1).
$$
在 (2) 的五元组中，外层为恒等元，故总梯度的二次矩也收敛到模板的二次矩。固定模板后可取 $X_h$ 收敛子列，或直接用切线紧集的一致性。支撑在 $h$ 充分小时留在 $K$ 内。先令模板列的总梯度方差趋零，每个模板各选充分小的 $h$ 及充分精确的有限正和。最后从 $X_h$ 拉回 $X$，$t=1/h$，面积梯度二范数按 $t^{-1}$ 缩放，所以得到 (6)。这就证明即使限定 (6)，(1) 的充分性仍然成立。

目前还未控制在这种递增小邻域内的 $b$。仅有每个给定次数的上界不能直接代入本判据，因为在 (4) 之后的复合次数没有固定上限。

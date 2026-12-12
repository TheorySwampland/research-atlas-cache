# 实盘内外任意一个角频的半径积分

本端 ising-c2-08，Lacia。固定[同一圆盘角频 (1)–(3)](circle.md)中的三维实际磁切线 $X$ 和外正则增广盘，保留其中全部候选前提。另取 02 [移动圆心 (1)][move]、[对数差 (5)][neighbor]，12 [逐格 (1)–(4)][cell]或本端[逐格总变差 (1)–(5)](angular.md)，以及[三对角主元 (1)–(8)](pivot.md)。本页处理任意单个移动角阶。半径取普通积分，不另假设半径可微，允许角频逐次指定。

## 结论

沿用[同一圆盘的角频 (1)](circle.md#同一圆周方向的两侧)，$A_{m,R}(q)$、$B_{m,R}(q)$ 分别为距心 $R\sqrt q$ 和 $R/\sqrt q$ 的内外两点，经相反的四分之一次模幂、同一角频投影并乘 $R q^{-m/2}$。取 $p,q\in(0,1)$，$A_u,B_u,C_u$ 为该稿的连续极限核。在 $m\to\infty$ 时写
$$
                    R=\sqrt{m/u},\qquad
                      0<u_1\le u\le u_2<\infty .
$$
则
$$
 \boxed{\begin{aligned}
  \int_{u_1}^{u_2}
    |\langle A_{m,R}(p),A_{m,R}(q)\rangle-A_u(p,q)|\,du &\to0,\\
  \int_{u_1}^{u_2}
    |\langle B_{m,R}(p),B_{m,R}(q)\rangle-B_u(p,q)|\,du &\to0 .
 \end{aligned}}                                                       \tag{1}
$$
混合项已有[单阶一致极限 (2)](circle.md#普通二点中的一份随机游走核)。内侧还允许 $p$ 或 $q$ 为零，此时按中心调和导数取值。尤其采用 02 的 $G_m(R)=K_X(R)\gamma_m(\sigma_{\log R}X)$，在该 $u$ 段
$$
   \boxed{\qquad
      \frac m u G_m\big(\sqrt{m/u}\big)
          \ \longrightarrow\
        \frac{2\sqrt\pi}{\sqrt u}\|e^{u h/2}v_{1/(4u)}\|^2
                           \qquad\text{于 } L^1(du).
          \qquad}                                                   \tag{2}
$$
$h=\Lambda^2$ 是真实内部长度平方，$v_t=J_X[e^{-tm^2}]$ 在指数中使用质量变量。结论不要求磁权或沿轨道回归。

## 径向函数和移盘

两侧分别记 $\nu=1,-1$，取
$$
 F_m(q,R)=
 \begin{cases}
      A_{m,R}(q)/R &(\nu=1),\\
      B_{m,R}(q)/R &(\nu=-1).
 \end{cases}
$$
取双变量点波 $b_R^\nu(P,Q)$，内侧用 12 [双变量 (2)][limit]，外侧用 t16w [外窗 (1)–(5)][outer]。相对圆心坐标为 $(-R(P+Q)/2,-\nu iR(P-Q)/2)$。按实角协变及全纯唯一性，投到第 $-m$ 角频所得向量分别是
$$
    P^m F_m(PQ,R),\qquad
    P^{-m}F_m(1/(PQ),R) .                                          \tag{3}
$$
内侧在双单位盘内使用，外侧先在 $\Re P,\Re Q>1$ 的实轴正点附近使用。实转角时内侧 $P=\sqrt q e^{-i\theta}$，外侧 $P=q^{-1/2}e^{i\theta}$，两侧 $Q=\bar P$。外侧仅在实角小弧用复公式，整圆上的公式由旋转协变给出，不假设整个外圆落在同一左楔。

设 $R=N e^s,\ M=N^2$，$s$ 和 $m/M$ 各在固定紧段，后者严格为正。把圆盘半径增至 $R'=R e^\epsilon$，旧物理点在新盘的参数为
$$
        P'=1-e^{-\epsilon}+e^{-\epsilon}P,\qquad
        Q'=1-e^{-\epsilon}+e^{-\epsilon}Q .
$$
在内侧，由图序，旧盘点波向新盘同点波有收缩。在外侧方向反转，新盘外同一点波向旧盘外点波有收缩。固定任意有限表的 $q$，在充分小的 $\epsilon>0$ 时这些外圆全在新盘外，所以可直接比较完整实角积分的 Gram 矩阵。角频傅里叶系数都按旧角投影，先对实际角度及半径取值。内侧 $q=0$ 也可由 02 的盘心导数取得。

对新盘的点波只微分参数部分，微分算子为 $\mathcal D=(1-P)\partial_P+(1-Q)\partial_Q$。在 (3) 上计算，记 $F'_m=\partial_q F_m$，
$$
 \begin{aligned}
 \mathcal D(P^m F_m(PQ))
    &=-P^m(mF_m+2qF'_m)
      +P^{m-1}(mF_m+qF'_m)+P^{m+1}F'_m,\\
 \mathcal D(P^{-m} F_m(1/(PQ)))
    &= P^{-m}(mF_m+2qF'_m)
      -P^{-m-1}(mF_m+qF'_m)-P^{-m+1}q^2 F'_m .
 \end{aligned}                                                       \tag{4}
$$
分别在 $q=PQ$ 和 $q=1/(PQ)$ 取值。使用这些公式取角频时，先在原实圆上作一阶变分。也可将实角方向导数用旋转协变、径向导数用小弧的解析延拓逐个求出。具体地，小弧上 (3) 的径向与角向导数在整实圆上按相同相位转动，$\mathcal D$ 的两个平移项只引入角频差一，因此 (4) 的各个投影系数在整实圆仍成立。二阶余项对固定有限半径带和固定有限角表是 $O(\epsilon^2)$，由内紧区域 Cauchy 界和转动各自的小弧给出。此步在每个固定 $N$ 先送 $\epsilon\downarrow0$，不需要二阶余项对 $m,N$ 一致。

先固定一个 $q$。设 $a_m=M\|F_m\|^2$，在 (4) 中把旧角对应的公因子 $q^{m/2}$ 除掉。由不同角频的正交性，Gram 收缩的差除以 $\epsilon$，按 $s$ 作分布极限，得到[主元稿 (1)](pivot.md#结论)的三对角正矩阵测度，
$$
 \begin{aligned}
   dL_{mm}&=(2m a_m+c_m)ds-\nu\,da_m,\qquad
   dL_{m-\nu,m}=-(m a_m+b_m)ds,\\
   c_m&=4qM\Re\langle F_m,F'_m\rangle,\\
   b_m&=M\left\{q\Re\langle F_m,F'_m\rangle+
        \omega_\nu(q)\Re\langle F_{m-\nu},F'_{m-\nu}\rangle\right\},
      \qquad \omega_+(q)=1,\quad\omega_-(q)=q^2 .
 \end{aligned}                                                       \tag{5}
$$
只取实部就够。这里 (4) 中的项起初都在新盘，自身的 Gram 元保持新旧两值之差，其他带有 $\epsilon$ 的系数按半径平移后与光滑权积分即可。Gram 元和径向导数均可测，例如固定小弧坐标先用图序，再作旋转、差商与积分。正分布为正测度且对角其余项局部可积，所以各 $a_m$ 局部有界变差。

为作极化，对任一固定复线性组合 $F_m=\sum_j z_j F_m(q_j,R)$ 同样有 (5)，只须将所有 $q F'_m$、$\omega_\nu(q) F'_m$ 分别按原系数求和。实圆上各项用各自的 $q_j^{-m/2}$ 归一，固定有限表上的同一个收缩允许这个步骤。

## 误差总量

对任一固定内段 $I\Subset(0,\infty)$ 有
$$
       \sum_{m/M\in I}\|F'_m(q,R)\|^2\le C                         \tag{6}
$$
在 $s$ 的紧段一致。确实，对固定 $t>0$，两侧分别取
$$
          (P,Q)=(e^{-t/R^2},q e^{t/R^2}),\qquad
          (P,Q)=(e^{t/R^2},q^{-1}e^{-t/R^2}).
$$
整份未投影的点波在每个所用 $q$ 的一个固定小复邻域一致有界。内侧由 12 [双圆盘 (3)][corner]，外侧由 t16w [切楔收缩 (3)][outer]，外侧邻域可取 $\Re(1/q)>1$，内侧包含 $q=0$ 的情形。故整波对 $q$ 的导数也有共同界。由 (3) 各角投影恰为 $e^{-tm/R^2}F_m$，权在所取角带有共同正下界。正交性给 (6)，亦给不带导数的同一界。

在 $m/M=u$、$R=N e^s$ 下，取相应连续核按选定有限表的二次型为 $K^\nu_w$，$w=m/R^2$。则
$$
                    a(u,s)=e^{-2s}K^\nu_{u e^{-2s}}
$$
是 $a_m$ 的带内 $L^1$ 极限。对固定 $s$ 由[逐格收敛 (4)–(5)](angular.md#实圆盘的三份核)，积分按上述总量支配。由此得[主元稿 (2)](pivot.md#结论)首式及 $a_m$ 的小段一致绝对连续性。对 (5) 其余误差在任意 $o(M)$ 个连续整数上用 Cauchy，一槽为相应 $\sum\int M\|F_m\|^2=o(M)$，另一槽由 (6) 为 $O(M)$。移一个角阶不影响估计。全带同理为 $O(M)$。故 (2) 余下条件均成立。这里未用每阶外波范数上盖。

由[主元稿 (3)](pivot.md#结论)，$a_m$ 在半径 $s$ 的各紧段按 $L^1$ 收敛，且对 $m/M$ 在正内紧段一致。任取正整数列 $m\to\infty$，令 $N=\sqrt m$，在结论中选这一枚 $m$，再用 $u=e^{-2s}$。极化即得 (1)–(2)。

## 只测一枚整数

写 $d_{m,R}(q)$ 是[逐阶夹角 (1)](alignment.md#按整数计数的测试)。对每个固定 $q\in(0,1)$，
$$
 \boxed{\quad
    \int_{u_1}^{u_2}
       \left|d_{m,\sqrt{m/u}}(q)-
          \left(1-\frac{C_u(q,q)^2}{A_u(q,q)B_u(q,q)}\right)\right|
            du\longrightarrow0 .
     \quad}                                                         \tag{7}
$$
只因 (1) 两份分母极限连续、严格为正，混合项有逐阶极限，且 $0\le d\le1$。因此在下列条件下，这枚 $X$ 已是整场伸缩固定点，
$$
 \begin{gathered}
   \text{有整数 }m_j\to\infty,\quad \epsilon_j\downarrow0,\quad
   0<u_1<u_2<\infty,\\
    \liminf_j
      \left|\{u\in[u_1,u_2]:d_{m_j,\sqrt{m_j/u}}(q)\le\epsilon_j\}\right|
                      >0 .
 \end{gathered}                                                       \tag{8}
$$
竖线为 Lebesgue 长度。确实[可变比例 (1)–(3)](proportion.md)使非固定时 (7) 中的连续极限只在离散集为零。取该紧段内全部零点的任意小开邻域，外部有正下界，和 (7) 矛盾。固定时反向由 (7) 得 (8)。$q$ 可预先任选。亦可只取一列预先指定的稀疏整数，如 $m_j=2^{2^j}$，此时仍是等价条件。

**限制**　半径积分的单频结论不能直接给一个任意移动的 $(m,R)$ 点值。尚未在实际模型上证明 (8) 的出现。

[move]: ../../20261211-ising-c4-02-entropy/front/move.md
[neighbor]: ../../20261211-ising-c4-02-entropy/front/neighbor.md
[cell]: ../../20261212-ising-12-scale-flow/cell.md
[limit]: ../../20261212-ising-12-scale-flow/limit.md
[outer]: ../../20261211-conformal-locality/disk/outer.md
[corner]: ../../20261212-ising-12-scale-flow/sphere/corner.md

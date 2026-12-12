# 磁荷熵的 Hessian 有统一的余迹幂界

ising-04，Lacia。沿用 [软场到硬钉 (1)–(3)](hard.md) 的题定三维最近邻临界原格、格胞常值场 $X_R$、$D=[0,1)^3$、归一磁荷 $Q_R$ 与候选输入。另用 09 [磁荷熵 (1)–(4)](../../20261211-ising-c4-09/coefficient/entropy.md) 与 [正算子 (2)–(5)](../../20261211-ising-c4-09/coefficient/kernel.md) 和 [格上严格偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)。下面首先在**原格**上证明，$0<a\le f\le b$，允许所有这样的可测实窗，无需共同的空间连续模。

## 算子与结论

定义
$$
  \begin{aligned}
    \mathcal E_R(f)&=\int_0^\infty
      \left[t\mathbf1_{t\le1}\int_D f-Q_R(tf)\right]\frac{dt}{t^2},\\
     A_t(u,v)&=-D^2 Q_R(tf)[u,v],\qquad
      K_f=D^2\mathcal E_R(f)=\int_0^\infty A_t\,dt .
  \end{aligned}
$$
这里 $D^2Q_R(tf)$ 对源本身微分。$K_f$ 视作 $L^2(D,dx)$ 上的积分算子，原格时只读格胞平均，不含 $f$ 乘子。$A_t$ 及 $K_f$ 都有非负核且半正定。注意与磁二点的记号区分。上述定义及正性按 09 稿，有限图时也可直接将 [鬼点投影](../riccati.md#有限图的单侧矩阵序) 用于正向增加至鬼点的一条边，再对远端磁化作一阶差商。具体地，磁方差对任一正磁源增量非增，正是各站磁化对有号窗的二阶导非正，送远并除以远二点即可。

令 $\Pi_l$ 是将 $D$ 等分为 $l^3$ 个小立方后在各小立方上取普通体积平均的正交投影。存在 $\rho>0$，一致于 $1\le l\le R$ 和上述全部 $f$，
$$
 \boxed{\begin{aligned}
       \operatorname{Tr}K_f
                &=2\int_0^\infty\!\int_D m_t(x)b_t(x)\,dx\,dt
                      \le C,\\
      \operatorname{Tr}((I-\Pi_l)K_f)&\le C l^{-\rho}.
 \end{aligned}}                                                     \tag{1}
$$
这里 $m_t$ 为 $tf$ 下的磁化，$b_t=DQ_R(tf)$ 为磁荷的一阶密度。在极限场中两式对每个 $l\ge1$ 成立。沿任何 $X_R\Rightarrow X$ 且 $f_R\stackrel{*}{\rightharpoonup} f$ 于 $L^\infty(D)$ 的列有
$$
                 \|K_{f_R}^{\,R}-K_f^{\,X}\|_{\rm tr}\longrightarrow0 .
                                                                    \tag{2}
$$
上下标指选用的格或切线，$\|\cdot\|_{\rm tr}$ 为迹范数。权重随格奇偶振荡时，(2) 直接用于不带乘子的 Hessian。

## 原格对角

令 $H_R$ 为 [软场稿 (3)](hard.md#远端的硬钉) 中固定外壳的有界远端代表。对任意 $x,y\in D$，
$$
 \begin{aligned}
    A_t(x,y)&=m_t(x)b_t(y)+m_t(y)b_t(x)-J_t(x,y),\\
    J_t(x,y)&=E_{tf}[(H_R-q(t))X_R(x)X_R(y)] .
 \end{aligned}                                                      \tag{3}
$$
对 $Q_R(tf)E e^{tX_R(f)}=E H_R e^{tX_R(f)}$ 作两次源导数即可。相同格胞上 $J_t=0$，因自旋平方确定。这给第一式，积分上盖及高强度尾 $C T^{\theta-\delta}$ 用 [软场稿 (2)](hard.md#估计)。这里 $A_t,K_f$ 均在原格投影上有限秩，迹就是常值核对角的积分。

## 逐环加入局部场

设 $B$ 为任一边长 $\epsilon=1/l$ 的小立方，允许不与原格格线对齐。定义
$$
           U_B=|B|^{-1}\int_B X_R,\qquad
           Z_B=U_B^2-E U_B^2 .
$$
下面对充分小的 $\epsilon$、$0\le t\le\epsilon^{-\nu}$ 证明，$\nu>0$ 取充分小，
$$
              |E_{tf}[(H_R-q(t)) Z_B]|
                                  \le C(1+t)^C\epsilon^\zeta          \tag{4}
$$
其中 $\zeta>0$ 与 $\nu$ 无关，右端的多项式次数也可在选 $\nu$ 前固定。

先在原零场，用 $B$ 的中心为球心，半径 $r$ 指最大范数物理距离，格站按其格胞角点定位，径向分组时只按格站位置判断。对 $C_0\epsilon\le r\le c_0$ 有
$$
      \left\|E[Z_B\mid\text{半径 }r\text{ 外全部原站}]\right\|_\infty
                     \le C r^{-2\beta}(\epsilon/r)^\zeta .           \tag{5}
$$
确实二点行和给 $E|Z_B|\le 2E U_B^2\le C(g_{\epsilon R}/c_R)^2$，非整数尺度按相邻整数量级。支撑在半宽 $O(\epsilon R)$ 的格盒，$\epsilon R\ge1$，即使跨格线，每个站的归一平均权至多 $(\epsilon R)^{-3}$。由 [偶融合 (1)](../../20261211-tangent-uniqueness/fk/fusion.md)，偶非负权 $U_B^2$ 与远记录的相对误差至多
$$
                   C(\epsilon/r)^\zeta g_{rR}^2/g_{\epsilon R}^2 .
$$
得到 (5)。允许缩小 $\zeta$ 到严格小于 $3-3\beta$。

令 $r_0=c_0(1+t)^{-1/(3-\beta)}$，$c_0$ 固定小，外壳在该球外。选 $\nu<3-\beta$，故 $r_0\ge 4C_0\epsilon$ 对充分细的格成立。先只加 $tf$ 在 $r_0$ 以外的部分，再从外到内加各二幂环 $r/2\le |x-x_B|_\infty<r$，直到剩下最内球半径在 $[C_0\epsilon,2C_0\epsilon)$，把最内球一次加入。这里对格胞平均所得站场分组，$x_B$ 为小立方中心。记 $P$ 是加入一环前的倾斜律，$W$ 是这一次加入的线性指数。任一所经阶段均只有非负场且逐站不超过 $tf$。有
$$
      E_P W^2\le C t^2 r^{6-2\beta},\quad
      E_P e^{2W}\le C,\qquad E_P |e^W-1|\le Ct r^{3-\beta}.
                                                                    \tag{6}
$$
对于最内球将 $r$ 取其半径。方差由 GHS 和零场二点行和上盖。均值绝对值至多 $Ct r^3(1+t)^\theta$，由 [磁化上盖](hard.md#磁化) 及 $r\le r_0$，它至多是 $Ct r^{3-\beta}$。沿正增量积分两次得对数指数矩至多 $2E_P W+2\operatorname{Var}_0 W$，故第二项成立，最后一项用 $|e^W-1|\le |W|(1+e^W)$。另有 $E_P e^W\ge1$。需要二次范数时同样有
$$
                      \|e^W-1\|_{L^2(P)}\le C t r^{3-\beta}.
$$
确实 $\log E_P e^{s W}\le s E_P W+s^2\operatorname{Var}_0 W/2$ 对 $s\ge0$ 成立。负 $s$ 的指数矩由正 $|s|$ 时的值上盖，用 GKS 的无场矩展开。因此 $W/(t r^{3-\beta})$ 在各固定次矩中有界，$t=0$ 时无需除法。

取任意 $F$ 只读固定外壳且 $\|F\|_\infty\le C$，始终用同一个 $F$。加入这一环时 $E_P(F Z_B)$ 的增量为
$$
   \frac{E_P[F Z_B(e^W-1)]-E_P[F Z_B]\,E_P[e^W-1]}{E_P e^W} .
$$
最内球前的每一步中，$P$ 的原格密度、$F$ 及 $W$ 都只读半径 $r/2$ 以外，因而可对 $Z_B$ 先作 (5) 的原格条件平均。由 (6) 增量绝对值至多 $C t r^{3-3\beta}(\epsilon/r)^\zeta$。在最内球一步，先有 $\|Z_B\|_{L^2(P)}\le C\epsilon^{-2\beta}$。事实上 $U_B$ 在正方向的指数矩用 (6) 的同一论证，均值至多 $C(1+t)^\theta\le C\epsilon^{-\beta}$，方差至多 $C\epsilon^{-2\beta}$，负方向照用正方向上盖。Cauchy 得这一步至多 $Ct\epsilon^{3-3\beta}$。初始仅有外部场时直接用 (5) 取 $r=r_0$。于是
$$
       |E_{tf} F Z_B|
           \le C\epsilon^\zeta(r_0^{-2\beta-\zeta}+t).
$$
取 $F=H_R-q(t)$ 即证 (4)。$q(t)$ 在逐环证明中始终固定为加完全部场时的值。该估计未用全盒指数矩去乘短点对的误差。

## 投影余迹

对于 $x,y$ 在同一个 $B$，先撤去距中心 $r=\sqrt\epsilon$ 内的场。两处各付 $Ct r^{3-2\beta}$，由 GHS 和二点上盖。余场下的磁化在这两个位置相差至多 $C\epsilon r^{-1-\beta}$，由 [无场小盒的条件梯度 (2)](../../20261211-tangent-uniqueness/rigidity/subgaussian.md#条件磁化的一格梯度) 逐步移动，格误差 $\le R^{-1}\le\epsilon$。故
$$
                \operatorname{osc}_B m_t
                    \le C(1+t)\epsilon^{(1-\beta)/2}.
$$
令 $\overline m_B,\overline b_B$ 为小立方平均。将 (3) 在 $B^2$ 平均，去掉对角常数 $E U_B^2$ 后，得到
$$
 \begin{aligned}
 \operatorname{Tr}((I-\Pi_l)A_t)
   &=\sum_B |B|\left[
       2\left(\overline{m_t b_t}_B-\overline m_B\,\overline b_B\right)
                             +E_{tf}[(H_R-q(t))Z_B]\right]\\
   &\le C(1+t)^C\epsilon^{\min(\zeta,(1-\beta)/2)}
                 \qquad(0\le t\le\epsilon^{-\nu}).
 \end{aligned}
$$
这里 $0\le b_t\le1$。选 $\nu>0$ 充分小使右端积分到 $\epsilon^{-\nu}$ 仍有正幂增益。余下尾段由 $A_t\succeq0$ 及 [软场尾界 (2)](hard.md#估计) 至多为 $C\epsilon^{\nu(\delta-\theta)}$。得 (1) 的第二式。粗的有限个 $l$ 用总迹上盖。

## 沿切线的迹范数收敛

设 $f_R$ 如 (2)。对固定 $t$ 和每个固定的有界窗 $g,h$，
$$
             A_t^{\,R}(g,h)\to A_t^{\,X}(g,h).
$$
确实 $X_R(f_R-f)\to0$ 在二次均方成立。其方差积分在近对角 $\eta$ 带内由二点行和给 $O(\eta^{3-2\beta})$ 的上极限，在分离区域用核的一致收敛和有限个乘积函数逼近，见 [分离格核](swap.md#双份点数与最近距离)。沿有界窗的实指数与固定次磁矩由 Wick 一致控制。对远端泛函先按 [远点逼近 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md) 取一个固定的远窗，极限误差与所选 $f_R$ 无关，固定远窗后按均方逼近及指数矩传递。这就给所写的源导数收敛。$b_t$ 的弱星收敛由相同证明和 $0\le b_t\le1$ 得到。$m_t$ 的一致收敛还用前段共同空间连续模，其中极小距离下需加一份格距误差。

对每个固定 $l$，积分 (3) 的算子在 $\Pi_l$ 子空间内收敛。可以在有限 $t$ 区间用 $2\int m_t b_t$ 上盖各个单位向量的二次型，再用总迹尾统一去掉大 $t$。传给极限的积分 Hessian 定义在有界窗上，也确是熵的二次导数。沿有限个有界窗作小扰动后 $a/2\le f\le 2b$，在这个范围内小强度的 Taylor 余项与大强度的导数积分尾一致，故可按 [正算子稿 (2)](../../20261211-ising-c4-09/coefficient/kernel.md#正算子) 的同一证明积分微分。小强度的 Taylor 控制只用固定盒的 Wick、(3) 中的外壳代表及奇偶性。这里的二次导数先指每组固定有界方向上的二阶变分，再按二次型界延拓至 $L^2$。

对正迹类算子 $K$ 用两次 Hilbert–Schmidt 乘积界有
$$
      \|K-\Pi_l K\Pi_l\|_{\rm tr}
         \le 2\sqrt{\operatorname{Tr}K\,
                             \operatorname{Tr}((I-\Pi_l)K)} .
$$
因此沿 (2) 的列是迹范数 Cauchy 列，极限由上述所有有限维投影唯一确定。用固定有界窗的同一论证可直接识别极限为 $K_f^{\,X}$。总迹收敛后 (1) 第一式右边由 $m_t$ 一致收敛、$b_t$ 弱星收敛和软场尾界传递。第二式亦对每个 $l$ 传递，证毕。

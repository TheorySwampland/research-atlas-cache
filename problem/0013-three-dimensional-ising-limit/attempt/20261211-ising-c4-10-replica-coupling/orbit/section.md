# 过两磁点连线的一张真面

ising-10，Lacia。固定题定临界原格任一实际磁切线。$K$ 为其二点，$K(1)=1$。使用 t16w 的[平移接触 (3)](../../20261211-conformal-locality/stress/contact.md)、[二次权通量 (1)](../../20261211-conformal-locality/choice/comparison/quadratic.md)、[单条线段 (1)](../../20261211-conformal-locality/light/single.md)与[调和矩 (5)](../../20261211-conformal-locality/midpoint/harmonic.md)，06 [线段延拓 (1)–(6)](../../20261211-c4-06-exterior-response/filter/segment.md)、07 [半空间逆质量 (1)–(6)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)，05 [真面正型 (1)](../../20261211-ising-c4-05/energy/normal.md)及各自的候选前提。沿用磁点分离时的欧氏应力符号。t16w 核过轴向情形的内段符号。下文包括斜线和端点的分布项。

## 等式

记三维位置为 $(z,y)$，其中 $z\in\mathbb R$，$y\in\mathbb R^2$。两磁点在 $(0,0),(r,h)$，$r>0$，水平距离向量 $h$ 任意。置
$$
  R=\sqrt{r^2+|h|^2},\qquad m=h/r,\qquad Y=y-m z .
$$
记 $F=X(0,0)X(r,h)$，$T_{ij}$ 在本页缩写为 $\langle T_{ij} F\rangle$，$Q$ 为逆质量迹在这对磁点上的分离核，沿线采用 06 的分布延拓。对平面 $z=s$ 定义
$$
      W(s)=\int |Y|^2 T_{00}(s,y)\,d^2y,\qquad
      L(s)=\int Q((s,y);(0,0),(r,h))\,d^2y .
$$
$L$ 先按分布整体取横向积分。记 $P_X(R,w)$ 为 t16w 单条线段 (1) 的双原函数，$w$ 在 $[0,1]$ 外时取零。则
$$
 \boxed{\quad
   W(s)-2 L(s)=
       \mathbf1_{0<s<r}\,s(r-s)\frac Rr K'(R)+2r P_X(R,s/r).
       \quad}                                                       \tag{1}
$$
右端连续。特别 $0<s<r$ 时这也给出了 $L$ 的连续代表。不必在斜面与线段的交点上逐点定义 $Q$。

令 $s,t>0$，$r=s+t$。把面心平移到交点，真面上的两枚磁点预测为 $u_s^{-sm}$ 与 $u_t^{tm}$，上标为水平坐标。以 $C=D^*|y|^2D$ 记真面二次位置型，$V(s,t,h)$ 为同一位置权的真空扣项
$$
   \lim_{\epsilon\downarrow0}
     \int |y|^2 E\!\left[E[T_{00}(\epsilon,y)\mid\xi]\,
                             u_s^{-sm} u_t^{tm}\right]d^2y .
$$
这里 $\xi$ 是平面记录，坐标已改为交点为原点。由真面弱通量公式，
$$
 \boxed{\begin{aligned}
     V(s,t,h)-2L(s)
        &=\langle u_s^{-sm},C u_t^{tm}\rangle
                           +st\,\frac Rr K'(R)+2r P_X(R,s/r).
 \end{aligned}}                                                     \tag{2}
$$
真空扣项是两份预测的乘积上的配对，不是把两个真磁点同时放在切口一侧的分离三点函数。

## 投影应力的三个方程

使用任意磁接触参数 $a$，置 $\delta_\partial=\delta_0+\delta_r$，$I=\mathbf1_{(0,r)}$。下列积分均沿水平面，结果为法向变量的分布。用法向速度 $\phi(z)$ 及水平速度 $\phi(z)e_i$ 得
$$
   N=\int T_{00}=\frac rR K'(R) I+\frac a3 K(R)\delta_\partial ,
   \qquad J_i=\int T_{i0}=\frac{h_i}R K'(R)I .                       \tag{3}
$$
确实 $\int\phi'I=\phi(r)-\phi(0)$，只有法向速度的散度有非零接触，常数由外端趋零固定。令
$$
    D_0=\int Y T_{00},\qquad H=\int Y\cdot T_{\perp0},\qquad
    Z=\int\operatorname{tr} T .
$$
对 $\phi(z) Y_i e_0$，两端速度均为零，散度在端点为 $-m_i\phi$。故 $D_0'=J-m N+(a/3)m K\delta_\partial=0$。在无穷远 $D_0\to0$，即 $D_0=0$。再取水平速度 $\phi(z)Y$ 和法向速度 $\phi(z)|Y|^2$，得
$$
 \begin{aligned}
    H'&=Z-N-m\cdot J-\tfrac{2a}3 K(R)\delta_\partial,\\
    W'&=2H-2m\cdot D_0,\\
    W''&=2Z-2(R/r)K'(R) I-2aK(R)\delta_\partial .
 \end{aligned}                                                       \tag{4}
$$
特别斜切时首个系数为 $R/r$。中心随切口移动给出的两次补偿在此都已保留。

以上 Ward 式可先对分离紧片的两磁坐标作联合测试，速度的几何参数取为另外两个变量的光滑函数。求导只对二点核在各自磁槽作偏导，测试参数不参与求导。这也可先用有限和张量速度和磁坐标测试再逼近。所有速度先乘无穷远截断。对距离为 $d\gg R$ 的位置，分离应力壳和翻号偶混合给 $O_R(d^{-3-2\alpha})$，逆质量核给 $O_R(d^{-1-2\alpha})$。因 $2\alpha>1$，所用横向积分在远处绝对收敛，导数落在截断上的项趋零，$W,L=O_{r,h}(|s|^{1-2\alpha})$ 于无穷远。$Y^2$ 在各磁点二阶消失，故 $W$ 的普通积分在近端由 $d^{-3-\beta}$ 乘二次权控制，接触部分按 06 端点的二次余项估计消失。其余一次及常数型的接触均在 (3)–(4) 内按分布处理。

## 端点不另设边界条件

用 $\ell$ 表沿线实际弧长。过水平面后，06 的线段分布是把 $\Lambda_a(R,d\ell)$ 沿 $s=r\ell/R$ 推前，记为 $\Upsilon$。全为分布推前，无需测度表示。因 $\Delta Q=\operatorname{tr} T+$ 线段项，横向截断的二阶导数趋零，得
$$
        L''=Z+\Upsilon .
$$
令 $p(s)=rP_X(R,s/r)$，整轴取连续零延拓。有
$$
       \Upsilon=-p''+
              \big(-RK'(R)/2-aK(R)\big)\delta_\partial .            \tag{5}
$$
内段由 $R\Lambda_a(R,Rw)=-\partial_w^2 P_X(R,w)$。为排除端点导数，对在端点为零的测试，取其乘以宽度 $\epsilon$ 的端点截断。对 $\Upsilon$ 依 t16w 调和矩 (5) 的证明使用一次零点。具体地，取线上的一次 Taylor 项延到空间的一次函数，用 06 的纵向核上盖，$\Delta Q$ 的费用为 $O(\epsilon^{3/2-2\beta})$。迹项用产生该一次函数为散度除以三的特殊共形速度，截断导数费用 $O(\epsilon^{1-\beta})$，二次余项直接消失。这一步先作两磁坐标测试。对 $p''$，两次微分该截断测试至多 $O(\epsilon^{-1})$，而 $p$ 在端点连续为零，也得 $o(1)$。故差只含两个端点质量，交换两磁点给相同系数。总量由 06 (2) 得到 (5)。无须假定 $P_X$ 在端点有一次导数。

(4) 减去两倍 $L''$，代 (5)，即得
$$
     (W-2L-2p)''=-2(R/r)K'(R) I+RK'(R)\delta_\partial .
$$
右边是 $s(r-s)(R/r)K'(R) I$ 的二次分布导数。余下仿射函数在两侧无穷远消失，故为零。证 (1)。在 $0<s<r$，由二次权弱通量 (1) 及两侧条件独立，$-\langle u_s^{-sm},C u_t^{tm}\rangle=W(s)-V(s,t,h)$。分离磁点各用一枚正高度壳代表即可，正型的二次尾用[单点位置估计](../../20261211-ising-kac-fold/generator/strong.md)或单调截断。故 (2) 成立。

## 两个中点余量同时出现

令 $s=t=a_0$、$h=0$、$r=2a_0$，写
$$
      \mathcal J_X(r)=\frac{V(a_0,a_0,0)-2L(a_0)}{a_0 K(r)},\qquad
      d_X(r)=-r K'(r)/K(r),\qquad
      B_{a_0}=a_0 A+C/a_0 .
$$
令 $\lambda_{a_0}$ 为去常数的首谱点，$v_{a_0}$ 为单位正首态，$\tilde u=u_{a_0}/\sqrt{K(r)}$。由 $\langle u_{a_0},A u_{a_0}\rangle=-K'(r)$，有
$$
 \boxed{\quad
        \mathcal J_X(r)=
            \lambda_{a_0}-d_X(r)
             +\|(B_{a_0}-\lambda_{a_0})^{1/2}\tilde u\|^2
             +4P_X(r,1/2)/K(r).
       \quad}                                                       \tag{6}
$$
根号只在去常数空间中使用。现在不要求首谱与磁二点匹配。对任意 $D>1/2$ 写
$$
  \begin{aligned}
   F_D(x)&=e^{2Dx}K(e^x),\qquad k(l)=2/\sqrt{e^{2l}-1},\\
   \Psi_D(r)&=2D-\frac1\pi\int_0^\infty k(l)
                        \frac{F_D'(\log r-l)}{F_D(\log r)}\,dl .
  \end{aligned}
$$
则由 t16w [中点正余量 (1)–(2)](../../20261211-conformal-locality/escape/length/upper.md)，
$$
 \boxed{\quad
   \mathcal J_X(r)-\lambda_{a_0}+\Psi_D(r)
       \ \ge\ \|(B_{a_0}-\lambda_{a_0})^{1/2}\tilde u\|^2 .
       \quad}                                                       \tag{7}
$$
若这一条切线没有尺度律，每份 (7) 均严格。确实左减右正好为该稿的 $4\mathcal R_D(X,\log r)/K(r)$。故在每条切线上只需各找到一个 $r>0,D>1/2$，使 (7) 左端非正，便足以得全部切线固定，接[固定点选择](../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md)得完整 C。这个符号待证。若取 $K(r)=r^{-d}$、$\lambda_{a_0}=d$ 和 $D=d/2$，(7) 的左端简化为 $\mathcal J_X(r)$。于是若[同半径结论](tangent.md)普遍成立，只需有一枚切线在一个半径上真空扣项不超过两倍的横向逆质量积分，即由[末次返回](entry.md)收束。此处 $d$ 是二点指数，等于固定场维数的两倍。

(2) 的差会随接触和预测的处理而改变。特别不能把 $Q$ 当成与真面上另一侧一切磁多项式对易的局部场来令左边为零。上述计算没有用这种假设。

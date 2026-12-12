# 首态射线若按物理时间传递

本端 ising-07，Lacia。用[第一谱点](../review-heat/ground.md)、[两半径关系 (1)、(4)](../review-heat/profile.md)的全部候选输入。取任一实际切线 $X$，$K_X(1)=1$，$g_X=\sqrt{K_X}$。在真面二次空间中 $P_t=e^{-tA}$，$D^*D=A$，$u_s^x$ 表高度 $s>0$、水平位置 $x$ 的磁点预测，$\xi$ 表面磁迹。记
$$
    Q_x=D^*|y-x|^2D,\qquad
    B_{r,x}=r A+r^{-1}Q_x,\qquad
    \lambda_r=\inf\operatorname{spec}(B_{r,0}|_{1^\perp}),
$$
算子和用最大加权型解释。取 $v_r^x$ 为[传递稿](../review-heat/profile.md)指定的单位首态的水平平移。特别它递增、翻号奇、与相应尺度的正磁窗有一致正重叠。本页不用有号第二谱隙。

## 条件及结论

本页附加的**待证**条件为
$$
            P_s v_r^0\in\mathbb R v_{r+s}^0
                          \qquad (r,s>0).                           \tag{1}
$$
它只比较一维方向，不预先指定首态磁单位或要求首态是磁点。若成立，有常数 $\alpha\le d\le\beta$，其中 $1/2<\alpha\le\beta<3/4$ 是[严格滑动幂](../../20261211-tangent-uniqueness/rigidity/upper.md)的两个端点，及 $c>0$ 使
$$
 \boxed{\begin{aligned}
      &\lambda_r=2d,\qquad w_r^x=(2r)^{-d}v_r^x,\qquad
                        P_s w_r^x=w_{r+s}^x,\\
      &\langle w_r^0,w_s^x\rangle=((r+s)^2+|x|^2)^{-d},\\
      &\langle w_r^0,u_s^x\rangle=c((r+s)^2+|x|^2)^{-d},\qquad
                              g_X(r)\asymp r^{-d}.
 \end{aligned}}                                                     \tag{2}
$$
此外 $0<c\le1$。因此即使只假设法向射线关系，也得到横向全部距离上的两个精确幂核。没有将最后的可比换成等式。

## 谱点及归一化

$P_s$ 保递增且单射，故 (1) 的系数为正。用 $P_{r-1}v_1^0$ 定义 $r\ge1$ 的 $w_r^0$ 的暂时版本，$r<1$ 时将 $v_r^0$ 正倍重标使 $P_{1-r} w_r^0=v_1^0$。由单射性，对任意 $s>0$ 有 $P_s w_r^0=w_{s+r}^0$。于是
$$
      F(r+s)=\langle w_r^0,w_s^0\rangle=\|w_{(r+s)/2}^0\|^2>0
$$
只读和且光滑。对 $r\ne s$，记 $h(r)=r\lambda_r$，由[两半径关系 (1)](../review-heat/profile.md)有
$$
            \frac{h(s)-h(r)}{s-r}
                       =-(r+s)\frac{F'(r+s)}{F(r+s)} .
$$
右侧只读中点。固定 $r$ 即得 $h$ 光滑，取中点两侧等距差商得 $h'''=0$。$\lambda_r$ 在整条正半轴有界，故 $h(r)=2dr$，其中 $d>1/2$，并得 $F(t)=C t^{-2d}$。统一重标使 $C=1$，即得 (2) 首行。

## 两份首态之间

记 $t=r+s$，$G(t,x)=\langle w_r^0,w_s^x\rangle$，只读 $t,x$。以下正测度及其前三个矩为
$$
      d\nu=(D w_r^0)(D w_s^x)d\mu,\quad
      m=\int d\nu=-G_t,\qquad J=\int y\,d\nu,\qquad H=\int |y|^2d\nu .
$$
测度在位置与记录联合空间上，非负性用的是两枚首态的非负梯度。在两本征方程中互测，得
$$
        H=2drG-r^2m,\qquad
        H-2x\cdot J+|x|^2m=2dsG-s^2m .
$$
固定 $t,x$，令 $r\downarrow0$。$0\le H\le2drG$ 且 $|J|^2\le mH$。因此
$$
                    -(t^2+|x|^2)G_t=2dtG .
$$
积分常数不依 $x$。事实上由物理谱锥 $|\mathbf P|\le A$ 和首行，
$$
      |G(t,x)-G(t,0)|\le |x|\,\|w_{t/2}^0\|\|A w_{t/2}^0\|
                                    \le C_d |x|t^{-2d-1} .
$$
送 $t$ 至无穷即得第二行。

## 与真实磁点配对

这次用 $u_s^x$ 替换第二枚 $w_s^x$，沿用 $G,m,J,H$ 诸记号。仍有 $H=2drG-r^2m$。用[仿射通量 (1)](../../20261211-ising-kac-fold/generator/loss.md)得到
$$
                         J=xm+s\nabla_x G .
$$
正高度磁点在二次位置型域，由[磁点通量尾 (7)](../../20261211-ising-c4-03-even-channel/plane/strong.md)及[两初值的配对](../review-heat/profile.md)所用的截断论证。故可在此对首态作型配对。送 $r\downarrow0$，由同一 Cauchy 估计，
$$
                t\nabla_x G=x\partial_t G .
$$
所以 $G(t,x)$ 只读 $\sqrt{t^2+|x|^2}$。另由[磁迹 Robin 关系 (4)](../review-heat/profile.md)，在固定 $r>0$ 取 $s\downarrow0$ 后，有
$$
                     -(r^2+|x|^2)G_t(r,x)=2drG(r,x).
$$
该式先对 $x$ 作测试，正高度下可用 $r/2$ 的公共余量恢复光滑函数。取 $x=0$ 得混合幂核。

最后用半径 $r$ 正磁体窗 $h_r$ 检验。其与 $v_r^0$ 的重叠有一致正下盖和有限上盖，依所选固定形状，该重叠由上式正好为 $C_d c\, r^{-d}/g_X(r)$，其中 $C_d>0$。故 $c>0$，得到所有尺度的一致可比。两端滑动幂迫使 $d\in[\alpha,\beta]$。在 $r=s=1/2,x=0$ 用二次 Cauchy 及 $K_X(1)=1$ 得 $c\le1$。

## 首态就是磁点

把 $w$ 的全部正高度水平平移的闭线性张成记为 $\mathcal W$。由 (2)，
$$
    \operatorname{proj}_{\mathcal W}u_r^x=c w_r^x,\qquad
    \|u_r^x-c w_r^x\|^2=K_X(2r)-c^2(2r)^{-2d}.                    \tag{3}
$$
仅以 Cauchy 比较幂核不能排除右端严格正。现在用本端[全半径入口 (1)–(2)](../exterior/record.md)。固定 $t>0$。对 $r\downarrow0$ 及其中的正标量 $Z_X(r)$，
$$
            P_t v_r^0/Z_X(r)\longrightarrow u_t^0
                                      \quad\text{于二次}.
$$
左端按 (1) 总是 $v_{r+t}^0$ 的正倍数，而 (2) 已给后者二次连续。故 $u_t^0=g_X(2t)v_t^0$。于是 (3) 的正交项为零，$c=1$，该切线的二点核为纯幂。再按[磁点判据 (3)–(4)](../../20261211-scale-rigidity/lacunary/pole.md)（该处算子小一半）和[逐槽速度](../../20261211-ising-kac-fold/generator/velocity.md)得到整场尺度律。这里最大加权型的本征方程对正高度磁预测测试已足够，也可按上述二次权通量强极限直接在向量上读出。若每条实际切线如此，再按[消漂候选](../sphere/conjugacy.md)及其上游得到完整 C。这个结论没有给原格纯幂定标。

最后一段其实只需 (1) 与[强连续](../ground/strong.md)及全半径入口。替代证明见[刚体转动](../exterior/transport.md)和 t16y 的[单条射线](../../20261211-scale-rigidity/lacunary/ray.md)。当前缺口是射线关系本身。

# 剪切的一阶矩与迹二点的可积预算

采用 10 的[单点剪切偶极 (1)–(6)](../../../20261211-ising-c4-10-replica-coupling/boundary/dipole-flux.md)、[贴面展开 (1)–(8)](../../../20261211-ising-c4-10-replica-coupling/boundary/shear.md)、[全高度式 (1)–(5)](../../../20261211-ising-c4-10-replica-coupling/boundary/flux.md)、[局部变量](../../../20261211-ising-c4-10-replica-coupling/boundary/probe.md)、[一致幂误差及三次定标](../../../20261211-ising-c4-10-replica-coupling/boundary/length.md)及[球面恢复 (1)–(3)](shell.md)的候选输入。记号 $b_X(G),I_t^X(G),p_X(G),d_X(G),\lambda_X(t),k_X(t)$ 按 10。为避免与带读数的速度相混，点迹二点的平方根记为 $v_X(r)=\sqrt{r^6\langle\Theta(0)\Theta(re_1)\rangle_X}$。

## 剪切系数的独立核对

只取一层的远端磁荷 $\mathcal L$。用 $x\in\mathbb R^3$、$r=|x|$、$n=x/r$，按旋转对称写
$$
     \mathcal L(T_{ij}(x)X(0))=A(r)\delta_{ij}+B(r)n_i n_j,\qquad
                    H(r)=-4\pi r^3(A(r)+B(r)).
$$
由磁远荷的单位和分离插入的壳代表，$A,B=O(r^{-3})$。旋转和微分可先在固定两壳上做，远磁标只用其在固定有界区上的作用。[分离守恒](../../stress/separated.md)给 $A'+B'+2B/r=0$，故
$$
             r H'(r)=-4\pi r^3\mathcal L(\Theta(re_1)X(0)).
$$
设 $N(t)$ 为 10 的 $N_{11}(t)$，在水平半径 $\rho$ 上角平均后用 $r^2=\rho^2+t^2$ 得
$$
 \begin{aligned}
       N(t)&=-\pi t\int_t^\infty B(r)(r^2-t^2)\,\frac{dr}{r}\\
           &=-\pi t\int_t^\infty (A(r)+B(r))r\,dr,\\
       \boxed{\qquad
       \lambda_X(t)=4N(t)=t\int_t^\infty H(r)\,\frac{dr}{r^2},
                   \qquad k_X(t)=H(t)-\lambda_X(t).
             \qquad}                                                \tag{1}
 \end{aligned}
$$
第一行负号来自应力点相对磁点为 $(-w,t)$。第二行代入 $B=-r(A+B)'/2$，用两端的零边界项。最后等式也可从双层线性探针直接算，$k_X(t)=4\pi t\int_t^\infty r\mathcal L(\Theta(re_1)X(0))\,dr$。

在尺度律固定点，伸缩 Ward 给 $H=\Delta$。为核对符号，速度在磁点附近取 $x$，远端磁窗附近取零，中间乘半径截断。分离无迹使只余截断导数，积分为 $-4\pi r^3(A+B)$。Ward 侧只剩原点的磁维数乘单位磁荷。于是 (1) 给 $N=\Delta/4$。在任意切线上，按 10 [偶极稿 (5)](../../../20261211-ising-c4-10-replica-coupling/boundary/dipole-flux.md#两种一阶系数)的常速度薄柱平移 Ward，两个端盖各贡献同一份，故偶极 $D_{11}-N=-1/2$。双层的中心导数项经水平分部积分贡献 $-2D_{11}b_X(G)$，窗导数项贡献 $2N b_X(G)+4N d_X(G)$，合计正是 $b_X(G)+\lambda_X(t)d_X(G)$。这核对了 [10 贴面稿末节](../../../20261211-ising-c4-10-replica-coupling/boundary/shear.md#积分及符号)的系数。没有以此替代该稿的镜奇误差估计。

## 局部探针的归一

取该端 $\mathscr Z_t(X)$ 的固定 $\delta\in(0,2\alpha-1]$，其中 $\alpha<3/4$。令 $w_X$ 按[球面恢复](shell.md)定义。取一枚足够大的固定 $C$，置
$$
          M_X(t)=C\sup_{r\ge t}(t/r)^{1-\delta}w_X(r/16).
$$
则
$$
       \boxed{\quad
          |k_X(t)|\le C' M_X(t),\qquad
          |R^\Theta_t(G)|\le M_X(t)
                               \sup_{Z\in\mathscr Z_t(X)}|R_{t,Z}(G)|.
        \quad}                                                      \tag{2}
$$
第二式也可将 $G$ 换成任意有号线性组合后再取上确界。确实在 $x_t$ 处取 $t^3(\Theta^X-\Theta^Y)$ 的半径 $t/5$ 外代表。其上确界至多 $C w_X(t/16)$，因为还可先取半径 $t/16$ 的代表，两球面间有固定比，用[强核上界 (1)](../../../20261211-ising-c4-05/globe/kernel.md)。在 $r\ge4t$ 处再取外投影，上确界至多 $C(t/r)^3w_X(r/16)$。除以 $M_X(t)$ 后符合[局部变量 (1)](../../../20261211-ising-c4-10-replica-coupling/boundary/probe.md#局部变量)，正好有 $(t/r)^{2+\delta}$。若 $M_X(t)=0$ 可直接用零探针。线性系数按该稿一致界控制，减去线性系数后的余量仍然用同一探针。这证明 (2)。

对任意充分小的固定 $c>0$ 有
$$
    \int_0^\infty e^{-c|\log(t/r)|}M_X(t)\frac{dt}{t}
           \le C_c\int_0^\infty e^{-c|\log(t/r)|}
                                     v_X(t)\frac{dt}{t}=:C_c E_X(r).
                                                                    \tag{3}
$$
把上确界按 $r/t$ 的二幂分组，使用 $w_X(u)u^{-3}$ 不增及[球面恢复 (2)](shell.md)即得，取 $c<1-\delta$。在每个二幂段先取 $M_X$ 的上确界再按相同权求和也成立，用 $v_X(u)u^{-3}$ 不增即可。

## 轨道的有限变差

对单条实际切线 $X$ 写 $X_r=X(r\,\cdot)/a_r$，$a_r$ 按固定参考窗选取。对任意固定奇面窗柱多项式 $G$，有
$$
 \boxed{\quad
    |b_{X_r}(G)-\lambda_X(r)(p_{X_r}(G)-d_{X_r}(G))|
                                     \le C_G E_X(r).
    \quad}                                                          \tag{4}
$$
其中 (3) 的 $c$ 可随固定次数缩小。使用[10 全高度式 (2)](../../../20261211-ising-c4-10-replica-coupling/boundary/flux.md#公式)于 $X_r$。应力、远荷和磁点的单位直接给出 $\lambda_{X_r}(t)=\lambda_X(rt)$，$M_{X_r}(t)=M_X(rt)$。第一项用 (2) 和[一致幂误差 (1)](../../../20261211-ising-c4-10-replica-coupling/boundary/length.md#一致幂误差)取 $Z$ 及零探针之差。第二项中先抽出 $\lambda_X(r)$，对其余部分用
$$
      |\lambda_X(rt)-\lambda_X(r)|
           \le C\left|\int_1^t M_X(ru)\,\frac{du}{u}\right|.
$$
$|\partial_{\log t} I_t^{X_r}(G)|\le C_G \min(t^c,t^{-c})$ 由[高度导数 (7)](../../../20261211-ising-c4-10-replica-coupling/boundary/probe.md#高度导数一并受控)和同一幂尾。交换非负积分，再用 (3)，即得 (4)。

若
$$
                    \int_0^\infty v_X(t)\frac{dt}{t}<\infty,        \tag{5}
$$
两端各有唯一的归一化磁场极限，都是固定点，对应维数为 $\lambda_-=\lambda_X(0+)$、$\lambda_+=\lambda_X(+\infty)$。每一端也可以单独只假设该端的可积性。确实 (2)–(3) 使 $\lambda$ 在该端具有有限变差，$E_X$ 在该端可积，另一端只付有界量与可积卷积尾。把 (4) 代入[三次定标 (3)–(4)](../../../20261211-ising-c4-10-replica-coupling/boundary/length.md#三次定标)原证明，不使用该端的正泛函假设。以负三次系数的平方根作单位后，每个固定磁荷系数导数至多 $C_G E_X(r)$，故该端有极限。再接该稿[单面识别](../../../20261211-ising-c4-10-replica-coupling/plane/charge.md)。维数可由三次单位在固定倍率上的对数变化取极限，亦可由 (1) 及极限固定点剪切系数识别。

本结论比较一条轨道的端点。没有证明 (5) 对所有切线成立，也没有证明两端的次序。

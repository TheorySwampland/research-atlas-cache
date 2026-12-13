# 两份单面律之间的实推进

本篇接[单面真空态](planevacuum.md)。采用其中候选输入，另用 t16x [楔对偶与因果菱形](../../20261211-ising-kac-fold/modular/wedge.md)，包括该稿楔 Tomita 算子的结论。取两族实际切线，允许确定磁单位，记作 $P,Q$，均可依赖 $r\downarrow0$。同名也表零时面概率。要求每个有界方片上相互绝对连续，并且边长 $2R$ 方片的 Hellinger 距离满足
$$
                d_R\le rR\,\eta(rR),\qquad \eta(v)\longrightarrow0
                                      \quad(v\downarrow0).          \tag{1}
$$
不妨将 $\eta$ 取有界。可直接取前稿的 $P=X_r$ 和短距端 $Q$。

## 1. 结论和比较对象

取过零时面的推进轴，做单位平移后其方程为 $t=x=0$，横向坐标任意。$B_i(s)$ 表理论 $i$ 的实 Lorentz 推进，$B_i(s)=\exp(isK_i)$。$A$ 是 $P$ 的左楔内局部自伴压缩算子，$D$ 是 $Q$ 的右楔内局部自伴压缩算子。只用支撑在各自楔内固定紧区的算子，可为有限个两两严格类空的自伴磁读数的积。设
$$
    A_x=B_P(x) A B_P(-x),\qquad D_x=B_Q(x)D B_Q(-x).
$$
这里下标 $x$ 是推进参数。假定
$$
 \|(A_x-A)\Omega_P\|+\|(D_x-D)\Omega_Q\|\le C |x|^\gamma
                            \quad(|x|\le1),\qquad \gamma>0 .        \tag{2}
$$
所有常数在所考虑族上统一。令 $0\le u\le 1$ 为
$\min(\|A\Omega_P\|,\|D\Omega_Q\|)$ 的任意上盖。用[单面真空态](planevacuum.md)中的局部同构视 $A_x D_x$ 为同一零时局部算子，记为 $W_x$。取二幂 $N$，令
$$
          N\asymp r^{-1/2}l(r),\quad l(r)\uparrow\infty
                        \text{ 充分慢},\qquad
      \theta_r=\sup_{R\le 4N}\eta(rR),\qquad \theta_r l(r)\to0.
                                                                    \tag{3}
$$
可以同时取 $l(r)\le 1+|\log r|$。令 $V_N:L^2(Q)\to L^2(P)$ 为先投到半宽 $N$ 方片，再乘该片的根号密度 $\sqrt{dQ/dP}$ 后嵌入整平面。方片中心在推进轴上。

主结论如下。给定固定 $C_0$，有 $\epsilon_r\to0$ 和 $\delta>0$，使
$$
 \begin{aligned}
    f(x)&=\langle A_x\Omega_P,V_N D_x\Omega_Q\rangle ,\\
    |f(x)-f(y)|&\le r\epsilon_r u^\delta + C r^{1+\delta}
                                      \quad (|x|,|y|\le C_0),\\
    |f(x)-\omega_i(W_x)|&\le r\epsilon_r u^\delta + C r^{1+\delta}
                                      \quad (|x|\le C_0).
 \end{aligned}                                                       \tag{4}
$$
末式只要求选用**有小向量上盖的那一侧**，即 $i=P$ 时要求 $\|A\Omega_P\|\le u$，选 $Q$ 时对 $D$ 同理。只需 $o(r)$ 时可取 $u=1$。保留小幂是为了解除磁读数的截断。

说明算子支撑。对任一实 $x$，可在两侧分别选取零时半面内的开圆盘，所生因果菱形包含推进后的各自紧支。两盘都在半宽 $m=C_1e^{|x|}$ 的方片中，且留固定比例的外余量。确实右楔内推进后有 $x_{\rm sp}-|t|\ge c e^{-|x|}$，$x_{\rm sp}+|t|\le C e^{|x|}$，横坐标有界。取圆心在 $x_{\rm sp}=C' e^{|x|}$，半径略小于该数，$C'$ 充分大，横坐标平方带来的距离增加至多 $C''e^{-|x|}/C'$。左楔同理。由因果菱形网及零时局部同构，两份算子在共同表示下对易，$W_x$ 自伴。整个证明没有假定局部同构交织两套推进。

## 2. 在同一理论中比较外部根号密度

以下写 $B_R$ 为半宽 $R$ 的方片，$a=1+\kappa>1$ 为自由贴壁臂指数。对于支在 $B_m$ 的算子 $W$，$R\ge C m$，定义
$$
    h_R=\sqrt{dQ|_{B_R}/dP|_{B_R}},\qquad
    G_R(W)=\langle W\Omega_P,h_R\rangle_P .
$$
本节对任意局部 $W$ 成立。用内积第一槽反线性约定。记 $b=\|W\|$，$v=\|W\Omega_P\|$。

**方片比较。** 记 $W^{[R]}$ 为 $B_R$ 上按照 $P$ 的局部表示。在原律的概率空间上，
$$
 \begin{aligned}
    \|W\Omega_P-W^{[R]}1\|_2 &\le C b(m/R)^a,\\
    \|E_P[W\Omega_P\mid B_R]-W^{[R]}1\|_2
                                   &\le C b(m/R)^{2a}.              \tag{5}
 \end{aligned}
$$
条件记号指给出片内全部记录。第一行甚至在给定 $B_m$ 外全部记录后也有同一条件二次上盖。为证，按前稿 (5) 的分解取 $u_0$ 为 $B_m$ 的记录，$e$ 为中间环，$z$ 为 $B_R$ 外全部记录。给定 $e$ 用 $u_0,z$ 的条件边际积作参照，真实根号密度 $p=1+c$ 满足 $|c|\le C(m/R)^a$。这是前稿的贴壁臂比较，允许整个余面。算子在此表示下只作用于 $u_0$，记为 $W_e$。真空作用后的读数是 $p^{-1} W_e p$，方片版是 $W_e1$。给定 $e,z$ 即得第一行。给定 $u_0,e$ 后前者变成 $\int p W_e p\,d\nu_e(z)$，而 $\int c\,d\nu_e=-\tfrac12\int c^2\,d\nu_e$ 逐个 $u_0$ 成立。展开即得第二行。

还需一个远条件上盖。$M\ge C m$ 时，
$$
 \|W\Omega_P\|_{L^2(P\mid B_M^c)}
                       \le C\{v+b(m/M)^{a/2}\}.                    \tag{6}
$$
取中间半宽 $\sqrt{mM}$，用 (5) 第一行替换为中间片读数，给定远端后误差仍有同一上盖。中间片与远端在原律下联合对边际积密度一致有界，故中间片读数的条件二次范数至多常数倍的原二次范数。增大固定几何常数即可。

**增量。** 存在 $a_0>1$ 和 $\nu>0$ 使 $d=d_{2R}$ 时，
$$
  |G_{2R}(W)-G_R(W)|
     \le C b\,d(m/R)^{a_0}
                        +C d^2\{v+b(m/R)^\nu\}.                    \tag{7}
$$
另有直接界 $2vd$。只用直接界会出现大面积的损失。

取 $z$ 为 $B_{2R}\setminus B_R$ 的记录，给定 $B_R$ 时两条律的 $z$ 条件 Hellinger 距离记为 $H$。由沿纤维取根号密度内积，
$$
    E_P[h_{2R}-h_R\mid B_R]=-\tfrac12 h_R H^2,\qquad
                       E_P h_R H^2=d_{2R}^2-d_R^2 .
$$
用 (5) 第一行把 $W\Omega_P$ 换成 $W^{[R]}1$，乘 $h_{2R}-h_R$ 时误差至多 $C b(m/R)^a d$。在第一式右侧配对时可同样换回 $W\Omega_P$，因条件期望收缩。故余项只需上盖
$$
                E_P|W\Omega_P|\,h_R H^2 .
$$
设 $M=m(R/m)^\lambda$，$0<\lambda<1-1/a$，记 $e_0=B_R\setminus B_M$。对两条律各自将 $z$ 的条件从 $B_R$ 减为 $e_0$，得到只读 $e_0$ 的距离 $H_0$。贴壁臂给 $|H-H_0|\le C(m/R)^{a_0}$，$a_0=a(1-\lambda)>1$。记 $h_e=\sqrt{dQ|_{e_0}/dP|_{e_0}}$。由边际 Hellinger 的收缩与条件恒等式有
$$
  \|h_R-h_e\|_2\le 2d,\quad
  E_P h_e H_0^2\le d^2,\quad
  \|h_R H\|_2+\|h_e H_0\|_2\le C d .
$$
最后一条例如把 $h_R H$ 的二次积分写为根号联合密度与保留 $Q$ 内边际、换用 $P$ 条件律的拼接密度间的距离平方，经 $P$ 原联合律作三角即得。在 $e_0$ 纤维上估计原一次量。给定 $e_0$ 后 $h_R/h_e$ 的二次范数为一。若 $H_0>2C(m/R)^{a_0}$，则 $H\le 3H_0/2$，所以按 (6) 这部分原一次量至多
$$
          C\{v+b(m/M)^{a/2}\}\, E_P h_e H_0^2 .
$$
若 $H_0\le2C(m/R)^{a_0}$，则 $H\le 3C(m/R)^{a_0}$，按 $\|h_R H\|_2\le C d$ 这部分至多 $C v d(m/R)^{a_0}$。两部合并给 (7)，其中 $\nu=\lambda a/2$。上述几何只需 $R/m$ 充分大，短的固定倍率用直接界。

## 3. 交叉条带的两条边

不妨令 $u$ 控制 $A$ 侧。若控制 $D$ 侧，交换两套理论、反向推进并取复共轭即可。实边上 $|f|\le u$，而且
$$
    f(z)=\langle B_P(\bar z) A\Omega_P,\,
                          V_N B_Q(z)D\Omega_Q\rangle
$$
在 $0<\operatorname{Im}z<\pi$ 有界全纯，连续到两缘。事实上左楔在负半圈、右楔在正半圈有 Tomita 公式，两向量在各自另一侧边界分别为 $J_P A_x\Omega_P,J_Q D_x\Omega_Q$。两个 $J$ 是空间反射乘复共轭，$V_N$ 交织这两个反射，因而
$$
                      f(x+i\pi)=\overline{f(x)} .
$$
三线给整个条带 $|f|\le u$。在 $N\ge C m$ 的实参数内，由 (5) 第二行在两边先投到 $B_N$，再用根号密度同构，得到
$$
        |f(x)-G_N(W_x)|\le C(m/N)^{2a}.                            \tag{8}
$$
具体地，投影后两份有限片算子可在同一表示下相乘，$D_x$ 作用在向量 $h_N$ 上，移到左槽与 $A_x$ 相乘。对 $W_x$ 再用一次 (5) 第二行即得。这是投影误差出现二次幂的地方。由于 $\|W_x\Omega_P\|\le u$，(8) 右侧还可取与 $2u$ 的较小者。

写 $E(x)=f(x)-\omega_P(W_x)$，其虚部就是 $f(x)$ 的虚部。取一个二幂 $R_0'\asymp m$，固定比例足够大。从 $G_{R_0'}$ 到 $G_N$ 求和，用 (7) 以及直接界 $2ud$。选择 $0<\zeta<1$ 使 $a_1=(1-\zeta)a_0>1$ 及 $a(1-\zeta)>1$。将 (7) 第一项和直接界取较小值，再以幂插值，第二项保留。初项误差至多 $u d_{R_0'}$。于是
$$
 |E(x)|\le C\left[
       u^\zeta (m/N)^{2a(1-\zeta)}
      +u^\zeta\theta_r r m
      +(\theta_r r N)^2\{u+(m/N)^{\nu_0}\}
                    \right] ,                                     \tag{9}
$$
其中 $0<\nu_0<\min(\nu,1)$，用了二幂求和。$m$ 不超过 $N$ 的固定小倍时均成立。其余区域只用 $|\operatorname{Im} f|\le u$。特别在任意固定紧段 (9) 蕴含 (4) 末式。又有
$$
           \int_{\mathbb R}e^{-2|x|}|\operatorname{Im}f(x)|\,dx
                  \le r\,o(1)u^\zeta+C r^{1+\delta_0}              \tag{10}
$$
对某个 $\delta_0>0$。第一项的积分至多 $C u^\zeta N^{-2}$，因 $m=C_1 e^{|x|}$ 及 $2a(1-\zeta)>2$，外尾也是 $O(u N^{-2})$。其余由 (3) 直接计算。这里 $o(1)$ 一致于 $A,D$。

## 4. 端点的奇异积分

对每个 $|x|\le C_0$ 还需
$$
 \int_{|h|\le1}\frac{|\operatorname{Im}(f(x+h)-f(x))|}{|h|}\,dh
                  \le r\,o(1)u^\delta+C r^{1+\delta}               \tag{11}
$$
其中 $\delta>0$ 可以减小。仅用 (9) 乘一个对数不足以证明此式。在 $|h|\le r^M$，取固定 $M$ 使 $M\gamma>2$，按 (2) 和 $V_N$ 收缩，直接积分得 $O(r^2)$。在 $r^M<|h|\le1$，(8) 的总误差 $O(N^{-2a}|\log r|)$ 有严格余幂。

对 $W=W_{x+h}-W_x$，有 $b\le2$ 且
$$
        v\le \min\{2u,\ C|h|^\gamma+C\sqrt r\}.
$$
对 $A$ 的变化用它自身的真空连续性与对侧对易，对 $D$ 的变化在 $Q$ 下用 (2)，再把差值平方的期望换到 $P$。该算子在固定片内有界，换律费用 $o(r)$ 由[单面真空态 (4)](planevacuum.md) 和 (1) 给出。固定片的初项误差至多 $C\theta_r r v$。对增量如 (9) 但在求和前就代入这个 $v$，得
$$
  |G_N(W)-\overline{\omega_P(W)}|
      \le C\left[ \theta_r r v^\zeta+
                      (\theta_r r N)^2(v+N^{-\nu_0})\right] .
$$
这里 $W$ 自伴，期望实。使用
$$
       v^\zeta\le C u^{\zeta/2}|h|^{\gamma\zeta/2}+C r^{\zeta/2}
$$
后第一份可积，常数部分多付对数仍有严格余幂。结合 (3) 即证 (11)。

最后说明所需的条带恒等式。若有界全纯函数 $f$ 满足以上边界条件且实边局部 Hölder 连续，对任意实 $x,y$，
$$
 f(x)-f(y)=
    \frac12[(f(x)-\overline{f(x)})-(f(y)-\overline{f(y)})]
   +\frac1{2\pi i}\operatorname{pv}\int_{\mathbb R}
         [\coth(t-x)-\coth(t-y)]\,2i\operatorname{Im} f(t)\,dt .
                                                                    \tag{12}
$$
为避免同时在两条边遇到极点，先取两个观察点 $x+i\varepsilon,y+i\varepsilon$。在宽 $\pi$ 的矩形对两份 $\coth$ 核之差用留数定理。上下两边的核相同，竖边贡献趋零，唯一内部极点来自各观察点本身。送 $\varepsilon\downarrow0$，在奇点附近先减去各自的常数边值，剩下常数项由 $\int_{-1}^1(t-i\varepsilon)^{-1}dt\to i\pi$ 给出。核差在远处为 $O_{C_0}(e^{-2|t|})$。因此 (9)–(11) 给 (4)。

这个论证只比较两侧可共用的实推进路径。初末时刻可在一个零时磁读数上直接换理论，见[逐窗换律](peeling.md)。

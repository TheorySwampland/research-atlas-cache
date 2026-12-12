# 首态的一阶正流与两端截尾

采用[单标记强入口 (1)、(8)](entrance.md)、[高矩 (1)](power.md)、[单磁窗 (1)](probe.md)、[严格壁臂的两端比较 (5)][compare]、[相邻尺度换元 (1)、(3)][rank]和 07 的[磁归一幂误差 (1)–(3)][power]、[Robin 式 (4)][profile]及各自的候选输入。固定参考 $H$，预测为 $h$，$D h=1$，$\pi$ 为面律，$M=M^H$，$\mu=\pi M$。约定磁二点 $G=g^2$，$g(1)=1$，滑动幂 $1/2<\alpha\le\beta<3/4$，贴壁幂 $1<p<3/2$。在实际磁切线上使用
$$
     N_r=g(r)/\ell(X_{[r]}),\quad
     F_r(f)=N_r\int f(x)v_{r,x}\,d^2x,\quad \rho_x(y)=r^2+|y-x|^2 .
$$
这里 $0<r\le1$。$f$ 非负、有界、紧支，常数可依赖其支撑上界及上确界。

## 联合正流

在中心 $x$、标记 $y$ 及面记录 $\xi$ 上置
$$
     d\Phi_r^f(x,y,\xi)
        =\frac{N_r}{r} f(x)\rho_x(y)D_y v_{r,x}\ d^2x\,\mu(d\xi,dy).
$$
则为非负有限测度。对于 $0<s\le1\le R$，
$$
 \boxed{\begin{aligned}
        \|\Phi_r^f\|&=\lambda_r\langle F_r(f),h\rangle,\\
        \Phi_r^f\{|y-x|\le s\}&\le C s^{p-\beta},\\
        \Phi_r^f\{|y-x|\ge R\}&\le C R^{-p-\alpha}.
 \end{aligned}}                                                       \tag{1}
$$
对每个 $1<q<\infty$ 及每个非负递增或非负递减的面读数 $B$，
$$
                        \int B(\xi)\,d\Phi_r^f
                               \le C_q \|B\|_{L^q(\pi)}.              \tag{2}
$$
递增、递减按[有序类][strict]的有界二次闭包及其单调截断使用。特别对任一固定紧支实光滑面窗 $\varphi$，$\xi(\varphi)$ 在这些测度下有统一的次高斯尾。

只以首态本征式测试 $h$ 即得 (1) 第一行。若 $h_u^x$ 为以 $x$ 为水平中心、长度 $u$ 为单位的标准正磁窗预测，则
$$
       N_r\langle v_{r,x},h_u^x\rangle\le C g(u)\qquad(u>0).
$$
$u<r$ 直接用磁窗二次上盖和滑动幂。$u\ge r$ 时，先改用 $u$ 单位，$N_r/g(u)$ 正好为新场中的 $N_{r/u}$，故由[磁归一幂误差 (3)][power]在窗的正高度上积分得出。当 $r/u$ 与窗的高度可比时直接用上确界也够。由清洁 Harnack 和严格壁臂比较，
$$
    1=D_y h\le
    \begin{cases}
       C s^p D_y h_s^x, & |y-x|\le s,\ 0<s\le1,\\
       C R^{-p}D_y h_R^x,& R\le |y-x|\le 2R,\ R\ge1 .
    \end{cases}
$$
首行将低根从 $s$ 接至一，末行将固定参考窗从一接至 $R$，其余均为固定步比较，可用[两端比较 (5)][compare]的同一证明。因中心在固定紧集，不须移动全局参考。用正梯度，以 $h_s^x$ 或 $h_R^x$ 测本征式，得到近端上盖 $C s^p g(s)$ 和远端单环 $C R^{-p}g(R)$。远环二幂求和即证 (1)。

证明 (2)。取 $C_0\ge\|h\|_\infty$。对有界递增 $B$ 先用 $B_t=P_tB$。它在型域，$D B_t\ge0$。为了在二次位置域作测试，可先把 $B$ 换成递增的紧片条件均值，再作正时间预测，按[首态稿 (2) 的预测逼近][ground]确保位置型域。用 $(h+C_0)B_t$ 测试本征式，两项梯度均非负，留下 $B_t D h$ 的一项得
$$
      \int B_t\,d\Phi_r^f\le \lambda_r E[F_r(f)(h+C_0)B_t].
$$
若 $B$ 递减，用 $(h-C_0)B_t$，梯度的另一项仍非负。由[一致高矩 (1)](power.md)和 Hölder 得 (2) 对某个 $1<q<2$ 的上盖。改用[全部固定阶矩 (1)](moment-tail.md)中的 $q/(q-1)$ 阶矩，就允许任意给定的 $1<q<\infty$。先在有界截断下穷尽面片并送 $t\downarrow0$，沿二次收敛子列在 $\pi$ 下几乎处处收敛，$\Phi_r^f$ 的面边际对 $\pi$ 绝对连续。解除有界截断用单调收敛。对非负窗的正磁尾及负磁尾分别用此式和 Wick 上盖。有号窗分为两份，故亦有次高斯尾。

可将面记录写成任意可数稠密的紧支光滑面窗序列的取值。由 (1)、(2)，这些坐标与 $x,y$ 的联合测度紧，任一极限无 $x=y$ 的质量。具体地，对第 $j$ 个坐标取足够高的截尾门槛，使丢失的质量至多 $\epsilon 2^{-j}$，再用紧区间的可数积。这里只主张所选坐标下的紧性。尤其 (2) 没有把面边际的任意可测集合都按原面概率的小幂上盖。

## 消失的一次位置矩

不乘 $\rho_x/r$ 的原梯度还满足
$$
   E\int \left|N_r\int f(x)(y-x)D_yv_{r,x}\,d^2x\right| M_y
                   \le C r^\gamma,\qquad
               \gamma=\frac1{2+\beta-p}>\tfrac12 .                 \tag{3}
$$
因 $p<3/2<1+\beta$，右边指数小于一。先把位置绝对值放到 $x$ 积分中。距离小于 $s$ 的部分至多 $C s$，由 $D v_{r,x}\ge0$ 及[入口总量 (2)](entrance.md)，也可直接测 $A h$。超过 $s$ 的部分每个 $d$ 量级的环付 $C r/d$ 倍 (1) 的相应质量。$s<d\le1$ 的环按 $d^{p-\beta-1}$ 求和，超过一直接用总量。因此上盖为 $C(s+r s^{p-\beta-1})$，取 $s=r^\gamma$ 即可。

## 一阶候选必须满足的测试

对有界正高度紧支预测 $u_J$，按[单标记强入口 (8)](entrance.md)有
$$
      \int D_y u_J\,d\Phi_r^f
              =\lambda_r\langle F_r(f),u_J\rangle .                  \tag{4}
$$
固定切线与光滑 $f$，沿 $\lambda_r\to\lambda_*$ 的子列，右边趋于 $\lambda_*\langle\xi(f),u_J\rangle$。这里直接在原记录上测试，不把 $D_y u_J$ 当作可数柱坐标下自动连续的函数。因为 $D u_J$ 有确定上界，(1) 使 (4) 的左边可先限于任意紧的分离位置，误差在撤截断后趋零。

若对某个正常数 $c$，仅在这一条子列、对全部有界正高度紧支预测及紧支光滑非负 $f$，在每个分离紧集上有
$$
   \int a(x,y)D_yu_J\,d\Phi_r^f
    \longrightarrow c E\iint a(x,y)f(x)|y-x|^2
                      k(x,y)D_yu_J\,M_1(dx)M(dy)                    \tag{5}
$$
对连续紧支且避开对角的 $a$ 成立，则该切线已有尺度律。确实按 07 [真面入口 (2)][entrance]与 t16x [单环][annulus]、[逐槽强入口 (1)][strong]，右侧在撤截断后等于 $c\langle V(f),u_J\rangle$，其中 $V(f)$ 为[逐槽速度 (1)][velocity]。可取 $a$ 为距离的有限二幂环之和，另乘足够大紧截断。先对固定分离环用磁入口，位置真实梯度在该紧集有界、质量二次矩有限，Cauchy 传递。逐环极限在二次范数可和由单环稿的 (2) 给出。逐环的散度等式也已见 t16x [标记势 (1)][potential]。此处 $2$ 已由 $D P_t \xi(f)/(2t)$ 的入口和 $L_{|y-x|^2}P_t\xi/(2t)$ 的入口相消。由 (1)、(4) 与预测核稠密性便得 $c V(f)=\lambda_*\xi(f)$。按[逐槽判据][velocity]即得所述结论。把这个结果在全部切线上使用可再接[完整选择][selection]的共同上游。

还有标量核对。取光滑非负互隔面窗 $f,g_0$，$d=|x-z|$，则
$$
  \lim_{r\downarrow0,\,\lambda_r\to\lambda_*}
       \frac1r\langle A F_r(f),\xi(g_0)\rangle
            =\lambda_*\iint\frac{f(x)g_0(z)G(d)}{d^2}\,d^2x\,d^2z . \tag{6}
$$
这与 07 [推进偶极 (2)][dipole] 的第一行相同，此处只列无幂误差的双窗版本。由[Robin 式 (4)][profile]，左边取极限前正好是
$$
      \lambda_r\int f(x)N_r
           \left\langle v_{r,x},\xi\left(\frac{g_0(\cdot)}{r^2+|\cdot-x|^2}\right)
                       \right\rangle d^2 x.
$$
在固定分离片上权函数一致收敛，配对的双线性核非负，按非负大窗测试有一致总量界。以有限分离和一致逼近权函数，用[首态幂误差 (1)][power]传极限即得 (6)。若 (5) 成立，按 $cV=\lambda_*\xi$ 与[逐槽速度 (2)][velocity]，(6) 右侧也等于 $-c\iint f(x)g_0(z)G'(d)/(2d)\,d^2x\,d^2z$，故该切线 $G$ 已须为纯幂。这个核对没把 $M$ 绝对连续的测试直接延伸到与它互奇异的 $M_1$ 端。

当前只得到 (1)–(4)、(6)，未证 (5)。已知 (4) 是流的散度，(1) 排除了接触项和空间远尾；仍需在分离片识别记录与标记的联合权。

[compare]: ../../harnack/rotation/affine.md
[rank]: ../../../20261211-ising-c4-05/energy/rank.md
[power]: ../../../20261211-ising-c4-07-radial-comparison/exterior/power.md
[profile]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md
[strict]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/strict.md
[ground]: ../../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md
[entrance]: ../../../20261211-ising-c4-07-radial-comparison/shell/entrance.md
[annulus]: ../../../20261211-ising-kac-fold/generator/annulus.md
[strong]: ../../../20261211-ising-kac-fold/generator/strong.md
[velocity]: ../../../20261211-ising-kac-fold/generator/velocity.md
[selection]: ../ground/selection.md
[dipole]: ../../../20261211-ising-c4-07-radial-comparison/exterior/dipole.md
[potential]: ../../../20261211-ising-kac-fold/generator/potential.md

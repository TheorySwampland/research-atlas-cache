# 首态的平移平均在近对角不集中

采用[首态转动误差 (1)–(5)](transport.md)、[跨切线紧性 (2)](compact.md)、主端[首态位置尾 (3)](../../shell/ground/tail.md)、c4-05 [清洁中转 (1)](../../../20261211-ising-c4-05/relay.md)、c4-07 [首态投影下盖 (1)](../../../20261211-ising-c4-07-radial-comparison/review-heat/ground.md)及各自候选输入。$g_X(s)$ 是磁单位，$1/2<\alpha\le\beta<3/4$ 为[滑动幂](../../rigidity/upper.md)与[严格上幂](../../higher/bootstrap.md)给出的两端指数。只需在 $T\ge s$ 时有
$$
         c(s/T)^\beta\le g_X(T)/g_X(s)\le C(s/T)^\alpha .
$$
$M_r(L)=\int_{|x|\le L}\langle v_r,\tau_x v_r\rangle\,d^2x$ 采用[转动误差稿](transport.md)的记号。$v_r$ 是半径 $r$ 的单位二次位置首态，按递增方向定号。下述常数均可在实际切线上统一。

## 结论

对 $0<r\le s\le T$ 有
$$
          \boxed{\quad
             M_r(s)\le C (s/T)^2
                         \frac{g_X(s)^2}{g_X(T)^2}\,M_r(T)
                    \le C'(s/T)^{2-2\beta}M_r(T).
               \quad}                                                \tag{1}
$$
对 $0<s<r\le T$，第二个幂次上盖仍成立。特别对每个实光滑紧支窗 $\phi$，令
$$
           U_r(\phi)=\frac1{\sqrt{M_r(1)}}\int \phi(x) v_{r,x}\,d^2x,
                              \qquad 0<r\le1 .
$$
则 $U_r(\phi)$ 在变化切线上强预紧，$\phi\ge0$ 且不为零时范数还有统一正下盖。物理半群在零的一致模可取
$$
          \boxed{\quad
        \|(I-P_t)U_r(\phi)\|_2^2\le
                    C_\phi t^{(2-2\beta)/(4-2\beta)}
                                      \qquad(0<t\le1).
               \quad}                                                \tag{2}
$$
不需要 $J_i v_r=r\partial_i v_r$，也不要求先验知道平均的弱极限只读哪个区域。

## 一条远磁腿的下盖

固定一枚标准正磁体窗，尺度 $s$ 时的预测记为 $h_s$，用该尺度的 $g_X(s)$ 归一。对任意实际切线上的中心化递增类变量 $Y$，$|x|\le T$、$0<s\le T$，
$$
              \langle\tau_xY,h_{4T}\rangle
                  \ge c\frac{g_X(T)}{g_X(s)}\langle Y,h_s\rangle .  \tag{3}
$$
这里的 $Y$ 可为沿任一实现序列的递增有界原格读数强极限的二次闭包；不要求其支持有界。取 $h_s$ 窗的一个格站 $z$ 平移到 $x$ 上方，以该站为心取半宽 $c_*s$ 的清洁立方；选择标准窗支在中心高度 $2s$、半宽 $s/10$ 内。完整底面和 $h_{4T}$ 读数都在该盒外。由[清洁中转 (1)](../../../20261211-ising-c4-05/relay.md)，
$$
        \operatorname{Cov}(\tau_xY,\sigma_w)
          \ge c\frac{\operatorname{Cov}(\tau_xY,\sigma_z)
                              \operatorname{Cov}(\sigma_z,\sigma_w)}
                           {g(s)^2}
$$
对 $h_{4T}$ 中任意站 $w$ 成立，这里暂按共同格距换算。$z,w$ 间距可比于 $T$，对应二点不小于 $c g(T)^2$。按两窗平均，除磁单位后即得 (3)。固定各几何再取格极限，最后取二次闭包。亦可直接对格上每个 $x$ 的平移作有界支撑平均，靠平移连续性传递。

若 $Y$ 非零，则 $\langle Y,h_1\rangle>0$。否则对任意一枚正高度小磁窗 $J$，在 $J$ 中的点取小清洁盒，以 $h_1$ 中与之有正距的一部分窗作另一端，同一中转给 $\langle Y,u_J\rangle=0$。实际可先选若干固定互隔的子窗，对 $J$ 逐小片分解，利用各分量与 $Y$ 的非负协方差即可。向面逼近得到对所有非负面磁窗的零配对。对有限个此类窗的有界 Lipschitz 柱函数 $G$，一枚足够大的正线性组合加减 $G$ 均递增，故由 FKG 有 $\langle Y,G\rangle=0$。面柱稠密，矛盾。这个结论也适用于一列递增变量的中心化非零强极限，因为与固定有限正窗、递增柱的 FKG 及中转不等式均按强收敛传递。

由上游首态投影下盖和换元，$\langle v_r,h_r\rangle\ge c>0$。将 (3) 用于 $v_r$ 并按 $|x|\le T/2$ 积分，另一边用 Cauchy 和 $\|h_{4T}\|_2\le C$，得
$$
             M_r(T)\ge c T^2\frac{g_X(T)^2}{g_X(r)^2}
                         \qquad(T\ge r).                           \tag{4}
$$
这里 $\|\int_{|x|\le T/2}v_{r,x}\,d^2x\|^2\le C T^2M_r(T)$ 是非负平移核的直接积分。

## 一条具有近对角幂上盖的序列

固定 $0<\gamma<2-2\beta$。先考虑任一列切线、$r\le1$，上有
$$
             M_r(s)\le C_0 s^\gamma M_r(1)
                                         \qquad(0<s\le1).            \tag{5}
$$
则 $U_r(\phi)$ 二次有界，由[平移核 (3)](transport.md)对固定支撑半径的上盖。若 $\phi$ 非负且不为零，$\int\phi(x)\phi(x+z)\,d^2x$ 在原点邻域有正下盖，故同一倍增上盖反向使用表明 $\|U_r(\phi)\|_2\ge c_\phi$。对一枚固定支撑半径 $L\ge1$，(5) 和[转动误差 (4)](transport.md)给
$$
       \|(I-P_t)U_r(\phi)\|_2^2
               \le C_{\phi,C_0}
                 \left(e^\gamma+\frac{t^2+r t}{e^2}\right)
                             \quad (0<e<1,\ 0<t\le1).              \tag{6}
$$
确实 $(I-P_t)^2\le I-P_t$，相应二点差逐个非负，可按 $|x-z|\le e$ 与外部拆分。内片用 (5)，外部取 $M_r(2L)/M_r(1)$ 的统一上盖即可。选 $e=t^{1/(2+\gamma)}$。对非负窗再用[首态位置尾 (3)](../../shell/ground/tail.md)，
$$
             \int \operatorname{dist}(y,Q_L)^2
                  |D_y U_r(\phi)|^2d\mu
                                  \le r\lambda_r\|U_r(\phi)\|_2^2 .
$$
对有号窗分成两枚非负光滑窗，由三角不等式即可。由[跨切线紧性 (2)](compact.md)得沿任何切线收敛子列的强预紧。

## 选择最集中半径

现在证明 (5) 在全部切线上有统一常数。反设失败。取一列切线及 $0<r_n\le1$，使
$$
       \max_{0<s\le1}\frac{M_{r_n}(s)}{s^\gamma M_{r_n}(1)}
                                          \longrightarrow\infty .
$$
因为 $M_r(s)\le\pi s^2$，最大值在正半径 $s_n$ 取得。$M_r$ 单调，故 $s_n\to0$。由 (4) 及滑动幂，$M_{r_n}(1)\ge c r_n^{2\beta}$，所以
$$
                s_n^{2-\gamma}/r_n^{2\beta}\to\infty,
                         \qquad r_n/s_n\to0 .
$$
把 $s_n$ 作为长度单位，在相应实际切线 $X_{n,[s_n]}$ 上以 $b_n=r_n/s_n$ 表首态半径。由[换元 (5)](transport.md)，新质量 $M$ 满足
$$
             M_{b_n}(L)\le L^\gamma M_{b_n}(1)
                               \quad(0<L\le1/s_n).                   \tag{7}
$$
按实际切线的紧性取收敛子列。对固定非负非零、支在单位片内的 $\phi$，上一节给出 $U_{b_n}(\phi)$ 的非零中心化强极限。它满足 (3) 所用的有序比较，因为 $v_{b_n}$ 在递增类二次闭包中，非负权平均可由正有限和逼近。故
$$
                          \liminf_n\langle U_{b_n}(\phi),h_1\rangle>0.
$$
对每个固定 $L\ge2$，由 (3)，
$$
  \left\|\int_{|x|\le L}\tau_x U_{b_n}(\phi)\,d^2x\right\|_2^2
                                     \gtrsim L^4 g_{X_{n,[s_n]}}(L)^2
                                     \gtrsim L^{4-2\beta}
$$
在所取子列上成立，常数与 $L$ 无关。而同一范数平方按非负平移核和支撑，至多
$$
        C_\phi L^2 M_{b_n}(4L)/M_{b_n}(1)
                                  \le C'_\phi L^{2+\gamma}
$$
其中固定 $L$ 后 $n$ 充分大，以便 $4L\le1/s_n$。因 $\gamma<2-2\beta$，取大 $L$ 矛盾。证得 (5) 在所有切线上一致成立。

## 取回磁单位

由已证的预紧、非零下盖及 (3) 的严格性，对于上述固定 $\phi$，
$$
                 \inf_{X,\ 0<r\le1}\langle U_r(\phi),h_1\rangle>0 .
$$
否则沿一条反例序列取强极限即矛盾。故上节对 $L\ge2$ 的大窗下盖不再依赖所取子列，对任意 $r\le1$ 都有 $M_r(4L)/M_r(1)\ge c L^2 g_X(L)^2$。取 $s$ 为长度单位，当 $T/s\ge8$ 时取 $L=T/(4s)$，由固定倍率比较即得 (1) 首式。其余倍率由 $M_r$ 单调和磁单位可比性。若 $s<r\le T$，用 $M_r(s)\le\pi s^2$ 和 (4) 得 $M_r(s)/M_r(T)\le C(s/T)^2(T/r)^{2\beta}\le C(s/T)^{2-2\beta}$。于是 (6) 可直接用 $\gamma=2-2\beta$，证 (2)。

这些估计给出了归一化的空间平均和其所有平移的受控二次极限。$M_r(1)$ 本身是否与 $g_X(r)^{-2}$ 双向可比，以及每个平均极限是否为同一面磁场的常数倍，此处均未断言。

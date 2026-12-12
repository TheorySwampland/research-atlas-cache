# 精确边权的远端标定

沿用[双后验及平方余项](metric.md)、[披露响应矩](reveal.md)和[磁荷](charge.md)全部输入，另用 t15g [有号收缩 (4)–(7)](../../20261211-ising-c4-03-even-channel/annealed.md)、t15j [两站差 (1)、(3)](../../20261211-ising-c4-05/evolution/hessian.md)及[保留一根振幅 (4)](../../20261211-ising-c4-05/evolution/loss.md)。各项为同题候选稿，本页在无限原格。

## 目标式

对格面上的柱函数 $f$，记
$$
   \mathcal E_U(f)=E_\pi\sum_j U_j(D_j f)^2,\qquad
   \mathcal D(f)=\langle f,(I-T^2)f\rangle_\pi,
        \qquad \mathcal Q(f)=\mathcal E_U(f)-\mathcal D(f).
$$
$U_j$ 如[双后验 (2)](metric.md)，$D_j$ 为正减负的半差。柱函数按 $\mathcal E_U+\|\cdot\|_2^2$ 闭合。可闭性由单站翻号在 $\pi$ 下有统一有界密度比、$0<U_j<\infty$ 几乎处处逐站得到，再取可数直和。按[双后验 (6)](metric.md)，$\mathcal Q\ge0$。其中的等式也适用于连续且 $\sum_j\|D_j f\|_\infty^2<\infty$ 的函数，因柱截断填定远端后，$E_\pi U_j$ 有统一上盖，按逐站支配及平方可和尾通过。

令 $F$ 读一批有限格点，绝对值不超过一，支撑高度至少 $h\ge1$，水平投影含于半宽 $R\ge1$ 的方片 $B$。写 $f=E[F\mid\text{零层}]$，$b=1+R/h$。则有 $\delta>0,C<\infty$ 与 $F,h,R$ 无关，使
$$
        \boxed{\qquad 0\le\mathcal Q(f)\le C b^4 h^{-1-\delta} .
                    \qquad}                                      \tag{1}
$$
允许 $F$ 为高度 $h$ 的任一整片的有界读数。这里有号 $F$ 的位置、规模和内部复杂度均可随 $h$ 改变。

## 一根的记录变化

置 $d_j=h+\operatorname{dist}(j,B)$，取最大范数。$n_j$ 为 $d_j$ 的一个充分小固定倍取整，至少一。令
$$
    x_j(\eta)=D_j f(\eta),\qquad
    H_j(\eta)=\frac{h_j^{n_j}(\eta)}{g_{n_j}},\qquad
    a_j(\eta)=x_j(\eta)/H_j(\eta) .
$$
先处理 $h$ 大于某固定整数。$H_j$ 与侧顶振幅 $\alpha_j^\eta(d_j)$ 逐图样可比，见[磁荷 (4)](charge.md)。$a_j$ 一致有界，由[单站系数](../../20261211-ising-c4-05/evolution/calibration.md)约掉相同因子后，把 $F$ 在侧顶壁条件化并用有号振幅比较。$E_\pi H_j^2\lesssim d_j^{-3}$，$H_j\lesssim d_j^{-p}$ 及
$$
       \sum_j E_\pi H_j^2\lesssim b^2 h^{-1},
       \qquad\sum_j d_j^{-2p}\lesssim b^2 h^{2-2p}.                \tag{2}
$$
预测 $f$ 关于底面连续，梯度的上确界平方可和。对固定 $h$ 有界的情形直接用 $\mathcal Q\le\mathcal E_U$，逐站 $\|D_j f\|_\infty\le C d_j^{-p}$、$E U_j\le C$ 和第二式即可。

对任一固定前层输入 $\xi$，以下后验方差只在 $\eta\sim T(\xi,\cdot)$ 求。有一致 $\epsilon>0$ 使
$$
 \boxed{\qquad
               \operatorname{Var}_{\nu_\xi} a_j
                              \le C b^2 h^{-\epsilon}.
       \qquad}                                                     \tag{3}
$$
为证，先有两种记录改变界。仅改水平 $Q_l(j)$ 内的面，$1\le l\ll d_j$，$a_j$ 的上确界变动至多 $C(l/d_j)^\lambda$，某个 $\lambda>0$。用半差的单站系数消去，将 $a_j$ 写成第一层根与 $F$ 的条件协方差除以该根与轴站 $\sigma_{(j,n_j)}/g_{n_j}$ 的条件协方差。按 t15g [有序收缩 (5)](../../20261211-ising-c4-03-even-channel/annealed.md)可把根升到高度 $T_0\asymp n_j(l/n_j)^\theta$ 的清洁轴点。具体同该稿 (6) 第二式，首端为第一层单站时用 (5) 的 FKG 有序差配对，不损失其振幅。靠近 $j$ 的 $l$ 片填定后按该稿 (7) 第二式，代价至多
$$
 C[(T_0/n_j)^\eta+(l/T_0)^{\lambda_0}(n_j/T_0)^D] .
$$
取 $\theta$ 充分小即得所述幂。半径比有界时用有界性即可。

仅翻动 $k$ 的单站时则有
$$
             |D_k a_j|\le C(d_{jk}^{-p}+d_k^{-p}),\qquad
                         d_{jk}=1+|j-k|.                          \tag{4}
$$
分母相对变动用[响应比的对数改动 (3)](../../20261211-ising-c4-05/evolution/ratio.md)。对分子的 $D_k D_j f$，若 $d_{jk}\le c d_j$，用[两站差 (3)](../../20261211-ising-c4-05/evolution/hessian.md)保留 $j$ 端的振幅。确切地，两近端的条件中心化积投到共同半宽 $4d_{jk}$ 壁后，一次范数至多为两份近端振幅积的固定倍。$F$ 在壁外按[相对振幅 (1)](../../20261211-ising-c4-05/oscillation.md)多得从 $4d_{jk}$ 到 $n_j$ 的振幅。此项与 $j$ 端近振幅相乘至多 $C H_j$，$k$ 端近振幅至多 $C d_{jk}^{-p}$。将两站场在有限区间作插值只付固定倍。若 $d_{jk}>c d_j$，则 $d_k\le d_j+d_{jk}\le C d_{jk}$，在 $j,k$ 分别取半宽为各自 $d_j,d_k$ 的小固定倍的半盒，使两半盒互隔并避开 $F$。两份条件中心化预测的积至多 $C H_j d_k^{-p}$。这就给 (4)。$k=j$ 时半差本身不读该站。

把 $Q_l(j)$ 内的记录填成固定图样，所得函数在外站仍有同一 (4)。用 t15j [条件 Poincaré](../../20261211-ising-c4-05/layer.md)及 (2)，得
$$
          \operatorname{Var}_{\nu_\xi}a_j
                  \le C[(l/d_j)^{2\lambda}+l^{2-2p}
                                          +b^2 h^{2-2p}] .
$$
取 $l=\lfloor\sqrt h\rfloor$ 即为 (3)。

## 近处两根之差

取 $d=d_{jk}\le h^\theta$，这里 $\theta>0$ 将在末节另取。两根都用 $j$ 的同一参考远点，即
$$
   H_{k;j}(\eta)=D_k T^{n_j} v_j(\eta)/g_{n_j},\qquad
                        a_{k;j}=x_k/H_{k;j}.
$$
有
$$
                  |a_{k;j}-a_j|\le C(d/d_j)^\lambda .            \tag{5}
$$
给定面时，在中心 $j$、半宽 $4d+O(1)$ 的侧顶壁上使用[有序差 (5)](../../20261211-ising-c4-03-even-channel/annealed.md)，两根的自旋各与该有序差配对。两次 FKG 分别使误差乘各自与参考站的协方差，再除以相同协方差即可。这给 (5)，无需比较两根绝对振幅的大小。

在[双后验](metric.md)的同一 $\xi,s$ 下，任取有限 $q\ge1$，有某组 $D,\epsilon'>0$ 使
$$
 \begin{split}
   \|H_j(\eta)\|_q+\|H_{k;j}(\zeta)\|_q
                                   &\le C_q d^D H_j(\xi),\\
   \|R_{jk}\|_q+\|1/R_{jk}\|_q &\le C_q d^D,\\
   \|H_{k;j}(\zeta)-R_{jk}H_j(\eta)\|_q
                 &\le C_q d^D h^{-\epsilon'} H_j(\xi).
 \end{split}                                                       \tag{6}
$$
这些式子是[同层比值 (2)](../../20261211-ising-c4-05/evolution/ratio.md)及[相邻层 (2)](../../20261211-ising-c4-05/evolution/doob.md)的直接定量形式。具体将 $H_{k;j}(\zeta)/H_j(\xi)$ 分成 $H_j(\zeta)/H_j(\xi)$ 与 $H_{k;j}(\zeta)/H_j(\zeta)$。前比趋于 $Q_{jj}(\xi,\zeta)$，后比趋于 $r_{kj}(\zeta)$，误差依次为 $O_q(h^{-\epsilon'})$ 和 $O(d^D h^{-\epsilon'})$。乘积主项为 $Q_{jk}(\xi,\zeta)$。同理 $H_j(\eta)/H_j(\xi)$ 的极限主项为 $Q_{jj}(\xi,\eta)$。应用 Hölder 即得末行。整个比较只用两条边际相同，无须它们在给定 $\xi$ 后独立。

由 (3)、(5) 及一致有界性，$a_{k;j}(\zeta)-a_j(\eta)$ 的任意固定有限阶范数至多 $C_q b\,d^D h^{-\epsilon_q}$。将 $x_k=a_{k;j} H_{k;j}$ 代入，因而
$$
 \left\|\sqrt{R_{jk}}x_j(\eta)-
             x_k(\zeta)/\sqrt{R_{jk}}\right\|_4
             \le C b\,d^D h^{-\epsilon_1} H_j(\xi) .             \tag{7}
$$
各个幂只需固定有限组高阶矩，可统一增大 $D$ 并缩小 $\epsilon_1$。

## 余项

用[平方差 (6)](metric.md)。在给定前层 $\xi$ 下，两根 $d\le h^\theta$ 时，以 (7) 的四次范数控制平方项，两份核用四次范数，乘未披露站 $p_i(s)^{-1}\lesssim e^{2s}$，每项上盖为
$$
      C e^{-2s}K_0^\xi(i,j) K_0^\xi(i,k)
                      b^2 h^{-2\epsilon_1+2D\theta} H_j(\xi)^2 .
$$
按 $i,k$ 求和只花固定常数。

对 $d>h^\theta$，交换两份图样和 $j,k$ 后只需估计一项 $C R_{jk} x_j(\eta)^2$。此处保留响应比的实际量级，$\|R_{jk}\|_q\le C_q r_{kj}(\xi)$，由[双后验 (4)](metric.md)的证明；又 $\|x_j(\eta)\|_q\le C_q H_j(\xi)$。于是各项由
$$
   C e^{-2s} K_0^\xi(i,j) K_0^\xi(i,k)
                       r_{kj}(\xi)H_j(\xi)^2
       \le C' e^{-2s} H_{ij}H_{ik} H_j(\xi)^2
$$
上盖。这里 $H_{ij}=d_{ij}^{-2p}$ 和单下标 $H_j$ 含义不同。$H^2\le C H$ 逐项成立，因为卷积中至少有一条边长于总距的一半。故在 $d>h^\theta$ 上按 $i,k$ 求和至多花 $C h^{-\theta(2p-2)}$。最后按时间积分，按前层平均并对 $j$ 用 (2)，取 $\theta>0$ 足够小即证 (1)。

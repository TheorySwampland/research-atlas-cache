# 反向伸缩的最优夹角在无尺度律处恰为二阶

ising-c4-04，Lacia。接 [斜率稿 (1)–(7)](slope.md)，另用本端子任务 [保正酉换元 (1)](gradient/unitary.md) 及 [混合输入](gradient/input.md)、[外相容响应](gradient/exterior.md) 的候选输入。沿用 $X,\mathcal K,U_h,\sigma_h,P_X,F_X,Q_h,H_h,K_h,D_h,R_h$ 的记号。以下不要求压强在剂量或伸缩方向上可微。

在同一耦合强度一上定义
$$
       A_h(X)=\min_{v\in\mathbb R}
          \frac{e^{3h}P_X(e^v)+e^{-3h}P_X(e^{-v})}{2}
                    -P(U_hX,U_{-h}X;1) .
$$
若 $X$ 无尺度律，则对充分小的 $|h|>0$ 有
$$
       \boxed{\qquad
          c_X h^2\le A_h(X)\le C h^2,\qquad
          c_X h^2\le R_h(X)\le C h^2 .
          \qquad}                                                  \tag{1}
$$
对有尺度律的 $X$，两个量恒为零。$C$ 可对全部 $\mathcal K$ 一致。是否存在实际切线使两个量为严格正，仍待判定。

## 证明

令 $v_h$ 取所定义的极小点。由 [斜率稿](slope.md#优化-cauchy-的精确界) 的论证，$|v_h|\le3|h|$。因此 $A_h$ 恰为两份信号
$$
             e^{v_h/2} U_hX,\qquad e^{-v_h/2}U_{-h}X
$$
在 [酉换元 (1)](gradient/unitary.md) 中的 $d_2$。两份空间尺度参数相差 $2h$，而两份对数振幅相差 $3h+v_h$。当 $X$ 无尺度律，所引严格二次下界给 (1) 第一项的下盖。上盖只用 $v=0$ 和 [单轴凸性 (5)–(6)](gradient/slice.md)。

在 $Q_h(K_h)=1$ 的最小点 $v$ 也有 $|v|\le3|h|$。这时用信号 $e^{(K_h+v)/2}U_hX,e^{(K_h-v)/2}U_{-h}X$，得到
$$
    c_X h^2 \le 1-P(U_hX,U_{-h}X;e^{K_h})
             =P(U_hX,U_{-h}X;e^{H_h})
                        -P(U_hX,U_{-h}X;e^{K_h})
             \le C R_h .
$$
末步用紧剂量上的 [压强一致 Lipschitz 界](gradient/layer.md) 及 $K_h,H_h=O(h^2)$。$R_h$ 的上界已在斜率稿得到。如果 $X$ 有维数为 $\Delta$ 的尺度律，则 $e^{v/2}U_hX=e^{-v/2}U_{-h}X$ 在分布上成立，取 $v=(2\Delta-3)h$ 即可。于是 $A_h=0$，且 $\sigma_{\pm h}X=X$，由 $0\le R_h\le D_h$ 得另一项为零。

## 平均上的符号

若同意 07 的 [非定常轨道测度 (1)–(2)](../20261211-ising-c4-07-radial-comparison/orbit/average.md) 及其前提，则 C 失败时，取该端给出的不变测度 $\mu$ 到当前压强单位。它在 $\mathcal U$ 即无尺度律开集上非零。任意 $h_j\to0$，$h_j\ne0$，都有
$$
    \liminf_j\int_{\mathcal U}R_{h_j}\,h_j^{-2}\,d\mu
            \ \ge\int_{\mathcal U}\liminf_j R_{h_j} h_j^{-2}\,d\mu>0 .
                                                                    \tag{2}
$$
右边可为无穷大。$A_h$ 同样成立。由 [斜率稿 (3)](slope.md) 加上一份正测度，可把 (2) 的左边换成 $D_h$ 并在下界加入
$\frac12\int (dT/dm)^2\,dm$。先在两项都乘一枚连续非负紧支测试，用 (3) 与 Fatou，再以测试递增到一即可。

对给定 $h$，若 $H_h$ 的正部可积，则 $\int H_h\,d\mu=\int D_h\,d\mu$。这是 [单位压强 (6)–(8)](gradient/flow.md) 的单步截断论证，利用 (1) 中的压强单位差在不动点上与一枚二点比完全相合。若正部不可积，取上积分为正无穷。故 C 失败推出
$$
   \boxed{\qquad
       \liminf_{h\to0} \ h^{-2}
            \overline{\int}_{\mathcal U}
                       \log\lambda(U_h X,U_{-h}X)\,d\mu>0 .
                \qquad}                                           \tag{3}
$$
此处 $\lambda$ 为达到单位压强的正耦合强度。单条无尺度律轨道上 $H_h$ 允许为负；式 (3) 只论指定的轨道平均。若能对这份测度沿任意一列小伸缩把该左端压到零，即足以证明完整 C。比 [有限步判据 (4)](gradient/flow.md) 放宽为容许小于二阶的误差，且无需两步不可公度。这里没有获得该上界。

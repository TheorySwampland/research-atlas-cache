# 单层的非负半差可以几乎处处用满预算而磁荷按幂消失

本页排除一种给[弱键判据](../contact.md)作下盖的办法。沿用 t13s 的[三支拆分](../../20261211-tangent-uniqueness/rigidity/partition.md)、[非负梯度](../../20261211-tangent-uniqueness/fk/flow.md)、[固定倍率分解](../../20261211-tangent-uniqueness/transport/tree.md)和[磁响应差距](../../20261211-tangent-uniqueness/transport/rigidity.md)的思想与前件。这些输入不假设 C。下文把单层的两种系数放进同一棵树，额外保留逐站一致上界和固定幂速度。

## 原格反例

$R$ 为整数，$g_R^2=G(0,R e_1)$。可直接读原格自旋 $\sigma_i$，或读观测叶 $Y_i\in\{\pm1\}$，其给定自旋后的均值为 $\theta\sigma_i$，各叶独立。允许任意 $\theta_0\le\theta\le1$，其中 $\theta_0>0$ 固定。磁荷 $\ell$ 一律用原格的远端自旋定义，故 $\ell(Y_i)=\theta$。记
$$
       D_i F=\tfrac12(F(Y^{i,+})-F(Y^{i,-})).
$$
则有非负权 $w_i$ 支撑于 $B_R$，$\sum_i w_i=1,\ \max_i w_i\le C R^{-3}$，以及只读这些站的递增奇函数 $F_R$，在**所有**配置逐站有 $0\le D_i F_R\le w_i$，且
$$
 \boxed{\quad
   \ell(F_R)+g_R^{-1}\|F_R\|_2+
                 \sum_i E(w_i-D_i F_R)\le C R^{-c}.
 \quad}                                                             \tag{1}
$$
相反，$\sum_i w_iY_i-F_R$ 在每站也递增，磁荷趋于 $\theta$，但平均半差总和趋零。取一列固定正强度的连续高斯噪声 $Y_i=\theta\sigma_i+W_i$，以普通偏导代替 $D_i$，(1) 仍成立。

## 两套系数的相对误差

对一个只读半径 $r$ 的递增奇函数 $V$，记
$$
       H_V=\sum_i D_i V,\qquad
       \alpha=\ell(V),\qquad d=E H_V .
$$
保留两个不变量
$$
               \|V\|_2\le C_1\alpha g_r,\qquad
               \|H_V\|_2\le C_2 d .                                \tag{2}
$$
从 $V=Y_0$ 开始，$\alpha=\theta,d=1$。取非负光滑概率窗 $\phi$，支撑在单位盒内，有正平台。取整数倍率 $L$ 充分大，$s=Lr$，$p_s$ 是 $\phi(\cdot/s)$ 的格化概率权，$\max p_s\le C s^{-3}$。写
$$
       W=\sum_j p_s(j) V\circ\tau_j,\quad
       M_s=\sum_j p_s(j)\sigma_j,\quad A_s=E|M_s|\asymp g_s .
$$
$W$ 两个系数不变，$H_W$ 正是 $H_V$ 的同一平滑。由[相对平滑 (3)](../../20261211-tangent-uniqueness/transport/tree.md)的单层格版，
$$
          \|W-\alpha M_s\|_2\le C C_1 L^{-\eta}\alpha g_s .
 \tag{3}
$$
附带私有噪声时，远距配对先将私有噪声积分掉，近对用 (2)，证明不变。

另一方面[双盒相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)给
$$
 \|H_W-d\|_2^2
          \le C(C_2^2L^{-3}+L^{-2a})d^2,\qquad
       c(u/v)^b\le g_v/g_u\le C(u/v)^a,\quad \tfrac12<a\le b<\tfrac34 .
 \tag{4}
$$
事实上对两枚相距 $t\ge C r$ 的 $H_V$，协方差绝对值至多 $C(g_t/g_r)^2d^2$，因为 $H_V$ 非负。其余近对至多 $C_2^2d^2$，占权 $O(L^{-3})$。这一步保住了可能极小的 $d$。

## 分支与逐站预算

取 $J(u)=\sin(\tau u)$，$\tau>0$ 固定充分小。由[单层的严格差距](../../20261211-tangent-uniqueness/transport/rigidity.md)在原格上的证明，$U=M_s/A_s$ 满足
$$
             A_s\ell(J(U))-E J'(U)\ge c_*>0                         \tag{5}
$$
对所有充分大 $s$ 成立。令 $V_\pm=W/2\pm\epsilon\,\alpha A_s J(W/(\alpha A_s))$，固定 $\epsilon>0$ 使两个标量变换的导数都在 $[1/4,3/4]$。故各子函数递增、奇，两个子函数之和为 $W$。由 FKG 与标量函数单调性，子支的 $\alpha_\pm,d_\pm$ 分别在父系数的四分之一至四分之三之间。由 (3)、磁荷在半径 $2s$ 上的 $C/g_s$ 算子范数和 (4)，
$$
 \begin{aligned}
  \alpha_+/\alpha &=\tfrac12+\epsilon A_s\ell(J(U))
                                      +O(C_1 L^{-\eta}),\\
       d_+/d &=\tfrac12+\epsilon E J'(U)
              +O(C_1 L^{-\eta}+C_2 L^{-3/2}+ L^{-a}+\lambda_s).
 \end{aligned}                                                       \tag{6}
$$
后式在连续梯度情形由链式法则直接得到，$\lambda_s=0$。具体先用 (4) 将 $H_W/d$ 移成一，再用 (3) 将 $W/(\alpha A_s)$ 换为 $U$。

二元叶需处理链式法则的误差。深度 $j$ 从零开始，节点的逐点半差上界为前面全部平滑核的卷积，权和一。这由每次变换的 Lipschitz 常数至多一得到。再卷以 $p_s$ 后 $\max_i D_i W\le C s^{-3}$。由 $J'$ 的 Lipschitz 界，将 $i$ 的有限差商换成在实际样本处的导数时，总误差至多
$$
          C\,\frac{s^{-3}}{\alpha A_s}\,H_W.
$$
所以 (6) 可取 $\lambda_s=C s^{-3}/(\alpha A_s)$。因 $\alpha\ge\theta_0 4^{-j}$，初始 $r=1$，随后改用 $r'=2s$，有 $\lambda_s\le C_{\theta_0}4^j s^{-3+b}$，对所有深度一致为小量。

(2) 可逐步保持。先取 $C_1$ 充分大，$\|W\|_2\le C'\alpha g_s$ 由 (3) 在 $C_1L^{-\eta}$ 足够小时成立，且 $g_s\asymp g_{2s}$。子支 Lipschitz 常数及系数下界即可保持第一项。再取固定 $C_2\ge6$，使 (4) 右侧小于 $d^2$，则 $\|H_{V_\pm}\|_2\le(3/4)\|H_W\|_2\le3d/2\le C_2 d_\pm$。最后令 $L$ 足够大使 (6) 的全部误差小于 $\epsilon c_*/2$。各节点两个系数沿正支的分配比例差至少 $\epsilon c_*/2$。

## 叶节点合并

走到 $r=(2L)^j$ 不超过 $R$ 的最后一层。由[固定倍率树 (9)](../../20261211-tangent-uniqueness/transport/tree.md)，
$$
                 \sum_{\rm leaf}\sqrt{\alpha_i d_i}
                      \le(1-c_0)^j\sqrt\theta\le C R^{-c}.
$$
把满足 $d_i\ge\alpha_i$ 的叶加成 $F_R$。所有叶之和恰为 $\sum_i w_iY_i$，其中 $w$ 是各级格化概率核卷积，最后一个核给 $\max_i w_i\le C R^{-3}$。叶的单调性给逐站预算。$\ell(F_R)$ 及 $1-EH_{F_R}$ 均由上式控制，(2) 和 $g_r\asymp_L g_R$ 给二范数项。这证明 (1)。

若须把权改为预定非负光滑宏观窗的格化质量，可先使上述操作半径为 $\lfloor R^{1/2}\rfloor$，再整体按宏观窗内缩少许的正权平移平均。更精确地，取格化概率 $v_i$，$\max v_i\le C R^{-3}$，最近邻差至多 $C R^{-4}$，用 $\inf_{|z-i|\le R^{1/2}}v_z$ 作第 $i$ 个平移的权，和为 $1-O(R^{-1/2})$，卷积后预算逐点至多 $v$。对二范数可直接重做 (3) 的单层平滑，宏观半径 $R$，近区用 (2)，远区用真实磁荷余项。亦可取操作半径 $R^{1-\epsilon'}$，先用 (1) 及 $g_{R^{1-\epsilon'}}/g_R\le C R^{b\epsilon'}$，取小 $\epsilon'$ 后三角界即可，内缩误差为 $O(R^{-\epsilon'})$。

因此单靠典型样本上的单层梯度预算，即使它处处具有统一上界，也不能下盖[弱正键](../contact.md)中的磁响应。这里构造的是一层读数，没有得到两层差表上的同一分支同时区分两种磁荷。

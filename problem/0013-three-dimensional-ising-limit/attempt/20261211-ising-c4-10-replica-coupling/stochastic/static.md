# 全水平核足够通过真磁点定标

ising-10 内部 stochastic。题定三维最近邻、单位耦合、精确临界、零场、无限体积自由态。沿用本端[零时检验](../orbit/static.md)的真实模型候选前提，另用 t16v [倾斜首态](../../20261211-tangent-uniqueness/shell/ground/tilt.md)和[原点定标 (1)–(6)](../../20261211-tangent-uniqueness/shell/ground/anchor.md)及其光面输入。这些上游保留候选状态。

## 去掉第二行

设在一条实际切线上，已知 $K(u)=u^{-d}$，$1<2\alpha\le d\le2\beta<3/2$，$\lambda_r=d$，且[零时检验 (7)](../orbit/static.md)首行和同半径能量成立，即
$$
 \begin{aligned}
     \langle w_r,\tau_x w_s\rangle &=C_{r+s}(x),\\
     \langle A^{1/2}w_r,A^{1/2}\tau_x w_r\rangle
                 &=-\partial_t C_t(x)|_{t=2r},\qquad
            C_t(x)=(t^2+|x|^2)^{-d/2}.
 \end{aligned}                                                       \tag{1}
$$
$v_r$ 是零时稿的正取向单位首态，$w_r=(2r)^{-d/2}v_r$。保留同半径能量作为附加输入，见末节。

则该切线有维数 $d/2$ 的尺度律。结合 t16v [首态选择末节](../../20261211-tangent-uniqueness/shell/ground/selection.md#回到全律与反向)，$w_r$ 就是真实正高度磁点 $u_r$，于是异半径能量式自动成立。若每条实际切线均满足前件，可按同稿的选择链得到完整 C。原题尚缺全水平核，以下仅处理由该核到尺度律的一步。

由[零时稿的分布值入口](../orbit/static.md#从静态核到分布值的入口)给 $w_s(f)\to\xi(f)$ 于二次空间，只用首行、07 磁归一和 $K(1)=1$。于是对全部实 $x$，
$$
             \langle \xi(0),\tau_{x e_1}w_r\rangle
                         =(r^2+x^2)^{-d/2}.                        \tag{2}
$$
先与面窗配对再去磨光即可。在水平谱中可更直接地核对点插入。磁点分布按 $e^{-c|\mathbf P|}$ 阻尼后是二次向量，因面二点的谱密度是 $c_d|p|^{d-2}$。由 07 [水平解析 (3)](../../20261211-ising-c4-07-radial-comparison/review-heat/profile.md)，$e^{c|\mathbf P|}w_r$ 在 $c<r$ 时为二次向量。故对任意 $|\Im x|<r$ 取 $0<\epsilon<r-|\Im x|$，把第一槽乘 $e^{-\epsilon|\mathbf P|}$、第二槽补回相反因子，得局部全纯配对，与 t16v 原点定标中的点配对相同。可由磁谱截断后再去截断核对。由实轴唯一性，(2) 延拓到这个条带，右边取实轴上为正的分支。

现在令 $r>\sqrt2$、$\ell=\sqrt{r^2-2}$，$P$ 为第一水平自伴动量。取 $x=-i\ell$ 得
$$
         \boxed{\qquad
               \langle \xi(0), e^{\ell P}w_r\rangle=2^{-d/2}.
                 \qquad}                                         \tag{3}
$$
这已逐半径达到 t16v [原点定标 (1)](../../20261211-tangent-uniqueness/shell/ground/anchor.md)的等号，故成立。不需要在不同半径共用同一条带，也无需重新证明[带边导数估计](../orbit/anchor.md)。关键输入在单点定标下游的真实 Lorentz 推进与光面支撑。单独的等距预解式变分在这里不够，见[抽象反测](ultraviolet.md)。

## 同半径能量的使用范围

若已知本端[一次变化检验 (1)](../orbit/tangent.md)，其 (2) 已给同半径能量。若只给出 (1) 首行，**本征方程互测本身未给同半径的全部非零位移能量**。在相同半径，位置平移互测只给 $J$ 与能量的比例配对，尚需额外输入。实际应用本页时保留题定的同半径假设。

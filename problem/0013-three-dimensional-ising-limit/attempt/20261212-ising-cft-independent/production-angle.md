# 把下半面的增益传给两个入射壳

沿用[改进的下半面估计 (1)](production-cut.md)与[双腿实角参数 (1)–(2)](vacuum-angle.md)的所有约定。仍取 $E=\sqrt8,\ r=\sqrt7,\ d=\sqrt2$。令
$$
              \lambda_*=\operatorname{arsinh}\sqrt{2/7}.
$$
这是[三粒子真空带 (2)](triple-edge.md)在 $v=8$ 的半宽。限定 $\Psi$ 与四枚最低粒子出态正交。有 $\lambda>\lambda_*$ 使两条入射壳上的 $B_A$ 在 $|\operatorname{Im}\theta|\le\lambda$ 的一个复邻域全纯，按 $P$ 在 $(2E,0)$ 的小实邻域上的分布取值。上盖与 $\|\Psi\|\le1$ 的选择无关。下面说明为什么只在一个下半面小盘取得余量就足够，且不需随位置盒改变消壳多项式。

## 在固定的小盘之间传递余量

在 $d'<d$ 且充分靠近 $d$ 时，暂设测试的实区间和 $\mu_0$ 已使
$$
          d'<\sqrt{\mu_0^2+(l\pm K_x/2)^2}-P^0/2
 \tag{1}
$$
在支撑上严格成立，$P=(P^0,K)$。由[真空割线 (3)](vacuum-cut.md)，$F_j^\pm$ 在 $(-d',d')$ 上全纯接合。令
$$
         \nu=d'\sin\zeta,\qquad
         H_j(\zeta)=e^{L d'\cos\zeta}F_j(d'\sin\zeta),
                   \qquad |\operatorname{Re}\zeta|<\pi/2 .
$$
仍用 $L=|j|$。设 $\zeta_*$ 是 $\nu_*=d\sin\zeta_*$ 在该条带中的解。它在条带内，虚部严格负。故可选一枚固定盘 $U$ 围绕 $\zeta_*$，对全部足够近的 $d'$，由[下半面增益 (1)](production-cut.md)
$$
                  \sup_U |H_j|
                           \le C (1+L)^b e^{-a L/2}.
 \tag{2}
$$
用的是两种根在此小盘上的一致连续性。

在连接 $U$ 中心和零的线段周围取固定的有限盘链，闭盘仍在条带内。可使每一步从本盘的内四分之一盘扩至半盘，覆盖下一盘的内四分之一盘，第一内盘含在 $U$，最后一盘中心为零。对任意小 $\epsilon>0$，在这些盘上有
$$
                   |H_j|\le C_\epsilon (1+L)^{b'} e^{\epsilon L}.
 \tag{3}
$$
确实把全部盘放入[真空割线 (5) 的有限正弦矩形](vacuum-cut.md#割面上的粗控制)，由该稿 (4) 及固定局域半径，水平边的指数损失至多 $L d'e^{-V_0}$，竖边至多 $2 Ld'\sin\epsilon_0$，$V_0,\epsilon_0$ 为所取高度及离侧边的距离。竖边极近实点时仍对未乘指数的函数用对数次平均。先取高度大、侧边距离小，得 (3)。常数允许依赖 (1) 的严格余量，但 $\epsilon$ 的大小可任意指定。

在每个盘用三圆不等式，将 (2) 的负指数传至零点旁，指数至少保有固定比例 $\tau>0$，另付不超过 $\epsilon$ 的损失。这个比例仅由盘链决定，不读 (1) 的余量、$\epsilon$ 或 $\delta=3-\mu_0$。故先取 $\epsilon<\tau a/8$，得某个固定 $b_0>0$，使 $|H_j|\le C(1+L)^{b'}e^{-b_0 L}$ 在零点旁成立。按每枚单位测试应用上述估计，然后取上确界即可。

现在固定 $d'$，使 $d-d'< b_0/4$ 且足够靠近 $d$。可先把 $l$ 限在 $3$ 旁的一段**固定**小区间 $I$，$P$ 限在 $P_*$ 旁的固定小域，使 (1) 对全部充分小的 $\delta$ 都成立。于是对某个固定 $b_1>0$，
$$
         \boxed{\qquad
            |F_j(\nu)|\le C_\delta (1+L)^{b_\delta}e^{-(d+b_1)L}
                    \qquad(\nu\text{ 在零旁}).
                   \qquad}
 \tag{4}
$$
对 $j$ 所在横位置盒求和，得到 $\nu$ 在零旁、$|\operatorname{Im} k_y|<d+b_1$ 的全纯性，仍按 $P,l$ 的有限阶分布理解。两个横位置符号均适用。此时 $\delta$ 仍可再取小。

## 与未改进的角带相交

对实部方向转轴，取 $\theta=\theta_0+i b$。壳上中心路径为
$$
           \nu=0,\quad
           l=r\cosh b,\qquad k_y=i r\sinh b .
$$
在 $|b|=\lambda_*$ 恰有 $l=3,\ |k_y|=d$。因此 (4) 在 $||b|-\lambda_*|\le\delta_1$ 上给整个虚横向路径的邻域，$\delta_1>0$ 可以先固定。再选 $\delta>0$ 小到
$$
           r\sinh(\lambda_*-\delta_1/2)
                           <\frac{\mu_0^2-1}{2E},\qquad E<\mu_0 .
$$
则由[原角带 (1)](vacuum-angle.md)及[有界源](local-polar.md)，同一个消壳多项式下的原带已覆盖余下部分，并有重叠。这个次序避免让 $I$ 的宽度随 $\delta$ 缩小而失去交集。

因 $E<\mu_0$，在 $k_y$ 近零本有对纵向的全纯性。由[实纵向原函数及余弦展开](vacuum-angle.md#从区间分布回到纵向点值)，(4) 所得延拓在每个所需真内域有联合的 $(\nu,l,k_y)$ 全纯性。各方向用同一固定局域半径，连续转轴可由原芽唯一性粘合。再按[共同代入 (2)](vacuum-angle.md)取总动量小片内的两条真实壳。于是某个 $\lambda>\lambda_*$ 满足
$$
 \boxed{\quad
  \left|\int \frac{d\theta}{2\pi}\,e^{ij\theta}
             \left\langle B_A(P;q(P,\theta)),b(P)\right\rangle_P\right|
                         \le C_b e^{-\lambda |j|}.
            \quad}
 \tag{5}
$$
这里 $j$ 已改指角动量。可乘在略大角带上有界全纯且对 $P$ 有所需固定阶导数的权重，如壳上解析 Jacobian。未对任何实际的 $P$ 分布取点值。

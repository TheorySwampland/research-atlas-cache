# 一枚虚时点波上的截锥极限

ising-c4-02，Lacia。本文只测一个态、一个光向。不要求 [全表角平均 (A)](cap.md)。使用 [时间轴投影](axis.md) 的输入，取 [磁二点加权](weight.md) 的 $\mu,d$。所有矩阵元按 $\mu$ 直接积分。不同于前一批 [圆盘论证](cap.md)，本批只用磁场自身生成的实时间网。它仍具备同一楔的模数据。实空间的直积分方式参照 ising-c4-08 [实空间稿](../20261211-ising-c4-08-even-spectrum/net.md)，此处不加应力插入。

## 判据

沿用 [截锥稿](cap.md) 的坐标 $u=t-x,v=t+x,y$ 及 $K=-\log\Delta/(2\pi)$。$C_s=V_+\cap\{u<s\}$，$s>0$。$H=P_u+P_v$。写 $\psi=(\psi_X(1))_X$，令
$$
 p=\tfrac12\langle\psi,H\psi\rangle=d\,2^{-2d-1},
 \qquad q(s)=\langle\psi,U_u(s)Q U_u(-s)\psi\rangle .
$$
$U_u(s)=e^{isP_u}$。$Q$ 是 $W=\{u<0,v>0\}$ 与顶点 $(-1,0,0)$、截于 $u=0$ 的未来截锥的模生成元差的正闭包，顶点按 $(u,v,y)$ 列坐标。由 [截锥式 (1)](cap.md#截锥一侧的无条件计算) 对单一方向应用，及该态的空间对称，

$$
 k(s):=\langle\psi,K(C_s)\psi\rangle=p s-\frac{q(s)}s .              \tag{1}
$$

$k$ 非降，且
$$
                 \lim_{s\to\infty}k(s)\ge0 .                        \tag{2}
$$
若极限为零，$\operatorname{supp}\mu$ 中的每条切线均以 $d$ 伸缩协变。等价的充分条件是存在一列 $s\to\infty$ 使 $q(s)\ge p s^2-o(s)$。并不要求先有 $q$ 的完整渐近式。任何一个固定 $s$ 上的 $k(s)>0$ 都会妨碍这个充分条件。

## 域与极限

在一枚固定的截锥或楔中检验点波的定义域。用 $e^{-H_X}M(\varphi_h)\Omega_X$ 逼近 $\psi_X(1)$，面窗如 [磁场稿](magnet.md)。误差为 $O(h)$，常数在 $X$ 上一致。可用联合谱，$|\widehat\varphi(h\mathbf p)-1|\le C h E$ 及 $G_X(1)$ 的统一界。面窗的零时二次范数至多 $Ch^{-\beta}$。[共同域 (1)](domain.md) 给逼近向量在模谱 $|K|\ge L$ 上的尾 $C h^{-\beta}e^{-cL}$，其中用一枚固定大小的菱形包住全部小窗，$c>0$ 可随所检区域变化。令 $h=e^{-cL/(2\beta)}$ 即得点波的指数尾。对任一固定实平移也成立。由此模差及 (1) 均在共同算子域有意义。上式中 $p$ 由 $\int G_X(t)d\mu=t^{-2d}$ 微分得到。

记 $R_s=(1+\Delta_{C_s})^{-1}$，$R$ 为 [轴稿](axis.md#图投影) 的全锥第一图块。由递增图，$R_s\to R$ 强收敛，不先要求极限图单值。对 $0\le x\le1$ 和 $\lambda>0$ 写
$$
             f_\lambda(x)=\frac{x}{1+(\lambda-1)x}.
$$
$f_\lambda$ 算子单调递增，且 $f_\lambda(R_s)=(\Delta_{C_s}+\lambda)^{-1}$。由对数的预解积分，
$$
 2\pi k(s)=\int_0^\infty
  \left(\langle\psi,f_\lambda(R_s)\psi\rangle
                     -\frac{\|\psi\|^2}{1+\lambda}\right)d\lambda .
$$
固定 $s_0>0$ 后，$s\ge s_0$ 的被积式减去 $s_0$ 时的值非负且单调。$s_0$ 本身绝对可积，对单个模谱点先取绝对值积分即为对数绝对值。故可令 $s\to\infty$，允许 $+\infty$。

轴稿的 $R_0$ 是比较图第一块，在其整个时间轴波空间上由伸缩群给出。$\psi$ 在比较生成元的定义域内，由 $e^{ds}e^{-e^s E}$ 的可微性。复共轭反转生成元，故在该比较图上同一积分为零。现在 $R\ge R_0$，从而
$$
  2\pi\lim k(s)=
       \int_0^\infty \langle\psi,(f_\lambda(R)-f_\lambda(R_0))\psi\rangle
                         \,d\lambda\ge0 .
$$
等号使每个正 $\lambda$ 的连续被积函数为零，特别 $\lambda=1$ 给轴稿 (1) 等号，证毕。

# 从联合能量到确定常数

本端 ising-c4-07，Lacia。取[梯度比稿](picone.md)的单位参考磁窗和测度。$w(y)=1+|y|^2$，联合能量 $\mathcal E_w$ 的两个位置权均为 $w$。允许先在无权联合型域 $\mathscr V$ 定义微分，再取加权平方积分。以下仅要求标量的[二次时钟谱隙 (3)](../review-heat/gap.md)，无须单重或下一谱隙。

## 结论

在任意实际切线上，若 $\psi\in\mathscr V$、$|\psi|\le1$、$\sigma=\mathcal E_w(\psi)\le1$，则

$$
    \boxed{\quad
       \inf_{|a|\le1}\int w|\psi-a|^2d\mu\le C \sigma^{1/4}.
    \quad}                                                        \tag{1}
$$

若 $0\le\psi\le1$ 可取 $0\le a\le1$。此处是有界输入的估计，未给出全部 $L^2(w\mu)$ 中的线性谱隙。常数与切线无关。

## 固定片的核

取原点附近固定小正方片 $J$，$m=M(J)$，$Z=\int w\,dM$。由 [03 小片 (1)](../../20261211-ising-c4-03-even-channel/mass.md)、[05 小片 (1)–(5)](../../20261211-ising-c4-05/evolution/cell.md)和[参考窗 (1)](../review-heat/regular.md)，$m^{-1},Z$ 的每个有限阶矩统一有界。在 $y\in J$、$z$ 任意、$y\ne z$ 时，有

$$
           k(y,z)\ge c_0>0 .                                     \tag{2}
$$

近端用 05 小片 (1)，固定距离的紧区用[两端核](../../20261211-ising-c4-05/energy/kernel.md)的两段比较及清洁 Harnack。无穷远用[远端比较 (5)](../review-heat/majorant.md)，较小半径在固定尺度。只需要 $M M$ 几乎处处。

另有只读面记录的 $T$，每个有限阶矩统一有界，使得逐面有

$$
   \int w_z\left(\int_J |b_y|\,|c_H(y,z)|M(dy)\right)^2 M(dz)
                    \le T^2\int_J b_y^2 M(dy)                     \tag{3}
$$

对任意可测的 $b$ 成立。在固定加宽紧片上，$|c_H|\le C\sqrt k$，该核的两侧行和有一致的随机上盖。可按 05 小片 (1)、(3) 分二幂距离 $s$，每档费用最多 $C U(1+|\log s|)^{\beta_*}s^{p-1}$，其中 $U$ 有全部有限矩、$p>1$。用 Schur 检验即得紧片上的 (3)。离开加宽片后 $|c_H(y,z)|$ 有确定常数上盖，见同稿 (1) 后的远点说明。此处只付 $C\sqrt{m Z}$。

## 带记录平均

对 $0<\eta\le1$ 置

$$
             q=\frac{\int_J \psi_y M(dy)}{m+\eta}.
$$

则 $q$ 在物理型域，且

$$
       D_z q=\frac1{m+\eta}\int_J
           [D_z\psi_y+2(\psi_y-q)c_H(y,z)]M(dy).                  \tag{4}
$$

对光滑分离和的联合型核，先用 [03 测度梯度 (1)](../../20261211-ising-c4-03-even-channel/regular.md)及乘积法则。对有界联合域向量可用共同有界的核作联合型逼近。具体对核逼近再作一份光滑截断，在 $[-1,1]$ 上为恒等，在 $[-2,2]$ 内取值。导数与跳差用强收敛及割线系数的有界收敛，固定紧支可连同一阶导数用有限分离和逼近。常数也可直接用无权联合域的常数逼近。对 (4) 第一项，Cauchy 给无权梯度平方误差至多 $\eta^{-1}$ 乘联合记录导数的平方误差。第二项用 (3)、固定 $\eta$ 和 $T,m,Z$ 的矩界。可取子列使逐面 $L^2(M|_J)$ 收敛，再用共同有界性及支配收敛。故由闭性得 (4)。先在无权型中证明此式，随后才对右边加权估计。

写

$$
    R=\int w_z\int_J|\psi_y-\psi_z|^2 M(dy)M(dz).
$$

由 (2) 有 $E R\le C\sigma$，且 $R\le 4m Z$。逐面用 Jensen，

$$
     \int w_z|\psi_z-q|^2 M(dz)
                     \le 2R/m+2\eta^2 Z/m^2 .
$$

于是对任意非负面乘子 $U$，只要它的各固定阶矩有统一上盖，就有

$$
     E\left[U\int w_z|\psi_z-q|^2 M(dz)\right]
                        \le C_U(\sigma^{1/2}+\eta^2) .             \tag{5}
$$

确实在 $R/m$ 中保留 $\sqrt R$ 用二次 Cauchy，另一半用 $R\le4m Z$。若 $\psi$ 取值非负，则 $q$ 也非负。

由 (4) 第一项用 $m/(m+\eta)^2\le\eta^{-1}$，第二项用 (3) 与 (5) 取 $U=T^2/m^2$，故

$$
       E\int w_z|D_z q|^2 M(dz)
              \le C(\eta^{-1}\sigma+\sigma^{1/2}+\eta^2).
$$

因此 $q$ 在 $B$ 的最大型域。取 $\eta=\sigma^{1/4}$，谱隙给 $\operatorname{Var} q\le C\sigma^{1/2}$。用 $|q|\le1$ 和 $Z$ 二次界，得 $E[Z(q-Eq)^2]\le C\sigma^{1/4}$。与 (5) 合并即证 (1)。若 $\sigma=0$，可用任意小正上界代入，再用常数区间的紧性。

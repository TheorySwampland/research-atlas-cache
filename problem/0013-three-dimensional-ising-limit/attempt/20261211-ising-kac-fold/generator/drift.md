# 一次重权经物理时间传递后的漂移估计

**条件引理。** 用 03 [小片 (1)–(3)](../../20261211-ising-c4-03-even-channel/mass.md)、[点标记 (1)–(9)](../../20261211-ising-c4-03-even-channel/mark.md)、[正则 (1)–(5)](../../20261211-ising-c4-03-even-channel/regular.md)，05 [小片尺度式 (1)](../../20261211-ising-c4-05/evolution/cell.md)、[全记录影响 (1)](../../20261211-ising-c4-05/oscillation.md)，07 [标记远尾](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)，本端[改动小孔 (6)](../path/odd.md)及其候选输入。固定实际切线 $X$，$g(1)=1$，选
$$
           1<p<\min(p_{\rm wall},2-\beta),\qquad
                     \alpha>1/2,\qquad\beta<3/4 .
$$
前两幂 $\alpha,\beta$ 为磁滑动下、上端，$p_{\rm wall}>1$ 是固定任意底面时的严格壁臂上盖指数。

令 $H=A_1^0$ 为固定参考，$M=M_2^H$、$Q=M_1^H$ 取[标记势稿](potential.md)的单位，$\mu=\pi M$。$E$ 是不含原点的固定闭圆环。$x$ 在原点充分小的固定邻域，使 $x$ 到 $E$ 一致有正距。设
$$
 \begin{gathered}
       w_r(z)=\Gamma_\xi(A_r^z,H),\qquad
       F_l=W_{1,l}(x)=
         \frac{\Gamma_\xi(A_l^x,H_x^1)}
              {E_\pi\Gamma_\xi(A_l^x,H_x^1)},\\
       J_t=P_t F_l,\qquad
       \mathcal B_t(y)=\int |c_H(y,z)|\,|D_z J_t|\, M(dz).
 \end{gathered}
$$
$H_x^1=A_1^x$ 为移动参考，$l>0$ 充分小。$P_t$ 为**物理**真面半群，$D$ 是物理梯度。则对任意 $0<\epsilon<p-1$ 和任意固定 $1\le n<\infty$，有
$$
 \boxed{\qquad
   \|J_t\|_\infty\le C g(t),\qquad
   \|\mathbf1_E\mathcal B_t\|_{L^n(\mu)}
                        \le C_{\epsilon,n}\,t^{p-2-\epsilon},
                       \qquad 0<t\le1 .
 \qquad}                                                           \tag{1}
$$
常数与 $x,l,t,X$ 无关。第二个上盖对 $t$ 可积，这里 $\mathcal B_t$ 会出现在[标量与标记传递的比较](moment.md)中。

## 一次权的孔外比较

当 $l$ 至少为 $t$ 的固定小倍时，$F_l\le C g(l)l^{p-1}\le C' g(t)$，用点标记稿 (6)、(9)。若 $l\ll t$，在 $t$ 的一个固定小倍处切开近段和远段，给
$$
                    F_l\le C g(t)\,U_{l,t},
$$
其中原格上的 $U_{l,t}$ 是以 $x$ 为心半宽 $ct$ 片内的正振幅除以均值。这是 03 小片稿 (2) 取 $q=1$，并将 $W_{1,ct}(x)$ 用确定的逐面幂上盖。给出距该片高度 $t$ 的整面，片内边际对原边际有固定上盖，由[相对混合](../../20261211-tangent-uniqueness/fk/mixing.md)。因此所得预测至多 $C g(t)$。这里先在原格固定 $l,t$ 用局部振幅，固定尺度的归一化可用有限格实际期望，传极限的只有 $F_l$ 与距它 $t$ 的面测试之间的比较。由整面条件强收敛和清洁壳替身，$F_l$ 可随共同场传递，故第一式成立。

令 $\varrho=\min(r_0,|x-z|)$，$r_0$ 是足够小的固定数。只改单张面上以 $z$ 为心半宽 $s\ll\varrho$ 的孔内记录，有相对稳定性
$$
            |F_l-E[F_l\mid\mathcal F_s^z]|
                           \le C(s/\varrho)^p F_l .                \tag{2}
$$
$\mathcal F_s^z$ 为孔外记录。若 $l\ll\varrho$，直接对条件协方差使用本端[奇延拓稿 (6)](../path/odd.md)，其中只用 $j=2$、$a=1$，改变中心为 $z$，小根移至 $x$。远距时用固定小半径代替 $\varrho$ 的未截断值即可。若 $l\ge c\varrho$，以 $x$ 为心取半宽 $C_0 l$ 的半盒侧顶壁，$C_0$ 足够大。把 $H_x^1$ 换成在该壁及整底面下的外预测，该函数只读壁和半盒外底面，振幅至多 $C\Gamma_\xi(A_l^x,H_x^1)$，用点标记稿 (5) 和固定倍率 Harnack。$A_l^x$ 可用其上方清洁小壳的有界代表。两枚代表的支撑均距改动孔至少 $c'l$，且给定壁与外底面后的外预测不随改动而变。由全记录影响，将两者联合律相对改动至多 $C(s/l)^p$，如奇延拓稿 (6) 的证明。协方差取差时先将外预测减去振幅中点，得到相对界。原格给定孔外后再取孔内混合，随后用 t13s [挖孔片预测 (2)](../../20261211-tangent-uniqueness/fk/subplane.md)传回真面。若只要 $s$ 与 $\varrho$ 的比例在固定小常数以下，可把此常数收小以便上述分离统一成立。

## 由空孔约束物理梯度

设 $G$ 为上方平面上的有界读数，其支撑距 $(z,0)$ 至少 $c r$，$r\le r_0$。若所在高度为 $t>0$，则
$$
                |D_z P_t G|\le C\,P_t |G|/w_r(z).                  \tag{3}
$$
在原格，先取 $A_\lambda^z$，$\lambda\ll r$。给出宽 $c' r$ 的侧顶壁，把该窗换成壁预测，振幅记 $U$，则与 $G$ 的条件协方差绝对值至多 $U P_t|G|$。而 $\Gamma_\xi(A_\lambda^z,H)\ge c'' U w_r(z)$，正是[两段乘法 (7)–(10)](../../20261211-ising-c4-05/second.md)与固定倍率比较。若 $z$ 远离原点，$r$ 仍取同一上限 $r_0$，$H$ 是该小半盒外正磁窗，半环传递对外端的常数一致。取格极限及相对梯度极限即得 (3)。

说明 (3) 的版本。先取紧支上层窗柱函数，固定 $t$，以可数稠密的 $z$ 及相对梯度的连续版本处理整片，留出上述正距的一半。一般 $G$ 由同一支撑域的有界磁柱函数二次逼近，$D P_t$ 在二次空间有界，$P_t|G|$ 也按二次空间收敛，取子列可得 (3) 于 $\pi M$ 几乎处处。$M$ 的记录边际对 $\pi$ 绝对连续。下文以 $z$ 为心选孔时，可在各固定二幂位置档内选可数网格孔，孔心到 $z$ 的距离小于最小孔径的固定小倍，(2) 的几何和 (3) 的距离余量仍成立。故无需把逐个确定点的结论直接代入奇异记录。

取 $t\ll r_0$。若 $\varrho\le C_* t$，直接用 (3) 的 $r=t$。否则在以 $z$ 为心的孔上，将 $F_l$ 按半宽从固定小倍 $\varrho$ 到 $t$ 的二幂条件预测差分解，再加最细余项。每一差以 $r$ 为较小的孔径，离 $z$ 至少 $c r$，由 (2) 上盖为 $C(r/\varrho)^p F_l$；初项也可用同一形式。最后余项用平面高度 $t$ 的分离。由 (3) 和 (1) 首式，得到
$$
      |D_zJ_t|\le C g(t)
              \sum_{r=t,2t,\ldots,\ r\le C(\varrho\vee t)}
                      \frac{(r/(\varrho\vee t))^p}{w_r(z)} .        \tag{4}
$$
半径大于 $r_0$ 时可截在 $r_0$ 并调整常数，所有相近半径按固定倍率比较。$t$ 有固定正下盖时只要在 (3) 取固定小 $r$ 即可。以下将 (4) 的每档按 $M(dz)$ 积分。

## 同一记录中的质量换算

先在固定紧集。任取小 $\delta>0$，存在有全部固定阶矩的随机变量 $Z_\delta\ge1$，使对所有小半径 $s$ 的方片 $B_s(u)$，
$$
 \begin{gathered}
      M(B_s(u))\le Z_\delta s^{-1-\delta} w_s(u)^2,\\
      Z_\delta^{-1}s^{1+\delta}g(s) w_s(u)
                \le Q(B_s(u))\le Z_\delta s^{1-\delta}g(s)w_s(u).
 \end{gathered}                                                      \tag{5}
$$
由 03 片质量 (1)，用 $Z_1(s)\asymp s/g(s),Z_2(s)\asymp s^3$ 换算归一权，先在每档 $O(s^{-2})$ 枚网格片用任意高阶矩和并界，再以固定倍数内外网格覆盖。各尺度对 $w_s$ 的比较及附近位置的比较用 05 小片尺度式。以下同类 $Z_\delta$ 可变大或取固定幂，仍保留全部固定阶矩。

以边长 $r$ 的网格分片。分母在各片内可比，利用 (5) 的一次质量下界换掉一份 $w_r$，在 $0<r\le D\le r_0$ 得
$$
 \boxed{\quad
       \int_{B_D(u)} \frac{M(dz)}{w_r(z)}
             \le \frac{Z_\delta r^{-2-2\delta}}{g(r)} Q(B_{C D}(u))
             \le \frac{Z_\delta r^{-2-3\delta}}{g(r)}
                                D g(D) w_D(u).
 \quad}                                                            \tag{6}
$$
$D$ 定长时末项 $D g(D)w_D(u)$ 可换为常数。允许 $r\le C D$。

对 $y\in E$，若 $z$ 靠近 $y$，则 $\varrho$ 截为固定正数。此时 $|c_H(y,z)|\le C/w_{|z-y|}(y)$，由小片尺度式。对 $|z-y|\asymp D\ge r$ 按 (6) 求和，$\sum Dg(D)$ 可和，得到
$$
       \int_{|z-y|<c} |c_H(y,z)|\,\frac{M(dz)}{w_r(z)}
                        \le Z_\delta\, r^{-2-3\delta}/g(r).
                                                                    \tag{7}
$$
确实余下 $D<r$ 的费用至多
$$
         Z_\delta\sum_{D<r} D^{-1-\delta}\frac{w_D(y)}{w_r(y)}
            \le C Z_\delta r^{-1-\delta},
$$
用 $w_D/w_r\lesssim(D/r)^p$，取 $\delta<p-1$，该项也可并入 (7)。

若 $z$ 靠近 $x$，$c_H(y,z)$ 有确定上盖。对 (4) 的固定 $r$ 档，按 $\varrho\vee t\asymp D\gtrsim r$ 分片。此处 $w_D(x)\le C D^p$，故在 (6) 中乘 $(r/D)^p$ 后，只需对 $Dg(D)$ 求和，合计至多 $Z_\delta r^{p-2-3\delta}/g(r)$。中间有界余区只用固定 $D$ 的 (6)，也得同界。

最后 $z$ 在远处单位片时，$c_H(y,z)$ 一致有界。把参考换为该片中心的平移 $H'$，则 $M^H/w_r^H$ 在这一片上至多为 $C(1+|z|)^{-2p}$ 乘 $M^{H'}/w_r^{H'}$。这是由于标记按相对梯度平方换元，有限半径的 $w_r^H/w_r^{H'}$ 与同一相对梯度可比，按两段相乘先在固定小半径截开，远端因子相同至固定倍。相对梯度的远端上盖见 07 [全平面尾](../../20261211-ising-c4-07-radial-comparison/shell/tail.md)的最后一节。各片在新单位位置用 (6)，相应 $Z_\delta$ 全部固定阶矩一致。因 $2p>2$，带衰减系数相加仍有相同矩界。

## 各档求和

以上给出逐记录、$y\in E$ 上的上盖
$$
      \mathcal B_t(y)
         \le Z_\delta g(t)\sum_{r=t,2t,\ldots,\ r\lesssim1}
                                     r^{p-2-3\delta}/g(r).
$$
$g(t)/g(r)\le C(r/t)^\beta$，且 $p<2-\beta$，故右边至多 $C Z_\delta t^{p-2-3\delta}$。选 $3\delta\le\epsilon$，乘 $M(E)$ 后用 03 小片高矩，即得 (1)。

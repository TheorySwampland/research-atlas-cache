# 磁响应和法向能量的面上型域

本端 ising-c4-03，Lacia。采用[小片质量](mass.md)、[两端稿](plane/chain.md)与 ising-c4-05 的[链式法则](../20261211-ising-c4-05/energy/chain.md)、[两点核](../20261211-ising-c4-05/energy/kernel.md)。另用 ising-c4-07 [闭型稿的全局比较](../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性)。以这些候选输入为条件。下文的 $D$ 统一依固定正高度磁窗 $H=H_0$，与[点标记稿](mark.md)中随位置平移参考的 $D$ 有差别。

## 记号和结论

任取一条实际切线。用 $u_F=E[F\mid\xi]$，$F,G$ 取有界正高度紧支读数。$A$ 为法向非负生成元。用[两端稿](plane/chain.md#单位)的 $d_q(h)=a_q/Z_q(h)$ 定义
$$
 \begin{gathered}
   w_J(y,h)=\Gamma_\xi(A_h^y,J),\qquad w=w_H,\qquad
   b_J(y)=\lim_{h\downarrow0} w_J(y,h)/w(y,h),\\
   Q^J(dy)=\lim_{h\downarrow0} d_1(h) w_J(y,h)\,d^2y,\qquad
   M^{F,G}(dy)=\lim_{h\downarrow0} d_2(h) w_F(y,h) w_G(y,h)\,d^2y,\\
   Q=Q^H,\qquad M=M^{H,H},\qquad d\mu(\xi,z)=\pi(d\xi)M(dz).
 \end{gathered}
$$
$Q^J=b_J Q$，$M^{F,G}=b_F b_G M$。在任一固定紧集，$Q,M$ 分别与 $N_1,N_2$ 双向常数可比。$D$ 为从 $L^2(\pi)$ 到 $L^2(\mu)$ 的闭梯度，$D_z u_F=b_F(z)$，$\operatorname{Dom}D=\operatorname{Dom} A^{1/2}$。这由[法向标定](../20261211-ising-c4-05/energy/square.md)及正高度预测为算子核获得。令
$$
 c_F(y,z)=\lim_{h,l\downarrow0}
      \frac{\kappa_\xi(A_h^y,A_l^z,F)}{w(y,h)w(z,l)}
                        \qquad(y\ne z)
$$
为固定参考版的条件三点核。对任意确定的有界紧支面权 $f$，
$$
 \boxed{\begin{aligned}
 Q^F(f),\ M^{F,G}(f)&\in\operatorname{Dom}A^{1/2},\\
 D_z Q^F(f)&=\int f(y)c_F(y,z)\,Q(dy),\\
 D_z M^{F,G}(f)&=\int f(y)[c_F(y,z)b_G(y)+c_G(y,z)b_F(y)]\,M(dy).
 \end{aligned}}                                                    \tag{1}
$$
每个积分可在取绝对值后于 $L^n(\mu)$ 求和，任意固定 $1\le n<\infty$ 均可。尤为重要的是 (1) 中定义各测度的有限 $h$ 近似在**型范数**收敛，梯度在所有这些 $L^n(\mu)$ 下也强收敛。在 $|z-y|\le r$ 的局部，右侧两个积分的 $L^n(\mu)$ 范数依次至多 $C_n r g_X(r)$ 和 $C_n r^\kappa$，其中 $1+\kappa$ 是自由壁严格幂。

## 有限宽度的梯度

固定小 $h>0$。在 $A_h^y$ 支撑周围的清洁小盒上可作有界代表，不改变与 $F,G,H$ 及更低的 $A_l^z$ 的分离配对。对有限个 $y$，按预测坐标的普通乘积法则，
$$
 D_z w_F(y,h)=
   \lim_{l\downarrow0}\frac{\kappa_\xi(A_h^y,A_l^z,F)}{w(z,l)} .
                                                                    \tag{2}
$$
在 $h$ 固定时，可将 $y$ 积分带入型域。确实在水平紧集上，两个有限宽度相近位置的窗可用共同清洁盒，预测替身的上确界差是位置差乘 $C_h$。用等上界有界正高度代表和相对梯度的全局比较，梯度差亦如此。故可作有限和逼近。对 $y$ 取整个紧集时只需有限个共同小盒覆盖。

仍以 $b_r(z)=\Gamma_\xi(A_r^z,H_z)$ 表点标记稿的**移动参考**，只在无读数下标时用小写 $r$ 作半径。若 $z$ 也在固定水平紧集，$R=\max(|y-z|,h)$ 足够小，则逐面有
$$
   |w_F(y,h)|\le C_F b_h(y),\qquad
   |D_z w_F(y,h)|\le C_F b_h(y)/b_R(z).                            \tag{3}
$$
当 $h\ll|y-z|$ 时，按[两点核稿 (4)](../20261211-ising-c4-05/energy/kernel.md)，两枚小窗先各取近端振幅 $U,V$，远端振幅为 $B\asymp b_R(z)$。三点截断至多 $C U V B$，分母 $w(z,l)\asymp V B$，故得 (3)。当 $|y-z|\le C h$，取 $l\ll h$，先把 $A_l^z$ 投到半宽 $c h$ 的半盒侧顶壁，再减去最小值，其振幅至多 $C U_l$，$U_l$ 为相应的局部振幅。$A_h^y$ 用清洁盒替代。这两个条件中心化读数的积与 $F$ 的协方差至多 $C U_l b_{K h}(z)$，用[全记录影响 (1)](../20261211-ising-c4-05/oscillation.md)和足够大的固定 $K$。除以 $w(z,l)\asymp U_l b_{K h}(z)$，得一致常数，正是此时 (3) 右端的阶。这里在变动位置的条件配对中，取定底面后可先对中心化的两项相乘。逐图样振幅比较先在格上用，再按整面强收敛传固定尺度，最后取 $l$ 趋零。

若 $|y-z|$ 有固定正下界且 $y$ 在所给紧集，则
$$
                  |D_z w_F(y,h)|\le C b_h(y)                     \tag{4}
$$
对所有 $z$ 成立。紧集部分同上，远处把 $A_h^y$ 投到固定小半盒侧顶面，减去极值中点再除以振幅；所得与 $F$ 各自中心化后的积是有界的近原点读数。与 $A_l^z$ 作条件配对，绝对值至多 $C w(z,l)$，由[全局比较](../20261211-ising-c4-07-radial-comparison/shell/form.md#有界性和稠密性)的两端振幅证明，允许读数还含定底面。局部振幅至多 $C b_h(y)$，得到 (4)。

## 一个圈的任意阶界

对紧面片 $D_0$、$q=1,2$、$h\le c r$，$r$ 充分小，$1\le n<\infty$，证明
$$
 \begin{split}
 E\int_{D_0}\left(\int_{|y-z|\le C_0r}
           \frac{W_{q,h}(y)}{b_r(z)}\,d^2 y\right)^n M(dz)
        &\le C_n r^{2n}\frac{Z_{2+(q-1)n}(r)}{Z_2(r) Z_q(r)^n}\\
        &\le C'_n
           \begin{cases}
               (r g_X(r))^n,& q=1,\\
               r^{\kappa n},& q=2 .
           \end{cases}
 \end{split}                                                       \tag{5}
$$
上盖可只需证明整数 $n\ge2$ 的情形，其余用 $\mu$ 有限。第一式实数 $n$ 也可直接按下段的局部积分的 $n$ 次幂处理。

先以 $W_{2,l}(z)d^2z$ 替代 $M(dz)$，$l\ll h$，因在紧集上 $M\le C N_2$。在格上，所有位置有共同的远端振幅 $B_z$，只读半宽 $K r$ 外，$K$ 大固定，$B_z\asymp b_r(z)$。按[小片稿 (2)](mass.md)，积分中每个 $W_{q,h}$ 等于局部近端权乘 $B_z^q/Z_q(r)$ 的固定倍量级，$W_{2,l}(z)$ 同理。所有近端权都只读同一个半宽 $K r/2$ 的方片。远处相对表使 $B_z^{2+(q-1)n}$ 的均值可以按固定倍代价分出。余下的近端联合平均有 $C_n r^{2n}$ 上盖。为核对，先将各局部权换成按 $r$ 换单位的完整正窗权，传格极限后使用[小片稿 (3)](mass.md)并对 $n$ 个 $y$ 积分。还有一枚标记 $z$ 未积分，位置可固定，因为该单位下的估计平移不变，有向环图积分可留任一点不积，或再对 $z$ 在单位片内求平均。对非整数 $n$ 直接在近端 $z$ 权的概率下以更高整数矩插值，远端的幂仍是 $2+(q-1)n$。

固定 $r,h$，左侧括号可取关于 $z$ 连续的有界随机函数，具有确定的连续模和上界，故可送 $l\downarrow0$，得第一式。最后由 $Z_1(r)\asymp r/g_X(r)$、$Z_2(r)\asymp r^3$、$b_r\le C r^{1+\kappa}$ 得第二式。若 $h\asymp r$，可直接将 $W_{q,h}(y)$ 与 $W_{q,r}(z)$ 比较，或将 $r$ 提高固定倍。所有估计不含标记之间独立的假定。

## 闭梯度极限

对 $d_1(h)w_F$ 和 $d_2(h)w_F w_G$ 作 (2) 的求导。由 (3)，在 $r\le |y-z|\le2r$ 且 $r\gtrsim h$，取绝对值后都有 $C W_{q,h}(y)/b_r(z)$ 的上盖，前者用 $q=1$，后者用 $q=2$。在最内半径 $O(h)$ 的圆盘使用 $r\asymp h$ 的同一上盖。因此 (5) 及三角不等式使全部小距离层在 $L^n(\mu)$ 下可和，并给前述的统一尾。对于远于固定正距的部分，(4) 给上盖为 $C\int_{\operatorname{supp} f} W_{q,h}(y)d^2y$，其任意固定高阶矩一致有界，见[小片稿 (3)](mass.md)。而 $M(P)$ 有有限二阶矩，见[链式证明中总质量的估计](../20261211-ising-c4-05/energy/chain.md#从真空配对到生成元域)。故可先限制 $z$ 在足够大的紧集上，再按 Cauchy 及 $M$ 远尾质量的二阶范数趋零撤去。

在两位置均有界且离开对角的范围，(2) 的右侧除以 $w(y,h)$ 后一致收敛到 $c_F(y,z)$，有确定上界及连续极限版本，引用两点核。对 $y$ 的剩余乘子分别是 $d_1(h) w(y,h)$ 和 $d_2(h)w(y,h)^2$。用有限位置分割、确定有界的随机系数和上述全部正矩，得各项在 $L^n(\mu)$ 下的极限正是 (1) 的相应积分。距离截断可先取光滑。再送截断趋零，由 (5) 闭合。$f$ 只要有界 Borel 即可，因为对任意固定 Borel 片已有测度的强收敛和高矩上盖，分割时始终将 $f$ 留在片质量的积分内。对 $q=2$ 的乘积用普通 Leibniz 法则。

未求导的量在 $L^2(\pi)$ 中收敛已由[曲线 (2)](curve.md)给出，故由 $D$ 闭合得 (1)。这一步只用 $D$ 本身的闭性，不需要先把 $b_F$ 放进位置与记录联合闭型的域。

## 局部平均作联合测试

若 $f\ge0$ 是非零固定光滑紧支权，则下式右边有限，且 $Y_f$ 属于 $\operatorname{Dom}D$，
$$
 \begin{split}
   Y_f &= \frac{M^{F,H}(f)}{M(f)},\\
   D_zY_f &=
       \frac1{M(f)}\int f(y)\,[c_F(y,z)+(b_F(y)-2Y_f)c_H(y,z)]M(dy).
 \end{split}                                                       \tag{6}
$$
由[小片稿 (1)](mass.md)及 $M(P)$ 的二阶矩，$1/M(f)$ 在 $\mu$ 下也有全部固定矩。有限宽度分母在对应紧片的同一负矩界下，可先用以正数截断的倒数，再由 (5) 和 Hölder 独立地去截断。于是 (6) 由通常商法则成立，且有有限个光滑预测坐标函数的逼近，同时在任意固定 $L^n(\pi)$ 值范数和 $L^n(\mu)$ 梯度范数收敛。可先送有限个 Riemann 和，再送宽度趋零，分母的截断次序如上。

因而若 $\chi$ 为紧支位置权光滑，$\chi(y)Y_f$ 属于 ising-c4-07 [联合闭型 (1)](../20261211-ising-c4-07-radial-comparison/shell/form.md)的域。微分项在前述梯度平方积分上再乘 $M(\operatorname{supp}\chi)$，用四次及更高矩即可。空间跳项的随机系数 $Y_f$ 有界，取同界的逼近和逐点收敛子列，$\iint k(y,z)(\chi(y)-\chi(z))^2 M(dy)M(dz)$ 可积，故由支配收敛得证。这里的 $\chi,f$ 均固定。若让两者一起收窄去逼近 $b_F(y)$，还须证明不依赖所用分割的联合能量上盖。

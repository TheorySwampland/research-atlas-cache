# 两个分离端点的混合分部积分

使用 [真面单端分部积分 (1)](../boundary.md)、[点标记](../mark.md)、[测度强收敛 (1)–(2)](../curve.md)、[分离双通量 (1)–(2)](pair.md)、[法向位移密度 (1)–(4)](score.md) 及 ising-c4-05 的 [外部底面权 (1)](../../20261211-ising-c4-05/energy/block.md)、[通量与小窗](../../20261211-ising-c4-05/energy/profile.md)、[两点响应核](../../20261211-ising-c4-05/energy/kernel.md)。这些结论均按候选输入使用。这里只在同一实际磁切线上工作。

## 单位

用 $H_y=A_1^y$ 作为随中心移动的正参考窗。令
$$
 \begin{split}
 B_h^y=A_h^y,\qquad
 w_h(y)&=\Gamma_\xi(B_h^y,H_y),\qquad
 D_y F=\lim_{h\downarrow0}\Gamma_\xi(B_h^y,F)/w_h(y),\\
 a_1&=\partial_3 E[X(y,0)H_y]>0,\qquad a_2=e_y(H_y,H_y)>0,\\
 d_q(h)&=a_q/E w_h(y)^q,\qquad
 M_q(dy)=\lim_{h\downarrow0}d_q(h)w_h(y)^q\,d^2y,\qquad q=1,2 .
 \end{split}
$$
本页将 $a_q$ **并入测度**，故 $M_q$ 是 [曲线稿](../curve.md) 的面面积版本乘 $a_q$，$E M_q(dy)=a_q d^2y$。有 $d_1(h)\asymp g(h)/h$，$d_2(h)\asymp h^{-3}$。两点核也取同一参考，
$$
 \begin{split}
 k(y,z)&=\lim_{h,l\downarrow0}
        \frac{\Gamma_\xi(B_h^y,B_l^z)}{w_h(y)w_l(z)},\\
 c_F(y,z)&=\lim_{h,l\downarrow0}
        \frac{\kappa_\xi(B_h^y,B_l^z,F)}{w_h(y)w_l(z)} .
 \end{split}
$$
这里 $\kappa_\xi$ 为三点条件累积量。为与 [固定参考稿](../../20261211-ising-c4-05/energy/kernel.md) 对照，设 $H_0$ 为其固定窗，$b_F(y)$ 为其梯度，则 $D_y F=b_F(y)/b_{H_y}(y)$，本页两个核都须除以原参考下的 $b_{H_y}(y)b_{H_z}(z)$，$M_2$ 则是该稿固定参考测度乘 $b_{H_y}(y)^2$。这些换元在紧片上一致成立。对固定小正尺度，移动 $H_y$ 的有号差可用其光滑窗的一阶导数范数乘位移、再配固定稍大的正窗上盖，逐面 FKG 和清洁 Harnack 保留此界。故固定参考的比值收敛对移动窗同样一致，$b_{H_y}(y)$ 及倒数在紧片上均有确定上盖。也可直接在该稿的两个极限分母中使用 $H_y,H_z$。

## 公式

设 $f,g$ 为两枚支撑互隔正距的光滑紧支面权，$C(f,g)$ 为 [密度稿](score.md) 中的 $C_{33}(f,g)$。取有限变量表 $v=(v_i)$，允许以下两类。
* $v_i=u_{F_i}$，其中 $F_i$ 有界紧支于正高度。此时 $q_i=2$，$b_i(y)=D_y F_i$，$c_i(y,z)=c_{F_i}(y,z)$。
* $v_i=\xi(\phi_i)$，$\phi_i$ 实光滑紧支。此时 $q_i=1$，$b_i(y)=\phi_i(y)$，$c_i(y,z)=0$。

正高度的磁窗可取分离壳替身。若 $\Psi$ 是具有有界一阶、二阶导数的有界 $C^2$ 函数，则
$$
 \boxed{\begin{aligned}
 E[C(f,g)\Psi(v)]
     ={}&E\iint f(y)g(z) k(y,z)
        \sum_{i,j}\partial_{ij}\Psi(v)\,
         b_i(y)b_j(z)\,M_{q_i}(dy)M_{q_j}(dz)\\
       &+ E\iint f(y)g(z) k(y,z)
        \sum_{i:q_i=2}\partial_i\Psi(v)\,
                 c_i(y,z)\,M_2(dy)M_2(dz).
 \end{aligned}}                                                     \tag{1}
$$
这是一次真面强度的标记与其平方标记共同出现的公式。两个积分区互隔正距，所用读数均在实际面律下，所有有界测试可取给定的 $\pi$ 版本。条件预测只在第二行有额外的一阶项。$\Psi(v)=u_F$ 时回到 ising-c4-05 [伸缩稿 (3)–(4)](../../20261211-ising-c4-05/energy/trace.md)。只读原始磁迹时，(1) 的右边只含二阶项。

特别地，作为平面对角以外的测度，有
$$
 \boxed{\begin{aligned}
 E[k(y,z)M_1(dy)M_1(dz)]
         &=\tfrac12 K_0(y,z)\,d^2y\,d^2z,\\
 \frac{E[e^{\xi(\phi)} k(y,z)M_1(dy)M_1(dz)]}{E e^{\xi(\phi)}}
         &=\tfrac12 K_{1,\phi}(y,z)\,d^2y\,d^2z .
 \end{aligned}}                                                     \tag{2}
$$
$\phi\ge0$ 为光滑紧支面源，$K_{1,\phi}$ 如 t13t [压强 (1)](../../20261211-conformal-locality/choice/magnetic/pressure.md)，$K_0(y,z)=-K'(|y-z|)/|y-z|$。第二式在 $\phi$ 为零的区域也成立。因而真实面源下两次一次标记的重权乘积具有确定的绝对连续均值。

## 一次标记的截断误差

记 $T(g,t)=\int g(z)T_{33}(z,t)\,d^2 z$，$U(g,t)=E[T(g,t)\mid\xi]$，$L_g=-\mathcal R_3(g)$。设 $y\in\operatorname{supp} f$，$B=B_h^y$，则
$$
 \begin{aligned}
 V_{h,t}(y)&=\Gamma_\xi(B,T(g,t))+L_g u_B,\\
    \|V_{h,t}(y)\|_2&\le C t^\kappa h^{3/2},\\
    \|V_{h,t}(y)\|_1&\le C t^\kappa h/g(h).
 \end{aligned}                                                     \tag{3}
$$
对两端保持固定正距的所有小 $h,t$，常数一致。第二行按 [通量与小窗 (2)](../../20261211-ising-c4-05/energy/profile.md) 对高度导数积分。第三行不能只从第二行放宽范数得到。

为证第三行，用该稿同一侧顶面替换，在原格取 $y$ 附近半径为固定小数的半盒，将 $B$ 在侧顶面及内部底面投影，减去最小值再除以振幅 $V$，得 $0\le J\le1$。$V$ 只读这个远于 $g$ 的底面片，且
$$
                          E V\le C h/g(h).
$$
确实 $V$ 可按 [贴壁 (1)](../../20261211-ising-c4-05/wall.md) 及固定倍率清洁 Harnack 上盖于 $C w_h(y)$，先在原格以相同归一磁窗处理，转到场用 [点标记的一阶矩](../mark.md)。也可在原格先将每个磁点的振幅比较到远处轴站后用镜像差取平均。在高度 $s$ 的偶块和中，把 $g$ 支撑分成固定个小面片，使用 [外部底面权 (1)](../../20261211-ising-c4-05/energy/block.md) 取权 $V$。令 $Z$ 是单层应力积分与 $J$ 的条件协方差，先用有限格系的有界偶块及相应 $C/s$ 格上界，则
$$
        E[V |Z|]\le (EV)^{1/2}(E[V |Z|^2])^{1/2}
                                  \le C s^{\kappa-1} E V .
$$
这里 $VZ$ 正是原小窗与单层积分的协方差。先把这一估计传给固定 $s,h$ 的连续场，再将单层换为 $T_{a3}$ 和 $\partial_a g$，按守恒在 $0<s<t$ 上积分。正高度下端取零的存在性已由 [双通量稿](pair.md) 所引的单端通量给出，故得 (3)。这里不需要给极端值投影 $J$ 确定连续版本。

## 两次分部积分

由 [双通量 (2)](pair.md)，
$$
       E[C(f,g)\Psi(v)]
           =-\lim_{t\downarrow0} E[\Psi(v)L_f U(g,t)] .
$$
对固定 $t>0$，$T(g,t)$ 在真面预测时可用有限个小壳代表之和。先应用 [单端 (1)](../boundary.md)，并将每个 $M_{q_i}(dy)$ 代回其 $h$ 逼近。写
$$
   A_i^h(y)=
        \begin{cases}
             \Gamma_\xi(B_h^y,F_i), &q_i=2,\\
             \phi_i(y),             &q_i=1 .
        \end{cases}
$$
得右侧为
$$
 -\lim_{t\downarrow0}\lim_{h\downarrow0}\sum_i d_{q_i}(h)
          \int f(y)\,
             E[\partial_i\Psi(v) A_i^h(y)\Gamma_\xi(B_h^y,T(g,t))]\,d^2y .
                                                                    \tag{4}
$$
有限 $t$ 时有 $D_y T(g,t)$ 的固定上界及局部 Hölder 性，常数允许依赖 $t$。若 $q_i=2$，多乘一个 $w_h$ 来自 $A_i^h$；若 $q_i=1$ 则没有这个额外因子。单端公式对多项式给出，所需有界 $C^1$ 函数可由 Fourier 积分推广。具体地，先取指数 $\exp(i\lambda\cdot v)$，在单端公式的随机测度版本按绝对收敛级数传递。测度质量在二次空间，$v$ 中的磁窗有任意指数矩，故各固定指数下可用 Cauchy。再对紧支光滑函数作 Fourier 反演，此时只用指数函数的真实上界一与导数上界 $|\lambda|$。最后对有界导数函数先光滑截断再卷积，按真实面律和有限的加权测度作支配收敛。

在 (4) 中将最后因子换成 $-L_g u_{B_h^y}$。$q_i=2$ 时用 (3) 的二次估计与 $\|A_i^h\|_2\le C h^{3/2}$；$q_i=1$ 时用 (3) 的一次估计。乘上各自 $d_{q_i}(h)$ 后总误差至多 $Ct^\kappa$。于是 (4) 等于
$$
 \lim_{h\downarrow0}\sum_i d_{q_i}(h)
             \int f(y)\, E[\partial_i\Psi(v) A_i^h(y)L_g u_{B_h^y}]\,d^2y .
                                                                    \tag{5}
$$
该极限的存在也由下一步直接得到。

对固定的 $h,y$ 在 (5) 中再用一次单端公式。这一步可把 $A_i^h$ 视作预测变量的多项式，因为对 $q_i=2$ 它是 $u_{B F_i}-u_B u_{F_i}$。取 $h$ 小于各 $F_i$ 的最低高度余量的固定小倍，$B$ 可在分离小盒取有界代表，保留 $u_{BF_i},u_B$ 及下面与近面小窗的协方差。单端公式的乘法微分给
$$
    D_z(B F_i)-u_B D_zF_i-u_{F_i}D_z B
       =\lim_{l\downarrow0}
               \frac{\kappa_\xi(B,B_l^z,F_i)}{w_l(z)} .
$$
此处左侧是三项的组合，不把预测的乘积误当作乘积的预测。$q_i=1$ 时 $A_i^h$ 是确定的面窗值，导数为零。每次微分 $\partial_i\Psi$ 则得 $\partial_{ij}\Psi$ 与相应的 $b_j(z)M_{q_j}(dz)$。同时，
$$
 \frac{D_z B_h^y}{w_h(y)}\longrightarrow k(y,z),\qquad
 \frac{D_z(B_h^y F_i)-u_{B_h^y}D_zF_i-u_{F_i}D_zB_h^y}{w_h(y)}
                                      \longrightarrow c_i(y,z).
$$
以上为两端分离时的局部一致收敛，来自 [两点核 (1)](../../20261211-ising-c4-05/energy/kernel.md)。按相应项乘回 $w_h(y)$ 或 $w_h(y)^2$，即得 (1) 的两行。

说明最后的积分极限。$M_{q,h}(dy)=d_q(h)w_h(y)^q\,d^2y$ 对每个固定紧片的质量均按 [曲线稿 (1)](../curve.md) 二次收敛，$M_j$ 的相应质量也属二次空间，故与另一端质量的乘积一次收敛。空间变动因子 $b_i,k,c_i$ 在两个分离的紧集上一致有界且可取连续版本，按确定的有限格分割和各自的 Hölder 上盖作逼近。$\Psi$ 各导数只作一个与积分点无关的有界随机系数。这也说明无需在两个给定的穿孔概率下另选联合版本。

## 面磁源检验

当 $\Psi$ 只用原始面变量时，(1) 仅含 $k M_1 M_1$。取 $\Psi=\xi(\phi)^2/2$，可先用二阶导数一致有界的平滑截断，原面律下用 Wick 四次矩。以 $\phi$ 在 $f,g$ 支撑都恒为一，[密度稿 (1)](score.md) 给 (2) 首式。先取每一对分离的非负光滑权，再穷尽对角外。

若 $\phi$ 在两片都严格正，先假定 $f,g$ 非负。令 $\Psi_N(x)$ 满足 $\Psi_N''(x)=e^x\chi(x/N)$、$\Psi_N(0)=\Psi'_N(0)=1$，其中 $\chi$ 是径向非增的光滑紧支截断，近零为一。$\Psi_N$ 至多线性增长，(1) 对它仍成立。可再乘外截断，固定 $N$ 时二阶导数一致有界并点态收敛，左端由线性增长上盖传递。此时 $0\le\Psi_N(x)\le e^x$ 对 $x\ge0$ 成立，$x<0$ 可用 $C(1+|x|)$ 上盖，故 $\Psi_N(\xi(\phi))\to e^{\xi(\phi)}$ 于原律二次空间。右侧对非负测度用单调收敛。结合 [密度稿 (4)](score.md)，得到
$$
 E\!\iint f(y)\phi(y)g(z)\phi(z)e^{\xi(\phi)}
                           k(y,z) M_1(dy)M_1(dz)
    =\tfrac12 E[e^{\xi(\phi)}]\iint f(y)\phi(y)g(z)\phi(z)
                         K_{1,\phi}(y,z)\,d^2y\,d^2z .
$$
在两枚权中除去严格正的窗因子即可。

对任意非负光滑紧支 $\phi$，加上 $\delta\psi$，$\psi$ 非负且在两片都严格正。$K_{1,\phi+\delta\psi}\to K_{1,\phi}$，以 [压强稿](../../20261211-conformal-locality/choice/magnetic/pressure.md) 的分离级数和 $K_0$ 上盖即可。上式去掉窗因子后的右侧因而有极限，左侧先用 Fatou 知 $\delta=0$ 的测度积分有限。对 $0\le\delta\le1$，指数用 $\delta=0,1$ 两端指数之和上盖，再用支配收敛。这样 (2) 在两片均无源时也成立。

两个端点的 $M_1$ 在给定面下是同一份随机测度，(2) 取真实面平均，不能换成两个独立的平均单标记。在加入非负源时，(2) 与 [压强稿 (1)](../../20261211-conformal-locality/choice/magnetic/pressure.md) 合用给出
$$
 \tfrac12 K_0(y,z)\,d^2y\,d^2z
 \ \le\ E[e^{\xi(\phi)}k(y,z)M_1(dy)M_1(dz)]
 \ \le\ \tfrac12 E[e^{\xi(\phi)}]K_0(y,z)\,d^2y\,d^2z .
$$
本页没有对角延拓。第一式的核随距离缩短如二点乘距离逆平方，故不能在没有适当消去的情况下直接填入整个对角。

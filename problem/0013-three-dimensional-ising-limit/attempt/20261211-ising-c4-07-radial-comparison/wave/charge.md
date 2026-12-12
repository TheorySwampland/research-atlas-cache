# 共纵坐标的两枚局部推进荷

采用 [08 的单槽推进 Ward (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md)、[应力的从属性与能量界](../../20261211-ising-c4-08-even-spectrum/operator.md)和 [t16w 双磁软输出 (1)](../../20261211-conformal-locality/light/vertex.md)及其上游。按 $2\,du\,dv-dy^2$，$a,b$ 是两个纵向正动量。以下真空谱估计取[08 的伸缩不变概率](../../20261211-ising-c4-08-even-spectrum/average.md)的增广网，可以有有界中心乘子。所有跨端输入都是候选，特别是软输出稿的频窗和中心化条件。

令 $\eta(y,z)$ 光滑紧支于两个相离的有界开区间 $I<J$ 之积，写
$$
      B_\eta=\iint\eta(y,z)\phi(0,0,y)\phi(0,0,z)\,dy\,dz,\quad
      B_\eta^\circ=B_\eta-\langle\Omega,B_\eta\Omega\rangle,
      \qquad \Phi=B_\eta^\circ\Omega .
$$
$B_\eta$ 按软输出稿的能量带矩阵元及光滑向量的型读取。特别是它的两端只须某个固定有限阶的普通能量图范数，不把两枚磁点当作有界算子。设 $x=C\Omega$，$C$ 是中心化、翻号偶、紧局域且 Poincaré 共轭光滑的有界算子，或软输出稿允许的积分叠加。

## 结论

令 $h$ 实光滑紧支，在 $\bar I,\bar J$ 邻域分别为任意常数 $c_1,c_2$。取 $1<\sigma<2$，$\lambda$ 为支在 $(-1,1)$ 的实 Gevrey $\sigma$ 窗，积分一。写
$$
       \omega(t)=2\lambda(t)+t\lambda'(t),\qquad
       \lambda_\delta(u)=\delta^{-1}\lambda(u/\delta),\qquad
       \omega_\delta(u)=\delta^{-1}\omega(u/\delta).
$$
特别 $\int\omega=1$。对本页 (1) 只取下文[远端及改换法窗](#远端及改换法窗)所列的两代表推进 Gaussian 测试 $x$，包括扩楔版本。固定光滑实紧支 $\chi$，在 $[-1,1]$ 恒一，支在 $[-2,2]$。选充分小的固定 $d>0$，$L=d/\delta$。则存在 $\nu_1>0$ 使得
$$
 \boxed{\quad
       \left|\left\langle
            \left[\int\omega_\delta(u)\chi(v/L)v h(y)T_{vv}\,
                                                      du\,dv\,dy\right]x,
                             \Phi\right\rangle\right|
                      \le C\,\delta^{\nu_1}.
        \quad}                                                       \tag{1}
$$
常数对支撑位置和有限个 Poincaré 半范数按软输出稿的固定多项式控制。各量均先在固定 $\delta$ 计算，不作未涂抹通量的算子域断言。

## 低纵动量的真空测试

本段中 $r_\delta$ 是非真空向量，若对每个固定 $n$ 有
$$
        \big\|(1+\delta a+b/\delta)^n r_\delta\big\|\le C_n,
                                                                    \tag{2}
$$
则对某个 $\nu_1>0$，
$$
             |\langle r_\delta,B_\eta^\circ C\Omega\rangle|
                           \le C\,\delta^{\nu_1}.                    \tag{3}
$$
事实上按 $1+\delta a+b/\delta\asymp 2^j$ 分带。在 $2^{j+1}\delta\le1$ 上取软输出稿的 $\epsilon=2^{j+1}\delta,\ D=2^{2j+2}$，得到 $C\,2^{j(2m+\nu)}\delta^\nu$。其余带用固定阶能量图的上盖，因该带普通能量至多 $C 2^j/\delta$，多取若干个 (2) 中的阶数即可。换 $B_\eta^\circ$ 为其伴随仍成立。若 $C$ 与两个磁点均有严格类空余量，按软输出稿的移序也有
$$
                       |\langle C r_\delta,\Phi\rangle|
                             \le C\,\delta^{\nu_1} .                 \tag{4}
$$
可逐个实推进值使用，常数只按推进参数的固定指数增加。需要的是 $C$ 的中心化，不是 $r_\delta$ 的弱收敛。前提 (2) 还允许将任一边乘任意有界中心标签。

用 [08 三类应力真空波](../../20261211-ising-c4-08-even-spectrum/parabola.md#三类独立的质量波)，凡下式的紧流真空波均满足 (2)，其中 $f_i$ 位于固定紧支光滑有界集，省略共同积分测度，
$$
 \int\big[
        \delta^{-2} f_1(u/\delta,v/L,y)T_{vv}
      + f_2(u/\delta,v/L,y)T_{uv}
      + \delta^2 f_3(u/\delta,v/L,y)T_{uu}
      + \delta^{-1} f_4(u/\delta,v/L,y)T_{yv}\big].
                                                                    \tag{5}
$$
这是因为 $du\,dv$ 在这两份伸缩后只给固定因子 $d$。真空波四类应力分别有 $C b^2,C ab,C a^2,C b\sqrt{ab}$ 的上盖。以 $b=\delta B$ 换元后，剩下 $dB\,dk\,dM/B$ 中的多项式乘 $(1+B+(M^2+k^2)/B+|k|)^{-N}$，$N$ 可任意大。$B\downarrow0$ 时将 $M,k$ 同时按 $\sqrt B$ 伸缩即得可积。增广网中的应力均取去掉真空常数的版本。

## 对两个点分别作推进

记推进流和其守恒式为
$$
             j_\alpha=vT_{\alpha v}-uT_{\alpha u},
          \qquad \partial_u j_v+\partial_v j_u-\partial_y j_y=0 .
$$
先考虑
$$
             Q=\int h(y)\lambda_\delta(u)\chi(v/L) j_v .
$$
构造一个在两个点的因果邻域内都代表完整荷的紧流。令 $H(t)=\int_{-\infty}^t\lambda(s)\,ds$。取实光滑 $\alpha(v/L)$，在 $|v|\le L/2$ 为零，在 $|v|\ge L$ 为 $2\operatorname{sgn}v$，绝对值至多二。置
$$
      P=H(u/\delta+\alpha(v/L)),\qquad
      Q_*=\int h(y)\chi(v/L)
                       \big((\partial_u P) j_v+(\partial_v P)j_u\big).
$$
$Q_*-Q$ 支在 $L/2\le|v|\le2L,\ |u|\le3\delta$，为 (5) 类。下节处理它作用于 $x$ 后的配对。

对足够小的 $d$，$Q_*$ 与 $B_\eta$ 的交换子在光滑向量的型上为零。给出局部荷论证。对单点 $(u,v,y)=(0,0,y_i)$，$y_i$ 在任一端的横窗内，取其充分小邻域。若时空点在该邻域的因果未来或过去，且 $|u|\le4\delta,\ |v|\le3L$，横向离 $y_i$ 至多 $C\sqrt{\delta L}$ 加上邻域本身的余量。取 $d$ 小使此处 $h$ 恒为 $c_i$。取普通时间 $t=(u+v)/\sqrt2$ 的光滑阶跃 $H_0(t)$，过渡在 $|t|<\delta/10$，令 $J_0$ 为 $dH_0$ 乘足够大的紧空间截断所给的通常推进荷。比较 $Q_*$ 与 $c_i J_0$：在上述磁点小邻域的因果集附近，两份一形式之差为 $c_i\,d(P-H_0)$。确实 $|v|\ge L$ 的未来侧有 $v>0,\ u\ge-\delta/4$，故 $P=H_0=1$；过去侧同理为零。$|u|\ge4\delta$ 时也有两者同为常数。因此差的原函数在因果集附近只需 $|u|\le4\delta, |v|\le 2L$ 的部分。可乘紧支截断，保持该因果集附近的微分不变：先在上述盒外稍加余量，在横向用覆盖所需 $C\sqrt d$ 邻域的紧窗。所得精确微分的应力流积分由守恒为零，余下两紧流的差与磁点邻域类空。这里 $dP$ 对应 $\partial_u P\,j_v+\partial_v P\,j_u-\partial_y P\,j_y$，普通时间方向的 $dH_0$ 给 $H_0'(t)j_t$。

对该邻域内的光滑时空磁窗，$[Q_*,\phi(f)]$ 遂等于 $c_i[J_0,\phi(f)]$，后者是 [08 推进荷 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md#固定紧支磁字)的几何推进导数。所用单槽推导只要求因果投影上有空间截断余量，允许跨过 $x=0$，无需在楔内。对两枚分离磁窗相乘可在共同光滑域用乘积法则。再分别送往两个磁点，按[双磁软输出稿的紧能带平滑性](../../20261211-conformal-locality/light/vertex.md#固定能带及两种次序)和各阶导数的多项式上盖，配对两侧均按任意能量光滑向量收敛，包括磁点位置的一阶分布导数。因 $v\partial_v-u\partial_u$ 在两个点分别为零，标量磁点的几何导数都为零。于是
$$
              \langle Q_*x,\Phi\rangle
                       =\langle (B_\eta^\circ)^*x,Q_*\Omega\rangle
                         =O(\delta^{\nu_1}),                        \tag{6}
$$
最后用 (5)、(3)。这一步并不要求 $c_1=c_2$。

## 远端及改换法窗

先说明 $Q_*-Q$ 以及下文同类的远端项。此处进一步取 $x$ 为具有右、左两种有界局域代表的推进 Gaussian 向量，或 [02 双代表 (7)–(8)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#两种有界代表)的扩楔版本。记两个代表为 $A,D'$，均中心化。右楔原始测试为共同余量内的紧局域测试。将两份 Gaussian 都在 $|s|\le\tfrac12\log(1/\delta)$ 光滑截断，余项在任意固定阶真空能量图中为任意幂小。截断的每个右代表在 $u<-c\sqrt\delta,\ v>c\sqrt\delta$，左代表满足相反不等式。后一条用模共轭为几何楔反射和复共轭，反射的中心在扩楔顶点。两者均与磁点有类空余量。

此时正 $v$ 远盖与左代表逐片类空，负 $v$ 远盖与右代表逐片类空。因此两者作用于 $x$ 后，可用各自的代表作用在 (5) 型真空波上，误差在任意固定能量图中为任意幂小。有限窗的能量图费用只依赖 Schwartz 半范数的固定多项式，由 [08 应力能量界](../../20261211-ising-c4-08-even-spectrum/operator.md)和对易平移微分得到，足以支付截断误差。故可用 (4) 证明这两项的配对均为 $O(\delta^{\nu_1})$，从 (6) 得到同一上盖用于 $Q$。

用 $\partial_u T_{vv}=\partial_y T_{yv}-\partial_v T_{uv}$ 在固定紧窗分部，得到
$$
 \begin{aligned}
 Q={}&\int\omega_\delta(u)\chi(v/L)v h(y)T_{vv}\\
      &-\int u\lambda_\delta(u)\chi(v/L)v h'(y)T_{yv}\\
      &+\int u\lambda_\delta(u)(v/L)\chi'(v/L)h(y)T_{uv}.
 \end{aligned}
$$
末行是同类远盖，第二行是 (5) 型且因 $h'$ 在两窗邻域为零，整枚流与两磁点类空，故直接用 (3) 如 (6)。于是得到 (1)。

**测试范围。** (6) 对开头的局域 $C$ 成立；从 (6) 到 (1) 的远端移序使用了上述两种代表，因此 (1) 仅对该小节规定的推进 Gaussian 及扩楔版本断言。

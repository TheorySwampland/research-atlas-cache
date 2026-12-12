# 正源变分值在硬端至多有二次增量

本页采用[单向硬钉序](order.md)和其中的小胞替换、[顶点化 (3)–(4)](../vertex.md)、[正场下双流删除与完全单调性][del]。只考虑真实切线 $X$ 及其一枚固定倍率 $Y=X(k\,\cdot)$，可在开始时给 $X$ 乘任意正常数。以下不要求 $X$ 的尺度律。硬端的慢速反向估计尚待证明。

## 变分值

取有界开集 $D$ 和固定非负光滑紧支概率窗 $f$，两支撑正距。源 $g\ge0$ 取遍 $C_c^\infty(D)$，写 $|g|=\int g$。固定 $\epsilon,\delta>0$，记
$$
 \begin{aligned}
     B_X(h)&=b_X(h)[f]-\epsilon(Q_X(h)+m_X(h)[f]),\\
     D_Y(g)&=b_Y(g)[f],\\
     J_t(g)&=B_X(g/t)-D_Y(g)-\delta |g|,\\
     M_t&=\sup_g J_t(g),\qquad M_{0+}=\lim_{t\downarrow0}M_t .
 \end{aligned}
$$
其中 $b_Z=DQ_Z$，$m_Z$ 是实倾斜磁均值。由 GHS、FKG，$B_X,D_Y$ 均沿正实场非增，$M_t$ 随 $t$ 非减，$0\le M_t\le1$。允许 $D$ 取有限个分离立方的稍大开邻域。

若[硬钉序 (1)](order.md)被违反，可取 $D,f,\epsilon,\delta$ 使 $M_{0+}>0$。事实上先取违反的立方图样 $A$，选 $g$ 为在其内部严格正、外部为零的光滑窗的大常数倍。其饱和读数与 $\mathbf1_A$ 相同。可先夹在略内缩立方与 $A$ 的正剂量之间，送剂量到无穷，再用[移动面 (4)][fixed]及[磁荷梯度差 (4)](comparison.md)送内缩量到零。对磁化只需探针隔开时的上盖。先使 $D_Y(g)$ 足够接近该侧的硬钉读数，再依次取 $\epsilon,\delta$ 小。

**结论。** 存在 $C<\infty$、$t_0>0$ 使
$$
      \boxed{\qquad
        0\le M_b-M_a\le C(b^2-a^2)
                         \qquad (0\le a<b\le t_0)
                       \qquad}                                     \tag{1}
$$
式中 $M_0$ 指 $M_{0+}$。常数可只依两场的共同短距极限与所取微观探针，不必依赖 $\epsilon,\delta$。此处没有把上确界和 $t\downarrow0$ 交换。

## 保留总质量的小胞代换

取一列 $r\downarrow0$，记 $a_r=\sqrt{K_X(r)}$，由滑动幂 $a_r\to\infty$。可沿子列同步取得
$$
          X(r\,\cdot)/a_r\to U,\qquad Y(r\,\cdot)/a_r\to V .
$$
后者即 $U(k\,\cdot)$。取光滑非负紧支概率窗 $p$，记
$$
       c_Z(s)=Q_Z(s p)/s=1-P_Z s^2+O(s^4),
       \qquad P_Z=-[z^3]Q_Z(z p)>0,\qquad Z=U,V .
$$
非负性由 GHS，严格性可用[四点下盖 (2)][four]取三枚近窗和一远腿，也可用[非零奇阶][point]对两场分别选正窗，取和后用三线性核非负。$s>0$ 只需小且固定。

对任何 $t>0$ 与 $g$，有
$$
       \boxed{\quad
       M_t\ge B_X(c_U(s)g/t)-D_Y(c_V(ts)g)-\delta |g| .
               \quad}                                              \tag{2}
$$
证明时将 $g$ 换成若干枚同形非负微观脉冲，各枚为
$$
                 \frac{t s}{a_r} r^{-3} p((x-x_i)/r).
$$
中心取在步长 $\asymp_{g,t,s} a_r^{-1/3}$ 的格网上，使 $(ts/a_r)\sum_i\delta_{x_i}\to g\,dx$，可用[小胞选点 (7)][replace]，中心限于 $g$ 支撑的固定紧邻域内。脉冲支撑最终包含于 $D$，总质量趋于 $|g|$。$g=0$ 直接处理。单胞对 $X$ 的真实输入需除以 $t$，因此两边的单胞磁荷分别为
$$
            \frac{Q_{X(r\cdot)/a_r}(s p)}{a_r},\qquad
            \frac{Q_{Y(r\cdot)/a_r}(ts p)}{a_r}.
$$
各为 $a_r^{-1}$ 量级，常数允许依 $s,t$，相对于原脉冲质量各趋于 $c_U(s)/t,c_V(ts)$。

给出替换的细节。在任一微格极限中，脉冲指数权按零场均值归一，其一次绝对矩为一，磁荷乘其支撑尺度的 $g_{\rm lat}$ 有固定正下界。与[硬钉替换 (4)–(5)][replace]一样，改放半径为胞宽 $\tau$ 倍的均匀软源，质量取该单胞磁荷乘 $1\pm C_{s,t}\tau^\gamma$。原脉冲半径除以胞宽为 $o_r(1)$。用距中心为胞宽固定比例的无场界面，原脉冲归一权按[相对投影 (1)][projection]的绝对误差相对于磁荷为 $o_r(1)$，均匀软源用中心化权的误差为 $O(\tau^\gamma)+o_r(1)$。后一个小量来自单胞均方根 $O_{s,t,g,\tau}(a_r^{-1+\beta/3})$，$\beta<3/4$。FKG 逐个替换夹住远端磁荷和分离窗 $f$ 上的磁化。还可同时施加 $z f$，$z\ge0$ 固定，因为其支撑与全部胞有正距。在固定 $r,\tau$ 时先取实现两场的原格极限，每一张表的胞数有限。再送 $r\downarrow0$，均匀软源的密度对固定 $\tau$ 一致有界，经验弱极限为对应倍数的 $g$。以近对角可积、Wick 和局部磁荷一次上盖传递读数，最后送 $\tau\downarrow0$。由[割线误差 (6)](order.md)，沿 $z f$ 的一阶导数同样收敛。于是取原脉冲表的 $J_t$ 极限就得 (2)。

## 近极值的两个导数

记非负量
$$
      H_X(h)=-\left.\partial_\xi\right|_0 B_X(e^\xi h),\qquad
      L_Y(g)=-\left.\partial_\xi\right|_0 D_Y(e^\xi g).
$$
有绝对常数 $C_1$ 使 $L_Y(g)\le C_1$。对给定 $t>0$，取 $J_t(g_n)\to M_t$ 的任意列。那么
$$
 \begin{aligned}
       &L_Y(g_n)-H_X(g_n/t)-\delta |g_n|\longrightarrow0,\\
       &\limsup_n\big(P_U H_X(g_n/t)-t^2 P_V L_Y(g_n)\big)\le0 .
 \end{aligned}                                                       \tag{3}
$$

先核对导数的统一性。$s\mapsto b_Z(\sqrt{s}\,h)[f]$ 对 $s>0$ 完全单调，在零处为一。确实有限格对每对站的截断二点比按[双流删除 (2) 与真实参数递推][del]完全单调，取正加权平均、远端极限和实际磁格极限，有限差分的不等式保留，再用实解析性取回各阶导数。其对数变量的固定阶导数有绝对上界。例如对任一有界完全单调函数 $F$，在 $s/2$ 关于 $s$ 逐阶展开，各项及余项均非负，故 $|s^j F^{(j)}(s)|\le 2^j j! F(s/2)$。这也给 $L_Y$ 的绝对上盖。$s\mapsto Q_Z(\sqrt{s}\,h)/\sqrt{s}$ 和 $s\mapsto m_Z(\sqrt{s}\,h)[f]/\sqrt{s}$ 同样完全单调，由从零积分 $b$ 和实场截断二点而得。因 $Q_Z$ 在固定支撑上一致有界，$m_Z[f]$ 在分离探针上一致有界，后两者的对数强度导数在强度一附近一致有界。可依固定支撑与 $\epsilon$，不依源的大小与振荡。

近极值列有 $\delta |g_n|\le 1+o(1)$，故沿 $g_n\mapsto e^\xi g_n$ 的二阶导数在零附近一致有界。双向试验及近极值立即给 (3) 首行。由 (2) 及上段的统一 Taylor 余项，
$$
   M_t\ge J_t(g_n)+s^2\left[P_U H_X(g_n/t)
                      -t^2 P_V L_Y(g_n)\right]+O_t(s^4).
$$
先送 $n\to\infty$，再送 $s\downarrow0$ 得次行。因此对所有近极值列有
$$
          \limsup_n H_X(g_n/t)
             \le (P_V/P_U)t^2\limsup_n L_Y(g_n)
             \le C_1(P_V/P_U)t^2 .                                  \tag{4}
$$
若 $t^2 P_V/P_U\le1/2$，还可用 (3) 消去 $L_Y$，把右端改为 $2(P_V/P_U)t^2\limsup_n\delta |g_n|$。

## 变分值的积分

在每个正紧区间上，$J_t(g)$ 关于 $\log t$ 的导数等于 $H_X(g/t)$，一致有界，故上确界局部 Lipschitz。任取可微点 $t$，沿该点的一列近极值用相邻的两个对数参数比较。对数参数的一阶 Taylor 余项统一为 $O((\Delta\log t)^2)$，由正负两向比较即得 $H_X(g_n/t)\to t M'_t$。按 (4)，几乎处处有
$$
                  0\le t M'_t\le C_1(P_V/P_U)t^2 .
$$
在正紧区间上积分，最后令下端点趋零，即得 (1)，可取 $C=C_1 P_V/(2P_U)$。结论的证明事实上允许任何有限 $t_0$，固定 $t$ 时所用微观 $s$ 可依它充分小。

## 边界

同一结论适用于删去总质量代价的情形。此时 (3) 首行没有质量项，故当 $t^2P_V<P_U$，有 $tM'_t=0$ 几乎处处，变分值在这段区间恒定。留总质量代价时，$g_n$ 仍可随 $t$ 集中到越来越细的区域。若能在 $M_{0+}>0$ 时，找到一列 $t\to0$ 上的近极值列使 $H_X(g_n/t)/t^2$ 在先送 $n$ 的意义下无界，就与 (4) 矛盾。只证明单枚固定平滑窗有此性质不够。

[del]: ../../20261211-conformal-locality/choice/magnetic/delete.md
[four]: ../growth.md
[point]: ../../20261211-ising-kac-fold/extremal/point.md
[replace]: ../../20261211-ising-kac-fold/extremal/capacity.md
[projection]: ../../20261211-ising-kac-fold/extremal/order.md
[fixed]: ../../20261211-tangent-uniqueness/box/fixed.md

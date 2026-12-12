# 两个法向热时的混合差与端点的一阶项

Lacia，ising-06。采用[反向位移](hyperbola.md)、[双楔乘法](product.md)、[实时间负转移](../jetcheck/strip.md)和 t16w [单腿](../../20261211-conformal-locality/marginal/one.md)、[内段](../../20261211-conformal-locality/marginal/interior.md)的候选输入。固定一枚实际切线。单腿稿的[共同纵坐标](../../20261211-conformal-locality/marginal/axis.md)采用修正后的 Git blob `106c8f76`。这页的新增读数是两个独立法向热时、横质心内段上的质量图估计。两端分别仿射时，特殊测试上的共同时间标量式另见 [07 横移 (1)–(2)](../../20261211-ising-c4-07-radial-comparison/wave/affine.md)（`7dfdfc80`）和 [t16x 两端 (1)–(2)](../../20261211-ising-kac-fold/mirror/tilt.md)（`1010434b`）。

## 结论

两横窗有正间隔，记作 $I<J$，$\eta\in C_c^\infty(I\times J)$，$y,z$ 在左右两窗内。用 $i=y,z$ 指某一端点，$x_i$ 是对应实坐标。沿用 $a_y,a_z,b,E,\Psi=\Psi_\eta$，$L=M^2+k^2=2ab$，$Y=i\partial_k$，$\delta=\beta-1/2$。在 $b$ 标架取光面乘子 $H_g=bG_g$，$g$ 实光滑有界且各阶导数有界。定义
$$
   d_g=\frac{g(z)-g(y)}{z-y},\qquad c_g=g(y)-yd_g,\qquad
   A_g=c_g+d_gY,\qquad \Delta_g=G_g-A_g,\qquad
   D_i g=g'(x_i)-d_g .
$$
凡含端点参数的乘法先作用在 $\eta$ 上，$Y$ 留在输出。比如
$$
   \Delta_g T\Psi_\eta=G_g T\Psi_\eta
                         -T\Psi_{c_g\eta}-Y T\Psi_{d_g\eta}.
$$
热算子 $T$ 不必与 $Y$ 对易。配对按第二槽线性。取 $\xi$ 支在 $b\in[b_0,R]\Subset(0,\infty)$ 及 $Y\in K\Subset(\sup I,\inf J)$。固定 $\delta<r<1/2$，$N_n(\xi)=\sum_{j=0}^n\|E^r k^j\xi\|$。设 $t_y,t_z$ 在任意固定正紧段内。存在 $n<\infty,\gamma>0$ 使
$$
 \boxed{\quad
   |\langle\xi,b\Delta_g(e^{-\epsilon t_y a_y}-1)
                       (e^{-\epsilon t_z a_z}-1)\Psi_\eta\rangle|
                       \le C\epsilon^{1+\gamma}N_n(\xi).
   \quad}                                                          \tag{1}
$$
不要求端点值或斜率有任何关系。允许对 $t_y,t_z$ 求任意固定阶导数，常数依赖阶数，可取共同的正 $\gamma$。

对于一枚端点 $i$，若线性组合 $\sum_\nu(g_\nu,\eta_\nu)$ 满足
$$
                   \sum_\nu g_\nu''(x_i)\eta_\nu(y,z)=0 ,            \tag{2}
$$
则该端的导数满足
$$
 \boxed{\quad
  \sum_\nu\langle\xi,b\Delta_{g_\nu}
                  a_i e^{-\epsilon(t_y a_y+t_z a_z)}
                      \Psi_{\eta_\nu}\rangle
      =\left\langle\xi,\Psi_{\partial_i
                   \left(\sum_\nu (D_i g_\nu)\eta_\nu\right)}\right\rangle
                                      +O(\epsilon^\gamma N_n(\xi)).
   \quad}                                                           \tag{3}
$$
例如若 $g$ 在两窗各自仿射，(2) 对两端均成立。本文的组合都是有限和或固定横盒上的光滑张量展开，$\partial_i$ 作用于整个括号。$a_i e^{-\epsilon(t_y a_y+t_z a_z)}$ 在共同谱上读取。

## 端点的切向平移

先在[双楔乘法 (2)](product.md#楔中的乘法)中处理未平移到零的涂抹，取两磁点位置为 $(u_i,v_i,x_i)$，$u_y,u_z$ 异号，各点各在自己的楔。$g$ 未紧支时，先乘大截断。$H_g$ 在固定 $b$ 带上按普通范数逐向量收敛，在质量半阶图上一致有界，因斜率上盖不变。对普通时空窗可移到两槽，光滑涂抹后由 $b$ 上盖去截断。在零面上也可直接用有界剖面。若剖面换成仿射函数 $A_g$，(2) 同样成立，因为 $b,bY$ 是真实平移与零旋转，对乘积按乘法法则作用。此步的端点系数可先对测试作乘法。故对 $b\Delta_g$ 也有相应的两项乘法公式。

在作用于第 $i$ 枚磁点的真空腿，把 $b\Delta_g$ 写为
$$
  b(G_g-F_i(Y))+(D_i g)b(Y-x_i),\qquad
            F_i(Y)=g(x_i)+g'(x_i)(Y-x_i) .                          \tag{4}
$$
第一项在该点有二阶消去。第二项可在涂抹后完全求出。具体用保持 $u$ 的零旋转加平移，对实参数 $l$ 作用为
$$
    (u,v,x)\longmapsto
         (u,v+l(x-x_i)+l^2u/2,\ x+lu).
$$
在第 $i$ 点的 $v$ 导数系数为零，故 $b(Y-x_i)$ 作用在这一真空腿是 $-\mathrm i u_i\partial_i$。$\partial_i$ 只微分这一磁点。横向分部，去 $v$ 涂抹，取混合差后这两项分别为
$$
      \mathrm i u_i\left\langle \xi,
        U_i(u_i)\big(U_j(u_j)-1\big)
                 \Psi_{\partial_i((D_i g)\eta)}\right\rangle ,
            \quad j\ne i,\qquad U_i(u)=e^{iu a_i}.                 \tag{5}
$$
这里只需相同的两枚区间，$a_i$ 的标号在区间内不随点改变。因外端 $b\ge b_0>0$，可在式中使用已去真空的波。

说明与两份仅一端移动项相减时的域。对双腿，$u_y,u_z$ 均在固定反号开半轴的紧段内作光滑涂抹。由[双楔稿 (3)](product.md#楔中的乘法)的有界带配对与共同 $u$ 导数，$v$ 窗可收缩到零。对单腿，保留不移动的另一点 $j$ 在 $u_j=0$。$b\Delta_g$ 的剖面在 $x_j$ 正好为零，由点型共轭和零旋转可移过该点，不论 $g$ 在其邻域是否仿射。逐项用[一次消去 (3)](../../20261211-conformal-locality/marginal/one.md#仿射部分的取法)的对易论证，将其中的热乘子换成实 $u_i$ 窗的 Fourier 乘子。它是 Schwartz，故[共同纵坐标 (2)、(4)](../../20261211-conformal-locality/marginal/axis.md)适用。由该稿先插在 $[0,R]$ 邻域为一的 $\rho(P_i)$，$P_i$ 是 $b$ 面上在移动窗取一、在另一窗取零的读数。此乘子在保留的严格负转移中可删，因为 $0\le P_i\le b'< b\le R$。在其余段，若保留它，[负转移稿 (4)–(9)](transfer.md#位置截断的误差)的空间矩上盖仍有效，因为 $P_i$ 与 $b',Y'$ 对易，$\rho(P_i)$ 在质量半阶图上的上盖至多为 $b'$ 的固定多项式，在零端无损。故对第一项可撤去它，误差任意次幂小。对第二项也可用同一截窗去除，或直接用单腿稿 (4) 的横移计算。后者对实涂抹就是 (5) 中减掉的单腿项。该计算用 $b'(Y'-x_i)$ 对裸单磁波的作用，在物理点上就是上述 $-\mathrm i u_i\partial_i$，移回共同纵坐标式前保留 $\rho(P_i)$。未把没有纵窗的单磁波当成 Hilbert 向量。

## 双差的费用

对混合差使用[反向实位移 (1)–(3)](hyperbola.md)，两枚实时间取为
$$
                u_y=\sigma\epsilon t_y e^{w+v},\qquad
                u_z=-\sigma\epsilon t_z e^{w-v}.
$$
先保留 $w$ 上的 $e^{-iT w-w^2}$，在 $\log|u_y|,\log|u_z|$ 各作单位光滑分割。每个格的固定半范数费用至多为 $C_m(1+|T|)^m e^{-c_0 w^2-|v|}$，格参数取中心。用[实时间负转移](../jetcheck/strip.md)的分段方法。两时间有一个落在 $[\epsilon^{2-c},\epsilon^c]$ 以外时，按[双权图尾 (3)](hyperbola.md#两端时间的去除)对原始混合差估计，不作 (4) 的分解。$bG_g,b,bY$ 可作用在 $\xi$ 一侧，$bY$ 只须在 $K$ 略外截断。选 $c>0$ 充分小得 $C(1+|T|)^m\epsilon^{1+\gamma}N_n(\xi)$。

在保留的格内，设本腿及另一腿实时间模长分别为 $S,T'$ 的固定倍数。式 (5) 对一枚固定格的费用至多 $C S(T')^{r-r_0}\|\xi\|_r$，其中 $\delta<r_0<r$。确实按[双权图 (3)](hyperbola.md)的证明，$U_i$ 不作差时乘子的导数仍有相同上盖，另一端保留差即可；$u_i/S$ 是单位格的光滑有界函数。乘回上段的格权求和得到 $O((1+|T|)^m\epsilon^{1+r-r_0})$，因正端的 $e^{|v|}$ 恰被核的 $e^{-|v|}$ 消去，另一端留下严格可积的 $e^{-(r-r_0)|v|}$。

式 (4) 第一项作混合差后，由[实时间估计](../jetcheck/strip.md)给每个保留格
$$
          C N_n(\xi)\big(S^{1-\delta/2}(T')^\lambda+\epsilon^3\big),
        \qquad \delta/2<\lambda<
                          \min(r-\delta/2,(1-\beta)/2).             \tag{6}
$$
这里第一项的剖面可以在移动点处只扣自身一阶 Taylor，$g$ 可任意光滑。说明裸磁腿的幂。固定有效 $b'$ 紧带，实单位时间窗的 Fourier 乘子写成 $Q_0(d(M^2+k^2))$，$d=S/(2b')$，$Q_0$ 为 Schwartz。先令 $g(Y')$ 代替 $G_g(Y')$。所扣 Taylor 差作为 $y,Y'$ 的函数对 $Y'=y$ 有二次零点。将裸乘子在 $d k^2=0$ 处展开至一次余项，零阶逆变换就是输入横窗乘 $J[Q_0(d M^2)]$，这一项精确消失。余项普通范数至多 $C d^{1-\delta/2}$，由 $k^2$ 及至多一次 $k$ 导数的同阶上盖，横窗 Fourier 迅降。$G_g(Y')-g(Y')$ 一项用 $|G_g(Y')-g(Y')|\le C\Lambda^2$ 及余弦长度分片，同为 $C d^{1-\delta/2}$。另一端的磁差给 $(T')^\lambda$。非有效带的撤截断、含一次横向权的低频尾按所引估计。对 (6) 乘格权求和，用 $|1-\delta/2-\lambda|<1$，合计 $O(\epsilon^{1+\lambda-\delta/2})$，仍带固定多项式的 $T$ 费用。

在 $|T|$ 大端，可对 $w$ 作任意次分部积分。固定阶 $(\epsilon t_i e^w a_i)^h e^{-\epsilon t_i e^w a_i}$ 在双权图上有 $C_h(1+\epsilon e^w)^r$ 上盖，直接用反向位移稿 (3) 的导数证明。故任意 $m'$ 的大频界为 $C_{m'}(1+|T|)^{-m'} N_n(\xi)$。在 $|T|\le\epsilon^{-\alpha}$ 用上述共同格界，其中 $\alpha>0$ 充分小。在余下取 $m'$ 充分大，Fourier 反演在 $w=0$ 就给 (1)。$t_i$ 的任意次对数导数可先移到两实时间格权上，幂次原样，费用的多项式次数可随阶数增加。若要保持一份共同正幂，则在紧正参数区实轴上用 (1)，在固定小复盘用双权图粗上盖。两常数定理分别作两个参数的半盘延拓，按需缩小圆盘，一致保留严格正幂，再由 Cauchy 取任意固定阶导数。

## 只消当前一枚端点的曲率

现在固定 $i$，对线性组合假设 (2)。考察
$$
              \sum_\nu b\Delta_{g_\nu}e^{-v a_i}\Psi_{\eta_\nu}
                       \qquad (0<v\le1).
$$
采用[单腿 (3)–(6)](../../20261211-conformal-locality/marginal/one.md)和[内段负转移](../../20261211-conformal-locality/marginal/interior.md)的精确步骤。式 (4) 第二项贡献
$$
       -v e^{-v a_i}\Psi_{\partial_i(\sum_\nu(D_i g_\nu)\eta_\nu)} .
$$
对第一项，在保留的 $b'$ 正紧带，$d=v/(2b')$。由[磁热增益 (2)](../../20261211-conformal-locality/shellflux/gain.md)，在有界横区内逐窗可写为
$$
    \left(g_\nu(Y')-g_\nu(x_i)-g'_\nu(x_i)(Y'-x_i)
            +\tfrac12 g_\nu''(Y')\Lambda^2\right)J[e^{-d M^2}]
                              +O(d^{1+\eta_0}),
       \qquad 0<\eta_0<(3-4\beta)/10 .
$$
每项乘横向 Gaussian 核再对当前端点积分。纯标量项用 Taylor 到二阶，二阶系数经 (2) 消失，余项的 $|Y'-x_i|^3$ 给普通范数 $O(d^{3/2-\delta/2})$。含 $\Lambda^2$ 项减去 $g_\nu''(x_i)$，剩余一次距离给同一上盖。若另一端点未积分，消去先在其每个位置成立，且在所需有限次另一端点导数后仍成立，故可用横窗 Fourier 展开。其余位置与非有效的 $b'$ 按内段稿原样任意次快降。因此第一项配对是 $O(v^{1+\eta_0}\|\xi\|_r)$。对前一项用[共同纵坐标 (3)](../../20261211-conformal-locality/marginal/axis.md#全能量图)把热算子换成一，有额外的正幂。

取 $v=\epsilon t_i$，对 $t_i$ 微分。上一段实轴误差在固定稍大区间一致，复盘内有双权图的粗上盖，仍可保留某个严格正幂。式 (1) 说明补上另一腿的热算子后，除以 $\epsilon$ 的误差仍为 $O(\epsilon^\gamma)$，这就是 (3)。

**限制。** 未对不满足 (2) 的单腿余项给出零极限。一般光滑剖面可保留它们，在[局部推进](boost.md)中用不同荷的线性组合同时消去。

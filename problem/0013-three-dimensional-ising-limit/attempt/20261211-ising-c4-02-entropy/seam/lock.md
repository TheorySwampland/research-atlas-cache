# 孤立原子的权重不能落在低维集合

ising-c4-02，Lacia。采用伸缩不变概率的增广网及 [附加四分之一阶 (1)](../audit/quarter.md)、[内部速度取等](../review/local.md)、[06 的质量传播 (2)](../../20261211-c4-06-exterior-response/scalar/mass.md)、[06 的相位零集 (3)](../../20261211-c4-06-exterior-response/scalar/atom.md) 和 [06 的能量换轴 (1)](../../20261211-c4-06-exterior-response/light/energy.md) 的候选输入。下文只要求核外的**普通 Hilbert 范数**换轴。没有假定完整径向伸缩群或对所有内部位置都可作高阶微分。

## 结论

沿用 [原子检验](atom.md) 的记号。称 $x$ 为条件概率 $p_\omega$ 的孤立原子，若 $p_\omega(\{x\})=w>0$ 且存在 $\epsilon>0$ 使 $p_\omega((x-\epsilon,x+\epsilon)\setminus\{x\})=0$。设 $S$ 是 $(0,1)$ 中一个有界集合，满足对某 $\sigma>0$ 和一列 $\delta\downarrow0$，
$$
                    |S_\delta|\le C\delta^\sigma ,                  \tag{1}
$$
其中 $S_\delta$ 是实直线上 $\delta$ 邻域，竖线取 Lebesgue 测度。也允许这样的集合的可数并。特别适用于任何固定的可数权重集合，或下盒维数严格小于一的集合。令 $P_S$ 投到存在一个孤立原子且其权落在 $S$ 的共同谱点。则
$$
                   \boxed{P_S J_t=P_S J_w=0.}                       \tag{2}
$$
可以先把 (1) 的集合取闭包，再按 $[1/m,1-1/m]$ 分段，故可测性只须检查紧集。权一的条件概率由质心零只能为 $\delta_0$，在两张剪切标签上已由 [06 的 (2)](../../20261211-c4-06-exterior-response/scalar/atom.md#一枚位置) 及 [07 的 (1)](../../20261211-ising-c4-07-radial-comparison/global/vector.md) 排除。

论证使用速度的两个来源。孤立位置可由光滑读数在其出现的事件上**精确**表示，所以在高频调制下它的质量比有可缩窄的谱窗。另一方面，与之换轴的向量在对数频率上只有任意小的幂次变化，不可能在固定倍率区间内持续位于这样的窗中。

## 一族平滑内部向量

令 $A=M^2$，$\mathcal H_s$ 是 $(1+M^2)^{s/2}$ 的图空间，负下标取对偶。以下取 $\eta\in(0,1/2)$。有一组内部 Hilbert 空间稠密的线性族 $\mathcal V\subset\bigcap_{n\ge1}\mathcal H_n$ 和固定实数 $y_0$，使对下述可数个测试
$$
                G(f(\cdot+y_0))\,\xi\in\mathcal H_{1+\eta}
                          \qquad(\xi\in\mathcal V).                 \tag{3}
$$
测试可先选全部带有理端点内外区间的光滑截断 $\chi$，$0\le\chi\le1$，内区间为一、外区间外为零，及 $f(y)=y\chi(y)$。只需每对嵌套区间选一枚。

确实，按 [四分之一阶稿](../audit/quarter.md) 对每个测试 $f$，全空间上的 $H_f x$ 在 $(1+a)^{(1+\eta)/2}$ 域中，$x$ 可从推进 Gaussian 平均的局域光滑向量稠密族中任取。限制在 $b>0$ 的翻号偶部分，可取保持翻号的投影，对原向量族选可数稠密复张成。$x$ 本身有任意固定阶能量矩，由紧局域群磨光和 Gaussian 的全部指数矩。把 $b$ 先放在任一正紧带内，$M^2\le 2ba$ 给 $H_f x$ 的 $\mathcal H_{1+\eta}$ 估计，此处 $M$ 只在内部空间作用。在外横动量作 Fourier 变换后，$H_f$ 为 $b G(f(\cdot+y))$，见 [08 的内部表示 (1)](../../20261211-ising-c4-08-even-spectrum/ward/measure.md#从横向位置到内部空间)。Fubini 对上述可数族给几乎处处的 $b,y$ 同时成立。还可取纤维向量张成稠密，因为若在正测集上张成不稠密，可用逐纤维 Gram–Schmidt 取非零的整体正交向量。固定一个这样的 $b,y=y_0$ 即得 (3)。没有假定固定纤维上全部光滑函数同时满足 (3)。

## 光滑实乘子的质量谱窗

对有限个 $L_i=G(f_i)$，其中 $f_i$ 为 (3) 中已经位移的实测试，取 $T=\Phi(L_1,\ldots,L_m)$，$\Phi$ 是实光滑紧支函数。写
$$
  \Gamma_T=\sum_{i,j}(\partial_i\Phi)(L)(\partial_j\Phi)(L)
                    [G(f_i'f_j')-G(f_i')G(f_j')],\qquad
                 D_T=i[A,T].
$$
在 $\mathcal H_1$ 上的型满足
$$
      A_v:=v^{-2} e^{-ivT} A e^{ivT}
              =\Gamma_T+v^{-1}D_T+v^{-2}A,\qquad v\ge1.            \tag{4}
$$
这是 [06 的乘子闭性](../../20261211-c4-06-exterior-response/scalar/mass.md#乘法与闭性) 或 [内部型](../harmonic.md#内部型) 的乘法法则。$\Gamma_T$ 本身也是有限个有界光滑读数的光滑函数，允许多用 $f_i'$ 和 $f_i'f_j'$，因而 $e^{it\Gamma_T}$ 在 $\mathcal H_1$ 上的范数至多 $C(1+|t|)$。这里对新读数只需一阶图估计，不要求 (3)。

在 $\xi\in\mathcal V$ 上有
$$
           D_T\xi\in\mathcal H_{-1+\eta},\qquad
 \|D_T e^{it\Gamma_T}\xi\|_{-1+\eta}\le C_\xi(1+|t|).                \tag{5}
$$
先对 $T=L_i$ 用 (3) 和 $L_iA\xi$ 的通常范数。对一般 $T$，型上的恒等式
$$
       [A,\Phi(L)]=\sum_i \Phi_i(L)[A,L_i]
                               -\sum_{ij}\Phi_{ij}(L)\Gamma_{ij}
$$
先对多项式由二重对易子展开得到，$\Gamma_{ij}=G(f_i'f_j')-G(f_i')G(f_j')$。对指数函数在一阶图上由幂级数成立，光滑函数用 Fourier 积分和一阶图范数的线性增长得到。$\Phi_i(L)$ 在 $\mathcal H_{-1+\eta}$ 上有界，由一阶图、对偶与插值得到。最后将 $e^{it\Gamma_T}$ 移过 $D_T$ 只多出有界乘子，范数至多 $C|t|$，因其二重对易子是有界乘法。得 (5)。

记 $\xi_v(t)=e^{it A_v}\xi$。由 (4) 或 $e^{ivT}$ 的图估计及 $\exp(itA/v^2)$ 保质量，有 $\|\xi_v(t)\|_1\le C_\xi v$，对 $t$ 一致。用插值给 $\|\xi_v(t)\|_{1-\eta}\le C_\xi v^{1-\eta}$。对内积 $\langle \xi_v(t), e^{it\Gamma_T}\xi\rangle$ 求导，在型上用 (4)–(5) 得
$$
 \left|\frac d{dt}\langle e^{it A_v}\xi,e^{it\Gamma_T}\xi\rangle\right|
              \le C_\xi v^{-\eta}(1+|t|).
$$
求导可先截 $A_v$ 的谱再在其型域上取极限，因为对固定 $v$ 其型域就是 $\mathcal H_1$，且 $e^{it\Gamma_T}$ 在该域可微。因此
$$
       \|(e^{it A_v}-e^{it\Gamma_T})\xi\|
                          \le C_\xi v^{-\eta/2}(1+|t|).              \tag{6}
$$

令 $F_v$ 取值于 $[0,1]$、支在固定紧集，光滑且前三阶导数的一次范数至多 $C v^{3a}$，其中 $0<a<\eta/6$。对 (6) 用 Fourier 积分，在频率大于一处作三次分部，得
$$
       \|(F_v(A_v)-F_v(\Gamma_T))\zeta\|\longrightarrow0
                                 \qquad(\zeta\in\mathcal K).         \tag{7}
$$
由 $\mathcal V$ 到全空间用两项的范数至多一。不要求 $\zeta$ 或权重事件的指标处于一阶图域。允许在整个 $v\in[V,2V]$ 上取同一份 $F_v$，导数界相应以 $V$ 给出。

## 位于窄窗的原子

设 $S$ 为紧含在 $(0,1)$ 的闭集，满足 (1)。对固定 $\chi$ 取事件 $E$，要求在位移后的内区间中有一枚权落在 $S$ 的位置 $x$，且外区间中无其它质量。内外区间按坐标 $x+y_0$ 判断。此时
$$
       T=\frac{G((x+y_0)\chi(x+y_0))}{G(\chi(x+y_0))}-y_0
                     =x,\qquad \Gamma_T=1/w(x)-1\quad\text{在 }E.
$$
第一个式子左端可在谱盒以外及分母小于 $\min S/2$ 处作光滑延拓。第二个式子直接算，参与方差的导数读数在 $p_\omega$ 下为 $\mathbf1_{\{x\}}/w(x)$。这些事件可测，例如用内外区间总质量相同、内区间条件方差为零和质量落在 $S$ 检测。可数枚 $\chi$ 的事件覆盖全部目标谱点。

记 $S'=\{1/w-1:w\in S\}$，仍满足 (1)。在 (1) 的列上选 $V=\delta^{-1/a}$。取 $F_v$ 在 $S'$ 上为一、支在 $S'_{C\delta}$ 内，按宽度 $\delta$ 作普通卷积得到 (7) 的导数界。设 $g$ 是实离零光滑紧支测试，取 [06 的能量式](../../20261211-c4-06-exterior-response/light/energy.md) 的 $B_g,K_v(g)=L_v B_g$，令
$$
          \zeta=\mathbf1_E\,w(x) B_g(\omega,x),\qquad
                     \zeta_v=e^{ivT}\zeta .
$$
则 (7) 给
$$
               \|(1-F_v(M^2/v^2))\zeta_v\|\to0 .                    \tag{8}
$$
又 $\langle\zeta_v,K_v(g)\rangle\to\|\zeta\|^2$。这是 [06 的质量稿](../../20261211-c4-06-exterior-response/scalar/mass.md#两个位置的差) 中非对角项的 Riemann–Lebesgue 消去，取一槽限制在事件 $E$ 且位置为这枚原子即可。两式与 $\sup_v\|K_v(g)\|<\infty$ 给
$$
     \liminf_{V\to\infty}\ \inf_{v\in[V,2V]}
          \|F_v(M^2/v^2)\,u_v(g)\|\ \ge\ \|\zeta\|,
       \qquad u_v(g)=v^2G(g)Z_v,                                    \tag{9}
$$
沿所选的列取值。这里已用 [能量换轴 (1)](../../20261211-c4-06-exterior-response/light/energy.md) 及换轴酉与质量对易。若 $\zeta=0$ 结论直接成立。

## 固定质量的时间平均

对 $v\in[V,2V]$ 有 $\|u_v(g)\|\le C_g$。此外对任意 $\epsilon>0$，
$$
             \|v\partial_v u_v(g)\|\le C_{\epsilon,g} V^\epsilon .  \tag{10}
$$
对每个整数 $k\ge1$，[参考长度公式 (3)](../contact.md#零质量边界值) 求导和 $|G(g)|\le C_g\Lambda^2$ 给
$\|\partial_v^k u_v(g)\|\le C_{k,g}v^{1/2-k}$。用 $k$ 个等距点的一次向前导数公式，步长 $V^{1-1/(2k)}$，截断误差与有限差分上界在乘 $v$ 后都为 $O_{k,g}(V^{1/(2k)})$。取足够大的 $k$ 即得 (10)。

按 $M$ 的谱分解写 $w_s=u_{Ve^s}(g)$，$0\le s\le\log 2$。对每个固定质量 $m$，$\{s:m^2/(Ve^s)^2\in S'_{C\delta}\}$ 的长度至多 $C_S\delta^\sigma$，因 $S'$ 紧含于 $(0,\infty)$。对几乎每个 $m$ 的 Hilbert 空间值 $w_s(m)$，一维 Sobolev 给
$$
  \sup_s\|w_s(m)\|^2\le C\int_0^{\log2}
                       (\|w_s(m)\|^2+\|\partial_s w_s(m)\|^2)\,ds .
$$
可先在整体上取 Bochner 弱导数，再由 Fubini 逐纤维读出。积分并用 (10) 得
$$
        \int_V^{2V}\|F_v(M^2/v^2)u_v(g)\|^2\,\frac{dv}v
                   \le C_{\epsilon,g,S}\delta^\sigma V^{2\epsilon}
                   \longrightarrow0
$$
只需 $2\epsilon<a\sigma$。配合 (9) 得 $\zeta=0$。

对所有 $\chi$ 及全部实 $g$，因此 $B_g$ 在这些原子上为零。将 [原子检验 (1)](atom.md#证明) 中 $w$ 换成只保留这些原子的 $w$，同样用长度带、逆 Fourier 连续性和 Stieltjes 稠密性即得 (2)。

## 缺口

孤立原子仍可能有连续分布的随机权。原子与无原子部分混在同一位置邻域时，定量谱窗 (7) 尚无合格的光滑相位表示。上述约束未排除这些情形，也未处理质量比逃向无穷大的机制。

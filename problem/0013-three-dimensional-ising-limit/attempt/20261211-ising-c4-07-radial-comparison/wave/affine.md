# 每个横窗内仿射的剖面与法向导数

本页按[两枚局部推进荷](charge.md)及[弱推进 (1)–(7)](weak.md)使用 [t16w 双磁软输出 (1)](../../20261211-conformal-locality/light/vertex.md)、[双楔代表 (1)–(9)](../../20261211-conformal-locality/shellflux/twin.md)、[应力测试 (1)–(7)](../../20261211-conformal-locality/shellflux/packet.md)、[无端点差的反向旋转 (1)–(9)](../../20261211-conformal-locality/shellflux/turn.md)和 [08 局域推进荷 (1)–(3)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md)。所有输入仍是同题候选。下文的主要新项为横向平移的逐槽读数。$x,\xi$ 表物理向量，$y,z$ 是实际横坐标，内积右槽线性，$2du\,dv-dy^2$，$k$ 的横相位为 $e^{-iky}$，$a,b$ 是正光向动量，$K^2=2ab=M^2+k^2$。

## 结论

$\eta$ 为两枚有正间距横窗内的光滑紧支核，$\Phi_\eta=B_\eta^\circ\Omega$ 为在 $u=v=0$ 读取的中心化磁对，$b$ 标架截面为 $\zeta_\eta$。取实光滑有界 $g$，$g'$ 紧支，且在两横窗邻域内分别为常数 $c_1,c_2$。记
$$
      \eta_g=c_1\partial_y\eta+c_2\partial_z\eta,\qquad
      T_g=i[a,H_g].
$$
取原点纵向推进 Gaussian 测试 $\xi$，原紧支算子可为[弱推进稿](weak.md#主张)所用的紧局域光滑有界算子，也可为[应力稿 (3)](../../20261211-conformal-locality/shellflux/packet.md#从有界代表到应力柱)的 $T(F)$，包括楔闭包上的 Schwartz 窗。则对某个 $\gamma>0$，
$$
 \boxed{\qquad
      \langle T_g\xi,e^{-\epsilon a}\Phi_\eta\rangle
             =-i\langle\xi,\Phi_{\eta_g}\rangle+O_\xi(\epsilon^\gamma).
    \qquad}                                                         \tag{1}
$$
$T_g$ 按型读取，右边 $\Phi_{\eta_g}$ 仍去掉真空。两端的截距完全独立，不要求两窗的仿射函数相同。特别是 $g$ 在两枚横窗分别恒定时，左边趋零。在相同测试上还有
$$
 \boxed{\quad
   \langle \xi,H_g e^{-\epsilon a}\Phi_\eta\rangle
     =\langle \xi,H_g\Phi_\eta\rangle
       -\epsilon\left(\langle a\xi,H_g\Phi_\eta\rangle
                             +\langle\xi,\Phi_{\eta_g}\rangle\right)
                      +O_\xi(\epsilon^{1+\gamma}).
    \quad}                                                         \tag{2}
$$
其中 $H_g\Phi_\eta$ 只以有能量余量的测试读数，或按 $bG_g\zeta_\eta$ 的两端仿射插值读取。$g=y$ 的正式检验给 $i[a,bY]=k$、$k\Phi_\eta=-i\Phi_{(\partial_y+\partial_z)\eta}$，与 (1) 同号。

## 涂抹的横移荷

取实 Gevrey 法窗 $\lambda$ 支在 $(-1,1)$，阶数 $1<\sigma<2$，暂不要求积分一。令 $\lambda_\delta(u)=\delta^{-1}\lambda(u/\delta)$，$L=d/\delta$，$d$ 足够小，纵窗 $\chi(v/L)$ 同[推进荷稿](charge.md#结论)。令
$$
      Q=-\int \lambda_\delta(u)\chi(v/L) h(y)T_{yv},\qquad h=g'.
$$
设 $x_\delta$ 是上一稿的扩楔两代表测试，用相同的 $\xi$ 构造。则
$$
       \langle Qx_\delta,\Phi_\eta\rangle
        =-i\left(\int\lambda\right)\langle x_\delta,\Phi_{\eta_g}\rangle
                                        +O(\delta^{\gamma_1}) .      \tag{3}
$$

用守恒流 $j_\alpha=-T_{\alpha y}$。对 $\int\lambda=1$，将 $Q$ 换成[推进荷稿](charge.md#对两个点分别作推进)的
$$
      Q_*=\int h(y)\chi(v/L)
                  \big((\partial_u P)j_v+(\partial_v P)j_u\big).
$$
那里只用 $\partial^\alpha j_\alpha=0$ 和两个点的因果邻域上的微分，故同一构造适用。$Q_*-Q$ 是 $|v|\asymp L$ 的紧盖。$T_{yv}$ 项的系数为 $\delta^{-1}$ 乘固定尺度窗，$T_{yu}$ 项为 $\delta$ 乘固定尺度窗。后一项亦满足[推进荷稿 (2)](charge.md#低纵动量的真空测试)，因振幅至多 $C a\sqrt{ab}$，在该稿 (5) 的换元中用 $b=\delta B$ 即可。正、负两盖分别移过相应的有界代表，如该稿末节，故误差是 $O(\delta^{\gamma_1})$。

核对几何系数。局部时间向流 $-\int\chi_0(t)\eta_0(x,y)T_{ty}$ 在光滑时空磁窗 $f$ 上的交换子为
$$
                             -i\phi(\partial_y f).
$$
可将 [08 推进荷 (1)](../../20261211-ising-c4-08-even-spectrum/ward/charge.md#单个锐时插槽)的空间轴换成 $y$，在固定的回移坐标 $s$、固定磁面窗及固定 $\chi_0,\eta_0$ 上，两式相减取 $t_0$ 的系数。由 $j_t^{(0)}=yT_{tt}+(s+t_0)T_{ty}$ 得正的 $T_{ty}$ 插入对应 $i\phi(\partial_y f)$。共轭回原时刻再作时间涂抹即得所用负号。所取空间截断在磁槽的因果投影内为一。与上一稿同样，逐槽应用后可对两次磁插入用乘积法则，再用有限能带的类空光滑性和能量图的多项式上盖读取两个点。于是
$$
              [Q_*,B_\eta^\circ]=-i B_{\eta_g}
$$
按能量光滑槽的型成立，右侧暂未中心化。$Q_*\Omega$ 自身满足[推进荷稿 (2)](charge.md#低纵动量的真空测试)，故
$$
 \langle Q_*x_\delta,\Phi_\eta\rangle
       =-i\langle x_\delta,B_{\eta_g}\Omega\rangle
                          +\langle(B_\eta^\circ)^*x_\delta,Q_*\Omega\rangle
       =-i\langle x_\delta,\Phi_{\eta_g}\rangle+O(\delta^{\gamma_1}).
$$
末式先用 $x_\delta$ 的中心化，再用软输出估计。对一般 $\lambda$，阶跃 $P$ 在未来的常数为 $\int\lambda$，只须把普通时间阶跃乘相同常数；其余证明不变。这给 (3)。所有误差在共同固定 Gevrey 上盖下统一。

## 由局部流回到热截面

记 $\widehat\lambda(q)=\int \lambda(t)e^{itq}dt$，取
$$
                  K_\delta=-\int\lambda_\delta'(u)H_g(u)\,du.
$$
用[弱推进稿 (5)–(7)](weak.md#与法向平均的比较)中只含 $K_\delta$ 的部分，$l$ 换成 $g$，$\omega$ 换成 $\lambda$。正好得到
$$
    \langle T_g\xi,\widehat\lambda(-\delta a)\Phi_\eta\rangle
        =\langle Qx_\delta,\Phi_\eta\rangle+O(\delta^{\gamma_2}).
$$
不需 $N$ 的任何新定义域，$K_\delta$ 由对 $H_g$ 作法向分布导数得到，紧流与全流之差由低 $b$ 真空尾及两代表估计。又 $x_\delta-\xi$ 在固定阶能量图为 $O(\delta)$，故 (3) 给出法窗版 (1)。对复 $\lambda$ 由测试槽的线性延拓。

这里也可以按 [t16w 反向旋转 (4)–(6)](../../20261211-conformal-locality/shellflux/turn.md#两份法向卷积)和[双楔代表](../../20261211-conformal-locality/shellflux/twin.md)的有限轨道窗版本使用同一计算，而不先取伸缩不变概率。所需输入仅有 $\Phi_\eta\in\mathcal E_{-s},\ 2\beta-1<s<1/2$ 及 $H_g:\mathcal E_{3/2}\to\mathcal E_{1/2}$，法窗转移误差 $O(\delta^{1/2-s})$ 仍有余量。实际磁对的图指数在这里取 $s>2\beta-1$。紧流和真空盖的估计所需质量上盖与该稿相同，额外的 $T_{yu}$ 只在 $b\asymp\delta$ 的缩放中以 $\delta a\sqrt{ab}$ 读数。两槽的几何平移在单纤维分别成立。对不紧支而导数紧支的 $g$，用 [02 有界原函数](../../20261211-ising-c4-02-entropy/audit/mixed.md#有界原函数)处理。因而若接受这些单切线输入，(1)–(2) 也可逐枚使用。

按[双楔代表末节](../../20261211-conformal-locality/shellflux/twin.md#去掉代表的平移和法向平均)，对整数 $j\ge4$ 用
$$
            q(t)=-\frac{(-2i)^j}{2\pi i(t+i)(t-i)^j},
                  \qquad \int q(t)e^{-itv}dt=e^{-v}\quad(v\ge0).
$$
在 $t/\epsilon$ 上作 Gevrey 二幂分割，每段 $\delta=2^n\epsilon$ 的法窗最多费 $C2^{-nj}$ 乘同一 Gevrey 常数；主项的积分之和为一。$\delta$ 离开零的全部段，用固定图上盖，因为 $\widehat\lambda(-\delta a)$ 可支付外部的 $a$ 幂，代价有界。故误差总和为 $O(\epsilon^\gamma)$。可将第一槽中 $H_g\xi$ 与 $a e^{-\epsilon a}\Phi_\eta$ 等按 $E^{1/2}$ 和负图配对。此即 (1)。

令 $F(\epsilon)=\langle H_g\xi,e^{-\epsilon a}\Phi_\eta\rangle$。由于第一槽反线性，
$$
       F'(\epsilon)=-i\langle T_g\xi,e^{-\epsilon a}\Phi_\eta\rangle
                      -\langle H_g a\xi,e^{-\epsilon a}\Phi_\eta\rangle .
$$
第二项用 $H_g a\xi\in\mathcal E_{1/2}$ 和 $s<1/2$，可换成零参数，误差 $O(\epsilon^{1/2-s})$。代入 (1) 并积分即得 (2)。

## 应力同频读数

对 $F$ 在闭楔的 Schwartz 张量窗，取 $\xi(F)=\int q_{c_0}(t)e^{itB}T(F)\Omega dt$，沿用 [t16w 应力测试 (3)–(6)](../../20261211-conformal-locality/shellflux/packet.md#从有界代表到应力柱)的极截断及 Poincaré 消矩逼近。说明适用性。对有界原测试的上盖只需其定位半径、轴向余量倒数及固定阶共轭导数的多项式，因为有限片荷的类空余量可取固定的 $d$，两盖移过代表时只要求 $\delta$ 小于轴向余量的平方乘固定常数。软输出中代价也是这些量的多项式。其余步骤与所引稿 (4) 一致。(1) 左侧的粗上盖只需 $C(1+\epsilon^{-1})\|E^4\xi\|$，右侧用固定负能量图即可。故该稿 (5)–(6) 的任意幂精度足以先取一份小固定的 $\epsilon$ 逆幂作为近似参数，再令近似阶数足够大。上盖对全部 $F$ 成立后，由一致有界原理取固定 Schwartz 半范数。热导数及下文固定光频均可使用该上盖。

特别取 $K^2=M^2+k^2$，$d_0>0,\ x_0\in\mathbb R$，$q_{d_0}$ 为积分一的对数 Gaussian，
$$
    \xi_e=q_{d_0}(\log b-x_0)\psi,\qquad
        \psi(k)=\varphi(k)H(e^2 K^2)Z_k
$$
如 [t16w 应力稿 (1)、(7)](../../20261211-conformal-locality/shellflux/packet.md#同频测试)。$\varphi$ 是避开零的 Schwartz 频窗，允许过零时先保留 $1-H(K^2/\tau)$。$Z_k$ 为同稿的剪切组合。则
$$
 \boxed{\qquad
    \int_0^\infty q_{d_0}(\log b-x_0)
       \left\langle [K^2,G_g]\psi,\,
                            e^{-\epsilon K^2/(2b)}\zeta_\eta\right\rangle
                                      \frac{db}b
         =2\langle\psi,\zeta_{\eta_g}\rangle+O_e(\epsilon^\gamma).
      \qquad}                                                       \tag{4}
$$
这里用 $T_g=i[K^2,G_g]/2$，第一槽的 $i$ 给 $-i$。故 (1) 的 $-i$ 除以 $-i/2$ 给正二；外测度中的共同常数 $1/(4\pi)$ 在两侧约去。$[K^2,G_g]\psi$ 仍按与热波的配对读取，未要求它是普通向量。误差常数对 $e^{-1}$ 及保留的 $\tau^{-1}$ 至多按固定幂增长，理由与该应力稿 (7) 去除下截断的步骤相同。

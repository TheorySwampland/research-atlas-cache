# 不带端点差的局部推进

接[两枚推进荷 (1)–(6)](charge.md)，使用同一批候选输入。另用 [02 法窗与双代表 (4)–(13)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)、[有界原函数](../../20261211-ising-c4-02-entropy/audit/mixed.md#有界原函数)及本端[反向旋转 (3)–(6)](../commutator/rotation.md)。以下在相同的伸缩不变概率上作检验。$E=1+a+b$，内积右槽线性。$\Phi=B_\eta^\circ\Omega$ 为横轴上共同纵坐标的中心化双磁波，$\eta$ 光滑紧支在相隔的两枚横窗中。

## 主张

取实 $g\in C_c^\infty(\mathbb R)$，$h=g'$ 在两枚横窗的闭包附近各为常数，常数允许不同。取 $l$ 为
$$
                  l'(y)=y g'(y)-g(y)
$$
的有界原函数，若 $\int g=0$ 则可取紧支。写
$$
  \mathcal D_g=i[N,H_g]-i[a,H_l],\qquad
         m(t)=\int\omega(u)e^{iut}\,du ,
$$
其中 $\omega=2\lambda+u\lambda'$ 是[推进荷稿](charge.md#结论)的法窗。若 $x$ 是右楔原点推进 Gaussian 测试（允许核乘固定指数），原算子紧局域、Poincaré 光滑、有界、翻号偶且中心化，则对某个 $\nu_2>0$，
$$
  \boxed{\qquad
       |\langle\mathcal D_g x, m(-\delta a)\Phi\rangle|
                                  \le C\delta^{\nu_2},\qquad
                         0<\delta\le1 .
    \qquad}                                                        \tag{1}
$$
这里 $\mathcal D_g x$ 以弱导数定义，$N,a$ 留在第二槽，详见下节。对左楔的相同测试亦成立。特别，不要求在第一槽或第二槽另乘任何端点差。

设 $x_*=C_*\Omega$ 直接来自相同的紧局域光滑算子，还未作 Gaussian 卷积。令 $p$ 为固定宽度的归一实推进 Gaussian。则 (1) 也给
$$
       |\langle\mathcal D_g x_*,\,m_p(-\delta a)\Phi\rangle|
                          \le C\delta^{\nu_2},\qquad
              m_p(t)=\int_{\mathbb R}p(s)m(e^s t)\,ds .               \tag{2}
$$
$m_p(0)=1$，$m_p$ 迅降光滑。所有常数可按原紧算子的固定阶 Poincaré 共轭导数及支撑半径的多项式控制，允许另依赖楔余量。以下推导只需固定的楔内紧定位。

## 负阶配对

记 $K^2=2ab=M^2+k^2$，$2\beta-1<s<1/2$。$b>0$ 上 $\Phi$ 的截面为 $\zeta=\zeta_\eta$。采用本端[无零质量](../massless/README.md)的候选输入。按[端点配对 (4)](endpoint.md#换轴与热截断)及[静止自旋 (2)](../commutator/spin.md#半阶估计)，在紧谱带的分布意义下
$$
      N\Phi=a\,[Y\zeta+(2J/K^2)\zeta]
                         =a\,\mathscr R(k)Y\zeta .                  \tag{3}
$$
$B\Phi=0$ 用到了共纵坐标波不依赖 $b$。$Y\zeta$ 与 $\zeta$ 具有同样的负 $s$ 阶上盖。对 $F$ 取 $\Phi$ 或截面 $\mathscr R(k)Y\zeta$，有
$$
       \|(1+b)^{-m_0}(1+\delta a)^{-m_0}F\|
                                  \le C\delta^{-s/2}                \tag{4}
$$
其中 $m_0$ 充分大。确实先对 $db/b$ 积分，所得平方权至多为
$$
           C(1+\sqrt\delta K)^{-m_0}
                         (1+\log_-(\sqrt\delta K)).
$$
高端按 $K\asymp T\ge1$ 的二幂段，截面范数至多 $C T^{s'}$，可取 $2\beta-1<s'<s$。$Y\zeta$ 可用负 $s'$ 阶界同样估计。低端对数用 $|\log |k||$ 及[相反份额稿 (3)](opposite.md#物理位移的导数)所用的紧 $k$ 上盖即可。由此证明 (4)。这里不需把全物理能量的负阶指数取为 $s/2$，使用的是对 $b$ 另加权的估计。

定义 $\langle i[N,H_g]x,m(-\delta a)\Phi\rangle$ 时，第一项把 $N$ 移到第二槽，使用 $[N,a]=0$ 及 (3)，其余由 $H_g$ 的 $b$ 图上盖、$Nx$ 的各阶能量图及 (4) 配对。$a,H_l$ 项同理。所有这些操作也可先在 $b$ 光滑紧带、$M,k$ 紧带、有限自旋上对分布求导。式 (3) 右边具有 (4) 所需的上盖；不需要对锐谱截断求导。真空分量始终不参加。

## 与法向平均的比较

令 $H_f(u)=e^{iua}H_f e^{-iua}$ 以及
$$
     F_\delta=\int\omega_\delta(u)H_g(u)\,du,\qquad
     K_\delta=-\int\omega_\delta'(u)H_l(u)\,du .
$$
为使用双代表，令 $x_\delta$ 为与 $x$ 相同原紧输入的扩楔推进 Gaussian，楔顶点 $(4\delta,-4\delta)$。按[反向旋转 (3)](../commutator/rotation.md#两种截断)取同宽度的两个窗，对任何固定 $m$ 有
$$
       \|E^m(x_\delta-x)\|+\|E^m N(x_\delta-x)\|\le C_m\delta .
$$
要证
$$
 \big\langle (i[N,F_\delta]-K_\delta)x_\delta,\Phi\big\rangle
        =\langle\mathcal D_g x,m(-\delta a)\Phi\rangle
                                    +O(\delta^{(1-s)/2}).           \tag{5}
$$
左端的 $N$ 先按 (3) 弱读。因为 $[N,a]=0$，左端等于 $\mathcal D_g$ 的法向平均作用在 $x_\delta$ 后的配对。$K_\delta$ 项可按分布对 $u$ 分部；$H_l$ 在 $b$ 图有界，$\omega_\delta$ 紧支光滑，等式由能量光滑槽的直接微分得到。将 $N$ 或 $a$ 留在第一槽的内部输入上时，比较
$$
             e^{-iua}x_\delta-x,\qquad
             e^{-iua}Nx_\delta-Nx,\qquad
             e^{-iua}a x_\delta-a x .
$$
按 $u=\delta t$ 换元，每个差及其任意固定次 $t$ 导数在 $|t|\le1$ 内的任意固定能量图皆为 $O(\delta)$。当外部 $N$ 或 $a$ 留于第二槽时只需第一枚差。

若 $z_\delta(t)$ 是这些差之一，对 $f=g,l$ 置
$$
         w=\int\omega(t)e^{i\delta t a} H_f z_\delta(t)\,dt .
$$
由 [02 图上盖 (2)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#输入的形式)，$H_f$ 将充分高阶能量图连续送入 $\sqrt{1+a}$ 图，且与 $b$ 强对易。因此对任意固定 $m$，
$$
        \|(1+a)^{1/2}(1+b)^m(1+\delta a)^m w\|\le C_m\delta .
$$
$\delta a$ 的幂只须在 $t$ 上分部。用 (4) 可直接支付与 $\Phi$ 配对；若与 $N\Phi$ 或 $a\Phi$ 配对，另付
$\sup_{a\ge0} a(1+a)^{-1/2}(1+\delta a)^{-1}\le C\delta^{-1/2}$。这给 (5)。不含差的原向量按同一论证对每个固定 $\delta$ 也允许所有需要的分部和配对。

## 纵向远端

用 [02 双代表 (12)–(13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#局部流的交换)，取法窗 $\omega_\delta$，纵向阶跃宽度 $\delta$，大窗 $L=d/\delta$ 如[推进荷稿](charge.md)。紧支的两个真流为
$$
    F_\delta^{\rm loc}=\int \omega_\delta(u)\chi(v/L)g(y)T_{vv},
      \qquad
    K_\delta^{\rm loc}=-\int \omega_\delta(u)\chi(v/L)l'(y)T_{yv}.
$$
若 $l$ 非紧支，按 [02 有界原函数](../../20261211-ising-c4-02-entropy/audit/mixed.md#有界原函数)先取其固定法窗下的大横截断极限。法窗仍满足所需的同一 Gevrey 条件，Tomita 恢复只用实性及固定阶数的 Gevrey 上盖。记 $A_\delta,D'_\delta$ 为扩楔的两份有界代表，均中心化。则 $F_\delta-F_\delta^{\rm loc}$ 或 $K_\delta-K_\delta^{\rm loc}$ 作用在 $x_\delta$ 上的结果，分别为
$$
               D'_\delta\, r_+ + A_\delta\, r_- +O_N(\delta^N),
                                                                    \tag{6}
$$
$r_\pm$ 是对应的全半片与截断半片之真空波差。对 $F$ 也在 $Nx_\delta$ 上使用，此时按照[反向旋转稿 (3) 后](../commutator/rotation.md#两种截断)将 $Nx_\delta$ 展开成允许的原局域共轭微分及 Gaussian 核乘固定指数。各项都可取中心化，因为是作用于中心化向量的群微分。

核对误差阶数。(6) 在普通空间是所引 (12)–(13a)，其中截去 Gaussian 尾的 $x_0$ 可换回 $x_\delta$，法向平均的普通上盖至多费 $C\delta^{-1}\|b\,\cdot\,\|$。式 (6) 各项在任何固定阶 $E$ 图中均有固定逆幂上盖。左侧的法向平均对 $a$ 的幂在法窗中分部即可，$b$ 直接对易，局部流按能量界。右侧的代表及任意固定阶平移交换子一致有界，真空尾的能量图由下述缩放给出。因此插值使 (6) 的误差在任意固定能量图中仍为任意幂小。按 (3)–(4)，即使再与 $N\Phi$ 配对仍可用此结论。

两种 $r_\pm$ 都满足[推进荷稿 (2)](charge.md#低纵动量的真空测试)，$F$ 的尾还有 $N r_\pm$ 满足该式。给出后者的核验。在 $b>0$，$F$ 的尾真空波是
$$
                 b\,f(L b)\widehat\omega(\delta a)\widehat g(k)c ,
$$
其中 $c$ 是 $T_{vv}/b^2$ 真空标号，$f$ 在闭正半轴光滑迅降。此处 $f$ 来自纵窗阶跃远端的导数，除以 $b$ 后再乘 $b^2$，纵窗常数的零频分布不贡献。$N=i(k\partial_b+a\partial_k)+J/b$，$N$ 的轨道部分不微分 $\widehat\omega(\delta a)$。所余各项分别有 $C|k|,C ab,C M$ 乘相同尺度的迅降上盖，因 $c$ 仅有自旋 $0,\pm2$。这给 (2)，如[推进荷稿 (5)](charge.md#低纵动量的真空测试)。这些微分先在开正质量轨道作，轨道方向完整，弱导数平方可积即为生成元域；也可按实群作用作差商的积分。$K$ 的尾直接是所引 [02 (6)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#真空向量的远尾)中 $M+|k|$ 的上盖。

对 (6) 与 $N\Phi$ 的配对可把 $N$ 移回代表及真空波。代表的一阶 $N$ 共轭导数仍为同类光滑积分，费用在真实推进参数上只有固定指数增长，中心化仍成立。将代表截在 $|s|\le\tfrac12\log(1/\delta)$ 后，每片与两个磁点严格类空，截断尾对所需各能量图都是任意幂小。于是[推进荷稿 (4)](charge.md#低纵动量的真空测试)处理每一项，得到
$$
   \langle (i[N,F_\delta]-K_\delta)x_\delta,\Phi\rangle
       =\langle(i[N,F_\delta^{\rm loc}]-K_\delta^{\rm loc})
                            x_\delta,\Phi\rangle+O(\delta^{\nu_1}).    \tag{7}
$$
将 $N$ 用于完整 (6) 只按与 $\Phi$ 的弱式操作，不要求 $N$ 作用于 (6) 的误差向量有普通范数上盖。对主项将 $N$ 移回去可用群差商核对，因为 (3) 是固定负能量阶的分布导数，局域代表及 $r_\pm,Nr_\pm$ 在固定正能量阶均可用群微分。

## 紧流给零与转移 Gaussian

按[反向旋转 (5)](../commutator/rotation.md#反向零旋转)，(7) 右端的流分成
$$
       -\int\omega_\delta(u)\chi(v/L)v g'(y)T_{vv}
           +\int\omega_\delta(u)L^{-1}\chi'(v/L)y g(y)T_{uv}.
$$
第一项由[推进荷稿 (1)](charge.md#结论)，第二项由同稿 (5) 类远端移序，均为 $O(\delta^{\nu_1})$。和 (5) 合并即得 (1)。左楔从 [02 双代表 (12)–(13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#局部流的交换)交换两份半片即可。

最后 $\mathcal D_g$ 与原点推进强协变为权零的弱式，因为 $a,N$ 取权负一，$H_g,H_l$ 取权正一。$\Phi$ 受推进固定，而 $e^{-isB}a e^{isB}=e^s a$。将 $x=\int p(s)e^{isB}x_*ds$ 代入 (1)，以 (3)–(4) 的图上盖和 Gaussian 的任意固定指数矩换序，便得 (2)。

**范围。** 这里的上盖是给定法窗和给定测试的实际极限。尚未对所有紧剖面放开 $g'$ 的局部常数条件，亦未因原局域测试的稠密性而直接对某个精确内部质量波作 (1) 的代入。

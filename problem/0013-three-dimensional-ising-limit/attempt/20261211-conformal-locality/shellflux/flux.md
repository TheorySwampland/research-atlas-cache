# 两个共面零向磁点对半光线通量的检验

采用[光向阻尼 (1)](damping.md)、[二次横权 (1)–(2)](zero.md)、[两纵坐标 (1)](shift.md)以及 08 的[有界光面通量 (1)](../../20261211-ising-c4-08-even-spectrum/ward/flux.md)和 02 的[逐切线有界剖面](../../20261211-ising-c4-02-entropy/balance/ward.md)。真空向量的局域与能量输入均按上游候选使用，下述为这些前提下的条件推导。与[等时面稿 (1)](../light/plane.md)不同，这里在相反的两楔内将外端磁点移向同一张零平面。

## 陈述

沿用横区间 $I<J$、实 $\eta\in C_c^\infty(I\times J)$、实 $w\in C_c^\infty(0,1)$。在 $2\,du\,dv-dy^2$ 下令 $H_F$ 为剖面 $F$ 的光面位移生成元，移动坐标为 $v$，$H_F^{(\tau)}$ 表把切口从 $u=0$ 移到 $u=\tau$ 后的同一生成元。置
$$
         A_y=\phi(0,v_y,y),\qquad C_z=\phi(1,v_z,z),
                    \qquad v_y>0>v_z .
$$
$y,z$ 分别在 $I,J$。对实 $F\in C_c^\infty(\mathbb R)$，令
$$
         \mathcal T_{v_y,v_z}(F)=
             \iiint w''(\tau)\eta(y,z)\,
                   \langle C_z\Omega,H_F^{(\tau)}A_y\Omega\rangle
                                              \,d\tau\,dy\,dz .
$$
该式先将磁点在时空小邻域内作实光滑近似单位，保持在相应楔中，待对 $\tau$ 作测试后取极限。下文同时证明这一极限存在。内积对第二槽线性。则
$$
 \boxed{\quad
       \lim_{v_y\downarrow0,\ v_z\uparrow0}
                    \mathcal T_{v_y,v_z}(F)=\frac i4 L(F)
       \quad}                                                       \tag{1}
$$
其中 $L(F)$ 为[二次横权 (1)](zero.md)的量。特别地 $F_R(Y)=Y^2\chi(Y/R)$，$\chi$ 为实光滑紧支截断，在零附近恒为一，则
$$
 \boxed{\quad
    \lim_{R\to\infty}\lim_{v_y\downarrow0,\ v_z\uparrow0}
                    \mathcal T_{v_y,v_z}(F_R)
       =2i\left\langle\Lambda_a(r,\ell),\
                   w(\ell/r)\int\eta(y,y+r)\,dy\right\rangle .
       \quad}                                                       \tag{2}
$$
这没有直接断言先用已去截断的 $H_{Y^2}$ 时也能任意交换次序。

## 先用实时间磁窗

在每个固定正余量的几何中，08 的通量式从有界 Hermitian 算子延到两个真实磁窗。这一步可直接用[等时面稿 (2) 后的说明](../light/plane.md#从通量到真面)。具体地，先在各自严格含于相反楔的磁窗上作紧支小群卷积及有界谱截断。对真空向量作时间卷积时，固定能量图范数收敛只需原来的 Hilbert 收敛和时间窗的共同各阶导数；对两个算子的乘积把时间微分移到共同时间的卷积变量。两边任意小支撑平移后仍类空，故有界截断乘积在真空上的二次误差由两个因子分别在真空上的四次误差及原四次范数控制。可用锐时面乘法的截断作上述操作，Wick 上盖给统一的四次收敛。恢复各自的时空磁窗并去共同小群卷积，用到的是[能量 (2)–(5)](../../20261211-ising-kac-fold/modular/energy.md)及 $|H_F|\le \|F\|_\infty b$。若上游通量先在有限对数轨道窗给出，则对可数稠密窗及有理余量先在几乎每枚纤维使用，借单位换元回到指定切线。这是 02 稿的逐纤维搬运，不是将任意单条质量测度换成 $dM$。

08 通量式的真空项取
$$
    \mathcal I(V,U)=\langle V,U\rangle-\langle U,V\rangle ,
    \qquad U=C_z A_y\Omega .
$$
$V$ 表 $u=\tau$ 上 $T_{vv}$ 真空波乘 $F$ 再沿 $v$ 用从零至一的阶跃积分。上述等式先对两枚实磁窗成立，$\eta$ 的一般联合权用光滑张量逼近即可。分割 $F$ 成[光向阻尼稿](damping.md)的两种情形。每片先固定充分小的 $\delta>0$。$v_y,-v_z<\delta$ 时，可按该稿末节将阶跃的导数改为 $\delta^{-1}\kappa_0(v/\delta)$，因为改变部分与两磁测试都严格类空。若初始过渡区随两磁点变动，每次逼近都先固定该对点到两楔边界的正余量。乘 $w''(\tau)$ 并积分后，新阶跃与 $\tau$ 无关，得到一份固定的波
$$
     V_{\delta,F}(a,k)
       = -i\,a^2 b\,\overline{\widehat w(a)}
             \widehat F(k)h(\delta b)\mathscr R(k)c .               \tag{3}
$$
此处已经按[纵坐标稿](shift.md#换回正向适配标架)换成 $a$ 标架。因相位为 $a u+b v-kY$，阶跃变换在 $b>0$ 为 $i h(\delta b)/b$，$T_{vv}$ 另有因子 $b^2$，而 $\int w''(\tau)e^{ia\tau}d\tau=-a^2\overline{\widehat w(a)}$。零谱不产生额外项。

## 去掉磁窗及保持过渡带位置

固定 $\delta,F,w$ 后，(3) 属于普通时间能量 $A=(a+b)/\sqrt2$ 的所有正次幂域。高能由 $h(\delta b)$ 和 $\widehat w(a)$ 的快速衰减给出。低能例如用 $a^2 b$ 支付谱权的 $1/a$，且在 $a+b\le1$ 时 $k,M$ 都有界。高能亦可在 $a+b\le R$ 上先按此法取得多项式，再作二幂和。

由[纵坐标稿的紧能带光滑性](shift.md#真实两磁点的变换)，$P_L C_z A_y\Omega$ 在固定的类空紧集上光滑，$P_L=\mathbf1_{A\le L}$。该证明还给出每个固定阶导数的上盖为 $L$ 的多项式。事实上向量分布的温和阶及半范数可取与 $L$ 无关，因左乘 $P_L$ 是压缩。对乘空间紧支测试后的 Fourier 变换，在频率模长 $\ge C(1+L)$ 时，两次序的谱支撑可用固定正角度分开，故至少一次序有与 $L$ 无关的任意幂快降。余下频率球用固定温和阶积分即可。由此 (3) 对两点核的配对在该紧集上光滑。二幂能带求和中，(3) 的任意次快降足以支付这些多项式。

可先在每一对 $v_y>0>v_z$ 上去掉两磁点的近似单位，再令 $v_y\downarrow0,v_z\uparrow0$。因两横窗始终有正距，所有测试点都在同一类空紧集内；条件余量变小的是原来的楔内包含，而 (3) 侧的极限只用两磁点之间的严格类空。故对固定 $F$ 的该片，极限就是 (3) 与[纵坐标式 (1)](shift.md)在 $\tau=0$ 时的 $e^{iaG_g}\zeta_\eta$ 的交换配对。这里两实点相距正的 $|y-z|$，真空常数项被应力真空波消去。用图域配对此截面时，先在 $a$ 正紧段和 $K_*$ 有界段上取等，再穷尽。按[光向阻尼稿](damping.md#有限个相位项的消去)及 $|h|\le1$，积分在 $\mathcal H_*^{s},\mathcal H_*^{-s}$ 对偶中可绝对控制，加入频率截断时可先取 $a,k,M$ 的谱乘子，均与 $K_*$ 对易。

## 系数

对第一项 $\langle V_{\delta,F},e^{iaG_g}\zeta_\eta\rangle$，按 (3) 的反线性和 $da/(4\pi a)$，有
$$
     \frac{i}{8\pi}\int_0^\infty \widehat w(a)
           \left\langle\widehat F(k)h(\delta D/(2a))
                      D\mathscr R(k)c,\ e^{iaG_g}\zeta_\eta
           \right\rangle\,da .
$$
减去复共轭即得 $\frac i4 L_\delta^*(F)$，$L_\delta^*$ 用[阻尼式 (1)](damping.md)。极限左侧未用 $\delta$，故也可在右侧令 $\delta\downarrow0$。对两种分片相加得到 (1)。再按[二次横权 (2)](zero.md)得到 (2)。

这里没有从 $H_F\ge0$ 推出 (1) 的任何定号。左侧是相反楔的两个不同向量，实部和虚部也须按通量式的约定区分。

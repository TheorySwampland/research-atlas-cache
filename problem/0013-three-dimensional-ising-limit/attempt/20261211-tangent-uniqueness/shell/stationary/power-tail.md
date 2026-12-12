# 两楔共用波在大推进下的真面二阶矩幂尾

采用[有限零段幂界 (1)–(6)](beam.md)、05 [扩张面窗 (1)–(5)][wave]、[二阶矩尾 (1)–(8)][tail]、[双楔磁波 (1)–(4)][packet]、[势 (1)–(8)][pot]，02 [统一截断 (2)–(6)][quadratic]、08 [局域偶投影 (5)][screen]及各自所列的候选前提。本页量词允许跨实际切线。重点是 05 原有的定性极限在哪些测试上可获幂率，不把整个能量图的单位球列入。

## 测试和结论

在 $X$ 的真面用水平坐标 $z=(x,y)$，$x$ 为纵向，$U_\epsilon$ 为使 $u,v$ 乘 $\epsilon,\epsilon^{-1}$ 的实推进，取
$$
     \psi_\epsilon=U_\epsilon^*\psi,\qquad
       d\nu_{\epsilon,\psi}(z)
                  =\sqrt2\epsilon\,E_\pi|D_z\psi_\epsilon|^2 M(dz)
                                       \quad (0<\epsilon\le1).
$$
允许下列两类测试及各自的有限线性组合。

* 两份 Schwartz 窗 $F_-,F_+$ 分别支在闭左、右楔，且
$\varphi(F_-)\Omega=\varphi(F_+)\Omega=\psi$。例如 05 [双楔磁波 (4)][packet]及其固定光动量多项式。
* 10 [共同双楔测试 (2)][moving]，即楔内紧局域有界元作小 Poincaré 群卷积，再作实推进 Gaussian 平均，左楔表示按 Tomita 半圈。

存在一枚共同的 $c>0$，使 $N\ge1$ 时
$$
  \boxed{\qquad
       \int_{|z|>N}|z|^2\,d\nu_{\epsilon,\psi}
                \le C_\psi N^{-c},\qquad
       \int x^2\,d\nu_{\epsilon,\psi}\le C_\psi\epsilon^c .
        \qquad}                                                     \tag{1}
$$
第一类测试的 $C_\psi$ 至多是两份 Schwartz 测试各一个固定有限阶半范数之和的平方乘统一常数。第二类可取紧局域输入的算子范数和有限阶群导数上盖的平方，乘几何参数的固定幂及两侧推进核的固定指数绝对矩之和的平方，几何参数取 $1+|u|+|v|+|y|+1/|u|+1/|v|$ 在原支撑的上盖。若把群导数移到卷积核，相应使用核导数的一次范数。这里 $\psi$ 要求两套表示的真空波相同，约束常数无需所有阶的同一上盖。

## 硬切中的两种小量

先取紧含在相反楔的两槽 $\phi=C\Omega,\ \psi=J\Omega$，$C,J$ 为 Hermitian 的群光滑有界局域元或实紧支光滑磁测试。这一节不要求共用。可按翻号分量分开，奇偶不同的应力配对为零。取同奇偶时 $Z=CJ\Omega-\omega(CJ)\Omega$ 为真空扣除后的偶向量。局域元的所有费用在下文只使用固定有限份，暂写作 $C_K$，其中 $K$ 上盖两支撑的上述几何参数，费用对 $K$ 至多多项式，有界元用各自固定有限阶群导数，磁场用固定有限阶 Schwartz 半范数，取每槽一次。

在应力真空子空间写 $P_T$ 为投影，$A$ 为普通物理能量，$k$ 为横动量。对 $0<l\le1$，
$$
          \|\mathbf1_{|k|\le l} (1+A)P_T Z\|\le C_K\sqrt l .        \tag{2}
$$
确实按 02 [统一截断 (3)–(4)][quadratic]，在物理能量 $A\asymp J_*$ 的二幂带上，取 $J_*\le1$ 时 $\epsilon_N(J_*)=J_*^{p'}$，$p'>1$，取 $J_*>1$ 时 $\epsilon_N(J_*)=J_*^{-N}$。固定横动量的二次截面在 $dp_1\,d\rho_T$ 下的范数至多 $C_K\epsilon_N(J_*)$。普通谱测度多 $1/A$，故对 (2) 的贡献至多
$$
                C_K(1+J_*)J_*^{-1/2}\sqrt l\,\epsilon_N(J_*).
$$
取 $N=6$ 后求和。原稿对紧支磁多项式，此处有界光滑局域元也可用同一证明。确实 (3) 只要求偶实局域真空向量及其共同横向推进导数落在固定稍大菱形的闭实空间，低能幂用 08 [局域偶投影 (5)][screen]，上盖含菱形大小的 $p'$ 次幂，高端用有限能量幂图。对于磁场，闭实空间归属同 02 原稿按谱截断。若 $C,J$ 是有界局域元，它们本身及共同群微分的实差商已满足该条件。能量导数及小横向推进的固定阶导数对支撑几何的代价至多多项式。

取光滑乘积窗 $f_R(x,y)=\chi(x/R)g(y/R)$，$\chi$ 在零附近为常数。用 $h_R(y)=f_R(0,y)$。当 $g$ 在零附近为零时有
$$
        |\langle\phi,H_{h_R}\psi\rangle|
          +|\langle\phi,H_{h_R}^{\rm opp}\psi\rangle|
                            \le C_K R^{-2-\alpha_0}
                                        \quad(R\ge1),               \tag{3}
$$
其中 $0<\alpha_0<\min(1/2,p'-1)$。这由 02 [统一截断 (2) 及末节][quadratic]在 $k=0$ 的二阶 Taylor 式，$\widehat h_R$ 的零至二次矩均为零。该稿的 $C^{2,\alpha_0}$ 证明对这里的有界群光滑元亦成立，理由与 (2) 相同。用 05 [硬切][wave]的 $i t_{vv}/b$ 读数时可在 02 的 (5) 中取阶跃因子 $h(b)$ 为常数，(6) 的上盖不变，大能量幂全由 $Z$ 支付。相反轴同理。

置 $\theta=\epsilon R$，$\mathcal R_{\epsilon,R}$ 为 05 [扩张面窗 (1)][wave]的两主项以外的硬切余波配对。对所有 $\theta\le K_1$、$K_1\ge1$，有某个固定 $m_0$ 使
$$
        |\mathcal R_{\epsilon,R}|
               \le C_K K_1^{m_0}\frac{\epsilon}R R^{-1/4}.         \tag{4}
$$
确实该稿 (2) 后在 $(1+A)^{-1}$ 图中的上盖为 $C K_1^{m_0}\epsilon/R$，其在 $R|k|>\sqrt R$ 时可再付 $R^{-1}$，见该式中任意快降的 $Rk$ 权。其余用 (2)，得 (4)。若 $\chi(0)=\chi'(0)=0$，$\chi$ 可在原点附近不恒为零，此时两项主波均为零，仍有不取 $R^{-1/4}$ 的上盖。确实原稿 (2) 用到的 $w F_\epsilon(w)$ 此时二次分部后为 $O((1+R|w|/\epsilon)^{-2})$，乘 $|w|+\epsilon |k|$ 仍有该稿所用的 $(1+R|w|/\epsilon)^{-1}$ 衰减。端点二次零用在 $F_\epsilon$ 的第三次分部。此处 $w$ 只是硬切所用的纵向频率。

## 逐环处理

取 05 [二阶矩尾 (2) 前][tail]的非负二幂环
$$
       f_R(x,y)=\chi(x/(2R))\chi(y/(2R))
                         -\chi(x/R)\chi(y/R),\qquad R\ge1 ,
$$
$\chi$ 在 $[-1,1]$ 为一、在 $[-2,2]$ 外为零。用该稿 (3) 的 $L_R$ 记两槽的真面型，$\sqrt2\epsilon T_R$ 为硬切应力，$\sqrt2\epsilon V_R$ 为乘法势。目标是对**共用波** $\phi=\psi$ 给
$$
                   R^2 L_R\le C_\psi R^{-c} .                       \tag{5}
$$
取小的 $\sigma>0$，稍后固定。先说两端，不使用[有限零段幂界](beam.md)。

* $\theta<R^{-\sigma}$ 时，按 05 [二阶矩尾 (6)][tail]及 (3)、(4)，$R^2 |L_R|\le C_K[R^{-\alpha_0}+\theta(1+|\log\theta|)]$。若 $R$ 未超过原支撑的横向几何门槛，直接用真面总量，$R^2$ 乘额外所需 $R$ 幂均可归入 $K$ 的多项式。
* $\theta>R^\sigma$ 时，按 05 [二阶矩尾 (8)][tail]，$R^2|L_R|\le C_K\theta^{1-p}$，用到了同一槽次序的真空相消。若 $\theta$ 还不足原几何门槛，则 $R^\sigma\le C K$，可多付某个固定的 $K$ 幂，取总量也足够。$\sigma$ 固定后这仍只需有限阶半范数。

在中间段 $R^{-\sigma}\le\theta\le R^\sigma$，硬切的 $R^2\sqrt2\epsilon T_R$ 由 (3)、(4) 至多
$$
                      C_K(R^{-\alpha_0}+\theta R^{\sigma m_0-1/4}).
$$
这里 $h_R(y)=f_R(0,y)$ 支在横向环上，(3) 用于差窗本身。硬切的公式和余波估计只要求两端在相反楔，可取 $K_1=R^\sigma$。

令 $\delta,\nu$ 如[有限零段 (6)](beam.md)，取 $0<\lambda<\min(\delta,\nu)/4$，$\tau=R^{-\lambda}$。在 05 [势积分 (3)][tail]按高度 $r$ 分段。下述费用均已乘 $R^2\sqrt2\epsilon$。

* $r>R/\tau$ 时，用应力壳上确界 $C r^{-3}$ 及 $\|\nabla^2 f_R\|_1\le C$，得 $C_K\theta\tau$。
* $r<\tau R$ 时，用 05 [二阶矩尾 (5)][tail]。在环内与相应端的因果距离可取 $d\ge c_K R\min(1,\theta)$，其中 $c_K^{-1}$ 至多是固定多项式。确实在正半面选择左端，距离分子的下盖为 $cR^2$，分母上盖为 $C(R+K/\epsilon)$，负半面选择右端。先取 $R$ 超过两端横支撑的固定倍。于是该式中乘法误差至多
$$
       C_K\epsilon\int_0^{\tau R} R^2 r^{-2}(r/d)^p dr
          \le C_K\theta\tau^{p-1}\max(1,\theta^{-p}).
$$
    其余两份半面线性真空配对按 05 [扩张面窗 (5) 后][wave]至多 $C_K\theta(1+R^\sigma)\tau^{1/4}$，这里仍可在原估计中把 $\epsilon R$ 的上限取 $R^\sigma$。若 $R$ 未超过上述横支撑门槛，直接用 05 [势 (7)–(8)][pot]的低端积分上盖，连同真面能量上盖 $C_K/\epsilon$ 只付 $C_K$ 乘 $R,\epsilon^{-1}$ 的固定多项式。在中间段 $\epsilon^{-1}\le R^{1+\sigma}$，故可同样吸收入 $K$ 幂。
* 仅在 $\tau R\le r\le R/\tau$，先把所有紧支分片各自在自己的槽内相加，恢复 $\psi$ 的完整两套表示。设 $r'=r/R,\ z'=z/R$。按 $Y=X_{[R]}$ 换单位，原预测 $U_{ij}(z,r)$ 乘 $R^3$ 后就是新切线的同一应力分量预测，见 05 [有限零段 (1)][line]。它的壳代表居中，支撑在距面至少 $c r'$ 的小壳内，大小至多 $C(r')^{-3}$。$|z'|\le 4\sqrt2$ 且 $\lambda<\delta$，可用[有限零段 (6)](beam.md)。于是实际配对费用至多
$$
               C_\psi \theta R^{-\nu}
                     \int_{\tau}^{1/\tau}(r')^{-2}dr'
                         \le C_\psi\theta R^{-\nu+\lambda}.
$$
    这里只在该高度段上合槽，固定 $R,\epsilon$ 时乘法上确界可积，故能用普通二次逼近。没有对互异紧支两槽直接套用共用波的估计。

先固定 $\lambda$ 再取充分小 $\sigma<1/48$，使每个中间段上盖都是 $R$ 的严格负幂。例如要求
$$
      (1+m_0)\sigma<1/8,\quad
      (1+p)\sigma<\lambda(p-1)/2,\quad
      2\sigma<\lambda/8,\quad
      \sigma<\nu/4 .
$$
这里 $K$ 与 $K_1$ 分开，$m_0$ 由硬切的固定次数决定，不随 $\sigma$ 改变。

在第一类测试上，按 05 [双楔磁波 (2) 后][packet]的分解将左右两槽分别切成紧含于开楔的片。几何固定幂可由 Schwartz 大端和两楔边界的任意阶消失支付，固定该幂后只需有限次导数。第二类按推进参数积分，$K$ 和所用有限阶群导上盖至多按参数的固定指数增长，故由相应的加权一次矩支付。在 (6) 的调用处，[有限零段 (5)](beam.md)的核对也只需一个预先固定的尾幂；可先把两份输入的这些上盖同时归一为一，再按平方齐次性恢复。因此在两端和中间段的首两笔可用所列 $C_K$ 绝对相加，其余一笔已用共用波。这证明 (5)，对二幂 $R$ 求和即得 (1) 首项。

## 纵向

最后取 $R=\epsilon^{-1/8}$，使用非负面窗
$$
                    (x/R)^2\chi(x/R)\chi(y/R).
$$
以 $R^2$ 乘真面型。在硬切中使用 (4) 后的二次零点版本，两主波为零，$\theta\le1$，故费用至多 $C_\psi\epsilon R$。对于势，用 05 [乘法势 (1)][pot]在原单位取高度阈值 $\sqrt\epsilon$，两份 $\nabla^2$ 的一次、二次范数分别为 $O(1), O(R^{-1})$，而 $\mathcal E(\psi_\epsilon)\le C_\psi/\epsilon$。乘 $R^2\sqrt2\epsilon$ 后上盖为 $C_\psi R^2\sqrt\epsilon$。两式合起来控制 $|z|\le R$ 内的纵向二阶矩，外部用已证首项。缩小共同 $c$ 即得 (1) 次项。

**界限。** 本页的主要新输入是过渡段正高度预测的幂率。若缺 08 的严格偶幂，02 的二阶 Taylor 余量须另行处理。结果不覆盖任意只有单边楔支撑的试腿，也没有给无穷远磁源自身的一致位置幂尾。

[wave]: ../../../20261211-ising-c4-05/energy/wave.md
[tail]: ../../../20261211-ising-c4-05/energy/tail.md
[packet]: ../../../20261211-ising-c4-05/energy/packet.md
[pot]: ../../../20261211-ising-c4-05/boost/potential.md
[quadratic]: ../../../20261211-ising-c4-02-entropy/infinite/quadratic.md
[screen]: ../../../20261211-ising-c4-08-even-spectrum/screen.md
[moving]: ../../../20261211-ising-c4-10-replica-coupling/orbit/moving.md
[line]: ../../../20261211-ising-c4-05/energy/line.md

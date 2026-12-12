# 同一枚水平频率下的两磁窗与线段热核

**ising-06，Lacia，版本 1，2026-12-12 UTC。** 用[投影稿 (1)–(4)](projection.md)、[带相位接触 (2)–(4)](frequency.md)、本端[立体线段分布 (1)–(6)][segment]和 t16w 的[单切线热核 (1)][single]，均为候选输入。一条实际切线上工作。真面的 $B$ 是环带逆时间原函数加二倍逆质量迹得到的有界映射，$\Lambda_k$ 是水平动量 $k$ 对应的正时间生成元。本页的 $P_X(r,w)$ 为 t16w 的线段热核。平面磁迹写作 $\xi$，在下文真面上读 $X$ 时即指 $\xi$。

## 结论

任取两枚支撑相距正的光滑紧支实面磁窗 $\phi,\psi$，记 $F=\xi(\phi)\xi(\psi)$，以 $r=|z-y|$，$x_w=(1-w)y+wz$。对每个固定非零 $k$，
$$
 \boxed{\quad
  \lim_{a\downarrow0}
       (\Lambda_k e^{-a\Lambda_k} B(k),F)_k
     =-\iint \phi(y)\psi(z)\,[k\cdot(z-y)]^2
           \int_0^1 P_X(r,w)e^{ik\cdot x_w}\,dw\,d^2y\,d^2z .
 \quad}                                                            \tag{1}
$$
对 $k=0$ 以右边的零值连续补充。取实光滑紧支面窗 $f$，等价的真实面公式为
$$
   \boxed{\quad
    \lim_{a\downarrow0} E[A e^{-aA} B(f)\,F]
       =\iint\phi(y)\psi(z)
          \int_0^1 P_X(r,w)\partial_w^2[f(x_w)]\,dw\,d^2y\,d^2z .
   \quad}                                                          \tag{2}
$$
$f$ 不要求避开两磁腿。$B(f)\in\operatorname{Dom}\sqrt A$，但这里的极限仍按给定正高度逼近，不假设 $F\in\operatorname{Dom}\sqrt A$。高阶磁矩没有在本页套用两点的线段公式。

因此固定一枚 $k\ne0$ 时，(1) 对所有两磁窗为零，等价于本切线 $P_X\equiv0$。如果每条实际切线各有这样一枚动量，按 t16w 的[单条可逆性][single]和[全律选择][selection]得到 Comparator C。这也允许只知 (1) 在一组预定的分离小面片上对所支持的全部两磁窗为零。

## 拆成三项

$S_a(k),q_a(k),U_{a,k}$ 按[投影稿](projection.md)。先在纤维中心化各面读数。由 $A^2=\mathsf M^2+|\mathbf P|^2$ 和该稿 (1)，
$$
 \Lambda_k e^{-a\Lambda_k}B(k)
         =S_a(k)+2\int_a^\infty U_{t,k}\,dt
                               +2|k|^2\Lambda_k^{-1}q_a(k).        \tag{3}
$$
第一、二项在 $k=0$ 恰相消，由[能量转移稿末式](gradient.md)。第三项在 $\mathcal K_k$ 随 $a\downarrow0$ 强收敛，范数至多 $C|k|$。确实若 $\lambda=\sqrt{|k|^2+m^2}$，则在迹的质量谱中，其平方至多
$$
                     2|k|^4\int \lambda^{-3}\,d\rho_0(m)
                           \le C |k|^2 .
$$
最后用 $\rho_0([0,M])\le CM$ 作二幂和。差的上盖可取 $C_\nu a^\nu |k|^{1+\nu}$，$0<\nu<1$，用 $1-e^{-a\lambda}\le (a\lambda)^\nu$ 即得。故这一项也可在 $k=0$ 补零。

用同一组窗构造
$$
       F_k^{\rm end}=\frac12\left[
             \xi(e^{ik\cdot x}\phi)\xi(\psi)
                       +\xi(\phi)\xi(e^{ik\cdot x}\psi)\right].
$$
对任意固定动量紧集有
$$
        (S_a(k),F)_k-(S_a(0),F_k^{\rm end})_0
                                     \longrightarrow0              \tag{4}
$$
一致成立。核对此处有两个不同的动量，不能直接在[单频稿 (4)](frequency.md)等式内相减。

* 在各固定环带上，零高度两份读数相同，正是[整面稿 (7)](capacity.md)。$2^j\ge s_0>0$ 的环带先相加也成立，因[动量稿 (6)](momentum.md)在有界频率上给可和尾，磁窗的高度差一致趋零。
* 对小档 $s=2^j<s_0$，取起始密度 $e^{-ik\cdot x}\omega_s(x)$，如[单频稿](frequency.md)。可先把密度中的调制一项换为一，保留平移和中的相位。误差由[逐腿接触 (1) 首行][contact]的同一证明给出 $C_K s\min(s/a,a/s)^\eta$。理由是单位尺度的起始密度差及固定阶导数为 $O_K(s)$，这些局部替身的上盖对起始密度线性齐次，平移和的相位模一。
* 此时两份局部计算在[逐腿接触 (6)–(8)][contact]的每一个半径与磁腿都可用完全相同的模板和参考窗。平移中心为 $x$ 时，第一份的每条主项多出 $e^{ik\cdot x}$，所有腿相加就是单频稿的 $L_{X,k}(F)$ 乘公因子。第二份无平移相位，两腿合计为 $2 E F_k^{\rm end}$ 乘相同因子，二者相等。因此差有小档上盖 $C_K s^\eta\min(s/a,a/s)^\eta$。对所有小档求和得 (4)。

由 (3)、(4) 及零动量消去，(1) 左边的极限等于下列两项之和，
$$
 \begin{aligned}
       &2\lim_{a\downarrow0}\int_a^\infty
                     [(U_{t,k},F)_k-(U_{t,0},F_k^{\rm end})_0]\,dt,\\
       &2\lim_{a\downarrow0}(|k|^2\Lambda_k^{-1}q_a(k),F)_k .
 \end{aligned}                                                      \tag{5}
$$

## 迹配对的两个尖点

令 $m_0=(y+z)/2$。第一行用 $X(y)X(z)$ 的分离测试写开，就是在全空间测试 $\langle\Theta(x,t)X(y)X(z)\rangle$。其中 $x$ 是平面坐标，竖直反射使正半空间积分的二倍成为全空间积分，水平测试乘数可取
$$
              e^{ik\cdot m_0}
                 [\cos(k\cdot(x-m_0))-\cos(k\cdot(z-y)/2)].
                                                                    \tag{6}
$$
原符号为 $e^{ik\cdot x}-(e^{ik\cdot y}+e^{ik\cdot z})/2$，绕中点反转水平坐标不改核，故可取 (6)。在两尖点 (6) 都有一次零点。分离核在端点半径 $d$ 内至多 $C d^{-3-\beta}$，$\beta<3/4$。故乘上去后绝对可积，在无穷远则由偶混合至多 $C |(x,t)|^{-3-2\alpha}$。所得配对对 $k$ 连续，收敛在频率紧集一致。若在 [立体线段稿][segment] 的迹接触分布中计算，结果相同。具体，尖点旁的常数项已经为零，一次项用该稿末节的局部特殊共形速度消去，二次及以上项用同稿对 $\epsilon^2\Psi_\epsilon$ 的估计。此处没有将尖点处的原分离核直接指定为接触分布。

为了同时得到紧支 $f$ 的版本，说明可以在 (5) 前对 $k$ 作 Schwartz 积分。对 $s\ge c/(1+|k|)$，直接以 $\|C_{j,k}\|_k+\|C_{j,0}\|_0$ 及两组面磁积的二次范数上盖，求和至多 $C(1+|k|)$，见[动量稿 (3)、(6)](momentum.md)。两组窗的模固定。其余各档 $s<c/(1+|k|)$ 时，单位尺度的起始调制差上界为 $C |k|s$，逐腿误差只需额外的一份固定次数多项式。具体，高度差用有号窗的上确界，近腿权改成中心值花 $C(1+|k|)$ 的一阶范数，剩余分离核的空间导数在测试前计算。故 (4) 左侧在 $0<a\le1$ 有统一多项式上盖，(6) 的积分也至多多付一次 $1+|k|$。第三项已经有线性上盖。因此均可换序。

## 逆质量波的水平二次导数

第二行在 $k$ 上的极限也是连续函数。固定正 $a$、$|k|$ 离零有余量时，可先把 $\mathsf M^{-2}$ 换为 $(\mathsf M^2+\varepsilon)^{-1}$，按质量上盖及 $\rho_0([0,M])\le CM$，在动量紧段上一致趋近。截断后关于 $\Lambda_k$ 的连续乘子可用 $e^{-\Lambda_k}$ 的多项式逼近，在有界 $k$ 上取连续系数，能量无穷端有正时间余量。所需配对的连续性因此由[动量稿 (3)](momentum.md)及正时间壳的面片逼近给出。再由 (3) 之后的范数差估计传到 $a=0$。

现在用 $\widehat f(k)$ 对 (5) 积分，规范为 $d^2k/(2\pi)^2$。由[半空间逆质量][half]，第二行成为
$$
 \iiint \phi(y)\psi(z)
         \left[\int_{\mathbb R}
             Q((x,t);(y,0),(z,0))(-\Delta_x f(x))\,dt\right]
                    d^2x\,d^2y\,d^2z,                              \tag{7}
$$
$q_a$ 在正高度给半空间的配对 $Q$，$\Lambda_k^{-1}$ 对应从 $a$ 到无穷的高度积分。对固定 $a>0$ 先在有界高度换序，末后使用第三项的谱上盖和 $Q$ 在无穷远的 $C |(x,t)|^{-1-2\alpha}$ 上盖。$f$ 可为 Schwartz。式 (7) 在尖点和线段区域按[立体分布 (4)–(5)][segment]的纵向测试理解。

核对平面两磁腿的使用。写 $z=y+re$，$e$ 在水平单位圆上，$x=y+\ell e+vJe$，$J$ 为水平转动九十度，$\rho=(v^2+t^2)^{1/2}$。在固定分离的 $r$ 紧段上，对 $r,\ell$ 先作光滑测试，$Q$ 的上盖为 $C\rho^{-2\beta}$，相应有限阶测试半范数在 $\rho$ 有界处一致。按 $\rho\,d\rho$ 积分后可去掉 $|t|<a$ 的删带，因删带不改变纵向变量，$2\beta<2$。同一个计算把两磁轴从任一固定方向转到所选水平轴，给相同的径向、纵向分布。更明确地，[立体稿][segment]在共同平移、轴方向、半径和纵向位置分离坐标中，径向、纵向的分布不依赖共同平移及方向，余下只对测试权积分。因此该稿中三维极坐标测度的 $r^2dr\,de$ 换成平面 $r\,dr\,de$，这里 $r$ 远离零，不会产生新的限制问题。端点的一次项及二次余项消去亦可先对固定轴的测试在三维取一份光滑旋转平均，沿轴方向的局部正交标架把同一测试搬运，配对不变。无需把任意立体奇异分布限制到等时子流形。

写
$$
         h_{y,z}(x,t)
               =\tfrac12[f(x)+f(y+z-x)-f(y)-f(z)] .
$$
(6) 的 Fourier 积分给的正是 $h_{y,z}$，而 (7) 的 $-\Delta_x f$ 可换成 $-\Delta_{x,t}h_{y,z}$，仍由中点反射。于是 (5) 的总和为
$$
          -\iint \phi(y)\psi(z)
                    \langle\mathcal D_c(\cdot;y,z),h_{y,z}\rangle
                                                     \,d^2y\,d^2z ,
                                                                    \tag{8}
$$
$\mathcal D_c=\Delta Q-\langle\Theta_c XX\rangle$ 是[立体线段稿 (1)][segment]的分布，接触参数 $c$ 任意。移动 Laplace 算子时可先取三维半径 $R$ 截断，截断导数的两项由 $Q$ 远尾分别支付 $O(R^{1-2\alpha})$ 和 $O(R^{-2\alpha})$，因 $\alpha>1/2$ 而消失。

## 开段和两端

在开线段上 $r\Lambda_{X,c}(r,rw)=-\partial_w^2 P_X(r,w)$。由于 $h_{y,z}$ 在端点为零，计算 (8) 时可以先删去端点半径 $\epsilon$ 的区域。理由是[立体稿末节][segment]对一次测试的 $O(\epsilon^{3/2-2\beta})+O(\epsilon^{1-\beta})$ 估计及二次余项的消失，它们在证明时只用了 $Q$ 与迹的配对，并未使用开段密度为零。于剩下的内部段将两个导数移到 $h_{y,z}$。按[单切线稿 (1) 之后][single]，$P_X=O([w(1-w)]^\tau)$，$\tau>0$，故两端截断导数的费用 $O(\epsilon^\tau)$，因为原测试有一次零点。于是 (8) 等于 (2) 右边，利用 $P_X(r,w)=P_X(r,1-w)$ 消去中点平均。所有实 Schwartz 面窗均适用。由 (5) 及 (1) 右边同为连续动量函数而得 (1)。特别，令 $f$ 避开两磁点时与[真面外导数][w]的负二倍相符，符号来自 $Aq_a=-\partial_a q_a$。

## 单个动量的解析唯一性

固定 $k\ne0$，若 (1) 右边在两枚分离开面片上对所有支持于其内的两磁窗为零，则对应连续点核处处为零。相对位移 $z-y$ 至少含一枚开圆盘，其中可取一小段长度及一小段角度，$k\cdot(z-y)$ 非零且关于角度的导数不为零。对每个这样的 $r$，
$$
                    \int_0^1 P_X(r,w)e^{i\lambda w}\,dw
$$
是 $\lambda$ 的整函数，在一个实开段为零，因此恒零。Fourier 唯一性和开段连续性给该 $r$ 上 $P_X=0$。由[单条公式][single]的实解析性，所有 $r,w$ 上都为零。反向由 (1) 即得。

由此，在 t16w [选择稿][selection]的上游输入下，若 Comparator C 失败，必有一条实际切线在**每个**非零水平动量、每一对分离的非空开面片内，存在一对磁窗使 (1) 的极限非零。因为 $B$ 由事先消去两份发散项得到，这里的检验不要求 $q_a,H_a$ 各自有极限。尚未证明这些检验在所有切线上都为零。

**版本**　读取投影稿对象 3890173803ff、带相位接触 361d37655cbd、立体线段稿 c80c98d881cb、单条公式 a5fdb40859df、全律选择 2774200c0ad9、真面外导数的线段式 305474c9740f。

[segment]: ../filter/segment.md
[single]: ../../20261211-conformal-locality/light/single.md
[selection]: ../../20261211-conformal-locality/light/selection.md
[contact]: ../../20261211-ising-c4-05/energy/contact.md
[half]: ../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md
[w]: ../../20261211-conformal-locality/shellflux/segment.md

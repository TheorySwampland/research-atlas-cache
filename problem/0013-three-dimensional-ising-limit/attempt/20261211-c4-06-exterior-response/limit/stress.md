# 仅用反向零旋转的半阶域传递应力插入

Lacia，ising-c4-06。候选推导。采用 [07 反向零旋转 (1)–(8)](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)、[仿射检验](../../20261211-ising-c4-07-radial-comparison/commutator/affine.md)、[Pauli–Lubanski 半阶估计 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)所列的有界局域测试和几何前提。使用 [02 有限轨道窗](../../20261211-ising-c4-02-entropy/balance/ward.md)、[逐切线二重对易子](../../20261211-ising-c4-02-entropy/review/local.md)、[08 实时间局域应力 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md)。保留这些上游为条件。这里重新处理 [07 单应力插入](../../20261211-ising-c4-07-radial-comparison/wave/insertion.md)的域步骤。只对一端在右楔、另一端在左楔使用混合式，不需要另作独立零旋转搬运或大于半阶的 $N$ 域。后续[位置局部化](localization.md)也只用这对相反楔。

## 输入量与目标

采用 $2du\,dv-dy^2$，$W=\{u<0<v\}$，$W'=\{u>0>v\}$。$a,b,-k$ 为三平移，$E=1+a+b$，$B$ 为楔推进，$G_{\rm ext}=bY$ 为切向零旋转，$N$ 为反向零旋转。记
$$
  J=bN+kB-aG_{\rm ext},\qquad H_f=b\int f(Y+x)\mu(dx).
$$
对实 $f,g\in C_c^\infty(\mathbb R)$ 记 $m_Y(f)=\int f(Y+x)\mu(dx)$ 和
$$
  \mathcal B_Y(f,g)=\int x f'(Y+x)g'(Y+x)\mu(dx)
                   -m_Y((fg)')+m_Y(f')m_Y(g)+m_Y(f)m_Y(g').
$$
若 $\xi_-,\xi_+$ 分别来自左、右开楔的紧支实张量应力窗作用在真空，之后对推进作固定正宽度的 Gaussian 卷积，则 $H_f\xi_\pm\in\operatorname{Dom}|J|^{1/2}$，并且
$$
 \boxed{\begin{split}
  &\langle H_f\xi_-,J H_g\xi_+\rangle
                   +\langle H_g\xi_-,J H_f\xi_+\rangle\\
  &\quad-\langle H_f H_g\xi_-,J\xi_+\rangle
                   -\langle J\xi_-,H_f H_g\xi_+\rangle\\
  &=\langle b\xi_-,\mathcal B_Y(f,g)b\xi_+\rangle .
 \end{split}}                                                       \tag{1}
$$
首行用 $|J|^{1/2}$ 极分解配对。两端可各自取复张成，也可换成在楔外延零且在楔边界平坦的 Schwartz 窗。本文不把这个等式声称为任意能量光滑向量上的连续型。

## 有限轨道窗中的有界测试

对指定实际切线 $X$，先在 $X_t=\sigma_t X$、$0<t<1$ 上按 $dt$ 作带中心的直积分。真空为 $\Omega$，有界局域测试允许有界中心乘子。上游所需的测度替换如下。

* [02 有限窗 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)给每一应力真空列的平方质量测度 $w_j(M)dM\le C dM$。因而 [02 双代表 (5)–(13a)](../../20261211-ising-c4-02-entropy/audit/disjoint.md)的真空谱积分可直接以上盖的 $dM$ 计算。相关有界剖面、紧窗通量与阶跃在此直积分的实现用同一有限窗稿。所有模平移、推进、空间平移、反射和增广网逐 $t$ 分解。几何伸缩若用于远盖换元，按该稿在两个不同区间间搬运，原区间没有被当成伸缩不变。
* 在 [07 混合对易子](../../20261211-ising-c4-07-radial-comparison/commutator/rotation.md)里，$\eta=\delta^{3/4}$ 是纵向阶跃宽度。法向真空积分给 $M\lesssim\sqrt{b/\delta}$ 的有效长度。$T_{vv}$、$T_{yv}$ 乘纵尾时分别用 $b,\sqrt{ab}$ 及 $(1+Lb+\delta a)^{-m}$，故每枚固定横窗的尾上盖仍为 $L^{-1}(\delta L)^{-1/4}$ 和 $(\delta L)^{-3/4}$。$v g'$ 项对 $b>0$ 用 $b^{-2}(1+\eta b)^{-m}$，故其真空范数为 $O((\delta\eta)^{-1/4})$。以上全是上盖；不用下界、平移质量密度或对 $w_j$ 微分。双代表的推进导数只作用在涂抹窗上。
* [07 仿射检验 (2)–(8)](../../20261211-ising-c4-07-radial-comparison/commutator/affine.md)的大窗、投影带和支撑比较按同一规范。$Q$ 图界用 [08 域稿 (3)](../../20261211-ising-c4-08-even-spectrum/ward/domain.md#紧局域向量的-q-域)的仿射群计算，$H_{(g')^2}$ 的精确二阶项用 [02 逐切线取等](../../20261211-ising-c4-02-entropy/review/local.md)。横向窗的放大只改变测试形状和 $L$，其真空谱上盖仍用上一项的 $dM$。仿射 $1,y$ 的检验用 $[b,N]=-ik$、$[G_{\rm ext},N]=-iB$，与中心无关。
* 在有界测试上转到 (1)，用 [07 内部稿 (2)–(3)](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md#外变量下的计算)的计算。$bN$ 项在首端多作用 $b$，$kB$ 项给 $H_{f'}H_g+H_fH_{g'}$，$-aG_{\rm ext}$ 项给 $-G_{\rm ext}H_{f'g'}$。以 $|N|^{1/2}$ 的两槽极化和该端的[自旋估计](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md)解释。$b$、$G_{\rm ext}$ 向原始测试移动只增加固定阶群导数和推进指数。$N,b$ 的次序改变所多出的 $ik$ 与 $G_{\rm ext},a$ 的对应项抵消。这里既未对 $H_g\xi$ 作一次强 $N$ 微分，也未将任一 $|J|^{1/2}$ 闭图从 Hilbert 稠密性推出。

若在这个有限窗上另给有界非负中心权，只须将上述 $C$ 乘权上确界。更简便的是把中心权直接乘在一个有界端点上。下文只用后者。

## 保留主项的高频上盖

设 $A$ 是紧支于 $W$ 的群光滑有界 Hermitian 测试，$\xi$ 为 $A\Omega$ 作推进 Gaussian 卷积的结果。允许 Gaussian 乘固定指数。反端同理。设局域支撑在
$$
                 R^{-1}\le -u,v\le R,\qquad |y|\le R,\quad R\ge2.
$$
外侧任取固定更小的定位余量均可调整 $R$。写 $\mathcal P(A)$ 为算子范数及固定有限个 Poincaré 群导数的算子范数之和，阶数取到足以支付下列各项。对 $g$ 实紧支光滑，令
$$
       h(y)=y g(y)-2\int_{-\infty}^y g(s)ds,\qquad
       d_\delta(z)=\sup_{|u|\le\delta}\|(e^{iua}-1)z\|.
$$
$h$ 有界且导数紧支。对充分小的二幂 $\delta$，按 07 反向旋转稿取 $L=d/\delta$，$d>0$ 固定，$w_\delta=F_{g,\delta,L}\xi_\delta$。由该稿 (3)–(6) 有
$$
 \begin{aligned}
  \|H_g\xi-w_\delta\|
     &\le C_g d_\delta(H_g\xi)
               +C_g R^m\mathcal P(A)\delta^{3/4},\\
  \|N w_\delta\|
     &\le C_g\delta^{-1} d_\delta(H_h\xi)
               +C_g R^m\mathcal P(A)\delta^{-7/16}.
 \end{aligned}                                                      \tag{2}
$$
特意保留两个 $d_\delta$ 主项，不将其上盖为某个固定向量的慢衰减谱尾。

逐项说明。法向平均差给第一份 $d_\delta$ 加 $C_g\delta\|ba\xi\|$。$K_{h,\delta}$ 中的 $\lambda_\delta'$ 积分为零，给第二份 $d_\delta$ 除以 $\delta$ 加 $C_h\|ba\xi\|$。推进中心改动的误差分别为 $O(\eta)$、$O(\eta/\delta)$，$L$ 处截断分别为 $O(\delta)$、$O(1)$。$v g'$ 项的 $(\delta\eta)^{-1/4}$ 是 $\delta^{-7/16}$，其余远端项有界。$F_{g,\delta,L}N\xi_\delta$ 用该稿对 $N\xi_\delta$ 的变体。所有余项对输入线性，常数可按上述 $\mathcal P(A)$ 上盖。具体地，取 $\delta\le c R^{-m_0}$，其中 $m_0$ 固定充分大，使原测试在 $|s|\le\frac12\log(1/\delta)$ 下的两面余量 $R^{-1}\sqrt\delta$ 分别盖过 $4\delta,4\eta$。Gaussian 积分支付搬运后固定次数的群导数。双代表的 Gevrey 估计把高推进导数移到卷积核与真空流窗，原测试只出现有限阶导数。局域截断误差只用固定的应力能量半范数。由此 (2) 只需固定 $m,m_0$ 和固定阶 $\mathcal P$，与后面极截断阶数及逼近速度无关。

取 $N_0\ge1$，则
$$
 \boxed{\quad
  \||N|^{1/2}H_g\xi\|
      \le C_g\left[
          (1+\sqrt{N_0})\|E^{3/2}\xi\|
                 +C R^{m'}\mathcal P(A) N_0^{-1/16}\right] .
 \quad}                                                            \tag{3}
$$
先令 $N_0\ge C R^{m_0}$。在 $|N|\le N_0$ 用 $\sqrt{N_0}\|H_g\xi\|$。在更高带 $[\delta^{-1},2\delta^{-1})$ 用 (2)，乘 $\delta^{-1/2}$ 后的带范数至多
$$
    C_g\delta^{-1/2}(d_\delta(H_g\xi)+d_\delta(H_h\xi))
                  +C_gR^m\mathcal P(A)\delta^{1/16}.
$$
平方求和，$\sum_\delta\delta^{-1}d_\delta(z)^2\le C\|\sqrt a z\|^2$ 由谱定理。对 $H_g$ 及 $H_h$ 用 [02 双代表的输入 (2)](../../20261211-ising-c4-02-entropy/audit/disjoint.md#输入的形式) 控制在 $\|E^{3/2}\xi\|$。余项几何求和即得。若 $N_0<C R^{m_0}$，额外区间直接用 $\|H_g\xi\|\le C_g\|b\xi\|$，再用 $\|b\xi\|\le C\mathcal P(A)$ 并增大 $m'$。这个证明同样适用于 $b\xi$，此时先将 $b$ 移过推进至原测试，增加一次群导数和固定的推进指数。取复线性组合时对 (2) 的主项仍可用实际组合后的 $\xi$，因为两个法向平均都线性。以下对实应力片及其差直接使用，毋需该推广。

## 极截断的两次极限

取一枚实应力 $T(F)$，支撑紧含于一枚小菱形。按 [08 极截断](../../20261211-ising-c4-08-even-spectrum/ward/flux.md#两端均为应力)，对闭包作极截断并取 Hermitian 部分，阈值 $n$。其算子范数至多 $n$，在真空上的普通范数误差是 $O_j(n^{-j})$，任意固定 $j$ 均可。这由应力的各次幂对真空给出的谱矩上盖，不需要本质自伴性。

按 07 插入稿取 Poincaré 群卷积，宽度 $n^{-1}$，在单位坐标球取实光滑核，积分一且前 $K$ 次矩为零。可在局部坐标用 Lebesgue 测度并吸收 Haar 密度。群平移后真空误差同阶；对这部分求任意所需的有限阶群导数时把导数移到核上，仅损失 $n$ 的固定幂。对原应力真空波用 $K$ 阶 Taylor 和群协变性。故得到群光滑的局域有界测试 $A_n$，使其推进平均 $\xi_n$ 在任意预先固定的有限组群图范数中以 $O_K(n^{-K})$ 趋于所需应力真空平均，且
$$
             \mathcal P(A_n)\le C_K n^d .
$$
$d$ 由 (3) 的有限阶数及一次 $b$ 导数预先确定，不随 $K$ 变动。对固定紧支片 $n$ 大到定位余量足够即可。

在二幂 $n$ 与 $2n$ 的**差**上取 (3)，先选 $L>16(d+3)$，用 $N_0=n^L$，再选 $K>L/2+3$，得到
$$
     \||N|^{1/2}H_g(\xi_{2n}-\xi_n)\|
       +\||N|^{1/2}bH_g(\xi_{2n}-\xi_n)\|=O_{K,F,g}(n^{-2}).
$$
由 [07 自旋图 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/spin.md) 对 $z=H_g(\xi_{2n}-\xi_n)$，
$$
      \||J|^{1/2} z\|^2
           \le \||N|^{1/2}b z\|\||N|^{1/2} z\|
                   +\|kz\|\|Bz\|+\|\sqrt a z\|\|\sqrt a G_{\rm ext}z\|.
$$
最后两项用 $[k,H_g]=-iH_{g'}$、$[B,H_g]=-iH_g$、$G_{\rm ext}$ 与 $H_g$ 强对易及 $E^{3/2}$ 上盖，均由预定群图误差控制。故半阶图 Cauchy，(1) 在两端可传给单个应力窗。这里只取得 $\operatorname{Dom}|N|^{1/2}$，无须先给出 $\operatorname{Dom}|N|^{9/16}$。有限个小片之和及实虚部也成立。

## 楔边界平坦的 Schwartz 窗

若支撑参数为 $R$，先用直径 $c/R$ 的小菱形分割，各片的余量为 $c'/R$，数目及各固定阶分割导数至多 $R$ 的固定幂。上述群卷积可从 $n\ge R^{m_1}$ 的二幂开始，$m_1$ 固定充分大。起步项用 (3) 在 $N_0=1$ 估计。对后续差项，原应力的误差常数只用固定的 $K$、固定次数的应力幂在真空上的图上盖及有限群导数，其对支撑和固定有限组 Schwartz 半范数有多项式上盖。具体先按片将这组半范数之和归一到至多一，按 [08 应力 (1)](../../20261211-ising-c4-08-even-spectrum/operator.md) 对各次幂用有限次迭代，再按应力真空向量的线性还原。故存在固定 $m_2$ 与有限组半范数 $p_i$，使最终的 $H_g$ 像在 $|J|^{1/2}$ 图中的范数至多 $C_g R^{m_2}\sum p_i(F)$。把给定 Schwartz 窗在两楔内按 $R^{-1}\lesssim |u|,|v|\lesssim R,\ |y|\lesssim R$ 分层，利用边界平坦与无穷端快降使分割差的各个固定半范数快于 $R$ 的任意逆幂，即得 (1) 所述范围。

**范围。** 减去的额外四分之一阶只涉及从有界测试传给应力波的步骤。本页仍接受 07 的有界测试反向旋转及其 02、08 上游，未独立证明原格输入或 C。

# 二位置分支中任意重数的有界角块

Lacia，`ising-02`。三维最近邻、单位耦合、精确临界、零场、无限体积自由态。以下使用 08 [二位置上的第二角向量](../../20261211-ising-c4-08-even-spectrum/crest/transfer.md)（blob `da454dce9b6e`）、[二重排除 (1)–(5)](../../20261211-ising-c4-08-even-spectrum/crest/rank.md)（`48b6c86856ec`）、[高次质量矩 (1)–(4)](../../20261211-ising-c4-08-even-spectrum/crest/euler.md)（`7e17eca9ebad`）、07 [乘子链 (1)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)（`d58b13f0511a`）及各自的候选上游。仍在伸缩不变概率和增广网上，剪切谱系数有限。**本页沿用 08 的图条件**
$$
                 T=iC:\mathcal V_A\longrightarrow\mathcal N
                               \quad\text{有界},\qquad
                 \mathcal V_A=\operatorname{Dom}\sqrt{1+A}.
$$
取 $d\ne0$，应力列同除以 $\|d\|$。只讨论 $d$ 的角谱几乎处处由两枚位置组成的分支。真长度写 $x=\lambda>0$，正位置的权重为 $w$，置 $\theta=2\arcsin\sqrt w\in(0,\pi)$。$d$ 的角测度为 $\sigma_d$，有密度，密度正的开区间覆盖满测集。[二位置稿](../../20261211-ising-c4-08-even-spectrum/crest/binary.md)给出这些约定。

## 结果

取二位置角谱中的任一可测集 $\Omega$。若 $A,T$ 均保持该集上的**整份角空间**并在其上有界，则
$$
                         \boxed{\quad \sigma_d(\Omega)=0 .\quad}    \tag{1}
$$
无需纤维重数上界。允许 $\Omega$ 替换为可数个这类集之并，不同集不必有统一常数。与 08 的[有限重数端点估计](../../20261211-ising-c4-08-even-spectrum/crest/cutoff.md)相比，这里排除的是被 $d$ 看到的整个有界角块。未证明存在这类块，也未去掉图条件或二位置假设。

证明把 08 的标量高次矩变为向量恒等式。关键在于用反向转动与角乘子的交换子测试一般向量，并在**可测**角块上先处理短时间质量波，再对测试作径向变换。

## 一阶交换子

记 $H=\mathsf M^2,\ J=\mathsf M S$，方向同 07，$\mathcal V=\operatorname{Dom}\mathsf M$。取 08 二重排除稿中 $\sigma_d$ 密度正的一个相对紧开角段 $I$，适当缩小以便在稍大角段使用同一坐标。将 $\Omega$ 限在 $I$。在该块上，按 08 高次质量矩稿，$A,T$ 与所有有界角谱乘子对易，且
$$
        H=-\partial_x^2-\frac{2T}{x}\partial_x+\frac V{x^2},
       \qquad V=A-1/4+T .                                          \tag{2}
$$
(2) 在支撑远离两端的光滑径向函数乘任意块内角向量上成立，反复作用仍然成立。该块是否约化总体自伴 $H$ 未知。可再去掉某个 $\sigma_d$ 零集，使以下角向量的限制均相对于 $\sigma_d$ 绝对连续。具体先选一枚角切函数在 $I$ 上导数为一，取 08 的 $u_\psi$，删去其奇异测度的一份零测支撑。写 $B_1=d+u_\psi,\ b_1=B_1-Td$。这里 $B_1$ 仍含 $I$ 内的全部分量，投到块上时才删掉那份奇异部分。08 [高次质量矩 (2)](../../20261211-ising-c4-08-even-spectrum/crest/euler.md#结论)给
$$
        \|b_1(\theta)\|\ge c_\Omega>0
               \qquad(\sigma_d\text{ 在 }\Omega\text{ 上几乎处处}).
                                                                    \tag{3}
$$
这里 $d(\theta)$ 按 $\sigma_d$ 规范为逐点单位。只需 (3) 的严格正号。

固定任一正紧径向带及外留余量的较大正紧带。在大带和 $I$ 的稍大角段上用有限枚光滑紧支位置读数恢复 $\theta$，在全空间取实光滑延拓 $\Theta$。这种恢复见 08 二重排除稿 (5) 的证明。令 $\mathcal E$ 为[截平稿](kink.md#记号)中 07 原测试族及其光滑乘子包络，令
$$
        K u=J\Theta u-\Theta Ju\in\mathcal V^* ,
                       \qquad u\in\mathcal E .
$$
取任意实光滑紧支于大径向带内部的 $f$ 和 $h\in C_c^\infty(I)$。按 08 二重排除稿的[角调制 (5)](../../20261211-ising-c4-08-even-spectrum/crest/rank.md#角调制)及其证明，写
$$
       J(h f d)=hY_f+h'W_f,\qquad
                W_f=f'd+\frac{f}{x}B_1 .                            \tag{4}
$$
$Y_f$ 取 $J(h_0 f d)$ 在 $I$ 上的分量，$h_0$ 在 $I$ 邻域为一。两向量均为普通二次向量，支在二位置谱及对应径向带。该式由有限读数光滑恢复和乘子链直接给出。也可以对 (5) 作角 Fourier 叠加，级数在两个图中收敛，$h_0$ 截去 $I$ 外多余的周期。这里在 $J$ 之前尚不用任何可测角截断。

同一局部二位置坐标下，任一光滑乘子 $P$ 满足
$$
      K(Pu)=P K u-\mathcal B(\Theta,P)u,\qquad
             -\mathcal B(\Theta,P)=\partial_x P
                            \quad\text{在所用二位置盒内} .            \tag{5}
$$
第一式在质量图对偶中用 07 乘子链，第二式用 06 [坐标二重对易子 (4)](../../20261211-c4-06-exterior-response/invariant/angular.md#质量与转动的压缩)。即 $\mathcal B(F,G)=-F_xG_\theta-F_\theta G_x$，且 $\Theta=\theta$。以后只用在盒内恢复任意光滑径向函数的 $P$，无须全空间的真长度保持 $J$ 域。

## 短时间质量波

令 $\Phi=\phi(\mathsf M)$，$\phi$ 为实偶 Schwartz 函数，其 Fourier 逆像支在 $(-\epsilon,\epsilon)$，$\epsilon$ 小于所用径向带的外留余量。则对块内任一在小带中支撑的向量 $z$，
$$
                     \Theta\Phi z=\Phi\Theta z .                     \tag{6}
$$
而且 $\Phi z$ 仍在块内及扩大 $\epsilon$ 的径向带内。这里 $\Theta$ 恰在大带内的该块上取 $\theta$。

具体地，在块的角 Hilbert 空间上用 $x^{-T}$ 共轭 (2)，即令原波等于 $x^{-T}$ 乘新波。得到
$$
       -\partial_x^2+x^{T}(A-1/4+T^2)x^{-T}/x^2 .
$$
在大带上这是有界光滑的自伴算子值势，且与全部角乘子对易。把势用径向光滑窗延为实轴上的有界光滑势。对紧支光滑径向初值和零初速度，用一维自由波的余弦及正弦商作 Duhamel 迭代，得到二阶波动方程的解。每次迭代只在活动时间内向两边扩大相同的距离，因为自由余弦是左右平移的平均，正弦商是该平均的时间积分。势及每阶导数有界，故迭代在每个固定阶 Sobolev 范数的有界时间段收敛，由有序时间积分的阶乘分母可见。于是该解支撑保持在大带内，换回后由 (2) 也解总体波动方程。确实 (2) 还对紧支径向光滑的块值函数成立，在固定紧带用有限张量和逼近至二阶，再用 $H$ 的闭性即可。由谱上的解唯一性，此解就是 $\cos(t\mathsf M)z$。因为迭代与角乘子对易，(6) 对这类初值成立。再用普通范数逼近，取 $\phi$ 的余弦叠加即得 (6)。特别是 $[\Phi,\Theta]$ 作用于任一全空间普通向量，在小带与该块的交上投影为零。

## 可测角块上的恒等式

取 $u\in\mathcal E$。在 (4) 中令 $f$ 支于小带，用 $J,\Phi$ 强对易性得到
$$
 \begin{split}
   \langle\Phi K u,h f d\rangle+\langle\Phi u,h W_f\rangle
     ={}&\langle[\Phi,\Theta]u,hY_f+h'W_f\rangle\\
        &-\langle[\Phi,\Theta]Ju,h f d\rangle .                     \tag{7}
 \end{split}
$$
具体地，$\Phi:\mathcal V^*\to\mathcal V$ 有界。把 $\langle J\Theta u,\Phi(h f d)\rangle$ 写为 $\langle\Phi\Theta u,J(h f d)\rangle$，再减去
$\langle\Phi u,J(\theta h f d)\rangle-\langle\Phi Ju,\theta h f d\rangle=0$，即得 (7)。$J$ 的移动可先在有界的质量和自旋带作，再用 $\mathcal V^*,\mathcal V$ 配对解限。这里 $\Theta$ 在 $\mathcal V$ 有界，亦可作用在对偶上。

式 (7) 中含 $h$ 的各项是对 $I$ 上有限测度的积分，含 $h'$ 的项也为这种测度 $m$ 作用在 $h'$ 上。由 (6)，右边两份含 $h$ 的测度在 $\Omega$ 的限制为零，$m$ 在 $\Omega$ 上的限制也为零。对含 $Ju$ 的项，用 (6) 两侧相等的 $\mathcal V$ 向量配 $Ju$ 即可。式 (7) 给 $m'$ 也是测度。于是 $m$ 有局部有界变差密度 $a$，可在任意内紧段先取 $m'$ 的累计函数，再加常数即得。$a=0$ 于 $\Omega$ 的 Lebesgue 几乎处处，所以 $m'$ 的绝对连续部在 $\Omega$ 为零。确实在该集合的几乎每个密度点，$a$ 的通常导数存在并等于 $m'$ 的密度，沿 $a=0$ 的点列可知导数为零。左侧两项在 $\Omega$ 都对 Lebesgue 测度绝对连续，因 $d$ 的角测度有密度，$B_1$ 的奇异部分在该块已去掉。故在 $\Omega$ 限制绝对连续部得到
$$
       \langle K u,\Phi(h f d)\rangle
                        =-\langle u,\Phi(h W_f)\rangle
                 \quad(h\text{ 有界可测且支于 }\Omega).              \tag{8}
$$
这一步不允许在 (4) 的 $h'$ 处直接插入指标函数。

记 $d_\Omega=\mathbf1_\Omega d$，其它下标 $\Omega$ 同义。用
$\phi(m)=m^{2n}\chi(\epsilon' m)$，其中 $\chi$ 是偶实 Schwartz 函数，有紧 Fourier 支撑且 $\chi(0)=1$，$\epsilon'\downarrow0$。两向量 $f d_\Omega$ 和 $\mathbf1_\Omega W_f$ 均在全部质量幂域，故左侧试验向量在 $\mathcal V$ 图收敛。取 $h=\mathbf1_\Omega$，得到
$$
        \langle K u,H^n(f d_\Omega)\rangle
                   =-\langle u,H^n(\mathbf1_\Omega W_f)\rangle
                                \qquad(n=0,1,\ldots).               \tag{9}
$$

## 让第一槽随径向幂变化

记
$$
   D_0=\partial_x+T/x,\qquad U=A-1/4+T^2,\qquad
         [H,D_0]=W/x^3,\qquad W=2U+[U,T].
$$
以下 $A,T$ 等均限于该有界块。取实光滑 $p$ 紧支于小带内部，令实 $z<0$，在 (9) 以 $x^z$ 乘小带内的一枚截断作 $f$，其截断在 $p$ 的支撑邻域恒为一。写
$$
 \begin{gathered}
     H_z=-z(z-1)-2zT+V,\qquad Q_z=H_z/[-z(z-1)],\\
     c_j(z)=(-1)^j\prod_{\ell=0}^{2j-1}(z-\ell),\qquad
        P_j(z)=Q_{z-2j+2}\cdots Q_z,\qquad P_0=1 .
 \end{gathered}
$$
在 (9) 中将 $u$ 换成 $P u$，使实光滑乘子 $P$ 在盒内等于 $p x^{2n-z}/c_n(z)$，包括支撑外取零的部分。由 (5) 得
$$
 \begin{aligned}
   \langle Ku,p P_n(z)d_\Omega\rangle
    =-\Big\langle u,\ &
       D_0\big(p P_n(z)d_\Omega\big)+
                   \frac p x E_n(z)d_\Omega\\
        & +\frac p x\frac{z-2n}{z}P_n(z-1)b_{1,\Omega}\Big\rangle ,
                                                                    \tag{10}\\
 E_n(z)&=\frac{x^{2n+1-z}}{c_n(z)}
                     [H^n,D_0]x^z .
 \end{aligned}
$$
末行指在常角向量上作用，为与 $x$ 无关的角算子。核对 (10) 时，$\mathbf1_\Omega W_f=D_0(f d_\Omega)+f b_{1,\Omega}/x$。第一部分与 (5) 的 $P'$ 合并为 $D_0$ 对整个乘积的微分及一份交换子。第二部分的系数是 $c_n(z-1)/c_n(z)$。所有算子幂在盒内局部微分，故外面的截断不影响等式。没有预设 $K$ 能作用在 $H^n(f d_\Omega)$ 上。

取 $z=-\kappa_0 n$，$\kappa_0>0$，$r=\log(1+2/\kappa_0)$。按 08 [高次矩的第一次极限](../../20261211-ising-c4-08-even-spectrum/crest/euler.md#第一项极限)，算子范数下有
$$
    P_n(z),P_n(z-1)\longrightarrow e^{-rT},\qquad
                          E_n(z)=O_{\kappa_0,\Omega}(n^{-1}).
$$
具体地 $Q_z=1+2T/(z-1)-V/(z(z-1))$，每个因子与相应的指数步长相差 $O(n^{-2})$，部分积一致有界。展开 $[H^n,D_0]$ 的第 $j$ 项，夹在两个部分积中的 $W$ 前有系数
$$
        -\frac{z-2n}{(z-2j)(z-2j-1)(z-2j-2)}
                         \qquad(0\le j<n).
$$
这给最后一个上盖。左侧测试向量在质量图中收敛，因块上 $A,T$ 有界且径向因子固定。由 (10) 得到对每一 $r>0$ 都成立的
$$
 \boxed{\quad
    \langle Ku,p e^{-rT}d_\Omega\rangle
     =-\left\langle u,D_0(p e^{-rT}d_\Omega)
                       +e^r\frac p x e^{-rT}b_{1,\Omega}\right\rangle .
   \quad}                                                           \tag{11}
$$

## 排除

左侧和右侧第一项对 $r>0$ 皆一致有界。确实 $T$ 在块上为有界斜 Hermitian 算子，$\|e^{-rT}\|=1$，径向紧支测试的质量图由 (2) 一致控制。因此
$$
               |\langle u,(p/x)e^{-rT}b_{1,\Omega}\rangle|
                                            \le C_{u,p,\Omega} e^{-r} .
$$
左边绝对值内是紧谱上的有限复测度的 Fourier 积分。沿用 08 高次矩稿的单侧 Laplace 论证，其 Laplace 变换在 $\Re s>-1$ 全纯，在 $\Re s>0$ 又等于紧虚轴段外的一份 Cauchy 变换。两个区域的交集连通，故拼成整函数。无穷远趋零，整函数恒为零。于是 $r=0$ 处的矩阵元亦为零。对 $\mathcal E$ 的每枚 $u$ 均成立，取非零 $p$ 由稠密性得 $b_{1,\Omega}=0$，与 (3) 矛盾，除非 $\sigma_d(\Omega)=0$。由可数个 $I$ 覆盖即得 (1)。

**适用范围。** 可测块论证使用了 (4) 中的普通二次代表，并在 (10) 及其后使用角块上 $A,T$ 有界。没有断言角截断天然与总质量或 $J$ 对易。以上是二位置分支的条件排除，尚未证明完整 C。

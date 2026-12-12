# 零质量标量壳与局域实向量的有限消失阶

固定一枚实际磁切线，用 t13v 的[实时间磁网][energy]与[楔模数据及圆盘代数][wedge]。另用 c4-08 [实空间投影 (5)][screen] 的低能界。写 $U(x)=e^{ip\cdot x}$，$p\cdot x=p^0x^0-\mathbf p\cdot\mathbf x$，$E=p^0$ 是能量，$M^2=p\cdot p$。用 $P_0$ 专指**翻号偶、$M=0$ 且 $E>0$** 的谱投影。零动量只有真空，由聚簇性。写 $V(O)=\overline{\mathcal A(O)_{\rm sa}\Omega}^{\,\mathbb R}$，开区代数由内菱形生成。

## 只留平凡小群

由 [Longo–Morinelli–Rehren 定理 8.5、9.3 与第 8 节的二维空间情形][lmr]，$P_0$ 上没有非平凡连续自旋部分。具体使用假设是 Poincaré 协变、正能量、局域性、菱形真空循环性和楔 Bisognano–Wichmann 公式。前几项用上述磁网，循环性可用 c4-08 [标准实空间][net] 中磁场实时间多项式的管域稠密性，楔公式用 t13v。翻号与表示对易。这里是 $1+2$ 维普通玻色网，整周旋转在磁多项式上恒等，故没有覆盖群的额外相位。开零质量壳上一点的连通保向保时小群为一维零旋转群，分类中除去非平凡平移字符后只留标量。因此
$$
        P_0\mathcal H=L^2(\mathcal C_+,d\mu;\mathcal K),
 \qquad d\mu(p)=\frac{d^2\mathbf p}{2|\mathbf p|},\qquad
     \mathcal C_+=\{p:E=|\mathbf p|>0\}.                            \tag{1}
$$
这里允许 $\mathcal K$ 无穷维。平移乘相位，连通 Lorentz 群作动量逆换元，不动 $\mathcal K$。这也可直接按壳分解，取送固定动量到 $p$ 的可测 Lorentz 截面，小群平凡使截面选择无关。

设 $j$ 为标准右楔的边反射，反转时间和第一空间坐标。实际楔模共轭实现 $j$，与标量共轭比较，其差与平移及连通 Lorentz 群对易，只在重数上作用。由共轭平方为一，存在 $\mathcal K$ 上的共轭 $C$ 使
$$
                     (J\psi)(p)= C\psi(-jp).
$$
具体地，两个实现的乘积为线性酉，按平移谱逐点作用，壳上作用传递性迫使该乘子几乎处处恒定。取 $\mathcal K_\mathbb R=\operatorname{Fix} C$。

## 局域投影的 Cauchy 数据

取 $z\in V(Q_R)$，$Q_R=\{x:|x^0|+|\mathbf x|<R\}$。令 $\psi=P_0 z$。则
$$
              \psi(p)=\widehat g(\mathbf p)
                           +i E\,\widehat h(\mathbf p) ,            \tag{2}
$$
$g,h$ 为取值于 $\mathcal K_\mathbb R$ 的实分布，都支在闭盘 $\overline B_R$，空间 Fourier 用负相位。特别 $\psi$ 有连续版本，沿任意零射线在端点有收敛的 Taylor 展开。这里不要求 $P_0 z$ 是原菱形的局域实向量。

证明如下。$P_0$ 与任一楔的模群和共轭对易，故保持该楔的 Tomita 实空间。对 $a\in\mathcal K_\mathbb R$，任何支在对楔中的实测试 $f$ 给出的 $\widehat f(p)a$ 属于对楔实空间，$\widehat f(p)=\int e^{ip\cdot x}f(x)\,dx$。这是标量半圈公式，在右楔以 $\Lambda_{s+i\theta}x$ 代换，$0<\theta<\pi$ 的虚部在未来锥，$\theta=\pi$ 得 $j$ 作用。分部积分给 $s$ 紧区间和闭半圈上的动量快速衰减，$\mu$ 在原点局部有限。投至有界推进谱带后用全纯唯一性，解除谱带得 Tomita 不动性，见[楔半圈][wedge]。其余楔由协变。对支在 $\overline B_R$ 外的小空间窗 $\alpha$，可取相反竖直楔分开它和 $Q_R$。趋于零时面的测试及时间导数给 $\widehat\alpha a$ 和 $iE\widehat\alpha a$，由快速空间衰减在 (1) 中收敛。因此
$$
   \Im\langle\widehat\alpha a,\psi\rangle
         =\Im\langle iE\widehat\alpha a,\psi\rangle=0 .
$$
在 Fourier 端按 $\psi(\mathbf p)\mapsto C\psi(-\mathbf p)$ 的实部和虚部分解，取实部作 $\widehat g$，虚部除 $E$ 作 $\widehat h$。由 Cauchy–Schwarz，两者分别有 $d^2\mathbf p/E$ 和 $E\,d^2\mathbf p$ 的平方范数上盖 $C\|z\|^2$，故均给温和分布。上两式分别说明 $h,g$ 在盘外为零。

取恒一于闭盘邻域的固定紧支光滑窗乘指数函数，即可对两份分布逐点求 Fourier 值。上述加权平方范数给所有固定阶导数在实动量上至多 $C_{R,k}(1+|\mathbf p|)^N\|z\|$ 的上盖，例如将测试的 Fourier 衰减界在单位球内外分别积分即可。对复动量紧集也有相应一致上盖，故沿射线解析。于是对任意固定 $l$，
$$
    \psi(E,E\omega)=\sum_{j=0}^{l}(iE)^j a_j(\omega)
           +O_{R,l}\big(E^{l+1}(1+E)^N\|z\|\big),                 \tag{3}
$$
$a_j$ 是 $\mathcal K_\mathbb R$ 值的球面多项式，范数至多 $C_{R,j}\|z\|$。若 $\psi\ne0$，必有最小 $m$ 使 $a_m$ 不恒零。对任何角弧 $I$，
$$
 \lim_{\delta\downarrow0} \delta^{-2m-1}
  \big\|\mathbf1_{\{0<E\le\delta,\ \omega\in I\}}P_0 z\big\|^2
       =\frac1{2(2m+1)}\int_I \|a_m(\omega)\|^2\,d\omega .           \tag{4}
$$
这给出在切线族上只用平移谱矩阵元判别 $m$ 及 $\|a_m(\omega_*)\|$ 的方法，后者对缩至 $\omega_*$ 的角弧求平均。无需先对各纤维选同一个小群基。

## 可选有限角谐

若 $P_0\ne0$，全平面实有界偶柱函数中有紧片支撑的中心化 $z$ 使 $P_0z\ne0$，由锐面识别与稠密性即可。可用可数实窗的余弦减均值。对空间旋转取正弦或余弦 Fourier 分量，仍是某个同心 $Q_R$ 内的实自伴元真空向量，且可使 $P_0 z\ne0$。固定此角频率，$z$ 至多含两个复旋转特征。故它的全物理平移谱测度 $\nu_z$ 对任意非负函数 $F$ 满足
$$
       \int F\,d\nu_z
        \le 2\int \frac1{2\pi}\int_0^{2\pi}
              F(E,\operatorname{Rot}_\theta\mathbf p)\,d\theta\,
                                                  d\nu_z(p).        \tag{5}
$$
这是两特征分量范数平方的和乘二，旋转平均恰消去不同特征间的交叉项。该式在任何旋转不变谱带仍成立。又由 [screen (5)][screen] 的偶低能界，$z$ 中心化且翻号偶，得
$$
      \nu_z([0,\delta])\le C_R\delta^{2p'}\|z\|^2,\qquad
              \int E^{-1/2}\,d\nu_z(p)<\infty,\quad p'>1.          \tag{6}
$$
前式限充分小的正 $\delta$，只按能量计。以下不需要把 $p'$ 与消失阶 $m$ 比较。

[energy]: ../../20261211-ising-kac-fold/modular/energy.md
[wedge]: ../../20261211-ising-kac-fold/modular/wedge.md
[net]: ../../20261211-ising-c4-08-even-spectrum/net.md
[screen]: ../../20261211-ising-c4-08-even-spectrum/screen.md
[lmr]: https://arxiv.org/pdf/1505.01759#page=21

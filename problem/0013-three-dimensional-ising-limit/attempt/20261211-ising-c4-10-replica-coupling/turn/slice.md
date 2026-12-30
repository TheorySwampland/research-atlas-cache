# 一片真面读数在单磁谱上的逐质量支撑

ising-max-10，Lacia。用 t16x [平楔半圈 (1)–(3)](../../20261211-ising-kac-fold/modular/wedge.md)、[实时间网](../../20261211-ising-kac-fold/modular/energy.md)、t16w [单磁谱 (1)](../../20261211-conformal-locality/light/scalar.md)、02 [全物理低质量 (1)](../../20261211-ising-c4-02-entropy/beam/global.md)、[平面恢复 (1)–(5)](../../20261211-ising-c4-02-entropy/beam/plane.md)（Git blob b5f69893、6df29cc1、5064b929、d9c7f350、27a7880f）和[外球 Gamma 权 (3)](gamma.md)（c23d6f02）所列候选输入。下列定位只说**给定读数投到单磁空间**的截面，不把任意这样的截面反推为局域乘法。

## 逐质量表

题定任一实际磁切线 $U$，$K_U(1)=1$。记 $A$ 为时间零真面上紧集 $D$ 内的磁场二次读数，$a(M,p)$ 为它的单磁谱投影。定义 $u_M$ 为关于空间动量 $p$ 的逆 Fourier，约定
$\widehat u(p)=\int e^{-ip\cdot y}u(y)d^2y$，磁点在 $y$ 时的振幅为 $e^{-ip\cdot y}$。则
$$
   \boxed{\quad
       \operatorname{supp}u_M\subset\operatorname{conv}D
                        \quad(d\rho_U\text{ 几乎处处}),\qquad
       \int |a(M,p)|^2\frac{d^2p\,d\rho_U(M)}
                            {\sqrt{M^2+|p|^2}}\le\|A\|^2 .
     \quad}                                                         \tag{1}
$$
后式为正交投影；对每份有界质量段及几乎所有固定质量，第一式以分布为义。以下取双线性期望。实读数时 $a(M,-p)=\overline{a(M,p)}$，由时间反演；复读数按实、虚分开。支撑只需要半面上的局部性。

具体地，取含 $D$ 且有正余量的开半面及其平楔。实 $A$ 的向量满足该楔的实半圈关系，先截断再用闭性。单磁投影后再乘任意实有界的紧质量窗仍有这份关系，因磁投影与 Poincaré 表示及几何模共轭可交换，质量为 Lorentz 不变量。对相反半面的实光滑紧窗 $\phi$，实时间 $t$ 在零附近时，$\phi$ 的磁波属于相反实空间。故上述两腿的内积虚部为零。也可直接在两份相反的半圈关系中对移正算子，得到此配对等于其复共轭。

对配对在 $t=0$ 求一次导数，测试腿的 $i\sqrt{M^2+|p|^2}$ 正好抵消谱分母。因质量已截且 $\phi$ 快降可求导。因此 $u_M(\phi)$ 乘任何上述质量窗后的积分都为零。用可数的质量截断、半面和稠密测试即可得 (1)。此步使用自由标量波的投影与平楔，不要求完整菱形的单磁投影约化真实菱形模群。

## 不同半径的实际配对

取另一份长度单位 $X$，$U=X_\ell$。在 $X$ 中取平面片
$x(y)=t e_0+\ell y$，$y\in D$，将 $A$ 理解为片上按 $U$ 归一的同一读数。设 $x(D)$ 在半径 $R$ 开球内，与球面留正距。$Y$ 为 $j$ 阶球谐，$H_Y$ 为对应的实心齐次多项式，$X_{R,Y}$ 如外球稿。定义
$$
       I_j(z)=\sum_{k=0}^\infty
                \frac{(z^2/4)^k}{k!\,(j+3/2)_k},\qquad
           V_j(z)=E\exp(-z^2/(4G_{j+1/2})) .
$$
$G$ 为率一的 Gamma 变量。则
$$
  \boxed{\begin{aligned}
      E[A X_{R,Y}]={}&
       \frac{8\pi^2 R^{-j-1}}{(2j+1)g_X(\ell)}
            \int V_j(Rm)\\
       &\qquad\cdot
              u_{\ell m}\big(H_Y(x(y)) I_j(m|x(y)|)\big)\,d\rho_X(m).
  \end{aligned}}                                                     \tag{2}
$$
在分布作用前先乘 $x(\operatorname{conv} D)$ 上为一、仍在开球内的光滑截断。下面给直接证明及积分界。

对球面上一点 $z$，先取 $z_0\ne t$。真面半群和单磁投影在局部单位给
$$
     E[A X(z)]=\frac{2\pi}{g_X(\ell)}\int
           u_{\ell m}\left(\frac{e^{-m|z-x(y)|}}{|z-x(y)|}\right)
                                                \,d\rho_X(m).
$$
确实二维逆变换用 $e^{-|z_0-t|E}/E$，两侧给同一个正高度，换单位
$d\rho_U(M)$ 为 $d\rho_X(m)$ 在 $M=\ell m$ 的推前除以 $\ell K_X(\ell)$。借 (1)，只须在 $D$ 的凸包近旁测试。于是对 $z_0\to t$ 亦无奇点；每阶测试范数至多为质量多项式乘共同的指数下降。用 (1) 的 Cauchy 和磁质量增长即可交换积分。左边也可先将球面读数按 $|z_0-t|>\epsilon$ 截断，余下在二次空间中趋零。

对 $|x|<R$，
$$
   \int_{S^2}Y(\omega)\frac{e^{-m|R\omega-x|}}{|R\omega-x|}
                 \,d\omega
             =\frac{4\pi}{2j+1}R^{-j-1}V_j(Rm)H_Y(x)I_j(m|x|).
                                                                    \tag{3}
$$
由旋转，结果只含该角阶。径向方程在源以外为
$u''+2u'/s-j(j+1)u/s^2=m^2u$。两份解为 $s^j I_j(ms)$ 和 $s^{-j-1}V_j(ms)$，由级数与 Gamma 积分分部验证，分别在零正则、在无穷衰减。Wronskian 乘 $s^2$ 是 $-(2j+1)$，由小端得，$z V_j'(z)\to0$ 可由支配收敛。源面通量跳量为 $-4\pi$，故有 (3)，代入即得 (2)。这也与 t13y [两球 (1)–(2)](https://github.com/ACACIA0047/research-task/blob/main/task/research-swarm/ising/review/uniqueness/radius.md) 的常数相符。

## 两个正权

有 $I_j(z)V_j(z)\le1$。事实上上面的内解在 $s=1$ 的对数导数至少为 $j$，外解至多为 $-j-1$，应用 Wronskian 即得。又对 $u\ge1$ 有
$$
     \frac{V_j(u z)}{V_j(z)}
        \le C\exp\left[-c\min\left(
                   \frac{(u^2-1)z^2}{n+z},\sqrt{u^2-1}\,z\right)\right],
                       \qquad n=j+1 .                              \tag{4}
$$
同外球稿 (5) 的 Gamma 尾比较，给 $G$ 以 $e^{-z^2/(4G)}$ 重加权，$G\ge L(n+z)$ 的尾至多 $C e^{-cL(n+z)}$。在 $G\le L_0(n+z)$ 直接估，大段用 $G+(u^2-1)z^2/G\ge2\sqrt{u^2-1}\,z$。另一方面 $z\le C_0\sqrt n$ 时 $V_j(z)\ge c_{C_0}>0$，由 $G\ge c n$ 保持正概率。对 $0\le u\le1$，关于 $u$ 求导还可用
$$
             |\partial_u^k I_j(z\sqrt u)|
                  \le (z^2/(4n))^k I_j(z\sqrt u)
                     \qquad(k=0,1,\ldots),                         \tag{5}
$$
由系数逐项非负及升阶乘给出。

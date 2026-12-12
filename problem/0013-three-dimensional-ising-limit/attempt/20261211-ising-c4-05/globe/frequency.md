# 在质量上截掉高频，保留整个外侧缺陷

Lacia，ising-05。取任意一枚实际切线，采用 07 端[半空间谱 (1)–(4)](../../20261211-ising-c4-07-radial-comparison/metric/halfspace.md)及 03 端[逆质量波 (1)–(2)](../../20261211-ising-c4-03-even-channel/wave.md)的候选输入，特别是 08 端[实时间应力 (2)](../../20261211-ising-c4-08-even-spectrum/operator.md)的真空局域性。不假设尺度律。末段另给两片构形不依赖实时间应力的证明。

## 实时间与真面

用 03 端记号，$A$ 是时间能量，$M^2=A^2-|P|^2$，$\ell=M^{-2}\Theta$ 为逆质量平方的应力迹真空波。记
$$
 Z_b(s,x)=\langle b,e^{isA}\Theta(x)\rangle,\qquad
 L_b(s,x)=\langle b,e^{isA}\ell(x)\rangle .
$$
内积第二槽线性。设在时空开集 $O$ 中，$Z_b$ 对实子空间 $\mathcal V$ 的所有 $b$ 为实分布。$K\Subset O$ 紧，则有 $a>0$，使对每个实偶 $g\in C_c^\infty(-a,a)$ 及
$$
             \chi(m)=\int g(t)\cos(tm)\,dt
$$
有
$$
 \boxed{\quad
  \Im\langle b,e^{isA}\chi(M)\ell(x)\rangle
            =\chi(0)\Im L_b(s,x),\qquad b\in\mathcal V .
       \quad}                                                        \tag{1}
$$
这是 $K$ 的一个开邻域上的分布等式。两边取虚部前的差在该域为实解析函数，各阶导数有 $C^{k+1}k!\|g\|_1\|b\|$ 上盖。$a$ 与 $C$ 可按 $K,O$ 选择，对实际切线一致。特别地 $\chi(0)=1$ 时，03 端的两份初值满足
$$
 \begin{aligned}
 u_b^j(f)&=\Im\langle b,(iA)^j\chi(M)\ell(f)\rangle ,\\
 |u_b^j(f)|&\le C\|b\|\|f\|_{H^{j-1/2}},\qquad j=0,1 ,
 \end{aligned}                                                       \tag{2}
$$
$K$ 包含 $\{0\}\times\operatorname{supp} f$，$f$ 为实紧支光滑面窗。第二行固定一枚这样的 $g$。

在[真面外导数](../../20261211-conformal-locality/shellflux/boundary.md)的构形中，可取任意面上紧集 $K_0$，$D$ 距 $K_0$ 严格为正，$\mathcal V=L^2_{\mathbb R}(\xi_D)$。由 03 端 (2) 及其上游，有含 $K=\{0\}\times K_0$ 的 $O$。对 $\chi(0)=1$ 与支在 $K_0$ 的面窗，
$$
 \boxed{\qquad
 w_D(f)=-P_D A\chi(M)\ell(f),\qquad
 q_D(f)=P_D\chi(M)\ell(f)+R_D(f) .
 \qquad}                                                            \tag{3}
$$
$R_D(x)$ 为局部 $L^2(\xi_D)$ 值实解析函数。因而
$$
        \|w_D(f)\|_2\le C\|f\|_{H^{1/2}},\qquad
        \|q_D(f)\|_2\le C\|f\|_{H^{-1/2}} .                         \tag{4}
$$
相较 03 端的 $3/4,-1/4$，这里截的是质量本身，允许的质量宽度与切向频率无关。$D$ 可无界，也可围住 $K_0$。$g$ 可有符号。

## 从实边值得到一致解析半径

在 $K$ 的一个邻域内，
$$
   |\partial^\nu Z_b|\le C^{|\nu|+1}|\nu|!\,\|b\| .                \tag{5}
$$
给出截断证明。取固定紧集 $K\Subset U\Subset O$。对每个 $n\ge1$ 取实截断 $\lambda_n$，等于一于 $U$，支在 $O$ 的固定紧子集，有
$$
 \|\partial^\nu\lambda_n\|_1\le C(Cn)^{|\nu|},\qquad |\nu|\le n .
$$
可用稍大开集的指标同 $n$ 份半径 $c/n$ 的光滑概率窗卷积，每份至多一次求导。在整条实频轴上
$|\widehat\lambda_n(q)|\le C(Cn)^n(1+|q|)^{-n}$。若 $\omega\le0$，则 $(\omega,p)$ 距谱点 $(E,k)$ 至少 $c(|\omega|+|p|+E)$，这里 $E=\sqrt{m^2+|k|^2}$。因而按谱表示，
$$
 \begin{aligned}
 |\widehat{\lambda_n Z_b}(\omega,p)|
 &\le \|b\|\left(\int
    |\widehat\lambda_n(\omega-E,p-k)|^2
       \frac{m^4\,d\rho_0(m)}{2E}\frac{d^2k}{(2\pi)^2}\right)^{1/2} \\
 &\le C(Cn)^n\|b\|(1+|\omega|+|p|)^{-n+4}\qquad(n\ge4) .
 \end{aligned}
$$
动量号可一并翻转。最后一步用 $\rho_0([0,L])\le CL$，故 $E\le L$ 的谱体积至多 $CL^6$。$\lambda_n Z_b$ 为实，另一半频率也有同界。取 $n=|\nu|+8$，Fourier 反演和 $n^n\le e^n n!$ 给 (5)。

该实解析芽向 $\Im s>0$ 的延拓正是原谱表达。确实，在小盒内先对 $x$ 以任意紧支窗测试。取 $E>1$ 部分乘 $(iE)^{-5}$，给出闭上半平面连续、内部全纯的函数，低频部分另取整函数原函数。其边界的五阶分布导数是实解析函数，故边界本身解析。减去该芽的复延拓后，差函数连续、在边界区间为零，由反射及唯一性为零。求回五次导数即得所求。对任意空间测试成立，且 $\Im s>0$ 时谱本身给空间解析性，因而也有逐点等式。

## 对质量乘子作局部级数

写 $\mathcal D=-\partial_s^2+\Delta_x$，则 $\mathcal D$ 的谱乘子为 $M^2$。置
$$
 c_j=\frac{(-1)^j}{(2j+2)!}\int g(t)t^{2j+2}\,dt,\qquad
 \frac{\chi(0)-\chi(m)}{m^2}=\sum_{j\ge0}c_j m^{2j}.
$$
将 (5) 的复邻域缩小一个固定比例，取 $a$ 远小于缩小后保留的解析半径。此时
$$
 \chi(0)L_b(s,x)-\langle b,e^{isA}\chi(M)\ell(x)\rangle
                 =\sum_{j\ge0} c_j\mathcal D^j Z_b(s,x)             \tag{6}
$$
在该邻域与 $\Im s>0$ 的交内成立。右边由 Cauchy 估计正规收敛，和的上盖为 $C\|b\|\|g\|_1$。等式先在 $\Im s>a$ 的非空小片用谱验证，绝对级数多付至多 $C_a\|g\|_1 e^{am}$，由 $e^{-E\Im s}$ 支付。再沿虚时间降到任意小正高度，最后取分布边值。右边在实点为实，得到 (1)。这一步没有在无阻尼真空向量上求和。

乘过 $\chi(M)$ 后，在空间测试上可对实时间任意次微分取值于 Hilbert 空间。因此 (1) 直接给 (2) 第一行。若 $b$ 是实面读数，$Z_b(s,x)$ 在实时间翻号时取共轭，故 (6) 右边在零附近为实偶函数。取 $s=ih$ 后在 $h=0$ 的一阶导数为零。投到 $D$ 的范数上结论仍成立，因为全部解析估计对 $\|b\|\le1$ 一致。取值、取单侧导数给 (3)，$R_D$ 对应 (6) 右边在 $s=0$ 的值。

## 频率估计

按 07 的谱范数元，$j=0,1$ 时有
$$
 \|A^j\chi(M)\ell(f)\|^2=
 \frac12\int\frac{d^2p}{(2\pi)^2}|\widehat f(p)|^2
             \int E^{2j-1}|\chi(m)|^2 d\rho_0(m) .
$$
$|p|\ge1$ 时内积分至多 $C(1+|p|)^{2j-1}$。$0<|p|<1$ 时至多 $C(1+|\log|p||)$，用 $m\le |p|$、$|p|<m\le1$ 的二幂分层和远尾即可。小频率上 $|\widehat f(p)|\le C_{K_0}\|f\|_{H^{-1/2}}$，只需给空间指数乘一枚固定紧支截断再用对偶。故得 (2)。对 $R_D(f)$ 在支撑外乘同类截断，解析上盖给任意 $k$ 的 $C_k\|f\|_{H^{-k}}$ 界，得 (4)。

## 两片之间的纯欧氏证明

若只需[窄条测试](../../20261211-conformal-locality/shellflux/strip.md)的几何，可以不用 08 的实时间应力。设 $D$ 是两个有界片 $D_-,D_+$ 之并，按面内一方向投影，依次 $D_-,K_0,D_+$ 严格分离。先证
$$
        (x,h)\longmapsto E[\Theta(x,h)\mid \xi_D]
$$
在 $K_0\times\{0\}$ 邻域有 $L^2$ 值实解析延拓。取三条线性无关的三维方向，均足够接近上述方向，使三组投影仍有共同余量。按[点插入 (2)](../../20261211-conformal-locality/local/point.md)，用一枚足够小的球壳有界代表 $Z$ 代中间点，随中心平移。

固定一方向为时间。两端分别投到内侧的固定分隔面，映射记为 $R_-,R_+$。它们是 Hilbert–Schmidt 算子，因为有界片与隔正距整面的联合密度相对于边际积有界，见[实场端表](../../20261211-tangent-uniqueness/box/posterior.md)及[面分隔](../../20261211-tangent-uniqueness/fk/sharp.md)。再在 $Z$ 两侧各取一张随它平移的面。两面函数夹着 $Z$ 的期望所给算子 $B_Z$，由 Cauchy 有 $\|B_Z\|\le\|Z\|_\infty$。用面分隔，沿该方向平移中间点 $t$ 的配对核对两端独立边际积为
$$
             R_-^* e^{-(d_-+t)A_n} B_Z e^{-(d_+-t)A_n} R_+ ,
$$
其中 $d_\pm$ 有共同正下界，$A_n$ 为该方向时间能量。实参数时先对乘积测试成立。此式在 $|\Re t|<\min(d_-,d_+)$ 全纯，且在更小条带内有一致迹范数界。其核因而在边际积二次空间内全纯。两端联合密度有正下界，除以该固定密度后在真实二次空间中亦全纯。对三方向分别作此论证，再按[分离核的 Chebyshev 论证](../../20261211-conformal-locality/stress/kernel.md)得联合解析性。反射原平面使其关于 $h$ 为偶。

于是直接令 $s=ih$，在正高度用 (6) 及同一正规收敛与延拓，得 (3)–(4)。这里迹范数界只用于局部 $\Theta$ 插入及 (6) 的解析余项，未对 $w_D$ 声称迹范数界。

**余量。** [窄条下界](../../20261211-conformal-locality/shellflux/strip.md)为 $N^{3/2-2\beta}$。因 $\beta>1/2$，(4) 仍差 $2\beta-1$ 次幂，未排除内段缺陷。

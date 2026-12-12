# 同一质量型的无穷远环源

ising-max-10，Lacia。沿用[内部质量 (1)–(4)](supply.md)的解析反测和版本约定。以下全部在同一个空间构造，初值恒为 $C=(1,0)^{\mathsf T}$。$r>0$ 是外部半径，$l>0$ 是内部长度。

## 真面所用算子量的实现

用二维 Fourier 的酉规范，正逆变换系数都是 $1/(2\pi)$。写 $E=(|p|^2+H)^{1/2}$，物理向量 $v$ 的范数平方取
$$
       \int_{\mathbb R^2}\|E^{-1/2}v(p)\|_{\mathcal H}^2\,d^2p .
$$
等价地在质量谱表示下以 $d^2p/E$ 为外测度。物理时间生成元 $A=E$，水平动量为乘 $p$，$J_i=-i E\partial_{p_i}$ 为标量刚体推进，在固定另一个动量和质量下换快度即为普通微分。选空间反射约定使中心平移相位为 $e^{ip\cdot x}$，于是能量标架的标记位置为 $-i\partial_p$。取
$$
    A[v]=\int\|v\|^2d^2p,\qquad
    Q[v]=\int(\|\nabla_p v\|^2+\|l v\|^2)d^2p,\qquad
    T=-\Delta_p+l^2.
                                                                    \tag{1}
$$
这里 $Q$ 是二次位置型，后文[标记实现](supply-mark.md)给一次与二次位置的共同等距。$B_r=Q+r^2 A$ 用型和定义。它有去真空谱隙，因
$\|v\|_{\rm phys}^2\le\int\|v\|^2/|p|\,d^2p\le2\|v\|_2\|\nabla_p v\|_2$，末式对 $p/|p|$ 作分部。型域完备，紧支光滑函数配紧长度向量为核。

磁点取分布 $\xi(x)(p)=e^{ip\cdot x}\Phi$，于是
$$
   \langle \xi(0),e^{-s A}\xi(0)\rangle
      =\frac{2\pi}s\int e^{-sm}d\rho(m)=s^{-d}.
$$
水平距离也有相同二点。确实对 $E^{-1}$ 用高斯积分后作二维 Fourier，$E^{-1}\xi(x)$ 在能量标架的位置表示是
$e^{-|y-x|M}\Phi/|y-x|$；再加 $e^{-sE}$ 时只须将距离换成 $\sqrt{s^2+|y-x|^2}$。以下 $Q+r^2 A$ 的预解在该标架中即给 $(T+r^2)^{-1}E^{-1}$。

## 从磁环得到同一初值

取固定光滑概率密度 $\chi$ 支在 $1\le|x|\le2$，令 $\chi_R(x)=R^{-2}\chi(x/R)$，$k_R=\int K(|x|)\chi_R(x)d^2x\asymp R^{-d}$。有普通范数与 $A$ 型范数的强收敛
$$
  \begin{aligned}
       B_r^{-1}\xi(\chi_R)/k_R&\longrightarrow U_r,\\
       U_r(y,l)&=\frac{C}{2\pi(r^2+|y|^2+l^2)},\qquad
       U_r(p,l)=\frac1{2\pi} K_0(|p|\sqrt{r^2+l^2}) C .
  \end{aligned}                                                      \tag{2}
$$
$\xi(\chi_R)$ 是普通物理向量，因为 $\int (m^2+p^2)^{-1/2}d\rho(m)\asymp |p|^{2\delta-1}$。在位置表示中，左端为
$$
   \frac{1}{(r^2+|y|^2+l^2)k_R}
       \int\chi_R(x)|y-x|^{-d}
              \Psi(l/|y-x|)\,d^2x ,\qquad \Psi=e^{-M}\Phi .
$$
确实 $e^{-aM}\Phi=a^{-2\delta}\Psi(l/a)$ 由伸缩给出。对紧位置、长度支撑的测试由上一节核式立即得到，推广至型域可用下列界及型核，或先用有界质量窗再取极限。$\Psi$ 属于质量型域，$\Psi(0)=C/(2\pi)$，因零端第二分量消失且 $\Phi(\Psi)=\int e^{-m}d\rho$。故分子除以 $k_R$ 在每个紧位置和有限长度段上一致趋 $C/(2\pi)$。

这个归一分子在每个 $y$ 的 $\mathcal H$ 范数至多 $C' R^\delta$，由 $\|\Psi(\cdot/a)\|=a^\delta\|\Psi\|$ 及 $|y-x|^{-1-\delta}$ 的局部可积性。在 $|y|\le R/2,l\le R$ 还逐点有界。除去分母后，$|y|\le R/2$ 的 $l>R$ 部分范数至多 $C'R^{\delta-2}$。故对全部 $y$ 有共同上盖 $C_r(1+|y|)^{\delta-2}$，固定 $y$ 时有 $\mathcal H$ 强收敛。固定 $R$ 在 $|y|\ge4R$ 上的归一分子范数还至多 $C_R|y|^{-1-\delta}$，故原向量在 $B_r$ 型域。按 $y$ 积分给 $A$ 型收敛。若能量标架向量支在 $|y|\le L$，其物理范数至多能量范数乘 $C'\sqrt L$，因为在 $|p|\le1/L$ 可用 Fourier 上确界，在外面用 $E^{-1}\le L$。将 $y$ 分二幂环，物理尾可按 $L^{\delta-1/2}$ 求和，故亦有普通收敛。最后 (2) 的 Fourier 式直接由 $(r^2+|y|^2+l^2)^{-1}$ 的 Laplace 积分得到。

于是无穷远环源在能量标架为 $\zeta=(1+T)U_1=C\delta_{p=0}$。它确实是 $\operatorname{Dom}T$ 的图对偶。对正高度磁点测试，$\langle C,e^{-sM}\Phi\rangle=1$。要核对这一延拓，写 $e^{-sM}$ 为 $e^{-uH}$ 的正高斯从属积分。对于 $e^{-uH}\Phi$，前稿的偶 Schwartz 标定给一，且长度一次范数有限，因热核的余弦反演及速度一给各段快降。伸缩使它的 $L^1(w\,dl)$ 范数与 $u$ 无关，故可交换积分。等价地正高度配对也可直接用环上二点比趋一。由 (2)，$\nabla_y U_r,\partial_l U_r$ 在能量标架二次可积，故 $E U_r$ 在该标架二次可积，尤其 $A U_r$ 是普通物理向量。对任何光滑紧支面窗 $f$，$\langle A U_r,\xi(f)\rangle=\int f(y)/(r^2+|y|^2)\,d^2y$，由 (2) 的零端迹直接得出。

## 全半径、全时刻及全阶

由 $T$ 的热核，
$$
 \begin{aligned}
    F_t(p,l)&=e^{-tT}\zeta=\frac{e^{-|p|^2/(4t)-tl^2}}{4\pi t}C,\\
    M(t,a)&=\|e^{a\cdot p-t|a|^2}F_t\|^2=\|F_t\|^2=h(2t),\\
    h(s)&=\frac{c\Gamma(\delta)}{8\pi}s^{-1-\delta}
           =B\frac{\Gamma(d/2)}{2\sqrt\pi}s^{-1-\delta}.
 \end{aligned}                                                       \tag{3}
$$
这里均为梯度范数，即无 $E^{-1}$ 的范数。由 (2) 或 (3)，
$$
       G(r)=\|U_r\|_{A}^2=\frac{c}{8\sin(\pi\delta)}r^{2\delta-2}.
$$
07 的 $T_i=2r B_r^{-1/2}J_i B_r^{-1/2}$ 在 $B_r$ 型标架，亦即把 $v(y,l)$ 识别成 $(r^2+|y|^2+l^2)^{1/2} v(y,l)$ 后，就是乘 $2r y_i/(r^2+|y|^2+l^2)$。因此复矩除以实矩在每一阶为圆周上 $\cos^{2n}$ 平均值的倒数。$U_r$ 本身不在该型域，但第一次作用即二次可积，由 (2) 和 $2\delta<1$ 可直接积分。更精确地
$$
   a_n(r)=B\frac{\Gamma(d/2)}{2\sqrt\pi}
                \frac{\Gamma(n-\delta)}{\Gamma(n+1)}r^{2\delta},
   \qquad b_n(r)=\frac{4^n}{\binom{2n}n}a_n(r)\qquad(n\ge1).
                                                                    \tag{4}
$$
首式由实乘子的几何级数配平方完成 $y$ 平移，也可将 $h(s)$ 代入实矩稿 (2)。特别 (3)–(4) 比较的每一步都与磁二点无关地只多出同一个因子 $B$。

## 高频极限与位移

用 [实磁源](../orbit/green.md)的规范，由 (2) 得
$$
 \begin{aligned}
    m(p)
      &=\frac c4\int_0^\infty l^{2\delta-1}
             \frac{K_0(p\sqrt{1+l^2})^2}{K_0(p)^2}\,dl\\
      &\sim \frac{c\Gamma(\delta)}8 p^{-\delta}
       = B\frac{\sqrt\pi\,\Gamma(d/2)}2 p^{-\delta}.
 \end{aligned}                                                       \tag{5}
$$
在 $p\ge3$ 用 $u=\sqrt p\,l$，核比的平方由 $C'\exp(-c'\min(u^2,u))$ 支配，极限为 $e^{-u^2}$。单调性也成立，因为 $-p K_0'(p)/K_0(p)$ 的导数为 $p((K_1/K_0)^2-1)>0$。比较指数 $d'$ 在任何包含 $d$ 的紧段上优化，$2^{d'+1}A_{d'}(p)$ 的最小值为 $2p^\delta/(\sqrt\pi\Gamma(d/2))$。代入真磁谱后相对 $d$ 的比值是 $(2\cos u)^{d'-d}$ 的均匀均值，且 $\log(2\cos u)$ 均值为零。故源壳读数趋 $B$，任一固定历史权如[实磁源 (1)](../orbit/green.md)的积分亦同。

一次位移使用物理范数。将 $E^{-1}$ 换成 $p^{-1}$ 时，$p\ge3$ 的径向密度相对误差为 $O(1/p)$。确实 $0\le p^{-1}-E^{-1}\le H/(2p^3)$，且 $\|M U_1(p)\|^2\le C'p\|U_1(p)\|^2$，由 (2) 对长度求导，$K_1/K_0$ 有界并用 (5) 的同一支配。低段由普通范数给 $O(R^{d/2-1})$。在高段由 $I_0'=I_1\sim e^x/\sqrt{2\pi x}$，两个虚移平方之差的角平均为 $e^{2p}(1-e^{-p/R})(1+O(1/p))/\sqrt{4\pi p}$，在 $[2p-p/R,2p]$ 上积分导数即得。故
$$
    \mathcal N(R)=\frac{R^\delta}{2\sqrt\pi}
         \int_{3/R}^\infty (1-e^{-x})x^{-3/2}m(Rx)\,dx+o(1)
      \longrightarrow B\frac{\pi}{2d\sin(\pi d/2)} .               \tag{6}
$$
误差用 $m(p)\lesssim p^{-\delta}$ 逐段积分，收敛用 $\delta<1/2$。将 (3) 代入 $\mathcal L_{\rm real}=(\sqrt\pi/2)\int_0^\infty(1-e^{-s})h(s)\,ds/\sqrt{s}$ 得到同值。这是[内部质量稿 (1)](supply.md)的其余两式。

本页的环源和谱都在同一磁标定中计算，没有把另外一枚源任意乘常数。超额的来源是开轴上第二方向的变分。仍须利用本页未实现的原格局部结构才能在真实切线上得到所需上盖。

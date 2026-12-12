# 真面梯度的二阶差与谱界

**第二批，条件推导。** 用[偏移扣除 (1)–(4)](compensate.md)的输入和 t16x [真面磁谱 (2)](../../20261211-ising-kac-fold/generator/spectrum.md)。固定任一实际切线 $X$，仍取 $g(r)^2=K_X(r)$，$g(1)=1$，滑动幂 $1/2<\alpha\le\beta<3/4$。$M_1,M=M_2$ 均用固定参考 $H$。下述 $L$ 从确定的面窗到 $\mathcal E=L^2(\pi M)$，不表示法向通量 $L_a$。先用光滑紧支面窗。

## 扣去两项的展开

令 $h=x-y$，$\delta_h f(y)=f(y+h)-f(y)$，定义
$$
 \begin{aligned}
 L f(y)&=\int\big(\delta_h f(y)-h\cdot\nabla f(y)\big)
                                      k(y,x) M_1(dx),\\
 B_i f(y)&=-\int h_i\,\delta_h f(y)\, k(y,x) M_1(dx).
 \end{aligned}
$$
第二行同[偏移扣除稿](compensate.md)。两式即使把积分取绝对值仍属 $\mathcal E$。对 $u_t(f)=P_t\xi(f)$，$B_t^x(y)=b_{X(x,t)}(y)$，记
$$
          b_t(y)=\int B_t^x(y)\,d^2x,\qquad
          j_{i,t}(y)=-\frac1{2t}\int h_i B_t^x(y)\,d^2x .
$$
在 $\mathcal E$ 中有
$$
 \boxed{\quad
 D u_t(f)=f b_t-2t j_t\cdot\nabla f+2t L f+o_f(t).
 \quad}\tag{1}
$$
此外
$$
                B_i f=Y_i L f-L(x_i f).                           \tag{2}
$$
因此 $L f$ 在位置乘子 $Y_i$ 的域中。第二次位置交换差先按配对使用。对有界正高度紧支读数 $G$，
$$
 \boxed{\quad
   \langle u_G,V(f)\rangle
       =\sum_i\big(\langle Y_i D u_G,B_i f\rangle
                        -\langle D u_G,B_i(x_i f)\rangle\big).
 \quad}\tag{3}
$$
这里及后文有复数时第一槽取共轭。

确实，按偏移扣除稿 (2) 的证明，在 $d\le|h|\le2d$、$d\ge t$ 的档内，将 $k M_1$ 替为 $B_t^x(y)d^2x/(2t)$ 时，$L$ 的绝对积分有二次上盖
$$
 C d^{-1/2}g(d)
       \min\{d^2\|\nabla^2 f\|_2,\ 2\|f\|_2+2d\|\nabla f\|_2\}.
 \tag{4}
$$
只需在该稿使用的[单档一阶距估计 (2)](../../20261211-ising-kac-fold/generator/offset.md)中，把两份权各除以 $|h|$，对窗用面积二次范数的一阶 Taylor 余项界。中心盘 $|h|\le Ct$ 也有 (4) 的第一种上盖，取 $d=t$，因为 $|h|^2/|h|\le Ct$。因此两端一致可和。固定分离档的强收敛照偏移扣除稿 (1)，可先用光滑分割。$f b_t$ 的局部存在性也可在 $D u_t(f)$ 中减掉两项含 $h$ 的积分得到，非负窗逐片取一即可。这证明 (1)。直接相减得到 (2)。为证 (3)，在有限 $t$ 用
$$
 E_{i,t}(f)(y)=-\int h_i f(x) B_t^x(y)\frac{d^2x}{2t}.
$$
则 (3) 右边以 $E_{i,t}$ 代 $B_i$ 正好给 $L_{|y-x|^2}u_t^x/(2t)$ 的 $f$ 积分配对。截断可撤，由 $Y_i D u_G\in\mathcal E$ 和绝对一阶距估计。两处 $f j_{i,t}$ 严格抵消，故用[扣除 (1)](compensate.md)与[逐槽强入口 (1)](../../20261211-ising-kac-fold/generator/strong.md)即得 (3)。此步未单独对 $Y_i B_i f$ 取二次范数。

## 连续的谱密度

存在连续径向函数 $\sigma_X$，满足
$$
 \boxed{\quad
   \|L f\|_{\mathcal E}^2
     =\int |\widehat f(p)|^2\sigma_X(p)\frac{d^2p}{(2\pi)^2},
   \qquad \sigma_X(p)\asymp |p| g(1/|p|)^2\asymp |p|^3 c_X(p)
                           \quad(p\ne0).
 \quad}\tag{5}
$$
$c_X$ 为真面磁谱，常数对全部切线一致。另有
$$
         \sum_i\|B_i f\|_{\mathcal E}^2
           \le C\int |\widehat f(p)|^2 |p| c_X(p)\frac{d^2p}{(2\pi)^2}.
 \tag{6}
$$

对 $p\in\mathbb R^2$，令
$$
 \ell_p(y)=\int(e^{ip\cdot h}-1-ip\cdot h)k(y,x)M_1(dx),\qquad
 \sigma_X(p)\,d^2 y= E[|\ell_p(y)|^2 M(dy)] .
$$
说明右式的单位与存在性。先对 $h$ 作固定分离环带的光滑截断。换参考时 $M_1(dx)$ 乘 $q(x)$，$k$ 除以 $q(x)q(y)$，$M(dy)$ 乘 $q(y)^2$，其中 $q=b_{H'}$。故乘积不变。水平平移和转动遂给常数密度及径向性。也可先在 $B_t^x/(2t)$ 的有限高度用[偏移 (2)](../../20261211-ising-kac-fold/generator/offset.md)，再取固定分离档极限。在档宽为 $d$ 的二幂环上，即使取绝对积分，其均方密度平方根也至多
$$
         C d^{-1/2}g(d)
                     \min\{(|p|d)^2,\ |p|d\} .                    \tag{7}
$$
用单档一阶距估计除以 $d$ 即可。对 $p$ 的一次导数亦可逐档估计，上盖为 $C\sqrt d\,g(d)\min\{|p|d,1\}$。因此 $\ell_p$ 是关于 $p$ 的连续可微向量，空间取 $\mathcal E$ 限在任一固定紧片，$i\partial_{p_i}\ell_p$ 对应 $B_i$。在 $d=1/|p|$ 处分开求和，得 (5)–(6) 所需的上盖。确实小档分别按 $d^{3/2-\beta}$、$d^{3/2-\beta}$ 求和，大档均用 $d^{1/2-\alpha}$。零点两种向量都取零。

更确切地，极化后
$$
        E[\overline{\ell_p(y)}\ell_q(y)M(dy)]=G(p,q)\,d^2y
$$
仍为常数密度，$G$ 是连续的正半定核。可用任一面积一的单位片上的 $\ell_p$ 作为共同 Hilbert 空间中的 Gram 向量。按 Fourier 反演，在每个有界片内 $L f(y)$ 为 $e^{ip\cdot y}\widehat f(p)\ell_p(y)$ 的动量积分。逐档交换用绝对积分界 (7)，再按可和上盖去截断。故 $E[|Lf(y)|^2 M(dy)]$ 的密度是上述共同 Hilbert 空间中 $p\mapsto\widehat f(p)\ell_p$ 的逆变换在 $y$ 处的范数平方。先对紧片积分并用 $G(p,q)$ 的表达即可，不需固定一点的条件测度。全平面 Plancherel 给 (5) 首式，导数向量同理给 (6)。这些式子也给 Schwartz 窗的连续延拓。

## 正下界

在单位动量 $p=e_1$，取 $y$ 在原点附近一个小方片 $U$，$x$ 在 $(2,0)$ 附近另一个小方片 $V$。有 $1-\cos(p\cdot h)\ge c>0$。其它位置上该因子也非负。按[两点核 (4)](../energy/kernel.md)后的分离下盖，
$$
     -\operatorname{Re}\ell_{e_1}(y)
                  \ge c M_1(V)\quad(y\in U).
$$
所以 $\sigma_X(e_1)|U|\ge c E[M(U)M_1(V)^2]\ge c'>0$，最后用 [03 小片负矩 (1)](../../20261211-ising-c4-03-even-channel/mass.md)在统一固定几何下给两份质量以共同高概率下盖。不要求独立。

置 $X_{[d]}(z)=X(dz)/g(d)$。由[偏移稿单环的尺度计算](../../20261211-ising-kac-fold/generator/offset.md#一个位置环带)，
$$
                  \sigma_X(p)=d^{-1}g(d)^2\sigma_{X_{[d]}}(dp).
$$
确实先在固定分离档和有限高度下计算，$B_t^x B_t^{x'} M$ 的平均面积密度乘 $d^{-3}g(d)^2$，两份 $x$ 面积乘 $d^4$，分母 $(2t)^2$ 再给 $d^{-2}$。送 $t$ 趋零并求和，得到此式。取 $d=1/|p|$ 即得 (5) 的下界。

(5) 是全部联合向量的估计。由 (3) 到[常数平均谱 (1)](white.md)还有两次位置交换差、散度及非磁投影。只凭这里的正下界无法决定投影后是否为零。

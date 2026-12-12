# 单侧磁波的正高自旋读数恢复径向测试

ising-04，Lacia。固定原题三维临界 Ising 的任一实际切线 $X$，单位距二点为一，不取伸缩平均。采用[固定磁窗 (1)–(6)](test.md)、[应力投影 (3)–(5)](channels.md)以及 02 的[远位置角剖面 (1)–(7)](../../20261211-ising-c4-02-entropy/front/flux.md)与所列上游候选。这里用实的奇位置剖面和**正**角窗。所得是全高自旋的结论，不把它当作应力二阶矩投影的结论。

## 反演

沿用 $I<J_0,\ r=z-y,\ 0\le\ell=Y-y\le r,\ r_-\le r\le L$。任给复光滑紧支分离测试 $\eta$，记
$$
        \eta_0(r)=\int\eta(y,y+r)dy,\qquad D(r)=-K_X'(r)/2>0 .
$$
$K>L$ 固定，令 $Q=\mathbf1_{\{S>2,\ 2S/M<K\}}$，$b^\sharp_\eta=b(-iM)$。取 $q>0$，实奇光滑紧支于 $\mathbb R^\times$ 的 $g_n$，满足 $|g_n|\le1$ 且 $g_n(x)\to\sin(qx)$，如以两端偶截断逼近。取非降光滑函数 $H$ 在 $t\le1$ 时为零，在 $t\ge2$ 时为一，$\chi_0$ 光滑非负紧支且在 $[0,L]$ 附近为一。写
$$
     h_\epsilon(d)=H(d/\epsilon)\chi_0(d),\qquad
       V_R(g)=R^2 G(g) Z_R .
$$
则
$$
 \boxed{\displaystyle
  \lim_{\epsilon\downarrow0}\lim_{n\to\infty}\lim_{R\to\infty}
     \langle Q b_\eta^\sharp,h_\epsilon(B_R)V_R(g_n)\rangle
          =\int\overline{\eta_0(r)}D(r)
                        \left(q-\frac{\sin(qr)}r\right)dr .}        \tag{1}
$$
尤其对实非负且非零的 $\eta$，右端于**每个** $q>0$ 严格正。这个正号适用于有尺度律的切线，不给[角压力判据](chiral.md)所需的符号。$g_n$ 的支撑避开零点，误差不要求对 $n,\epsilon$ 一致。

由 (1) 的右边作为全体正实 $q$ 的函数，可恢复 $\eta_0$。将它除以 $q$ 取 $q\to\infty$ 得 $\int\bar\eta_0 D$，再减去对应的一次项，反演普通正弦变换即得 $\bar\eta_0 D/r$。不需 $D$ 是纯幂。特别取分离测试的任意固定有限维复线性空间 $\mathcal E$，假设 $\eta\mapsto\eta_0$ 在该空间单射。则对每枚实际 $X$ 有
$$
 \boxed{\qquad
      \liminf_{T\to\infty}\
          \inf_{\eta\in\mathcal E,\ \|\eta\|_2=1}
        \frac{\|\mathbf1_{M\le T}Q b^\sharp_\eta\|^2}{\log T}>0 .
       \qquad}                                                      \tag{2}
$$
$L$ 取覆盖全空间支撑的共同上盖。与固定磁窗稿 (5) 相比，这里不再要求测试有定号。只测足够多的**固定**远位置波也能得到 (2) 的下界。

## 两个不同的端点

先固定 $n,\epsilon$，取 $2\epsilon<r_-$。按单侧测试 (2) 的远位置版本和 02 远位置稿 (1)，$R\to\infty$ 的极限等于
$$
  \int\overline{\eta_0(r)}
        \left[-\frac12\int_0^r H_{g_n}(r,\ell)
                        \partial_\ell^2[(r-\ell)h_\epsilon(\ell)]d\ell
                    -\frac{D(r)}r g_n(r)\right]dr .
$$
的确 $h_\epsilon$ 支在离零的正半轴，自旋 $S>2$ 在 $R$ 大时自动满足。$2S/M\ge K$ 上的磁波为普通向量，由应力投影稿 (3)。此处仅取 $S\gtrsim R$，而 $\|D_R V_R(g_n)\|\lesssim_{g_n}1$，所以这一段对极限为零。

$H_{g_n}$ 是以 02 稿 $e^{ip\ell}\Pi_X(p;r,\ell/r)$ 的逆 Fourier 核读 $g_n$。在 $r$ 正紧段、$\ell\in[\epsilon,2\epsilon]$ 时对位置的总变差一致有限。具体用该稿的热积分，对每个热参数 $l$ 把两磁热波间的位置测度卷积以方差 $(\ell/r)(1-\ell/r)/(2l)$ 的居中 Gaussian，再平移 $\ell$。总变差至多两份热波范数积，乘 $l^{1/2}e^{-r^2l}$ 可以积分。又 $\Pi_X$ 为实偶，故 $n\to\infty$ 后有
$$
                  H_{g_n}(r,\ell)\to \sin(q\ell)\Pi_X(q;r,\ell/r).
$$
角窗导数只出现在 $[\epsilon,2\epsilon]$。按[固定磁窗 (6) 后](test.md#整份固定磁波不能这样截)，固定 $q$ 时 $\Pi_X(q;r,\ell/r)\to 2D(r)/r$ 在 $r$ 正紧段一致。因此
$$
 \begin{aligned}
    &\int_0^r \sin(q\ell)\Pi_X(q;r,\ell/r)
                \partial_\ell^2[(r-\ell)h_\epsilon(\ell)]\,d\ell\\
       &\quad=\int_1^2\frac{\sin(q\epsilon t)}{\epsilon}
            \Pi_X(q;r,\epsilon t/r)
                          \big((r-\epsilon t)H''(t)-2\epsilon H'(t)\big)dt\\
       &\quad\longrightarrow
                   2qD(r)\int_1^2 tH''(t)dt=-2qD(r).
 \end{aligned}
$$
零端由此给 $qD(r)$，远端仍留 $-D(r)\sin(qr)/r$。这就是 (1)。若将正角窗直接换成在零点也等于一的常数窗，零端上述项便不存在。

## 同时控制有限个测试

由反演，(1) 右边的各个 $q$ 给出一族分离 $\mathcal E$ 的反线性泛函，故可取 $\dim\mathcal E$ 个 $q$ 形成单射到同维空间。收敛在固定有限维空间上等价于在一组基上收敛。为每个 $q$ 先固定充分小的 $\epsilon$，再固定充分大的 $n$，此后只用得到的有限组 $g_j,h_j$。当 $R$ 充分大时有
$$
          \sum_j|\langle Q b_\eta^\sharp,h_j(B_R)V_R(g_j)\rangle|^2
                  \ge c\|\eta\|_2^2 \qquad(\eta\in\mathcal E).
$$
用 $\inf\operatorname{supp} h_j>0$ 及 $Q$，参与的质量皆 $M\ge c' R$。如[应力投影稿 (5)](channels.md#按不同的尺度计数)，将 $R$ 限至 $R_0\le R\le T^\alpha,\ 0<\alpha<1-\theta$，再截 $M\le T$，上式仍成立，只需将 $c$ 减半。对每个固定角窗用同一 Bessel 上盖并积分 $dR/R$ 即得 (2)。也可只取该区间内所有 $R=2^k$，因为每个质量处 $\sum_{2^k\le M/c'}(2^k/M)^2$ 一致有界。

这里的 (2) 没有对维数变化的空间给定真下界常数。若 $\eta_0=0$，因共同横移不改变 $\ell$，两点核在内变量中只依赖 $r$ 和 $\ell$，于是 $b^\sharp_\eta$ 本身为零。按实轴 $b(k)$ 先核验这一点，再按[变质量定义](chiral.md#虚频值)代入即可。

## 同一固定测试上的余弦式

取[固定磁窗](test.md)的 $\eta$。现在取 $h(t)=t\chi_0(t)$，位置剖面改为实偶窗 $g_{n,q}(x)$，用两端截断逼近 $1-\cos(qx)$，绝对值不超过二，每个 $n$ 的支撑仍紧含于 $\mathbb R^\times$。有
$$
 \begin{aligned}
     C_X(q)&=\lim_{n\to\infty}\lim_{R\to\infty}
           \langle Q b^\sharp_\eta,h(B_R)V_R(g_{n,q})\rangle\\
       &=\int \eta_0(r)\left[D(r)(1+\cos(qr))
                     -\int_0^r\cos(q\ell)\Pi_X(q;r,\ell/r)d\ell\right]dr ,
                                                                    \end{aligned} \tag{3}
$$
$$
      \lim_{q\downarrow0} q^{-2}C_X(q)=C_X,\qquad
      \lim_{q\to\infty} C_X(q)=\int\eta_0(r)D(r)dr>0 .
                                                                    \tag{4}
$$
$C_X$ 无参数时指固定磁窗稿的一阶读数。这里不将 $q=0$ 与 $n,R$ 的极限交换。

确实 02 远角稿 (2) 给恒等函数窗的极限，先固定 $n$。$0<S\le2$ 的去除照固定磁窗稿，$2S/M\ge K$ 的去除用该部分 $b^\sharp$ 通常范数有限，并在每个固定有界质量、自旋窗上先用 $h(0)=0$。$n\to\infty$ 时，按上节的 Gaussian 表示，$H_{g_{n,q}}$ 趋于
$2D(r)/r-\cos(q\ell)\Pi_X(q;r,\ell/r)$。总变差上盖至多 $C [u(1-u)]^{-\delta_+/2}$，$u=\ell/r$，零、远两端皆可积。于是得 (3)，及 $q\to\infty$ 时 $\Pi_X$ 项按内点指数衰减和同一支配趋零，另对 $\cos(qr)$ 用 Riemann–Lebesgue。

$q\downarrow0$ 时用 02 [全轴式 (5)](../../20261211-ising-c4-02-entropy/front/flux.md#整轴上的端点)，
$$
        \frac{\Pi_X(q;r,\ell/r)-2D(r)/r}{q^2}
               \longrightarrow
                  P_X(r,\ell/r)-\frac{D(r)}r\ell(r-\ell) .
$$
所需的是光滑 $r$ 测试和 $\ell$ 的全段积分。可按该稿同一势的有理质量乘子 $m^2/(m^2+q^2)$ 在正质量强趋恒等，故在分布上成立并可乘 $\cos(q\ell)$。也可直接在热式上用 $\|\Lambda j_t\|\le C\sum_{\delta=\delta_\pm}t^{(1-\delta)/2}$ 给 $\mu$ 的二阶余项支配，两腿各付一次长度。Gaussian 的差商至多 $u(1-u)/(4l)$，两项皆可积。再将 (3) 中其余两个余弦展开，$D(r)$ 项的二次项系数为
$-r^2/2+r^2/3+r^2/6=0$，得 (4) 的第一式。

由[紧窗的正平均分解 (4a)–(4b)](test.md#为什么只取一枚磁窗)，C 失败时必有实际 $X$ 使 (3) 从小 $q>0$ 处的严格负值变成大端的严格正值。由热积分的内点连续性和上述支配，$C_X(q)$ 对 $q>0$ 连续，故至少有一个正实零点。在本稿没有排除这类变号。

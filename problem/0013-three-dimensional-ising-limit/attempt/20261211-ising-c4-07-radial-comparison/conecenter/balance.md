# 变动速度的横向平衡与临界一次矩下盖

Lacia，ising-c4-07。采用[任意损失横向边际 (2)–(3)](mean.md#任意传播比的横向边际)、[锥内矩](cone.md)、[横向导数](clip.md)的候选输入。与长窗稿不同，这里保留每份频率比的变化，**不作对数长窗平均**。在[有限高度 (1)](linear.md)的任一子列上，记
$$
   \rho_s=\beta_{e^s},\qquad
   i(s)=\rho_s(|y|)=\lim_N I(Ne^s),\qquad
   d(s)=\lim_N D(Ne^s),\qquad
   a(s)=1-\rho_s(y^2)\ge d(s)\ge0 .
$$
$\beta_x$ 包含半径比为零时的原点质量，按[长窗稿](mean.md)的定义。$I,D$ 各用 $m(t+i/2),m(t+i)$。$\rho_s$ 弱连续，$i,d$ 连续，$a$ 可先取 Borel 函数。

## 结论

存在可测的有限非负测度族 $\lambda_s$，几乎处处 $\|\lambda_s\|=a(s)$，使对任一实 $g\in C_c^\infty(\mathbb R)$、$G(y)=\int_0^y g(z)dz$ 有
$$
 \boxed{\qquad
   \lambda_s(g')=
        \rho_s\big((1+y^2)g'-2y g\big)
                      +2\partial_s\rho_s(y g-2G)
                          \quad\text{于分布中}.
      \qquad}                                                       \tag{1}
$$
还有共同常数 $C$ 使
$$
     \int_{s_0}^{s_0+1}\lambda_s(|y|>r)\,ds\le C/r
                              \qquad (s_0\in\mathbb R,\ r\ge1).
                                                                    \tag{2}
$$
这些测度是锥内滞后量的分布，不假设由真实形状概率的一次采样决定。$a=0$ 几乎处处时，必有 $\rho_s=\rho_\infty$ 对每个 $s$ 成立，这里的 $\rho_\infty(dy)=2\,dy/(\pi_{\rm c}(1+y^2)^2)$。

特别地，如果有
$$
                  \liminf_{t\to+\infty} I(t)\ge 2/\pi_{\rm c},
                                                                    \tag{3}
$$
则 $I(t)\to2/\pi_{\rm c}$、$D(t)\to0$，而且**每份**形状子列极限在静止系都有 Haar 一次边际及二阶矩一。因而[全部角读数的乘积](word.md)适用于任意抽出的联合形状极限。这里未取得 (3)，仅给出足以使用的临界下盖。

## 静止动量的宏观应力

先取一列空间转动不变的单位单迹波 $\psi_j$，其动量支撑缩向静止质量一。对每个固定 $j$，在同一频率子列上取未来宏观应力极限 $S_j$，均在过去补零。由[宏观稿](macro.md#局部测度与因果支撑)的共同型界和[锥内矩 (1)](cone.md#结论)，它们是支于闭未来锥、所有类时平方非负、关于空间转动协变的张量测度。锥顶散度向量为相应期望动量。各份在 $0\le t\le L$ 内总变差均至多 $C L$，常数对 $j$ 一致，因为能量期望一致有界。可再抽出一份极限 $S$，锥顶散度向量就是 $(1,0,0)$。这里不把静止动量本身当作物理 Hilbert 向量。

令 $u=u_n,\ v=v_n,\ Y=n^\perp\cdot\mathbf x,\ z=Y/(\sqrt2u)$。由[长窗稿 (3)](mean.md#任意传播比的横向边际)，在 $(u,z)$ 投影上，$S_j^{uu}$ 的边际于 $u>0$ 为 $du$ 乘
$$
        g\mapsto\int b_n\,\beta_{uM^2/b_n}\!\left(
                            g\left(\frac{k+M y}{\sqrt2 b_n}\right)\right)
                                                   d\omega_{\psi_j}.
$$
对 $g$ 有界连续，此式在 $j\to\infty$ 趋于 $2^{-1/2}\rho_{\log(\sqrt2u)}(g)$，因 $b_n\to1/\sqrt2,\ k\to0,\ M\to1$，且有共同二阶矩上盖。由[截断混合 (4)](clip.md#横向通量及其尾)，在任一 $u$ 正紧段上对 $S_j^{uu}$ 的纵向尾上盖可在 $j$ 一致使用。该处原按角度平均，此处有空间旋转，故可逐轴读。于是
$$
 \begin{aligned}
       (u,z)_* S^{uu}&=2^{-1/2}\,du\,\rho_{\log(\sqrt2u)}(dz),\\
             (u)_*(v S^{uu})&=2^{-1/2}\,u\,du .
 \end{aligned}                                                       \tag{4}
$$
第二行也可直接对 $S$ 用[锥顶散度](cone.md#去掉锥顶)。

将 $(v/u-z^2)S^{uu}$ 在 $(u,z)$ 的推前写成
$2^{-1/2}du\,\lambda_{\log(\sqrt2u)}(dz)$。由锥支撑和 (4)，这是一族非负测度，总量正是 $a(s)$。测度分解可先对 $z$ 的有理半轴取关于 $du$ 的 Radon–Nikodym 密度，再在共同满测集取分布函数的右连续版本。为证 (2)，先把时空坐标同时除以 $e^{s_0}$，将推前的 $S$ 除以 $e^{s_0}$。所得测度有同一总变差上盖、锥顶散度和旋转对称，而 $\rho_s,\lambda_s$ 变为 $\rho_{s+s_0},\lambda_{s+s_0}$。故只须取 $s_0=0$。在对应 $u$ 正紧段，$|z|>r$ 要求 $v>c r^2$，所测权至多 $C v$，由[纵向一次矩尾](cone.md#去掉锥顶)即得 $C/r$。

若 $a=0$ 几乎处处，(4) 给[锥内矩 (1)](cone.md#结论)的等号。因 $S$ 旋转对称，[纯辐射式 (2)](cone.md#结论)只容许单位质量的 Haar 圆周测度。对固定轴读 (4) 即得 $\rho_s=\rho_\infty$ 几乎处处，再用弱连续性。

## 不固定速度时的角导数

把 $S^{Yu}$ 沿 $v$ 推前为 $J$，$P$ 表 $S^{uu}$ 的同一推前，两者在 $(u,Y)$ 坐标读。按[横向通量 (4)–(5)](clip.md#横向通量及其尾)的证明，$J$ 在 $u$ 的任一正紧段及全体 $Y$ 上有限，且 $\partial_u P+\partial_Y J=0$。这里不取该稿 (5) 的末步，因为 (4) 的边际可随 $u$ 变化。对 $\varphi\in C_c^\infty(0,\infty)$，将 $u\varphi(u)G(z)$ 作测试，得到
$$
    \frac1{\sqrt2}\int\varphi(u)g(z)dJ
          =\int\big(\varphi(u)z g(z)
                       -(\varphi(u)+u\varphi'(u))G(z)\big)dP .
$$
$G$ 有界，可先在 $Y$ 取紧截断再去掉。再对 $\varphi(u)g(z)S^{uu}$ 作轴微分，按[截断混合 (3)](clip.md#对轴作一次微分)的相同尾界，所得积分为零。代入刚得的 $J$ 式、$\dot z=(1+z^2)/2-(v/u-z^2)/2$ 和 $\dot u=-u z$，得到
$$
 \begin{split}
   \int\varphi\,\lambda_s(g')du
      &=\int \varphi\,\rho_s((1+z^2)g'-2z g)du\\
      &\qquad-2\int(\varphi+u\varphi')\,\rho_s(z g-2G)du,
                      \qquad s=\log(\sqrt2u).
 \end{split}
$$
这正是 (1)。在 $s$ 固定不变的边际上只余第一项，恢复[静态混合式](clip.md#解一阶式)。

## 一次矩的有界原函数

取奇函数 $g_*$，对 $y\ge0$ 令
$$
      g_*(y)=\frac y2-\frac{1+y^2}2\arctan(1/y)+\frac{\pi_{\rm c}}4 .
$$
在零点取连续值。它一阶连续，有界，且
$$
    g_*'(y)=1-|y|\arctan(1/|y|)\ge \frac{c}{1+y^2},\qquad
       (1+y^2)g_*'-2y g_*=1-\frac{\pi_{\rm c}}2 |y| .
$$
以 $G_*$ 表从零起的原函数。$H_*(y)=y g_*(y)-2G_*(y)$ 至多线性增长。先在半径 $R$ 处平滑截断 $g_*$ 后用 (1)，一阶逼近可由通常卷积完成。切断导数项在 $(1+y^2)g'$ 中的误差由尾段上的 $C|y|$ 控制，$\rho_s$ 的二阶矩一致有界。$\lambda_s$ 只用总量上盖。故
$$
 \boxed{\quad
       \frac d{ds}\big(2\rho_s(H_*)\big)
              = \lambda_s(g_*')+\frac{\pi_{\rm c}}2 i(s)-1 .
       \quad}                                                       \tag{5}
$$
左侧括号是有界连续函数，右侧有界，因此它还有 Lipschitz 上盖，(5) 可直接积分。由 (2) 及 $g_*'$ 下盖，
$$
         \int_{s_0}^{s_0+1}\lambda_s(g_*')ds
                     \ge c_0\left(\int_{s_0}^{s_0+1}a(s)ds\right)^3.
                                                                    \tag{6}
$$
事实上若括号为 $b>0$，选 $r=\max(1,2C/b)$，则在 $|y|\le r$ 仍有至少 $b/2$ 的质量。

## 无穷两端的恢复

若 $i(s)\ge2/\pi_{\rm c}$ 于全实轴，则 (5) 左侧括号非减，有两端有限极限，且 $\lambda_s(g_*')$ 在整轴可积。由 (6)，$a$ 在任何固定长区间上的积分在两端都趋零。取 $s_j\to+\infty$ 或 $s_j\to-\infty$。按证明 (2) 时的同时换元，得一列有相同上盖的旋转对称锥测度。任一分布子列极限仍有同一锥顶散度，且在 $u>0$ 的 $(v/u-z^2)S^{uu}$ 为零。确实任一紧支非负测试都受固定 $s$ 窗中的 $a(s+s_j)$ 积分控制。由[锥面压力](cone.md#在等号下消去锥内和切向压力)，极限只能是 Haar 纯辐射。

于是在这两种情况下，对任一固定积分一的非负紧支光滑窗 $\eta(s)$ 均有
$$
              \int\eta(s)\rho_{s+s_j}(H_*)ds
                                   \to\rho_\infty(H_*).
$$
确认此步时，先在 $z$ 紧段截断，按 (4) 的第一行和统一的纵向尾通过分布极限；再用二阶矩至多一去掉 $H_*$ 的线性增长尾。由于两端极限同值，(5) 左侧括号必为常数，右侧只能几乎处处为零。因此 $a=0$ 几乎处处，$i=2/\pi_{\rm c}$，$d=0$，并有 $\rho_s=\rho_\infty$ 对所有 $s$ 成立。

最后，(3) 保证任一有限高度极限的 $i(s)$ 都满足上述全轴下盖。由任意子列可再抽这样的极限，故实频本身有 $I(t)\to2/\pi_{\rm c}$ 和 $D(t)\to0$。在满速极限内，$\rho_s$ 就是[锥内缺量稿](interior.md)的 $\bar p$。由二阶矩一，$\Delta=0$。这一论证用到了两端恢复，单独对 (5) 作长窗平均会漏掉稀疏的离散时段。

## 范围

(5) 允许 $i(s)$ 在某些时段高于临界值，其代价是 $2\rho_s(H_*)$ 增加。未证明它无条件在全轴恒定。仅由 (3) 得到满速和无二阶逃逸，欲排除无穷模损失仍需例如[单窗稿](../nulljump/window.md)的独立有限下盖。

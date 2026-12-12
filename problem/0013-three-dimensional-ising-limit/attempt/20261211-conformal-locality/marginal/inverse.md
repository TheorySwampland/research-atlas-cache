# 对数热时上的双移位反演

依[静止系 (1)](rest.md)、[双 Laplace 平均 (2)–(4)](smooth.md)和[磁质量换元](../shellflux/gain.md#全部横向环带)的单条切线候选输入。置 $h_a=J_X^*\Lambda^2 J_X e^{-aN^2}$，$P_R=\mathbf1_{R\le N\le2R}$，$\delta_-=\alpha-1/2,\ \delta=\beta-1/2$。以下的 $a$ 为热时。

## 结论

对所有
$$
                  0\le r<\frac{3-\delta}{2}
$$
及每枚实际切线有
$$
     \boxed{\qquad
              h_a\in\operatorname{Dom}N^r
                                 \quad(a>0).
       \qquad}                                                      \tag{1}
$$
图上盖对 $X$ 及 $a$ 在正紧段上一致。同一结论对任意固定次热时导数成立。指数 $r$ 严格小于所写端点。本页的 $\delta$ 恒为滑动上幂的移位，不使用磁权平均维数。

## 一份卷积的实值界

令 $R\ge2$，取
$$
     H_R(x)=P_R h_{e^x},\qquad
     K(u)=\exp(u/2-e^u-e^{-u}),\qquad
     G_R(x)=\int_\mathbb R K(u)H_R(x+u)\,du .
$$
固定 $1<p<2-\delta$。有 $\mu=(1-\delta_-)/2<1/2$，对实 $x$，
$$
             \|G_R(x)\|\le C_p R^{-p}\exp(\mu\max(x,0)).             \tag{2}
$$
先取 $x=0$。换 $a=e^u$ 后这是 $a^{-1/2}\exp(-a-1/a)$ 权的积分。[静止系 (1)](rest.md)代入[双 Laplace 平均 (3)](smooth.md#带权平均)，给
$$
       P_R\int_0^\infty a^{-1/2} e^{-b a-c/a} h_a\,da
$$
对 $b,c$ 在一附近作光滑测试后有 $O(R^{-p'})$ 上盖，任取 $p<p'<2-\delta$。测试费用为固定有限阶半范数。可以在反演的两权上直接用联合测试，或分别取张量。未作测试时，各固定阶导数有 $O(R^{-1})$ 上盖，见[一阶 (2)](smooth.md#原有的一阶)。选半径 $R^{-\epsilon}$ 的张量近似单位，积分一，至任意固定阶的其余矩为零。先取 $\epsilon$ 小，使测试半范数的逆幂费用少于 $R^{p'-p}$，再取矩阶足够高，由 Taylor 余量得 $b=c=1$ 的 $O(R^{-p})$。矩阶不改变用到的测试半范数阶。

对 $x$ 一般，令 $r_0=e^{x/2}$。按[换元](../shellflux/gain.md#全部横向环带)，$G_R(x)$ 的范数为在 $X_{r_0}$ 上取 $G_{Rr_0}(0)$ 的范数，乘
$$
                       r_0^2\sqrt{r_0 K_X(r_0)} .
$$
两份 $J$ 由等距质量换元，$\Lambda$ 计一次长度。这在 $Rr_0<2$ 时用共同的 $O(1)\le C (Rr_0)^{-p}$ 即可。$x\ge0$ 对应指数 $(2-p-\delta_-)/2\le\mu$，$x<0$ 时 $(2-p-\delta)/2>0$，遂得 (2)。

## 两条水平线

$H_R(x)$ 在 $|\Im x|<\pi/2$ 全纯，每个闭内条带上有
$$
             \|H_R(x)\|\le C R^{-1}
                              \exp(\mu\max(\Re x,0)).
$$
确实[一阶稿](smooth.md#原有的一阶)给扇区上盖，在模为一的弧上使用后再按上一节换元即可。$G_R$ 则全纯于 $|\Im x|<\pi$。为此把 $u$ 的积分线平移到虚部 $-\Im x/2$，在每个小邻域固定一条该类线。两边都在开半宽 $\pi/2$ 的条带内，$K$ 在水平方向快于任意指数。Cauchy 公式给相容性，且 $G_R$ 在每个闭内条带具有同一 $R^{-1}$ 上盖。

取 $\pi/2<\theta<\theta_0<\pi$。由三线估计，
$$
       \|G_R(x+i\theta)\|+\|G_R(x-i\theta)\|
                     \le C R^{-q}\exp(\mu\max(x,0)),\qquad
           q=p-(p-1)\theta/\theta_0                                 \tag{3}
$$
对实 $x$ 成立。可将 $G_R(x+z)$ 乘 $e^{-z^2}$，逐单位向量配对，在 $0\le\pm\Im z\le\theta_0$ 上应用 (2) 和闭内条带界。这样在水平方向的增长已被吸收，中心 $x$ 的上盖不增阶。

## 核的零点与下界

$G_R$ 是用 $K(-u)$ 与 $H_R$ 卷积。取 Fourier 核 $e^{-i\xi u}$，其卷积乘子为
$$
            m(\xi)=\int_0^\infty t^{\nu-1}e^{-t-1/t}\,dt,
                 \qquad \nu=1/2+i\xi .
$$
在 $|\Im\xi|<1/2$ 无零点，且每个闭内条带上有
$$
           |m(\xi)|\ge c(1+|\xi|)^{-C} e^{-\pi|\Re\xi|/2}.           \tag{4}
$$
给出两个核验。令
$$
          f_\nu(y)=\int_{\mathbb R}\exp(\nu u-2e^y\cosh u)\,du .
$$
按 $u$ 分部两次得 $-f_\nu''+4e^{2y}f_\nu=-\nu^2 f_\nu$。$f_\nu$ 及导数在 $y\to+\infty$ 快降，且 $f_\nu$ 非零，因为取 $u=e^{-y/2}v$，$e^{2e^y+y/2}f_\nu(y)\to\sqrt\pi$。若 $f_\nu(0)=0$，在正半轴上乘共轭积分得 $-\nu^2>0$，与 $\Re\nu>0$ 矛盾。

再对 $\nu\notin\mathbb Z$ 有
$$
       f_\nu(0)=
        \Gamma(\nu)\sum_{j\ge0}\frac1{j!(1-\nu)_j}
        +\Gamma(-\nu)\sum_{j\ge0}\frac1{j!(1+\nu)_j}.
$$
事实上把两枚级数的每项分别乘 $e^{(2j-\nu)y},e^{(2j+\nu)y}$ 得该方程的两份基本解，由直接代入和 $y\to-\infty$ 的 Wronskian 可验。$0<\Re\nu<1$ 时用 $t=e^{y+u}$ 给 $\lim_{y\to-\infty}e^{\nu y}f_\nu(y)=\Gamma(\nu)$。两系数关于 $\nu$ 在离开整数处全纯，故由解析延拓及 $f_{-\nu}=f_\nu$ 得上式。$|\Im\nu|$ 大时两级数均为 $1+O(|\Im\nu|^{-1})$，因为各分母的升阶乘中每项模至少 $|\Im\nu|$。Stirling 公式给第二项较第一项的比例 $O(|\Im\nu|^{-2\Re\nu})$，故得 (4)。

## 反演

令 $L_\theta$ 为
$$
                \frac{1}{2\cosh(\theta\xi)\,m(\xi)}
$$
的逆 Fourier 变换。因 $\pi/(2\theta)>1/2$，按 (4)，乘子在 $|\Im\xi|<1/2$ 的任何闭内条带有水平指数衰减。于是任意 $0<\nu_0<1/2$，有 $|L_\theta(u)|\le C e^{-\nu_0|u|}$，只需向两边平移积分线。因此对 $\mu<\nu_0<1/2$，
$$
       H_R=L_\theta*
                    \left(G_R(\cdot+i\theta)+G_R(\cdot-i\theta)\right).
                                                                    \tag{5}
$$
要核对普通 Fourier 演算的适用性，可先把 $H_R(x)$ 换成 $e^{-\lambda x^2}H_R(x)$，$\lambda\in(0,1]$，$G_R$ 用其卷积。此时所有移线及实轴上的 Fourier 变换按绝对积分合法，移位相乘的因子为 $e^{\mp\theta\xi}$。在 $G_R$ 的移线积分中，新的 Gaussian 模至多为固定常数，故有与 $\lambda$ 无关的 $C R^{-1}\exp(\mu\max(x,0))$ 上盖。用 $L_\theta$ 的指数尾可令 $\lambda\downarrow0$，得到 (5)。此极限不要求正则后的 $G_R$ 满足改进过的 (2)。

在 (5) 用 (3) 即得 $\|P_R h_1\|\le C R^{-q}$。$p$ 取近 $2-\delta$，$\theta$ 取近 $\pi/2$，$\theta_0$ 取近 $\pi$，$q$ 可从下方逼近 $(3-\delta)/2$，故逐个二幂段求和给 (1)。$L_\theta$ 的各固定阶导数也有同一指数尾，只需在频率侧乘相应多项式。因此可在 (5) 对实坐标任意固定阶微分，再用 $x=\log a$ 换回，证明同一热时域的导数结论。

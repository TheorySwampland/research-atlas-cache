# 原格二点的精确随机游走表示

固定三维最近邻临界零场自由态。写 $G(x)=\langle\sigma_0\sigma_x\rangle$，$\chi_R=\sum_{|x|_\infty\le R}G(x)$，$g(k)$ 为谱密度，$d_*k=(2\pi)^{-3}d^3k$。对 $t\ge0$ 令
$$
       D_t(x)=\int_{\mathbb T^3}\frac{e^{ik\cdot x}}{g(k)+t}\,d_*k .
$$

**定理。** 存在固定 $r_0<\infty$，对所有 $t\ge0$、$r=|x|_\infty\ge r_0$，同时有
$$
        \boxed{\quad -D_t(x)\asymp
                 \frac{\chi_r}{r^3(\chi_r+t)^2}>0 .\quad}           \tag{1}
$$
特别地，原格的逆协方差 $D_0$ 在所有充分大距离上严格为负。存在固定 $t_0<\infty$，使 (1) 对 $t\ge t_0$ 时的 **全部** $x\ne0$ 成立。对这样的 $t$，令
$$
 p_t(x)=\frac{-D_t(x)}{D_t(0)}\quad(x\ne0),\qquad p_t(0)=0 .
$$
这是对称的概率分布，且对每个格点有精确恒等式
$$
 \boxed{\quad G(x)+t\,\mathbf1_{\{x=0\}}
           =\frac1{D_t(0)}\sum_{n=0}^\infty p_t^{*n}(x).\quad}        \tag{2}
$$
因此存在一支固定的暂留随机游走，其 Green 核在所有非零距离上乘一个常数就是原 Ising 二点。步长分布由原格谱确定，保留格立方对称性。本页没有判定 $t=0$ 的有限批短距符号，也没有把删图自旋二点认作杀死这支游走后的 Green 核。

证明用[双侧严格滑动界](upper.md)、[谱的两类截面](spectrum.md)及 [Qiu 定理 A][qiu] 给出的二点切线径向性。主要问题是逆谱在零点之外的微分控制，尤其某个频率坐标极小而另一坐标很大时。

## 全环面的乘子估计

取 $\rho=\max_j|k_j|$，各坐标选在 $[-\pi,\pi]$。对任一正整数 $N$ 与坐标 $j$，有
$$
              |\partial_j^N g(k)|\le C_N \rho^{-N} g(k)
                     \quad (\rho>0).                               \tag{3}
$$
这里使用穿孔环面上的连续代表。先证次临界密度 $g_\beta$ 的统一估计，$\beta_c/2\le\beta<\beta_c$。若 $|k_j|\ge\rho/4$，由[轴向 Stieltjes 表示][scale]，置 $\omega(p)=2(1-\cos p)$，有
$$
      |\omega(p+z)-\omega(p)|\le C |z|(|p|+|z|)
                    \le\omega(p)/2\quad (p=k_j,\ |z|\le c|p|).
$$
因而该变量的复延拓在小圆盘内由 $2g_\beta(k)$ 上盖，Cauchy 即给 (3)。

若 $|k_j|<\rho/4$，选 $i$ 满足 $|k_i|=\rho$，令
$$
                  S_\beta(k)=g_\beta(k)+g_\beta(k+\pi e_i+\pi e_j).
$$
保持其余坐标不动，用 $u=k_i+k_j,v=k_i-k_j$ 作局部坐标。由[两类截面 (4)](spectrum.md)，$S_\beta$ 沿 $u,v$ 分别是 $\omega(u),\omega(v)$ 的 Stieltjes 函数。这里两个方向的移频项相同，因为正负 $\pi$ 之差是一整个周期。$u,v$ 到 $2\pi\mathbb Z$ 的距离都至少为 $3\rho/4$，在固定小比例实长方形内仍至少为 $\rho/2$。沿两方向先后比较，实长方形上的值由中心值的固定倍上盖。固定另一个实坐标，每个方向还可分别延至半径 $c\rho$ 的小复邻域，界仍为中心值的固定倍。

于是 $S_\beta$ 在中心有半径 $c'\rho$ 的联合复邻域，界为 $C S_\beta(k)$。具体地，缩放小实长方形至 $[-1,1]^2$。分别全纯及一致界使张量 Chebyshev 系数由 $C S_\beta(k)\alpha^{-\max(m,n)}$ 上盖，$\alpha>1$ 固定，见[时间解析性证明](coulomb.md#横向平滑后的时间解析性)的移圆论证。因此在参数小于 $\sqrt\alpha$ 的较小椭圆乘积内可直接求和。特别地可估计原来所需的 $j$ 向导数。移频项本身在 $j$ 方向的频率远离零，由第一种情形控制其 $j$ 向导数。该项又由红外界一致有界，而 $g_\beta\ge c>0$。相减即证 (3)。

在任一离零紧集，以上论证还给沿各坐标的共同小复邻域及一致上盖。再次使用张量 Chebyshev 论证可同时延拓全部坐标。因此按[谱紧性][scale]取临界极限，得到穿孔环面上的解析代表和 (3)。由微分法则，对 $N\ge0$、$t\ge0$ 有
$$
 \begin{aligned}
 \left|\partial_j^N\frac1{g+t}\right|
       &\le C_N\rho^{-N}\frac1{g+t},\\
 \left|\partial_j^N\left(\frac1{g+t}-\frac1t\right)\right|
       &\le C_N\rho^{-N}\frac g{t^2}\qquad(t>0).                   \tag{4}
 \end{aligned}
$$
第二式在 $N=0$ 直接相减，$N>0$ 时各项至少含一份 $g/(g+t)$。

## 任意对角增量下的逆 Fourier 极限

记 $3/2<p_-<p_+<2$ 为[严格滑动界](upper.md)中 $\chi$ 的两端指数。取 $R\to\infty$，$x_R/R\to y\ne0$，允许 $t=t_R$ 任意变化。令
$$
               a_R=\frac{\chi_R}{(\chi_R+t)^2}.
$$
按 $t\le\chi_R$ 或 $t>\chi_R$ 取子列。在后者中将频率常数 $1/t$ 减去，因 $x_R\ne0$ 对所求系数无影响。考察
$$
   m_R(k)=a_R^{-1}\left(\frac1{g(k/R)+t}
                 -\frac{\mathbf1_{\{t>\chi_R\}}}{t}\right),
                  \qquad k\in R\mathbb T^3 ,                       \tag{5}
$$
其中 $t=0$ 时减项约定为零。它的逆变换在 $x_R/R$ 处是 $R^3 D_t(x_R)/a_R$。

在 $|k|\asymp 2^l$ 的二幂壳上，由 (4)、$g(k/R)\asymp\chi_{1\vee(R/|k|)}$ 和严格滑动界，
$$
                   |\partial_j^N m_R(k)|
                    \le C_N\,2^{-Nl}2^{p_+|l|}.                    \tag{6}
$$
确实，第一种情形由 $\chi_R/g(k/R)$ 支付，第二种由 $g(k/R)/\chi_R$ 支付。对 $l\to-\infty$，绝对积分上盖 $C2^{(3-p_+ )l}$ 可和。对 $l\to+\infty$，取使 $|(x_R)_j|/R\gtrsim_y1$ 的坐标，在光滑壳上分部积分 $N>3+p_+$ 次，上盖为 $C_{N,y}2^{(3+p_+-N)l}$，亦可和。具体可在 $|k|\le R/2$ 使用通常光滑二幂分解，在尺度 $\asymp R$ 用一枚周期余项。格点的指数因子在 $R\mathbb T^3$ 上周期，故无边界项。

再取子列使 $t/\chi_R\to b\in[0,\infty]$，$g(k/R)/\chi_R\to s(k)$ 于开卦限局部一致。$s$ 为某条实际二点切线 $K$ 的谱。由 (6)，可先在固定有限组壳上取极限再扩大，得到
$$
 \lim_R \frac{R^3 D_t(x_R)}{a_R}
     =\begin{cases}
       (1+b)^2\,\mathcal F^{-1}\!\left[(s+b)^{-1}\right]\!(y),
                                    &b<\infty,\\
       -K(y),                       &b=\infty .
       \end{cases}                                                    \tag{7}
$$
右边按穿孔空间的连续代表读。若 $b<\infty$ 而使用了第二种情形，所减的频率常数只在空间原点贡献。$b=\infty$ 时，(5) 的逐点极限由相减后的 $-g/[t(g+t)]$ 直接得到。壳分解也说明右边的逆变换确实给出分布逆变换在穿孔空间的限制。

## 符号与统一性

由 [Qiu 定理 A][qiu]、[径向截面推论](inverse.md#切线上的三个量)，$K$ 严格为正，$s$ 是 $|k|^2$ 的 Stieltjes 函数。因此每个有限 $b\ge0$ 都有[倒数表示][energy]
$$
       (s(k)+b)^{-1}=a+c|k|^2+
               \int_{(0,\infty)}
                 \frac{|k|^2}{|k|^2+\xi}\,\nu_b(d\xi),
       \qquad \int\frac{\nu_b(d\xi)}{1+\xi}<\infty .
$$
由严格滑动界，$s(k)$ 在零点发散，在无穷远趋零，且 $1/s(k)=O(|k|^{p_+})$ 于高频。因此该倒数非常数并且关于 $|k|^2$ 次线性，$\nu_b$ 非零。对 $y\ne0$ 有
$$
 \mathcal F^{-1}[(s+b)^{-1}]\!(y)
      =-\frac1{4\pi|y|}
                  \int_{(0,\infty)}\xi e^{-\sqrt\xi |y|}\,\nu_b(d\xi)<0 .
$$
只需用避开原点的光滑紧支测试，先在 $\xi$ 的紧区间计算。由谱表示的可积条件，频侧用 $C(1+|k|^2)$ 乘测试的 Fourier 衰减支配，空间侧用离零距离的指数衰减支配，即可撤销紧截断。

所以 (7) 的每个子列极限均严格负且有限。令 $R=|x_R|_\infty$，方向可抽到紧集 $\{|y|_\infty=1\}$ 内。若 (1) 的任一统一界在无界半径上失败，沿失败列再用 (7) 即矛盾。这说明 (1) 统一涵盖从 $t=0$ 到 $t/\chi_r\to\infty$ 的所有情形。固定 $x\ne0$ 时，$t^2(-D_t(x))\to G(x)>0$ 由 (5) 中的减常数和 $g$ 可积得出。取有限个短距共同的 $t_0$，即可补齐全部非零距离。

## 步长分布

(1) 与滑动增长给 $D_t\in\ell^1(\mathbb Z^3)$。它的 Fourier 级数为 $(g+t)^{-1}$ 的连续代表，在零点取零。故 $\sum_x D_t(x)=0$，而 $D_t(0)>0$。当 $t\ge t_0$ 时 $p_t$ 为概率分布，且
$$
            1-\widehat p_t(k)=\frac1{D_t(0)(g(k)+t)} .
$$
对 $0<z<1$ 展开 $(1-z\widehat p_t)^{-1}$，在 $z\uparrow1$ 时其绝对值由 $1+D_t(0)(g+t)$ 上盖。Fourier 系数按支配收敛，级数按非负性单调收敛，得到 (2)。特别地这支游走暂留，且固定 $t\ge t_0$ 时
$$
               p_t(x)\asymp_t\frac1{r^3\chi_r}\qquad(x\ne0).
$$
它有有限一阶矩、无限二阶矩。后者用严格的 $p_+<2$ 即可。

[scale]: ../../20261211-critical-magnetic-path/paper/scale.tex
[energy]: ../../20261211-critical-magnetic-path/paper/energy.tex
[qiu]: https://arxiv.org/pdf/2611.35889#page=3

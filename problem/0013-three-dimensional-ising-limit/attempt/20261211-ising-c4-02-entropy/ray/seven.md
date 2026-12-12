# 角剖面的七维变换与单磁位置测度

ising-02，Lacia。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的一枚实际磁切线 $X$。采用[远位置角剖面 (1)–(7)](../front/flux.md)、t16w [单磁质量 (1)–(3)](../../20261211-conformal-locality/light/scalar.md)、[逐条线段 (1)](../../20261211-conformal-locality/light/single.md)及各自上游。末节另用[一阶调和矩选择 (1)](../../20261211-conformal-locality/escape/length/average.md)。条件推导，待独立复核。七维仅为积分变换的辅助维数。与 06 [六维剪切 (1)–(3)](../../20261211-c4-06-exterior-response/recovery/shear.md)相比，多保留一个纵向 Fourier 变量以及通量在磁点之间的位移相位。

## 结论

用 $J:L^2(\rho_X)\to\mathcal K$ 表单磁等距嵌入，$\mu(d\tau)$ 为内部位置读数，$\Lambda^2=\mu(\tau^2)$。$M$ 为单磁质量变量。取
$$
    f_a(M)=(M^2+a^2)^{-1},\quad
    N(a)=\|f_a\|^2_{L^2(\rho_X)},\quad
    \mathcal K_q(a,b)=\langle J f_a,\mu(e^{iq\tau})J f_b\rangle
                              \qquad(a,b>0,\ q\in\mathbb R).
$$
取七维单位向量 $e$，写 $x=t e+y$，$y\perp e$，$r=|x|$。采用远位置稿的 $\Pi_X$，$D(r)=-K'_X(r)/2$，故 $\Pi_0(r)=\Pi_X(0;r,w)=2D(r)/r$。定义
$$
      A_q(x)=\int_0^1 e^{iqwt}\Pi_X(q;r,w)\,dw,\qquad
            L_X(r)=2\int_0^1P_X(r,w)\,dw .
$$
取无前系数的 Fourier 变换 $\widehat F(p)=\int e^{-ip\cdot x}F(x)dx$。则
$$
 \boxed{\qquad
       \widehat A_q(p)=64\pi^4\,\mathcal K_q(|p|,|p-qe|).
      \qquad}                                                       \tag{1}
$$
等式在温和分布中，避开 $p=0,qe$ 用连续代表。更强地，对任意 $a,b>0$ 和 $q\ne0$，令
$$
   \xi=\frac{a^2-b^2+q^2}{2q},\qquad
   \zeta\perp e,\qquad \zeta\cdot\zeta=a^2-\xi^2 .
$$
$\zeta$ 取实或纯虚，点积按双线性。先对 $t$ 积分，再对 $y$ 积分。当 $\xi=0$ 或 $\xi=q$ 时在外层加因子 $e^{-\epsilon |y|^2}$，取 $\epsilon\downarrow0$ 的极限。其余参数两次积分依次绝对收敛。有
$$
 \boxed{\quad
 \mathcal K_q(a,b)=\frac1{64\pi^4}\int_{\mathbb R^6}
      e^{-i\zeta\cdot y}\left(\int_{\mathbb R}
            e^{-i\xi t} A_q(te+y)\,dt\right)dy .
      \quad}                                                        \tag{2}
$$
内层只需在 $y\ne0$ 取值。不能在 $\zeta$ 为纯虚时任意交换两层积分。该式消去了 $|a-b|\le|q|\le a+b$ 的限制。

对角线上有
$$
 \boxed{\quad
    \mathcal F_{\mathbb R^7}\big[-L_X(|x|)\big]\!(p)
       =64\pi^4\big(\|\Lambda J f_{|p|}\|^2
                             -\|\partial_M f_{|p|}\|_{L^2(\rho_X)}^2\big).
       \quad}                                                       \tag{3}
$$
这个差没有预先知道的符号。下文的 (8) 是使用全部频率的必要条件。

## 从远位置角剖面得到输入

将远位置稿 (1) 中乘 $\overline\eta$ 以前的方括号记作 $C(r;h,g)$。它只读 $r$，通过任意分离两端的小测试窗可在每个 $r>0$ 恢复，因热积分的上盖及端点项给出关于 $r$ 的连续性。固定 $q,t,r$，$r>0$，写 $b_0(w)=e^{iq(t-r)w}$。在 $[0,r]$ 取
$$
            u''(\ell)=b_0(\ell/r),\qquad
          u(0)=u(r)=0,\qquad h(\ell)=u(\ell)/(1-\ell/r).
$$
在 $r$ 处光滑可除，延拓为光滑紧窗。由 $u'(r)=r\int_0^1 w b_0(w)dw$，$h(r)=-r^2\int_0^1 w b_0(w)dw$。取 $g_n(s)=e^{iqs}\chi_n(s)$，$\chi_n$ 是实离零光滑紧窗，在零外逐点趋一且模至多一。则
$$
       A_q(te+y)=-\frac2{r^2}\lim_n C(r;h,g_n)
                       +\Pi_0(r)e^{iqr}\int_0^1 w b_0(w)dw .
                                                                         \tag{4}
$$
先对每个固定 $g_n$ 作远位置稿的极限，再送 $n\to\infty$。理由是对 $0<w<1$，该稿 $H_{g_n}(r,rw)$ 中的 Fourier 叠加可先把 $g_n$ 与热时 $w(1-w)/(4l)>0$ 的一维 Gaussian 核卷积，再在 $rw+\tau$ 取值。故可用有界收敛，所需的支配由下节热波上盖给出。于是 $H_{g_n}\to e^{iqrw}\Pi_X(q;r,w)$。端点项取 $g_n(r)\to e^{iqr}$，得到 (4)。因此 (2) 的全部输入都可从远位置的角剖面及已知的磁二点得到。

## 七维常数和积分次序

用 $g_u(M)=e^{-u M^2}$，$\delta_-=\alpha-1/2,\delta_+=\beta-1/2$，$0<\delta_-\le\delta_+<1/4$。取 $s=(1-w)/(4l)$，$u=w/(4l)$，则
$$
 A_q(x)=4\sqrt\pi\int_0^1\int_0^\infty
   l^{1/2}e^{-l|x|^2+iq w t-w(1-w)q^2/(4l)}
             \langle Jg_s,\mu(e^{iq\tau})Jg_u\rangle\,dl\,dw .
$$
由单磁质量上盖或 06 六维剪切 (5)，内积绝对值至多
$$
        C[w(1-w)]^{-\delta_+/2}(l^{\delta_-}+l^{\delta_+}).
$$
故 $|A_q(x)|\le C\sum_{\delta=\delta_\pm} r^{-3-2\delta}$。此上盖在七维原点局部可积。作七维 Fourier 变换，Gaussian 的因子为 $(\pi/l)^{7/2}$，指数变为
$$
        -\frac{|p-qwe|^2+w(1-w)q^2}{4l}
                         =-s|p|^2-u|p-qe|^2 .
$$
换变量有 $l^{-3}dl\,dw=16\,ds\,du$，故前系数为 $64\pi^4$。两份热波各自作 Laplace 积分就得到 (1)。换序可先把参数限在紧片，放开时由上述实空间上盖和频率侧的
$$
 \int_0^\infty e^{-a^2 s}\|J g_s\|ds
                      \le C\sum_{\delta=\delta_\pm} a^{-2+\delta}
$$
支配。两份这种上盖的乘积在七维的两个可能奇点附近可积，即使 $q=0$ 也成立。

为证明 (2)，在 $y\ne0$ 先只对 $t$ 作 Fourier 变换。上节的支配给出绝对收敛。内层结果为
$$
  4\pi \int_0^1\!\!\int_0^\infty
         e^{-l|y|^2-s\xi^2-u(\xi-q)^2}
             \langle Jg_s,\mu(e^{iq\tau})Jg_u\rangle\,dl\,dw .
$$
当 $\zeta=i\lambda$ 纯虚且 $\lambda$ 实，取绝对值后对 $y$ 积分恰多出
$(\pi/l)^3\exp(|\lambda|^2/(4l))$。两个指数因此分别剩下 $-s a^2,-u b^2$，全式绝对可积。若 $\zeta$ 实且 $\xi\ne0,q$，在绝对值下直接对 $y$ 积分，保留 $-s\xi^2-u(\xi-q)^2$ 即可。遇到 $\xi=0$ 或 $\xi=q$ 时，$\zeta$ 必为非零实向量。在外层加上述 Gaussian 阻尼，积分多出
$$
            \pi^3(l+\epsilon)^{-3}
                       \exp\big(-|\zeta|^2/(4(l+\epsilon))\big).
$$
这在 $l\le1$ 一致有界，在 $l\ge1$ 受 $C l^{-3}$ 控制。结合热波上盖即可用支配收敛。三种情形去掉阻尼后都给出 (1) 的同一热积分，指数为 $-sa^2-ub^2$，得 (2)。

## 全频率的正性

取等距膨胀 $\iota$，内部位置乘法记为 $\mathsf X$，使 $\mu(g)=\iota^*g(\mathsf X)\iota$。任意有限组 $a_i>0,q_i\in\mathbb R$ 及复系数 $c_i$ 满足
$$
  \sum_{i,j}\bar c_i c_j\,\mathcal K_{q_j-q_i}(a_i,a_j)
          =\left\|\sum_i c_i e^{iq_i\mathsf X}\iota J f_{a_i}\right\|^2
                      \ge0 .                                       \tag{5}
$$
$q=0$ 的值直接由 $\rho_X$ 计算。这一检验允许频率和两端的预解式参数相互独立。对固定 $a,b$ 反演 $q$，得到有限复测度 $\langle J f_a,\mu(d\tau)J f_b\rangle$。所有这样的测度一起确定 $J^*\mu(d\tau)J$。确实 $f_a$ 的张成在 $L^2(\rho_X)$ 稠密。与全部 $f_a$ 正交的向量先用 $a^2$ 的 Laplace 唯一性，得到与所有 $g_s$ 正交。再对 $M^2$ 的 Laplace 变换用唯一性即可。每次可先乘任一固定正的指数阻尼化为有限测度，连续性由同一质量上盖得到。这里未恢复 $\mu$ 在整个内部多粒子空间的作用。

由同一膨胀，记 $V(a)=\|\Lambda J f_a\|^2$，有
$$
 \begin{aligned}
  N(a)-\mathcal K_q(a,a)
     &=\int(1-\cos(q\tau))\,\langle J f_a,\mu(d\tau)J f_a\rangle,\\
  0\le \frac2{q^2}\left(N(a)-\mathcal K_q(a,a)\right)
     &\le V(a),\qquad
   \lim_{q\to0}\frac2{q^2}\left(N(a)-\mathcal K_q(a,a)\right)=V(a).
 \end{aligned}                                                       \tag{6}
$$
实性由横反射不动单磁质量波给出。$V(a)$ 有限由单磁质量 (3) 在 $s$ 上积分得到。$V(a)>0$ 时对每个 $q\ne0$ 上界严格，因为 $1-\cos x<x^2/2$ 对 $x\ne0$ 成立。

## 二阶导数的垂直修正

取 $E_q(x)=A_q(x)-(1+e^{iqt})\Pi_0(r)/2$。由热积分和 $\mu(\tau)=0$ 的零质心式，
$$
       \partial_q\Pi_X(0;r,w)=0,\qquad
       \partial_q^2\Pi_X(0;r,w)=2P_X(r,w)-r^2w(1-w)\Pi_0(r).
$$
第二式可直接核对。$\partial_q^2$ 命中位置读数时给 $-\langle\Lambda Jg_s,\Lambda Jg_u\rangle$，指数给 $-w(1-w)\langle g_s,g_u\rangle/(2l)$。由 t16w 单条线段 (1)，把 $2P_X$ 减去这份二阶导数，所余被积因子为
$$
      w(1-w)\,\partial_l
          \left(l^{1/2}\int e^{-M^2/(4l)}d\rho_X(M)\right)
$$
再乘 $4\sqrt\pi e^{-r^2 l}$，分部一次即得。因 $\delta_\pm>0$，零点无端项。对差商用 $|1-\cos x|\le x^2/2$、单磁热波 (3) 和上面的热积分界，$A_q$ 的对称二阶差商在 $|q|\le1$ 受 $C\sum_{\delta=\delta_\pm}r^{-1-2\delta}$ 支配。于是
$$
            -\partial_q^2 E_q(x)|_{q=0}
                         =-L_X(r)+\frac{|y|^2}{6}\Pi_0(r).
$$

另一方面 (1) 给
$$
   -\frac{\Re\widehat E_q(p)}{64\pi^4}
     =\tfrac12
       \|\iota J f_{|p|}-e^{iq\mathsf X}\iota J f_{|p-qe|}\|^2 .
$$
对固定 $p\ne0$ 取二阶极限，首项为 $V(|p|)$，移动参数给 $4(p\cdot e)^2\|f_{|p|}^2\|^2$，交叉项为零，因 $\mu(\tau)=0$。此处 $f^2$ 是逐质量平方。两边可先在 $p$ 离零紧片上求导。由于 $\widehat{\Pi_0}=64\pi^4 N$，需再将六个垂直方向的 $\Delta_{p\perp}/6$ 作用于 $N$。逐质量计算给
$$
   \frac16\Delta_{p\perp} N(|p|)
             =-4\int f_{|p|}^3\,d\rho_X
                    +4 |p-(p\cdot e)e|^2 \|f_{|p|}^2\|^2 .
$$
相加恰好抵掉 $p$ 的方向依赖，余下
$V(|p|)-4\int M^2 f_{|p|}^4d\rho_X$。为排除 $p=0$ 的分布项，也可直接把 $L_X$ 的热积分作七维变换。因
$$
      2P_X(r,w)=4\sqrt\pi\int_0^\infty l^{1/2} e^{-r^2l}
       \big(\langle\partial_M g_s,\partial_M g_u\rangle
              -\langle\Lambda Jg_s,\Lambda Jg_u\rangle\big)\,dl ,
$$
与 (1) 同一换元，得到 (3) 全轴。绝对上盖用
$\int_0^\infty e^{-a^2s}(\|\partial_M g_s\|+\|\Lambda Jg_s\|)ds
\le C\sum_{\delta=\delta_\pm} a^{-3+\delta}$，平方仍局部可积。这一复核同时确定 (3) 的号和常数。

## 一阶选择的全频必要条件

用 $e^{-|x|^2}$ 在 (3) 上配对，按七维极坐标消去两边球面积，得
$$
    \widetilde L_X(1)=\int_0^\infty r^6 e^{-r^2} L_X(r)dr
     =\frac{\sqrt\pi}{2}\int_0^\infty
           a^6 e^{-a^2/4}\big(\|\partial_M f_a\|^2-V(a)\big)\,da .  \tag{7}
$$
若 C 失败，按 t16w 一阶调和矩选择 (1) 必有一枚实际切线使 (7) 严格正。因此同一切线对任意非零实频率的可测选取 $q(a)$ 都有
$$
 \boxed{\quad
   \int_0^\infty a^6 e^{-a^2/4}
      \left[\|\partial_M f_a\|^2-
       \frac{2(N(a)-\mathcal K_{q(a)}(a,a))}{q(a)^2}\right]da
                     \ \ge\ \frac{2}{\sqrt\pi}\widetilde L_X(1)>0 .
       \quad}                                                       \tag{8}
$$
左边可以只用角剖面和磁二点。取常数频率趋零，左侧下确界即为第一条下界，由 (6) 和支配收敛。故 (8) 自身没有解决 (7) 所需的符号。全频信息还给 (5) 中允许多枚预解式与多枚频率的联合检验。

## 版本

Git blob 短号为本端远位置角剖面 6b74909325e2，t16w 单磁质量 5064b92927dc、逐条线段 a5fdb40859df、一阶调和矩 bd7f3fdac43b，06 六维剪切 11f0aed6291c。

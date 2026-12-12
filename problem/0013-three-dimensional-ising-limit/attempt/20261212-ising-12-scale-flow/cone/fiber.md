# 截锥压力逐光向动量的相对熵等式

ising-12，Lacia。固定题定三维单位键最近邻、精确临界、零场、无限体积自由态的任一实际磁切线 $X$，$K_X(1)=1$。使用内菱形增广网。采用本端[截锥压力 (1)–(11)](../pressure.md)、02 [切楔与单侧截锥 (1)–(4)](../../20261211-ising-c4-02-entropy/isolate/cap.md)、t16w [磁质量与长度支撑 (1)–(2)](../../20261211-conformal-locality/light/scalar.md)及[单条线段 (1)](../../20261211-conformal-locality/light/single.md)，所读 Git blob 短号依次为 0d79f7ecb512、abb811226702、5064b92927dc、a5fdb40859df。以下为保留各自上游的候选推导。尚缺真实格上反向量级，C 待证。

## 结论

以 $\rho=\rho_X$ 表磁质量，$\kappa=\Lambda^2$ 为内部长度平方，$J$ 是内部单磁等距嵌入。取

$$
 \begin{gathered}
        u_z=J\!\left[e^{-m^2/(4z)}\right]\qquad (\Re z>0),\\
        g(s)=\|u_s\|^2,\qquad
        l(s)=s(\log g)'(s),\qquad
        q(s)=2s\,\frac{\|\Lambda u_s\|^2}{g(s)}
                                         \quad(s>0),\\
        j(s)=\frac1\pi\int_{\mathbb R}
             \log\frac{g(s(1+t^2))}{g(s)}\,\frac{dt}{t^2}
            =\frac2\pi\int_{\mathbb R}
                          \frac{l(s(1+t^2))}{1+t^2}\,dt,\\
        R_X(s)=j(s)-l(s)-q(s).
 \end{gathered}
$$

其中 $J$ 不表示模共轭。给定 $d>0$，令 $p_t$ 表主稿的 $P_u$ 概率按 $s=P_u/d$ 推前所得的概率。则

$$
 \boxed{\begin{aligned}
       \frac{4P_X(2d,1/2)}{K_X(2d)}
          &=\int (l(s)-q(s))\,dp_0(s),\\
       D_X(d)&=
           \frac1\pi\int_{\mathbb R}
               {\rm KL}(p_0\Vert p_t)\frac{dt}{t^2}
                    +\int R_X(s)\,dp_0(s),\\
       R_X(s)&\ge0\qquad(s>0),\\
       R_X(s_0)=0\text{ 对某个 }s_0>0
          &\quad\Longleftrightarrow\quad
                       X\text{ 的整场律为伸缩固定点}.
 \end{aligned}}                                                     \tag{1}
$$

这里 $P_X$ 为线段密度在两端取零的二重原函数，$D_X(d)=I(d)-2L(d)+4P_X(2d,1/2)/K_X(2d)$。主稿 (8) 的下盖在每一条非固定切线上对每个 $d$ 严格。右侧各量只需有限热时的高斯波。03 [单磁高斯压力 (1)](../../20261211-ising-c4-03-even-channel/support/gaussian.md) 用的是复热时的虚部趋于无穷，其[相对熵下盖](../../20261211-ising-c4-03-even-channel/support/penalty.md)及 02 [整锥熵](../../20261211-ising-c4-02-entropy/glide/entropy.md)中的整锥期望允许无穷，不能直接识别成这里的 $R_X$。以下也不取 03 [加权热波 (1)](../../20261211-ising-c4-03-even-channel/balance/thermal.md) 的长时极限。

## 固定一个动量的收缩

固定 $s>0$。令 $o_s$ 是下半平面外函数，以 $\log|o_s|$ 的 Poisson 积分及 $o_s(-iy)>0$（$y\ge0$）归一，实边模平方取 $g(s(1+t^2))$。则

$$
 \boxed{\begin{aligned}
       F_s(t)&=\frac{e^{ist\kappa}u_{s(1+it)}}{o_s(t)}
                           &&(\Im t\le0),\\
       \|F_s(t)\|&\le1, \qquad \|F_s(t)\|=1
                                      &&\text{在实边取等},\\
       R_X(s)&=\frac1\pi\int_{\mathbb R}
                 \|F_s(t)-F_s(0)\|^2\,\frac{dt}{t^2}.
 \end{aligned}}                                                     \tag{2}
$$

第一行在开下半平面全纯。核对增长和定义域。由滑动幂和磁质量 Laplace 公式，

$$
       g(s)\asymp \rho([0,\sqrt s])\asymp K_X(1/\sqrt s)/\sqrt s ,
 \qquad
    c h^{\delta_-}\le\frac{g(sh)}{g(s)}
                         \le C h^{\delta_+}\quad(h\ge1),
                \qquad 0<\delta_-\le\delta_+<1/4 .                 \tag{3}
$$

确实先以 Laplace 积分上盖累计量。以同一积分在半个距离处的值控制 $m>A\sqrt s$ 一段，支付 $e^{-A/2}$，用固定倍率幂换回即可得反向。高斯权在内段有固定下盖，其尾由指数权控制。$g$ 正且实解析，各固定阶 Euler 导数与 $g$ 的比一致有界，因多项式因子可由减半高斯权支付。$j$ 的第二式由分部积分，$\log|o_s|$ 只有对数增长，且 $|o_s(t)|\ge\sqrt{g(s)}$。实边连续性由边界的实解析性和 Poisson 积分得到，偶性给虚轴上相位选择。

关键是 $e^{(z-s)\kappa}u_z$ 在 $\Re z=x\ge s$ 至多多项式增长。用余弦支撑，做法与 03 [热波指数域 (4)](../../20261211-ising-c4-03-even-channel/balance/thermal.md#长度指数域) 相同，但细分宽度随 $x$ 变化。偶 Fourier 表示为

$$
      e^{-m^2/(4z)}
        =\sqrt{z/\pi}\int_{\mathbb R} e^{-z\lambda^2}e^{im\lambda}d\lambda .
$$

取光滑单位分割 $\chi_n((1+x)\lambda^2)$，$n\ge0$，每项支在 $[n-1,n+2]$ 内，各阶导数一致有界。令 $f_{z,n}(m)$ 为加此分割的一项。对固定 $N$，沿 $\lambda$ 分部至 $N$ 次可得

$$
        |f_{z,n}(m)|
         \le C_N (1+|z|)^k(1+n)^k
                  e^{-x(n-1)_+/(1+x)}(1+m)^{-N}
$$

其中 $k$ 仅依赖 $N$。质量上盖给 $J f_{z,n}$ 的同型范数界，长度支撑给 $\kappa\le(n+2)/(1+x)$。乘上指数后两项相抵，剩余指数至多 $C e^{-s n/(1+x)}$。对 $n$ 求和只增加 $1+x$ 的固定幂，且闭图给出所需指数域。全纯性在每个紧参数块上用固定分割即可，因为总有实余量 $s$，不微分随 $x$ 改变的分割。该论证也给用到的有限阶 $\kappa$ 矩。

现在 $z=s(1+it)$，前述增长给 $F_s$ 在下半面至多多项式增长。实边的指数是酉，向量范数恰为一。对每个单位向量作标量配对，乘 $(1+i\epsilon t)^{-N}$，$N$ 充分大，沿越来越大的下半圆应用最大模，再送 $\epsilon\downarrow0$，即得收缩。

沿 $t=-iy$ 在 $y=0+$，三项的对数模平方导数分别为 $q(s),l(s),-j(s)$。最后一项直接在边值对数减去零值后使用半平面 Poisson 核。前两项可用上面的固定分割在内紧点强微分。因此 $-\partial_y\|F_s(-iy)\|^2|_{0+}=R_X(s)$。用实轴单位范数与有界向量的 Poisson 积分，

$$
    \frac{2(1-\Re\langle F_s(0),F_s(-iy)\rangle)}{y}
       =\frac1\pi\int \frac{\|F_s(t)-F_s(0)\|^2}{t^2+y^2}\,dt .
$$

$F_s(-iy)-F_s(0)=O_s(y)$，故取极限即得 (2)。所需非负性不依赖先证主稿的整体收缩。

## 相对熵的精确余项

沿主稿的 $u,v$ 光坐标取 $a=P_u>0$，$4aP_v=k^2+M^2$。使用时间反射后的适配表示，测度为 $da\,dk/a$，$Q_-=a(Y^2+\kappa)$，$Y=i\partial_k$。时间反射只使内部磁嵌入和长度同时换为共轭表示，$g,l,q$ 及 $R_X$ 不变，因实热波与其长度范数不变。以下用反射后记号。对 $s=a/d$，主稿 $H_d(t)$ 的分子在实轴上为

$$
 \begin{aligned}
 &e^{-da} e^{ist(Y^2+\kappa)}
       e^{-k^2/(4s(1+it))} u_{s(1+it)}\\
 &\hspace{1cm}=
       e^{-d^2s}(1+it)^{1/2}e^{-k^2/(4s)}
                                  o_s(t)F_s(t).
 \end{aligned}                                                       \tag{4}
$$

平方根取 $t=0$ 为正的支。确实横向 Fourier 变换将高斯送到常数乘 $(1+it)^{1/2}e^{-s(1+it)Y^2}$，恰消去振荡。外测度换元并积分 $k$ 后置

$$
     w_d(s)=\sqrt{2\pi}\,s^{-1/2}e^{-2d^2s},\qquad
     Z_t=\int_0^\infty w_d(s)g(s(1+t^2))\,ds.
$$

于是

$$
   K_X(2d/\sqrt{1+t^2})=\sqrt{1+t^2}\,Z_t,\qquad
   dp_t(s)=Z_t^{-1}w_d(s)g(s(1+t^2))\,ds .                         \tag{5}
$$

由 (3) 所有密度正，所涉对数比皆为 $O(\log(1+t^2))$，在 $t=0$ 用 $l$ 一致有界。将 (5) 取对数，减去 $t=0$ 的值，按 $dt/(\pi t^2)$ 积分。由主稿 $I$ 的分部式和 $\frac1{2\pi}\int\log(1+t^2)\,dt/t^2=1$，得

$$
        I(d)=1+\int j(s)\,dp_0(s)
                   +\frac1\pi\int{\rm KL}(p_0\Vert p_t)\frac{dt}{t^2}.
                                                                    \tag{6}
$$

直接核验其余项。在 $\phi_d=\Psi(id,id)/\sqrt{K_X(2d)}$ 上，$P_u,P_v$ 的均值相等，总和为 $L(d)/d$。在给定 $s$ 的横高斯中 $k^2$ 的均值为 $s$。故

$$
 \begin{aligned}
  L(d)&=2d\langle P_v\rangle_{\phi_d}=\tfrac12+\int l(s)\,dp_0(s),\\
  \frac{2}{d}\langle Q_-\rangle_{\phi_d}
       &=\tfrac12+\int q(s)\,dp_0(s).
 \end{aligned}                                                       \tag{7}
$$

第一行的质量项是 $m^2/(2s)$ 的均值，第二行的横导数项为 $2s\cdot s/(4s^2)=1/2$。使用主稿 (6) 第一项，(6)–(7) 给 (1) 的两份等式。另可用 t16w 单条线段 (1) 在 $w=1/2$，将其积分变量换为 $s/2$，由

$$
       l(s)-q(s)=\frac{2s}{g(s)}
                 \mathfrak d_X\big(e^{-m^2/(4s)},e^{-m^2/(4s)}\big)
                                                                    \tag{8}
$$

核对压力系数。这里 $\mathfrak d_X$ 是参考质量导数型减真实长度型。由 (2) 和 $q\ge0$，$q$ 与 $R_X$ 都有共同有限上界。

## 单个热窗的严格性

若对某一 $s_0$，$R_X(s_0)=0$，由 (2) 和全纯性，$F_{s_0}$ 恒定。故对所有实数 $x>s_0$，有正数 $c(x)$ 使

$$
          u_x=c(x)e^{-(x-s_0)\kappa}u_{s_0}.
$$

正性由 $o_{s_0}(-iy)>0$。以 $x,y>s_0$ 的向量配对。记 $f(h)=\log\int e^{-h m^2/4}d\rho(m)$，则

$$
       f(1/x+1/y)=\log c(x)+\log c(y)
             +\log\langle u_{s_0},
                      e^{-(x+y-2s_0)\kappa}u_{s_0}\rangle .
$$

对 $x,y$ 混合微分后乘 $(x+y)^2$，得到 $h^2 f''(h)$ 只依赖 $x+y$，$h=1/x+1/y$。固定任一 $x+y>2s_0$，$h$ 取遍一段非空开区间，由实解析性 $h^2 f''(h)=\delta$ 对所有 $h>0$。解得 $f(h)=c_0+c_1 h-\delta\log h$，(3) 于 $h\to\infty$ 迫 $c_1=0$。所以 $g(s)=C s^\delta$，$\delta_-\le\delta\le\delta_+$。

这时 $o_s(t)=\sqrt{g(s)}(1+it)^\delta$。从 $F_{s_0}$ 恒定先得

$$
        e^{-s_0\kappa}u_z=(z/s_0)^\delta e^{-z\kappa}u_{s_0}
                                                    \quad(\Re z>s_0).
$$

两边在整个右半平面全纯，故也在 $\Re z>0$ 成立。对任一 $s>0$ 先在 $z=s$ 取该式，再对 $\Re z\ge s$ 用收缩 $e^{-(z-s)\kappa}$，由 $e^{-s_0\kappa}$ 单射可得
$u_z=(z/s)^\delta e^{-(z-s)\kappa}u_s$。所以所有 $F_s$ 恒定。由 (5) 所有 $p_t$ 相同，再由 (1) 已证的分解得 $D_X(d)=0$。主稿[单侧等号](../pressure.md#一侧等号恢复整场)推出整场伸缩固定。反向，主稿给固定切线上 $D_X(d)=0$，由 (1) 和 $p_0$ 的正密度、$R_X$ 的连续性即得每个 $R_X(s)=0$。

特别地，对任意 $0<s<r$ 的一次实热配对，

$$
 \boxed{\quad
 \log\|e^{(r-s)\kappa}u_r\|^2
    \le\int_{\mathbb R}\log g(s(1+t^2))
                      \frac{(r/s-1)\,dt}{\pi(t^2+(r/s-1)^2)} .
       \quad}                                                       \tag{9}
$$

只在这一个有限参数对上取等也等价于该切线固定。因为 (9) 是 (2) 在内点 $-i(r/s-1)$ 的上盖，取等时由最大模原理 $F_s$ 恒定。反向由固定点的 $R_X(s)=0$。若写 $\theta=1-\|F_s(-iy)\|^2$，$y=r/s-1$，则 $\theta\le y R_X(s)$，由 Poisson 平均以 $F_s(0)$ 代替最佳常数即可。

## 界限

(1) 区分了仅由二点确定的光向边际相对熵，与在每个动量上仍存在的长度损失。即使光向边际熵为零，也只先得到二点纯幂。新的单一充分条件是每条实际切线各有一对 $0<s<r$ 使 (9) 的反向不等式成立，或各有一个 $s$ 使 $q(s)\ge j(s)-l(s)$。到完整 C 仍用主稿的排慢漂移及正实格距换元输入。实际模型上没有证明这些反向不等式。

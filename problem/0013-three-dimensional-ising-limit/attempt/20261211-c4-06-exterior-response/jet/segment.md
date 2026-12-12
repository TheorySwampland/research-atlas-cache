# 磁极点的光线段合成

Lacia，ising-06。固定三维最近邻、单位耦合、精确临界、零场、无限体积自由态的任一实际切线 $X$，$K_X(1)=1$，不预设尺度律。采用 t16x [实菱形顶点 (1)、(5)–(7)](../../20261211-ising-kac-fold/mirror/apex.md)和[增长阶数 (1)](../../20261211-ising-kac-fold/mirror/gevrey.md)（Git blob $01a862a1$）的候选输入。仅补回常数项时另用[等虚度 (1)–(3)](pole.md)。这里给出带真实支撑的合成，未从随参数增长的支撑得到紧性。

## 结论

$2\,du\,dv-dy^2$，$p=(a,b,k)$ 的相位为 $au+bv-ky$，$D=(a+b)/\sqrt 2$ 为普通能量，$2ab=M^2+k^2$，$M$ 为全部内部输出质量。记 $n$ 为 $v$ 平移的未来零向，$p\cdot n=b$，$I_t=\{s n:\min(0,t)\le s\le\max(0,t)\}$。令 $Q_r=\{(\tau,\mathbf y):|\tau|+|\mathbf y|<r\}$ 为普通时空菱形，$V_X(O)$ 为区域 $O$ 的有界自伴元作用于真空的实闭包。下文若只用菱形网，可将 $O$ 换为任一包含所写支撑并留余量的菱形。

记 $J$ 为磁等距，$m$ 为磁输入质量，$U_q(m)=(1+m^2/q^2)^{-1}$，$A_q^l=\mu(l(qx))$，$l=\cos,\sin$。令 $\delta=\beta-1/2<1/4$。对 $q$ 充分大及 $|t|\le q^{1/20}$，置
$$
      W_q^l(t)=b^2 A_q^l J[U_q(e^{itbU_q}-1)].
$$
在外变量 $b,k$ 上取 $db\,dk/b$。存在负图向量 $Z_q^l(t)$ 及共同常数 $C$，使
$$
 \boxed{\begin{aligned}
     \|(1+D)^{-36}(Z_q^l(t)-W_q^l(t))\|
                                  &\le C q^{-4/5+\delta},\\
     \widehat h(p)Z_q^l(t)&\in V_X(Q_{r+C q^{-3/10}}+I_t)
          \qquad (h\in C_c^\infty(Q_r;\mathbb R)).
 \end{aligned}}                                                     \tag{1}
$$
$+$ 表集合和。**线段只有 $[0,t]$，没有固定倍伸长。** 任一固定时空涂抹后，第一行可换成任意固定阶的正能量图。再把 $W_q^l(t)$ 改为
$$
                \widetilde W_q^l(t)=b^2 A_q^l J[U_q e^{itbU_q}]       \tag{2}
$$
亦可，误差改为 $Cq^{-\epsilon'}$，$\epsilon'>0$ 与 $t$ 无关。此时在 $Z_q^l(t)$ 上只需加余弦的 $c_X(q)b^2 J1$，正弦不变。确实[等虚度 (2)](pole.md)及外带积分给同一负图内的幂误差，$b^2 J1$ 是带固定符号的局域实磁二阶导数。$t$ 连续变化时近似可在时空涂抹后按普通向量作连续选择。

## Bernstein 多项式与实位移

先按两份指数 $A_{\pm q}=\mu(e^{\pm iqx})$ 各自估计，再合成 $l$ 的两份实读数。令
$$
       N=\lfloor q^{1/5}/12\rfloor,\qquad d=\lambda N,\quad
                                      \lambda=1,\ldots,12 .
$$
对每个 $d$ 取
$$
 \begin{aligned}
       B_d(z,u)&=(1-u+u e^{iz/d})^d,\\
       F_{d,j}(b,t)&=\binom dj
             \left(\int_0^{t/d} e^{ibv}\,dv\right)^j,\qquad 1\le j\le d.
 \end{aligned}
$$
于是
$$
             \sum_{j=1}^d F_{d,j}(b,t)(ib)^j u^{j+1}
                          =u(B_d(tb,u)-1).                         \tag{3}
$$
每个 $F_{d,j}$ 是一枚实有号测度的 Fourier 变换，其时空支撑在 $I_t$，总变差至多 $\binom dj (|t|/d)^j$。这一步没有对 $b$ 作除法。选 t16x 的 $\kappa=2/3$，$\rho=q^{-1/3}$。在[增长阶数 (1)](../../20261211-ising-kac-fold/mirror/gevrey.md)取实波 $Z_{q,j,l}$。令
$$
        S_{q,d,l}(t)=\sum_{j=1}^d F_{d,j}(b,t) Z_{q,j,l}.             \tag{4}
$$
对每一项，先用 $h$ 涂抹，随后按上述实测度作平移平均，所有波都在 $V_X(Q_{r+4\rho}+I_t)$。对各固定 $q$，由增长阶数稿的多项式上盖，平移平均在普通空间成立。下节还要加一次实时间卷积。

## 撤去高能量

设 $R=12N$，$H=\sqrt q$。使用实偶乘子
$$
       K(s)=\operatorname{sinc}(4s/H)^{8R},\qquad
       B(D)=\frac{(\mathbf1_{[-H,H]}*K)(D)}
                                      {\int_{\mathbb R}K(s)\,ds}
$$
其中 $\operatorname{sinc}(x)=\sin(x)/x$。它是实时间半径 $32R/H$ 以内实有限测度的 Fourier 变换，因 $K$ 的反变换为区间窗的多次卷积，另一因子只乘连续实偶函数。分母 $\asymp H/\sqrt R$，由原点处的二次展开和外段的严格收缩及 $1/|s|$ 尾可见。故
$$
 \begin{aligned}
   0\le B\le1,\qquad
         1-B(D)&\le C e^{-cR} &&(0\le D\le H/2),\\
         B(D)&\le C\sqrt R(H/(2D))^{8R} &&(D\ge 2H).
 \end{aligned}                                                       \tag{5}
$$
取 $B(D)S_{q,d,l}(t)$，支撑代价为 $O(q^{-3/10})$。令 $P_L=\mathbf1_{D\le L}$。对 $L\ge c q$，增长阶数 (1) 第二行及 (4) 给
$$
    \|P_L S_{q,d,l}(t)\|
        \le C q^{B_0}(1+L)^{B_0}
           \sum_{j=1}^d\frac{(C |t| q^{5/3})^j}{(j!)^2}.
$$
在 $D\asymp L\ge c q$ 上，保留 $L$ 的衰减后，最坏的 $q$ 幂至多 $q^{(5/3+1/20)R-4R+O(1)} C^R$。故这部分在任一固定阶图中按任意逆幂消失。中段 $2H<D\le cq$ 用下面的合成后估计。

## 保留输出位移再求和

按增长阶数 (1) 首行，$D\le cq$ 上的 $Z_{q,j,\pm}$ 可换成
$$
   i^j b^{j+2} A_{\pm q} J[U_{q,w}^{j+1}],\quad
         U_{q,w}=(1+m^2/q^2-w)^{-1},\qquad w=(M^2\pm2k q)/q^2 .
$$
输出位移 $w$ 始终在 $A_{\pm q}J$ 之后代入。换入 (4) 的总误差至多 $C\exp(|t|-c_1 q^{1/3})$，由测度变差求和即可。式 (3) 给
$$
          b^2 A_{\pm q}J[U_{q,w}(B_d(tb,U_{q,w})-1)].               \tag{6}
$$
取 $c$ 足够小使 $|w|\le1/4$。在 $|w|=1/2$，$|U_{q,w}|\le2U_q$，$|B_d|\le5^d$。磁质量上盖给 $\|J U_q\|\le C q^\delta$。故在 $D\le L\le cq$ 上，先在 $w$ 圆周作向量 Cauchy 展开，再在输出代入，(6) 的范数至多 $C L^{5/2} q^\delta 5^d$，其中外变量用 $\int_{0<b\lesssim L,\ |k|\lesssim L} b^4 db\,dk/b\lesssim L^5$。因 (5) 的远段上盖从 $2H$ 起至少有 $4^{-8R}$，中段亦已按任意逆幂消失。

若 $1\le L\le 2H$，则 $|w|\le C L/q=o(1/d)$。改用 $|w|=1/(8d)$，由 $U_q\in[0,1]$，
$$
   |1-U_{q,w}+U_{q,w}e^{itb/d}|
             \le1+2|U_{q,w}-U_q|\le1+C/d .
$$
所以圆周上 $B_d$ 有绝对上盖。Cauchy 级数的非常数项在此带的总范数至多
$$
                 C L^{5/2}q^\delta dL/q
                           \le C L^{7/2} q^{\delta-4/5}.             \tag{7}
$$
这避免把 $d$ 个单项式的绝对值代价带到低能带。对于 $w=0$ 的主项，撤去 $B(D)$ 在 $D\le H/2$ 用 (5)，$D\ge H/2$ 用 $|B_d|\le1$ 和负图即可。后一处原波可在全部 $D$ 直接定义。

## 解除多项式

取实常数 $a_\lambda$，使 $\sum a_\lambda=1$ 且 $\sum a_\lambda\lambda^{-j}=0$ 对 $1\le j\le11$ 成立，固定 Vandermonde 系统可解。则对 $z$ 实、$0\le u\le1$，
$$
    \left|\sum_{\lambda=1}^{12} a_\lambda B_{\lambda N}(z,u)
                                     -e^{izu}\right|
                        \le C N^{-12}(1+|z|)^{24}.                   \tag{8}
$$
确实在 $|h|\le c_0(1+|z|)^{-2}$ 用零附近的对数，
$$
   \exp\!\left(h^{-1}\log(1+u(e^{ihz}-1))\right)
                              =\exp(izu+O(|h|\,z^2))
$$
在 $h=0$ 可去，全盘一致有界。若 $1/N$ 在半盘内，以 Cauchy 余项和上述消矩得 (8)。否则右端已可支付左边的固定上盖。代 $z=tb$，在 $D\le L$ 内花费至多 $C(1+L)^{24+5/2}q^{\delta-6/5}$，因为 $|t|\le q^{1/20}$。

取 $Z_q^l(t)=\sum_{\lambda=1}^{12} a_\lambda B(D) S_{q,\lambda N,l}(t)$。以上残差按 $D$ 的二幂带加总，(7) 与 (8) 在 $-36$ 图均可和。所有实测度平移保留的支撑恰如 (1)。证毕。

**限制。** 对紧的 $t$ 段，(1) 给共同有界的定位区域。若对 $t$ 再作无界积分，不能先把整份波送进同一个固定菱形。即使利用 $\int\widehat g(-tb)e^{itbu}\,dt=2\pi g(u)/b$（$b>0$），仍须估计归一化记录在大 $|t|$ 上的尾。

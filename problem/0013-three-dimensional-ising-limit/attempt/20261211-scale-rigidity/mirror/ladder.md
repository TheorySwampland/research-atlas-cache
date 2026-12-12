# 共同谱带的角系数及动量降阶

固定原三维最近邻模型的一枚实际切线，在增广网上去真空。用本端[任意有限宽][width]、[角矩 (1)–(8)][turn]、[质量奇次 (1)–(5)][odd]、[单磁反演 (1)][inversion]、[能量传播 (1)–(5)][tube]，02 [全角 Hankel (3)][hankel]、[速度 (1)–(4)][velocity]、[零能泛函的一维型 (1)–(2)][charge]及各自所列候选前提。记 $P_l$ 为全方向共同谱投影，$Z=\sqrt P$，$E,\mathbf p$ 是物理能量与动量，$M$ 是静止质量。采用[非稠密稿][outside]的逐门槛假设
$$
    \forall l>0\ \exists R_l<\infty,\qquad
             (1-E^S_{R_l})\Pi_t P_l=0 .                              \tag{1}
$$
不要求 $R_l/l$ 受控。由任一门槛知 $K(t)=t^{-a}$，$a=2d$，设 $\delta=(a-1)/2\in(0,1/4)$。

## 最高角系数

<!-- dag
id: mirror-angular-charge
claim: 逐门槛有限时间轴谱宽下，单磁最高角系数在每个共同低谱带上给相容 Riesz 向量。其 Z 不超过 r 的平方范数介于比较 Kelvin 值与该值乘 C_I (j+1) 的 3δ 次幂之间，δ 为磁维数减半，r 在任意正紧段 I。实际逐门槛谱宽仍待证。
use: [../traceprobe/outside.md#条件, ../traceprobe/turn.md, ../traceprobe/odd.md, ../traceprobe/inversion.md, ../../20261211-ising-c4-02-entropy/front/hankel.md]
-->

写 $\omega=\mathbf p/E$，$\mu=M/E$，$\phi$ 为动量极角，$p_\pm=p_1\pm i p_2$。单磁范数的谱测度为
$$
      E^{a-1}dE\,d\nu/\Gamma(a),\qquad
      d\nu=(a-1)\mu^{a-2}d\mu\,d\phi/(2\pi),\quad 0<\mu<1 .
$$
取 $v\in\mathscr B=\bigcup_l P_l\mathcal H$。在 $\Pi_\sigma v$ 的 $e^{ij\phi}$ 行，$j\ge0$，取 $E^j$ 项中 $p_+^j$ 的系数 $c_j(v)$。此定义由[角矩 (7)][turn]和[质量奇次 (5)][odd]给出，详见下文。记其在 $P_{r^2}\mathcal H$ 上的 Riesz 向量为 $C_j(r)$，内积第二项线性。它们随 $r$ 以正交投影相容。置
$$
 \nu_j=\int |\omega|^{2j}d\nu
           =\frac{j!\,\Gamma(1+\delta)}{\Gamma(j+1+\delta)},\quad
 p_j=2(a+2j),\qquad
 n_j=\frac{\Gamma(a)}{\nu_j(a+2j)\Gamma(a+2j)^2}.
$$
对任意正紧段 $I$，
$$
 \boxed{\qquad
     n_j r^{p_j}\le N_j(r):=\|C_j(r)\|^2
         \le C_I (j+1)^{3\delta}\,n_j r^{p_j}
                  \qquad(r\in I,\ j\ge0).
      \qquad}                                                       \tag{2}
$$
常数可依赖切线。下盖只用比较单磁带。上盖用真实共同带。这里 $p_j$ 是实数指数，与 $p_\pm$ 的动量分量有别。

### 对角质量的读法

固定 $r$，取稍大门槛 $l>r^2$ 和它在 (1) 中的宽度 $R=R_l$，可增至 $R\ge1$。由两份上游稿，
$$
     [\Pi_\sigma v]_j
        =p_+^j F_j(M,E),\qquad F_j(m,E)=
          \sum_{k\ge j} E^{k-j} b_{kj}(m/E),\qquad
                    \deg b_{kj}\le k-j .
$$
系数 $b_{kj}$ 满足
$$
   \|(1-\mu^2)^{j/2} b_{kj}(\mu)\|_{L^2((0,1),\mu^{a-2}d\mu)}
       \le C_a\,\frac{R^{d+k}}{k!\,\Gamma(a+k)}\|v\|.
$$
在 $0\le\mu\le1/2$ 去权只付 $C^j$，由该段上普通 Legendre 展开，每个单项式系数至多再付 $C^{k+1}$，可用 Legendre 三项递推控制系数绝对和。故 $F_j$ 是二元整函数，$c_j(v)=F_j(0,0)$ 在该带连续。特别
$$
                 h(s)=F_j(s^2,s^2)
$$
是偶整函数，指数型至多 $C_a\sqrt R$，**型不随 $j$ 增大**。例如对 $|s|\ge1$，用上述上盖和 $\sum_{k\ge0} x^k/(k!)^2\le e^{2\sqrt x}$，即可去掉 $|s|^{-2j}$。这些估计中用于控制型的前置常数无须精确。

对几乎每个 $m>0$，写
$$
     D_j(m)^2=\int_m^\infty |(E^2-m^2)^{j/2}F_j(m,E)|^2\,dE .
$$
有 $\int_0^\infty D_j(m)^2 m^{a-2}dm\le C_a\|v\|^2$。02 [Hankel 嵌入][hankel]在静止自旋零、普通角绝对值 $j$ 的最高行给
$$
          x^j F_j(m,m+x)
            =\int_0^{r^2} J_{2j}(2\sqrt{h x})G_m(h)\,dh,
                \qquad \|G_m\|_2\le D_j(m).
$$
确实两根角差都为 $j$，最高行的二项式因子为一，固定质量的单磁重数可在该等距变换后取。此处两份整延拓在 $E>m$ 的实半轴一致。除 $x^j$，在 $x=0$ 取值，得
$$
     |F_j(m,m)|\le
            \frac{r^{2j+1}}{(2j)!\sqrt{2j+1}}D_j(m) .               \tag{3}
$$
选择对角 $E=m$ 使此代价不含质量指数。

为从 (3) 取零点，$h(s)\operatorname{sinc}(\sqrt R s)$ 是指数型至多 $C'_a\sqrt R$ 的普通二次整函数，$\operatorname{sinc} s=\sin(s)/s$。由一维二次 Paley–Wiener 和 Cauchy，
$$
 \begin{aligned}
    |h(0)|^2 &\le C_a\sqrt R\int_\mathbb R
                      |h(s)|^2 \min(1,1/(Rs^2))\,ds\\
        &\le C_a R^{a-1} \int_\mathbb R |h(s)|^2 |s|^{2a-3}\,ds\\
        &\le C_a R^{a-1}\frac{r^{4j+2}}{(2j)!^2(2j+1)}\|v\|^2 .
 \end{aligned}                                                       \tag{4}
$$
第二行用 $-1<2a-3<0$，第三行令 $m=s^2$。与 $n_j r^{p_j}$ 相比只多 $C_a(R/r^2)^{a-1}(j+1)^{3\delta}$，由 $\nu_j\asymp(j+1)^{-\delta}$ 和两个 Gamma 因子的比值。正紧段用同一枚 $l$ 即得 (2) 的上盖。

### 比较带的下盖

令 $v=\mathsf I[(\omega_1+i\omega_2)^j g(E)]$，$g$ 支在 $[0,r^2]$。由[单磁反演 (1)][inversion]，$v\in P_{r^2}\mathcal H$。角多项式在正交第 $j$ 层，由[角矩 (5)][turn]对正热时取 Laplace 配对，
$$
        c_j(v)=\int_0^{r^2}\frac{E^{a+j-1}}{\Gamma(a+2j)}
                                  g(E)\,dE .
$$
具体可在大热时比较首项。$v$ 的范数平方是
$\nu_j\int_0^{r^2} E^{a-1}|g(E)|^2dE/\Gamma(a)$，故泛函限在这些波上的平方范数恰为 $n_j r^{p_j}$。

## 动量降阶与能量型

<!-- dag
id: mirror-angular-ladder
claim: 各最高角系数在共同带上构成的 Riesz 分布被能量的零阶符号消去。交错支撑的相邻阶读数与复横动量配对给较低阶的平方谱量。其能量型只由真实二次速度 V_0 乘径向测试导数的平方给出。
use: [mirror-angular-charge, ../traceprobe/tube.md, ../../20261211-ising-c4-02-entropy/front/charge.md#截断与精确型, ../../20261211-ising-c4-02-entropy/front/velocity.md]
-->

简写 $f C_j=f(Z)C_j(R)$，$R$ 足够大使 $f$ 支在 $[0,R)$。又写
$$
   A_j(r)=\langle C_j(r),V_0 C_j(r)\rangle ,
$$
其中 $V_0$ 是 02 [速度稿][velocity]对 $Z$ 的物理能量二次项，$0\le V_0\le1/4$，与 $Z$ 强对易。故 $dA_j\le dN_j/4$。给定实光滑紧支于正半轴的 $f$，有
$$
       \boxed{\qquad
           \|\sqrt E\, f C_j\|^2=\int |f'|^2\,dA_j .
               \qquad}                                              \tag{5}
$$
同样允许 $f$ 在零附近为常数。给定实光滑紧支 $g$，若 $f=1$ 于 $[0,\sup\operatorname{supp}g]$ 的一个邻域，则
$$
     \boxed{\quad
       \langle f C_{j+1},p_+\,g C_j\rangle
              =\int g\,dN_j,\qquad
     \left|\int g\,dN_j\right|^2
           \le\int |f'|^2 dA_{j+1}\int |g'|^2 dA_j .
          \quad}                                                    \tag{6}
$$
第一式的左边只取能量型配对。需要高阶求和时将用 $j\ge1$。

为证 (5)，对任一有限带波，$c_j(\cos(t\sqrt E)v)=c_j(v)$，因为 $j$ 行从 $E^j$ 才开始。余弦将支撑半径至多扩大 $|t|/2$，故可在小 $t$ 下将 $C_j(R)$ 放在同一份截断中，半径留出余量。完全按 02 [一维型 (1)–(2)][charge]用
$A(t)=2(1-\cos(t\sqrt E))/t^2$，得
$$
   2\langle f C_j,A(t) f C_j\rangle
        =\langle C_j(R),[f(Z),[A(t),f(Z)]]C_j(R)\rangle .
$$
右端在普通二次空间上有一致界，弱趋于 $2\int |f'|^2dA_j$，由速度稿的双对易子和有界弱延拓。左端先用 Fatou 得型域，再用谱支配得等式。允许 $f$ 在零附近为常数，因可在负半轴平滑延拓，速度式只涉及非负谱；也可对 $j\ge1$ 先截去零，由 (4) 中 $r^{4j+2}$ 且小 $r$ 共用同一 $R$，零端代价趋零。

为证 (6)，对空间单位向量 $e_i$，用 $H_i=E-p_i$，把 $A(t)$ 中 $E$ 换成 $H_i$ 得 $A_i(t)$。令
$$
           B(t)=(A(t)-A_1(t))+i(A(t)-A_2(t)).
$$
它将 $g C_j$ 送入 $f=1$ 的带内，$t$ 充分小时成立。故相邻阶配对等于 $c_{j+1}(B(t)g C_j)$。取 $t\to0$ 时，只须取 $E$ 整展开从零到 $j+1$ 阶的系数。一次项为 $p_+$，将 $c_j$ 送至 $c_{j+1}$，其余次数至少二的项各自多带 $t^2$，固定阶下趋零。于是极限为 $c_j(g C_j)=\int g\,dN_j$。物理型配对也收敛，因为 $|B(t)|\le C E$ 且 $B(t)\to p_+$。用 $|p_+|\le E$ 和 (5) 即为 (6)。没有把 $C_j$ 本身放入未截断的物理能量域。

[width]: ../traceprobe/width.md
[turn]: ../traceprobe/turn.md
[odd]: ../traceprobe/odd.md
[inversion]: ../traceprobe/inversion.md
[tube]: ../traceprobe/tube.md
[outside]: ../traceprobe/outside.md
[hankel]: ../../20261211-ising-c4-02-entropy/front/hankel.md
[velocity]: ../../20261211-ising-c4-02-entropy/front/velocity.md
[charge]: ../../20261211-ising-c4-02-entropy/front/charge.md

# 各站按自己的磁化阈值计时

Lacia，ising-max-09。候选。接 01 [实际行和 (1)–(3)][mixed]（工作稿对象 3f572d52）、[删根 (3)、(7)][inc]（545845c2）和本端[正角树权末节][tail]（fb648a62）、[矩阵单调 (4)][tube]（4352c167）、[局部 (1)–(2)](local.md)（c137f13b）。下述结论针对一条给定射线。一个站从自己的低阈值走到高阈值时，远磁标方向的导数必须增加。允许少量例外，按原列上的位置数。各站的起止时刻可完全不同。

## 量纲与结论

用[盒列 (1)](column.md)的题定原格、正虚角表 $v$、$F(v)<1$、$R\ge100N$、$s=\lfloor R/(20N)\rfloor$、$\operatorname{supp}v\subset Q_{R/8}$。只预设 $N$ 个中心 $R\le|z_j|_\infty\le2R$，$|z_j-z_k|_\infty\ge8s|j-k|$。在这里换单位，记 $g=g_R$，
$$
 \begin{aligned}
    u=xv,\qquad t&=gJ(u),\qquad T=gJ(v),\qquad 0\le x\le1,\\
    q_i(x)&=-D_i\log M(u)/g,\qquad h_i(x)=D_iJ(u),\\
    C_{ij}(x)&=\Gamma_{ij}(u)/g^2,\qquad G^*_{ij}=G_{ij}/g^2 .
 \end{aligned}
$$
$D_i$ 对原格角求导。$q_i,h_i,C_{ij}$ 均非减，$1\le h_i\le1+tq_i$，$G^*_{ij}\le C_{ij}\le G^*_{ij}+q_i q_j$。以下点号对 $t$ 求导。$v\ne0$ 时两种时间严格同序，$x_i(y)$ 表示 $q_i$ 第一次到 $y$ 的射线系数。滑动幂为 $1/2<\alpha\le\beta<1$。

存在只依模型的 $\tau,\delta,c>0$，对一切充分大实数 $b$ 满足
$$
                 b\le N^{\alpha/4},\qquad T\le b^\tau ,
$$
则除至多 $O(N b^{-\delta})$ 枚中心以外，凡 $q_i(1)\ge b$ 的中心均有
$$
 \boxed{\qquad
       \log\frac{h_i(x_i(b))}{h_i(x_i(b^{1/3}))}
                         \ge \frac{c}{\log^2 b} .
 \qquad}                                                          \tag{1}
$$
不要求高中心占全列的固定份额。在结论中 $h_i$ 从自己的起点计增量，因而可以叠用若干次。

## 不同起点的二次型

先给无须几何的估计。给一组站，各有自己的闭时间段 $[a_i,e_i]$，段内
$$
   P/8\le h_i\le8P,\quad h_i\ge1,\qquad
   q_i(a_i)\le2 b^{1/3},\quad q_i(e_i)\le2b,\qquad
   \log(h_i(e_i)/h_i(a_i))\le \Delta .
$$
这里及下文以 $t$ 为自变量时，函数省略与 $x$ 的换元。设 $E(t)=\{i:a_i\le t\le e_i\}$。对任意 $f\ge0$ 支在 $E(t_*)$，有
$$
 \boxed{\quad
     C_{ff}(t_*)\le C_0\exp(C_1\Delta\log^3 b)
                      [G^*_{ff}+b^{2/3}|f|^2] .
 \quad}                                                           \tag{2}
$$
$|f|=\sum_i f_i$。这里无需所有 $h_i$ 同时增加。

具体地，对任意支在 $E(t)$ 的非负 $w$，由 01 [实际行和 (1)][mixed]取 $\epsilon=b^{-3}$ 有
$$
       \dot C_{ww}\le
          D\sum_i w_i C_{iw}\dot h_i/h_i+b^{-3}q_w\dot q_w,
                    \qquad D=C_2\log^3 b .                         \tag{3}
$$
点号在 (3) 只作用于矩阵和单站读数。取远标、换时间及除以 $g^2$ 保持形式。该稿用的截断高度 $C\log^4(2/\epsilon)$ 可换成 $C\log^3(2/\epsilon)$，因为[正角树权末节][tail]给含磁化差平方的 $X$ 以 $C B\exp(-c s^{1/3})$ 为截尾一矩。具体地，在其 $r_i/p_i$ 第 $l$ 档、$p_i$ 第 $k$ 档上 $L_{lk}\le4\cdot2^l$，$B_{lk}\le2\dot q_{F_{lk}}/c_{\rm end}$，故在 $D2^l$ 以上仍可付 $\epsilon\dot q_{F_{lk}}/(4c_{\rm end})$。这里 $c_{\rm end}$ 为两端截断二点。余下用该稿同一几何级数求和，$k$ 只有常数个取值。

固定 $t_*,f$，在 $[0,t_*]$ 取
$$
    w_i(t)=f_i\exp\left(-D\int_0^t
                        \mathbf1_{r\ge a_i}\,d\log h_i(r)\right).
$$
写 $w=w_0+w_1$，分别限在尚未开始和已开始的站上。支撑内尚无终止的站。由 $\dot C\succeq0$ 及 (3)，几乎处处
$$
 \begin{aligned}
    \frac{d}{dt} C_{ww}
       &\le 2\dot C_{w_0w_0}+2\dot C_{w_1w_1}
              -2D\sum_{i:a_i\le t}w_i C_{iw}\dot h_i/h_i\\
       &\le 2\dot C_{w_0w_0}+2 b^{-3}q_f\dot q_f .
 \end{aligned}
$$
最后用逐项非负性。第一项积分可逐对用 Cauchy–Schwarz，因 $C_{ii}=G^*_{ii}+q_i^2$，
$$
    \int_0^{t_*}\dot C_{w_0w_0}\,dt
       \le\left(\sum_i f_i
                     \sqrt{\int_0^{a_i}\dot C_{ii}\,dt}\right)^2
       \le 4b^{2/3}|f|^2 .
$$
余项积分至多 $4b^{-1}|f|^2$。用 $w(t_*)\ge e^{-D\Delta}f$ 及逐项非负性即得 (2)。让试验权随各站自己的 $h_i$ 递减，省下把整段变动量直接吸收所需的一次对数。

## 选择例外盒

取小正数 $\tau,\theta,\zeta$ 使
$$
    \tau+\zeta<1/3,\qquad
    \tau+\zeta+2\beta\theta<1/\beta-1,\qquad \theta<1/10 .
$$
固定 $m$ 使 $m\theta>3$。选二幂尺度 $L$，$g_L/g\asymp C'_m b$，$b g\le d_m g_L$，常数见[局部 (1)](local.md)。相邻尺度可比及 $b\le N^{\alpha/4}$ 保证存在。取 $l=\lfloor L b^{-\theta}\rfloor$，则
$$
   s\ll l,\qquad l/R\lesssim b^{-1/\beta-\theta},\qquad
               g_l/g\lesssim b^{1+\beta\theta}.
$$
第一项由 $L/R\gtrsim b^{-1/\alpha}$。将不满足 (1) 且到达 $b$ 的中心按 $h_i(x_i(b))\in[P,2P)$ 的二幂档分组。在一组内按原编号从小到大选点，每选一点就跳过其后 $\lceil l/s\rceil$ 个原编号。所选 $n$ 点依新编号满足间距至少 $4l|j-k|$，该组原有点数 $\lesssim n l/s$。

各新盒 $Q_l(z)$ 用该中心从 $b^{1/3}$ 走到 $b$ 的两个时刻。由[局部 (1)–(2)](local.md)，缩小固定倍的起始半径后 $h_*\lesssim1+Tb$。故在两个时刻各自相对于中心，盒内 $q,h$ 的相对误差均为 $O(b^{-c'})$，$c'>0$。于是每站取所属盒的这段时间，满足 (2) 的全部条件，$\Delta=2c/\log^2 b$，且 $q_i(e_i)\ge b/2$。取 (1) 中 $c>0$ 充分小，使 (2) 的指数因子至多 $b^\zeta$。

## 原始命中二矩的费用

在每个所选盒内均匀放总权 $(g/g_l)^2$，相加为 $\mu$，$M_0=|\mu|=n(g/g_l)^2$。则 $M_0\lesssim1$ 且在其支撑上 $G^*_{i\mu}\lesssim1$。同盒用 $2\beta<3$，异盒按 $\sum k^{-2\alpha}<\infty$ 求和。记 $A_S=\sum_{i\in S}\mu_i\dot q_i$。任取 $S\subset E(t)$，由 01 [删根 (3)、(7) 后的求和][inc]取远标，按上述单位
$$
        A_S^2\le6\sum_{i,k\in S}\mu_i\dot q_i C_{ik}\mu_k/h_i .
                                                                    \tag{4}
$$
直接以 $y,w$ 两端的 $\sum_{i\in S}\mu_i X_i/\Gamma_{yi}$ 用 Jensen 即得。分母的指标为带 $\dot q_i$ 的那一站。

写 $A=A_{E(t)}>0$。按 $\dot q_i/(A/M_0)$ 切档。小于 $b^{-3}$ 的部分至多贡献 $b^{-3}A$。大于 $b^3$ 的站总质量至多 $M_0 b^{-3}$，故在此片内 $C\le G^*+q q^\top$ 的行和有界，由 (4) 得 $A_S\lesssim1/P$。其余 $O(\log b)$ 个二幂档内速率可比，令 $f=\mu\mathbf1_S$，由 (4)、(2) 有
$$
    A_S\lesssim \frac{C_{ff}}{P |f|}
                \lesssim \frac{b^\zeta}{P}(1+b^{2/3}M_0).
$$
加总再积分。每站的净增量至少 $b/3$，故
$$
      b M_0\lesssim (T/P)b^\zeta\log b\,(1+b^{2/3}M_0),
      \qquad M_0\lesssim (T/P)b^{\zeta-1}\log b .                 \tag{5}
$$
第二步使用 $\tau+\zeta<1/3$。该档的原始点数除以 $N$ 至多常数倍
$$
    n l/R = M_0 (g_l/g)^2 l/R
       \lesssim P^{-1} b^{1-1/\beta+\tau+\zeta+2\beta\theta}\log b .
$$
按 $P\ge1$ 二幂求和即得 (1)。这里只借用[盒列稿](column.md)的放大盒思想，不需对扣去一个方向后的余核求导。

[mixed]: ../../20261211-c4-01-dilation-order/rank/mixed.md
[inc]: ../../20261211-c4-01-dilation-order/covariance/incidence.md
[tail]: ../cycle/angle.md#回到删根命中
[tube]: ../tube.md

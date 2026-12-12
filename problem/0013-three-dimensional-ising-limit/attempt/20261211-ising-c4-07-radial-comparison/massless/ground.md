# 能量紧表示中沿一条空间直线不变的向量态

使用[局部正规表示](local.md)的普通空间 $\mathcal L$，沿实际切线 $Y_j\to Y$ 取能量紧序列。采用[双面核 (1)–(4)](kernel.md)、t13s 的[任意共同实场赔率][odds]和[重采样强收敛][resample]的候选输入。与 [Dybalski 所研究的远隔观测和可制备真空唯一性][dyb] 有关，以下用本题的条件密度直接证明，不引用一般相空间充分判据。

## 结论

任取固定空间单位矢量 $e$。若单位向量 $\xi\in\mathcal L$ 在共同有界物理能带内，且其态在每个 $x e$ 空间平移下不变，则
$$
               \boxed{\quad
        \langle\xi,\pi(A)\xi\rangle=\langle\Omega_Y,A\Omega_Y\rangle
                    \quad(A\in\mathfrak A_Y).\quad}                \tag{1}
$$
故 $P\cdot e=0$ 的谱投影在[真空中心支撑](singular.md)中。后一结论只需按能量截断这批谱向量，每份截断仍在核内；由 (1) 其循环子空间是一枚真空副本。

## 零时乘法

令 $F$ 为任意固定的实有界零时磁柱测试，$|F|\le1$，支撑半径 $r$，先取连续柱。工作在原网 $Y_j$，下标有时略去。以 $F_i$ 表在 $i a e$ 的副本，$1\le i\le N$，$a$ 足够大。令 $s>4r$，$G$ 为高度 $s$ 的整面。给定 $G$ 及此前所有片的记录，每一份 $F_i$ 的条件均值与无条件均值之差至多 $C (r/s)^\alpha$，只须 $a\ge 4s$。这是有界近端对整组远端的密度比界，按[双面核](kernel.md)从原格到实际面条件。故固定 $\epsilon>0$，先取 $s$ 大到该界小于 $\epsilon/2$，再有
$$
       \mathbb P\left(\left|N^{-1}\sum_i F_i-\mathbb EF\right|
                              >\epsilon\ \middle|\ G\right)
                                  \le C/(N\epsilon^2) .            \tag{2}
$$
逐项减去对此前记录和 $G$ 的条件均值即可用鞅差正交性。对物理能量 $\le L$ 的单位向量 $w=e^{-sD}b$，$\|b\|\le e^{sL}$，$w$ 是 $b(G)$ 条件到零时面的平均。故 (2) 所列事件在 $|w|^2$ 下的质量至多 $C e^{2sL}/(N\epsilon^2)$，用条件 Cauchy–Schwarz 即得。保持 $s$ 不变送 $N\to\infty$，不会把 $s$ 的大常数误乘到 $\epsilon$ 上。

固定这些参数先取列极限，每个 $F_i$ 给相同测试的提升，$\mathbb EF$ 也收敛。代表向量可先取略大共同能带再归一。由平移不变性，平均的态期望恰是单个期望。送 $N\to\infty$ 后再送 $\epsilon\downarrow0$，得零时乘法的 (1)。按[局部正规性](local.md)延到任一有界片上的所有有界乘法。

## 更新一枚内片

固定一枚零时正方形 $u$，以 $m$ 为直到半宽 $T$ 的同心方环，$v$ 为整张余面。$T$ 充分大。取更新 $u$、以 $u\cup m$ 为参考域的正交投影 $P_T$。乘以 $\theta=\sqrt{d\pi(du\mid m,v)/d\pi(du\mid m)}$ 后，它在 $u$ 变量中投到常数。赔率界给
$$
                    \|(1-P_T)\Omega\|\le C_u T^{-\alpha} .
$$
对满足本页前件的 $\xi$，还有
$$
      \boxed{\quad \|(1-\pi(P_T))\xi\|\le C_u' T^{-\alpha} .\quad}   \tag{3}
$$
不能直接对单片用能量截断乘回虚时指数。

在原网中同时取 $k$ 枚副本 $u_i,m_i$，相距至少 $a$，以后 $k,T$ 固定先送 $a\to\infty$。记 $m$ 为全部环，$v$ 为余面，$U=(u_1,\ldots,u_k)$，$\nu=\bigotimes_i \pi(du_i\mid m_i)$，取高面 $G$ 的高度 $s=T$。写
$$
    r=\frac{d\pi(dU\mid m,v)}{d\nu},\quad
    r_*=\frac{d\pi(dU\mid m,v,G)}{d\nu},\quad
    \lambda=\pi(dG\mid m,v).
$$
将在各片上作乘积近似，
$$
       \frac{r_*}{\sqrt r}
          =\prod_{i=1}^k h_i(u_i;m,v,G)+o_{a\to\infty}(1),\qquad
       \|h_i-1\|_\infty\le C_u' T^{-\alpha}.                       \tag{4}
$$
误差是统一本性上确界，可依赖 $k,T$。具体取 $h_i$ 为只读一枚 $u_i$ 的相应两份条件边际密度比的商，分母开平方。各边际给定 $(m,v)$ 或 $(m,v,G)$，均相对于给定自身 $m_i$ 的律。额外记录距 $u_i$ 至少 $T-O_u(1)$，由赔率的整组远端比较得到逐项界，常数与 $k$ 无关。将两份联合密度按 $i$ 作链式分解，给定先前 $u$ 后相对未额外给定的边际因子，绝对对数至多 $C_u a^{-\alpha}$，由同一个赔率比较得 (4)。这些比较允许给定两张面上的任意共同实场自旋，未要求对片迹条件自动保留逐点赔率。传递到片迹时先限 $v,G$ 在大框中，按[双面核 (3)](kernel.md)的 Bayes 商及有限矩形条件核传递，条件内有缺口允许，之后由条件鞅收敛穷尽。有限多个 $u_i$ 的联合密度可直接按上述逐项链式商传递，各项把一枚方片作近端即可。

在 $d\pi(m,v)d\nu$ 的乘积表示上，$P_i$ 是在第 $i$ 个变量中投常数。确实总变换乘 $\sqrt r$，其中第 $i$ 个条件密度平方根正是 $P_i$ 原平面公式所用者，余因子不依赖 $u_i$。$w=e^{-sD}b$ 变为
$$
                 \int b(G)\,\frac{r_*}{\sqrt r}\,d\lambda(G).
$$
将 $\prod_i(1-P_i)$ 作用到该式内部。由 (4) 每个乘积项的 $\nu$ 二次范数至多 $(C_u'T^{-\alpha})^k$，因为各因子去常数后范数至多其与一之差。误差仍为 $o_a(1)$。条件 Cauchy–Schwarz 再积分 $m,v$ 给
$$
      \left\|\prod_i(1-P_i) E_L\right\|
                 \le e^{TL}\big((C_u'T^{-\alpha})^k+o_a(1)\big).
                                                                    \tag{5}
$$

现在在目标表示中取 $N$ 份等距副本，$a$ 大使各参考域互不相交，$X_N=N^{-1}\sum_{i=1}^N (1-\pi(P_i))$。各项为对易投影。给定 $k$，(5) 对 $X_N^k$ 中所有互异的 $k$ 枚指标适用，先以重采样强收敛和[局部正规稿](local.md)取列极限。重复指标的项占 $O_k(1/N)$。于是由 Jensen 及不变性，
$$
       \langle\xi,(1-\pi(P_T))\xi\rangle^k
          \le \langle\xi,X_N^k\xi\rangle
          \le O_k(1/N)+e^{2TL}\big((C_u'T^{-\alpha})^k+o_a(1)\big)^2 .
$$
先送 $a$，再送 $N$，最后取 $k$ 次根送 $k\to\infty$，得 (3)。

## 全部局域算子

给定零时盘内任意有界元 $A$，用 $u$ 严格包住该盘。按[跨纤维稿的乘积表示](transfer.md#纤维算子和真空分离)，$A$ 在 $u$ 上是 $J_m$，因此
$$
        P_T A P_T=F_T(m)P_T,\qquad
        F_T(m)=\langle 1,J_m1\rangle,\quad |F_T|\le\|A\|.
$$
由 (3) 和真空的同一估计，两态对 $A$ 的期望各与相应的 $F_T$ 期望相差至多 $3 C_u' T^{-\alpha}\|A\|$。而 $F_T$ 是有界片上的乘法，两态期望相等。送 $T\to\infty$ 得 (1)。这一步不需要任意 Wightman 磁积都局部生成更新投影。

[odds]: ../../20261211-tangent-uniqueness/box/posterior.md
[resample]: ../../20261211-tangent-uniqueness/fk/projection.md
[dyb]: https://arxiv.org/abs/0905.2050

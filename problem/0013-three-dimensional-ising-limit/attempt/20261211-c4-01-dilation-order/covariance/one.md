# 只读给定小窗及等权平移和的首根

Lacia，`ising-01`。候选。目标为题定三维临界最近邻无限体积自由态的 [Comparator C](https://github.com/ACACIA0047/constructive-qft--comparator/blob/e07f0cf4dbf264b17777b927039162044bf287e3/problem/ising-3d/scaling-limit/statement.zh.md#c-唯一的全极限)。与[两端排名](last.md)共用阵列，但这里的**证明和判据都只需要首根**，不调用全排名最优序、任意排名严格性或极点之后的负值传递。上游仍有[短距代换 (5)][sub]、[首根恢复][recover]、[最优平均 (4)][avg]和[固定点出口 (1)][exit]，其中固定点出口依赖 07 端局部长度及有限阶共轭等工作稿。判据中所需的单侧估计尚未证明。

## 固定一个模板

令 $\mathcal K,S_t,\sigma_t,d$ 沿用[包络稿](../motion/envelope.md)。$S_t X=X(e^t\,\cdot)$，$\sigma_t$ 另用固定正探针的标准差规范，$\mathcal K$ 为该规范下全部实际切线。$d$ 为只用二点的最小平均指数，即
$$
           d=-\lim_{t\to\infty}\frac1t
                \log\max_{X\in\mathcal K}\frac{g_X(e^t)}{g_X(1)} .
$$
$g_X$ 是磁二点根。取非负非零光滑紧支体窗 $h$，最小间距 $D>0$，两个实数 $1<\rho<c$。这些量都可任意预定。允许的 $n$ 胞窗是
$$
          f=\sum_{j=1}^n h(\cdot-x_j),\qquad
                      |x_i-x_j|\ge D\quad(i\ne j).
$$
用 $F_X(w)$ 表沿 $w$ 的首个正特征根倒数。定义
$$
       R_X(f)=\frac{F_X(f)}{F_X(h)},\qquad
       U_X(f)=F_X(f)+\rho^2\frac{F_X(h)^2}{F_X(f)}
                 =F_X(h)\left(R_X(f)+\frac{\rho^2}{R_X(f)}\right).
$$
$U$ 对场单位一次齐次，且在 $R=\rho$ 光滑。当 $F_X(h)$ 固定时，$U$ 在 $1<R<\rho$ 上严格递减，在 $\rho<R<c$ 上严格递增。

**定理。** 若 C 失败，则存在 $X_*\in\mathcal K$、整数 $N\ge2$、常数 $T,\eta>0$，对每个 $n\ge N$ 有一枚允许的 $n$ 胞窗 $f_n$，使
$$
  \boxed{\quad
      1<R_{S_t X_*}(f_n)<c,\qquad
       \partial_t\log U_{S_t X_*}(f_n)+d\ge\eta
                                \qquad(0\le t\le T).
  \quad}                                                           \tag{1}
$$
可要求所有胞支撑两两分离，还可令前 $N$ 枚中心固定。选择 $c$ 任意接近一均有效，但 $N,T,\eta$ 可以依赖 $c,\rho$。

例如取 $h$ 为固定径向小球窗，$D$ 为其直径的一百倍，$\rho=3/2,\ c=2$。令
$$
  W_n(t)=
        \sup_{X\in\mathcal K,\ f:\ 1<R_X(f)<c}
            \log\frac{U_{S_t X}(f)}{U_X(f)}+d t ,
$$
这里 $f$ 只遍历允许的 $n$ 胞窗。于是
$$
 \boxed{\quad
   \text{C 成立}
      \ \Longleftrightarrow\
    \exists\,n_i\to\infty,\ t_i\downarrow0:\quad
                  \liminf_i W_{n_i}(t_i)/t_i\le0 .
 \quad}                                                            \tag{2}
$$
两列之间不要求任何速度关系。也可换成先在每个固定 $X,f$ 上取零时的右导，再取上确界、最后令 $n\to\infty$ 取下极限。C 成立时只有一枚规范切线，其裸伸缩为 $e^{-dt}X$，这些量全为零。每个 $n\ge2$ 有符合条件的窗，取远隔同形副本，严格下界 $R>1$ 由首根对非零正增量的严格响应，见[首根单纯与严格性][simple]。上界由聚类极限。反向由 (1) 在正时间段上积分。此处 C 的量词包括全部正实格距、全部混合矩及任意确定正单位的非零弱切线，使用[格距衔接][mesh]。

## 首根前的一支

写 $\widehat X_t=e^{dt}S_t X$。若 $X(l\,\cdot)/c_l\to Z$ 于 $l\downarrow0$，$c_l\asymp g_X(l)$，对任意非负非零光滑紧支宏观窗 $v$，按[前稿](last.md#一张阵列的两端)选择 $N_l$ 枚中心，最小距离至少 $c' c_l^{-1/3}$，经验测度除以 $c_l$ 趋于 $v(x)\,dx$。置
$$
   p_l=\sum_{j=1}^{N_l}h(\cdot-z_{j,l}/l),\qquad
   X_l=X(l\,\cdot)/c_l,\qquad q(t)=F_{\widehat X_t}(v).
$$
设 $D_+(V,q)$ 为首根之前的唯一解 $J_V(rh)=1/q$ 的倒数。$J$ 是磁荷商，规范一次项为 $\int h$。则
$$
   \boxed{\quad
       F_{\widehat{(X_l)}_t}(p_l)\longrightarrow
                                D_+(\widehat Z_t,q(t)),\qquad
       F_{\widehat{(X_l)}_t}(h)\longrightarrow F_{\widehat Z_t}(h).
    \quad}                                                         \tag{3}
$$
第一式即[前稿 (4)](last.md#一张阵列的两端)的第一项。只需[首根前代换 (5)][sub]。在首根前取宏观目标的稍早和稍晚两点，使两点间宏观配分恰过第一枚简单根。局部各因子均无根，故特征函数除以局部因子乘积的极限给出首根位置。固定整个时间紧段时，沿任意 $t_l\to t$ 把中心保质量伸缩并将 $h$ 换成同一紧族内的伸缩窗即可，见前稿的一致性证明。最小胞距在 $p_l$ 中趋于无穷，因 $l c_l^{1/3}\to0$。

对固定 $V$，比值 $D_+(V,q)/F_V(h)$ 随 $q$ 从零增至无穷而从一连续严格增至无穷。并且
$$
   \log\frac{D_+(V,q)}{F_V(h)}=C_V q+O_h(q^2),\qquad
        C_V>0,\qquad C_{a V}=C_V/a .                              \tag{4}
$$
按[正极点展开][pole]，若 $y=1/F_V(h)$、$p$ 是 $J_V(rh)$ 在 $y$ 的系数，按 $p/(y-r)$ 计，则 $C_V=p/y$。系数连续，普通紧单位族上展开一致，见[交错根 (1)](interlace.md)。仅使用极点左侧。

## 最优概率支撑含非固定点

由[最优平均 (4)][avg]，有伸缩流不变概率 $\pi$，使每个固定非零正窗 $w$、每个 $s$ 都满足
$$
           \int\log[F_{\widehat X_s}(w)/F_X(w)]\,d\pi(X)=0 .        \tag{5}
$$
这条式子只用连续齐次的首根读数。下面总在正时间寻找定标后的严格上升。

若某个 $s>0$ 在支撑中有 $F_{\widehat X_s}(h)>F_X(h)$，在此开条件内取负端回返的 $X$，故可令 (3) 中的 $Z=X$。这用 $\sigma_{-1}$ 的 Poincaré 回返及可数基。任取 $v$，再缩成足够小的正倍，(3) 的比值在 $[0,s]$ 中全部落在 $(1,\rho)$。当幅度趋零时，$U$ 的极限读数趋于 $(1+\rho^2)F_{\widehat Z_t}(h)$，故充分小的固定幅度已使极限的 $s$ 端严格大于零时。

否则由 (5) 和支撑定义，对全部支撑点、全部 $s>0$ 都有 $F_{\widehat X_s}(h)=F_X(h)$。因为支撑中有非固定点，[首根恢复][recover]给出某个 $s>0$ 和某个 $v$ 使 $q(s)/q(0)$ 并非在全支撑恒一。再用 (5)，可取支撑中的 $X$ 使 $q(s)<q(0)$。在 $X$ 的负端极限集中取 $C_Z F_Z(h)$ 的最大点 $Z$。该集合紧且流不变，包含于支撑，所取乘积不依赖场单位。因 $F_{\widehat Z_s}(h)=F_Z(h)$，必有 $C_{\widehat Z_s}\le C_Z$。故把 $v$ 乘充分小的正数后，由 (4) 得
$$
       1<\frac{D_+(\widehat Z_s,q(s))}{F_{\widehat Z_s}(h)}
             <\frac{D_+(Z,q(0))}{F_Z(h)}<\rho .
$$
同样可使中间全部时刻比值均小于 $\rho$。$U$ 在该区间对比值严格递减，再次得到定标后极限读数的严格增加。

## 最优概率集中在不动点

若 C 失败，按[包络稿](../motion/envelope.md#两种最优概率)取指数等于 $d$ 的不动点 $P$，由[固定点出口 (1)][exit]取 $X\ne P$，其负端趋于 $P$。令 $Z=P$，故 $\widehat Z_t=Z$。可选 $X$ 在同一条轨道上的时刻，和某个正窗 $v$，使 $q'(0)\ne0$。确实若所有窗在整条轨道上的定标首根都恒定，则[首根恢复][recover]给出 $X$ 也固定，与负端极限不同矛盾。固定光滑窗的可微性由单根及对窗伸缩微分给出。

若 $q'(0)>0$，把 $v$ 的幅度调到使 $D_+(Z,q(0))/F_Z(h)$ 在 $(\rho,c)$ 内，若 $q'(0)<0$，调到 $(1,\rho)$ 内。这由 (4) 前的全值域保证。再取固定足够小的 $s>0$，使比值在 $[0,s]$ 上保持该区间且末端与始端不同。两种情况下 $U$ 的定标极限都严格增加。此步用到了 $U$ 在 $\rho$ 两侧的两个方向，不要求出口处首根本身沿预先选定的方向变化。

## 从有限一张表到任意大胞数

以上每种情形都有同一段 $[0,s]$。先选定宏观窗，(3) 中的两个量及其差均是连续函数，极限比值在整段的 $(1,c)$ 内有共同余量。再选定足够晚的一行 $l$，使胞距达标且定标后的 $U$ 在这枚实际有限阵列上有正增量，取 $N=N_l$。对此固定阵列求导，用中值定理取一个内点，再在该处重选场的轨道时刻并改回标准单位，得 $X_*$。取足够小的 $T,\eta>0$，在 $[0,T]$ 上有 (1) 的严格比值条件及 $2\eta$ 的速度余量。此处没有对 (3) 的极限求导。

对每个固定 $n>N$，保留 $N$ 枚胞不动，把新添的 $n-N$ 枚 $h$ 向远处放置，彼此距离也趋无穷。由[前稿远移的导数传递](last.md#每加一胞只在中间插一根)，特征函数及伸缩导数在实时间紧段和复剂量紧集上一致趋于原表与新增单胞的乘积及其导数。该步只需聚类、Wick 界和[反射正平移半群][kernel]控制大间隙的导数。因原表首根倒数一致严格大于单胞的，乘积的首根只来自原表，仍是单根。隐式微分遂给新增后的 $U$ 和导数一致趋回原表。逐个 $n$ 选择有限且充分大的间距，保留 $\eta$ 余量，得 (1)。

## 不用远移导数也可作固定胞数检验

若只问存在某个 $N$ 及其一枚表在某个 $t>0$ 出现正增量，取 (3) 后的一行即可。若要求 (2) 的小步长版，也可仅用远移时的函数值收敛。每个 $n$ 取新胞距使定标对数在 $[0,T]$ 上与原表的差至多 $\eta T/10$。在这段上以 $t$ 为步长相加，末尾弃去不足 $t$ 的一段，用原表连续性及两端误差控制，充分小的 $t$ 时保留至少 $\eta T$ 的净增量。故某一步有至少 $\eta t$ 的增量。把该步的起点沿轨道改回标准单位，仍是一枚允许的切线。因而 (2) 本身也不依赖远移的导数核验。

[avg]: ../motion/envelope.md#速率与最优平均
[exit]: ../terminal/exit.md
[recover]: ../../20261211-tangent-uniqueness/field/first-zero.md
[mesh]: ../../20261211-tangent-uniqueness/transport/mesh.md
[sub]: ../../20261211-scale-rigidity/zero/ultraviolet.md
[simple]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[pole]: ../../20261211-scale-rigidity/zero/orthogonal.md
[kernel]: ../../20261211-conformal-locality/stress/kernel.md

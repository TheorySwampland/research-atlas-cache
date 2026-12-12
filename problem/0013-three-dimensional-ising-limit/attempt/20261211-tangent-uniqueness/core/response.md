# 临界等温线与跨尺度平方泡

沿用[正场反泡估计](../field/positive-field.md)的记号，$u_R=\sum_{Q_R}G$，$v_R=u_R/R^3$，$b_R=(R^3u_R)^{-1/2}$，$B_R=\sum_{Q_R}G^2$，$J_R=u_R^2/R^3$，$w_R=B_R/J_R$。半径取实数 $R\ge1$。方程 $m(h)$ 是临界无限体积齐次正场磁化。以下结果只用该稿 (1) 和[全尺度比较](../../20261211-critical-magnetic-path/paper/scale.tex)，不需要已选出任何切线或指数。

定义
$$
 D_R=\frac{m(b_R)^3}{b_R}.
$$
由 $b_R^{-1}v_R^{3/2}=J_R$ 以及 $w_R\gtrsim1$，(1) 给出
$$
 cJ_R\le D_R\le C B_R.                                           \tag{1}
$$
而原格壳和给出
$$
 cJ_R\le B_{2R}-B_R\le C J_R,\qquad
 B_{2^n}\asymp\sum_{j=0}^nJ_{2^j}.                              \tag{2}
$$
其中下界用每个壳点的两点函数至少为 $q(\lceil6R\rceil)\gtrsim v_R$。各量在固定倍数区间内双侧可比。对 $D$，这来自 $m$ 递增且 $m(h)/h$ 非增。

## 四个等价命题

1. $\sup_{R\ge1} w_R<\infty$。
2. 存在 $\delta>0$ 使 $u_t/u_r\gtrsim(t/r)^{3/2+\delta}$ 对 $1\le r\le t$ 成立。
3. 存在 $\alpha>0$ 使 $D_t/D_r\gtrsim(t/r)^\alpha$ 对 $1\le r\le t$ 成立。
4. 存在 $\gamma<1/3$ 及 $h_0>0$ 使
   $$
   \frac{m(H)}{m(h)}\le C (H/h)^\gamma \quad(0<h\le H\le h_0).
   $$

由 1 和 (2)，$B$ 每次加倍至少增长固定比例，且 $J\asymp D\asymp B$，得到 2 和 3。反向 2 使 (2) 的和可用几何级数上盖，给出 1。

**3 推 1 是用到正场上界的方向。** 简写 $B_j=B_{2^j}$ 等，仅在本段下标为二幂序号。对任意 $k\le n$，由 3 和 (1)，
$$
 B_k\le C\sum_{j\le k}D_j\le C'2^{-\alpha(n-k)}D_n
       \le C''2^{-\alpha(n-k)} B_n.
$$
取固定 $L$ 使 $C''2^{-\alpha L}<1/2$，则 $B_n/2\le B_n-B_{n-L}\lesssim_L J_n$。有限首段吸收入常数。这一步只需 $J\lesssim D\lesssim B$，无需先假定 $D\asymp J$。

最后 $b_r/b_t\in[(t/r)^{3/2},C(t/r)^{5/2}]$，且
$$
 \frac{D_t}{D_r}=\frac{b_r}{b_t}\left(\frac{m(b_t)}{m(b_r)}\right)^3.
$$
所以 4 给 3，反向可先把 $\alpha$ 减小到 $(0,1)$，再取 $\gamma=(1-2\alpha/5)/3$。二幂场值 $b_{2^j}$ 的相邻比有统一上界，单调性补齐所有正小场。对足够小场成立时有限半径的常数同样可补。

## 仅需一个场强比

4 等价于存在某个固定 $A>1$ 使
$$
 \limsup_{h\downarrow0}\frac{m(Ah)}{m(h)}< A^{1/3}.               \tag{3}
$$
从 4 取足够大的 $A$。反向以严格较小的幂 $A^\gamma$ 上盖所有足够小场的比，迭代并利用单调性。因而若 $w$ 无界，每一给定 $A>1$ 的上极限都至少是 $A^{1/3}$。采用 [t13d](../../20261211-critical-magnetic-path/ATTEMPT.md) 后，$u_R\gtrsim R^{3/2+\epsilon}$ 使 $m(h)\gtrsim h^{\gamma_0}$，$\gamma_0=(3/2-\epsilon)/(9/2+\epsilon)<1/3$，迭代又给
$$
 \liminf_{h\downarrow0}m(Ah)/m(h)\le A^{\gamma_0}.
$$
因此任意一个 $A>1$ 的实际倍场比有极限，就排除了 $w$ 无界，亦排除了原磁场的所有高斯切线。后一推论用[有限图四阶下界](../../20261211-critical-magnetic-path/paper/fourth.tex)和[窗比较](../../20261211-critical-magnetic-path/paper/field.tex)，在每个充分大的实半径上有 $-\kappa_4(X_R(f))\gtrsim_f w_R^{-1}$，$f$ 为任意非零非负 Schwartz 窗。实际倍场比的极限尚未证明。

## 两个对数指数的反向推论

若 $m(h)=h^{\gamma+o(1)}$，$0<\gamma<1/3$，则
$$
                  u_R=R^{p+o(1)},\qquad p=3(1-\gamma)/(1+\gamma).
$$
确实，由 $J_R\lesssim D_R=(R^3u_R)^{(1-3\gamma)/2+o(1)}$ 直接得 $u_R\le R^{p+o(1)}$。为证下界，任取 $0<\epsilon<1$，令 $s=R^{1-\epsilon}$。对 $1\le t\le s$，$D_t/D_R\le R^{o(1)}(t/R)^{3(1-3\gamma)/2}$，其中误差对全区间一致，因为 $|\log b_t|\le C\log(2R)$ 且任一固定首段可单独吸收。故 $B_s=o(D_R)$。于是 $D_R\lesssim B_R-B_s\lesssim(1+\log R) R^{3\epsilon} J_R$，末步按二幂壳分割并用 $u_t\le u_R$。让 $\epsilon\downarrow0$ 给出 $D_R=R^{o(1)}J_R$，解回即得所述指数。正向见[正场稿](../field/positive-field.md)。这里没有以对数指数存在代替正则变化。

这些等价关系保留了唯一性问题的两个层次。即使 (3) 成立，也还要选定所有固定倍率的协方差比和高阶分离磁矩。

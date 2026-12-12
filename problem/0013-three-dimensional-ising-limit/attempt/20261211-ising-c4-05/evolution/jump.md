# 正梯度核的所有有限矩与一步位移的双侧量级

**条件证明，ising-c4-05。** 用[粗糙壁 (1)](rough.md)、[连续披露核 (1)–(4)](reveal.md)、[对数矩 (5)](ratio.md)、[Doob 比值 (2)–(3)](doob.md)及[局部密度 (3)–(4)](balance.md)。记 $\mu=\nu_\xi=T(\xi,d\eta)$，$K_{ij}^\xi=\Gamma_\xi(\sigma_{u_i},\sigma_{u_j})$，$d=1+|i-j|$，$\alpha_j^\xi(d)$ 为以 $u_j$ 为根、给定底面 $\xi$ 的侧顶振幅。任意 $q\in[1,\infty)$，
$$
  \boxed{\quad
    E_\mu W_{ij}^\xi=K_{ij}^\xi,\qquad
    \|W_{ij}^\xi\|_{L^q(\mu)}\le C_q K_{ij}^\xi,\qquad
         P_{ij}(\xi,\Omega)\asymp\alpha_j^\xi(d)^2 .
  \quad}                                                           \tag{1}
$$
这里 $P=M Q$ 为[向前 Doob 核](doob.md)。这是给定任意一张底面时的双侧界。按原层律或起点的任一固定实幂局部重权平均，均有
$$
       \boxed{\qquad E_{\rho_{a,i}}P_{ij}(\xi,\Omega)
                        \asymp_a (1+|j-i|)^{-3} .\qquad}            \tag{2}
$$
这些平均律未必是从标记位置看图样时的环境链不变律。

## 披露后的两站核

仍按[披露稿](reveal.md)的速率二时钟、历史 $\mathcal F_s$ 和后验 $\mu_s$。在时刻 $s$，给所有未冻结站加场 $s$，已冻结站保持钉负。将这套场代入[粗糙壁稿](rough.md)的两端重置核，记结果为 $K_s(i,j)$，任一端已冻结时定义为零。则
$$
       K_0(i,j)\asymp K_{ij}^\xi,\qquad K_s^2\le C K_s               \tag{3}
$$
逐项成立。对任意有限确定时刻 $u\ge s$，
$$
    \boxed{\quad
       \big(E[K_u(i,j)^q\mid\mathcal F_s]\big)^{1/q}
                                    \le C_q K_s(i,j).
    \quad}                                                         \tag{4}
$$
当两端都未冻结，暂且不看 $i,j$ 自己在 $(s,u]$ 内的披露，令 $\bar K_u$ 是按其余站披露后、仍以两端重置的核。显然 $K_u\le\bar K_u$。

在给定 $\mathcal F_s$ 后先改用将这两个端点场置零的初始律。实际初始律相对该律的密度有一致上盖，即使 $s$ 很大，因置零后两站四项均有固定正下界。只继续披露其余站，那么其后验在时间 $u$ 正给出 $\bar K_u$ 的模型。故
$$
                      E[\bar K_u\mid\mathcal F_s]\le C K_s(i,j).
$$
确实原两根的协方差至少为后验协方差的均值。两根的后验磁化都随披露负站集合增大而不增，该集合有 FKG 正关联，因为由初始负号和独立时钟的递增函数产生。若 $i=j$ 用全方差即可。

在实际初始律下，$\log\bar K_u$ 只依赖其余各站负号及独立的是否在 $(s,u]$ 响铃的指标。每一坐标的振荡至多
$$
                    C(d_{ik}^{-p}+d_{jk}^{-p})
$$
由[粗糙壁 (1)](rough.md)。后验 $\mu_s$ 有一致 Poincaré 界。具体地，$s$ 在固定有界区间内时按[条件层方差证明](../layer.md)使用有界的初场和统一的额外终点场。$s$ 足够大时直接满足该稿的强场收缩条件。第一层任意冻结集合不改变常数。将独立时钟纳入只需一次全方差和独立变量的逐站条件方差上界。于是按[相邻层对数矩 (5)](ratio.md)的证明，先将两端固定大半径内的有限组输入填成固定值以保证余下平方振荡和充分小，再以固定费用换回，得中心化对数的任意固定指数矩上盖。用 Jensen 及刚证的一阶界即得 (4)。

上述推导可直接在无限第一层使用。给定全部披露历史的后验取加场和删点版本，理由是先只披露有限方片，用条件概率的塔式法则及远壁影响一致消失，再由鞅收敛取极限。未披露站的下一段时钟由无记忆性独立。$\bar K_u$ 固定两端时有统一正下界，允许依赖端距，沿第二层有界路径即可。因此该对数没有可积性问题。

## 有序乘积

[披露稿](reveal.md)中非对角换位系数还满足
$$
                  A_{ij}(s)\le C e^{-2s} K_s(i,j).
$$
确实，两端未冻时将 $\mu_s$ 的这两站自身场撤为零。交叉比不变，重置表四项有一致正下界，故交叉比对数至多 $C K_s(i,j)$。恢复原场后行列式上盖因此多 $e^{-4s}$，而 $p_j(s)\gtrsim e^{-2s}$。

给定 $0\le s\le s_1<\cdots<s_m$，由 (3)–(4) 得
$$
 \left(E\big[(K_{s_1}\cdots K_{s_m})_{ij}^q
                               \mid\mathcal F_s\big]\right)^{1/q}
                              \le C_q^m K_s(i,j).                  \tag{5}
$$
从右往左归纳。在 $\mathcal F_{s_1}$ 下，条件 Minkowski 和归纳假设将去掉首项的乘积在每个 $k,j$ 处以 $C_q^{m-1} K_{s_1}(k,j)$ 上盖。再乘第一项并求 $k$，由 $K_{s_1}^2\le C K_{s_1}$ 代回，最后用 (4)，调整 $C_q$。可先截断位置和再用单调收敛。此处没有对 $m$ 个因子分别取 $mq$ 次矩。

在有序指数 $\Psi_{ij}(\infty)$ 的非负路径级数中，把停留因子置一作上盖。$m$ 次换位贡献的 $L^q$ 范数至多
$$
           C_q^m K_0(i,j)\int_{0<s_1<\cdots<s_m}
                         e^{-2\sum s_a}\prod_a ds_a
                 =\frac{C_q^m}{2^m m!}\,K_0(i,j)
$$
用 (5)。零次换位只在 $i=j$ 出现，由有限能控制。因此 $\|\Psi_{ij}(\infty)\|_q\le C'_q K_{ij}^\xi$。在[披露稿 (4)](reveal.md)中将终点 $j$ 强制填正，按 $\mu$ 积分时的费用仅为底层单站有限能给出的常数。再用 Jensen 便得 (1) 的核矩上盖。首个等式是在[披露稿 (1)](reveal.md)中取 $g=\eta_j$。

## 位置与图样

有 $Q_{ij}(\xi,\eta)=r_{ji}(\xi) Q_{jj}(\xi,\eta)$，由[Doob (2)](doob.md)的有限商取极限。$Q_{jj}$ 与其倒数在 $\nu_\xi$ 有统一二阶矩。故
$$
 E_\mu[W_{ij}^\xi Q_{jj}]
             \asymp K_{ij}^\xi .
$$
上盖直接用 Cauchy。下盖先以同一方法上盖 $E_\mu[W_{ij}^\xi / Q_{jj}]$，再将这两项乘积下盖于 $(E_\mu W_{ij}^\xi)^2$。据此
$$
       P_{ij}(\xi,\Omega)
          \asymp r_{ji}(\xi)K_{ij}^\xi
          \asymp \frac{\alpha_j^\xi(d)}{\alpha_i^\xi(d)}
                       \alpha_i^\xi(d)\alpha_j^\xi(d).
$$
末式用[相邻层 (2)](ratio.md)和[两根比较](../wall.md)。这证明 (1)。顺带得到每个有限 $q$ 的一致估计
$$
  \left\|
     \frac{d P_{ij}(\xi,\cdot)}
        {P_{ij}(\xi,\Omega)\,d T(\xi,\cdot)}
  \right\|_{L^q(T(\xi,\cdot))}\le C_q ,
                                                                    \tag{6}
$$
由两个因子的 $2q$ 矩。即使位移很远，给定位移后的新整层也只付固定的正阶密度费用。

最后 $\alpha_j^\xi(d)$ 可在固定倍常数内换成半径 $c d$ 的振幅。由[实幂重权 (3)](balance.md)，在起点 $i$ 的 $Q_{2d}$ 上，$\rho_{a,i}$ 相对原律的密度与 $\alpha_i^\xi(c d)^a/E_\pi\alpha_i^\xi(c d)^a$ 双向可比。取 $c$ 小，两个局部振幅的底面支撑分开，用全格相对混合即可将期望化为 $E_\pi(\alpha_j^\xi(c d))^2\asymp d^{-3}$。有界小距离直接用有限能。得 (2)。

## 同一密度的逆矩

事实上有更强的双向版本。对每个有限 $q\ge1$，
$$
       \left\|K_{ij}^\xi/W_{ij}^\xi\right\|_{L^q(\mu)}\le C_q .
                                                                    \tag{7}
$$
因而 (6) 中整个密度的倒数也在 $L^q(T(\xi,\cdot))$ 有一致上盖。在给定位移后的整层分布中计算逆密度的 $q$ 次矩亦然，由换测度即可。

只须处理 $i\ne j$。记 $G_s(i,j)=\operatorname{Cov}_{\mu_s}(\eta_i,\eta_j)$，冻结时为零。在 $0\le s\le1$ 有 $G_s(i,j)\asymp K_s(i,j)$，即使两端相同也成立。这由两端额外场有界得到。披露公式给
$$
 E G_s(i,j)=G_0(i,j)
       -\int_0^s E\sum_{l\ {\rm 未冻结}}
           \frac{G_t(i,l)G_t(l,j)}{2p_l(t)}\,dt .
$$
和式逐图样至多 $C G_t(i,j)$，用 $p_l(t)$ 的下盖及 (3) 的卷积。该式在无限层也成立。先在有限宿主计算再取极限，和式以未删半空间的 $C H_{il}H_{lj}$ 逐项控制，有限个后验边际按[连续披露稿](reveal.md)中的有界时长连续性传递即可。因此 $E G_s(i,j)\ge c G_0(i,j)$。

继续以 $\bar K_s$ 表两端从未冻结时、按其余站披露得到的重置核。由 $K_s\le\bar K_s$，其均值至少 $c K_{ij}^\xi$。前面证明 (4) 时已得 $\log\bar K_s$ 减去均值的正负任意固定阶指数矩界，故
$$
       E[(K_{ij}^\xi/\bar K_s)^q]\le C_q\qquad(0\le s\le1).
$$
这个核不读两端自己的自旋与时钟。

在[连续披露稿 (4)](reveal.md)的 $\Psi_{ij}$ 中，只留一次换位 $i\to j$，时刻 $s\in[0,1]$。终站 $j$ 已强制填正，最后停留指数有固定正下盖。起点 $i$ 即使取负，只须其时钟在 $s$ 前未响，概率至少 $e^{-2}$，此时第一段停留因子也有固定正下盖。在两者都未冻结时，$A_{ij}(s)\ge c\bar K_s(i,j)$。由于这份核不读两端，(4) 给出
$$
      W_{ij}^\xi(\eta)\ge
             c\int_0^1 E_{\rm clock}[\bar K_s\mid\eta]\,ds .
$$
对负幂作 Jensen 即得 (7)。最后 $Q_{jj}$ 有同样的逆矩界，且 $Q_{ij}=r_{ji}(\xi)Q_{jj}$，合 (1) 即得 (6) 的逆矩版本。

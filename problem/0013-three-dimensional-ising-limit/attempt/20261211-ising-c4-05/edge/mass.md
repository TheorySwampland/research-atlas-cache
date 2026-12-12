# 最高点周围的压力质量

**条件证明。** 使用[两端乘积 (2)](cone.md)、[最浅根对数 (1)](transfer.md)、[有限板 (3)](slab.md)、[周期共轭](../stationary/dual.md)、[近平片薄层](../stationary/insert.md)。本页所用 $h$ 向下表示深度，$\min h=0$，周期 $P$，$h(0)=0$。$c(f)$ 表向上高度的周期单胞容量，$f=-h$；容许任意格胞放大倍率及共同子列极限。$p$ 为 $c$ 在 $f$ 处的任一整格支撑向量，故 $p\ge0$、$\sum p_i=c_0P^2$。记 $Q_s$ 为水平原点半宽 $s$ 的方片，$p(Q_s)$ 只计一次。

## 任意方片的下盖

对 $1\le s\le P/8$，
$$
 \boxed{\quad
       p(Q_s)\ge c s^2\exp\left(
             c\sum_{|y|_\infty\ge C_* s}
                     \frac{d_h(y)}{(1+|y|_\infty)^3}\right).
       \quad}                                                        \tag{1}
$$
求和在整张周期提升上进行。先按倍率一证明。按支撑性，
$$
        s p(Q_s)\ge c(f)-c(f-s\mathbf1_{Q_s,\mathrm{per}}).
$$
右边至少为单独降低一片的成本，因为在所有副本降低后逐一填回，每步的共同正钉不多于只降低此片时。用[周期 (1)](../stationary/period.md)之前的整图遍历即可。

记 $D$ 为原图，$D'$ 为单独降低一片后。向 $D'$ 补回中央一列的顶部一段长度为 $s$ 的竖直正线段，已经使原点上方高度 $s$ 的磁化增加至少 $c g_s$。确实，在高度为 $\delta s$ 处，原律有半宽 $c s$ 的清洁盒，磁化至多 $C g_s$；补线后由[单柱稿的短段下盖](../hull.md)至少为 $c' g_{\delta s}$，取 $\delta$ 充分小。沿轴用内区 Harnack 传到高度 $s$。小 $s$ 由有限能。于是以该高度作[中转 (1)](../relay.md)得远端增量至少
$$
             c\,\chi_{D'}(\sigma_{w_s})/g_s
                \ge c\,\chi_D(\sigma_{w_s})/g_s ,
                   \qquad w_s=(0,0,s).
$$
小 $s$ 时可先取高度为 $s$ 的充分大固定倍。

将 $D$ 在 $Q_{C_*s}$ 以内的洞全部填平，得 $D_0$。用 GHS，再用[局部平壁 (2)](flat.md)于 $w_s$，得上述下盖至少为 $c s^3 b_{D_0}$，其中 $C_*$ 固定充分大。由[最浅根对数 (1)](transfer.md)，这给 (1)，因为 $|y|\ge2C_*s$ 时填平后的 $d$ 至少为原值的一半。常数 $C_*$ 可加倍。

倍率为 $a$ 时用半宽和降幅可比于 $as$ 的细片，中心移至原胞中央。由每个粗胞的中央子站的 $d$ 下盖，或直接在 $D_0$ 用[最浅根传递](transfer.md)的整胞版本，得到同一结果。费用除以 $a^3$，支撑性仍在粗表的整数移动上使用。子列极限保留所有这些单胞不等式。

## 近均匀块上盖

现在设周期胞分组，每组周期直径至多 $l$，每组均压至多 $(1+\epsilon)c_0$，$0\le\epsilon\le1$。写 $b=1+l$。有绝对 $C,\beta>0$，若 $C b\le R\le P$，
$$
 \boxed{\quad
    \frac{\max_{Q_R} d_h}{R}
               \le C\left(\epsilon^{1/3}
                       +(1+\log(R/b))^{-\beta}\right).
       \quad}                                                        \tag{2}
$$
这是相对于最高点的局部结论；压力可以在组内不均，甚至允许零坐标。

由 $p(Q_s)\le(1+\epsilon)c_0|Q_{s+l}|$ 及 (1)，在 $P\ge 16b$ 时
$$
                 \sum_{|y|\ge Cb}\frac{d_h(y)}{(1+|y|)^3}\le C .
$$
从而二幂 $s\ge b$ 中至多有 $C u^{-3}$ 档满足 $\max_{Q_s}d_h>u s$，$0<u<1$。理由是 $d_h$ 为 $1$-Lipschitz，且在原点为零；对这样的档，$Q_{2s}$ 内 $\sum d_h\ge c u^3 s^3$。将 $Q_{Cb}$ 内的贡献先以 $d_h(y)\le |y|$ 上盖，对 $s\ge b$ 的档求和，此部分只付常数。

若某 $y\in Q_R$ 有 $d_h(y)\ge\delta R$，$0<\delta\ll1$，则该处至少有一个开口和深度都可比于 $\delta R$ 的方洞，距原点至少 $\delta R/2$，可取其中央子洞。考虑
$$
         b\ll s\ll \delta R,\qquad \max_{Q_s}d_h\le u s
$$
的二幂档。以局部尺度 $s$、网距 $\lceil us\rceil$ 补[有限板](slab.md)，记其中心系数为 $A$。板远离该方洞，故
$$
                              A\ge1+c\delta^3.                     \tag{3}
$$
确实只保留该方洞、其余都补全正壁，会使系数减小。对所得图用[最浅根传递 (1)](transfer.md)，单洞的加权和至少 $c\delta^3$。这一比较也适用于任意整胞倍率。

取 $m=\lfloor \tau s\rfloor$，$t=\lfloor\rho m\rfloor$，$\tau,\rho$ 小。将 $Q_m$ 降低 $t$ 得
$$
 \begin{aligned}
         t p(Q_m)
           &\ge c(f)-c(f-t\mathbf1_{Q_m,\mathrm{per}})\\
           &\ge A\left[
              c_0 t |Q_m|\big(1-C\tau^\gamma
                          -C\rho\log(2+1/\rho)\big)
                       -C\sqrt{u+1/s}\,s^3\right].               \tag{4}
 \end{aligned}
$$
后一行先只降一片，再将实际的终图与补板后从水平面开 $t$ 深的同片比较。后者正钉更多，故只须从其开洞费用中减去原图的补板费用。开洞费用由[平壁局部标定](flat.md)和[薄层 (3)](../stationary/insert.md)得到。此处减去的费用是相对当地 $A$ 的量，不含 $P/s$。若有整胞倍率，在对应的细表补板，网距至多 $C a(us+1)$，用细半宽 $as+O(a)$ 计算。$m,t$ 的片仍按粗胞对齐，各常数一致。

由 (3)、(4)，只要 $\epsilon\le c'\delta^3$，就不允许存在上述档。具体可先取 $\gamma\le1$，$\tau=c_1\delta^{4/\gamma}$，$\rho=c_1\delta^4$，再取 $u=c_2\delta^K$，$K=24+32/\gamma$，要求 $s\ge C_2 b\delta^{-K}$ 且 $s\le c_2\delta R$。用 $p(Q_m)\le(1+\epsilon)c_0 |Q_{m+l}|$ 即与 (4) 矛盾，常数先后取到充分小或充分大。这个范围内每个二幂档都须有 $\max_{Q_s}d_h>us$。坏档总数上盖于是给
$$
                     \log(R/b)\le C\delta^{-3K}.
$$
以 $\delta$ 取为 $\max_{Q_R}d_h/R$ 与小固定数的较小者，得到 (2)。$P$ 有界于 $b$ 的固定倍时调整常数即可。

(2) 仍未保证尺度与单组直径可比时的近平片。特别在[方块同步检验](../stationary/block.md)中，测试支撑要求处在同一组内，此处尚不能直接套用。

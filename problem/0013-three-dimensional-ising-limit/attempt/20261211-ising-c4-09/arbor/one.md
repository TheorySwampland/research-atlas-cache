# 有限近根数下的单点双向比较

Lacia，ising-max-09。候选。用[斜率 (1)–(3)](slope.md)、[逐倍增长 (1)–(2)](../projection/growth.md)、04 [混合导数 (1)][relay]（12ef8741）及 01 [矩阵正谱 (1)][pencil]（a233316e）。本稿按一份给定输入的真实根计，靠近一的一个固定宽度内只有有界多根时，比较常数与首根余量、磁荷大小和其它根数无关。

## 单点

沿用[分带 (1)](../projection/band.md)的原格。若用任一实际磁切线及正的场单位，则 $g$ 取该场 $R$ 尺度二点根。$v$ 是 $Q_{R/8}$ 中非负有限格表或有界紧支体窗，$F(v)<1$，$R\le |i|_\infty\le2R$。置
$$
   q(x)=-D_i\log M(xv)/g,\qquad
   T(x)=gJ(xv),\qquad h(x)=D_i J(xv).
$$
实切线用该无源位置的单点插入。令 $0<\delta\le1/2$，$m$ 数 $M(zv)$ 的正倒根平方在 $[1-\delta,1)$ 的个数，$D=1+m+\log(1/\delta)$。存在模型常数 $C$，使
$$
 \boxed{\quad e^{-CD}(1+T(x))^2\le h(x)
          \le 1+T(x) q(x),\qquad
     e^{-CD}(1+q(x))^2\le h(x)\quad}                                \tag{1}
$$
于 $0\le x\le1$。原格第二个下盖把 $q$ 换成 $\min(q,a/g)$，$a$ 为[逐倍增长](../projection/growth.md)的小格常数。于实际切线上对所有 $T=T(1)>0$ 有
$$
                e^{-C'D}T\le q(1)\le e^{C'D} T .                  \tag{2}
$$
$T$ 在充分小的固定区间时，(2) 由 05 [清洁点 (1)][point]和 01 [单腿 (4a)][leg]成立。其它情形由 (1) 及 (4a) 直接得出。确实 $T\ge1$ 且 $e^{-CD}(1+T)^2\ge2$ 时由首项得下盖，$T$ 尚未达到这个门槛时常数下盖足够。上盖解 $e^{-CD}q^2\le1+T q$。

## 证明

先作原格，写 $z=1-x^2$，$r=-\log z$。由[分带 (1)](../projection/band.md)，
$$
   h(x)=1+x^2\left|\int(1-d+dz)^{-1}\,d\sigma(d)\right|^2,\qquad
                     \int|d\sigma|\le C_0 .
$$
这里 $d$ 是正倒根平方，分母末项为 $d$ 乘 $z$。仅保留 $d\ge1-\delta$ 的原子为标量有理式 $W(z)$，两次数至多 $m$。删去的部分模至多 $C_0/\delta$。对 $x\ge1/2$ 且 $\sqrt h\ge4(1+C_0/\delta)$，$|W|$ 和 $\sqrt h$ 在固定倍数内。

取 $U=T$ 或 $q$，$V=\sqrt h$，均按 $r$ 参数化。由两份对角正谱，$U(1/2)$ 在 $x$ 坐标下有界，且对 $x\ge1/2$，
$$
          0\le\frac{d\log U}{dr}\le 1+\frac{z}{2(1-z)} .
$$
最后一项可积，因每一分式的 $d z/(1-d+dz)$ 至多一。对 $U=T$，在 $T$ 超过固定常数后用[联合增长 (6)](joint.md)中的同一混合导数下盖，这次把 $a$ 取 $v$、$b$ 取 $i$，共同宿主改为 $Q_{2R}$。对 $U=q$，从固定常数到格上限用[逐倍增长 (2)](../projection/growth.md)的任意两剂量式。故两种情形都有
$$
             U(r')/U(r)\le C (V(r')/V(r))^C
                               \qquad(r'\ge r),
$$
只要两次磁化都在上述范围内。$V\ge1$。选 $U_*=C_1\delta^{-C_2}$ 充分大，则 $U\ge U_*$ 时两者保证 $x\ge1/2$ 及所需的 $\sqrt h$ 门槛。自首次达到 $U_*$ 以后用[斜率 (2)](slope.md)，即得 $U\le e^{C(1+m)}U_* V$。此前用 $V\ge1$，超过格上限时用 $V$ 非减。便有 (1)。

传实际切线可先固定 $R,v,i$，在格胞近似时把 $\delta$ 减半，近根计数不会超过原来所取的 $m$，由配分整函数紧开收敛。点的方向读数按[逐倍增长末节](../projection/growth.md)传递。相同原因使 $a/g$ 的格上限在目标单位中趋于无穷。

本稿允许 $m$ 有界且任意近根碰撞。$m$ 随行无界时不能直接用 (2) 取得外壁的统一费用。它控制单点的量，未给任一固定壁上全部条件图样的线性上盖。

[relay]: ../../20261211-scale-information/gap/relay.md
[pencil]: ../../20261211-c4-01-dilation-order/rank/pencil.md
[point]: ../../20261211-ising-c4-05/zero/point.md
[leg]: ../../20261211-c4-01-dilation-order/covariance/interaction.md

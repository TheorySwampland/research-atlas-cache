# 删图中远源磁腿的内点 Harnack 比较

固定原三维最近邻、零场、临界自由态。记 $B_r(o)=\{x:|x-o|_\infty\le r\}$，$q(r)=G(0,r e_1)$（整数半径）。在有限零场自由图 $T$ 上写 $Q=G_T$。先允许 $T$ 为原格的任意有限子图，保留的键强可任意减弱。称立方内完整，指其所有站和内部最近邻键均以原来的强度保留。

**定理。** 存在绝对常数 $L,C<\infty$。若 $r\ge1$ 为整数，$B_{Lr}(o)$ 内完整，$y$ 在该盒外，则
$$
             \max_{z\in B_r(o)}Q(y,z)\le C\min_{z\in B_r(o)} Q(y,z).         \tag{1}
$$
两端均为零也允许。尤其当 $|o-\theta o|_\infty\ge4Lr$，两盒 $B_{Lr}(o),B_{Lr}(\theta o)$ 均完整时，
$$
 \max_{z\in B_r(o),\ w\in B_r(\theta o)} Q(z,w)
                   \le C^2 Q(o,\theta o).                                  \tag{2}
$$
这里两盒以外不要求反射对称，删孔的形状与数目没有限制。$L,C$ 只用[全尺度两点比较](../../20261211-critical-magnetic-path/paper/scale.tex)。本定理与[分隔集上的非负补偿场](../core/barrier.md)合用，可在两盒内比较接线和未接线的长磁腿。

## 两个有限图输入

对任意有限零场铁磁图，非负权 $u,v$ 的支撑被顶点集 $F$ 分隔，且与 $F$ 不交。[补偿场的二次型式](../core/barrier.md#只用线性响应的形式)给
$$
  2\langle u,Qv\rangle\le
    \max_{b\ge0,\ \mathrm{supp}\,b\subset F}
            \big[2\langle b,Q(u+v)\rangle-\langle b,Qb\rangle\big].          \tag{3}
$$
特别地，右方可以选一份依赖 $u,v$ 和整张图的确定性非负权。

对任意非负权 $b$ 和端点 $a,c$，另有
$$
 \left[\sum_i b_iQ(a,i)Q(i,c)\right]^2
    \le 2Q(a,c)\sum_{i,j} b_i b_jQ(a,i)Q(i,j)Q(j,c).                       \tag{4}
$$
这是[一访与二访式](../../20261211-critical-magnetic-path/paper/annulus.tex)在无标记时的二阶矩不等式。取 $ac$ 源加一份无源电流的完整根 $K$，访问 $i$ 的未归一权为 $Q(a,i)Q(i,c)$。同时访问 $i,j$ 的未归一权至多为两种次序的三腿乘积之和。对 $\sum_{i\in K} b_i$ 用 Cauchy 即得。若两端不通，左边也是零。

## 完整内盒的两点

适当增大固定整数 $L$，任意 $z,w\in B_{6r}(o)$ 有
$$
              Q(z,w)\ge c\,q(1\vee|z-w|_\infty).                           \tag{5}
$$
这里的 $c>0$ 与 $r$ 以及点距占 $r$ 的比例无关。为说明齐次格与删图的衔接，先对 $B_{Lr}(o)$ 自由图证明下界。由 GKS 与 MMS，任意 $z,w$ 的原格二点夹在 $q(|z-w|_1)$ 和 $q(|z-w|_\infty)$ 之间，固定倍径可比。对大于一的尺度有
$$
        c\,(s/t)^2\le q(t)/q(s)\le C\,s/t\qquad (1\le s\le t).            \tag{6}
$$
这是 $\chi_s\asymp s^3q(s)$、$\chi_t/\chi_s\lesssim(t/s)^2$ 和 $\chi_t/\chi_s\gtrsim t/s$ 的结果。

限制全格 $zw,0$ 的完整根留在 $B_{Lr}(o)$ 内，未归一权至多是该盒自由二点。确实，每个完全在内的根记录有外配分比 $(Z_{H-K}/Z_H)^2$，缩小宿主 $H$ 只使它增加。撞到一个外邻面的未归一权至多为该面像点二点的两倍。此处可直接用[折叠与普通权的比较](../../20261211-critical-magnetic-path/paper/reflection.tex)核对。对给定的一张面，先取关于它对称的有限宿主，把留在同侧的源根 $K$ 的双电流内权分别乘该稿的 $h_K,v_K,w_K$ 并求和。三项依次为原磁腿减像腿、原磁腿乘真实不触面率、同侧自由磁腿。首项由在镜面前切换源点以及对不附面分量的披露得到。利用 $h_K\le\sqrt{v_K w_K}$ 和同侧自由磁腿不超过原磁腿，Cauchy 给出所述两倍上界。对实际有限面片的相交事件可先用整面上盖，再取自由耗尽，根在有限站上的成员律由该稿的删簇恒等式确定，故六面可以分别用对称耗尽。最后作并集界。这样总损失至多 $C q(\lfloor(L-6)r\rfloor)$，由 (6) 可使其至多为原格下界的一半。再用 GKS 得 (5)。

## 把局部高点送到一整块内窗

写 $f(z)=Q(y,z)$，$M_0=\max_{B_r(o)} f$。只考虑 $M_0>0$。在 $B_{2r}(o)$ 上置 $d(z)=2r+1-|z-o|_\infty$，选 $z$ 使 $d(z)^2 f(z)$ 最大。令 $d=d(z),\ M=f(z),\ s=\max(1,\lfloor d/4\rfloor)$，则
$$
                 M\ge c M_0(r/s)^2.                                      \tag{7}
$$
取远离该小盒的一整块内窗 $V=\{u:5r\le|u-o|_\infty\le6r\}$。先证对其每个 $u$ 有
$$
                     f(u)\ge c M q(r)/q(s).                            \tag{8}
$$
若 $d<4$，则 $s=1$，由 GKS 的 $Q(y,u)\ge Q(y,z)Q(z,u)$ 和 (5) 已足够。以下设 $d\ge4$。取 $F=\partial B_s(z)$ 为最大范数恰好为 $s$ 的站。最大点选择给 $\max_F f\le C M$，因为在 $F$ 上 $d(i)\ge d-s\ge3d/4$。由 (5)、(6) 和全格上界，
$$
 \min_{i,j\in F}Q(i,j)\ge c q(s),\qquad
 \max_{i\in F}Q(z,i)\le q(s),\qquad
 c q(r)\le Q(i,u)\le C q(r) \quad(i\in F,\ u\in V).                       \tag{9}
$$

在 (3) 取 $\delta_y,\lambda\delta_z$，其中 $\lambda=\epsilon M/q(s)$，$\epsilon>0$ 稍后选取。用极大权 $b$，置 $h=\sum_i b_i,\ P=\sum_i b_i f(i),\ E=\langle b,Qb\rangle$。由 (3)、(9)，
$$
 2\lambda M+E\le 2P+2\epsilon M h
          \le 2P+\tfrac12 E+C_1\epsilon^2 M^2/q(s).                        \tag{10}
$$
末步只用 $E\ge c q(s)h^2$。取固定 $C_1\epsilon\le1$，则
$$
                 P\ge\tfrac12\epsilon M^2/q(s),\qquad E\le4P.
$$
现在用**同一组**权 $b$ 在 (4) 取两端为 $y,u$。左边至少 $c q(r)^2P^2$，右边至多 $C f(u)M q(r)E$，此处用到了整面上 $f\le C M$。代回即得 (8)。这一用法同时保留了极大权的磁量和能量，未把分隔集换成一个可能孤立的峰值。

由 (6)–(8)，$f(u)\ge c M_0$ 于整个 $V$。对任一 $x\in B_r(o)$，在 (4) 改用 $b=\mathbf1_V$，两端取 $y,x$，置 $S=\sum_{u\in V} f(u)\ge c r^3 M_0$。由 (5)、(6)，$Q(u,x)\asymp q(r)$，而 $\sup_{u\in V}\sum_{w\in V}Q(u,w)\le C r^3q(r)$。故
$$
           c q(r)^2 S^2\le C f(x) q(r)S\cdot r^3q(r).
$$
约掉公共量即为 (1)。先固定 $w$ 比较另一盒内的 $z,o$，再固定 $o$ 比较 $w,\theta o$，得到 (2)。

## 范围

(1)–(2) 可对固定尺度及固定两盒取自由耗尽。不必比较两个不同删图上的内点磁腿。上述证明还适用于盒外不改变内区上界 (9) 和末步行和的图，本文只在原格子图上调用。接线后可能新增远边，宜先用补偿场去掉接线，再对普通删图使用 (2)。

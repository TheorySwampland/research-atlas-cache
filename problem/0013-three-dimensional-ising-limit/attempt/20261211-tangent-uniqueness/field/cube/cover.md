# 任意正面窗的逐剂量几何速度

使用[磁荷分配 (1)–(4)](supply.md)、[高处双选择 (1)–(3)](high.md)、[环带对数上盖 (3)](shell.md)、10 端[空球一包 (3)–(4)](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md)与[实轴上盖 (1)–(2)](../../../20261211-ising-c4-10-replica-coupling/tilt/speed.md)等候选输入。上游中新的[重叠屏蔽](screen.md)及[局部三标](local.md)还需独立复核。固定任一实际磁切线 $X$，场单位为任意正常数。记 $q=Q_X$ 为远端磁荷，$K$ 为零场径向二点。$f$ 为平面上任一非负光滑紧支密度。令
$$
        f_s(x)=e^{-2s}f(e^{-s}x),\qquad
        B(f)=\partial_s|_0 q(f_s),\qquad H(f)=q(f)-Dq(f)[f].
$$
则有只依赖模型的 $c,C>0$ 使
$$
          \boxed{\qquad c H(f)\le B(f)\le C H(f).\qquad}            \tag{1}
$$
上盖原见 10 端，下文只证下盖。这是实正指数上的比较，尚未证明两侧的最优常数相同，亦没有传到一般递增读数。不能直接推出 Comparator C。

## 从外向内只累计到一

用[高处稿](high.md)的 $Q_l(x),a_l(x)=g(l)Q_l(x)$，其中 $g(l)=\sqrt{K(l)}$，$a>1/2$ 是滑动幂下端。所有尺度求和按二幂。任取一份[磁荷分配 (1)](supply.md#给各个部分分配磁荷) $\mu$，即 $\mu$ 的总量恰为 $q(f)$，每个 Borel 集分到的量都不超过该集子源自身的磁荷。按该稿 (4) 有
$$
      H(f)\asymp\int \min(1,U_f(x))\,d\mu(x),\qquad
                     U_f(x)=\sum_l a_l(x)^2 .
$$
对 $D\ge1$，写
$$
     \mathcal A_D(x)=\{r:\sum_{l>r}a_l(x)^2\le D\}.
$$
由于每项 $a_l(x)^2\le C_0$，先取所有较大层再纳入首次越过 $D$ 的一层，得
$$
   \min(1,U_f(x))\le \sum_{r\in\mathcal A_D(x)} a_r(x)^2
                              \le(D+C_0+1)\min(1,U_f(x)).          \tag{2}
$$
在任一固定 $f$ 上，内外两尾均可和。

再固定 $0<\theta<a$，写 $\mathcal G(x)$ 为[高处稿 (1)](high.md)中的好半径，即 $r\in\mathcal A_1(x)$、$Q_r(x)>0$ 且
$$
            K(l)Q_l(x)\le(r/l)^\theta K(r)Q_r(x)\quad(l\ge r).
$$
每个 $r\in\mathcal A_1(x)$ 且 $Q_r(x)>0$，取 $l\ge r$ 使 $l^\theta K(l)Q_l(x)$ 最大。最大值存在，因 $Q_l(x)\le |f|$，且 $K(l)$ 在无穷衰减。于是 $l\in\mathcal G(x)$，
$$
        a_r(x)\le(l/r)^\theta \frac{g(l)}{g(r)}a_l(x)
                         \le C(r/l)^{a-\theta} a_l(x).
$$
给同一 $l$ 的各项可按几何级数求和。故
$$
                 H(f)\le C\int
                          \sum_{r\in\mathcal G(x)}a_r(x)^2\,d\mu(x).
                                                                    \tag{3}
$$

## 测度积分中的重数

任意固定 $B<\infty$、$y$ 及 $r$ 有
$$
       \boxed{\qquad
          \int_{\{|x-y|\le B r,\ Q_r(x)>0\}}
                        \frac{d\mu(x)}{Q_r(x)}\le C_B.
          \qquad}                                                   \tag{4}
$$
以固定个数直径小于 $r$ 的半开小盒覆盖这个圆盘。对每一盒 $I$ 的任意 $x$，$Q_r(x)\ge\mu(B(x,r))\ge\mu(I)$，故每盒积分至多一。此处并未用重叠圆盘计数本身代替积分。

取高处稿的 $A,\delta$，先留 $\tau$ 为可任意缩小的二幂。对 $\mathcal G(x)$ 中满足[高处稿 (2)](high.md#双选择)的一项，
$$
         a_r(x)^2\le \frac{C_\tau}{Q_r(x)}
          \beta_f\{y,w\in B(x,Ar),\ |y-w|\ge\tau r\}.
$$
对 $x$ 积分用 (4)，再按 $r$ 求和。任意互异 $(y,w)$ 只能在 $\tau r\le |y-w|\le 2 A r$ 内计入，故此类总贡献至多 $C'_\tau B(f)$。$\beta_f$ 为同一份几何速度正测度，全部半径上不变。

## 若质量集中，改用更小的层

余下各 $(x,r)$ 有一枚 $u\in B(x,Ar)$ 使
$$
                         Q_{\tau r}(u)\ge\delta Q_r(x).            \tag{5}
$$
以下所有常数均与 $\tau$ 无关。写 $Q=Q_r(x)$。固定 $A_1>4A+10$ 为二幂。则
$$
    Q_{A_1 r}(x)\le C_{A_1}Q,\qquad
                     K(\tau r)Q^2\le C_\delta.
$$
首式用好半径的最后一条及固定倍率比较，次式用 (5) 和球容量上盖。固定足够大的二幂 $L$，再取 $\tau$ 小使 $L\tau\le1$。对所有 $y\in B(u,L\tau r)$，有
$$
              \sum_{l\ge\tau r} K(l)Q_l(y)^2\le C_* .             \tag{6}
$$
确实 $\tau r\le l\le A_1r/2$ 时，$Q_l(y)\le C_{A_1}Q$，各层的 $K(l)$ 总和至多 $C K(\tau r)$。其余档用 $B(y,l)\subset B(x,2l)$，再用 $r\in\mathcal A_1(x)$ 及相邻倍数比较。

还有
$$
                      \mu(B(u,L\tau r))\ge c Q.                    \tag{7}
$$
令 $f_{\rm out}=f\mathbf1_{B(u,L\tau r)^c}$。由空锥[对数上盖 (3)](shell.md)、(6) 在 $y=u$ 处的估计及 $f_{\rm out}$ 的中心空档，$s_{f_{\rm out}}(u)\ge c_0>0$。同[一阶密度 (2)](odd-shell.md#结论)，这里因面源及中心有正距也可直接用原格传递。按分配的总量和补集上盖，
$$
   \begin{aligned}
     \mu(B(u,L\tau r))
        &\ge q(f)-q(f_{\rm out})\\
        &\ge q(f_{\rm out}+f\mathbf1_{B(u,\tau r)})-q(f_{\rm out})\\
        &\ge c_1 s_{f_{\rm out}}(u)\, Q_{\tau r}(u)\ge c Q .
   \end{aligned}
$$
倒数一步为[空球一包的下盖](../../../20261211-ising-c4-10-replica-coupling/tilt/packet.md#分子分母的估计)，$L$ 预先取得充分大。

令 $r'=2L\tau r$。对 (7) 内的所有 $y$，有 $Q_{r'}(y)\ge\delta Q$、$r'\in\mathcal A_{D_*}(y)$，$D_*=\max(1,C_*)$。由滑动幂，
$$
                  a_{r'}(y)^2\ge c\tau^{-2a} a_r(x)^2 .
$$
于是由 (7)，把该盘扩大到下式中的集合便得
$$
      a_r(x)^2\le \frac{C\tau^{2a}}{Q_r(x)}
       \int_{\{|y-x|\le(A+1)r,\ r'\in\mathcal A_{D_*}(y)\}}
                                      a_{r'}(y)^2\,d\mu(y).        \tag{8}
$$
右端不再依赖于 $u$ 的选择，不需给 (5) 作可测选点。将满足高处稿 (2) 的项与其余项按该测度不等式的真假分组即可。

对 $x$ 积分用 (4)，再按 $r$ 求和。$r\mapsto r'$ 是二幂层的一一对应，故由 (2)，(8) 的总费用至多 $C'\tau^{2a} H(f)$。合并到 (3) 得
$$
                H(f)\le C_\tau B(f)+C''\tau^{2a}H(f).
$$
$C''$ 与 $\tau$ 无关。选一枚小固定二幂 $\tau$ 吸收末项，证明 (1)。

## 有限倍率

沿真实伸缩换正场单位，对任意 $s\ge0$ 有
$$
      \boxed{\quad
          e^{cs} q(e^{-cs} f)\ \le\ q(f_s)\
                         \le\ e^{Cs}q(e^{-Cs} f).
         \quad}                                                     \tag{9}
$$
例如沿 $0\le t\le s$ 对 $e^{c(s-t)}q(e^{-c(s-t)} f_t)$ 求导，得正因子乘 $B-cH$，上盖取 $C$ 同理。传到有界窗或平面上满足[质量上盖 (1)](measure.md)的非负测度，用磨光和实测度连续性即可。对其饱和磁荷乘剂量送无穷，得两侧严格幂比较。硬屏的解释仍按[支撑尺度稿末节](full.md#硬屏)及[连通钉集的外逼近](hausdorff.md)。本页没有把 $B=c H$ 作为前提，也没有排除 $B/H$ 是随尺度或随形状变化的正有界函数。

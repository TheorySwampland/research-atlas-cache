# 两个正窗的首根法向分离

用 [t13v 的两窗展开 (1)–(4)][remote]、[首根单纯][simple]、[严格 Rayleigh][ray]、[滑动幂][power]及[共同首根恢复][first]。本稿的增量是两窗系数在格距间的幂次分离和相应的正测度判据。与[有号阵列][gap]的最近复根不同，以下窗非负，每次只放两枚。结论以所引稿件为前提。

## 正权

固定两枚非零非负光滑紧支窗 $f,g$，$L>0$，$g_L=\tau_{L e_1}g$，$v=f+g_L$。对实际磁切线 $X$，写 $M_X(h)=E e^{\mathrm i X(h)}$，$F_X(h)$ 为首正根倒数。定义
$$
 u=v/F_X(v),\qquad
 B_X(f,g;L)=\frac{DF_X(v)[f]}{DF_X(v)[g_L]}
         =\frac{DM_X(u)[f]}{DM_X(u)[g_L]},\qquad
 W_X=\frac{B_X}{1+B_X}.                                         \tag{1}
$$
右端两项严格负，来自 [严格 Rayleigh][ray] 在 $M_X(u)=0$ 处及径向导数负号。齐次性给 $W_X=DF_X(v)[f]/F_X(v)$。两量都不随场单位改变。

也可以不用导数，置
$$
          T_X(f,g;L)=\frac{F_X(v)-F_X(g_L)}{F_X(v)-F_X(f)}.         \tag{2}
$$
沿 $f+t g_L$ 及 $g_L+t f$ 积分首根正导数，知每个差都正。

还可完全用非负积分表示 $B_X^2$。在有限自由格，用归一化场的特征函数 $M$ 及其首根窗 $u$。对 $h=f$ 或 $g_L$，记
$$
 D(h)=\sum_{i,j}h(i/s)h(j/s)\int \Phi_{\Gamma\setminus K}(u)^2\,
                     d\mu_{ij}(K).
$$
这里 $s$ 是格宽，$\mu_{ij}$ 为二点乘以 $ij,\varnothing$ 两流的带端分量律，删图特征函数与原图用同一单位。由[删根公式 (6)][simple]，
$$
                          B^2=D(f)/D(g_L).                         \tag{3}
$$
所省的共同场单位消去。先取自由耗尽，再沿给定格宽列趋于切线，固定 $f,g,L$。在首根附近的复紧集上，特征函数及导数收敛，切线首根单纯且导数非零，故格宽充分大、继而宿主充分大时 (3) 有定义并传到 (1)。此处只传递比值，不假定流的整列收敛。

## 分离

给 $K_X(L)=E[X(0)X(L e_1)]$ 用分离点代表。以共同探针方差一规范，某些 $1/2<\alpha\le\beta<3/4$ 给出
$$
          c L^{-2\beta}\le K_X(L)\le C L^{-2\alpha}
                      \qquad(L\ge1).
$$
若 $F_X(f)>F_X(g)$，则
$$
      B_X(f,g;L)\asymp T_X(f,g;L)\asymp K_X(L)^{-1}.               \tag{4}
$$
若 $F_X(f)<F_X(g)$，则两量均可比 $K_X(L)$。

证明第一种。令 $A=F_X(f)$，$p=p_X(f)>0$ 为[首极点留数](residue.md)，$J(h)=\mathcal L_X(\sin X(h))/M_X(h)$。因第二枚窗在第一枚的单位下严格处在首根前，由[两窗展开 (3)][remote] 在 $t=1$ 邻域有
$$
    F_X(f+t g_L)=A\left[1+K_X(L)
          \{p J(t g/A)+O(L^{-\eta})\}\right].
$$
此式可求一次 $t$ 导数。极限乘积的根单纯，取共同隔离圈及小复 $t$ 盘，[两窗展开 (1)][remote] 及隐函数展开先给复盘上一致的误差，再作 Cauchy 估计。由[远端严格 Rayleigh (1)][far]，$J(t g/A)$ 在 $0\le t\le1$ 严格递增且导数处处正。故 $DF_X(v)[g_L]\asymp K_X(L)$，而 $DF_X(v)[f]\to A$；(2) 的分母也可比 $K_X(L)$，分子趋于正数。交换两窗、平移并反转远移方向即得第二种。反转只作用在分离向量，$K_X$ 为偶。

若同一探针方差一的两枚实际切线 $X,Y$ 不同，由[共同首根恢复][first]，在非负紧支窗上 $F_X/F_Y$ 非常数。这里可先对该稿的高斯窗及正有理平移和作光滑截断，由整函数收敛传递首根。故有固定 $f,g$，调整 $g$ 的正有理倍数后满足
$$
 F_X(f)>F_X(g),\qquad F_Y(f)<F_Y(g).
$$
甚至 $g$ 可以预先指定形状，只调振幅，必要时交换 $X,Y$。于是沿全部大 $L$，
$$
 \boxed{\quad
    \frac{B_X}{B_Y}\asymp\frac{T_X}{T_Y}
       \asymp\frac1{K_X(L)K_Y(L)}\gtrsim L^{4\alpha},
   \qquad 1-W_X+W_Y\lesssim L^{-2\alpha} .\quad}                 \tag{5}
$$

## 原格条件

下标 $s$ 表示原格，$s=1/a$ 取所有正实数，且 $L$ 始终先固定。定义
$$
   \mathcal R_L(B)=\frac{\limsup_{s\to\infty}B_s(f,g;L)}
                             {\liminf_{s\to\infty}B_s(f,g;L)},
   \qquad
   \mathcal O_L(W)=\limsup_{s\to\infty}W_s-\liminf_{s\to\infty}W_s .
$$
同样定义 $\mathcal R_L(T)$。对固定 $L$，比值正且有限，由紧性及 (1)–(2) 的传递。以下任一条与 C 等价，每条对任意固定 $f,g$ 要求。

* $\liminf_{L\to\infty}\log\mathcal R_L(B)/\log L\le2$。
* $\liminf_{L\to\infty}\log\mathcal R_L(T)/\log L\le2$。
* $\liminf_{L\to\infty}\mathcal O_L(W)<1$。

C 成立时两个比值为一，振幅为零。C 失败时 (5) 同时违反三条，因为 $4\alpha>2$。$L$ 可只取二幂，形状可限可数稠密表。也可在固定有界区域内用 $f(L\cdot),g(L\cdot-e_1 L)$，即原来的 $f,g_L$ 同时缩小 $L$ 倍。对每个固定 $L$，在原格只须换 $s$ 为 $s/L$，场单位消去。此处允许两窗直径相对距离趋零。

(3) 将最后一项换成两类同盒端点的非负积分。若只用 $D(f)/(D(f)+D(g_L))$，它等于 $W^2/(W^2+(1-W)^2)$，由端点行为可用同一振幅条件。这些输入均尚未给出所需的跨格距估计。

[remote]: ../../20261211-ising-kac-fold/extremal/remote.md
[simple]: ../../20261211-tangent-uniqueness/field/simple-zero.md
[ray]: ../../20261211-tangent-uniqueness/field/rayleigh.md
[far]: ../../20261211-scale-rigidity/zero/remote.md
[power]: ../../20261211-tangent-uniqueness/transport/local.md
[first]: ../../20261211-tangent-uniqueness/field/first-zero.md
[gap]: ../../20261211-scale-rigidity/zero/gap.md

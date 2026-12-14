# 同一盘上有限强度的多层欧氏权

[整圈稿](rim.md)只给一次应力插入。这一页处理**乘起来以后**的真空波。使用题定任一实际切线的[欧氏偶混合 (1)、(3)][mix]、[开壳分隔][point]以及[扇片 (1)](sector.md)、[纯化 (1)](root.md)和各自前提。这里不预设所有几何变形都已写成下述局部和。

## 1　结论

$M$ 仍是单位盘的真实菱形代数。$d=2^{-k}$，$k=1,2,\ldots$，$h$ 取 $d\le h\le1$ 中二幂。对每档给有限个复值欧氏读数 $Z_{dhi}$，满足

* 支撑在 $c d\le\tau\le C d,\ |z|\le1,\ 1-|z|\le C h$ 内直径至多 $C d$ 的小块，$0<c<C$ 固定。
* 每个空间半径 $L d$ 的圆片与本档至多 $C(1+L)^2$ 个块的空间投影相交，$L\ge0$。故总数 $\le C h/d^2$。
* 各自中心化、磁翻号偶，$\|Z_{dhi}\|_\infty\le A d^2/h$。不要求同档独立。不同层也可互相交叠。

置 $S_{dh}=\sum_i Z_{dhi},\ S_d=\sum_h S_{dh}$，$S=\sum_d S_d$。令
$$
    w=\Pi e^S,\qquad w_{\ge\epsilon}=\Pi\exp\!\left(\sum_{d\ge\epsilon}S_d\right),
    \qquad \mathfrak e(v)=\sqrt{E_M(v)}+\|v\| .
$$
$S$ 及指数在每个有限 $L^p$ 收敛。对任意固定 $A_0<\infty$，在 $0\le A\le A_0$ 一致有
$$
 \boxed{\begin{aligned}
     \mathfrak e(w-w_{\ge\epsilon})
             &\le C_{A_0} A\,\epsilon^{1/2}\log^{3/2}(e/\epsilon),\\
     \mathfrak e(w-\Omega-\Pi S)&\le C_{A_0} A^2,\qquad
     E_M(w)\le C_{A_0} A^2 .
 \end{aligned}}                                                     \tag{1}
$$
这里 $0<\epsilon\le1$。第二行的首式对二次齐次相对熵本身给四次上盖。$A$ 无须随最细精度减小。对于实值读数，$w$ 与真空配对至少为一，直接归一即可。

## 2　一层的次高斯估计

先证平直二维铺片的单层版，比较 05 [多尺度球壳 (1)][sphere]。本处只需单层同角距离计数，不用带内的指数屏蔽。固定 $d,h$，记 $B_i=\|Z_{dhi}\|_\infty$，简写 $Z_i=Z_{dhi}$。则
$$
       \left\|\sum_i Z_i\right\|_p
                        \le C\sqrt p\,\Big(\sum_i B_i^2\Big)^{1/2},
                 \qquad 2\le p<\infty .                            \tag{2}
$$
以各块中心为心，引入球外预测 $G_{i,j}$，半径 $K2^j d$，$K$ 是足够大的固定数，$j\ge0$。$G_{i,-1}=Z_i$。偶混合给
$$
                  \|G_{i,j}\|_\infty\le C 2^{-2\alpha j}B_i,
                      \qquad 2\alpha>1 .
$$
每个 $G_{i,j}$ 可读其紧邻外侧开壳，这是球内外的条件独立。令 $D_{i,j}=G_{i,j-1}-G_{i,j}$。给定第 $j$ 只球外，$D_{i,j}$ 条件均值零。其支持最多用半径 $2K2^jd$，模至多 $C 2^{-2\alpha j}B_i$。

固定 $j$，按粗距离把各中心分成至多 $C2^{2j}$ 种颜色，使同色的支持两两落在对方条件球外。由计数，贪心即可。同色按任意次序给出有界鞅差。条件指数矩或逐步的 $\cosh$ 界给该色和的 $p$ 次范数至多 $C\sqrt p\,2^{-2\alpha j}$ 乘该色 $B_i$ 的二次和开根。实、虚部分开。对颜色用 Cauchy，总和再付 $C2^j$。由 $2\alpha>1$ 可求和全部 $j$，得 (2)。

特别
$$
       \|S_{dh}\|_p\le C A\sqrt p\,d/\sqrt h,\qquad
       \|S_d\|_p\le C A\sqrt{pd}.
                                                                    \tag{3}
$$
对任意子层组仍成立，对全部 $d$ 开根求和即得 $S$ 及任意部分和的共同次高斯上盖。因此指数有任意固定次矩。指数的收敛也由 $|e^z-e^{z'}|\le |z-z'|(e^{|z|}+e^{|z'|})$ 给出。

## 3　只需找出最细的两笔

为使用[扇片 (1)](sector.md)，记一条简便推论。如果共同角下限为 $2\pi a$，输入各片四次范数之和至多 $L_0$，而和向量范数至多 $U$，则
$$
       \mathfrak e(v)\le C U a^{-1/2}
                            \sqrt{\log(e+L_0/U)} .                  \tag{4}
$$
这是将 (1) 的右侧在 $0\le\|v\|\le\min(U,L_0)$ 上取上盖。若 $U=0$ 直接略去。

令 $W_d=\sum_{D>d} S_D$，$R_d=e^{S_d}-1-S_d$。逐层相减给出
$$
   e^{W_d+S_d}-e^{W_d}
       = S_d+ e^{W_d}R_d
               +\sum_{D>d} S_d(e^{S_D}-1)e^{W_D}.                 \tag{5}
$$
右端第一项按 $h$ 分档，第二项整份估计，最后一项只把 $S_d$ 按 $h$ 分档。$D$ 是另一层的高度，此处不用它表示圆盘。

* **第一项。** 对 $S_{dh}$ 逐片取[整圈稿第 2 节](rim.md)的楔，$a=c_1d/h$。$L_0=C A$，$U=C A d/\sqrt h$，故 (4) 至多 $C A\sqrt{d\log(e/d)}$。
* **同层两次及以上。** $e^{W_d}R_d$ 的四次范数至多 $C_{A_0} A^2 d$，由 (3)、Hölder 及 $|R_d|\le|S_d|^2e^{|S_d|}$。全部支撑在单一远楔，取 $a=c_2 d$。用 $U=L_0=C_{A_0} A^2d$，(4) 至多 $C_{A_0} A^2\sqrt d$。
* **两层相乘。** 记 $Y_D=(e^{S_D}-1)e^{W_D}$。有 $\|Y_D\|_8\le C_{A_0} A\sqrt D$，$\|S_{dh}Y_D\|_2\le C_{A_0} A^2 d\sqrt{D/h}$。把每片 $Z_{dhi}$ 都乘上同一个 $Y_D$，取
  $$
      L_0=C_{A_0} A^2\sqrt D,\qquad U=C_{A_0} A^2 d\sqrt{D/h}.
  $$
  对 $Z_{dhi}$ 的楔，$Y_D$ 的所有读数也在横坐标严格正的一侧，因为其空间投影落在盘内。横坐标有共同上界，而时间至少 $cD$，故对这一乘积仍可用 $a=c_3\min(d/h,D)$。这给出
  $$
    \mathfrak e(\Pi(S_{dh}Y_D))
        \le C_{A_0} A^2\sqrt{\log(e/d)}
                          \left(\sqrt{dD}+\frac d{\sqrt h}\right).    \tag{6}
  $$
  这里无须把更粗的所有层逐个展开。若只对全层取同一远楔，第一项会失去所需的 $d$ 次幂。

(6) 第一项先对 $D$ 求和，第二项先对 $h$ 求和。故每层总费用至多 $C_{A_0}(A+A^2)\sqrt d\log^{3/2}(e/d)$，删去第一项则去掉 $A$。用[纯化不等式](root.md)把各份开根后的代价相加，只付一次固定倍数。再按 $d$ 求和得 (1)，包括极限存在及余项的相对熵控制。式 (5) 也允许随最细层数改变每个小块读数，只要比较的是**同一批读数**中的尾层。

[mix]: ../../20261211-conformal-locality/field/base.md
[point]: ../../20261211-conformal-locality/local/point.md
[sphere]: ../../20261211-ising-c4-05/globe/concentration.md


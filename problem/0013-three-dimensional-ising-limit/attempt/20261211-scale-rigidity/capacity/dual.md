# 以全正硬钉为分母的首根下界和三次项的等价范数

**续接说明**　[c4-09 的正窗比较 (1)–(2)](../../20261211-ising-c4-09/limit.md)已在其输入下补 (4)，[c4-01 条带稿 (6)](../../20261211-c4-01-dilation-order/gauge/strip.md)另有常数改进。

取任一实际切线 $X$，允许改变正常数单位。正源 $f$ 非零、光滑紧支于三维空间。$D$ 为[硬钉稿][hard]的有限非空同尺寸有理立方图样，全部钉正，$C_X(D)$ 为其磁荷。$F_X(f)$ 是第一正零点倒数，$Q_X(f)$ 为实轴磁荷。写 $|f|=\int f$，$P_X(f)=-[t^3]Q_X(tf)$，$\mathcal E_X$ 为[三点直径能量](continuum.md)。定义
$$
 \begin{aligned}
     L_X(f)&=\sup_D \frac{\int_D f}{C_X(D)},\\
     R_X(f)^2&=\sup_{0\ne h\le f}\frac{P_X(h)}{|h|},&
     B_X(f)^2&=\sup_{0\ne h\le f}\frac{\mathcal E_X(h\,dx)}{|h|}.
 \end{aligned}
$$
$h$ 取非负光滑紧支。条件输入为[正实部展开 (2)][pick]、[首根单调性][root]、[能量比较](energy.md)及[硬钉极限][hard]。以下为本端条件稿。

**定理。** 有不丢常数的下界，以及对所有形状、强度、伸缩及场单位统一的量级关系
$$
 \boxed{\quad
          \sqrt{8/27} L_X(f)\le R_X(f)\le F_X(f),\qquad L_X(f)\le\sqrt3 F_X(f),\qquad
          L_X(f)\asymp R_X(f)\asymp B_X(f).\quad}                 \tag{1}
$$
特别是 $R_X$ 虽用非线性的三次读数，但与一个正锥上次可加的一次齐次函数可比。三次项若只在原窗上测试，就缺少向子窗集中的能力。

## 硬钉限制首个谱矩

对任意非零正窗 $h$，引稿的半平面表示可用于这枚固定窗，给出一个概率 $\rho$ 支在 $[0,F_X(h)^2]$，使
$$
     \frac{Q_X(th)}{|h|}=\int\frac{t}{1+t^2 z}\,\rho(dz),
       \qquad \int z\,\rho(dz)=P_X(h)/|h| .
$$
在 $t>0$ 用 Jensen，随后优化 $t$，得到
$$
       \sup_{t>0} Q_X(th)
                   \ge \frac{|h|^{3/2}}{2\sqrt{P_X(h)}} .
$$
左边由任一覆盖支撑的硬钉立方磁荷上盖，故 $P_X(h)>0$。若 $h$ 支在 $D$ 内且 $h\le f$，即有 $\sqrt{P_X(h)/|h|}\ge |h|/(2 C_X(D))$。用内截断使 $|h|\uparrow\int_D f$，先得常数 $1/2$。另一方面 $\sqrt{P_X(h)/|h|}\le F_X(h)\le F_X(f)$。由[四点换源上盖 (3)](energy.md)及[连续传递](continuum.md)还有 $R_X\le C B_X$。这一步只用三次系数上盖，近对角控制同连续传递，取系数可用固定窗的局部指数矩。

## 单调性改进两个常数

置 $p=P_X(h)/|h|$，$U=(1+t^2 z)^{-1}$，期望针对上面的谱概率。由 FKG，$0\le Q'_X(th)[h]/|h|=E(2U^2-U)$。对任意 $b>0$，将 $(U-b)^2(1-U)/U\ge0$ 展开，有
$$
        0\le E(2U^2-U)\le (1+4b)EU+2b^2t^2p-4b .
$$
取 $b=1/4$，$t^2p=8/3$，得到 $t EU\ge\sqrt{8/27}/\sqrt p$。再用 $U\ge c=(1+t^2 F_X(h)^2)^{-1}$，由 $(U-c)(1-U)\ge0$ 得 $(1+2c)EU\ge 2c$。取 $t F_X(h)=\sqrt3$，得 $t EU\ge 1/(\sqrt3 F_X(h))$。分别对 $D$ 作上述逼近，得到 (1) 中两个常数。这里 $Q'_X(th)[h]$ 仅指对 $t$ 的导数。

## 从任意子集回到三次能量

记 $K(s)=E[X(0)X(s e_1)]$。对每个二幂层 $j\in\mathbb Z$ 取标准半开立方网 $\mathcal D_j$，边长 $2^j$。$\mathcal D$ 是其并。写 $w_I=K(\operatorname{side}(I))$。由滑动幂、[能量稿 (6)](energy.md)后面的邻盒论证，对非负有限测度有
$$
    \mathcal E_X(\nu)\asymp\sum_{I\in\mathcal D}w_I\nu(I)^3
                                            =:\mathcal T(\nu) .   \tag{2}
$$
允许同时无穷。核的一方向比较由某三元组所在全部共同盒的权按幂可和，另一方向把同一层三个相邻盒的质量积计入三个立方和。没有忽略跨面三元组。

取 $\mu=h\,dx$，$0\le h\le f$。定义
$$
          W(x)=\sum_{I\ni x} w_I\mu(I)^2,\qquad
          E=\mathcal T(\mu)=\int W\,d\mu.
$$
对每个 $t>0$，在 $\{W>t\}$ 取任意允许的全正硬钉图样 $D$。存在支在 $D$ 上且满足 $\mathcal T(\nu)\le C|\nu|$ 的测度 $\nu$，有 $|\nu|\ge c C_X(D)$。确实将 $s{\bf1}_D$ 送到充分大有限强度后用[连续能量 (1)](continuum.md)及 (2)，指示函数可用固定有界密度逼近。故 Hölder 给
$$
           t|\nu|\le\int W\,d\nu
             \le E^{2/3}\mathcal T(\nu)^{1/3},\qquad
                       C_X(D)\le C E t^{-3/2}.                    \tag{3}
$$
在 $\mu$ 意义下 $\{W>t\}$ 可以用这样的 $D$ 从内逼近。先取有限个二幂层的部分和并限制在大盒，严格超水平集除去零测的面是有限枚等大立方内部的并。再将各枚同幅收缩到有理边长，保留正距。送层数和大盒尺寸到无穷即得。所以
$$
       \mu(W>t)\le C L_X(f) E t^{-3/2}.
$$
对 $t$ 求积，任意 $s>0$ 有
$$
             E\le s|\mu|+2C L_X(f) E/\sqrt{s}.
$$
取 $\sqrt{s}=4C L_X(f)$ 吸收末项，得 $B_X(f)\le C' L_X(f)$，完成 (1)。

## 原格版本与待证项

在原格对有限非负场也有同样的 (1)。$L$ 用任意非空有限站集，取硬钉原格磁荷，子窗也取任意，(2) 从格点层起算。(3) 直接用[原格能量 (2)](energy.md)。半平面表示可先在有限图的单个远站上取得，除零场一次项使之为概率。取自由耗尽及远端极限时，首根和 Taylor 系数按固定有限支撑传递，零点距离有固定正下界，故谱支撑留在紧区间。只需上盖谱支撑，允许某些极点在取极限时丢失权重。

目前缺的是
$$
                           F_X(f)\ \lesssim\ L_X(f).               \tag{4}
$$
由 (1)，它等价于能否始终找一枚 $0\le h\le f$，使该子窗的首个谱矩至少为原窗最大谱点的固定比例。若能得到 (4)，则任意两场的最坏首根比有
$$
        \sup_f F_X(f)/F_Y(f)
                \asymp \sup_D C_Y(D)/C_X(D)
                \asymp \sup_r g_X(r)/g_Y(r).
$$
上界按 $L_X,L_Y$ 的定义。下界取支在半径 $r$ 盒中的固定形状概率窗，$F_X\gtrsim g_X(r)$ 由 (1)，$F_Y\lesssim g_Y(r)$ 由零场方差。最后用[硬钉次序 (1)][order]。这会使[正窗短距代换](../zero/ultraviolet.md)对每枚切线的任意伸缩自动适用。仅得常数倍还不能给[乘积稿 (2)](product.md)的精确上盖。

[hard]: ../../20261211-ising-kac-fold/extremal/capacity.md
[pick]: ../../20261211-conformal-locality/choice/magnetic/odd.md
[root]: ../../20261211-tangent-uniqueness/field/first-zero.md
[order]: ../../20261211-tangent-uniqueness/defect/order.md

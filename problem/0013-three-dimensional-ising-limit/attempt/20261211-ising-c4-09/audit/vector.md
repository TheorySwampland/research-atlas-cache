# 稀疏点表在多种膨胀和剂量下的共同磁荷

本端 Lacia。采用[分配 (1)](../cosine/packet.md)、[停止半径 (1)–(4)](../cosine/stopping.md)、[同窗比较的尺度分组](../cosine/cubic.md)、[弥散膨胀 (1)–(6)](../cosine/dilute.md)及其候选输入。与本端 deform 的[实际切线弥散树逼近](../deform/tree.md)同期。这里在原格求**同一张表**所有固定有限个读数的可达域。不同局部层可独立使用不同的实际切线，但同一层的所有坐标共用切线及三次模板。

## 定义

取坐标 $a=0,\ldots,d$，固定正整数 $k_a$，$k_0=1$，可重复。令 $\mathcal W$ 是 $(0,1]\times[0,1]^{d+1}$ 的任意非空子集，元素写成 $(p,u)$，要求 $u_0=1$。取原格非空有限站表 $H$，在每站 $i$ 自选 $(p_i,u_i)\in\mathcal W$，其中 $u_{ia}$ 是向量的第 $a$ 项。第 $a$ 张原格场 $h^a$ 只在 $k_a i$ 施加，规定
$$
         \tanh h^a_{k_ai}=p_i u_{ia},\quad
         Q_a=Q(h^a),\quad M=\sum_{i\in H}p_i,\quad x_a=Q_a/M.
$$
$Q$ 是零场原格远端磁荷，站参数一表示钉正。例子包括 $\tanh$ 乘固定比例及真实剂量乘固定比例 $t_a\in(0,1]$。后一种取 $u_{ia}=\tanh(t_a\operatorname{arctanh}p_i)/p_i$，在 $p_i=1$ 处用极限。也可规定精确的共同单站剂量。

令 $g(s)^2=G(0,\lfloor s\rfloor e_1)$，所有球及站距用最大范数。站距至少 $L$，只要求基准表有
$$
       e=\sup_{z\in\mathbb Z^3,\ s\ge L}
                      g(s)Q(h^0\mathbf1_{B_s(z)}) .
$$
记 $\mathcal A$ 为 $e\to0,\ L\to\infty$ 时向量 $x$ 的全部极限。允许按序列选择 $L$，单站表的间距无限。

对任一条实际切线 $X$，按 $K_X(1)=1$ 固定单位。对任一光滑紧支非负体概率窗 $f$ 写
$$
         P_a=P_{X(k_a\cdot)}(f),\qquad
         P_Z(f)=-[t^3]Q_Z(tf).
$$
所有 $P_a>0$，相互可比，单位在同一向量内不另改。记 $\mathcal C$ 为 $[0,1]^{d+1}$ 中包含所有允许的 $u$、并且对下列每一变换都封闭的最小闭凸集，
$$
     \Phi_{P,s}(y)_a
           =\frac{y_a}{\sqrt{1+2sP_a y_a^2}},\qquad s\ge0.
$$
取所有合格集合的交集即可。尤其 $0\in\mathcal C$。

**定理。** 在所述候选输入下，
$$
                   \boxed{\qquad\mathcal A=\mathcal C.\qquad}     \tag{1}
$$
没有对点数、总剂量、首根倒数或局部盒以下的重复取极限次数作上盖。

## 构造

单站给出全部 $u$。极限集由对角化闭合。将任意两张固定表各复制有限多次，平移拉开到无穷远，磁荷在每一坐标上趋于单独磁荷之和，由[分胞投影 (6)](../cosine/packet.md)或固定支撑的远距加性。故先按两表的 $M$ 选份数，可给出任意凸组合的逼近。合并前的站距下限取两者的较小值，若 $L$ 减小，新增半径范围内只需注意大间距表在半径小于原 $L$ 时每球有固定数目站，其归一荷由 $C\sup_{s\ge L_{\rm new}}g(s)$ 控制。碰多份的球半径足够大后，按总质量上盖即可。因此 $\mathcal A$ 凸。

对任一固定表，沿实现 $X$ 的半径列 $R$，照[弥散膨胀稿 (5)–(6)](../cosine/dilute.md)复制，改为以 $M$ 定总量。具体取 $U_R=1/g(R)$，按 $f$ 选中心，使每枚权 $M/U_R$ 的经验测度弱趋 $\lambda f\,dx$，中心站距至少 $c_f R(M/(\lambda U_R))^{1/3}$。其中 $\lambda>0$ 先固定。复制后总质量除以 $U_R$ 趋 $\lambda$。由[固定模板复制](../../20261211-tangent-uniqueness/defect/lift.md)中的双向夹逼，所得比例向量趋
$$
      \Psi_\lambda(x)_a=\lambda^{-1}Q_{X(k_a\cdot)}(\lambda x_a f)
                 = x_a-\lambda^2 P_a x_a^3+O_{X,f,k}(\lambda^4).
$$
零坐标直接为零。碰多份的球所给 $e$ 至多 $C_f\lambda$，因基准表每份荷至多 $M$，故新表的 $e$ 至多 $\max(e_{\rm old},C_f\lambda)$。这一步保留旧的 $L$，模板和 $\lambda$ 固定后再取 $R$。对 $\lambda=\sqrt{s/n}$ 重复 $n$ 次，每次把旧表当作固定模板。按上式的 Euler 近似，在固定 $s$ 时 $\Psi_\lambda^{\circ n}\to\Phi_{P,s}$ 一致于单位立方。对每个 $n$ 只用有限次极限，可把这些极限合成误差趋零的一张表。起始表从实现 $x\in\mathcal A$ 的列上选取，则最终仍有 $e\to0,L\to\infty$。故 $\mathcal C\subseteq\mathcal A$。

## 反向的极大表

设 (1) 反向不成立。$D(z)=\operatorname{dist}(z,\mathcal C)$ 为欧氏距离，固定小的 $\epsilon>0$，取
$$
                F(z)=D(z)^2+\epsilon |z|^2 .
$$
对违反列的每张表，在所有非空子表中极大化 $F(x)$，仍记 $x,H$。可固定 $\epsilon$ 使 $D(x)\ge c>0$，因单位立方有界。按[逐站膨胀 (4)](../../20261211-ising-kac-fold/packing.md)和 GHS，有 $Q_a(A)\le C_k Q_0(A)$ 对任意子表 $A$，映后支撑按原坐标读回。于是 $x_0\ge c'>0$，因为 $0\in\mathcal C$。用 $y$ 表 $x$ 在 $\mathcal C$ 上的最近点，写 $v=x-y+\epsilon x$。对任意 $z$ 有
$$
              F(z)\ge F(x)+2v\cdot(z-x)+\epsilon|z-x|^2.           \tag{2}
$$
这是到闭凸集距离平方的支撑平面式，可直接用 $(x-y)\cdot(w-y)\le0$ 对 $w\in\mathcal C$ 验证。

## 停胞展开和共同分配

以基准表的 $T_i$ 取[停胞稿](../cosine/stopping.md)的 $r_i,\chi$ 和共同网格。与[径向导数稿](power.md)一样，若 $T_i(L)\le\tau$ 则 $s_i=r_i=L$，这些站各自成单站，其余仍有 $c\tau\le T_i(r_i)\le C\tau$。$\tau$ 先固定很小，$o(\tau)$ 相对于先送 $e\to0,L\to\infty$ 再送 $\tau\downarrow0$。每张像表沿用同一分胞，半径同乘 $k_a$，其外势上盖由子表比较传递。在以像站为心的球上只需按 $k_a$ 缩回，任意球可先移心到一枚站后放大两倍。

令 $\mu_a$ 为各场自身的[磁荷分配](../cosine/packet.md)，映回当前坐标。记 $P_a^*(\nu)$ 为以核 $\rho(k_ai,k_aj,k_al)\chi(i,j,l)/6$ 对 $\nu^{\otimes3}$ 求和。停胞 $C$ 内的 $M_C,Q_a(C),x(C)$ 均用子表重算。于是可同时选择一张网格使
$$
     \sum_C M_C(x(C)-x)_a
             =P_a^*(\mu_a)+o(\tau)M,\qquad 0\le P_a^*(\mu_a)\le C_k\tau M .
                                                                    \tag{3}
$$
确实[停胞稿 (3)](../cosine/stopping.md)的平均绝对误差只需逐点外势上盖。硬钉可在各固定有限表先令所有无穷剂量同时截断，外势上盖保留，最后使截断强度趋无穷。分胞由未截断的表先固定生成。

由 (2)、子表极大性及 (3)，
$$
   \sum_a v_a P_a^*(\mu_a)\le o(\tau)M,\qquad
   \sum_C M_C|x(C)-x|^2\le C_{\epsilon,k}\tau M .                   \tag{4}
$$
每个低势点的单站向量为允许的 $u$，距 $x$ 至少 $c$。故这些点的 $M$ 总量至多 $C_{\epsilon,k,c}\tau M$。由[停胞稿 (4)](../cosine/stopping.md)在其它点的下盖和 $\mu_0(i)\le p_i$ 得 $P_0^*(\mu_0)\ge c''\tau M$。

置 $\nu=\mu_0/x_0$，则 $|\nu|=M$。由 $\mu_a(C)\le Q_a(C)$、(3)、(4) 及 Cauchy，
$$
        \sum_C|\mu_a(C)-x_a\nu(C)|\le C'\sqrt\tau M .
$$
事实上先把 $\mu_a(C)$ 换成 $M_C x_a(C)$，总费用 $O(\tau)M$；再换成 $M_C x_a$，最后对基准坐标作反向两步。故
$$
                 P_a^*(\mu_a)=x_a^3 P_a^*(\nu)+o(\tau)M .          \tag{5}
$$
具体按[弥散膨胀稿 (4)](../cosine/dilute.md)逐胞删至共同质量。每删一单位的三次费用至多 $C\tau$，因 $\mu_a+\nu$ 在任意球中受基准球荷的固定倍上盖。剩余各胞内耦合，三标直径至多固定大倍最大停止半径的截断部分只付 $O_k(e^2)M$，常数可依该大倍数。更大直径处两边截断均为一，用三标碰撞连续性再送该倍数到无穷。这里不需各 $x_a$ 有正下盖。

## 三次式的支撑半空间

由同一三标的全几何比较，对所有 $a$ 有 $P_a^*(\nu)\asymp_k\tau M$。对每一个实际 $P$，由 $\Phi_{P,s}(y)\in\mathcal C$ 在 $s=0$ 求右导，得
$$
                \sum_a(x_a-y_a)y_a^3 P_a\ge0 .
$$
同一式可传给截断核，
$$
            \sum_a (x_a-y_a)y_a^3 P_a^*(\nu)\ge-o(\tau) M.         \tag{6}
$$
说明这里的**共同**模板。按[同窗稿 (2) 及其后求和](../cosine/cubic.md)，每枚顶盒先按同一尺度、同一网格平移、同一磨光窗制出格上源，然后将站坐标分别乘 $k_a$。对固定层宽 $m$，任一违反列均可归一顶盒质量为一，再同时取切线和中心概率极限；$x,y$ 也可取收敛子列。各坐标除以同一尺度的 $g^2$ 后，极限正是同一光滑概率窗给出的 $P$，第零坐标有正下盖。故顶盒中的线性组合至少是 $-o(1)$ 乘第零坐标。将顶盒相加并按 $m$ 平均，所引求和证明对每个坐标同时适用，因坐标有限、系数有界。未截断短三标误差至多
$$
        C_{m,k}\sum_i\nu_i g(r_i)^2\nu(B_{r_i}(i))^2
                        \le C'_{m,k}e^2 M .
$$
固定 $\tau$，先送 $e\to0,L\to\infty$，再送 $m\to\infty$ 并令该稿中的核扰动比例趋零，即得 (6)。

由 $x_a,y_a\ge0$ 得 $(x_a-y_a)(x_a^3-y_a^3)\ge |x_a-y_a|^4$。故 (5) 和 (6) 给
$$
   \sum_a v_a P_a^*(\mu_a)
       \ge c_k'\tau M\sum_a |x_a-y_a|^4-o(\tau)M .
$$
因 $D(x)\ge c$，与 (4) 矛盾，证毕。

## 两个坐标

取 $k_0=1,k_1=k$，$u=(1,t)$ 固定，$0<t\le1$。记 $A=\inf_{X,f}P_1/P_0$，$0<A\le1$，$k=1$ 时为一。则对 $0<r\le1$，
$$
       \boxed{\qquad
           \max_{x\in\mathcal A,\ x_0=r} x_1
              =\big[t^{-2}+A(r^{-2}-1)\big]^{-1/2}.
       \qquad}                                                     \tag{7}
$$
确实右边在零点连续补零后是凹函数，因为 $t^{-2}\ge A$。其下图包含初始点并对全部 $\Phi$ 封闭，给上盖。单次流取 $2sP_0=r^{-2}-1$，令 $P_1/P_0\to A$，即有下盖。第零坐标趋零时的最优相对误差另见[弥散膨胀稿 (1)](../cosine/dilute.md)。本页没有排除某个尺度上的强胞产生新的比例。

## 基准荷与总质量之比可趋零

现在假定 $\inf_{(p,u)\in\mathcal W,\ a}u_a>0$。以 $Q_0$ 代总质量，只保留 $z_a=Q_a/Q_0$，$1\le a\le d$。则在同一极限下
$$
 \boxed{\quad
    \{z\text{ 的全部极限}\}
       =\overline{\{(x_1/x_0,\ldots,x_d/x_0):x\in\mathcal C,\ x_0>0\}}
       =:\mathcal B .
      \quad}                                                       \tag{8}
$$
右边是包含所有删去第零坐标的 $u$，并对下式封闭的最小闭凸集，
$$
          \Theta_{P,s}(z)_a=z_a
             \sqrt{\frac{1+2sP_0}{1+2sP_a z_a^2}},\qquad s\ge0 .
$$
确实正分母的两个向量作凸组合后，商向量以分母加权，能取到全部凸组合。对 $x_0>0$ 用时间 $s/x_0^2$ 作用 $\Phi$ 就得到 $\Theta$。反之，若商向量已在某个这样封闭的有界闭凸集内，反推相应的正锥并补原点，便包含 $\mathcal C$。所需有界性可由 $\Theta$ 在每坐标把输入移向 $\sqrt{P_0/P_a}$、全部这些比值有共同正上下界看出。原格的所有 $z$ 值也在某个固定的严格正紧盒内，因为站参数缩小固定倍后的荷至少保留固定比例。具体地单站由 $p$ 改成 $c p$ 时用 $\tanh$ 坐标版本的[容量 (1)](../../20261211-ising-kac-fold/packing.md)比较全部子测度，再用该稿 (4) 的逐站膨胀比较。

由 (1) 及对角化，(8) 只余上盖。对 $\lambda\ge1$ 作坐标方向的乘法加厚
$$
       \mathcal B_\lambda=\{z:\exists w\in\mathcal B,\
                         w_a/\lambda\le z_a\le\lambda w_a\}.
$$
它是紧凸集。令 $\Lambda$ 为包含所有极限向量所需的最小加厚倍率。假设 $\Lambda>1$，取 $1<\lambda<\Lambda$ 充分接近 $\Lambda$。对某列距 $\mathcal B_\lambda$ 有正下界的表，按
$$
              F(z)=\operatorname{dist}(z,\mathcal B_\lambda)^2
                                      +\epsilon |z|^2
$$
极大化非空子表，$\epsilon>0$ 依 $\lambda$ 充分小。令 $y$ 为新表 $z$ 的最近点，$n=z-y$，则 $|n|\ge c_\lambda>0$。又新表的所有聚点也在 $\mathcal B_\Lambda$ 中，故
$$
                     |n|\le C(\Lambda-\lambda)+o(1)
$$
由逐坐标截回较小盒即可。此处及下面当 $\lambda$ 接近 $\Lambda$ 时，$C$ 不依赖两者之差。

取一枚实现 $y\in\mathcal B_\lambda$ 的 $w\in\mathcal B$，写 $y_a=d_a w_a$。因 $n$ 为支撑法向，凡 $n_a>0$ 必有 $d_a=\lambda$，凡 $n_a<0$ 必有 $d_a=1/\lambda$。向量 $(d_a n_a)_a$ 在 $w$ 处支撑 $\mathcal B$。对 $\Theta_{P,s}(w)$ 在零处求导，即有
$$
       \sum_a n_a d_a(P_a w_a^3-P_0 w_a)\ge0 .
$$
以下商向量的和只取 $1\le a\le d$。于是
$$
 \sum_a n_a(P_a y_a^3-P_0 y_a)
       \ge\sum_a n_a d_a(d_a^2-1)P_a w_a^3
       \ge c |n| P_0 ,
$$
其中 $c>0$ 可在 $\lambda\ge (1+\Lambda)/2$ 时统一。把 $y$ 换成 $z$ 只损失 $C|n|^2P_0$。先选 $\lambda$ 近，再令 $\epsilon$ 充分小，可得对每个实际三次向量都成立的
$$
        \sum_a (n_a+\epsilon z_a)(P_a z_a^3-P_0 z_a)
                                               \ge c'_\lambda P_0 . \tag{9}
$$

最后用同一停胞表，记 $z_a(C)=Q_a(C)/Q_0(C)$。在 (2) 中用新 $F$、按 $Q_0(C)$ 加权，注意
$$
        \sum_C Q_0(C)(z_a(C)-z_a)
             = P_a^*(\mu_a)-z_a P_0^*(\mu_0)+o(\tau)Q_0 .
$$
误差为 $o(\tau)Q_0$，因为停胞稿原误差是按各自总荷支付。与 (4) 同理，右边向量和 $n+\epsilon z$ 的内积至多 $o(\tau)Q_0$，且 $\sum_C Q_0(C)|z(C)-z|^2\le C_{\lambda,\epsilon}\tau Q_0$。低势单站的商向量属于 $\mathcal B$，仍得 $P_0^*(\mu_0)\gtrsim\tau Q_0$。此时 (5) 用 $\nu=\mu_0$，系数改为 $z_a$，误差 $o(\tau)Q_0$。按 (6) 的同一分组把 (9) 传给截断三次式，就使上述内积至少为 $c'_\lambda P_0^*(\mu_0)-o(\tau)Q_0$，矛盾。故 $\Lambda=1$。

# 从偶扇区的远长度压力到每枚切线的磁判据

Lacia，ising-c2-08。采用[同楔乘积 (1)、(7)](product.md)、[单簇磁波 (1)–(3)](../cluster/magnet.md)、[双簇真长度](../cluster/limit.md)、[两端图分解](../cluster/graph.md)及其候选输入。用 $Q$ 表**真实抛物线模差**，$2ab=H+k^2$，$H=\mathsf M^2$。两种奇偶性都以
$$
  \mathcal P(c,x)
    =2\langle c,a x\rangle+
       \tfrac12\big(Q(a^2 c,x)-2Q(a c,a x)+Q(c,a^2 x)\big)          \tag{1}
$$
为压力型，$Q$ 在右边按平方根型读，定义域为[光面迹稿的图](flux.md#压力的图延拓)$\mathcal G$。在 $b>0$ 上以[真实抛物线的分解 (2)](../parabola.md)写 $Q=b(Y^2+\Lambda^2)$。本页不在奇扇区假定任何有界剖面测度的二阶矩等于 $\Lambda^2$。

## 逐切线的奇偶传递

在一条实际切线上，若
$$
     \mathcal P\le0\quad\text{于居中翻号偶的 }\mathcal G ,
$$
则 $\mathcal P\le0$ 在整个 $\mathcal G$ 成立。也可将两处符号同时倒转。

取右楔内一枚翻号奇的有界、紧局域、经小的紧支光滑 Poincaré 卷积的算子 $X$。记 $x=X\Omega$，第二簇取同一算子再经宽度 $\delta$ 的实推进高斯卷积 $X_\delta$，$x_\delta=X_\delta\Omega$。对
$$
                     y_R=X\tau_R(X_\delta)\Omega
$$
有 $\mathcal P(y_R,y_R)\le0$。确实 $y_R$ 翻号偶，逐切线真空分量在 (1) 中自动消失。对每个固定 $\delta>0$，[同楔乘积 (7)](product.md#任意两端的加法)给
$$
            \mathcal P(x,x)\|x_\delta\|^2
                         +\|x\|^2\mathcal P(x_\delta,x_\delta)\le0 .
$$
该稿的压力乘积式只用 $Q$ 的单侧保楔性、$V_R^* Q V_R=Q+2RG+R^2b$、$[a,[a,G]]=0$ 和有界对楔代表。两簇不要求各自为偶。推进与 $a,Q$ 的仿射关系给 $x_\delta\to x$ 于 $\mathcal G$，从而
$$
                         2\|x\|^2\mathcal P(x,x)\le0 .
$$
右楔测试在 $\mathcal G$ 的复张成稠密，见[光面迹图的稠密性](flux.md#压力的图延拓)。此处只需该稿中真实 $Q$ 的图结论，所用[抛物线域 (3)–(5)](../ward/domain.md)本来就适用于真实模差。翻号投影与各图算子对易，有限和也可直接作 $X$，故奇空间有同一符号。两扇区相互正交，压力交叉项为零。证毕。

特别由[单磁波 (1)](../cluster/magnet.md)，对该切线有
$$
                           j_X(q,q)\le0\qquad(q>0).                  \tag{2}
$$
确实对每个正的正则化参数，内部磁质量波在固定正紧 $b$、光滑紧 $k$ 外部带上属于 (1) 的图。使用 $8\mathcal P(\sqrt b\,x,\sqrt b\,x)=\mathcal J(x,x)$，或直接在外部积分正的 $1/(8b)$，再去正则化。全程的奇空间内部长度都是该磁波所属真实模差的长度。

## 一项渐近单侧条件

对任意切线 $X$，只在**居中偶**内部空间上记 $\mathscr D_X$ 为有紧正长度支撑、在所有质量幂域内的波。置
$$
  \begin{aligned}
   \mathcal J_X(z,z)
      &= 2\Re\langle\Lambda H^2 z,\Lambda z\rangle
                    -2\|\Lambda H z\|^2+8\langle z,H z\rangle ,\\
   U_X(L)
      &=\sup\{\mathcal J_X(z,z): z\in\mathscr D_X,\
           \mathbf1_{\{\Lambda\ge L\}}z=z,\ \|z\|+\|H^2z\|\le1\}.
  \end{aligned}                                                     \tag{3}
$$
上确界可为正无穷，因允许零波而非负，随 $L$ 非增。称实际归一切线的紧集为 $\mathcal K$，任取其中一列稠密切线 $X_n$，$n\ge1$。以下**一项**上盖已足够，
$$
   \boxed{\qquad
      \liminf_{L\to\infty}
             \sum_{n\ge1} 2^{-n}\frac{U_{X_n}(L)}{1+U_{X_n}(L)}
                                      =0 .
       \qquad}                                                      \tag{4}
$$
无穷取比值一。则在[单磁波稿](../cluster/magnet.md)和 t16w [一阶调和矩回归](../../20261211-conformal-locality/escape/length/average.md)的候选上游下，完整 Comparator C 成立。采用迹判据与偶空间的光面迹识别后，在每枚实际切线上还有 $\mathcal P=0$。反之若已知每枚实际切线上的偶压力非正，当然有 (4)。本页未证明 (4)。

(4) 等价于对所取每个 $n$ 分别有 $U_{X_n}(L)\to0$，由非负性和有界收敛即可。因此不要求不同切线的收敛速率一致。一个更强的充分条件是直接在单份偶内部直和 $\bigoplus_n\mathcal K_{X_n,\rm even}$ 上作 (3)，要求所得 $U(L)\to0$。只取支在第 $n$ 份的波即可。若所用估计有统一性，可用这后一版本。两种版本都不用不变概率或剪切列总强度的可积性。

## 从远长度到偶压力的符号

固定 $X$ 使 $U_X(L)\to0$。此步在指定的单条切线上进行，不用角分解、几何伸缩导数或任何跨中心假设。令 $y_R$ 为任意有限和的两个居中偶簇乘积。要求第一簇同在右楔、紧局域且光滑，第二簇也在右楔并多作推进高斯卷积。可以直接用[逆长度 (3)](../cluster/rate.md#抛物线荷的乘积式)的测试，即每簇还取一次 $\partial_b=[b,\cdot]$。不要求 $X$ 本身有伸缩律。取 $z_R=b y_R$，它满足[图分解 (3)](../cluster/graph.md#质量平滑与长度截断)。确实平移多项式的一致底空间上盖由 Leibniz 公式给出，低长度投影的消失用逆长度 (3)，逐个 $R$ 的加权图有限性用有界对楔代表的 $Q$ 乘积式。

按[图分解 (5)](../cluster/graph.md)将 $z_R$ 拆为低片和高片。固定 $L$ 时，含低片的压力各项在 $R\to\infty$ 时趋零。高片 $z_{R,h}$ 支在 $\Lambda\ge L-r$，其中 $r$ 为固定传播距离，$\|z_{R,h}\|+\|H^2 z_{R,h}\|\le c$ 一致。用该稿的截断、余弦卷积图逼近可直接在 (3) 中使用高片，保留 $\Lambda\ge L-r-1$。若另带外部重数，按正交基展开，用 $(a+b)^2\le2(a^2+b^2)$ 累加即可。这里仅对同一波作对角上盖。因此
$$
    \limsup_R\,8\mathcal P(y_R,b^3y_R)
         =\limsup_R\mathcal J_X(z_R,z_R)
                              \le 2c^2 U_X(L-r-1).
$$
令 $L\to\infty$ 后得非正。由[同楔的总导数消去 (5)–(6)](side.md#从总光向导数取回单簇)，得到该单切线的整个居中偶空间上 $\mathcal P\le0$。具体只须使用有限个共同正向 $v$ 平移的叠加，对固定高斯宽度取同楔加法再去宽度。在单簇 $b$ 谱上得到 $t^3\,d(p*n)(t)\le0$，两测度在零均无原子，取总质量即 $\|x\|^2\mathcal P(x,x)\le0$。这里没有伸缩窗或中心权要撤去。由上一节得到该切线上的 (2)。

## 从稠密切线到全部切线

先证 $X\mapsto\widetilde L_X(s)$ 对每个 $s>0$ 连续。由 t16w [调和矩 (1)](../../20261211-conformal-locality/midpoint/harmonic.md)，在 $r>0$ 每个紧段上 $I_{1,X}(r)$ 的截断误差对所有实际切线一致趋零，截断后的分离核配对随 $X$ 连续，见[分离多点连续性](../../20261211-conformal-locality/trace/compact.md#连续性)。因此 $L_X(r)=r^{-2} I_{1,X}(r)$ 在 $r$ 的正紧段随 $(X,r)$ 联合连续。又固定轴距归一有
$$
   L_X(r)=K_X(r)L_{\sigma_{\log r}X}(1),\qquad
   |L_X(r)|\le c K_X(r)
            \le c'(r^{-1-2\delta_-}+r^{-1-2\delta_+}) ,
$$
最后用[磁质量上盖](../../20261211-conformal-locality/light/scalar.md)的 Laplace 表示。故
$$
                   \widetilde L_X(s)=
                     \int_0^\infty t^6 e^{-t^2} L_X(st)\,dt
$$
由一致可积上盖连续。由 (4) 对每个 $X_n$ 有 (2)，故[磁波稿 (2)](../cluster/magnet.md#平均和单个参数)给 $\widetilde L_{X_n}(1)\le0$。稠密性遂给每枚实际切线 $\widetilde L_X(1)\le0$。由[一阶调和矩判据 (1)](../../20261211-conformal-locality/escape/length/average.md#判据)，得完整 Comparator C。

还可在使用回归判据之前直接取得 (2) 于全部切线。事实上 $j_X(q,q)$ 在每个正紧 $q$ 段一致有界且等度连续。按[单磁波 (1)](../cluster/magnet.md)以 $f_q(m)=\int_0^\infty e^{-qa}e^{-am^2}da$ 表出两个型，$q$ 的导数只多付一个 $a$，所引统一热波估计和 Cauchy 即给所需上盖。在 $q\downarrow0$ 或 $q\to\infty$ 两端，同一稿的计算给
$$
         |j_X(q,q)|\le c\big(q^{-3+\delta_-}+q^{-3+\delta_+}\big).
$$
若 $X_i\to X$，每个子列都有子子列使 $j_{X_i}(q,q)$ 在正紧段上一致收敛。由上述尾界和 $\widetilde L_X(s)$ 的连续性，极限与 $j_X(q,q)$ 对所有 $s>0$ 的 $q^{5/2}e^{-qs^2/4}$ 积分相同。由 Laplace 唯一性及连续性两者处处相等。此即逐 $q$ 的连续性，特别给出每一切线的 $j_X(1,1)\le0$。

最后说明全压力的结论。该[回归判据](../../20261211-conformal-locality/escape/length/README.md#平衡平均)的推导先排除全部非固定切线。对每一条固定切线取它本身的点质量为伸缩不变概率，[迹判据](../average.md#平均的范围)给真实 $\Theta$ 的真空谱为零。于是[光面迹的有序极限](flux.md)在居中偶的两楔测试上为零，因纵向分割只含 $\Theta$ 的真空波。由两端图稠密给偶部分 $\mathcal P=0$。在此仅对偶部分采用[二阶矩识别](../ward/equality.md)。将本页的奇偶传递应用于两个符号，得每一切线的全部 $\mathcal P=0$。这一步仍没有把奇扇区的长度认成任何剖面概率的二阶矩。

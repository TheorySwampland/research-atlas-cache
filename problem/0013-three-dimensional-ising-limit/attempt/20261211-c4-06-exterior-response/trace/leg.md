# 模型协方差扣除裸二点后的单腿导数

这是[后验表示](virial.md)中对白噪声作换元的一项正则性输入。仍用[任一精度的配对](pair.md)与[错配后验平方](square.md)的记号，模型为 $W+bX$，输入为 $Y=W+aX$，允许 $a=0$。$b$ 在固定正紧区间，$a$ 有固定上界。采用本端 [报告估计][input]、[单腿稿][residual]、[梯度比较][curvature] 及它们引用的候选输入。

## 结论

$D$ 为有界观测盒，$Q$ 为固定单位立方，$Q'$ 为任意单位立方，两者距 $D$ 边界至少二。令 $K(y-x)=E X(x)X(y)$，$J=\chi K$，其中 $\chi$ 是支在单位球的光滑偶函数，在原点附近恒一。记 $\mathbf D$ 为对白噪声的 Gaussian 导数，$B=B_{b,0,D}$，则

$$
 C(y,x)=\mathbf D_x B(y)
       =b^2\operatorname{Cov}_{b,D}(X(y),X(x)\mid Y).
$$

此处条件分布按**模型**计算，随后代入实际输入 $Y$。对任意固定有限 $p\ge2$，

$$
   \boxed{\displaystyle
   \left\|\|C(y,x)-b^2 J(y-x)\|_{H^1_y(Q';\,L^2_x(Q))}
                              \right\|_{L^p(Y)}\le C_p .}         \tag{1}
$$

常数不随两块距离或总盒大小增长。(1) 不宣称离得远时有衰减。特例是取支在 $Q$ 的光滑实函数 $f$，令

$$
              G(Y)=\int f(x)B(x)^2\,dx,\qquad
              \mathbf D_y G=2\int f(x)B(x) C(y,x)\,dx .
$$

则 $\mathbf D G$ 的 $H^1(Q')$ 范数在任意固定 $L^p(Y)$ 中一致有界。事实上 $C-b^2J$ 用 (1) 和 Hölder，剩下的卷积用 $\nabla J\in L^1$ 及 Young。这里 $\nabla J$ 单独未必平方可积。

## 两条腿靠近

在 $Q'$ 取足够小的固定盒 $U$，先估 $y$ 在同心四分之一盒、$x\in U$ 的部分。取盒宽 $l$ 使 $J=K$ 于所有 $y-z,\ z\in U$。给定 $U$ 外报告，用 [单腿稿 (3)][residual] 的记号，有

$$
  B(y)-b^2Y({\bf1}_U K(y-\cdot))
    = b P^{-1} F(y)-b^2\int_U K(y-z)B(z)\,dz ,\qquad
  F=\sum_{n\ge0}\frac{b^n}{n!} I_n(B_n(y,\cdot)).                 \tag{2}
$$

$P$ 为内报告的模型条件密度，$B_n$ 为从含一条未积腿的条件矩减去每个裸配对所余的核。这里 $B_n$ 与报告得分 $B$ 不同。由 [单腿稿 (2)][residual] 及其条件矩估计，$F$ 的 $H^1_y$ 范数和 $P$ 的各所需固定阶矩有上盖。先用外输入边际乘内白噪测度，控制所需高阶后再换到完整实际输入。给内坐标再作一次 $\mathbf D_x$ 时，$P,F$ 的系数均不变，每个第 $n$ 阶 Wiener 积分的 $L^2_x$ 导数二次范数只多因子 $\sqrt n$。先用 Hermite 超压缩，再把 $l$ 取得足够小，原来几何可和的估计仍成立，包括 $H^1_y$。除以 $P$ 时用小盒负矩并用 $\mathbf D_x P/P=B(x)$ 的局部矩。内输入换回的密度矩和外输入的模型后验均值矩按 [报告估计 (2)–(3)][input]、t13t [条件密度][density] 及[局部微分稿][local] 末节的条件换测度论证使用。给定外报告后的单项估计只需固定倍数的模型与实际振幅上界，$a=0$ 时内输入即白噪声。

对 (2) 右边最后一项，$\mathbf D_x B(z)=C(z,x)$ 绝对值至多 $b^2 K(z-x)$，由 [协方差比较][kernel]。在固定小盒内 $K$ 平方可积，$K,\nabla K$ 局部一次可积，故先积 $x$ 的平方再用 Young 即可。左侧内梯度恰为 $C(y,x)-b^2K(y-x)$。这证明近处的 (1)。

## 两条腿分离

还需估 $x\in Q\setminus U$。对每个这样的 $x$，与四分之一盒的距离至少 $3l/8$。以下把 (2) 中的 $U$ 换成同心半盒 $V$，并在 $V$ 与原 $U$ 外壁之间固定一张分隔面 $S$。对 $V$ 外的报告微分，$\mathbf D_x$ 此时只落在条件矩系数上及 (2) 的卷积项中。先说明这些系数的界。

先在原格计算，固定 $V$ 外报告。记 $\mu$ 为模型后验，未读 $V$。对 $V$ 内任意信号乘积 $L$，给定 $S$ 后，支在 $S$ 两侧的变量条件独立，于是

$$
 \mathbf D_x E_\mu L
   = b\,\operatorname{Cov}_\mu(X(x),L)
   = b\int \big(E_\mu[X(x)\mid S=\xi]-E_\mu X(x)\big)
                  E_\mu[L\mid S=\xi]\,\mu_S(d\xi).                \tag{3}
$$

格胞坐标的 Gaussian 导数转为 $dx$ 密度。括号为实场下改变远边界对 $x$ 的影响，绝对值由实场差比较及单臂控制在 $C_l$，不含格距逆幂。因 $B_n$ 是条件矩的线性组合，裸二点不随外输入微分，故 $\mathbf D_x B_n$ 用 (3) 同一权乘以 $B_n^\xi$ 再积分。对 $y$ 作中心差分时面 $S$ 和该权均不变。

如 [梯度比较 (3)–(4)][curvature]，固定图样 $\xi$ 后内点的均值上盖可用 $\mu$ 下均值的绝对值加 $C_l$，碰撞项仍按 t13t [条件碰撞][collision] 的中心化和非孤立对估计。这里须留意小盒求和时的常数。可把 $V$ 进一步改为覆盖四分之一盒的一批更小盒，每次仍使用原来同一张 $S$。这时 $l$ 已固定，均值增量 $C_l$ 不随更小盒的宽度 $l'$ 改变。在每个小盒的外部先给出其余全部报告，(3) 仍适用。取 $l'$ 足够小，得任意所需固定 $q$ 下

$$
 \left\|\|\mathbf D_x B_n^\mathrm{small}\|_
         {L^2_x(Q\setminus U;\,H^1_y L^2_{\bf z})}\right\|_{L^q(\mathrm{外})}
  \le C_l C_{l,q}^{n+1}\sqrt{(n+1)!}
                    (l')^{(3/2-\beta)(n+1)-1}.                   \tag{4}
$$

$\beta<3/4$ 为磁滑动上幂。无额外 $y$ 腿的条件矩有对应的 $C_l C_{l,q}^n\sqrt{n!}(l')^{(3/2-\beta)n}$ 上盖。这里对 $x$ 的积分只在体积至多一的区域，使用 (3) 的逐点权界。固定小盒 $l'$ 后将白噪坐标和格胞的极限传到连续场时，系数导数亦可用其与外部有界光滑柱读数的 Gaussian 分部积分识别。对每个固定 $D,n$，无导数系数在同一白噪参照下按[报告估计][input]的加权核收敛及密度负矩识别。带 $y$ 弱导数时先避碰撞再缩去薄带，如 [单腿稿][residual]。对外输入的 $L^q$ 上盖可在有限大盒上先按其密度作弱下半连续传递，等价地测试有限个光滑柱函数及有界空间窗，再用对偶范数。无需让 $S$ 的微观记录本身收敛。

用 (4) 在 (2) 的小盒版本逐项微分。仍由 Hermite 超压缩和减小 $l'$ 得 $\mathbf D_x(P^{-1}F)$ 的 $L^2_x H^1_y$ 范数的高阶矩。最后一项仍按近处的卷积估计。因远 $x$ 与 $y$ 有固定正距，补减 $b^2 J(y-x)$ 及其一阶导数也只花常数。有限覆盖证 (1)。

## 条件输入的范围

这里使用 [单腿稿][residual] 及 [梯度比较][curvature] 中的小盒碰撞、条件换测度和弱导数传递，不以固定大盒的 Gaussian 负矩作为大盒一致常数。新增之处在于 $\mathbf D_x$ 落在内混沌时只需一次阶数权，落在外条件矩时可按 (3) 取与 $y$ 无关的有界权。若只要下文的[截断配对公式](virial.md)，不需此处的协方差导数本身有任意幂的远距衰减。

[input]: ../information/input.md
[kernel]: ../information/kernel.md
[residual]: ../information/residual.md
[curvature]: ../audit/curvature.md
[local]: ../../20261211-conformal-locality/stress/local.md
[collision]: ../../20261211-conformal-locality/field/collision.md
[density]: ../../20261211-conformal-locality/field/density.md

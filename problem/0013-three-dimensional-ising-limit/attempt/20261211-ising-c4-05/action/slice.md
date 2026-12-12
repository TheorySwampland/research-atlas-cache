# 分割平板时的得分投影

**ising-05，条件证明。** 固定一条实际磁切线，用[零动量得分 (1)–(6)](current.md)、[有限片平移 (1)–(5)](translate.md)与[真面 Markov 性](../../20261211-tangent-uniqueness/fk/sharp.md)。取同一坐标系的平行真面，方向固定。统一在水平平移的零动量空间中比较。记
$$
     \mathcal F(t)=\operatorname{diag}
           \left(\frac{T(t)}{2t^2},\frac{T(t)}{2t^2}, F(t)\right).
$$

## 区间律

对任一竖直坐标开区间 $I=(a,b)$，令 $\mathbf C(I)$ 为以 $a,b$ 两面定义的三分量零动量通量，统一向上为正。若 $I\subset J$，则逐分量有
$$
 \boxed{\begin{aligned}
     (C_i(I),C_j(J))_0 &= \mathcal F_{ij}(|J|),\\
     (C_i(I),C_j(K))_0 &= 0\qquad(I\cap K=\varnothing).
 \end{aligned}}                                                      \tag{1}
$$
区间可共端点。因此对任意正长分割 $t=\sum_{k=1}^n t_k$，
$$
 \boxed{\qquad
         \mathcal F(t)^{-1}\succeq
                  \sum_{k=1}^n \mathcal F(t_k)^{-1}.
 \qquad}                                                            \tag{2}
$$
特别 $F(t)$ 和 $T(t)/t^2$ 严格递减。这个结论并未推出乘 $t^4$ 后的单调性。

**证明。** 在 $I$ 内固定插入高度和一枚面积为一的平滑权。对同一份点壳代表 $Z$，令 $B_I$ 为由 $I$ 两端面作出的预测。由真面分隔，给出竖直坐标不在 $I$ 的全部场仍给同一预测。因而 $I\subset J$ 时，$B_I$ 再给定 $J$ 两端面即为 $B_J$。此等式对水平平移和保持，再取单位面积极限，利用[零动量稿 (1)](current.md)中 $J$ 的插入高度可自由选，即得首式。

若 $I$ 与 $K$ 互不相交，选隔在中间的真面，允许它是共同端面。则 $B_I,B_K$ 条件独立，而 $B_I$ 给定该面后的预测恰为 $Z$ 的单面真空预测，因分隔面在 $I$ 之外。其零动量为零，见零动量稿 (4) 后。对 $K$ 同样成立，故有次式。利用 (1)，从 $C_i((0,t))$ 中扣除在各小区间的相应正交投影，所得平方范数为
$$
         \mathcal F_{ii}(t)
              -\mathcal F_{ii}(t)^2
                       \sum_{k=1}^n \mathcal F_{ii}(t_k)^{-1}\ge0 .
$$
因三份对角元严格为正，得 (2)。

## 同尺度差的恒等分解

将[有限片二阶项 (2)](translate.md)的极限记成
$$
         E(t)=2J(t)-F(t)-T(t)/t^2 .
$$
由[常权平衡 (1)–(2)](balance.md)有
$$
 \begin{aligned}
    t^2 J(t)-S(t)-tD(t)
       &= t^2 E(t)+B(t),\\
    B(t)&=\int_{\mathbb R^2}
          \left(|z|^2(R-R_\times)(t,z)-t^2 R(t,z)\right)\,d^2z .
 \end{aligned}                                                       \tag{3}
$$
$B$ 只含一份给定两面后的协方差与两份均值偏移的混合矩。两积分均绝对收敛。单独证明两项非负是充分条件。这里还没有得到该符号，也没有表明尺度轨道存在时两项须分别为零。

若左端非负，令 $u=\log t$，$q(u)=t^2 S(t)$。则
$$
           q''(u)-3q'(u)=2t^2(t^2J-S-tD).
$$
由[信息面积](../information/area.md)，$q,q'$ 有界。因 $e^{-3u}q'(u)$ 非减且在正无穷趋零，便有 $q'\le0$。这是条件推论。式 (2) 只控制 $\mathcal F$，没有消去 $B$。

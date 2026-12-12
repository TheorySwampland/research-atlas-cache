# 每个有限远点测到的局部半阶型

**ising-c4-05，条件证明。** 用[仿射消去 (1)](affine.md)、[三点融合 (1)](fusion.md)及[无穷远谱双侧界 (1)](../evolution/lower.md)。$Q_X$ 为[无穷远法向型](../evolution/infinity.md)，$j=j_X^\circ$ 为 ising-c4-03 [无参考窗的正六次核](../../20261211-ising-c4-03-even-channel/plane/energy.md)，$V_z$ 为[有限端点形式 (1)](triple.md)。对任一实际切线，$|z-x_0|=R$，实光滑 $f$ 支在 $x_0$ 旁半径 $s$ 圆盘内，$s/R$ 充分小，有一致的 $\rho>0$，
$$
  \boxed{\qquad
       V_z(f,f)=j(R)Q_X(f,f)\,[1+O((s/R)^\rho)]
           \asymp R^{-6}\|f\|_{\dot H^{1/2}(\mathbb R^2)}^2 .
     \qquad}                                                       \tag{1}
$$
相对误差不依赖 $f$ 的符号、导数及频率。等价地，(1) 左侧为正高度趋零的法向真空预测在远处 $z$ 的局部法向能量。该结论仍允许 $j(R)R^6$ 和无穷远谱除以频率随尺度变化。

## 正核的半径变化

若 $|x-x_0|\le s$，有
$$
                  j(|x-z|)=j(R)[1+O((s/R)^{\rho_0})].              \tag{2}
$$
取 $l=\sqrt{sR}$。按所引远能量 (1)，$e_z(A_l^x,A_l^x)=j(|x-z|)B_X^\circ(A_l,A_l)[1+O((l/R)^\eta)]$。将 $x$ 换成 $x_0$ 对左侧只改相对 $O(s/l)$。确实，平移磁窗之差的绝对权由 $C s/l$ 乘一枚固定稍大非负窗上盖。利用[法向正性稿](normal.md)的递增交叉非负，或[平方标定](square.md)中逐底面条件 FKG，再按清洁 Harnack 将稍大窗的正能量同原窗比较即可。半径 $l$ 的几何可自始选用支撑在允许尺寸一半之内的参考窗。故有 (2)。

## 分离尺度

记 $d=|x-y|$，$\lambda=\sqrt{s/R}$，先看 $d<\lambda R$。在[仿射消去 (1)](affine.md)中，两权都取 $f$，则
$$
 B_z(x,y)=(f(x)-f(y))^2
       +f(x)^2\frac{w_x\cdot (y-x)}{|w_x|^2}
       +f(y)^2\frac{w_y\cdot (x-y)}{|w_y|^2},\qquad w_x=x-z .
$$
对平方项，用[融合 (1)](fusion.md)、(2) 与 $|J(d)|\lesssim d^{-3}$，将核换成 $j(R)J(d)$，总费用至多
$$
       C R^{-6}\big[\lambda^\eta+(s/R)^{\rho_0}\big]
                                     \|f\|_{\dot H^{1/2}}^2 .
$$
两项线性项一起截去 $d\le\epsilon$ 再令 $\epsilon\downarrow0$。对第一项，在固定 $x$ 时用核的局部首项 $j(|x-z|)J(d)$，其在每个同心环带上的积分严格为零。对余项径向积分支付
$$
     C R^{-7}\int_0^{\lambda R} (r/R)^\eta\frac{dr}{r}\,\|f\|_2^2
                 \le C' R^{-7}\lambda^\eta \|f\|_2^2 .
$$
第二项相同。此处不能直接按单项的一阶绝对差积分 $d^{-3}$。

当 $d\ge\lambda R$ 时，两端不能同时落在原圆盘内。仍以 $x$ 在支撑上为例。若 $|y-z|<R/8$，在 $z$ 展开[融合首项](fusion.md)，此时 $B_z=f(x)^2 w_x\cdot w_y/|w_x|^2$。首项抵消，余项积分花 $C R^{-7}\|f\|_2^2$。其余位置取绝对值，用[三点稿 (2)](triple.md)，$d\asymp R$ 或小于 $R$ 时可按 $C R^{-6}d^{-3}$，$d\gg R$ 时按 $C R^{-3}d^{-6}$ 并允许权增至 $C(d/R)f(x)^2$。总上盖为 $C R^{-6}(\lambda R)^{-1}\|f\|_2^2$。补上 $j(R)J(d)$ 的远距平方差同阶。

由[无穷远谱下盖 (1)](../evolution/lower.md)及其有界支撑估计，
$$
    \|f\|_2^2\lesssim s\,Q_X(f,f),\qquad
    \|f\|_{\dot H^{1/2}}^2\asymp Q_X(f,f).
$$
代入后，所有误差均为目标相对正幂，证 (1) 几乎处处成立。$V_z(f,f)$ 与 $j(|z-x_0|)$ 对 $z$ 连续，故同一估计对每个所述 $z$ 成立。该方法没有要求三点核逐点定号。

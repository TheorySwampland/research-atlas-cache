# 两份正质量谱与法向真空项的剪切扣除

任取一条磁切线。采用[分离应力核](../../stress/kernel.md)、[平面投影与正时间半群](../../../20261211-tangent-uniqueness/fk/sharp.md)和[零切向动量的剪切下界](shear.md)。令 $A$ 为正时间生成元，$P$ 为水平自伴动量，水平平移记 $e^{iy\cdot P}$。以下所有空间窗为实光滑紧支。写
$$
 \begin{aligned}
    W_3(f,h)&=\int f(z)E[T_{33}(z,h)\mid\xi]\,d^2z,\\
    W(v,h)&=\sum_{a=1}^2\int v_a(z)E[T_{3a}(z,h)\mid\xi]\,d^2z,\\
    U(f,h)&=\int f(z)E[\Theta(z,h)\mid\xi]\,d^2z .
 \end{aligned}
$$
高度 $h>0$，可用[点壳代表](../../local/point.md)。$J$ 为平面九十度旋转。不同于[通量稿](flux.md)中的条件协方差，这里直接研究减去的那一项。

有以下非负差额，随 $h$ 减小单调增加，且 $0<h<1$ 时
$$
 \boxed{\begin{aligned}
  \|W_3(f,h)\|_2^2-\|A^{-1}W(J\nabla f,h)\|_2^2
     &=\frac{\pi}{48}\|\Delta f\|_2^2
                    \int_h^1 s^5 b_X(s)\,ds+O_f(1).
 \end{aligned}}                                                      \tag{1}
$$
左端第一项总有对数发散，第二项也同阶，两个主项的差只含迹。误差对切线一致。两项所用 $A^{-1}$ 等负幂取于 $\ker A$ 的正交补。

更精确地，在以下向量的联合谱上置 $B=1-|P|^2/A^2$，$0\le B\le1$。有
$$
 \boxed{\quad
  \|B W_3(f,h)\|_2^2-\|\sqrt B\,A^{-1}W(J\nabla f,h)\|_2^2
       =\tfrac14\|A^{-2} U(\Delta f,h)\|_2^2 .
      \quad}                                                         \tag{2}
$$
因此对任意一个给定非零 $f$ 和任意正高度，(2) 左端的相等情形等价于该条切线有尺度律。并未证明这种相等或 (1) 的次对数界。

## 傅里叶延拓及精确守恒

令 $C_{ij,kl}(x)=\langle T_{ij}(x)T_{kl}(0)\rangle$，分离时为偶核，$|C(x)|\le C_0 |x|^{-6}$。取变换约定 $\widehat f(p)=\int e^{-ip\cdot x}f(x)\,d^d x$，逆变换带 $(2\pi)^{-d}$。以下延拓不留多项式自由度：
$$
         \widehat C(p)=\int C(x)
               [\cos(p\cdot x)-1+(p\cdot x)^2/2]\,d^3x .            \tag{3}
$$
绝对值积分至多 $C |p|^3$，原点用四次余项，无穷远用二次上盖。对远离原点的测试逆变换，减项只读原点的导数，所以逆变换在分离处确为原核。由分离守恒，$p_i\widehat C_{ij,kl}(p)$ 是多项式，因逆变换支于原点。全尺度 $O(|p|^4)$ 上盖只允许四次齐次项，奇偶性又使这项为零。同理另一对指标也横向。

写 $L_{ij}=|p|^2\delta_{ij}-p_i p_j$。当 $p\ne0$，横向性及同时正交变换的协变性使 $\widehat C$ 只有横向无迹对称和迹两个系数。用 $r>0$ 表质量参数，存在两份正测度 $\rho_2,\rho_0$ 使
$$
 \begin{aligned}
  \widehat C_{ij,kl}(p)
    &=(L_{ik}L_{jl}+L_{il}L_{jk}-L_{ij}L_{kl})
                         \int_0^\infty \frac{d\rho_2(r)}{r^2+|p|^2}\\
    &\quad+\tfrac14 L_{ij}L_{kl}
                         \int_0^\infty \frac{d\rho_0(r)}{r^2+|p|^2}.
 \end{aligned}                                                      \tag{4}
$$

## 只用整面配对取得质量谱

令 $k_2(t)=k_{X,S}(t)$，$S$ 为任一水平单位无迹对称张量，$k_0(t)=2\pi\int_t^\infty s b_X(s)\,ds$ 是[平面迹核](../../trace/plane.md)。有
$$
         k_j(t)=\int_0^\infty e^{-tr}\,d\eta_j(r),\qquad
         \eta_j([0,R])\le C R^4
                          \qquad(j=0,2).                            \tag{5}
$$
确实，对有限方片作平面平均并除以面积平方根，取正高度 $a$。反射给平片自配对，谱定理给间隔 $t>2a$ 的 Laplace 表示，以该向量的正时间谱测度乘 $e^{2ar}$ 即可。减小 $a$ 时，向量间按半群传递，故此正测度不变。自配对由 $|x|^{-6}$ 上盖积分至多 $C t^{-4}$，取 $t=1/R$ 给所示测度界。方片增大时按紧区间抽取测度，送到极限。多项式界允许在任意固定正距离上去掉无穷远尾，方片配对的极限正是 $k_j(t)$。特别没有零质量原子。

取 $p=u e_3$，先以 $S$ 收缩两端，或两端都取迹。(3) 的值分别是
$$
   2\int_0^\infty k_j(t)
      [\cos(ut)-1+u^2 t^2/2]\,dt
         = 2 u^4\int_0^\infty\frac{d\eta_j(r)}{r^3(r^2+u^2)} .
$$
这给 (4)，其中
$$
       d\rho_2(r)=r^{-3}d\eta_2(r),\qquad
       d\rho_0(r)=2r^{-3}d\eta_0(r),\qquad
       \rho_j([0,R])\le C R .                                      \tag{6}
$$
最后一式由 (5) 按二幂和。由[剪切下界](shear.md)，另有固定 $0<c_1<C_1$ 使 $\rho_2([c_1R,C_1R])\gtrsim R$。只需在 $k_2(1/R)$ 的下盖中用 (5) 去掉两尾。若[全尺度正下界分支](../../trace/compact.md)成立，$\rho_0$ 同样有此下界。

## 比较两个极化方向

取水平动量 $p_\parallel$，$q=|p_\parallel|$，$\lambda=\sqrt{r^2+q^2}$。在水平坐标中将 $p_\parallel$ 转到第一轴，以 $u$ 为第三动量。在 (4) 中 $L_{33}=q^2$、$L_{22}=q^2+u^2$、$L_{32}=0$。对 $u$ 作逆变换且只取正时间距离 $s$，有
$$
 \begin{aligned}
    C_{33,33}(p_\parallel;s)
        &=\int\frac{q^4 e^{-s\lambda}}{2\lambda}
                                 (d\rho_2+\tfrac14 d\rho_0),\\
   -C_{32,32}(p_\parallel;s)
        &=\int\frac{q^2 r^2 e^{-s\lambda}}{2\lambda}\,d\rho_2,\\
     C_{\Theta,\Theta}(p_\parallel;s)
        &=\int\frac{r^4 e^{-s\lambda}}{2\lambda}\,d\rho_0 .
 \end{aligned}                                                      \tag{7}
$$
具体先将 $r$ 限制在正紧区间。多项式除以 $u^2+\lambda^2$ 后只在零时间留下接触项，因为正时间逆变换是 $e^{-s\lambda}/(2\lambda)$ 乘分子在 $u=i\lambda$ 的值。再按 (6) 去限制，(4) 右端在实动量上一致有 $O(|p|^3)$ 上盖，故可按分布收敛。式 (7) 在任何正时间紧区间有指数尾。第二式的负号恰为 $T_{32}$ 在水平面反射下的符号。

用半群和水平平移，测试高度 $h$ 的向量对距离增量 $b$ 和任意水平位移的配对，由 (7) 取 $s=2h+b$ 再作平面傅里叶逆变换。正时间 Laplace 与平面傅里叶的唯一性识别 $A,P$ 联合谱，即右端的 $(\lambda,p_\parallel)$ 推前，平面窗另付 $|\widehat f(p_\parallel)|^2 d^2p_\parallel/(2\pi)^2$ 等权重。故 $B$ 在这些向量上对应 $r^2/\lambda^2$，所有负幂所需的组合都可积，由 (6) 及 $q\le\lambda$。

记 $d\omega_f=|\widehat f(p_\parallel)|^2 d^2p_\parallel/(2\pi)^2$。因 $J\nabla f$ 指向旋转后的第二轴，(1) 左边精确为
$$
         \int d\omega_f \int
             \frac{q^4 e^{-2h\lambda}}{2\lambda}
                 \left[\frac{q^2}{\lambda^2}d\rho_2
                               +\frac14 d\rho_0\right].             \tag{8}
$$
所以它非负且随 $h$ 减小单调增加。在 (2) 中，第一项的谱权再乘 $r^4/\lambda^4$，第二项再乘 $r^2/\lambda^2$，故 $\rho_2$ 部分完全消去。$\rho_0$ 部分恰是 (7) 末行用 $\Delta f$ 再乘 $1/(4\lambda^4)$，证明 (2)。对非零 $f$，右边为零等价于 $\rho_0=0$。由 (5)、(6) 和[迹判据](../../stress/trace.md)即得尺度律。

## 对数主项

由 (6) 对任意 $q>0$，
$$
       \int\frac{q^2}{(r^2+q^2)^{3/2}}\,d\rho_j(r)\le C .
$$
因此 (8) 和 (2) 右端相差 $O(\|\Delta f\|_2^2)$，一致到 $h=0$。由 $A^{-4}$ 的 Laplace 积分，(2) 右边等于
$$
     \tfrac1{24}\int_{2h}^\infty (s-2h)^3 I_f(s)\,ds,\qquad
     I_f(s)=\iint\Delta f(z)\Delta f(w)
                     b_X\big(\sqrt{|z-w|^2+s^2}\big)\,d^2z\,d^2w .
$$
当 $0<s<1$，用平移相关在零点的二次余量及 $O(|x|^{-6})$ 得 $I_f(s)=\|\Delta f\|_2^2 k_0(s)+O_f(s^{-2})$。$s\ge1$ 时直接用 $O_f(s^{-6})$。故
$$
      \tfrac1{24}\int_{2h}^\infty (s-2h)^3 I_f(s)\,ds
       =\frac{\|\Delta f\|_2^2}{24}
                    \int_h^1 s^3 k_0(s)\,ds+O_f(1).
$$
换积分给 $\int_h^1 s^3 k_0(s)\,ds=(\pi/2)\int_h^1 s^5 b_X(s)\,ds+O(1)$，证 (1)。对两个分开范数的剪切部分，(7) 和 (6) 及其环带下界直接给 $f\ne0$ 时的 $\asymp_f\log(1/h)$，取固定正动量带作下界即可。

(4) 与 (7) 只使用真空二点；把质量乘子作用到该谱向量，并不说明所得量在全场中是局部插入。特别未据此引入局部的 $\Box^{-1}\Theta$。

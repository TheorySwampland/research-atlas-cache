# 首态的原始磁插槽正测度

本端 ising-c4-07，Lacia。采用[强迹 (1)–(6)](trace.md)、[平移平均的各阶矩 (1)](integrability.md)（亦可用 t16v [高尾稿 (1)](../../20261211-tangent-uniqueness/shell/stationary/moment-tail.md)）、[磁归一 (1)–(3)](../exterior/power.md)及各自候选输入。固定任意实际切线 $X$，$g(r)=\sqrt{K(r)}$ 为磁二点平方根。首态 $v_{r,x}$ 正取向，$0<r\le1$，$\rho_x(y)=r^2+|x-y|^2$，$N_r=g(r)/\ell(X_{[r]})$，$F_r(f)=N_r\int f(x)v_{r,x}d^2x$。下文 $f$ 为光滑紧支非负面窗。用全部候选输入时常数可对实际切线一致。

## 两种正测度

对中心 $x$、位置标记 $y$ 和面记录 $\xi$ 取

$$
 \begin{split}
    d\Theta_r^f
       &=\frac{N_r f(x)}{r\lambda_r}
           \rho_x(y)\,\mathfrak T(Dv_{r,x})(\xi,y)\,
                       d^2x\,\pi(d\xi) M_1(dy),\\
    d\Upsilon_r^f
       &=\frac{N_r f(x)}{r\lambda_r}
           \rho_x(y)\,D_yv_{r,x}\,
                       d^2x\,\pi(d\xi) M_2(dy).
 \end{split}
$$

$\Theta$ 只要求位置局部有限；$\Upsilon$ 为 t16v [一阶正流 (1)](../../20261211-tangent-uniqueness/shell/stationary/current.md)除以 $\lambda_r$。相对梯度随中心的可测性取 $A$ 图中平移的强连续性及[强迹 (1)](trace.md)。两者均非负。对 $P$ 是原始面磁窗 $m_j=\xi(g_j)$ 及有界正高度紧支预测 $u_i$ 的联合多项式，记
$$
     d_1 P=\sum_j g_j(y) P_{m_j},\qquad
     d_2 P=\sum_i D_yu_i\,P_{u_i}.
$$

[混合分部 (6)](trace.md)在首态上直接给

$$
  \boxed{\qquad
       E[F_r(f)P]=\int d_1 P\,d\Theta_r^f
                                +\int d_2 P\,d\Upsilon_r^f .
         \qquad}                                                     \tag{1}
$$

其中任一端可再乘光滑中心权，等同于更改 $f$。尤其对光滑紧支面窗 $h$，

$$
 \begin{aligned}
   \int h(y)\,d\Theta_r^f
       &= E[F_r(f)\xi(h)]\\
       &\longrightarrow
          \iint f(x)h(y)K(|x-y|)\,d^2x\,d^2y .                     \tag{2}
 \end{aligned}
$$

故 $\Theta_r^f$ 的两位置边际在任意紧片上依连续位置测试收敛到 $f(x)K(|x-y|)\,d^2x\,d^2y$。证明先用 (2) 及其中心权版本，再用局部总质量上盖和位置可分测试的一致逼近。极限没有对角质量；具体在固定紧片内 $\{|x-y|\le s\}$ 的质量上极限至多 $C_f s^{2-2\beta}$。这个极限的边际无须沿 $\lambda_r$ 收敛子列选取。

## 记录的控制

在每枚固定位置紧片 $Y$，对每个固定 $p>1$ 及每个非负递增或非负递减的面读数 $Z$ 有

$$
        \boxed{\qquad
             \int_{\{y\in Y\}} Z\,d\Theta_r^f
                                 \le C_{f,Y,p}\|Z\|_{L^p(\pi)} .
              \qquad}                                                \tag{3}
$$

这里的单调性先按非负面磁窗的坐标单调性，再允许同界二次闭包及非负截断极限。没有在 (3) 放入任意面事件。

取光滑紧支 $h\ge0$ 在 $Y$ 上至少为一，$m=\xi(h)$。按 (1)，对任意光滑单变量函数 $a$，在 $a,a'$ 有界或至多多项式增长时，有

$$
                  \int h(y) a'(m)d\Theta_r^f=E[F_r(f)a(m)].
$$

同样可在 (1) 对有限个原始面磁坐标使用光滑函数和相应链式法则，前提为函数及一阶导数至多多项式增长。固定 $r$，用[强迹 (1)](trace.md)的记录 $L^q$ 界和磁坐标的次高斯尾，先对指数函数用 Taylor 逼近，再用 Fourier 反演得光滑紧支版本，去截断即可。因而对 $L\ge1$，
$$
             \int_{\{|m|>L\}} h(y)\,d\Theta_r^f
                            \le C_f e^{-c_h L^2}.                    \tag{4}
$$
确实正尾用 $(m-L)_+$ 作光滑逼近，负尾用 $-(-m-L)_+$，右端由 Cauchy 及 $F_r(f)$ 二次上盖估计。可用在 $L$ 以下稍早转折的一致光滑上盖，不需要尾边界零质量。

对 $0\le Z\le1$ 的光滑递增柱和任意 $L\ge1$，在 (1) 取 $Z$ 乘 $(m+L+1)_+$ 的光滑版本，令其导数为一于 $m\ge -L$。两个梯度项均非负，故由 (4) 有

$$
    \int h Z\,d\Theta_r^f
        \le C_{f,h,q}(1+L) \|Z\|_{L^q(\pi)}
                                          +C_f e^{-c_h L^2}
                             \qquad(q>1).
$$

上盖用任意固定高阶的 $F_r(f)$、$m$ 的矩。递减情形可取 $-(L+1-m)_+$，导数仍非负且乘积中另一项亦非负。对每个 $q_1>q$，取 $L$ 为 $C\sqrt{\log(2/\|Z\|_q)}$，可把右侧上盖改成 $C\|Z\|_{q_1}^{q/q_1}$，或直接在 $Z$ 为单调事件指示时得到 $C\pi(Z=1)^{1/q_1}$。固定 $r$ 下由 $\Theta_r^f$ 在 $Y$ 上的记录边际绝对连续，可先取同界二次闭包，再对单调读数的上水平集作递增斜坡逼近。最后取 $1<q_1<p$，对上水平集用层饼积分和 Markov，即以单位 $\|Z\|_p$ 归一后积分 $\min(1,t^{-p/q_1})$，得 (3)。

特别地，任意固定面磁窗在这份测度下有一致次高斯尾，有号窗先分成两枚非负光滑窗之差。对有限或可数个磁窗的坐标可取紧的联合子列。任一这样获得的坐标极限 $\Theta^f$ 在全部纯磁多项式上满足
$$
                     E[\xi(f)P]=\int d_1 P\,d\Theta^f .           \tag{5}
$$
这里位置和磁坐标都只需连续测试加统一高阶矩，左端用磁归一极限。(2)–(4) 还允许在每个所用的 $y$ 紧片上统一截断记录及去掉对角邻域。

## 只需在原始面磁坐标上识别的一项条件

固定这条切线。若有一列 $r\downarrow0$ 和一个常数 $a>0$，使对全部上述 $f$、每个原始面磁多项式 $P$ 和所有紧支光滑 $h$ 满足 $\operatorname{dist}(\operatorname{supp}h,\operatorname{supp}f)>0$ 时，

$$
 \boxed{\quad
       \int h(y)P\,d\Theta_r^f
       \ \longrightarrow\
        a E\iint f(x)h(y)P |x-y|^2 k(x,y)\,M_1(dx) M_1(dy),
       \quad}                                                        \tag{6}
$$

则该切线有尺度律。若每条实际切线上各自成立，按[磁点判据](../../20261211-scale-rigidity/lacunary/pole.md)的共同后续及固定点选择得到 C。这里 $a$ 在一条切线内固定，允许随切线变化。**尚未证明 (6)。** 这项条件中没有二次标记处的带号探针。

证明。由 03 [双一次标记 (2)](../../20261211-ising-c4-03-even-channel/plane/chain.md)，取 $P=1$ 时右边的两位置密度是 $a f(x)|x-y|^2 K_0(|x-y|)/2$，其中 $K_0(d)=-K'(d)/d$。因此 (2) 强制 $K(d)=-(a/2)d K'(d)$。对任一固定磁多项式，右边的带记录密度由同稿的两端分部及 t13t [反号删除 (4)](../../20261211-conformal-locality/choice/magnetic/planar.md)控制。更具体地，在互隔位置上
$$
     E[P\, k(x,y) M_1(dx) M_1(dy)]
        =\tfrac12 D_{xy} S_{2+n}\!\left(x,y;\mathbf g\right)d^2x\,d^2y
$$
当 $P=\prod_{j=1}^n\xi(g_j)$，$D_{xy}$ 是两个指定点的混合法向导数。可由[双一次标记 (2)](../../20261211-ising-c4-03-even-channel/plane/chain.md)的正源式沿有限个非负源参数在零取导，或按同稿在镜反差上配剩余磁多项式；有号窗再线性分解。分离区域内标记核有确定上界、两端质量有各阶矩，故取导合法。该密度的绝对值至多 $C_{\mathbf g} K_0(d)$，由逐边稿 (4)。乘 $d^2$ 后在对角附近可积。借 (2)–(4) 及位置分割将 (6) 扩展到 $h$ 与 $f$ 支撑不分离，先在离对角紧片上用有限个分离乘积逼近。

代入 (5)，恰得
$$
                   E[\xi(f)P]=a E[V(f)P],
$$
其中 $V$ 为 t16x [逐槽速度 (1)](../../20261211-ising-kac-fold/generator/velocity.md)。由磁多项式稠密和[逐槽判据](../../20261211-ising-kac-fold/generator/velocity.md#逐槽尺度判据)即证。

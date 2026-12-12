# 伸缩速度的全高度应力积分

ising-10（t17r）内部稿。采用[单点偶极系数](dipole-flux.md)、[剪切通量的贴面展开](shear.md)、[任意局部探针](probe.md)、[高度幂尾](length.md#一致幂误差)和 t13t [分离处守恒](../../20261211-conformal-locality/stress/contact.md#归一化改进与分布的符号)的候选输入。下式是单条实际磁切线上的恒等式，不需要[全律次序判据](order.md)的正表示。各项待独立复核。

## 公式

以 $X,Y$ 表独立的两份同一实际归一切线。令 $D=X_0-Y_0$，$\Lambda=\mathcal L_+$。$G$ 取任一紧支光滑面窗上的奇柱多项式或一枚固定的[正源读数](source.md#剖面)。记 $\Theta=\operatorname{tr}T$，$\rho$ 为任一非负光滑紧支面概率窗，置
$$
 \begin{aligned}
   F_t(G)&=-\sum_{j=1}^2\int z_j
        \Lambda[(T^X_{3j}-T^Y_{3j})(z,t)G(D)]\,d^2z,\\
   B^\Theta_t(G)&=t\int
        \Lambda[(\Theta^X-\Theta^Y)(z,t)G(D)]\,d^2z,\\
   \lambda(t)&=F_t(D(\rho)),\qquad k(t)=B^\Theta_t(D(\rho)),\\
   R^\Theta_t(G)&=B^\Theta_t(G)-k(t)I_t(G).
 \end{aligned}                                                       \tag{1}
$$
用[反对称流](locality.md#尾部及挖孔) $I_t$，$t\partial_t$ 记作点号。两枚标定量均与 $\rho$ 的选取无关。对全部 $G$ 有
$$
 \boxed{\begin{aligned}
       \dot F_t(G)&=-B^\Theta_t(G),\qquad \dot\lambda(t)=-k(t),\\
       b_X(G)&=\int_0^\infty
               \left[R^\Theta_t(G)+\lambda(t)\dot I_t(G)\right]\frac{dt}{t}.
 \end{aligned}}                                                       \tag{2}
$$
第二行方括号中的两项**分别**对数绝对可积。$b_X$ 的约定是[剪切稿 (1)](shear.md#结论)，对 $G=E_f$ 就是 $\partial_s|_0 L(f_s)$。这里不需假设 $\lambda$ 趋于常数。

## 两端与守恒

$F_t$ 的积分在每个正高度收敛。详细地，当 $r=t+|z|$ 远大于固定支撑时，
$$
    |\Lambda[(T^X_{3j}-T^Y_{3j})(z,t)G]|
                      \le C_G t r^{-4}.                             \tag{3}
$$
确实 $t\ll r$ 时取[正负高度半差](dipole-flux.md#两种一阶系数)，在半径可比于 $r$ 的薄壳上用垂直一阶导数，多得 $t/r$；$t\asymp r$ 直接用正高度自身的壳。$G$ 整体翻号奇投到另一壳只付 $C_G g(r)$，抵消总荷的 $C/g(r)$。对所有分量都可用无奇性增益的 $C_G r^{-3}$，任意一阶导数可用 $C_G r^{-4}$。

点应力在正半空间内满足分离守恒。这里可先用固定紧支体窗的平面逼近和远端磁窗，再用有界预测、指数矩与点外导数上盖传递。固定正高度紧区间上，按 (3) 后的导数上盖可在积分内微分。由
$$
   \partial_t T_{3j}=-\sum_{i=1}^2\partial_i T_{ij}
$$
在 $z$ 上分部，得 $\dot F_t(G)$ 等于 $-t$ 乘水平对角分量差的整面积分。没有远处边界项，半径 $R$ 截断处的额外导数 $O(R^{-1})$、显式位置 $O(R)$、应力 $O(R^{-3})$、面积 $O(R^2)$ 合计趋零。另对 $T_{33}$ 不乘位置作同一计算，整面配对的积分对 $t$ 恒定。因大高度时由 $C_G r^{-3}$ 有 $O(1/t)$ 上盖，该积分恒为零。于是可在前一式中把水平对角和换成迹，证明 (2) 第一行。

由[线性窗 (6)](dipole-flux.md#双层的一枚线性窗)和[局部检验 (2)](probe.md#局部变量)，$\lambda,k$ 一致有上盖。由[剪切展开 (1)](shear.md#结论)有
$$
         F_t(G)-\lambda(t) I_t(G)\longrightarrow b_X(G)
                                               \qquad(t\downarrow0).
$$
另一方面，(3) 对两份磁荷为零的局部读数还可多乘 $r^{-\eta}$，直接把 $G$ 的远壳一步改用有号投影。故在 $t\to\infty$ 对 $G-p_X(G)D(\rho)$ 应用 (3)，有
$$
        |F_t(G)-\lambda(t)p_X(G)|\le C_G t^{-\eta}.
$$
配合 $I_t(G)\to p_X(G)$ 得 $F_t(G)-\lambda(t)I_t(G)\to0$。在两端相减前，
$$
        -\partial_{\log t}(F_t(G)-\lambda(t)I_t(G))
                      = R^\Theta_t(G)+\lambda(t)\dot I_t(G).
$$
积分即得 (2)。$R^\Theta_t(G)$ 是[局部检验 (2)](probe.md#局部变量)的固定常数倍，$\dot I_t(G)$ 也是该类扣除线性项后的探针，见[高度导数 (7)](probe.md#高度导数一并受控)。由[幂尾 (1)](length.md#一致幂误差)的证明或[两团稿 (4)](weight.md#一致加法可按全高度求和)的单源部分，二者各有 $C_G\min(t^c,t^{-c})$ 上盖，某个 $c>0$。幂尾只用局部化和磁投影，不依赖假定正表示的后续步骤。故 (2) 没有对条件收敛的项分别分部积分。

## 实源

写 $E_{f,X}$ 为单层倾斜概率均值，$E_f(D)=\sinh D(f)/M(f)^2$。则
$$
 \begin{aligned}
     B^\Theta_t(E_f)
       =2t\int\left\{
               \frac{\mathcal L_X(\Theta(z,t)e^{X_0(f)})}{M(f)}
                          -L(f)E_{f,X}\Theta(z,t)\right\}\,d^2z .
 \end{aligned}                                                       \tag{4}
$$
直接用独立性、应力翻号偶和远磁荷翻号奇展开。面外插入与倾斜的正距离允许在任意固定紧正高度先取薄壳代表。式 (4) 也可把 $\Theta$ 改成单枚 $T_{3j}$ 并相应改动面积权来计算 $F_t(E_f)$。

于是对两枚源令 $w=j_f-j_g$，$R=R^\Theta_t(E_f)-R^\Theta_t(E_g)$。有
$$
          A_a(f)-A_a(g)
            = a w(0)+\int_0^\infty
                               \left[R+\lambda(t)\dot w(t)\right]\frac{dt}{t}.
                                                                    \tag{5}
$$
若已有尺度律，分离迹为零，$\lambda$ 为常数，(2) 还原 $b=\lambda(p-d)$，故 $\lambda$ 是该维数，系数可由一枚 $p\ne d$ 的三次读数核对。对一般切线尚无足够的符号或可积比较。由[全高度加权判据](weight.md#判据)，若 C 失败，(5) 右边必须能严格为负，尽管 $w>0$ 且任意预置的慢衰减权对全部高度的两项绝对费用均能同时被 $w$ 的小倍上盖。要排除这样的情形，须利用 (4) 及 $j_f$ 的同一真实面源结构，或得到另一项全局约束。

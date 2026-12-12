# 零方向原函数不能出现在局部变化式中

本端 ising-c4-08。使用[增广网](ward/algebra.md)、[实时间应力](operator.md)、[紧局域向量的截锥域 (3)](ward/domain.md)和[有界光线的全通量矩阵](ward/causal.md#从局域通量到全光线)作为候选输入。下面的结论不直接采用色散式。本页先给一个真空变化的刚性命题，再用它排除一类取等号的径向传递。坐标和 $b,Q$ 均按[截锥](parabola.md)。$\Theta$ 表实时间应力的 Lorentz 迹。

## 局部变化判据

令
$$
              \mathcal D_3=
               2u^2\partial_u+2uy\partial_y+y^2\partial_v+6u .
$$
假设对所有紧支于 $W=\{u<0<v\}$ 的时空窗，在真空向量值分布的意义下有
$$
        iQ\,\partial_v\Theta(x)\Omega
             =\big(\mathcal D_3\partial_v\Theta(x)
                                     +\gamma T_{vv}(x)\big)\Omega .  \tag{1}
$$
$\gamma$ 为常数。则在 $D>0$ 即无迹应力谱不为零时，
$$
                            \boxed{\gamma=0.}                        \tag{2}
$$
只要求一个未来零方向上的 (1)，共同旋转协变自动给其余方向。右侧第一项的特点在于是局部场的总 $v$ 导数，系数不显含 $v$。证明也允许以任何此种导数的有限和替代第一项。

## 在对楔向量间读出变化

取紧含于 $W$ 的实测试 $f$，记 $X=(\partial_v\Theta)(f)$，$Y=(\mathcal D_3\partial_v\Theta+\gamma T_{vv})(f)$。取紧含于对楔的有界局域算子 $B,C$，经足够小的光滑紧支 Poincaré 群卷积，支撑仍在对楔。可令二者同在一个更小的菱形中。它们的真空向量在 $Q$ 定义域内，且有任意阶平移能量。则
$$
      i\langle Q B\Omega,X C\Omega\rangle
        - i\langle X^* B\Omega,Q C\Omega\rangle
                            =\langle B\Omega,Y C\Omega\rangle .     \tag{3}
$$
确实写 $U_s=e^{isQ}$。对 $s\ge0$，$U_s\mathcal M(W)U_s^{-1}\subset\mathcal M(W)$。$X$ 的闭包从属于 $\mathcal M(W)$，故
$$
    \langle U_s^{-1}B\Omega,X U_s^{-1}C\Omega\rangle
                         =\langle B\Omega,C U_s X\Omega\rangle .
$$
右边用 $X$ 的闭包，左侧 $U_s^{-1}C\Omega=(U_s^{-1}CU_s)\Omega$，括号中算子在交换子代数，故也可用闭包。左侧取差商时，第一槽的增量配 $XU_s^{-1}C\Omega=(U_s^{-1}CU_s)X\Omega\to CX\Omega$，第二槽的增量先把 $X^*$ 移到固定的第一槽。右侧按 (1) 取单侧导，再用 $Y$ 与 $C$ 的从属对易。这样不曾要求 $Q C\Omega$ 在 $X$ 的定义域。

(3) 成立后，对 $B,C$ 分别作沿 $v$ 的独立小平移，保持支撑条件。等式两侧分别关于两参数有下、上半平面的全纯延拓。第一槽是反线性，$v$ 平移能量 $b\ge0$，且 $Q$ 与 $b$ 强对易；有 $X,X^*,Y$ 的槽用[能量界 (1)](operator.md)，平移对所有时间能量图范数等距。故逐变量按实开段唯一性，(3) 对这两份算子的任意 $v$ 平移成立。再将同一平移从两端移到中间，(3) 对任意紧含于 $u<0$ 的测试成立。可先把整枚窗沿 $v$ 移入楔，使用 $Y$ 中的系数不显含 $v$。由 Schwartz 连续性可允许在横向 $y$ 及纵向 $v$ 迅降，$u$ 仍在固定负紧区间。

## 沿光线的导数消失

任取中心化的局部应力窗 $Z$，$Z_t$ 为沿 $v$ 的平移。对任意 $\xi\in\mathcal H$ 及 $\eta$ 有充足时间能量阶，
$$
                   \langle\xi,Z_t\eta\rangle\longrightarrow0
                              \qquad(t\to\pm\infty).                \tag{4}
$$
先取紧支窗。对 $t\to+\infty$，选一枚小菱形，其 $u$ 坐标严格大于该窗的最大 $u$，取其中光滑化的有界算子真空向量 $E\Omega$。充分大 $t$ 时，空间分隔给 $Z_t E\Omega=E Z_t\Omega$。$Z_t\Omega$ 有绝对连续的 $b$ 谱，由应力二点的质量壳分解即可，故弱趋零。小菱形中这些向量在任一时间能量图范数下稠密，证明是先在更小菱形作 Reeh–Schlieder 逼近，再以固定的小时间卷积将 Hilbert 收敛变为图收敛，最后令该卷积趋近单位。用平移后 $Z_t$ 的统一图界传给 $\eta$。负向用 $u$ 严格更小的另一枚小菱形。横向 Schwartz 窗由截断及平移等距性得同一结论。对第一槽有图范数时也可将局部窗取伴随。

取 $h_0(u)$ 为支在固定负区间的光滑概率窗，$g(y)$ 为实 Schwartz 窗，$\rho(v)$ 为光滑紧支概率窗。取 $\chi\in C_c^\infty(\mathbb R)$，$\chi(0)=1$。把 (3) 应用于以 $h_0 g\rho$ 为基窗沿纵向平移后再按 $\chi(t/R)dt$ 积分的测试。所有 $\partial_v$ 项都可将导数移到 $\chi$ 上，随后取 $t=Rs$，依 (4) 及一致上界趋零。因此若 $\gamma\ne0$，则
$$
   \lim_{R\to\infty}
      \int\chi(t/R)
             \langle B\Omega,T_{vv}(h_0 g\rho)_t C\Omega\rangle dt=0. \tag{5}
$$

## 与全通量矛盾

选择 $\widehat g$ 光滑紧支于横向动量非零处。取固定小角区间，其内 $B,C$ 仍紧含在相应对楔。上述 (5) 在光滑角平均下仍成立，因为[截锥域 (3)](ward/domain.md) 给 $QB\Omega,QC\Omega$ 的统一上界，旋转后各应力窗的图界也一致。

角平均下 (5) 左边是
$$
       \int h_0(u)
           \langle B\Omega,e^{iua}H_g e^{-iua} C\Omega\rangle\,du    \tag{6}
$$
的同一角平均。这里使用[全光线论证](ward/causal.md#从局域通量到全光线)，特列所需的小改动。两端是有界光滑化局域算子，因而在它们的独立平移变量上，应力的中间矩阵是温和分布，满足两端各自的谱条件。先将两端独立平移到存在共同阶跃间隙的相对两楔内，$u$ 及角度的选取区间可预先缩小。在该平移开集上直接用[有界通量 (1)](ward/flux.md)和局域性去掉一侧全平面真空项。多出的 $\rho$ 只在纵动量增加一个光滑乘子，零点值为一。角平均的纵向极限在 Schwartz 拓扑存在，按所引全光线论证的余面积换元，因横动量远离零，换元导数有统一下界。于是两侧对外端平移的正能量边值均已给定，开集上的相等延至一切外端平移。对原来同在对楔的两向量取零平移得到 (6)，此处两端已光滑化，矩阵连续。特别不需要在固定角度上对任意三点分布直接取零纵动量限制。

由此 (6) 的每一枚小角平均皆为零。固定 $g$ 时它对角连续，因旋转共轭及 $|H_g|\le\|g\|_\infty b$。取 $B=C$，$b$ 能量非零，这样的光滑化局域算子由小菱形的稠密性存在。选 $g(0)=1$ 且 $\widehat g$ 仍如上，换成 $g(\epsilon y)$。由[有界测度](ward/measure.md)的总质量，$H_{g(\epsilon\,\cdot)}$ 在 $b$ 定义域中强趋 $b$，故 (6) 趋 $\langle B\Omega,b B\Omega\rangle>0$，矛盾。只要存在非真空正 $b$ 向量就够，$D>0$ 保证这一点。

## 排除两条取等号的径向传递

令
$$
    c=t+\ell/2,\qquad \alpha=\frac{2A}{A+4D},\qquad r=\ell-\alpha c.
$$
二者正交。设 $A>0$。下述两项不能同时成立，
$$
      h J_c=J_c h_0^{\rm N},\qquad h J_r=J_r h_2,                  \tag{7}
$$
$h_0^{\rm N}$ 是质量轴 Neumann 算子、$h_2=-\partial_M^2+2/M^2$，按[截锥 (6)](parabola.md)取相应谱演算。此处 $h$ 取增广网的截锥内部算子。若只讨论 $\kappa$，由[二阶矩识别](ward/equality.md)可获得同样推论。

确实，标量量纲三的点波 $M^2e^{ip\cdot x}$ 按[截锥 (6)](parabola.md)的演算，$i b(Y^2+h_2)$ 作用是 $\mathcal D_3$。用 $\Theta\Omega=-M^2\ell$，$h_0^{\rm N}-h_2$ 在该类波的质量坐标上恰是乘 $-2/M^2$。故
$$
            iQ\Theta(x)\Omega
                   =\mathcal D_3\Theta(x)\Omega+2i\alpha b c\, e^{ip\cdot x}.
$$
末项按适配标签的质量波理解，等式先在管点验证，再取实光滑窗；亦可只对已涂抹波逐坐标计算。取 $\partial_v$ 后，$T_{vv}=b^2c$ 给 (1) 且 $\gamma=-2\alpha$。与 (2) 矛盾。

**已排除的范围。** 若不变平均的迹密度非零，则余弦通道 $c$ 和其正交的三半阶通道 $r$ 不能同时是截锥精确交织。本文并未证明两份投影比较一定取等。只用内部谱上界及横轴二阶卷积时必须注意，(2) 另用了全光线的物理归一。

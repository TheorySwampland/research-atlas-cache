# 只取单侧界的实时比较

## 目的

在[半球响应](response.md)中直接对熵做二次微分，会遇到“先取连续极限还是先求导”的问题。这里改用同一条流在**另一球半径**上的热态作变分试态。由有限维 Gibbs 原理得到严格的下界。若干实时脉冲使二阶误差趋于零。计算下界只需局域源功的一阶响应，不要求熵导数传到连续极限，也不要求相对熵具有消失的谱尾。场论部分的接口在文末列明。

## 差分

沿用 $D=\partial_{\log\ell}$、$W(\ell)=-\log|Z_\gamma(\ell)/Z_{\mathrm{UV}}(\ell)|$。$\eta=\operatorname{sech}t$，$a=\tanh t$，$r=\eta\ell$，$j(t)=\eta e^{-2t}$。真正需要的熵上界为

$$
\Phi_\ell(t)=\mathcal D_\ell(r)-\eta\mathcal D_\ell(\ell)\leq0,\qquad t>0.
\tag{1}
$$

$\mathcal D_\ell(\ell)$ 是从 $r<\ell$ 取得的左极限。若 $\mathcal D_\ell$ 凸且 $\mathcal D_\ell(0)=0$，这就是弦不等式。对任意随调节发散的周长项也做同一差分。

将颈部帽映至半球，物理源在半径 $r$ 的基准下仅须作 Weyl 变换

$$
\varsigma_t=-\log(1+a u\cos\tau).
$$

这利用 $\ell/(\cosh t+u\cos\tau\sinh t)=r/(1+a u\cos\tau)$。在角轴 $u=0$，源对每个 $t$ 都为零，而不只是导数为零。这个选择消除了两种几何在切口圆上的局域尺度差。

令 $K_r$ 为静态、未归一化的角生成元，含 $2\pi$ 周期，$\rho_r=e^{-K_r}/Z_r$。对 $t$ 帽态 $\rho_t$，以同一迹上的任意酉算符 $U_t$ 造试态 $\sigma_t=U_t\rho_r U_t^\dagger$。精确等式为

$$
-S(\rho_t)= -\langle U_t K_rU_t^\dagger\rangle_{\rho_t}
             -\log Z_r+D_{\mathrm{rel}}(\rho_t\Vert\sigma_t).
$$

令 $E_t$ 表示实际帽态的协变瞬时开角能量，记 $\mathscr W_t(U)=E_t-\langle U_tK_rU_t^\dagger\rangle_{\rho_t}$。如果几何开角与 null 能量的差分如[体计算](geometry.md)及[墙面核算](cap-wall.md)给出，且半球采用同一真实热核，则

$$
\begin{aligned}
\Phi_\ell(t)&\ge L_\ell(t;U),\\
L_\ell(t;U)&=W(r)-\eta W(\ell)
  -\frac{j(t)-\eta}{3}DW(\ell)+\mathscr W_t(U).
\end{aligned}
\tag{2}
$$

在精确有限核模型中差值即 $D_{\mathrm{rel}}(\rho_t\Vert\sigma_t)$。若使用同一有限调节序列，也可以只证明 $\limsup\Phi_{\ell,k}\leq0$ 以及右侧下界在固定 $t>0$ 的极限下确界。未假定无限维迹或绝对熵存在。

### 差分后的墙系数

把墙文的 $C=\cosh x_c$、$S=\sinh x_c$ 保持固定，$u$ 在下式仍为角坐标。令 $\delta_t q=q(t)-\eta q(0^+)$。文中的位移系数有精确表达式

$$
\begin{aligned}
3f_t&=\cosh t\,S/C-2\sinh t+(\cosh t-\eta)C/S,\\
3h_t&=-\frac{\eta C^2-2C+\cosh t}{CS^3},\\
3\delta_t f&=(\cosh t-\eta)(S/C+C/S)-2\sinh t,\\
3\delta_t h&=\frac{2C(1-\eta)-(\cosh t-\eta)}{CS^3}.
\end{aligned}
$$

所以 $\delta_t f=(j-\eta)/3+O_t(C^{-4})$，$\delta_t h=O_t(C^{-3})$，$\delta_t(-\partial_x f_t)=O_t(C^{-4})$，余项的固定阶法向导数保持这些界。几何计算对整个差分成立，无须把两次能量的单项先取有限部。若 UV 位移密度的两态差为 $o(1)$、流位移密度为 $o(C)$、混合矩的相应差为 $o(C)$，则只剩主项。交圈的光滑角密度若含奇部，尚要控制一次倾角系数，因 $\sinh t/S=O_t(C^{-1})$ 而圈长为 $O(C)$。

## 最优的一阶试态

以 $s$ 表示实 boost 时间。对一次插入 $V$ 和 $K=K_\ell$ 写
$V(s)=e^{isK/(2\pi)}V e^{-isK/(2\pi)}$。实函数 $f$ 的 Fourier 变换取 $\widehat f(\omega)=\int e^{i\omega s}f(s)\,ds$。考虑满足

$$
U_0=1,\qquad \dot U_0=\frac{i}{2\pi}\int f(s)V(s)\,ds
$$

的酉族。$\dot r(0)=0$，所以试态的一阶变化完全来自酉旋转。用[半球响应](response.md)中的对数平均 $L(p_m,p_n)$ 和谱权 $dw$，逐矩阵元有

$$
\begin{aligned}
\dot\sigma_{mn}&=i\omega_{mn}\widehat f(\omega_{mn})L(p_m,p_n)\overline V_{mn},\\
\dot\rho_{mn}&=A(\omega_{mn})L(p_m,p_n)\overline V_{mn},\qquad
A(\omega)=\frac{\omega^2}{1+\omega^2}.
\end{aligned}
$$

相对熵在两个状态相等处的一阶导为零，二阶导只取决于切向量之差。因此

$$
\mathcal E(f):=\left.\partial_t^2D_{\mathrm{rel}}(\rho_t\Vert\sigma_t)\right|_0
=\int |A(\omega)-i\omega\widehat f(\omega)|^2\,dw(\omega).
\tag{3}
$$

这个非负项是试态下界的损失。在退化能量块上两边的一阶变化均为零。

令 $f_*(s)=-\operatorname{sgn}(s)e^{-|s|}/2$。由 $\widehat f_*=-i\omega/(1+\omega^2)$ 得 $\mathcal E(f_*)=0$。直接实现该跳跃源并非必要。选 $f_-$ 在 $s\leq 0$ 上紧支光滑，零附近等于 $\cosh s$，在 $s>0$ 延拓为零。由

$$
g_*=f_*-f_-=-e^{-s}/2\quad\text{在零的双侧邻域}
$$

可知 $g_*$ 整体光滑且两端指数衰减。取 $g_b\in C_c^\infty(\mathbb R)$ 在 Schwartz 空间趋于 $g_*$。则

$$
\mathcal E(f_-+g_b)
\leq \sup_\omega \omega^2(1+\omega^2)^2
     |\widehat{g_b-g_*}(\omega)|^2
   \int\frac{dw}{(1+\omega^2)^2}\ \longrightarrow 0 .
\tag{4}
$$

最后积分在[谱核定理](spectral.md)的假设下有限，即使裸 $\int A\,dw$ 发散。$f_-$ 用一次从过去至切面的源演化实现，$g_b$ 用预先作用的酉算符实现。试态允许使用全部 boost 时间的紧支平滑算符。后者不主张是物理态从负时间演化至切面的驱动。

## 用局域源功重算下界

有限系统中，从静态 $K_r$ 出发，在 $s\leq0$ 用依赖 $s$ 的生成元 $K_t(s)$ 演化至 $s=0$。在零附近取真实 Lorentz 源 $\varsigma_t(s)=-\log(1+a u\cosh s)$，在整个负半轴上的具体试验源取 $-\log(1+a u f_-(s))$。若 $t$ 足够小，它为实，且在过去足够远处为零。在无导数源的表象，$E_t=\langle K_t(0)\rangle$，链式法则给

$$
\mathscr W_t(f_-)=
 \int_{-\infty}^0 ds\,\big\langle\partial_s K_t(s)\big\rangle_{\mathrm{back},s}.
\tag{5}
$$

$\mathrm{back},s$ 指用这个试验演化把切面态反向移到 $s$。公式由求导 $U(0,s)K_t(s)U(0,s)^\dagger$ 直接得到。源含时间导数时要用协变能量和完整的功，见[带角向导数的引理](sphere.md#带角向导数的开核引理)。

设球面上连通响应 $G$ 的约定为 $\delta^2\log Z$，含局部二阶作用变分的负号。因而

$$
A_0=-D^2 W,\qquad A_1=-3DW,\qquad C_1=-3DW/2 .
\tag{6}
$$

前两式来自常数缩放及球面 Möbius 方向。为检验 (5) 所需的因子，取 $I=\int_{-\infty}^0 f_-'(s)\cosh s\,ds$。真实源下的尺度密度在固定体积元中的一阶变化为 $-3tu\cosh s\,DW/(2\pi^2)$，因为它是均匀球的一点密度拉回。故真实源部分给 $\mathscr W'_0=-2DW/3$，二阶给 $(1/2+3I)DW$。这里用 $\overline u=2/3$、$\overline{u^2}=1/2$。实际反向演化和真实源之差只需一次响应。

对一个热谱分量写 $f=f_-$，$\omega\geq0$。反向响应核为 $\omega\sin(\omega v)$，$v\geq0$，系数和正负号可由 $-i\langle[V(v),V(0)]\rangle/(2\pi)$ 与两次源的相对符号核对。其对功的二阶贡献为

$$
\begin{aligned}
J_\omega
 &=2\int_{-\infty}^0 f'(s)
     \int_s^0 \omega\sin(\omega(v-s))(\cosh v-f(v))\,dv\,ds\\
 &=A(\omega)(2I-1)
 -\frac{\omega^2}{(1+\omega^2)^2}
 -|A(\omega)-i\omega\widehat f(\omega)|^2 .
\end{aligned}
\tag{7}
$$

确实，内积分中 $\cosh v$ 部分给 $A(\cosh s-\cos\omega s)$，$f(v)$ 部分给 $f(s)-\cos\omega s+\int_s^0 f'(v)\cos(\omega(v-s))\,dv$。置 $B=\int_{-\infty}^0 f'e^{i\omega s}ds=1-i\omega\widehat f$，则 $J_\omega=2AI-1+2(1-A)\operatorname{Re}B-|B|^2$。这就是 (7)。

对角谱的接触多项式 $P(s)$，$s$ 在此仅为频率平方变量，Lorentz 延拓给 $P(\partial_v^2)$。因 $f$ 近零为 $\cosh$，有 $2\int f'f^{(2k)}ds=1-k$，逐次分部积分即可验证。于是局域贡献是 $(2I-1)P(1)+P'(1)$，与 (7) 的谱延拓完全一致。若高频需两次减除，先截谱，再用常数和一次多项式锚定同一 $C_0,C_1$，最后用 (4) 及谱核定理传递。由 (6) 合并得

$$
\mathscr W''_0(f_-)=2DW-Q_{\mathrm{joint}}-\mathcal E(f_-).
\tag{8}
$$

添加预备脉冲 $g_b$ 时，右边的 $\mathcal E(f_-)$ 替换成 $\mathcal E(f_-+g_b)$。有限系统中这由 (3) 对两种试态作差精确给出。交叉项与纯 $g_b$ 项都因 $\widehat g_b$ 的快速衰减而收敛。检验二阶源功时不需要把 $Q_{\mathrm{joint}}$ 和裸 $Q$ 当成相同量。

## 单侧结论及边界

(2) 的右边在零处取零且一阶为零。用 (8) 展开得到

$$
L_\ell''(0;f_-+g_b)
=(1-D)(1-D/3)W+\mathcal R-\mathcal E(f_-+g_b).
\tag{9}
$$

因此只要能够对每个固定 $b$ 和足够小的正 $t$ 传递 (1) 与 (2)，且极限下界按 (5)–(8) 具有上述二阶展开，(9) 即非正。由 (4) 先让 $b\to\infty$，再用 $\mathcal R\geq0$，可得所需的球面单侧界。这个顺序仅在下界求导，既不用 $\Phi_\ell''$ 存在，也不交换熵的导数与正则极限。

仍需的物理输入有三个。

* 同一调节的 null 组合须满足 (1) 的极限上界，或有独立的形状不等式证明。若半球处直接把过去锥代为 Killing 视界，可能丢掉[非一致极限](geometry.md)。
* 几何上的 $\delta_t(N-E)$ 要与 (2) 中的开角和 null 荷采用同一面连接、切口和扇区。尤其要核定法向功。
* (5) 右边是局域功，$\varsigma_t$ 与试验源的所有时间导数在切面相符，且相对半径 $r$ 的源在轴上一阶消失。尽管如此，$u f(s)$ 若只在楔内定义仍未必在双曲固定集外延为光滑时空源。式 (7)–(8) 严格控制二阶**系数**的候选极限。仅凭一组离点二点函数尚不能证明任意连续 QFT 的非线性功在取极限后必有这个二阶展开。该点不能用形式微扰记号抹去。

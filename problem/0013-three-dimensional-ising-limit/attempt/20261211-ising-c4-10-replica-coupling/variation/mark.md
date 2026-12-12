# 差场的一枚标记与两个三次系数

**前提**　取三维最近邻临界自由态在固定正探针方差下的任意一枚磁化场切线。采用 t13s 的[远端泛函 (2)–(3)](../../20261211-tangent-uniqueness/transport/charge.md)、[相对平滑 (1)–(4)](../../20261211-tangent-uniqueness/transport/tree.md)、[三近一远四点 (3)](../../20261211-tangent-uniqueness/quadratic/overlap.md)及其中的全尺度输入，保留其候选核验状态。本页和[伸缩导数](dilation.md)不假设尺度律。

令 $X,Y$ 为这枚切线的两个独立样本，$S=(X+Y)/\sqrt2$、$D=(X-Y)/\sqrt2$。以下窗为实光滑紧支函数。任取 $f\ge0$ 非零。写 $G$ 为任意差场柱多项式，位置导数的约定为
$$
 \nabla_z G(D)=\sum_i (\partial_i\Phi)(D(g_1),\ldots,D(g_n))g_i(z),
       \quad G(D)=\Phi(D(g_1),\ldots,D(g_n)).
$$

## 正的标记内积

对 $A(z,D)=\sum_i g_i(z)G_i(D)$ 置
$$
         \nu_f(A)=\sum_i E[S(f)S(g_i)G_i(D)] .                       \tag{1}
$$
则 $\nu_f(A^2)\ge0$。事实上在原格两份副本上先给出差表。其余一致站上的共同符号是双倍键的零场铁磁，任一非负权的和与单站的条件二次配对均非负，见[有限表 (1)](linear.md)。只给有限格点时可以先在更大自由盒上给整张差表再积分。先自由耗尽，再沿格距列取联合矩，传到 (1) 即得。等价地，$\nu_f$ 是 $E[S(f)S(dz)\mid D]$ 乘差场律的正局部有限测度。若使用这层表述，可先在可数稠密测试上作条件化，以非负性及每个紧集的光滑上盖延拓到 Radon 测度。正性对非负有界连续柱函数的格极限同样成立，故可同时取版本。下文只需商去零范数后的内积完备化 $\mathscr H_f$，$\langle A,B\rangle_f=\nu_f(AB)$。在同一固定紧集上允许位置指示的有界包络。

## 局部三次读数

固定偶的非负光滑概率窗 $\rho$，支撑在单位球中。记 $\rho_{h,z}=h^{-3}\rho((\cdot-z)/h)$，写 $X_h(z)=X(\rho_{h,z})$，其它场同理。置
$$
 V_h=E X_h(0)^2,\qquad b_h=\mathcal L_X(X_h(0)^3),\qquad
                R_h=3 V_h-b_h .
$$
$\mathcal L_X$ 的单位为 $\mathcal L_X(X(g))=\int g$。则
$$
             c V_h\le R_h\le C V_h,\qquad
             c h^{-2a}\le V_h\le C h^{-2b},\quad
                       \tfrac12<a\le b<\tfrac34                    \tag{2}
$$
于 $0<h\le1$ 成立。上盖用远端泛函相对于 $\sqrt{V_h}$ 的一阶界与 Wick。首个下盖来自 $R_h$ 等于三近一远的负四阶累积量除去远腿二点后的极限。对固定近窗先把远窗保持在与之分离的位置，再把距离送至无穷，正是所引四点比较与[严格响应差的推导](../../20261211-tangent-uniqueness/transport/rigidity.md)。

对任意窗 $g$ 置
$$
 T_h(g)=\int g(z)\frac{D_h(z)^3}{V_h}\,dz,
 \qquad c_h=\frac{b_h+3V_h}{2V_h},\quad
         d_h=\frac{3(b_h-V_h)}{2V_h} .
$$
有下列两个不同的收敛，$c_h,d_h$ 不必各自有极限，
$$
 \boxed{\begin{aligned}
 &\|T_h(g)-c_h D(g)\|_2\le C_g h^\eta,\\
 &\nu_f\!\left(B\, [\nabla T_h(g)-d_h g]\right)\longrightarrow0
                           \qquad(B\in\mathscr H_f),\\
 &\hspace{26mm}d_h-c_h=-R_h/V_h\le-c .
 \end{aligned}}                                                    \tag{3}
$$
$\eta>0$ 只用相对平滑的正幂余量。第二行在括号内再乘任一固定差场多项式 $H(D)$ 仍成立。

### 读数本身

展开 $D_h^3=(X_h^3-3 X_h^2Y_h+3X_hY_h^2-Y_h^3)/(2\sqrt2)$。除以 $V_h$ 后，两层远端系数分别为 $c_h/\sqrt2,-c_h/\sqrt2$，由层间独立立即得到。单个局部读数二范数至多 $C\sqrt{V_h}$，故[相对平滑](../../20261211-tangent-uniqueness/transport/tree.md)对位置平均给 (3) 第一行。有号 $g$ 可以拆为两个非负光滑窗之差。对立方差积分作 Minkowski 给每个固定阶范数至多 $C_{g,p} h^{-b}$，尤其第一行经插值也在 $L^{2+\epsilon}$ 中以某个正幂成立。$T_h$ 及其位置导数可用 Riemann 和逼近，在固定 $h$ 下按任一固定矩成立。

### 标记梯度

先取 $B(z,D)=k(z)H(D)$。对 (3) 第二行未减项，
$$
 \nu_f(B\nabla T_h(g))=
   E\left[S(f)H(D)\int g(y)\frac{3 D_h(y)^2}{V_h}
                                 S(k\rho_{h,y})\,dy\right] .         \tag{4}
$$
把最后一项中的 $S(k\rho_{h,y})$ 换成 $k(y)S_h(y)$，误差至多 $C h\sqrt{V_h}=o(1)$，用 $|k(z)-k(y)|\le C h$、Wick 和 Hölder。现在
$$
                S_hD_h^2=\frac{X_h^3-X_h^2Y_h-X_hY_h^2+Y_h^3}
                                      {2\sqrt2}.
$$
因此 $3S_hD_h^2/V_h$ 的两层系数都为 $d_h/\sqrt2$。相对平滑给 (4) 与 $d_h\nu_f(Bg)$ 之差趋零。固定的额外乘数 $H_0(D)$ 可合入 $H$。

为延到所有 $B$，须核实导数的二次界。在每个固定紧集上，对固定多项式 $H$ 有
$$
   \nu_f\big(H^2 |\nabla T_h(g)|^2\big)\le C_{f,g,H}.              \tag{5}
$$
用 $|g|$ 及 $\rho_{h,y}$ 的非负性与概率质量作 Jensen，左侧被常数乘
$$
   \int |g(y)|\, E\left[S(f)S_h(y) H^2 D_h(y)^4\right]/V_h^2\,dy
$$
上盖。一般地，对固定 $m\ge0$，将 $D_h^{2m}/V_h^m$ 与 $S_h$ 相乘的这个期望一致有界。证明是在两独立层分别展开成原磁点，测试取绝对值，再用 Wick 配对。局部的 $2m+1$ 个因子中必有一个配到外面的固定光滑窗，对应的二点行和为 $O(1)$。其余至多 $m$ 对局部因子，每对至多 $C V_h$。这一步允许外窗与局部窗重叠。故 (5) 成立，给出 (3) 的弱收敛。注意若先对 $S_h$ 取绝对值再用普通 Hölder，会损失一枚 $\sqrt{V_h}$。

## 乘积求导中另一项

后文还需在 $\mathscr H_f$ 中有
$$
    [T_h(g)-c_hD(g)]\nabla H(D)\ \rightharpoonup\ 0               \tag{6}
$$
对每个固定多项式 $H$。配对另一枚柱多项式时，这是 (3) 第一行与 Cauchy。下面补足一致二次界，无需假设三次读数有逐阶一致高矩。

取固定光滑包络 $k\ge0$ 覆盖 $\nabla H$ 的全部支撑。对 $U=T_h(g)-c_h D(g)$，$\nabla H=\sum_l g_l H_l$，有
$$
 \nu_f(U^2 |\nabla H|^2)
         \le C\sum_l E[S(f)S(k) U^2 H_l^2] .
$$
用上面 $L^{2+\epsilon}$ 的误差界，再对 $S(f)S(k) H_l^2$ 用固定高阶 Hölder，右侧甚至趋于零。因此 (6) 是强收敛。

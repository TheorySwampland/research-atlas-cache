# 二次测试在全部布朗规范下仍会遗漏的时间增量

端名 `atlas-98`，Lacia，2026-12-11。新纸面推导，待独立复核。本文计算旋转不变二次白噪声函数的全部规范变换所张成的闭空间。对两个分离窗口组成的二次函数，整个短时首项都落在这个闭空间之外。其投影遗漏量有精确的幂次和系数。另由一次型从三重积分提取一个接触项。两条思路相互独立，独立复核子代理也给出了静态高斯核及一次型的受限有界性。

## 记号与结论

令 $\mathscr K_2$ 为双侧白噪声 $L^2$ 中，旋转不变的二次齐次 Wiener 混沌及其所有 $B_u$ 像共同生成的闭子空间，$\Pi_2$ 为其正交投影。这里的下标指起始阶数，$\mathscr K_2$ 本身含有任意高阶的混沌。记
\[
 F_h=\frac1{\sqrt3}\int_{r<s}h(r,s)\,dW(r)\cdot dW(s),
 \qquad h\in L^2(\{r<s\}).
\]
$F_h$ 的范数是 $\|h\|_2$。旋转不变的二阶混沌均可写成这种形式，因为两个颜色的唯一不变张量是单位矩阵的倍数。

取实光滑紧支 $f,g$，$\max\operatorname{supp} f<\min\operatorname{supp} g$。置 $h=f\otimes g$，$F_h=W(f)\cdot W(g)/\sqrt3$。则
\[
 \boxed{\begin{aligned}
 \|\Pi_2(\mathcal T_t-I)F_h\|_2
      &=O_{f,g}(|t|^{2/3+\epsilon}),\\
 \lim_{t\to0}\frac{\|(I-\Pi_2)\mathcal T_t F_h\|_2^2}{|t|^{4/3}}
      &=D_*\left(\|f'\|_2^2\|g\|_2^2+
                       \|f\|_2^2\|g'\|_2^2\right)
 \end{aligned}}
 \tag{1}
\]
对某个绝对 $\epsilon>0$ 成立。特别地若 $f,g$ 均非零，则 $\mathscr K_2$ 不约化 $\mathcal T$。仅用该空间上的一次型求一个无内部耦合的时间平移，会遗漏正的首阶能量。

## 有序积分

写 $J_a v=e_a\times v$。对 $n\ge2$ 和端点核 $b\in L^2(\{r<s\})$，定义
\[
 I_n(b)=
 \frac1{\sqrt{3\cdot2^{n-2}}}
 \int_{r_1<\cdots<r_n}
 b(r_1,r_n)
 \frac{\sqrt{(n-2)!}}{(r_n-r_1)^{(n-2)/2}}\,
 dW(r_1)\cdot
 \left[J(dW(r_2))\cdots J(dW(r_{n-1}))dW(r_n)\right],
 \quad J(v)=\sum_a v^a J_a.
\]
括号按确定的张量系数作有序 Itô 积分。由 $\sum J_a^{\mathsf T}J_a=2I$，颜色系数的平方和为 $3\cdot 2^{n-2}$，中间点单纯形体积是 $(s-r)^{n-2}/(n-2)!$。故每个 $I_n$ 都等距，各阶正交。记 $d=s-r$，有
\[
 \boxed{\begin{aligned}
 B_u F_h&=\sum_{m\ge0}I_{m+2}\left(
     h(r,s)e^{-u^2d}\frac{(u\sqrt{2d})^m}{\sqrt{m!}}\right),\\
 \mathscr K_2&=\bigoplus_{n\ge2}\operatorname{Ran} I_n .
 \end{aligned}}
 \tag{2}
\]

先对上述分离矩形证明第一行。共同平移至正半线。写
$Y_s=O_s(u)^{\mathsf T}W_u(f\mathbf1_{[0,s]})$，记号见 [两种噪声](colored.md) 式 (1)。Itô 公式给出
\[
 dY_s=f(s)dW(s)-u\sum_a J_a Y_s\,dW^a(s)-u^2Y_s\,ds.
\]
交叉修正由 $\sum_a J_a e_a=0$ 消失。$B_u F_h$ 正是 $3^{-1/2}\int g(s)Y_s\cdot dW(s)$。由上式作有序迭代，$\exp(-u^2(s-r))$ 来自漂移，负号因把 $J_a$ 转置到末向量一侧消去，给出 (2)。各项范数平方和是 $\|h\|_2^2$，可先在有界支撑用 Itô 等距证明迭代余项趋零。分离矩形的线性组合在整个有序核空间稠密，故等式一般成立。

反过来，对每个 $d>0$，系数列
$e^{-u^2d}((u\sqrt{2d})^m/\sqrt{m!})_{m\ge0}$，$u$ 仅取有理数，就在 $\ell^2$ 中全。与某向量内积为零时，去掉指数后的整个幂级数恒为零。先对每个有理 $u$ 允许任意 $h$，再在共同满测集上使用该结论，即得 (2) 第二行。

所以一次静态配对为
\[
 \langle B_u F_h,B_v F_g\rangle
   =\int_{r<s}\overline{h(r,s)}\,g(r,s)e^{-(u-v)^2(s-r)}dr\,ds .
 \tag{3}
\]
以 $r$ 和 $d=s-r$ 作坐标，空间平移移动 $r$。写 $B_u=e^{iuK}$，对中心位置作使平移乘 $e^{ixp}$ 的 Fourier 变换，在 $p$ 纤维上 $F_h$ 的 $K$ 谱就是以 $|\widehat h(p,d)|^2dd$ 混合的方差 $2d$ 的中心高斯。这里 Fourier 变换只作用于 $r$，动量测度用 $dp/(2\pi)$。

## 高斯抑制

设 $h,g$ 的端点距离至多 $D$。则固定 $t$，几乎每个空间动量 $p$ 满足
\[
 \boxed{\displaystyle
 |\langle F_h,\mathcal T_t F_g\rangle_p|
 \le e^{-p^2t^2/(4D)}\|F_h\|_p\|F_g\|_p .}
 \tag{4}
\]
这里取完整旋转不变量空间的平移谱分解，无需 $\mathscr K_2$ 在时间下不变。双侧白噪声的每个非零混沌在有序积分中共同移动所有位置，故除常数外动量谱绝对连续。按 [Galilei 关系](boost.md) 式 (7)，在该纤维 $\mathcal T_t^{-1}K\mathcal T_t=K+2pt$。对第一槽加权 $e^{uK/2}$，第二槽加权 $e^{-uK/2}$，用 (3) 的高斯指数矩及 Cauchy–Schwarz 得到
$e^{-upt+Du^2}\|F_h\|_p\|F_g\|_p$。先对有理 $u$ 一致取满测集再优化，给出 (4)。这是标量的四点检验，不能直接代入原自旋的两点函数。

## 首项的空间支撑

写 $L=|t|^{-2/3}$，
$A_f=L(\mathcal T_t-I)W(f)$，$A_g$ 同理。由 [定量局域性](local.md) 式 (9)–(10)，它们有某个 $2+\epsilon_0$ 阶一致矩。此外任意固定有限阶范数为 $O(L)$。于是
\[
 \sqrt3 L(\mathcal T_t-I)F_h
      =A_f\cdot W(g)+W(f)\cdot A_g+E_t,\qquad
 \|E_t\|_2\le C L^{-c}
 \tag{5}
\]
对某个 $c>0$ 成立。确实 $E_t=L^{-1}A_f\cdot A_g$，把 $A_f,A_g$ 的范数插值到四阶时，取另一端阶数充分大，使 $2+\epsilon_0$ 阶界的权重严格大于 $1/2$。

在 $A_f$ 中使用 [定量局域性](local.md) 式 (10) 的共同缩放，在大窗口表示以 $R=L^\alpha$ 的 $Z_{R,\operatorname{sgn}t}$ 代替 $Q_{\operatorname{sgn}t}$，再缩放回来，记为 $A_f^{\rm loc}$。取该文证明 (9) 的同一个充分小的 $\alpha>0$。有
\[
 \|A_f-A_f^{\rm loc}\|_2\le C_f L^{-\alpha\gamma},
 \qquad
 \sup_L\|A_f^{\rm loc}\|_q<\infty\qquad(1\le q<\infty).
 \tag{6}
\]
故在 (5) 中替换 $A_f,A_g$ 仍只产生 $O(L^{-c'})$ 的 $L^2$ 误差，先对误差在二阶与 $2+\epsilon_0$ 阶之间插值，再与高斯因子用 Hölder。

$A_f^{\rm loc}$ 是零均值变量，在 $\operatorname{supp} f$ 的 $R/L$ 邻域内取噪声。每阶 Wiener 混沌的所有变量之间最大距离至多 $2R/L$。后一点因为它是单个半径为 $R/L$ 的窗口上的变量的空间积分，正交投影到各阶与向量积分交换。局部变量的混沌核只用该窗口，可先对有限个区间增量的多项式验证再取 $L^2$ 闭包。还有
\[
 \|\operatorname{proj}_{1}A_f^{\rm loc}\|_2
       \le C_f(L^{-\alpha\gamma}+ L^{-1}).
 \tag{7}
\]
这里 $\operatorname{proj}_{1}$ 是原始白噪声一次混沌投影。对 $A_f$，由 [物理涨落流](flow.md) 式 (3)，该投影的乘子是 $L(\mathcal F(p/L)-1)$，绝对值至多 $C p^2/L$，以 Plancherel 估计后再用 (6) 即得 (7)。

取 $\delta_0>0$ 使 $f,g$ 的支撑相距至少 $2\delta_0$。当 $L$ 大时，$A_f^{\rm loc}$ 与 $W(g)$ 只用两个严格分离的窗口，后者在右。二者相乘时无收缩项，乘积的二次投影由 (7) 控制。对 $n\ge3$，$A_f^{\rm loc}\cdot W(g)$ 的第 $n$ 阶有序核满足
\[
 r_n-r_1\ge\delta_0,\qquad r_{n-1}-r_1\le2R/L .
\]
固定首尾变量时，允许的中间点单纯形体积至多为整个的
$(2R/(L\delta_0))^{n-2}$ 倍。而 (2) 右侧第 $n$ 个空间的核对所有中间位置为常数。对中间位置和颜色用 Cauchy–Schwarz，就得到投影后平方范数至多是投影前的该比例。$W(f)\cdot A_g^{\rm loc}$ 的情形把聚集的一组移到右端即可。求和用各阶正交，结合 (5)–(7)，即得 (1) 第一行。

最后由 [短时切向极限](tangent.md) 式 (6) 和 [定量局域性](local.md) 末段，多项式 $F_h$ 的全增量平方范数除以 $|t|^{4/3}$ 趋于 (1) 第二行右端。分离支撑使两个梯度项的空间内积为零。由第一行及 $F_h\in\mathscr K_2$ 得到第二行。

## 三阶接触项

还有一个不依赖 [定量局域性](local.md) 的非约化证明。写 $q$ 为 [两种噪声](colored.md) 式 (15) 中的时间一次型。若 $h$ 为分离光滑矩形的有限线性组合，令
\[
 Z_h=\left.\frac{d}{du}B_uF_h\right|_{u=0}
    = I_3(\sqrt{2d}\, h).
\]
则 $Z_h$ 属于 $|H_{\rm ph}|^{1/2}$ 的定义域，且对同类 $b$ 有
\[
 q(Z_h,F_b)=-\langle F_h,P_{\rm sp} F_b\rangle .
 \tag{8}
\]
为说明在一次型内求导的合法性，$B_uF_h$ 由 (2) 关于实 $u$ 在 $L^2$ 有任意阶连续导数。它们在这里指原曲线的 $L^2$ 正则性，尚未对导数取时间型。由 [两种噪声](colored.md) 式 (7) 的极限或直接由 Galilei 关系，在紧 $u$ 区间，$B_uF_h$ 本身在 $\operatorname{Dom}|H_{\rm ph}|^s$ 的图范数一致有界，任取 $1/2<s<2/3$。将一阶差商换成固定有限多个步长 $j a$ 的高阶差商，以实权使直到 $m$ 次的 Taylor 多项式求导准确。普通范数下误差为 $O(|a|^m)$，较高图范数至多 $C/|a|$。比较相邻二进步长的结果，在 $1/2$ 阶图范数插值，误差为
$O(|a|^{m(1-1/(2s))-1/(2s)})$。取 $m$ 足够大即可求和，得到图范数收敛。故可用该差商作用于 (15)，得到 (8)。

令
\[
 G_g=\tfrac1{\sqrt6}\int_{r<l<s}g(r,l,s)\,
          dW(r)\cdot\big(dW(l)\times dW(s)\big).
\]
取 $g$ 为分离有序的三个光滑紧支测试之积。$G_g$ 是原白噪声的旋转不变光滑柱函数，故 $q(G_g,F_b)=0$。由 (2) 直接投影，
\[
 \Pi_2 G_g=Z_h,\qquad
 h(r,s)=\frac1{\sqrt2(s-r)}\int_r^s g(r,l,s)\,dl .
 \tag{9}
\]
$h$ 光滑且端点分离，(8) 仍适用。具体可在有间隔的两块上用光滑紧支张量积作快速收敛的 $C^m$ 逼近，例如取略大矩形的 Fourier 级数再乘两端光滑截断。对单个张量积的 (7) 型估计至多依赖各因子的 $H^1$ 范数乘积和静态高斯矩，故按 Fourier 系数快速衰减可求和。式 (2) 的任意固定阶导数同样受控，因为端点距离有界。因此上段证明适用。

选择非零 $h$，再取 $b$ 使 $\langle F_h,P_{\rm sp}F_b\rangle\ne0$，这可行因为非零紧支 $h$ 沿共同平移不恒定。于是
\[
 q((I-\Pi_2)G_g,F_b)=\langle F_h,P_{\rm sp} F_b\rangle\ne0 .
\]
若 $\mathscr K_2$ 约化时间群，上式应由谱正交为零，矛盾。这里三重积分的中间点投影把分离窗口中的光滑核换成在 $l=r$ 和 $l=s$ 处有同一非零迹的有序核。它解释了为什么只在二次规范测试内计算的一阶型会遗漏时间作用。尚未由该接触项控制全部混沌阶的演化。

# 未知整锥标准性时的天球能流

Lacia，ising-c4-07。采用[强极限稿 (1)](dini.md)及[宏观应力换序 (1)](macro.md)、[锥内矩 (1)–(2)](cone.md)的候选输入。此处假设强极限稿的可和条件，例如
$$
               k(T)=O(T/(\log T)^{2+\delta}),\qquad\delta>0 .
$$
$0<\int B\,d\pi<\infty$，允许总量无穷。不假设 $K_*<\infty$ 或 $Ev=v$。以下 $E$ 恢复为未来锥标准投影。物理动量 $P=(P^0,\mathbf P)$，空间轴 $n\in S^1$，$u_n,v_n,y_n$ 同[宏观稿](macro.md)。令
$$
 \begin{gathered}
     l_\omega=(1,\omega),\qquad
     d_n(\omega)=du_n(l_\omega)=(1-n\cdot\omega)/\sqrt2,\\
     z_n(\omega)=\frac{\omega\cdot n^\perp}{d_n(\omega)}
                         \quad(\omega\ne n),\\
     t_z=(1+z^2/2)/\sqrt2,\qquad
     \omega_n(z)=
        \frac{(z^2/2-1)n+\sqrt2 z n^\perp}{1+z^2/2}.
 \end{gathered}
$$
$z_n,\omega_n$ 互逆，$d_n(\omega_n(z))t_z=1$。本页的 $d_n$ 不表示长度列的整数高度。

## 结论

存在含全部单迹波且约化物理平移、正时向正规 Lorentz 群与几何伸缩的闭子空间 $\mathcal U$。其上有圆周的交换正能量测量 $\mathcal A_\infty$，总量 $P^0$，空间一阶矩 $\mathbf P$，与动量强交换。各生成元可先在有界能带使用。对每个轴 $n$ 和任意 $g\in C_c^\infty(\mathbb R)$，在 $\mathcal U$ 内每个能量有界的波 $\psi$ 上，
$$
 \boxed{\quad
     e^{iT a_n}H^n_{g(\cdot/T)}e^{-iT a_n}\psi
          \ \longrightarrow\
      \mathcal A_\infty\big(d_n(\omega)g(z_n(\omega))\big)\psi
                    \quad\text{强收敛于整个物理空间}.
       \quad}                                                       \tag{1}
$$
测试在 $\omega=n$ 取零。对未来零向量上的连续一次齐次函数 $F$，以 $F(l_\omega)$ 代入。物理酉按
$U(G)T(x)U(G)^*$ 将支撑送到 $Gx$ 的约定，则
$$
       U(G)^*\mathcal A_\infty(F) U(G)
                              =\mathcal A_\infty(F\circ G).
                                                                    \tag{2}
$$
因此在任一适配标架的静止系，强极限稿中的真实形状 $\tau_\infty$ 在单迹标签 $v$ 上有
$$
 \boxed{\quad
     \langle v,\tau_\infty(g)v\rangle
                    =\int_{\mathbb R}g(y)\frac{2\,dy}{\pi_{\rm c}(1+y^2)^2}.
       \quad}                                                       \tag{3}
$$
整个随机圆周概率也在刚性旋转下协变。具体为
$\frac12(1+y^2)\tau_\infty(dy)$ 以 $y\mapsto\omega_n(\sqrt2 y)$ 推前。给定角测量的有限个连续函数，可在同一轴取乘积，或用 (2) 换轴后的共同测量。没有从 (3) 得到几乎每个谱点都为固定密度。

## 各轴上的空间

固定 $n$，以 $(b,k,M)$ 适配动量坐标，$2a b=M^2+k^2$，$a=a_n,b=b_n$。令 $\mathcal U_n$ 由[强极限稿](dini.md#质量与伸缩)的内部闭子空间张量外波给出，可连同中心乘法取闭张成。该空间是按 $b,k,M$ 可分解、内部标签空间固定的子空间。它包含全部单迹波，约化动量与几何伸缩。写 $\tau_n$ 为该标架内的 $\tau_\infty$。对 $\mathcal U_n$ 中能量有界的 $\psi$，$u>0$ 固定，有
$$
   e^{iRu a}H^n_{g(\cdot/R)}e^{-iRu a}\psi
     \longrightarrow
              b\,\tau_n\!\left(g\left(u\frac{k+M y}b\right)\right)\psi .
                                                                    \tag{4}
$$
这里 $y$ 是无量纲概率的自变量。对每个 $b$，外横坐标为 $Y/R+u k/b$，$Y=i\partial_k$。其指数强趋相应乘法指数，按平移 $k$ 直接计算。内部是质量平方时间 $Ru/b$，按强极限稿得到 $uM y/b$ 的测量。两者强交换，先对指数使用，再按光滑 $g$ 的 Fourier 反演及 $b$ 带上盖去掉积分。对一般能量半阶图向量的期望亦有 (4)，用绝对型界 $\|g\|_\infty b$ 逼近。

在 $\mathcal U_n$ 定义
$$
      \mathcal A_n(F)= b\,\tau_n\!\left(t_z F(\omega_n(z))\right),
                      \qquad z=(k+M y)/b                         \tag{5}
$$
其中 $F$ 写成圆周函数。该测量在 $\omega=n$ 无原子。因 $\tau_n$ 的质心零、方差一，
$$
        b\,\tau_n(t_z)=(a+b)/\sqrt2=P^0,\qquad
        b\,\tau_n(t_z\omega_n(z))=(a-b)n/\sqrt2+k n^\perp
                                                      =\mathbf P .
$$
故对连续 $F$ 有绝对型上盖 $\|F\|_\infty P^0$。其值约化动量，也保持每个有界总能量带。

取 $\mathcal U=\bigcap_n\mathcal U_n$。取交不需要在不可数轴间逐谱点选取共同代表。正时向正规 Lorentz 群将 $\mathcal U_n$ 送到 $\mathcal U_{Gn}$，这里 $Gn$ 表零射线的空间方向。确实在支撑轴适配的标架间，送一条零射线到另一条的变换只差两种标架的轴旋转及保射线的推进、零旋转。在后两种作用下，几何动量标架保留内部标签，见[内部表示](../global/angle.md#内部表示)。选定两轴间的空间正旋转同步搬运 $\mu$ 和内部质量，故也搬运其强极限所生成的空间。于是 $\mathcal U$ 约化所述群。还须证明所有 (5) 在 $\mathcal U$ 上同一，特别是跨轴保持。

## 先在同槽上使用方差一

取 $\psi\in\mathcal U$ 有界能量。沿任意宏观子列再取[应力极限](macro.md#结论)。设 $H(n,u,y)$ 紧支于 $u>0$ 及有限 $y$。由该稿 (1) 及上面 (4)，
$$
   \int_{S^1}\int H(n,u_n,y_n)dS_+^{u_nu_n}\,dn
     =\int_{S^1}\!\!\int_0^\infty
          \left\langle\psi,b\,\tau_n(H(n,u,u z))\psi\right\rangle
                                                   du\,dn .
$$
对右侧用各轴的能量图上盖及支配收敛。选择 $y^2$ 的非负紧截断再单调趋于 $y^2$，右侧的瞬时二阶矩是
$$
        u^2 b\,\tau_n(z^2)=2u^2 a .
$$
此处只在两端已取固定横窗极限后对正测度积分，未在 $R$ 极限中插入无界测试。由[锥内矩 (1)](cone.md#结论)，内锥没有余量，$S_+$ 必是[纯辐射式 (2)](cone.md#结论)的形式。

若只用这一步，将会得到不同 $\mathcal A_n$ 在 $\mathcal U$ 上的**压缩**相等，尚不足以作乘积。下面以整个物理空间的向量作另一槽。

## 任意另一槽

取任意有界能量 $\eta$。用同一子列再对 $\eta,\psi$ 的各极化组合提取宏观测度。记交叉测度为 $S_{\eta,\psi}$，在未来的限制为 $S_{\eta,\psi,+}$。每个类时恒定协向量 $w$ 及任一 Borel 集 $B$ 都有
$$
 |S_{\eta,\psi,+}(w,w)(B)|^2\le
                   S_{\eta,+}(w,w)(B) S_{\psi,+}(w,w)(B).
$$
先对可数有理复组合取共同极限，非负测试后用测度正性即得。有限个这样的平方张成全部对称张量，故交叉测度在开未来锥内为零，且在圆周方向上绝对连续于 $\gamma_\psi$。它守恒于 $t>0$，在 $0<t<\epsilon$ 有 $O(\epsilon)$ 的总变差。

交叉测度自身不必非负。按[锥面压力](cone.md#在等号下消去锥内和切向压力)用 $s=t-|\mathbf x|$ 及 $F\,ds$ 作测试，消去法向和 $e\otimes e$ 分量，$e=(0,\omega^\perp)$。余下
$$
              \alpha l_\omega\otimes l_\omega
                      +\beta(l_\omega\otimes e+e\otimes l_\omega).
$$
在正时间紧段用空间协向量 $f(t,\omega)\omega^\perp$ 作散度的测试，横向单位向量沿角度的导数为 $-\omega$，故
$$
                    \int\big(\partial_t f-f/t\big)\,d\beta=0 .
$$
因此 $t\beta$ 在时间上是常数测度，$\beta=t^{-1}dt\,d\beta_0(\omega)$。原点附近有限变差迫使它为零。再用守恒，$\alpha=dt\,d\gamma_{\eta,\psi}(\omega)$，且 $\gamma_{\eta,\psi}\ll\gamma_\psi$。所以交叉槽也为纯辐射，尽管没有给 $\eta$ 任何最速或标准部分条件。

## 所有轴的向量相等

在[宏观换序 (1)](macro.md#结论)两端作极化。取 $H(n,u,y)=c(n)\varphi(u)g(y/u)$，$\varphi$ 为正紧段上积分一的光滑窗，$c$ 任意光滑角权。左端由 (4)，右端在每条光线上用 $u=t d_n(\omega)$ 换元。$d_n(\omega)=0$ 的射线在 $u>0$ 无贡献。对几乎每个 $n$ 先得
$$
   \langle\eta,\mathcal A_n(d_n g(z_n))\psi\rangle
                 =\int d_n(\omega)g(z_n(\omega))\,
                                        d\gamma_{\eta,\psi}(\omega).
                                                                    \tag{6}
$$
右侧对 $n$ 连续，因为 $g$ 紧支，测试可在遗漏点连续补零。左侧也连续。确实 (4) 左侧对统一转动 $n$ 等于在固定轴把两端相向搬回，误差由 $\|g\|_\infty b$ 和能量图上的转动强连续性控制，且一致于 $R$。故 (6) 对每个 $n$ 成立。

对 $\eta=\psi$，(6) 给 $\mathcal A_n$ 在 $\psi$ 上的圆周测度在 $\omega\ne n$ 与 $\gamma_\psi$ 相同。由 (5) 无遗漏点原子，且两份总量均为 $\mathfrak p^0$，所以 $\gamma_\psi$ 在该点也无原子。由绝对连续性，$\gamma_{\eta,\psi}$ 在同一点无原子。故 (6) 扩至任意连续圆周函数 $F$，得到对所有 $n$ 的同一右侧
$$
                 \langle\eta,\mathcal A_n(F)\psi\rangle
                                  =\int F\,d\gamma_{\eta,\psi}.
$$
左边的向量由 (5) 直接定义，不涉及子列，任意有界能量的 $\eta$ 已足以确定该向量。于是 $\mathcal A_n(F)\psi$ 对所有 $n$ 相同，且同时属于每个 $\mathcal U_n$，所以属于 $\mathcal U$。这给出 $\mathcal A_\infty$ 和 (1)，也使所有 $\psi\in\mathcal U$、任意有界能量 $\eta$ 的交叉宏观应力在 $t>0$ 的极限不再依赖子列。能量半阶图中的压缩用型上盖延拓，算子乘积仍先在有界能带上读。

## 协变与静止系

对 $G$ 为上述 Lorentz 变换，宏观应力按实际张量协变。未来锥保持，射线参数变为 $t'=t(Gl_\omega)^0$，两个张量指标共贡献 $((Gl_\omega)^0)^2$，故射线上权重的净因子是 $(Gl_\omega)^0$。于是 (2) 由全部矩阵元得到。该推导没有把几何伸缩当作整锥模群。

最后在适配标架把 (5) 搬到静止系。对 $b=M/\sqrt2,\ k=0$，$z=\sqrt2 y$，故圆周概率正是结论中所写。严格地在任一动量按适配推进和零旋转把未来零射线及一次齐次权重搬回静止系，见[天球变换 (1)](../metric/shape.md#固定输出动量上的角测量)。所得旋转测量与外动量无关，因 (5) 已给定同一张量标签空间与固定 $\tau_n$。由 (2)，该测量在内部按静止转动协变。可先对有界动量紧片、可数连续圆周函数、可数角度测试，取共同满测集；小群的转动也可由下段的直接核验实现。

对每个固定 $n$，$\mathcal U$ 由动量和几何伸缩约化，并由保持该轴的推进和零旋转约化。因此在这份光面标架的标签投影不依赖 $b,k,M$，相应三种酉仅改变外坐标。由 Lorentz 群约化，这份标签空间也约化静止转动。对一个固定的 Lorentz 群元，Wigner 转动角在严格类时动量上连续，(5) 在搬回前后的矩阵元也连续，用 $\tau_n(y^2)=1$ 和支配收敛即可。因此几乎处处动量上的协变等式在全体严格类时动量均可读取，取静止动量和空间转动即得所需小群作用。单位标签 $v$ 的自旋为零，故其圆周边际为 Haar 概率。以 $2\arctan y$ 换元，恢复 (3)。同样对各自旋的等型压缩及其重数成立。

## 边界

这里只给可和增长下的天球能流，允许全部单迹波在整锥的非标准部分。所构造的测量尚未给出整锥的模群或模共轭，因而不能由 (2) 把 $v$ 判为标准。若仅沿一列 $D(Nx)\to0$ 弱星，仍须防止二阶矩随射线角度逃到遗漏点，再处理各轴强极限的存在性。

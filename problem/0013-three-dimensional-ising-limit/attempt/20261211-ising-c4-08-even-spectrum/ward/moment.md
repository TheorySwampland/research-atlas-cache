# 两端局域测试的横向绝对矩

取[有界通量 (1)](flux.md) 的右、左楔测试 $A,C$，均为紧局域的 Hermitian 有界群卷积，或均为实应力紧支光滑涂抹。下文只用[内部测度](measure.md)及[紧局域域估计 (3)](domain.md)，先不需要 $Q_*=Q$。设
$$
    F_{C,A}(y)=\int \rho_0(v)\,
                    \mathcal I(T_{vv}(0,v,y)\Omega,CA\Omega)\,dv .
$$
$\rho_0$ 是导数支在共同间隙内的阶跃。此处 $F_{C,A}$ 是标量配对，与[横轴稿](../detector.md)中的向量曲线不同。

**结论。** $F_{C,A}$ 光滑，任意 $k\ge0$ 都有
$$
             \int_{\mathbb R}(1+y^2)|F_{C,A}^{(k)}(y)|\,dy<\infty .
$$
零阶可用准确的二次型上盖，
$$
 \int(1+y^2)|F_{C,A}(y)|\,dy
    \le\|(b+Q_*)^{1/2}C\Omega\|\,\|(b+Q_*)^{1/2}A\Omega\|,\qquad
                 Q_*=b(Y^2+\kappa).                                 \tag{1}
$$
因而对任意 Borel 函数 $|g(y)|\le C_g(1+y^2)$，
$$
   \int g(y)F_{C,A}(y)\,dy
       =\left\langle C\Omega,b\int g(Y+z)\mu(dz)\,A\Omega\right\rangle .\tag{2}
$$
右侧按共同交换谱演算。若再用[二阶矩识别](equality.md)，则 $g=y^2$ 时 (2) 就是完整截锥模差的绝对收敛通量公式。这里的绝对收敛是先作纵向阶跃配对，再取横向绝对矩。

证明。$Z=CA\Omega$ 对平移光滑。纵向阶跃真空波有系数 $b^2\widehat{\rho_0}(b)e^{-iky}$ 乘 $c_T$，$k$ 暂表横动量。$b^2\widehat{\rho_0}(b)$ 受 $C_N b(1+b)^{-N}$ 控制。固定 $y$，乘任意 $k$ 的幂和足够大的 $(1+a+b)^{-m}$，系数均在 $db\,dk\,dM/b$ 的平方空间。事实上 $|k|\le a+b$，且 $a=(M^2+k^2)/(2b)$，故保留两次以上能量衰减后，$dk\,dM$ 积分至多付 $O(b)$，在 $b\downarrow0$ 可积。于是与 $Z$ 配对给光滑函数，按 $y$ 微分也合法。

两端真空向量都在 $Q$ 及 $b$ 域中。对右楔，取足够小 $\alpha>0$ 使支撑落在 $W_{\alpha p}$，$p(y)=y^2$，取 [domain (3)](domain.md) 即可。应力情形由[实时间应力](../operator.md) 的协变性可对推进反复求导，真空向量的增广定位由 [algebra (1)](algebra.md) 给出。对左楔用 $J_W$ 反射。

写 $\mu_Y(E)=\int\mathbf1_E(Y+z)\mu(dz)$，由 [measure (2)](measure.md)，$\int(1+y^2)b\,\mu_Y(dy)=b+Q_*\le b+Q$。因此复测度 $\langle C\Omega,b\mu_Y(dy) A\Omega\rangle$ 的加权全变差受 (1) 右端控制，在交换表示中逐点取绝对值，再用 Cauchy 即得。此复测度与 $F_{C,A}(y)\,dy$ 对每个实紧支光滑窗相同，由 [flux (1)](flux.md)。故它们相等，给出 (1) 及 (2)。

最后对 $A,C$ 同作小的横向平移 $t$。二者仍在各自的楔内，且 $v$ 间隙可以固定。所得函数为 $F_{C,A}(y-t)$。对 $t$ 在零点求任意阶导数时，测试导数仍为同类局域 Hermitian 测试。乘积的导数用公共光滑域上的 Leibniz 公式，有限项分别用 (1) 即得全部绝对矩。

特别地 $m(q)=\int e^{iqy} F_{C,A}(y)dy$ 的零至二阶导数连续且在无穷快于任意多项式衰减。由 (2)，
$$
  m(0)=\langle C\Omega,b A\Omega\rangle,\qquad
  m'(0)=i\langle C\Omega,bY A\Omega\rangle,\qquad
  m''(0)=-\langle C\Omega,Q_* A\Omega\rangle .
$$
这些是局域外端的整光线矩阵，不约定内部测度 $\mu(q)$ 在全 Hilbert 空间上按算子范数有二阶导数。

# 内部交换正算子值测度

在[增广实空间](algebra.md)中采用[有界通量](flux.md)所得实线性。以下给出[横轴稿的测度假设](../detector.md#测度假设)及[有界定位 (1)](../cut.md)。论证沿用 [OpenAI 第 3 节末](https://github.com/openai/math/blob/adc7f1241b42e322a6451854ab7e4b4c146bf78a/preprints/Scale-and-conformal-symmetry-in-four-dimensional-operational-quantum-field-theory-September-26-2026/build/sections/03-null-current.tex#L745-L895) 的谱序与紧性方法。$h$ 始终是 (1) 型增广实空间的截锥内部算子。

## 交换性

在 $b>0$ 表示取 $A=h_g,B=h_f$。对任意 $s>0$，按[剖面谱序](algebra.md#代数的半侧包含)，
$$
       A-\epsilon I\le_{\rm sp} A+B/s\le_{\rm sp} A+\epsilon I,
                  \qquad \epsilon=\|f\|_\infty/s .
$$
取 $t>r$，增大 $s$ 使 $2\epsilon<t-r$。$A$ 的 $(-\infty,r]$ 空间落在 $A+B/s$ 的 $(-\infty,r+\epsilon]$ 空间，$A$ 的 $[t,\infty)$ 空间落在 $A+B/s$ 的 $[t-\epsilon,\infty)$ 空间，后者按开门槛取极限。因此 $A+B/s$ 在这两个 $A$ 空间间的矩阵为零，故 $B$ 亦然。令 $t\downarrow r$ 并取伴随，得 $B$ 与 $A$ 全部谱投影交换。

## 从横向位置到内部空间

[algebra (3)–(4)](algebra.md) 已给 $h_g$ 与 $b,Y,h$ 强对易且推进不变，故在 $Y$ 表示是内部空间上的乘子 $F_g(y)$。横移协变性给
$$
      F_{g(\cdot+t)}(y)=F_g(y+t)\quad\text{几乎处处},\qquad
      \|F_g(\cdot+t)-F_g\|_\infty\le\|g(\cdot+t)-g\|_\infty .
$$
右端在 $t\to0$ 时趋零。因此以光滑近似单位作弱算子卷积，在本性上确界范数收敛，卷积结果均按算子范数连续。连续版本两两之差的本性上确界就是上确界，故得到唯一范数连续代表。改用此代表后协变性逐点成立，$F_g(y)=\mathcal L(g(\cdot+y))$，$\mathcal L(g)=F_g(0)$。线性、正性、收缩性、交换性以及与 $h$ 的强对易均传到 $\mathcal L$。对 $h$ 的无界上盖先在每个有界谱带取值再穷尽。

将 $\mathcal L$ 限至光滑紧支窗，按范数连续延至 $C_0(\mathbb R)$。用 Riesz 表示逐矩阵元及极化给内部空间上的正算子值 Borel 测度 $\mu$，各取值在所有 $\mathcal L(g)$ 生成的交换 von Neumann 代数中。这可用对开集的有界单调逼近及单调类验证。

取实光滑偶紧支 $\chi$，在零附近为一，非负且沿正半轴非增，$\chi_R(z)=\chi(z/R)$。由二阶界 [algebra (4)](algebra.md) 和 $\mathcal L(1)=I$，
$$
                 0\le I-\mu(\chi_R)\le C R^{-2}h .
$$
左端为正压缩，故先在 $\operatorname{Dom}\sqrt h$ 上强趋零，再由稠密性得 $\mu(\mathbb R)=I$。$\mathcal L(g)-\mu(g\chi_R)$ 夹在 $\pm\|g\|_\infty(I-\mu(\chi_R))$ 间，极化得 $\mathcal L(g)=\mu(g)$ 对全部 $g\in C_b^\infty$ 成立。因此
$$
        H_g=b\int g(Y+z)\mu(dz),\qquad
               K(W_g)=e^{iH_g}K(W).                               \tag{1}
$$
$b=0$ 时定义 $H_g=0$。式 (1) 也适用于导数不必全有界的光滑有界剖面。事实上 [algebra (2)](algebra.md) 及与常数的谱序比较只用剖面的有界性和几何包含。置 $d=\|g\|_\infty$，以 $g\chi_R\pm d(1-\chi_R)$ 夹住 $g$。两份剖面均在 $C_b^\infty$ 中，故其 $H/b$ 按上式积分，在 $R\to\infty$ 时由有界收敛趋向同一个乘子。利用谱序蕴涵通常序，夹在中间的 $H_g/b$ 即此乘子。

## 一阶、二阶矩与对称

由 $0\le z^2\chi_R\le p_0$ 和谱序，在 $Y=0$ 处取值给 $\mu(z^2\chi_R)\le h$。在共同交换表示中递增至几乎处处有限的非负乘子 $\kappa$，即二阶矩的闭型。又 $\|(z\chi_R)''\|_\infty=O(R^{-1})$，由二阶界 $|\mu(z\chi_R)|\le C R^{-1}h$。对每个 $\psi\in\operatorname{Dom}\sqrt h$，标量一阶绝对矩由 $\|\psi\|\|\sqrt\kappa\,\psi\|$ 控制，故极限一阶矩为零。先在 $h$ 有界谱带上截断，再由 $\kappa$ 与 $h$ 强对易可延到 $\operatorname{Dom}\sqrt\kappa$ 并极化。得到
$$
              \int z\,\mu(dz)=0,\qquad
              \int z^2\mu(dz)=\kappa\le h,\qquad [\kappa,h]=0         \tag{2}
$$
其中最后一式为强对易。未用 $\kappa=h$。

楔反射 $J_W$ 对 $b,Y$ 的生成元共轭为自身，由 (2) 型半侧模包含也固定 $Q,H_g$。于是 $J_W$ 保持 $h$ 和 $\mu$ 的实谱。横向反射 $y\mapsto-y$ 保持 $b$，反转 $Y$，把 $g$ 换成 $g(-\,\cdot\,)$，相应地交换 $\mu(E),\mu(-E)$。在应力内部标签中保持 $\ell,t$，反转 $w$。纵向空间反射 $x\mapsto-x$ 交换两条未来零轴 $n,\bar n$，保持横轴，搬运相应全部构造，包括适配标架和测度。此处使用磁场的空间反射不变性及 [operator](../operator.md) 的张量换基，在正间隙配对可直接核对。最后 $V_r$ 把 $g$ 换成 $r g(\cdot/r)$，把 $b,Y$ 分别换成 $rb,Y/r$。取 $Y=0$ 得 $U_r\mu(E)U_r^{-1}=\mu(rE)$。

因此[横轴稿 (1)–(3)](../detector.md) 与[有界剖面定位](../cut.md) 的物理输入在所用候选前提下成立。只需按 [algebra (1)](algebra.md) 统一替换实空间。这里未得到 $q_\kappa=0$。

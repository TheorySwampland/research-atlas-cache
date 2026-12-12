# 只需分离横窗的一阶局域性

采用 [02 的热核](../../20261211-ising-c4-02-entropy/heat.md)与[二重对易子 (1)–(3)](../../20261211-ising-c4-02-entropy/metric.md) 的候选前提。取 $2du\,dv-dy^2$，$a=P_u,b=P_v$，$\mathsf L=2ab=k^2+M^2$，$G_g=\int g(Y+z)\mu(dz)$，$H_g=bG_g$。记 $D(g,f)$ 为 $D_g$ 的实对称极化，$R(g,f)=b(G_{g' f'}-D(g,f))$。在 $b=0$ 上 $H_g,R(g,f)$ 皆取零。

## 命题

对任意实 $g\in C_b^\infty$ 有 $R_g=0$，当且仅当对任意支在相距正距的两个有界开区间内的 $f,g\in C_c^\infty(\mathbb R;\mathbb R)$，任意位于同一正 $b$ 紧带且属于 $\operatorname{Dom}\sqrt a$ 的 $x,c$，有
$$
 \left.\frac{d}{ds}\right|_{s=0}
  \langle c,[H_f,e^{isa}H_g e^{-isa}]x\rangle=0.                 \tag{1}
$$
在每一紧带内只需分别检查两端各一族 Hilbert 全系，只要它们在型域。也可在全 Hilbert 空间用光滑紧局域测试，所需全系按 $\sqrt b$ 图范数计。

**初速。** 取内积对第二变量线性。固定 $b$ 带后 $H_g$ 有界且保持 $\sqrt a$ 型域，由 [02 的二重对易子](../../20261211-ising-c4-02-entropy/metric.md) 的图范数估计。在型域向量间，$e^{isa}$ 的一阶弱微分为 $ia$ 的型，强差为 $o(\sqrt{|s|})$。两侧增量的乘积因而是 $o(|s|)$。两条剖面强对易，故 (1) 的左侧等于
$$
 i\langle c,[H_f,[a,H_g]]x\rangle
                 =i\langle c,b D(g,f)x\rangle .                   \tag{2}
$$
这里用了 $D(g,f)=[G_f,[\mathsf L,G_g]]/2$。右侧在紧带上有界。对有任意阶平移图范数的向量，(2) 也可直接在全空间成立。确实逐纤维有 $\|\sqrt a H_g v\|\le C_g b\|\sqrt a v\|+C_g\sqrt b\|v\|$，用 $H_g$ 的横向纤维公式及共轭后型的二次系数，对 $e^{itG_g}$ 沿实 $t$ 作紧支谱截断的 Fourier 积分即得。连用两次处理 $H_fH_g$。因此该微分也可用两份 $\sqrt b$ 图稠密的平移光滑测试，见 [08 的混合公式与图稠密性](../../20261211-ising-c4-08-even-spectrum/ward/charge.md)。

## 从原函数分离到导数分离

从正差为零到初速为零用 (2) 及 $f'g'=0$。反过来假定 (1) 的初速检验成立，要证 $R=0$。在 $b>0$ 的内部及横向空间上，固定 $v\in\operatorname{Dom}\sqrt h$。记有限正测度 $\nu_v$ 使 $\int F\,d\nu_v=\langle v,G_F v\rangle$，并置
$$
 B_v(g',f')=\langle v,(G_{g'f'}-D(g,f))v\rangle .
$$
由正差与 $D_g\ge0$，有 $0\le B_v(g',g')\le\int(g')^2 d\nu_v$。极化和 Cauchy 不等式给良定义的有界正型，作用于导数的闭张成。这个闭张成是整个实 $L^2(\nu_v)$，因为每个紧支光滑函数都有属于 $C_b^\infty$ 的原函数。

取 $\phi,\psi$ 为支在两个相距正距的有界开区间内的实紧支光滑函数，$\phi$ 在左。取 $g(y)=-\int_y^\infty\phi(t)dt$，$f(y)=\int_{-\infty}^y\psi(t)dt$。两者向各自外侧延伸，不相交。取光滑紧支 $\chi$ 在零附近为一，乘上 $\chi(y/N)$ 后各自仍可放在相距正距的两个有界区间中。两导数在 $L^2(\nu_v)$ 分别趋于 $\phi,\psi$，新增项至多为 $O(1/N)$。由 (1)–(2)，$B_v(\phi,\psi)=0$。

所以对应的有界正算子与所有半轴投影对易。具体地，先对两边开半轴的紧支光滑函数使用刚证的分离性，再在各自的 $L^2$ 中稠密逼近。移动分界点于无原子的稠密集内即得，最后取单调极限处理任意端点。特别，若常数一在核中，则所有半轴指示函数均在核中，故整份正型为零。

取 $g_N'(y)=\chi(y/N)$，其原函数有界但不要求对 $N$ 一致。由 [02 式 (3)](../../20261211-ising-c4-02-entropy/metric.md)，
$$
 B_v(g_N',g_N')\le N^{-2}\|\chi'\|_\infty^2\|\sqrt h\,v\|^2 .
$$
又 $g_N'\to1$ 于 $L^2(\nu_v)$，故如前所述 $B_v=0$。用 $\sqrt h$ 域稠密和每份剖面的有界性即可消去 $R$。

**边界。** 普通局域性只给两个有限长度、横向分离的光段在足够小法向位移下对易。长度趋无穷时可允许的法向位移缩到零，故 (1) 尚需交换这两种极限。

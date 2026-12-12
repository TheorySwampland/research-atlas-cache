# 高频总缺口有限的物理表示

Lacia，ising-max-06，2026-12-12 UTC。固定[局部源式 (1)–(4)](source.md)的实际切线、内部 Hilbert 空间和候选输入，沿用[端点 (4)–(7)](endpoint.md)及[两号谱分解 (1)–(6)](spectrum.md)。三稿 Git blob 分别为 `b6e230c7`、`0c6d465c`、`49cf5b85`。最后使用 t16w [剪切下界 (1)](../../20261211-conformal-locality/choice/comparison/shear.md)及[质量谱 (5)–(6)](../../20261211-conformal-locality/choice/comparison/mass.md)（`ca230f5b`、`126e1edc`）保证常数严格正。此处质量算子写成 $M$，质量变量为 $m$。取 $H=M^2,\ \mathcal V=\operatorname{Dom}M$，在无零质量部分工作。$\Lambda$ 为真长度，$D=[H,\Lambda]$ 是有限段上的型，剪切谱写成 $dD_X$。

## 命题

下列两项等价。

* $\mathscr B:=\lim_{p\to\infty}p^2Q(p)<\infty$。
* 存在局部普通向量 $w$ 和一枚普通向量 $d$，对所有 $p>0$ 有
$$
  \boxed{\quad e^{-p\Lambda}w=W_p+T_p d,\qquad
       T_p=(H+p^2)^{-1}e^{-p\Lambda} M .\quad}                      \tag{1}
$$
$T_p$ 的最右端 $M$ 先取值在 $\mathcal V^*$ 中。本页 $T_p$ 是算子，区别于[严格正定稿](strict.md)的偶波。

若成立，$(w,d)$ 唯一，且
$$
 \begin{aligned}
    p B_p&\longrightarrow d,\qquad \|d\|^2=\mathscr B,\\
    \Phi_p=e^{p\Lambda} W_p&\longrightarrow w
        \quad\text{局部普通收敛，差在局部一次质量图中收敛到零},\\
    \langle w,E_\Lambda(d\lambda) w\rangle&=a_\infty\,d\lambda,\qquad
        a_\infty=\lim_{p\to\infty}a(p)>0,\\
    Dw&=0,\qquad H w=M d
                             \quad\text{在开半轴内部按型}.
 \end{aligned}                                                       \tag{2}
$$
长度零点无质量。平坦密度只说 $w$ 的长度，不要求 $dD_X$ 平坦。

## 正向与反向

由[端点 (7)](endpoint.md)前的强收敛，第一项给 $pB_p\to d$。固定 $q>0$，[源式 (1)](source.md)给
$$
     e^{-q\Lambda}\Phi_p = W_q+(p-q)T_q B_p .
$$
右侧第二项在 $\mathcal V$ 强收敛到 $T_q d$。这既给相容的局部极限和 (1)，也在任意有限长度带内给光滑截断后的图差，包含长度零。$w$ 无零点分量，因每份 $W_p$ 都如此。

反过来给定 (1)。写 $u_p=w-\Phi_p$。对任意 $q>0$ 有
$$
    e^{-q\Lambda}u_p=T_q[d+(q-p) B_p]\ \in\mathcal V .
$$
以有限长度支撑的 $\mathcal V$ 向量测试，将指数共轭，得
$$
            (H-qD+q^2 P_0)u_p=M[d+(q-p)B_p],
                 \qquad P_0=\mathbf1_{\Lambda=0}.                 \tag{3}
$$
这一步对差作，故测试允许接触零端。取常数项即得 $H u_p=M(d-p B_p)$。另一方面 $u_p=e^{p\Lambda}T_p d$，由[端点 (6)](endpoint.md)及紧长度测试的极限有
$$
       |\mathfrak h(v,u_p)|\le\|M v\|\,\|d\|.
$$
具体在该式把 $q$ 换成 $p$、$z$ 换成 $T_p d$，先截平 $(p-\epsilon)\Lambda$，再放开上端和 $\epsilon$。$\mathfrak h(v,u)=\langle M v,M u\rangle$ 只需局部第二槽。由有限段测试的图稠密性及 $M$ 无核，$\|d-pB_p\|\le\|d\|$，所以 $\mathscr B\le4\|d\|^2<\infty$。

还须证明 (1) 无多解。两解的差记作 $\Delta w,\Delta d$。由 (1)，$\Delta w$ 在每个有限段都在局部一次图内，且 $(H-qD+q^2P_0)\Delta w=M\Delta d$。所以 $P_0\Delta w=0$，$D\Delta w=0$。按[远尾能量稿 (9) 前](../pencil/energy.md#等号给开半轴上的自由方程)的计算，对正内紧支光滑 $f$ 有
$\int f' d\langle\Delta w,E_\Lambda\Delta w\rangle=0$，只用 $D$ 反 Hermitian 和 $[D,f(\Lambda)]=-2 f'(\Lambda)$。故平方测度为常数乘 $d\lambda$。但 $\|e^{-p\Lambda}\Delta w\|=\|T_p\Delta d\|\le\sqrt2\|\Delta d\|/p$，常数只能为零。再由 $T_p$ 单射即得唯一性。

对正向所得的 $w$，开半轴内部 $(H-pD)\Phi_p=0$，见[源式的边界计算](source.md#源项与边界)。在 (3) 取 $q=p$，便有 $(H-pD)w=Md$。由 $p$ 任意得 (2) 末行。相同的反 Hermitian 计算给 $w$ 常长度密度。为识别常数，注意
$$
      \|pW_p\|^2=p(a(p)+p a'(p))/2 .
$$
由谱分解 (5)，$d\tau$ 有限，$h-c_\infty$ 平方可积。于是对 $p$ 的 Poisson 核用 Cauchy，有 $p a'(p)=o(1)$，因为扣掉常密度后核的绝对值至多原来的 Poisson 核，剩下有限测度、一次平方可积函数和一份可积函数。由 (1) 的 $O(1/p)$ 误差得常密度为 $a_\infty=\|c_\infty\|^2$。由所引质量谱的环带下界 $D_X[c_1p,C_1p]\gtrsim p$ 得 $a_\infty>0$。

## 同一源还决定振荡的局部波

取 $I f=J_w[\int_0^\infty f(r)\sin(mr)dr]$。对 $f\in C_c^\infty(0,\infty)$，(1) 给
$$
 \boxed{\quad
         I f=f(\Lambda)w
            -\int_0^\infty\frac{\sin(tM)}M\,f(t+\Lambda)M d\,dt .
      \quad}                                                        \tag{4}
$$
$M$ 与 $f(t+\Lambda)$ 不交换。证明是先对 $e^{-pr}$ 用 Laplace，再以 $e^{-r}$ 的正整数幂的有限组合同时逼近函数和一阶导数，误差至多 $o(1)e^{-r}$。左边用[正弦变差界](../pencil/energy.md#源在零端)。右边 $f(t+\Lambda)$ 在 $\mathcal V^*$ 上的范数由对应半轴上的函数及一阶导数上确界控制，而 $\sin(tM)/M$ 从 $\mathcal V^*$ 到普通空间至多 $C(1+t)$。反过来若只假设开半轴紧支测试的 (4)，在零点处尚需另核边界，本文只用 (1) 推出 (4)。

对任意实 $R$ 使 $|R|\to\infty$，以及固定 $f\in C_c^\infty(0,\infty)$，有
$$
 \boxed{\quad
   u_R=I(e^{-iRr} f),\qquad
   \|u_R-e^{-iR\Lambda} f(\Lambda)w\|
     + |R|^{-1}\|M(u_R-e^{-iR\Lambda} f(\Lambda)w)\|
                                            \longrightarrow0 .
       \quad}                                                       \tag{5}
$$
这是普通强极限，无长度平均或 $R$ 平均。先在 (1) 作复延拓到 $z=s+iR,\ s>0$。$e^{-z\Lambda}w-W_z=T_z d$，右端关于 $z$ 局部按图全纯。以 $\|(H+|z|^2)^{1/2}\cdot\|$ 为图范数，$e^{-z\Lambda}$ 是一致有界乘子。可用源式实乘子的互补平方，再对酉 $e^{-iR\Lambda}$ 用长度链式和对称的两个相位。因此
$$
  \|(H+|z|^2)^{1/2}T_z\|
       \le C\sup_{m>0}\frac{m^2+|z|^2}{|m^2+z^2|}
       \le C|z|/s .
$$
若输入属于 $\operatorname{Dom}M$，右端逐向量可改为 $C\|Md\|/s$，只需少放一个图因子。由稠密性，
$$
           \|(H+|z|^2)^{1/2}T_z d\|/|z|\to0
                                 \qquad(s\text{ 固定}).             \tag{6}
$$
对 $e^{sr}f(r)$ 取实线 Fourier 反演，在 (6) 中平移动量 $R$。除以 $|R|$ 后支配函数只损失一次多项式，得到 (5)。无权积分的正弦端可直接在质量正紧带上交换，再由图差恢复全空间。

尤其 $f(\Lambda)w$ 的任一方向高频调制，在普通范数和上述缩放质量图中都渐近落在同一真实奇剪切列上，静止自旋只用 $\pm2$。这里不能把 $S$ 当作有界算子施于误差。若 $d=0$，则 $\mathscr B=0$，由[源式 (2)–(3)](source.md)给该切线固定。还没有排除非零 $d$ 或无穷 $\mathscr B$。

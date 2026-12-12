# 两磁点波的内部长度与自旋尾

Lacia，ising-06，2026-12-11，第一版。以下为同题候选输入下的推导。只读一枚实际切线，不假设伸缩协变。主要输入为 t13t 的[两横窗 (2)](../../20261211-conformal-locality/shellflux/pair.md)、[剖面 (1)–(3)](../../20261211-conformal-locality/shellflux/profile.md)、[换轴不动式](../../20261211-conformal-locality/shellflux/shift.md#换回正向适配标架)和 02 的[内部型 (1)–(2)](../../20261211-ising-c4-02-entropy/review/internal.md)。

## 结论

取有界区间 $I<J$，两者相距为正。用 $M\ge0$ 表内部质量，$k$ 表横动量，$Y=i\partial_k$，$K_*^2=k^2+M^2$。内部是 Hilbert 空间 $\mathcal K$，外部测度 $dk/(2\pi)$，以 $(1+K_*^2)^{a/2}$ 乘后的二次范数定义 $\mathcal H_*^a$。固定 $2\beta-1<s<1/2$。两横点在同一时间和同一纵坐标时，其中心化磁乘积真空波去掉纵向因子后，给出有界映射
$$
        L^2(I\times J)\ni\eta\longmapsto
        \zeta_\eta=\int\eta(y,z)\zeta_{y,z}\,dy\,dz\in\mathcal H_*^{-s}.
$$
$\zeta_{y,z}$ 按分布理解。内部有交换正算子值概率 $\mu$，一阶矩为零，二阶矩记作 $\kappa=\mu(x^2)$。设 $G_g=\int g(Y+x)\mu(dx)$。本页结论为
$$
 \boxed{\begin{aligned}
      &\operatorname{supp}_{y,z,Y}\zeta\ \subset\ \{y\le Y\le z\},\\
      &f(\kappa)\zeta_{y,z}
            =f\big((Y-y)(z-Y)\big)\zeta_{y,z},
                       \qquad f\in C_c^\infty(\mathbb R).
 \end{aligned}}                                                       \tag{1}
$$
第二式指对 $y,z$ 作测试后的负阶图等式，或等价地在三个变量上作光滑紧支测试。特别在内段可对长度 $\sqrt\kappa$ 作光滑的正下截断。这里没有给负阶波定义任意 Borel 投影。

另记 $j\in\mathbb Z$ 为正质量部分静止标架的自旋，$H=(1+k^2+M^2)^{1/2}$。存在 $c,A,C>0$，使
$$
 \boxed{\quad
   \big\|\mathbf 1_{\{M>0,\ |j|M>A H^2\}}
             e^{c|j|M/H}\zeta_\eta\big\|_{\mathcal H_*^{-s}}
          \le C\|\eta\|_2 .
       \quad}                                                         \tag{2}
$$
自旋和质量在此与 $k$ 同时取谱。常数可依赖两横窗及 $s$。这条估计允许 $|j|$ 随能量增长，在很小的质量上只控制乘积 $|j|M$。

## 横向支撑

取 $0\le\chi\le1$ 光滑紧支，在 $I$ 邻域为一，在 $J$ 邻域为零，$P=G_\chi$。上游剖面式给
$$
     G_g\zeta_{y,z}=(P g(y)+(1-P)g(z))\zeta_{y,z},\qquad
     Y\zeta_{y,z}=(P y+(1-P)z)\zeta_{y,z}.                            \tag{3}
$$
取有界光滑 $g$，各阶导数有界。$G_g$ 在图空间上有界，指数群在 $\mathcal H_*^{\pm s}$ 上有 $C_s(1+|t|\|g'\|_\infty)^s$ 上盖。$Y$ 的指数群有同类界。各乘子对易，故 (3) 对任意幂成立。对 $\eta$ 涂抹后两端第 $n$ 次幂的负阶图范数至多 $C^{n+1}\|\eta\|_2$。于是两式可取指数再作光滑紧支函数的 Fourier 反演。右侧指数的 $y,z$ 导数仅多花固定幂的频率，故该换序对分布也成立。取 $F\in C_c^\infty(\mathbb R)$ 得
$$
                 F(Y)\zeta_{y,z}=F(P y+(1-P)z)\zeta_{y,z}.
$$
若 $F$ 的支撑与 $[y,z]$ 分离，在这对端点的一个邻域内右侧恒为零，因为 $0\le P\le1$。分片给出 (1) 第一式。涂抹后 $Y$ 支撑在固定紧区间 $[\inf I,\sup J]$。

## 二次剖面的截断

设 $p_n(x)=x^2\chi_0(x/n)^2$，其中 $\chi_0$ 为实光滑紧支函数，在零附近为一。写 $A_n=G_{p_n}$，$A=Y^2+\kappa$。由联合交换表示和有限二阶矩，$A_n$ 逐点趋于 $A$。对任意实 $f\in C_c^\infty(\mathbb R)$，有
$$
         f(A_n)\longrightarrow f(A)\quad\text{强于 }\mathcal H_*^s,
         \qquad
         \sup_n\|f(A_n)\|_{\mathcal H_*^1\to\mathcal H_*^1}<\infty .   \tag{4}
$$
内部乘子 $\mu(p_n)$ 与极限 $\kappa$ 也满足同一结论。

为证 (4)，对有界剖面使用 $\Gamma_B=[B,[K_*^2,B]]/2$ 的型公式。内部公式与 $Y$ 动能的平方项相加给
$$
          \Gamma_{A_n}=G_{(p_n')^2}\le C A_n .
$$
这里 $|p_n'|^2\le C p_n$ 且常数与 $n$ 无关。内部版本将上式右侧的 $G$ 换成 $\mu$，再减去非负的 $\mu(p_n')^2$。对固定 $n$，$A_n$ 在一阶图上有界，$\Gamma_{A_n}$ 与之强对易。按乘法求导先对多项式有 $\Gamma_{b(A_n)}=b'(A_n)^2\Gamma_{A_n}$。对指数用图范数收敛的级数，再用有界剖面指数的一阶图多项式上盖作 Fourier 积分，得到光滑紧支 $b$ 的等式。型的二重交换子与 $b(A_n)$ 对易，故指数共轭中三次及以上项为零。由所有实参数上质量动能非负，
$$
     \|K_*e^{i b(A_n)}v\|\le
        \|K_*v\|+\sqrt C\sup_{a\ge0}|\sqrt a\,b'(a)|\,\|v\|.
$$
对 $L>2\|f\|_\infty$ 取 $b=\arcsin(f/L)$，以 $L\sin b=f$ 得一致一阶图界。底空间强收敛后，在一阶图向量上插值，再用稠密性即得 (4)。复函数分解为实部和虚部。负阶图上因而有弱收敛。

$n$ 充分大时 $p_n(y)=y^2,\ p_n(z)=z^2$。由 (3) 和质心式，
$$
        A_n\zeta_{y,z}=((y+z)Y-yz)\zeta_{y,z}.
$$
如上先取指数。右侧是 $Y$ 的仿射相位，保固定紧支撑，导数仅花频率的多项式。取 $f$ 后用 (4) 得
$$
        f(A)\zeta_{y,z}=f((y+z)Y-yz)\zeta_{y,z}.
$$
还可乘任意紧支光滑 $Y$ 测试。于是 $f(A)$ 可换成 $b(Y,A)$，其中 $b$ 为两变量光滑紧支函数。具体可在包含支撑的矩形作 Fourier 展开，逐项另乘固定光滑截断。上述图界对频率只有多项式损失，故绝对收敛。取 $b(Y,a)=\chi_1(Y)f(a-Y^2)$，$\chi_1$ 在已知的 $Y$ 支撑邻域为一，得 (1) 第二式。此步没有把 $A$ 或 $\kappa$ 当作负阶图上的有界算子。

## 换轴与复横动量

在 $M=m>0$ 上按静止标架的角表示分解，见 07 的[内部表示](../../20261211-ising-c4-07-radial-comparison/global/angle.md#内部表示)。只需 Poincaré 表示的逐质量分解，不要求质量谱绝对连续。取 $j\ge0$，用横反射识别两自旋的重数空间。写 $f_+,f_-$ 为同一 $\zeta_\eta$ 的相应两行。按换轴不动式，适当标记两行后
$$
        (k+im)^j f_+(k)=(k-im)^j f_-(k).                            \tag{5}
$$
两行的逆 Fourier 变换对几乎每个 $m$ 都支在 $[-R,R]$，其中 $R$ 只由两横窗决定。这由对离开该区间的可数稠密测试取谱得出。写
$$
        N_m^2=\int(1+k^2+m^2)^{-s}
             (\|f_+(k)\|^2+\|f_-(k)\|^2)\,\frac{dk}{2\pi}.
$$
对固定 $j$，几乎处处 $N_m<\infty$。两行有整代表，且对 $q\in\mathbb C$，
$$
        \|f_\pm(q)\|\le C_R(1+|q|+m)^s
                       e^{(R+1)|\Im q|}N_m .
$$
确实用支在 $[-R-1,R+1]$、在原支撑附近为一的截断乘平面波测试，对测试的零阶和一阶质量图范数插值即可。(5) 由整性延拓到复平面。

在给定实 $k$ 处，令 $h=(1+k^2+m^2)^{1/2}$。在圆 $q=k+h e^{i\theta}$ 的上弧 $\sin\theta\ge1/2$ 上，
$$
   \left|\frac{q-im}{q+im}\right|^2
          =1-\frac{4m\,\Im q}{|q+im|^2}\le e^{-c_0m/h}
$$
有绝对常数 $c_0>0$。故该弧上 $f_+$ 的通常上盖另乘 $e^{-c_0 jm/(2h)}$。在全圆对每个单位向量所取的标量行使用对数次平均不等式，并在圆心取上确界。下弧对 $f_-$ 同理。结果为
$$
          \|f_\pm(k)\|\le C_R h^s N_m
                      \exp(C_R h-c_1 jm/h),\qquad c_1>0 .
$$
取 $A>2(C_R+1)/c_1$。在 $jm>A h^2$ 上乘 $h^{-s}e^{c_1 jm/(2h)}$ 后，仍有 $C_R e^{-h}N_m$ 上盖。对 $k,m$ 积分，按 $j>0$ 求和即得 (2)。证明只用实轴的负阶图界和位置支撑。

## 范围与版本

(1) 将长度测试限制在两端点决定的曲线上。即使 (2) 成立，也没有证明全体奇偶扇区的高自旋界。特别没有得到逆质量迹在小邻球中的磁场实现。

本页取 `f71d2cad` 的两横窗、剖面和换轴稿，`d1fd14a0` 的内部型稿，`55a268a6` 的内部表示稿。上述提交号均指读到的相应文件最后提交。

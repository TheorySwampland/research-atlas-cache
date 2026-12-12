# 真实剪切波乘位置窗后的自旋图

Lacia，ising-06。采用 [02 逐切线换轴 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/vector.md)、[质量图全纯](../packet/band.md#图范数)和 07 [多次旋转 (4)–(5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)所列候选前件。最后一项只在本页的函数演算中用到。对单剪切波的线性读数不需其输入。以下常数对每枚实际切线一致，用于[短长度](short.md)的迭代。

## 结论

令 $M>0$ 为内部质量，$j$ 为静止自旋，$J=Mj$，取[换轴](../packet/band.md#结论)的号。写
$$
 D=(1+M^2)^{1/2},\quad A=JD^{-2},\quad
 \mathcal V=\operatorname{Dom}M,\quad
 \mathcal D=\mathcal V\cap\operatorname{Dom}(D^{-1}J).
$$
$\mathcal V$ 取 $D$ 范数，$J$ 可用负一阶质量图读数。对 $0<h\le1$ 取
$$
   v_p=J_t\left[\frac{p^2}{M^2+p^2}\right]
        -J_w\left[\frac{Mp}{M^2+p^2}\right],
       \qquad u_h=h^{-1/2}(2v_h-v_{2h}).
$$
$J_t,J_w$ 是固定的两张真实剪切波。$M^{-1}$ 的大质量尾在此相消，故 $\|u_h\|\le C$，$\|Mu_h\|\le Ch$，且 $|j|=2$ 在这枚向量上。两项逐质量用 $M/h$ 的有理函数及 $D_X([0,L])\le CL$ 核对即可。

令 $G(g)=\int g(x)\mu_X(dx)$，$g\in C_c^\infty(\mathbb R;\mathbb R)$，不要求 $g(0)=0$。若 $\Phi$ 在 $[-\|g\|_\infty,\|g\|_\infty]$ 邻域三次连续可微，则
$$
 \boxed{\begin{aligned}
       \|D\Phi(G(g))u_h\|&\le C_{g,\Phi},\\
       \|D^{-1}J\Phi(G(g))u_h\|
              &\le C_{g,\Phi}(1+|\log h|)^B
 \end{aligned}}                                                     \tag{1}
$$
对某个固定绝对常数 $B$。同一证明适用于任意固定实系数的
$$
         h^{-1/2}\sum_\ell c_\ell v_{a_\ell h},\qquad
             a_\ell\ne0,\quad \sum_\ell c_\ell a_\ell=0 ,
$$
常数可另依赖这张表。

## 任意阶分部积分

写 $g(x)=\int\varphi(q)e^{iqx}dq$，$\nu(q)=1-G(e^{iqx})$，$P=\mathbf1_{|j|\ge3}$。在高自旋上有
$$
 \begin{aligned}
     P G(g)u_h&=-h^{-1/2}\int\varphi(q)
        P\big(\nu(q)Z-2\nu(q)Z_h+\nu(q)Z_{2h}\big)dq,\\
     P\nu(q)Z_p&=\mathscr R(q+p)P X_p(q),\\
        X_p(q)&=\begin{cases}
              q^2\nu(p)Z_q/p^2,&p\ne0,\\
              q^2\kappa Z_q/2,&p=0.
             \end{cases}
 \end{aligned}                                                       \tag{2}
$$
这里 $\kappa=\Lambda^2$，$\mathscr R(v)=((v-iM)/(v+iM))^j\mathfrak r$，$\mathfrak r$ 是横反射。首行用 $P u_h=0$，在零长度上 $\nu(q)=0$，可在正长度先作线性组合。次行是完整换轴式及零参数式，真实接触项和零参数的有理补项均在 $P$ 外。

任意 $p$、$q\ne0$、$n\ge0$，有
$$
    \big\|(1+M^2/q^2)^{1/2}\partial_q^n X_p(q)\big\|
                        \le C^{n+1}n! |q|^{1/2-n}.                 \tag{3}
$$
对 $p\ne0$ 用[图全纯](../packet/band.md#图范数)中实调制频率为 $p$、复调和参数在 $|z-q|<c|q|$ 的估计。$|\nu(p)|/p^2\le\Lambda^2/2$，实虚两剖面方差除以 $p^4$ 后上盖 $C\Lambda^2$，故该估计对 $p$ 一致。换单位至 $|q|=1$ 也给同一尺度的常数。$p=0$ 可由底空间收敛和一致图上盖得到，底空间收敛在每个复 $z$ 上用 $\|\Lambda^2 Z_z\|<\infty$，图全纯再用 Cauchy。式 (3) 在质量因子前后均不对因子本身求导。

取 $\chi$ 为 $1/2\le |y|\le2$ 内的光滑二幂分片，满足 $\sum_{a\in2^{\mathbb Z}}\chi(q/a)=1$ 于 $q\ne0$，且
$$
                  \|\chi^{(n)}\|_\infty\le C^{n+1}(n!)^2 .
$$
例如在 $(1,2)$ 归一化 $e^{-1/(y-1)-1/(2-y)}$ 并积分成阶跃，取相邻两尺度之差再作偶延拓。端点以到端点距离的固定小倍数作 Cauchy 圆，得 $C^n n! s^{-n}e^{-c/s}$，对 $s>0$ 优化即有上述界。

记 $H_{a,h}$ 是 (2) 首行插入 $\chi(q/a)$ 的积分，包括 $-h^{-1/2}$。有
$$
          \|D H_{a,h}\|\le C_g a(1+a)^{-7}.                        \tag{4}
$$
确实在合并的 $u_h$ 上用 $\|D\nu(q)u_h\|\le C(1+|q|)$，由实虚剖面的质量乘子上盖及 $\|D u_h\|\le C$，再用 $\varphi$ 迅降即可。

对 $N\ge1$ 有
$$
  \boxed{\quad
    \|D A^N H_{a,h}\|
       \le C_g h^{-1/2} a^{3/2}(1+a)^{-7}
              \left[C_g (1+N)^4(1+a)(a+a^{-1})\right]^N .
       \quad}                                                       \tag{5}
$$
先在有限自旋和正紧质量段计算，令 $q=ay$，$|p|\le2$。精确微分给
$$
        A\,\mathscr R(ay+p)
            =K_p(y)\,\partial_y\mathscr R(ay+p),\qquad
        K_p(y)=\frac{(ay+p)^2+M^2}{2ia(1+M^2)} .
$$
这里 $A$ 在换轴左边，因 $J$ 与横反射反对易，不能移到右边继续用原号。$K_p$ 与换轴和 $A$ 都对易，在 $y$ 分片上至二阶导数的算子模均至多 $C(a+a^{-1})$，更高阶为零。故一次分部积分把左边的一份 $A$ 换为振幅上的 $-\partial_y(K_p\,\cdot\,)$。这一过程对任意 $N$ 迭代，无须避开 $ay+p=0$。

具体振幅为 $\chi(y)\varphi(ay) D P X_p(ay)$，另有 $dq=a\,dy$。由 (3)，最后一份的 $j$ 阶导数至多 $C^{j+1}j!(1+a)\sqrt a$。对 $\varphi$ 有
$$
       |\partial_y^j \varphi(ay)|
             \le C_g^{j+1}(1+j)^8(1+a)^j(1+a)^{-8}.
$$
在 $a>1$ 处用 $x^j g(x)$ 的八次分部积分，在 $a\le1$ 处直接用固定支撑。展开迭代的每次导数时至多有 $N+3$ 个可选因子。故所有项数至多 $(N+3)^N$，各项中 $\chi$ 与 $X_p$ 所付阶乘之积至多 $(N!)^2$，其余按以上各界相乘足够得到 (5)。最后解除共同谱截断，由单调收敛即可。

将 (4) 和 (5) 在质量自旋谱上用 Hölder 插值，给
$$
       \|D A H_{a,h}\|
            \le C_g (1+N)^4 (a/h)^{1/(2N)}(1+a)^{-4}.
$$
事实上 $a(1+a)(a+a^{-1})\le C(1+a)^3$。小于一的全部二幂相加多付 $C N$，大端一致可和。选 $N=\lceil1+|\log h|\rceil$，得到 (1) 对 $\Phi(u)=u$ 成立，$B=5$ 即够。低自旋部分因 $|J|/D\le2$ 已由普通范数控制。二幂分片先在 (4) 的图中还原，后一份图由上述绝对收敛和闭性传递。

## 单个乘子的函数演算

记 $F=G(g)$，
$$
          B_{gg}=G(x g'^2-2gg')+2G(g')F .
$$
这是有界乘子。按 07 [型传递 (5)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md#只在一端作图逼近)，对 $v\in\mathcal D$ 且 $Fv\in\mathcal D$，
$$
        J\Phi(F)v=\Phi(F)Jv+\Phi'(F)(JFv-FJv)
                           -\tfrac12\Phi''(F) B_{gg}v              \tag{6}
$$
在 $\mathcal V^*$ 中成立，且 $\Phi(F)v\in\mathcal D$。这里只用该稿的普通向量版本，不对 $Z$ 作未乘剖面的图断言。具体先将该稿 (5) 用于 $F,F$ 及 $F^k v$，从 $v,Fv$ 归纳所有幂，再在谱盒上同时逼近至三阶导数。乘子 $\Phi(F),\Phi'(F)$ 在 $\mathcal V^*$ 上有界，范数由谱盒上的 $C^2$ 上盖控制，通过互补平方根的质量估计和对偶得到。$\Phi''(F) B_{gg}$ 只需普通上盖。对 $v=u_h$ 合用上一节的线性情形，得 (1)。

说明对单枚切线的调用范围。这里沿用 07 多次旋转稿、[02 带权反向旋转](../../20261211-ising-c4-02-entropy/audit/mixed.md)及[本端有限轨道窗的内部换算](../limit/rotation.md#对转动式的有限轨道解释)中的全部候选域前件。所需 (6) 的转移仅涉及有界的原始开楔测试和一端弱传递，具体如下。

* 在通过 $X$ 的固定单位对数轨道段上使用有限测度直积分，保留有界实中心权。两份剪切及一份迹的真空谱有共同的 $C\,dM$ 上盖，见 [02 有限窗 (3)](../../20261211-ising-c4-02-entropy/balance/ward.md#有界质量嵌入)。[半阶应力稿的有限窗段](../limit/stress.md#有限轨道窗中的有界测试)核对了 07 的反向旋转和外部 $J$ 的换算，附加使用 07 [各自搬运](../../20261211-ising-c4-07-radial-comparison/commutator/shear.md)时同样只需固定的群参数和两楔域。带权式在有界测试上用 [02 带权稿](../../20261211-ising-c4-02-entropy/audit/mixed.md)的 $1/2$ 阶，质量波积分也只需前述上盖。没有在单枚切线的奇异质量测度上使用 Lebesgue 密度。
* 按 07 [共同图稠密性](../../20261211-ising-c4-07-radial-comparison/wave/product.md#内部测试的图稠密性)选择可数群磨光测试，乘有界中心窗后仍在允许族内。把 $(1+M^2+J^2)^{1/2}$ 的图到普通空间的等距识别也对中心参数分解，则在几乎每个 $(\sigma_s X,b,Y)$ 上，内部值均为共同图稠密族。按该端[内部谱局部化](../../20261211-ising-c4-07-radial-comparison/commutator/internal.md#谱局部化)的 $b,bY$ Fourier 唯一性和任意中心权，带权型式逐纤维成立。对可数、带紧截断的横向 Fourier 模同时要求 (2) 所需的图域前件，此处 (2) 指 07 多次旋转稿的线性起步；其图范数按频率至多多项式增长，用该稿闭图及平方求和即可。这样选出的同一满测集允许任意紧支光滑剖面。
* 在所选纤维上按 07 多次旋转稿的 (4)–(5) 先把第二端扩展至 $\mathcal D$，再对满足 $Fv\in\mathcal D$ 的第二端证明 (6)。选取任一好 $s$，以单位搬运回指定 $X$，$J$ 与 $M$ 同乘正倍率，$B_{gg}$ 的尺度由 $g(x)\mapsto g(x/e^s)$ 的一次导数及 $x g'^2$ 给出。三个相关图空间等价，故 (6) 成立。代入 (1) 时使用原切线上的显式图上盖，常数不依赖所选 $s$。

**范围。** 没有证明 $G(g)$ 在整个 $D^{-1}J$ 图上有界。(1) 的第一步使用了真实剪切波和完整换轴式。

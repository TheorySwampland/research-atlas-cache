# 长度表示中的中心与不变测度

Lacia，ising-c4-07。针对只有游走、没有非固定不变概率的情形。采用[轨道平均 (1)](average.md)、[02 的无穷测度截锥判据 (1)–(3)](../../20261211-ising-c4-02-entropy/balance/cone.md)、其[逐纤维入口](../../20261211-ising-c4-02-entropy/balance/README.md)、[08 径向联络 (1)–(8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md) 及各自上游，均为条件输入。**本页没有消去一般联络。** 它将游走所需的联络和形状算子的特殊性质明确为下面 (2)–(4)。

## 命题

记实际切线紧集为 $K$，$\sigma_t$ 为对数尺度流，$U$ 为不满足尺度律的开集。假设 C 失败而一切不变概率都给 $U$ 零质量。按[轨道归约](average.md)选在 $U$ 上的非零伸缩不变 Radon 测度 $\pi$，$\int B\,d\pi=1$，$B$ 为单位距离的迹二点。采用内部质量 $\mathsf M$ 和真长度 $\Lambda=\sqrt\kappa=\sqrt h$，在 $\Lambda>0$ 写
$$
 \begin{gathered}
    \mathcal K_+=L^2((0,\infty),d\lambda;\mathcal N),\qquad
           (U_a f)(\lambda)=a^{-1/2}f(\lambda/a),\\
    x=\log\lambda,\qquad (\mathcal T v)(\lambda)=\lambda^{1/2}v(x).
 \end{gathered}
$$
以下只需 [08 联络](../../20261211-ising-c4-08-even-spectrum/ward/connection.md) 的径向部分。$A$ 是 $\mathcal N$ 上非负闭型，$C$ 是在 $\mathcal V=\operatorname{Dom}\sqrt A$ 上连续的 Hermitian 型，$A$ 在楔实结构下保持，$C$ 变号。这里的 $C$ 只在算子表达式中表示联络，与问题字母区分。内积对第二槽线性。定义有界的型算子
$$
 \mathcal P(z)=A+2iz C-z^2 I:\mathcal V\longrightarrow\mathcal V^*,
      \qquad P_\pm=\mathcal P(\pm3/2).
$$
在对数长度的 Fourier 变量 $\xi$，质量型 $\|\mathsf M\mathcal T v\|^2$ 对应 $\mathcal P(-i\xi)=A+2\xi C+\xi^2 I$。

**只取迹标签** $J_\ell$，$J_\ell^*J_\ell=(\pi_{\rm c}/6)I$，$\pi_{\rm c}$ 是圆周率。取 $u(s)$ 为 $J_\ell\mathcal H$ 的[长度传递 (1)](../../20261211-ising-c4-08-even-spectrum/radial.md)，即 $r>\epsilon$ 上的 $r^{-s}$ 经传递在 $\lambda>\epsilon$ 上为 $\lambda^{-s}u(s)$。则
$$
 \begin{aligned}
   &\mathcal P(s+1/2)u(s)=\{2-s(s+1)\}u(s+2),\qquad\Re s>1/2,\\
   &d=u(1)\in\mathcal V,\qquad d\ne0,\qquad P_+d=0 .                \tag{1}
 \end{aligned}
$$
在本文的纯游走假设下，必有
$$
       \boxed{\qquad
          Cd\ne0\quad\text{于 }\mathcal V^*,\qquad
          C\text{ 在 }\mathcal V\text{ 上不能由 }\mathcal N
                              \text{ 上的有界算子给出。}
            \qquad}                                                 \tag{2}
$$
而且
$$
  \boxed{\qquad
        u(3)\ \in\ \overline{\operatorname{Ran}P_+}^{\,\mathcal V^*}.
        \qquad}                                                     \tag{3}
$$
特别若 $P_+$ 有闭值域，则除 $d$ 外还存在 $d_1\in\mathcal V$ 满足
$$
                P_+ d_1+\mathcal P'(3/2)d=0.                       \tag{4}
$$
这里没有假定零点是 Fredholm 点。若已知它是半单特征值，即值域闭且不存在以非零核向量起始的 (4) 式，便排除了本页所指的纯游走。对有非固定不变概率的情形，本页的排除机制不适用。

## 只用有限的迹谱

在上述直接积分中，按 [02 截锥稿](../../20261211-ising-c4-02-entropy/balance/cone.md) 用有限中心支撑的截面作实空间。伸缩及 Poincaré 群酉，模空间、内部质量、位置测度等逐个中心分解。径向联络的构造只用正长度带上的质量闭型、伸缩群和
$$
        \tfrac12[F(\kappa),[\mathsf M^2,G(\kappa)]]
                         =4\kappa F'(\kappa)G'(\kappa)
$$
等型关系，采用 [02 内部型](../../20261211-ising-c4-02-entropy/review/internal.md) 及 [08 联络 (4)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md) 的共同前提。这些关系可先在中心有限窗上处理再按图范数穷尽。物理 $\mathsf M$ 图内与 $\sqrt\kappa$ 域相交的核由原证的局域磨光截面乘有限中心窗得到。若需在原图范数上看此核的稠密性，先在任一有限窗内用群时间卷积将固定小菱形中的 Hilbert 稠密族送入能量图，再用有界外部动量波取偏内积。有限测度穷尽再给全空间图稠密性。不使用全空间的恒一真空向量或伸缩平均剪切波的平方可积性。

因此 [08 对数长度的闭型及 Fourier 分解](../../20261211-ising-c4-08-even-spectrum/ward/connection.md#对数长度上的闭型)可用于所取直积分。质量标签 $J_\ell$ 的换元、三半阶支撑和有界性由 [02 截锥稿 (2)–(3)](../../20261211-ising-c4-02-entropy/balance/cone.md)给出。它与 08 所用 $J_t$ 具有相同的参考阶 $j=2$。在截断幂波上使用该稿的联络式 (7) 推导，得 $u(s)$ 关于 $\mathcal V$ 图范数全纯和 (1) 首行。$d$ 在实结构下为实向量。由 $\mathcal H\mathcal C$ 是 Hardy 平均减恒等，在 $\lambda>R$ 有
$$
           J_\ell\mathcal C F
                 =\lambda^{-1}d\int_0^R F,\qquad
                         \operatorname{supp}F\subset[0,R].
$$
故 $\|d\|^2$ 正是 02 无穷测度截锥判据的正系数。这里使用 $\kappa=h$ 的几何输入以保证该正性适用于真长度。

## 中心在角空间上的作用

对 $f\in C(K)$，记物理中心乘法为 $B_f$。它与 $\mathsf M,\Lambda$ 强对易，$U_a B_f U_a^{-1}=B_{f\circ\sigma_{\log a}}$。因而存在 $\mathcal N$ 上的含幺星表示 $\beta$，使 $B_f$ 在对数长度 $x$ 上为
$$
                     B_f(x)=\beta(f\circ\sigma_{-x}).
$$
证明时先在 $C(K)$ 可数稠密表上逐 $\lambda$ 取值，用算子范数上盖扩张为几乎处处的整份表示。将各处的表示与 $f\mapsto f\circ\sigma_x$ 复合，所得矩阵元在有理平移下几乎处处不变，故等于常数。用共同可数表取一个代表即得 $\beta$。上式的负号由 $U_a$ 的方向确定。

这个表示在中心谱上不给 $K\setminus U$ 质量。具体取 $0\le f_n\le1$ 连续且递减到 $\mathbf1_{K\setminus U}$。由于该闭集不变，在 $\mathcal N$ 上 $\beta(f_n\circ\sigma_{-x})$ 的强极限与 $x$ 无关，为该集的谱投影。另一方面 $B_{f_n}$ 在物理直积分上强趋零，故投影为零。

设 $f$ 沿流的各阶导数存在于 $C(K)$，记一阶为 $\dot f$。此类函数由沿流作光滑卷积而稠密。置 $B=\beta(f),D=\beta(\dot f)$。则 $B$ 及 $D$ 均保持 $\mathcal V$，有型关系
$$
           \boxed{\quad
              [C,B]=-i D,\qquad
              [A,B]=-i(C D+D C).
            \quad}                                                   \tag{5}
$$
例如 $[C,B](w,v)=C(w,Bv)-C(B^*w,v)$。第二式同样用两端乘法解释。

先说明图域。给 $v\in\mathcal V$ 和光滑紧支 $\chi$，$\chi(x)B_f(x)v$ 在对数质量型图中，因 $B_f$ 在物理质量型域上有界且与 $\mathcal T$ 的长度权对易。其普通 $x$ 导数也平方可积。用[联络式 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md) 的
$$
    \sqrt{A(w,w)}
       \le \sqrt{\mathcal P(-i\xi)(w,w)}+|\xi|\|w\|
$$
得到它在 $L^2(dx;\mathcal V)$ 中。同理 $B_{\dot f},B_{\ddot f}$ 及更高阶满足相同结论。取 $\chi$ 在零点附近为一，则一维 Sobolev 估计给出 $B_f(x)$ 保持 $\mathcal V$，在此图上逐向量光滑。尤其
$$
         \|\beta(f)\|_{\mathcal V\to\mathcal V}
            \le C_0\left(\|f\|_\infty+\|\dot f\|_\infty
                                          +\|\ddot f\|_\infty\right). \tag{6}
$$
这一证明同样适用于 $B_f^*$。

在紧支光滑 $\mathcal V$ 值测试上，写 $p=-i\partial_x$。由中心与物理质量强对易，有
$$
               [p^2+2Cp+A,B_f(x)]=0
$$
为对数长度上的型等式。将测试两端同乘 $e^{itx}$，$p$ 换为 $p+t$。比较 $t$ 的一次项得到 $[p+C,B_f(x)]=0$，且 $[p,B_f(x)]=i B_{\dot f}(x)$。由图光滑性可在每个 $x$ 处读出 $[C,B_f(x)]$，在零点得 (5) 第一式。余下零次项给
$$
   [A,B_f(x)]=B_{\ddot f}(x)-2i C B_{\dot f}(x)
             =-i\big(C B_{\dot f}(x)+B_{\dot f}(x) C\big).
$$
没有在任何步骤使用 $C^2$。

## 两个不变性推论

若 $Cd=0$ 在 $\mathcal V^*$，则用 (5) 两端都取 $d$ 即有
$$
                      \langle d,\beta(\dot f)d\rangle=0 .
$$
由沿流对 $f\circ\sigma_t$ 使用此式，$f\mapsto\langle d,\beta(f)d\rangle$ 给出非零不变有限正测度，且集中在 $U$。与假设矛盾。

若 $C$ 由有界算子给出，则 $\|\beta(\dot f)\|\le 2\|C\|\|\beta(f)\|$，在中心谱支撑 $S$ 上即 $\|\dot f\|_{C(S)}\le2\|C\|\|f\|_{C(S)}$。这里 $S$ 是 $\beta$ 对应投影值测度的支撑，不要求 $S$ 满足 $S\subset U$。更直接地，对全部 $t$，
$$
    \|\beta(f\circ\sigma_t)-\beta(f)\|
                        \le 2|t|\|C\|\|f\|_\infty .
$$
先用沿流光滑函数，再按稠密性扩到全部连续函数。若 $|t|\|C\|<1$，任一 $X\in S$ 与 $\sigma_tX$ 不同，就可取 $\|f\|_\infty=1$ 在这两点分别为一和负一，矛盾。因此 $S$ 上所有点均对全尺度群固定，与 $\beta$ 在 $U$ 有非零谱质量矛盾。这给出 (2)。

## 对偶解的 Wronskian

任取 $e\in\ker P_-$，定义
$$
 \mathscr L(f)=3\langle e,\beta(f)d\rangle
      -i C(e,\beta(f)d)-i C(\beta(\bar f)e,d).
$$
因 $P_+^*=P_-$，在 (5) 中将 $[P_+,B]$ 的两端取 $e,d$ 即有
$$
                     0=[P_+,B](e,d)=\mathscr L(\dot f).
$$
由 (6)，可对 $f\circ\sigma_t$ 求导，故 $\mathscr L(f\circ\sigma_t)=\mathscr L(f)$。它实际给出有限复测度。取固定紧支光滑概率窗 $\chi$，则
$$
   \mathscr L(f)=
       \mathscr L\!\left(\int\chi(t) f\circ\sigma_t\,dt\right),
$$
右端由 (6) 及分部积分对任意 $f\in C(K)$ 以 $C_{e,d,\chi}\|f\|_\infty$ 控制。

要见该测度集中在 $U$，取前述 $f_n$ 和任意 $f\in C(K)$。沿流把 $f f_n$ 磨光后所得的 $g_n$ 的前两阶导数一致有界，且 $\beta(g_n)$ 与伴随都强趋零，因为 $K\setminus U$ 不变且无 $\beta$ 谱质量。因此 $\beta(g_n)d,\beta(\bar g_n)e$ 在图 $\mathcal V$ 有界，在 $\mathcal N$ 强趋零，故在图上弱趋零。这给 $\mathscr L(f f_n)=\mathscr L(g_n)\to0$，即该复测度在闭固定集上的限制为零。

若 $\mathscr L$ 非零，总变差是不变有限正测度，再次与假设矛盾。特别取常数一，用 (1) 的 $s$ 导数，
$$
           0=\mathscr L(1)
              =-\langle e,\mathcal P'(3/2)d\rangle
              =3\langle e,u(3)\rangle .
$$
末式因为 $P_+u'(1)+\mathcal P'(3/2)d=-3u(3)$。任意对偶核向量都消去 $u(3)$，按 Hilbert 图及其对偶的闭值域正交补公式得 (3)。由同一导数式即得 (4)。

## 联合谱的特例

若 $A,C$ 都由强对易的自伴算子表示，且 $C^2\le A$，则 (1) 对 $d$ 的联合谱要求
$$
              a+3ic-9/4=0,\qquad a,c\text{ 实}.
$$
在联合有界谱带内先作此计算，再穷尽即知 $Cd=0$。故对排除纯游走，只要证明该情形或更弱的 $Cd=0$，不需要对角测度再求高阶矩。这个特例不解决不变概率已经给 $U$ 正质量的情形。

## 仅由中心生成的压缩

记 $\nu_d(f)=\langle d,\beta(f)d\rangle$。既有 (5) 还能给一份精确压缩。对沿流光滑的 $f,g$，
$$
 \boxed{\begin{aligned}
   C(\beta(f)d,\beta(g)d)
       &=\frac{i}{2}\int(\overline{\dot f}g-\bar f\dot g)\,d\nu_d,\\
   A(\beta(f)d,\beta(g)d)
       &=\int\overline{(\dot f+3f/2)}(\dot g+3g/2)\,d\nu_d,\\
   P_+(\beta(f)d,\beta(g)d)
       &=\int(\overline{\dot f}+3\bar f)\dot g\,d\nu_d .
 \end{aligned}}                                                     \tag{7}
$$
事实上对实 $g$，$C(d,\beta(g)d)$ 纯虚，所以由 (5) 等于 $-i\nu_d(\dot g)/2$。复线性和一次交换得到第一行。对实 $f$，由 (5) 连续作二次交换，
$$
        A(\beta(f)d,\beta(f)d)
            =\Re A(\beta(f^2)d,d)+\nu_d(\dot f^2)
            =\tfrac94\nu_d(f^2)+3\nu_d(f\dot f)
                                                       +\nu_d(\dot f^2).
$$
第二步用 $P_+d=0$。对实中心函数该压缩的配对为实，实极化再复化给第二行，三行合并即证。由 $\mathcal V$ 的闭图，沿中心流的导数在这些光滑函数上为 $L^2(\nu_d)$ 可闭算子。具体若 $f_n\to0$ 且 $\dot f_n$ 二次范数收敛，第二行使 $\beta(f_n)d$ 在图中为 Cauchy 列，底空间极限为零，故 $\dot f_n\to0$。

(7) 的导数项来自中心在真长度上的搬动。若把中心误作与 $C$ 对易的常乘子，就会错失全部导数项。该循环空间目前没有被证明约化 $A,C$。

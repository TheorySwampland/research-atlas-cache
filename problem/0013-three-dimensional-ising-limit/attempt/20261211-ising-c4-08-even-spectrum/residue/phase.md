# 单个质量差与一般联络的高质量主项

本页将[换轴主项 (2)、(5)](../crest/phase.md)延至总质量可无穷且不预设 $Cd=0$ 的情形。仍需一阶联络在一枚剪切波上的域条件，以下给出不使用角联络表述的等价条件。候选上游与[伸缩积分稿](virial.md)相同，另用 02 [正向热核 (1)](../../20261211-ising-c4-02-entropy/heat.md)和[传播推论](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)。$d=-u_\ell(1)/2$ 未归一，$c=\sqrt{\pi/2}\,d$，$T=iC$。

## 结论

记 $\mathsf M$ 为质量算子。在质量表示 $L^2(\mathbb R_+,ds;\mathcal W)$ 中，$\mathsf M=s$，几何伸缩为 $U_a f(s)=\sqrt a f(as)$，自旋 $S$ 和横反射 $\mathfrak r$ 作用在 $\mathcal W$ 上。此表示属于**整个内部空间**，不要求剪切标签嵌入有界。采用 02 [任意输出 (1)](../../20261211-ising-c4-02-entropy/balance/angular.md)的约定及[零质量排除](../../20261211-ising-c4-02-entropy/balance/massless.md)。令
$$
 \begin{gathered}
     R_p(s)=\left(\frac{p-is}{p+is}\right)^S\mathfrak r,\qquad
     R_0=(-1)^S\mathfrak r,\qquad G(g)=\mu(g),\\
     Z=c/\lambda,\qquad N_p=G(1-e^{ipx})Z,\qquad
     Y_p=R_p N_p,\qquad
     F_p=\frac{\mathsf M^2+p^2}{p^2}Y_p,\qquad p\ne0 .
 \end{gathered}
$$
$\lambda=\Lambda>0$ 为真长度，$x$ 此处为位置变量。$F_p$ 先在 $\operatorname{Dom}\mathsf M$ 的图对偶中定义，因 $Y_p$ 在质量一阶域，由 02 [全轨道角尾 (3)](../../20261211-ising-c4-02-entropy/balance/spin.md)。下列三项等价。

1. $T v_1$ 在正长度的局部型有全局 Hilbert 向量代表。
2. 对某个 $0<a<1$，$Y_1-a^{-2}Y_a\in\operatorname{Dom}\mathsf M^2$。
3. 存在定向量 $e\in\mathcal W$ 和平方可积的 $E_1(s)$ 使 $F_1(s)=e+E_1(s)$。

在任一前提下主项唯一，$E_1=2T v_1$ 在质量表示下的像，且
$$
 \boxed{\begin{aligned}
   &\mathfrak r e=e,\qquad R_0e=e,\\
   &F_p(s)=e+E_1(s/p)\qquad(p>0),\\
   &s^2[G(g)Z](s)=g''(2S/s)e+E_g(s),\qquad E_g\in L^2(ds;\mathcal W)
                           \quad(g\in C_c^\infty(\mathbb R^\times)).
 \end{aligned}}                                                     \tag{1}
$$
$e$ 因而只在偶整数自旋。它一般没有已知的三半阶交织。特别此处不声称 $(e,E_1(s))=0$。另有精确等式
$$
 \boxed{\begin{aligned}
   \frac\pi2\big(\|e\|^2-\|d\|^2\big)
       &=\big\|(1+\mathsf M^2)^{1/2}
                 \big((1+\mathsf M^2)^{-1}e-v_c\big)\big\|^2,\\
   \|e\|=\|d\|&\quad\Longleftrightarrow\quad Cd=0,\\
   \int_0^\infty \langle e,N_p(s)\rangle ds&=B|p| .
 \end{aligned}}                                                       \tag{2}
$$
$v_c=(1-(1+\lambda)e^{-\lambda})c/\lambda$ 如[标量右逆 (1)](inverse.md)。右端所用的 $e$ 视为质量轴上的常向量，属于一阶图对偶。上式可将 $Cd=0$ 进一步替换为高质量上盖 $\liminf_{R\to\infty} R^{-1}\int_0^R s^4\|N_1(s)\|^2ds\le\|d\|^2$。事实上由 (1) 及酉性，这一极限等于 $\|e\|^2$。

## 正长度微分

在[逐条切线积分 (7)](virial.md#中心导数与图域)的中心局部定义下，$T v_p$ 是 $\mathcal V_A^*$ 值局部型。具体先取测试有正长度紧支撑与光滑紧中心支撑，再给 $v_p$ 乘在所需中心开邻域等于一的截断。由 $[T,Q_f]=Q_{\dot f}$，结果与外截断无关。称它有全局 Hilbert 代表，是指全部这种配对都来自同一枚二次向量，零长度上补零。此向量唯一，因为光滑紧中心与正长度光滑截断作用于角图测试仍然稠密。此定义允许 $v_p$ 本身全局不可平方积分。

由 02 [完整式 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md)，
$$
 Y_p/p^2=\tfrac12\lambda^2 Z_p+
                   (\mathsf M^2+p^2)^{-1}(v_p-2p v'_p).
$$
在正长度内，$\mathsf M^2 Z_p=-p^2 Z_p$，$p v'_p=(D+1)v_p$，$D=\lambda\partial_\lambda$。用[长度微分式 (6)](../ward/trace.md#余向量的零端)的型计算，得到
$$
 \begin{aligned}
  F_p&=-(1+2D+2T) Z_p-(1+2D)v_p\\
     &=(1-2T)Z+2T v_p .
 \end{aligned}                                                       \tag{3}
$$
这里 $T$ 仍只在两个角图向量间使用。更明确地，局部的 $u$ 满足
$$
  \mathsf M^2(lu)=l\mathsf M^2u-l''u-2(l'/\lambda)(D+T)u
$$
对任意光滑正长度紧支窗 $l$ 成立，先按型读。公式由[联络型 (1)](../ward/connection.md)作紧支微分而得。取 $l=\lambda^2/2$ 于测试处即可得到 (3)。

## 单个差的作用

记 $V_p=\sqrt p\,U_{1/p}$，$p>0$，则 $\|V_p\|=\sqrt p$，在质量坐标为 $V_p f(s)=f(s/p)$，在长度坐标为 $V_p f(\lambda)=p f(p\lambda)$。有 $v_p=V_p v_1$，$T$ 作为角型与 $V_p$ 对易。假定第二项。$F_1-F_a$ 是 Hilbert 向量，由 (3) 知其正长度部分为 $2T(v_1-v_a)$。因此
$$
      2T(v_1-v_{a^n})
         =\sum_{j=0}^{n-1} V_a^j\mathbf1_{\{\Lambda>0\}}(F_1-F_a)
$$
在局部型上成立，右边收敛于 Hilbert 空间。左边趋于 $2T v_1$。为核实此步，固定一枚光滑紧中心截断及一段正长度紧带。逐纤维 $v_p,Dv_p$ 的底范数为 $O(\sqrt p)$，由有理质量系数。又有 $\mathcal L v_p=p^2\lambda^2 Z_p$，右侧的局部二次范数亦为 $O(\sqrt p)$，由 $\|\lambda^2 Z_{p,X}\|\le C p^{-3/2}$。沿用[图估计](virial.md#中心导数与图域)即得 $v_p\to0$ 于上述局部角型域，故成立。这证明第二项推出第一项。

反过来，若 $T v_1$ 有 Hilbert 代表，$T v_p=V_pT v_1$ 对正 $p$ 成立。负 $p$ 由横反射，后者保持 $T$，因为保持质量、长度与伸缩。此时在**整个**一阶图对偶中有
$$
                F_p-F_q=2T(v_p-v_q)\qquad(pq\ne0).
                                                                    \tag{4}
$$
逐项把 (3) 直接延到端点不安全。对差取 $u=Z_p-Z_q=v_q-v_p$，$D u,u$ 的逐纤维底范数均一致有界。因为真实剪切列没有零长度分量，这条等式可在零长度补零。取中心 $Q_f$ 与 $l=\lambda^2\chi_j/2$，其中 $\chi_j$ 取正长度紧支，逐点趋一，两阶对数导数一致有界且趋零。上节窗公式的右边乘 $Q_f$ 后各项均在底空间，$\lambda^2\mathsf M^2u=\lambda^2(q^2Z_q-p^2Z_p)$ 在开轴按此表达式使用，$Q_f T u$ 由假设可用。紧支窗公式在全空间为算子等式，因质量型在支撑分离的两带间为零，且中心乘子与质量对易。可先在更大中心窗中计算，用 $[D+T,Q_f]=0$ 移过中心。送 $j\to\infty$，右侧各项强收敛，左侧用 $\mathsf M^2$ 闭性。得到
$$
 \mathsf M^2 Q_f\lambda^2 u/2
     =Q_f\left(\tfrac12\lambda^2(q^2 Z_q-p^2 Z_p)
                                   -(1+2D+2T)u\right).
$$
两边在全空间成立，不遗漏零长度分量。与换轴式中的 $v_p-2p v'_p$ 组合即给 (4) 在每个中心 $Q_f$ 下的等式。以有界紧中心测试趋一，在质量图中强收敛，故得全空间的 (4)。

由几何伸缩 $F_p=V_p F_1$，故 $F_1-2Tv_1$ 在每个 $V_p$ 下不变。它在每个正质量紧片局部平方可积，因此是常向量 $e$。用对数质量坐标的平移不变性即可。取负 $p$，(4) 给 $\mathfrak r e=e$。反之第三项立即给 $F_1-F_a\in L^2$，即第二项，因为 $Y_p$ 本身在底空间中。常向量之差若平方可积只能为零。这证明三者等价及 (1) 第二行。

## 固定主项的自旋

在一阶图对偶中，当 $p\downarrow0$ 时
$$
      F_p\longrightarrow e,\qquad
     \frac{\mathsf M^2+p^2}{p^2}N_p=R_p F_p\longrightarrow R_0 e.
$$
第一步误差为 $O(\sqrt p)$，第二步对常向量用权 $(1+s^2)^{-1}$ 下的支配收敛。取测试 $\phi\in\operatorname{Dom}\mathsf M^2$ 有紧中心支撑，且 $\phi,\mathsf M^2\phi$ 都支在 $\Lambda\le L$。这类测试在一阶图中稠密。理由是先用有界长度、有限中心的底向量逼近，再对 $\cos(t\mathsf M)$ 作时间紧支的偶光滑卷积，给底空间到任意质量图的有界算子。02 [传播推论](../../20261211-ising-c4-02-entropy/loss/threshold.md#热核给内部测试)保证卷积后及质量平方后的长度上盖。最后沿时间近似单位恢复一阶图测试。

与这类 $\phi$ 配对时，两极限相同，均为
$$
         \langle\phi,e\rangle=\tfrac12\langle\mathsf M^2\phi,\lambda c\rangle .
                                                                    \tag{5}
$$
对第一式用换轴给出的 $Y_p/p^2$，$\lambda^2 Z_p\to\lambda c$ 在紧长度及紧中心上成立，$v_p-2p v'_p$ 的局部范数为 $O(\sqrt p)$。对第二式用 $N_p/p^2\to\lambda c/2$ 在有界长度上的强收敛，来自 $\mu$ 的质心零和二阶矩，且由 $\|\mathbf1_{\Lambda\le L}\lambda c\|^2=L^3\|c\|^2/3$ 控制。故 $R_0e=e$。配合 $\mathfrak r e=e$ 得偶数自旋。

由 $R_p= e^{2iS\arctan(p/s)}R_0$ 在 $s>0$ 上成立，将 (1) 第二行及负 $p$ 版本代入，有
$$
   s^2 N_p(s)=p^2\big(e^{2iS\arctan(p/s)}e+\epsilon_p(s)\big),\qquad
      \|\epsilon_p\|_2\le\sqrt{|p|}\big(\|E_1\|+\|N_1\|\big).
$$
现在按[换轴主项 (5)](../crest/phase.md#离零剖面)对 $g(x)=\int\widehat g(p)e^{ipx}dp$ 积分。$g(0)=0$ 给 $G(g)Z=-\int\widehat g(p)N_p\,dp$，在 $s\ge1$ 令 $\tau=s\arctan(p/s)$，迅降振幅换元前后的 $L^1$ 差为 $O_g(s^{-2})$，一致于自旋。$s<1$ 只需有界与平方可积上盖。故得 (1) 末行。

## 主项的严格代价

令 $H_*=1+\mathsf M^2$。由 (3) 得 $e=(1-2T)c/\lambda$ 在正长度开轴的角型配对中成立。对不带紧中心截断的紧长度角图测试也成立。可先乘 $0\le f_n\le1$ 递增区域的光滑中心截断，使 $Q_{f_n}\to I$、$Q_{\dot f_n},Q_{\ddot f_n}\to0$ 强于底空间，且各阶导数一致有界。由[中心图界](virial.md#中心导数与图域)，这些截断在紧长度角图中一致有界，因而弱趋于恒等。左侧在质量型中由中心强对易直接取极限。

按[循环压缩 (1)–(2)](../ward/cyclic.md)，在 $c$ 的固定角方向上，$T$ 的压缩为零，质量型为三半阶 Bessel 型。$v_c$ 在零点 $O(\lambda)$，无穷端 $O(\lambda^{-1})$，用两侧紧支截断在质量图中逼近。写 $\psi=(1-(1+\lambda)e^{-\lambda})/\lambda$，直接微分得
$$
       (-\partial_\lambda^2+2/\lambda^2+1)\psi=1/\lambda.
$$
因此
$$
    \|H_*^{1/2}v_c\|^2=\langle v_c,e\rangle
        =\|c\|^2\int_0^\infty\psi(\lambda)\frac{d\lambda}{\lambda}
        =\|c\|^2 .
$$
最后积分分部即为一。又 $\|H_*^{-1/2}e\|^2=(\pi/2)\|e\|^2$，展开平方给 (2) 第一行。

若代价为零，在正长度开轴 $H_* v_c=e$。由[中心配对 (3)](center.md)在角型对偶中
$$
       H_* v_c=\frac{c-2e^{-\lambda}T c}{\lambda},\qquad
              e-H_* v_c=-2\frac{1-e^{-\lambda}}\lambda T c .
$$
故 $Cd=0$。反过来，若 $Cd=0$，则[三半阶约化 (4)](../ward/trace.md#正长度上的微分与约化)的紧支微分和自伴核证明只用 $d$ 的角方程，仍可在此直积分使用。于是 $c$ 的固定角方向约化 $\mathsf M$ 且在该方向质量平方为 $-\partial_\lambda^2+2/\lambda^2$。在 (5) 对 $\phi$ 先投影到这一方向再分部即得 $\langle\phi,e\rangle=\langle\phi,H_* v_c\rangle$。具体可将 $\lambda c/2$ 乘在 $[0,L]$ 恒一的光滑紧支截断，它属于三半阶型域，零点处按型配对而不要求其质量平方可积。由零点截断以及该方向型域中的 $\|\phi/\lambda\|_2<\infty$，极限正是与 $c/\lambda$ 的配对。测试图稠密给出等式。

最后 $N_p$ 属于[乘子循环压缩](../ward/cyclic.md)的型域闭包。确实相对位置的条件特征函数记作 $\Phi_\omega$，则 $N_p=(1-\Phi_\omega(p\lambda))c/\lambda$。零端 $N_p=O_p(\lambda)$、导数 $O_p(1)$、角梯度 $O_p(\lambda)$，长端分别为 $O(1/\lambda),O_p(1/\lambda),O_p(1)$，用该稿 (2) 及光滑截断即可。该压缩中 $T$ 对 $c$ 所有角乘子配对为零，故
$$
       \langle e,N_p\rangle=\langle Z,N_p\rangle=B|p|.
$$
在质量表示左边是普通绝对可积的向量配对，因 $N_p$ 在一阶域。取共轭不改值，得 (2) 末式。

**尚缺输入。** 一般情形尚未证明上述任一等价域条件，也未取得 $\|e\|\le\|d\|$。当 $Cd=0$ 时可用[有限不变片](center.md)转回有限剪切；若只知 (1)，不能把 $e$ 擅自认作 $d$ 的三半阶像，或把 $E_1$ 的 $e$ 分量逐质量消去。

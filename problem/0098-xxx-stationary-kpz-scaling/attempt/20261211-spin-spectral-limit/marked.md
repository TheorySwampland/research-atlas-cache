# 实标记的谱概率与强条件极限

端名 `atlas-98`，Lacia，2026-12-11。由 [实谱输运](holonomy.md) 可以只用一个二维概率描述原题所需的函数。实标记极限、(4) 的依稀收敛及最后的弧长界来自本轮复核子代理的推导。这里还用正负两侧的布朗积分推导出 (6) 的强条件极限。新推导待独立复核。

## 一个实标记

沿用该文的 $U(x,t),M(x,t;v),Q(x,t),\mathcal G(x,t)$ 和 $B_v^\circ$。记
\[
 O(x,t;v)=\operatorname{Ad} M(x,t;v),\qquad
 \Phi_v(x,t)=\tfrac13\mathbb E\operatorname{Tr} O(x,t;v).
\]
$O$ 是实三维旋转矩阵。由该文式 (9)，$Y\mapsto O(x,t;v) U(x,t)Y$ 是矩阵空间上的酉表示，内积为 $\langle Y,Z\rangle=\tfrac13\mathbb E\operatorname{Tr}(Y^\dagger Z)$。故 $\Phi_v$ 是以单位阵为源的二维谱概率特征函数。强连续性只需在单位元处验证，见下方 (3) 的估计。

把上半平面点 $z$ 与 [辅助相位](tilt.md) 的标签 $(\operatorname{Im}z,\operatorname{Re}z)$ 对应，记其换源概率为 $\mathbb P_z=|1-Z_z|^2\mathfrak m/V_z$，$V_z=4(\operatorname{Im}z)^2/3$。对 $v\ne0$ 有
\[
 \boxed{\begin{aligned}
 z_L(v)&=g_{-v}(iL)=\frac{-vL^2+iL}{1+v^2 L^2}\longrightarrow-1/v,\\
 \Phi_v(x,t)&=\lim_{L\to\infty}
       \mathbb E_{z_L(v)} e^{i[(x-2vt)p_0+t\Omega]} .
 \end{aligned}}
 \tag{1}
\]
事实上 $\mathbb E_z e^{i(ap_0+t\Omega)}
=\mathbb E[n_z\cdot U(a,t)n_z]$，由 [双向重构](wiener.md) 式 (2)–(4)、(13) 和 [物理时间](flow.md) 式 (1)。单侧上 $B_v^\circ n_{z_L(v)}=n_{iL}$，见 [Galilei 关系](boost.md) 的单侧公式。同施该保测变换，由 [实谱输运](holonomy.md) 式 (9) 得到
\[
 \mathbb E_{z_L(v)} e^{i[(x-2vt)p_0+t\Omega]}
 =\mathbb E[n_{iL}\cdot O(x,t;v)U(x,t)n_{iL}].
\]
由于 $|1-Z_{iL}|\le 2$，由同一谱积分得
$\mathbb E|U(x,t)n_{iL}-n_{iL}|^2\le 3\mathcal G(x,t)/L^2$。
故右端最后一个向量可换成 $n_{iL}$，误差趋零。各 $n_{iL}^a n_{iL}^b$ 在 $L^2$ 中弱趋于 $\delta_{ab}/3$。确实对每个固定空间平移，它们与平移的差在 $L^2$ 趋零，因而弱聚点对全部空间平移不变。双侧白噪声空间平移遍历，由不相交有限区间的独立性及稠密性即可证明。均值由旋转不变性确定。这证明 (1)。

令 $(P,H)$ 的特征函数为 $\Phi_1$，即 $\mathbb E e^{i(xP+tH)}=\Phi_1(x,t)$。则
\[
 \boxed{\displaystyle
 \Phi_v(x,t)=\Phi_1(v^2x,v^3t),\qquad
 \chi(x,t):=\Phi_1(x+t,t)=\mathbb E e^{i[xP+t(H+P)]}.}
 \tag{2}
\]
$P$ 为标准 Cauchy，$\chi$ 对两个坐标分别偶，$-1/3\le\chi\le 1$。
对正 $v$，(2) 由 $z_L(v)=v^{-1}z_{vL}(1)$、[快度过程](rapidity-process.md) 式 (13) 和 [时间极限](limit.md) 的齐次性得到。将所有快度反号同时将初始球取反保持球面配对，由该过程式 (6)–(7) 可直接检查。故快度反射保持 $\mathfrak m$，在对应的换源下保持 $p_0$ 且使 $\Omega$ 反号。用 (1) 得 $\Phi_{-v}(x,t)=\Phi_v(x,-t)$。投到 $t=0$ 有 $\Phi_v(x,0)=e^{-v^2|x|}$。此外用 [实谱输运](holonomy.md) 式 (9) 对矩阵施 $B_{-v}^\circ$，得到 $\Phi_v(x,t)=\Phi_{-v}(x-2vt,t)$。这给 $\chi$ 的时间偶性，实值给同时反号对称，故空间亦偶。下界来自旋转矩阵的迹。

## 缩放尾

对小的正 $v$，有
\[
 \boxed{\displaystyle
 \frac{1-\Phi_v(x,t)}{v^2}\longrightarrow\mathcal G(x,t),\qquad
 0\le\frac{1-\Phi_v(x,t)}{v^2}
      \le C\big(|x|+|t|^{2/3}+v|t|\big).}
 \tag{3}
\]
写 $J(X)Y=X\times Y$。实参数的均方导数给
$(O(x,t;v)-I)/v\to J(Q(x,t))$ 于矩阵 $L^2$ 中。取范数平方，左端为 $2(1-\Phi_v(x,t))/v^2$，右端为 $2\mathcal G(x,t)$。上界用导数积分的 Cauchy–Schwarz 及
$\mathcal G(a,t)\le 2|a|+2d_1|t|^{2/3}$，后者由增量可加性得到。相同上界对任意正 $v$ 成立。

因此在 $\mathbb R^2\setminus\{0\}$ 上有依稀收敛
\[
 \boxed{\displaystyle
 v^{-2}\operatorname{Law}(v^2P,v^3H)
 \ \longrightarrow\
 2(p_0,\Omega)_*\mathfrak m
 =\frac{dp}{\pi p^2}\operatorname{Law}(|p|^{3/2}V)(d\omega),
 \qquad V\sim\mathcal L_* .}
 \tag{4}
\]
对支撑离开零的光滑紧支测试，取同时反号的偶部。Fourier 反演中由原点值为零可将余弦换成余弦减一，(3) 给可积控制。极限中的余弦差积分由 [实谱输运](holonomy.md) 式 (2) 和 [时间极限](limit.md) 给出。另一端可一致截去大值。将 (3) 右侧分别在 $t=0,0<x<1/K$ 和 $x=0,0<t<1/K$ 上平均，得到两坐标绝对值超过 $K$ 的质量界 $C/K$ 与 $C(K^{-2/3}+v/K)$，因为 $1-\sin u/u$ 在 $|u|\ge1$ 上有严格正下界。由此可用一般离零紧支连续测试，亦可测试边界在极限下零测的离零尾集合。于是
\[
 \boxed{\begin{aligned}
 R^{2/3}\Pr(|H|>R)&\longrightarrow\tfrac2\pi\mathbb E|V|^{2/3},\\
 \operatorname{Law}\left(H/|P|^{3/2}\mid |P|>R\right)&\Longrightarrow\mathcal L_* .
 \end{aligned}}
 \tag{5}
\]
第一式用 $v=R^{-1/3}$，第二式用 $v=R^{-1/2}$。由 (4) 也可将两式中的 $H$ 改成 $H+P$。

## 条件特征函数的强极限

用正则条件律，置
\[
 \psi_{v,t}(p)=\mathbb E[e^{itv^3 H}\mid v^2P=p],
 \qquad F_t(p)=\mathcal F(p|t|^{2/3}).
\]
对每个实 $t$ 有
\[
 \boxed{\displaystyle
 \lim_{v\downarrow0}\int_{\mathbb R}
       \frac{|\psi_{v,t}(p)-F_t(p)|^2}{p^2+v^4}\,dp=0.}
 \tag{6}
\]
弱收敛 (4) 本身不保证这个结论。证明使用与时间输运定义在同一个空间的两个空间半轴。

取 $\delta=v^2$，$O_{\pm s}=O(\pm s,0;v)$，$s\ge0$。记 $W_\pm(s)=W([0,\pm s])$ 为有向增量。由 [实谱输运](holonomy.md) 的空间乘积定义，
\[
 dO_{\pm s}=-\delta O_{\pm s}\,ds+
 v O_{\pm s}\sum_a J(e_a)dW_\pm^a(s).
\]
这是 Itô 形式，$\sum J(e_a)^2=-2I$。定义从半轴标量 $L^2$ 到矩阵空间的两个等距映射
\[
 R_v^\pm f=\tfrac1{\sqrt 2}\int_0^\infty f(s)
                O_{\pm s}\sum_a J(e_a)dW_\pm^a(s).
\]
范数由 Itô 等距及旋转不变性给出。两个像互相正交，都与常矩阵正交。它们在 $v=0$ 也有定义。

有 $(R_v^\pm)^*\to(R_0^\pm)^*$ 强收敛。先对仅依赖 $[-A,A]$ 上白噪声的矩阵检验，伴随的值均支撑于 $[0,A]$，由鞅增量与另一半轴独立性得到。另一方面
\[
 \|(R_v^\pm-R_0^\pm)\mathbf1_{[0,A]}\|_{\rm op}^2
 \le C\sup_{0\le s\le A}\mathbb E\|O_{\pm s}-I\|_{\rm F}^2
 \le C' v^2 A .
\]
由此及稠密性即得。

令 $Y_v=(O(0,t;v)-I)/v$，其强极限为 $Y_0=J(Q(0,t))$。空间、时间输运的内积为
$\langle O_{\pm s},O(0,t;v)\rangle=\Phi_v(\mp s,t)$。对空间 Itô 方程用积分因子，以 $Y_v$ 配对，有
\[
 (\partial_s+\delta)\frac{\Phi_v(\mp s,t)-e^{-\delta s}}{\delta}
       =\sqrt2(R_v^\pm)^*Y_v(s)
       \longrightarrow \sqrt2(R_0^\pm)^* Y_0(s)
       =1-\partial_s\mathcal G(\mp s,t)
 \quad\text{于 }L^2(0,\infty).
 \tag{7}
\]
最后一个等式用有向区间 $[0,\pm s]$ 与 $Q(0,t)$ 的协方差。每一分量为
$(s+\mathcal G(0,t)-\mathcal G(\mp s,t))/2$，用 $\operatorname{Tr}J(e_a)^{\mathsf T}J(e_b)=2\delta_{ab}$ 并对 $s$ 求弱导数即得 (7)。

写
\[
 g_v(x)=\frac{\Phi_v(x,t)-e^{-\delta|x|}}{\delta},
 \qquad g_0(x)=|x|-\mathcal G(x,t).
\]
由 (2) 的空间边缘及 (3)，$g_v\to g_0$ 局部依分布，$g_v(0)$ 一致有界。采用 $\widehat f(p)=\int e^{-ipx}f(x)dx$，有
\[
 \widehat g_v(p)=2\frac{\psi_{v,t}(p)-1}{p^2+\delta^2},\qquad
 \widehat g_0(p)=2\frac{F_t(p)-1}{p^2}.
\]
第二式由 [实谱输运](holonomy.md) 式 (2) 直接相减，$1-F_t(p)=O_t(p^2)$ 见 [方差](variance.md)。故 $g_v,g_0\in H^1$。把 (7) 的两个半轴合并得
\[
 g_v'+\delta\operatorname{sgn}(x)g_v\longrightarrow g_0'
      \quad\text{于 }L^2(\mathbb R).
\]
左边平方范数为
$\|g_v'\|_2^2+\delta^2\|g_v\|_2^2-2\delta |g_v(0)|^2$，由半轴分部积分得到。因此 $g_v'$ 有界并弱趋于 $g_0'$，弱下半连续性和范数式给出 $g_v'\to g_0'$ 以及 $\delta g_v\to0$ 于 $L^2$。对 $g_v-g_0$ 用这两个结论及 Plancherel，得到
\[
 \int\left|\frac{\psi_{v,t}-1}{\sqrt{p^2+\delta^2}}
       -\frac{\sqrt{p^2+\delta^2}}{p^2}(F_t-1)\right|^2dp\longrightarrow0.
\]
第二项改为 $(F_t-1)/\sqrt{p^2+\delta^2}$ 的 $L^2$ 代价至多
$\delta\|(F_t-1)/p^2\|_2$。这证明 (6)。

具体地，令 $\psi(q,u)=\mathbb E[e^{iuH/|P|^{3/2}}\mid P=q]$，$\phi(u)=\mathbb E e^{iuV}$。则对每个固定 $S>0$，
\[
 \boxed{\displaystyle
 \lim_{R\to\infty}\frac1R
       \int_{R<|q|<2R}\sup_{|u|\le S}|\psi(q,u)-\phi(u)|^2dq=0.}
 \tag{8}
\]
在 (6) 取 $v=R^{-1/2}$，$1<|p|<2$ 上 $\psi_{v,t}(p)=\psi(Rp,t|p|^{3/2})$。为使 $t$ 在 $[-S,S]$ 上一致，先取有限细网格。在 $|v^3H|\le M$ 上，特征函数的被积函数关于 $t$ 的 Lipschitz 常数至多 $M$。补集的条件概率对带内 $dp$ 积分，由 (2) 的边缘及 (4) 的尾截断，在 $v\le1$ 时至多 $C(M^{-2/3}+M^{-1})$。平方误差用有界性即可。极限 $F_t(p)$ 在此紧集上一致连续。先取大 $M$，再取细网格，令 $R\to\infty$，就有带内上确界的平方积分收敛。最后令 $q=Rp,t=u/|p|^{3/2}$，得到 (8)。此式并未去掉 $q$ 的带平均。

## 次阶的单侧限制

令 $G(x)=\mathcal G(x,1)$，则 $G''=2 f_*$，且 $G>0$。正性由 [时间极限](limit.md) 的表示以及 $\mathcal F$ 在零附近非零点上严格小于一且为正得到。由 [实谱输运](holonomy.md) 式 (9)，
\[
 \tfrac13\mathbb E\operatorname{Tr}
     [O(0,1;a) O(0,1;b)^{\mathsf T}]
 =\chi\big(-(a+b)(a-b)^2,(a-b)^3\big).
 \tag{9}
\]
它是 $a,b$ 的正定核。取 $a=-x/2+h/2,b=-x/2-h/2$，$h>0$。令 $\theta_h\in[0,\pi]$ 为 $SU(2)$ 视作单位三维球面时 $M(0,1;a),M(0,1;b)$ 的夹角。则
\[
 1-\chi(h^2x,h^3)=\tfrac43\mathbb E\sin^2\theta_h,\qquad
 \tfrac43\mathbb E\theta_h^2
 \le\left(\tfrac12\int_{x-h}^{x+h}\sqrt{G(z)}\,dz\right)^2 .
\]
第一式用伴随旋转的转角，第二式用弧长、Minkowski 和该文式 (11)，球面速度为矩阵 Frobenius 速度除以 $\sqrt 2$。均方导数还给出 $\theta_h/h\to |B_{-x/2}^\circ Q(x,1)|/2$ 依概率。用 $\theta^2-\sin^2\theta\sim\theta^4/3$，对取到下极限的序列再取几乎处处收敛子列，Fatou 引理给出
\[
 \boxed{\begin{aligned}
 \liminf_{h\downarrow0}
  \frac{\chi(h^2x,h^3)-1+h^2G(x)}{h^4}
 &\ge \tfrac1{36}\mathbb E|Q(x,1)|^4
          -\tfrac13\sqrt{G(x)}(\sqrt G)''(x)\\
 &\ge G(x)^2/4-f_*(x)/3+G'(x)^2/(12G(x)).
 \end{aligned}}
 \tag{10}
\]
这里不需预设 $Q$ 的四阶矩有限。未知的是左端有无相应的上界。特别地，(4)、(6) 和 (8) 将剖面转移到了单个实标记概率的条件律，尚未将该条件律识别为题定函数。

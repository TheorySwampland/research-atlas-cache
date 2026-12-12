# 正向词的 Wold 分解与有界速度的算子束

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待独立复核。沿用 [快度过程](rapidity-process.md) 的 $\mathfrak m$、[辅助相位](tilt.md) 式 (1) 的 $V_A,D_A(y),K_{AB}$ 和 [正权条件矩](entropy.md) 式 (10)–(11)。内积第二槽线性。下面先给结论，再从切口换序证明共同本征向量关系，并用圆盘上的等距移位分解建立算子束。末节的低动量极限仍需识别具体剖面。

## 结论

取快度轴上的概率测度 $f$ 和实函数 $b\in L^\infty(f)$。可先读成有限个原子。写
\[
 P_\gamma=\int p_y\,d\gamma(y),\qquad F=P_f,\qquad G_b=P_{bf},\qquad
 c_b=\|b\|_{L^\infty(f)} .
\]
$F$ 在 $\mathfrak m$ 中的边缘为 $dp/(2\pi p^2)$。本篇的条件坐标 $p$ 表示 **$F$ 的值**。标签 $A=(\alpha,\beta)$ 满足 $\alpha>0$，置
\[
 X_A=1-Z_{\alpha,\beta},\qquad
 \lambda_A(bf)=\int\frac{b(y)}{D_A(y)}\,df(y),\qquad
 \lambda_A=\lambda_A(f)=\int\frac{df(y)}{\alpha^2+(\beta-y)^2}.
\]
存在 Hilbert 空间 $\mathscr D_f$、单位向量 $e$、向量 $w_A$ 及每个 $b$ 对应的自伴算子 $\mathsf A_b,\mathsf B_b$，其中 $\mathsf A_b$ 有界，$\mathsf B_b$ 可无界，使
\[
 \boxed{\begin{aligned}
 \mathbb E_{\mathfrak m}[e^{itG_b}\mid F=p]
    &=\langle e,e^{it(\mathsf B_b+p\mathsf A_b)}e\rangle,\\
 \|\mathsf A_b\|&\le c_b,\qquad
 \mathsf B_b e=0,\qquad
 \langle e,\mathsf A_b e\rangle=\int b\,df,\qquad
 \|\mathsf A_b e\|^2=\int b^2\,df .
 \end{aligned}}
 \tag{1}
\]
第一式取几乎处处版本，右端给所有实 $p$ 的连续延拓。对每个实 $p$，各 $b$ 的算子束 $\mathsf B_b+p\mathsf A_b$ 强对易，线性组合按酉群相乘理解。$b\mapsto\mathsf A_b$ 为实线性正映射，$\mathsf A_1=I$，其值彼此交换。存在等距嵌入 $J:L^2(f)\to\mathscr D_f$ 满足
\[
 J1=e,\qquad Jb=\mathsf A_b e,\qquad
 \mathsf A_b Jg=J(bg)\quad(g\in L^2(f)).
 \tag{2}
\]
只在此子空间断言它们是乘法算子。没有断言此子空间约化 $\mathsf B_b$。

两正向半群对应下列算子值 Herglotz 函数，定义域同为 $\operatorname{Dom}\mathsf B_b$，
\[
 \mathcal H_\pm(z)=\tfrac12(c_b z I\pm(\mathsf B_b+z\mathsf A_b)),
 \qquad \operatorname{Im}z>0 .
 \tag{3}
\]
其虚部为非负有界二次型，下半平面的预解式存在。整个束的群满足
\[
 \|e^{it(\mathsf B_b+z\mathsf A_b)}\|\le
       \exp(c_b |t|\,|\operatorname{Im}z|),\qquad z\in\mathbb C .
\]
固定 $t$ 时此为 $z$ 的算子范数整函数。

本征向量的精确公式为
\[
 \boxed{\begin{aligned}
 \langle w_A,w_C\rangle&=(\lambda_A+\lambda_C)K_{AC},&
 \langle w_A,e\rangle&=V_A\lambda_A,\\
 (\mathsf B_b-i\lambda_A\mathsf A_b)w_A
   &=-i\lambda_A(bf)w_A.&
 \end{aligned}}
 \tag{4}
\]
特别地 $w_A\in\operatorname{Dom}\mathsf B_b$。由此还有
\[
 \boxed{\begin{aligned}
 \langle w_A,\mathsf A_b w_C\rangle
   &=K_{AC}\,[\lambda_A(bf)+\lambda_C(bf)],\\
 \langle w_A,\mathsf B_b w_C\rangle
   &=iK_{AC}\,[\lambda_C\lambda_A(bf)-\lambda_A\lambda_C(bf)],\\
 \langle w_A,\mathsf A_b e\rangle&=V_A\lambda_A(bf).
 \end{aligned}}
 \tag{5}
\]
这些压缩公式尚未证明单标签向量张成整个空间。

## 正向词与切口本征向量

称有限个 $Z_{\alpha,\beta}$ 和 $e^{iP_\gamma}$ 的乘积为正向词 $W$，其中 $\gamma$ 为有限非负测度，允许空词。写
\[
 X_W=1-W,\quad
 \mathscr H_+=\overline{\operatorname{span}}\{X_W\}
 \subset L^2(\mathfrak m),\qquad
 m_A(W)=\int W\,d\mathbb P_A,\qquad
 d\mathbb P_A=V_A^{-1}|X_A|^2d\mathfrak m .
\]
各 $W$ 作为乘子保持 $\mathscr H_+$，因为 $W X_{W'}=X_{WW'}-X_W$。有
\[
 \begin{aligned}
 \|X_W\|^2
 &=\sum_{\text{正标签槽 }C}V_C+\sum_{\text{正权槽 }\gamma}\gamma(\mathbb R),\\
 m_A(W)&=\prod_C(1-K_{AC}/V_A)\,
             \exp\left(-\sum_\gamma\int D_A(y)^{-1}\,d\gamma(y)\right),\\
 \langle X_A,X_W\rangle&=V_A(1-m_A(W)),\\
 \langle X_A, W Y\rangle&=m_A(W)\langle X_A,Y\rangle,\qquad Y\in\mathscr H_+,\\
 \langle X_W, W Y\rangle&=0,\qquad
 \mathscr H_+\perp\overline{\mathscr H_+}^{\,\rm conj}.
 \end{aligned}
 \tag{6}
\]
最后的上标表示逐点复共轭。第二行只对正向词使用，未把含有正负幂的矩当作乘积。

先证仅含正标签的情形。在微观同切口列表 $C_1,\ldots,C_n$ 中，$(1-\prod_j U_{C_j})q$ 由 $(1-T)$ 作用在各槽二倍自旋的和上得到，每个槽以前缀变换嵌入，见 [载体共谱](cayley.md) 式 (2)–(5)。各槽独立且零均值，故上述和的平方范数是各 $v_{C_j}$ 之和，后续列表的自旋和与先前的和正交。于是微观谱中对 $d\rho_N$ 有第一行的相应公式，$V_C$ 换为 $v_{C_N}/N$，并有最后一行的正交等式。向极限传递时，用 $p_0$ 离零的紧集局部化。任一有限词满足 $|1-W|^2\le n\sum_j|1-Z_{C_j}|^2$，两端的误差由每个 $\mathbb P_{C_j}$ 的 Cauchy 边缘及微观对应边缘的弱收敛控制。交叉项用 Cauchy–Schwarz。共轭正交性也由 $\overline{X_W}=-\overline W X_W$ 得到。

对一对微观槽 $A,C$，让 $A$ 在表 $(A,C)$ 中移到末尾。交换后沿该槽的自旋对 $C$ 取偏迹是原 $A$ 自旋的实数倍 $r_A(C)$，因为共同旋转协变且单槽向量秩重数为一。由总自旋守恒，
\[
 v_A r_A(C)=\langle Q_A,U_C Q_A\rangle
   =v_A-\langle Q_A,Q_C\rangle .
\]
这里 $Q_A$ 与原列表的第二槽 $U_A Q_C$ 正交。若用逆门，偏迹系数相同，因为它是原压缩在归一迹内积中的伴随且标量为实。令 $A$ 沿表 $(A,C_1,\ldots,C_n)$ 依次移至末尾，每个相邻门只涉及 $A$ 和一个尚未碰过的槽。递次偏迹得到 $\langle Q_A,(\prod_j U_{C_j})Q_A\rangle=v_A\prod_j r_A(C_j)$；用原槽坐标时，最内层单门独有的槽先取迹，如 [正向矩](cayley.md) 式 (4) 的证明。由 [辅助相位](tilt.md) 式 (1)–(2) 的两槽极限，得到第二行。又由 $\langle Q_A,U_W Q_A\rangle=v_A-\langle Q_A,Q_W\rangle$，其中 $Q_W$ 是列表自旋和，此等式同样只用总自旋守恒及原列表正交性，得到第三行。用 $W X_{W'}=X_{WW'}-X_W$ 和 $m_A(WW')=m_A(W)m_A(W')$ 即得第四行。这一步允许 $Y$ 来自任意正向词的线性闭包。

对单原子正权用 [快度过程](rapidity-process.md) 式 (14) 在 $L^2(\mathfrak m)$ 逼近。乘积望远镜给任意有限个槽的逼近。对于紧支一般正权，用同质量离散测度作弱逼近。$X_W$ 中对应的单个增量由路径连续性逐点收敛，平方范数由 [波形分解](wave.md) 式 (6) 确定且不变，因而在 $L^2$ 中强收敛。确实有界增量先对有限测度集合上的测试通过支配收敛，结合范数有界给弱收敛。其余内积可用乘积望远镜传递，$m_A$ 用 $\mathbb P_A$ 的有界密度或有界收敛即可。

最后允许无紧支的有限正权。[波形分解](wave.md) 末节用 $h(\tau)$ 的绝对连续性和两端零值给出每条波形几乎处处有界，所以几乎每条 $p$ 轨道在整线上有界。正权截断到递增紧集，增量在 $L^2$ 中的差的平方等于所去质量，故可传极限。由 $\mathbb P_A$ 下 $F$ 的 Cauchy 律及 [波形分解](wave.md) 的可数覆盖，$\mathfrak m\{F=0\}=0$。式 (6) 第一行作用于 $e^{itF}$，再按 [波形分解](wave.md) 式 (6) 的 Fourier 反演证明，即得 $F$ 的所称边缘。

## 等距移位的纯部分

写 $U(t)=e^{itF}$，$t\ge0$。在 $\mathscr H_+$ 中取
\[
 \mathscr H_{\rm u}=\bigcap_{t\ge0}U(t)\mathscr H_+,\qquad
 \mathscr K=\mathscr H_+\ominus\mathscr H_{\rm u}.
\]
单位部分 $\mathscr H_{\rm u}$ 在 $U(t)$ 下取遍自身。令
\[
 V_\pm(t)=\exp(it(c_bF\pm G_b)/2)\quad(t\ge0).
\]
两者在 $\mathscr H_+$ 都是等距映射，互相交换并满足 $V_+(t)V_-(t)=U(c_bt)$。它们保持 $\mathscr H_{\rm u}$，因为与每个 $U(s)$ 交换。事实上它们都将该子空间映满，因为乘积已将其映满，两者的次序都可取。因此两者均保持 $\mathscr K$。又由 (6)，
\[
 X_A\in\mathscr K,\qquad X_{U(t)}\in\mathscr K\quad(t\ge0).
\]
前者因 $\langle X_A,U(t)Y\rangle=e^{-t\lambda_A}\langle X_A,Y\rangle$ 且 $\lambda_A>0$，后者因与 $U(t)\mathscr H_+$ 正交。

用 Cayley 乘子
\[
 C=\frac{F-i}{F+i}=1-2\int_0^\infty e^{-t}U(t)\,dt
\]
在 $\mathscr K$ 上做离散 Wold 分解。它是等距映射且无单位部分。确实 $\bigcap_{n\ge0}C^n\mathscr K$ 被 $C$ 映满，因此作为整个 $L^2(\mathfrak m)$ 中的子空间对 $C$ 约化，也对 $C$ 的有界 Borel 函数约化。这些函数包括任意实 $t$ 的 $e^{itF}$，故该交集包含于 $\mathscr H_{\rm u}$，只能为零。于是
\[
 \mathscr D_f=\mathscr K\ominus C\mathscr K,\qquad
 \mathscr K=\bigoplus_{n\ge0}C^n\mathscr D_f,\qquad
 \widehat{\mathscr K}=\bigoplus_{n\in\mathbb Z} C^n\mathscr D_f\subset L^2(\mathfrak m).
\]
直和由逐次取差及交集为零得到。$\widehat{\mathscr K}$ 对 $C$ 约化，并且对 $V_\pm(t)$ 也约化。正向保持来自与 $C$ 交换及保持 $\mathscr K$，逆向保持来自 $V_\pm(t)^{-1}=U(-c_bt)V_\mp(t)$。因此各实 $t$ 的 $e^{itG_b}$ 也保持此空间。

单位槽向量取
\[
 e=\frac{\sqrt2 F}{F+i}
   =\sqrt2\int_0^\infty e^{-t}(1-e^{itF})dt\in\mathscr K .
\]
由 $F$ 的边缘知 $\|e\|=1$。又 $C^{-1}e=\bar e$ 与 $\mathscr H_+$ 正交，故 $e\in\mathscr D_f$。

把 $C^n d$ 映到单位圆上的 $\zeta^n d$，$d\in\mathscr D_f$，得到 $\widehat{\mathscr K}$ 的圆周 $L^2$ 表示，$\mathscr K$ 对应向量值 Hardy 空间。再改到上半平面，映射具体为
\[
 C^n d\longmapsto
 \frac{\sqrt2}{p+i}\left(\frac{p-i}{p+i}\right)^n d,
 \qquad L^2\big(\mathbb R,dp/(2\pi);\mathscr D_f\big).
 \tag{7}
\]
换元的 Jacobian 恰给这个等距因子。$F$ 的有界函数成为相应的标量乘子。由 $e$ 的定义，
\[
 1-e^{itF}\longmapsto\frac{1-e^{itp}}{p}e .
 \tag{8}
\]
这里只用 $t\ge0$ 时左边属于 $\mathscr K$，其余实 $t$ 可用 $\widehat{\mathscr K}$。

## 解析乘子与线性算子束

固定 $b$，简写 $c=c_b$，$S_t=e^{itG_b}$。若 $c=0$ 结论显然，以下设 $c>0$。在 (7) 中，$S_t$ 是酉算子值的乘子 $M_t(p)$，原因是它与 $C$ 的所有谱投影交换。这里可取可分 Hilbert 空间。由 (1) 中 $K_{AC}$ 的连续性（见 [辅助相位](tilt.md)）、路径连续性和上述正权逼近，正向词可用可数稠密族逼近。乘子表示也可直接在圆周坐标验证，对常向量作用后与任意标量指标函数交换，用可数稠密族和逆算子即得几乎处处的酉矩阵值。

对任意实 $t$，$U(c|t|)S_t$ 在 $\mathscr K$ 上都是等距乘子，因为它是 $V_+(2t)$ 或 $V_-(-2t)$。所以
\[
 e^{ic|t|p}M_t(p)
\]
是上半平面解析收缩乘子的边界值。具体地，先在圆盘对每个常向量作用，它的像只有非负 Fourier 系数。对多项式向量的作用由与 $\zeta$ 交换确定，因而在圆盘内为同一解析函数乘法。点值泛函的伴随把一个槽向量送到标量再生核乘该向量，作用乘子伴随后变为同一再生核乘点值矩阵的伴随，故点值矩阵范数至多一。用 (7) 的共形换元，标量因子不改变乘子。

去掉指数因子即得上半平面的 $M_t(z)$。在下半平面取 $M_{-t}(\bar z)^*$。两侧边界值相同，且局部一致有界，故接成整函数，满足
\[
 \boxed{\|M_t(z)\|\le e^{c|t|\,|\operatorname{Im}z|}.}
 \tag{9}
\]
为核实接合，任取矩阵元，回到 Cayley 圆周上避开 $\zeta=1$ 的小弧。两侧沿半径在弧上 $L^2$ 趋于同一边界值，这由单侧的非负 Fourier 级数及光滑标量因子即可得到。沿两侧积分时小弧的边界项抵消，故由 Morera 定理可跨弧延拓。矩阵元整性和局部一致界用 Cauchy 公式给算子范数整性。

在实轴上，乘法关系先几乎处处成立，再由连续性处处成立。因此 $M_t(p)$ 对每个实 $p$ 都是酉群，且 $M_{t+s}(z)=M_t(z)M_s(z)$ 在整个复平面成立。对固定的 $z$，这是强连续群。先在 $z=i$ 检查，解析收缩乘子作用于圆盘常向量后在原点取值，由 $U(c|t|)S_t$ 在 $\mathscr K$ 上强连续得到 $M_t(i)d\to d$。再用半径 $1/(c|t|)$ 的 Cauchy 估计，由 (9) 得
\[
 \|M_t^{(j)}(z)\|
 \le e\,j!\,(c|t|)^j e^{c|t|\,|\operatorname{Im}z|},\qquad j=1,2 .
 \tag{10}
\]
于是任意固定 $z$ 与 $i$ 的差在 $t\to0$ 时为 $O_z(|t|)$。上标表示对 $z$ 求导。

对实 $p$ 写 $M_t(p)=e^{itL(p)}$，$L(p)$ 自伴，$\mathsf B_b=L(0)$。由 (10)，$\|M_t(p)-M_t(0)\|\le ec|t||p|$，故 $L(p)$ 的定义域与 $\mathsf B_b$ 相同。这里用到自伴算子的谱判据，即 $d$ 属于定义域当且仅当 $\|(e^{itL}-I)d/t\|$ 在 $t\to0$ 有界，逆向由谱积分及 Fatou 引理得到。差 $L(1)-L(0)$ 在共同定义域上有界对称，记其有界延拓为 $\mathsf A_b$。对任意固定复 $z$，(10) 二阶估计给
\[
 M_t(z)=M_t(0)+z[M_t(1)-M_t(0)]+O_z(t^2).
\]
除以 $it$ 取相应的生成元差，即得 $L(p)=\mathsf B_b+p\mathsf A_b$。同一范数比较说明 $M_t(z)$ 的强导数定义域也是 $\operatorname{Dom}\mathsf B_b$，因为与 $M_t(0)$ 之差的商在该稠密域强收敛并且一致有界，故在全空间强收敛。于是 $M_t(z)$ 的生成元为 $i(\mathsf B_b+z\mathsf A_b)$。

最后在 $z=i$ 处对 $\|M_t(i)d\|^2$ 于零时刻求导，$d\in\operatorname{Dom}\mathsf B_b$。导数为 $-2\langle d,\mathsf A_b d\rangle$，由 (9) 左右两侧的不等式得到 $\|\mathsf A_b\|\le c$。这证明了 (3) 的非负虚部。对 $\operatorname{Im}w<0$，$\mathcal H_\pm(z)-w$ 的下界为 $|\operatorname{Im}w|$，其伴随有同一下界，故有逆，范数至多 $|\operatorname{Im}w|^{-1}$。有界扰动的预解式恒等式给该逆对 $z$ 的解析性。

## 槽向量和条件律

取物理槽向量 $e=\sqrt2 F/(F+i)$。在 $\mathfrak m$ 下对 $F$ 条件化，并和 (7) 中 $e$ 的像比较，对任意有界的 $F$ 的函数作测试，得到 (1) 第一式。两边共同边缘权为 $dp/(\pi(1+p^2))$。可先对有理 $t$ 取共同版本，再用强连续性。对紧支 $f$，由 [条件矩](entropy.md) 式 (11)，条件一、二阶矩为
\[
 p\int b\,df,\qquad p^2\int b^2\,df .
 \tag{11}
\]
所以 $\|(M_t(p)-I)e\|^2\le t^2p^2\int b^2df$，先几乎处处，再由连续性处处成立。取 $p=0$ 得 $\mathsf B_b e=0$。此时 $e$ 在每个 $L(p)$ 的定义域，用任一满足 (11) 的非零 $p$ 得 (1) 的其余两式。

说明 (11) 可延伸到非紧支概率 $f$。将 $f$ 限制于 $[-n,n]$，不重新归一，记 $F_n,G_{b,n}$ 为相应积分。对任意非负紧支连续测试 $h$，Fatou 引理和 [条件矩](entropy.md) 式 (10) 给
\[
 \int G_b^2 h(F)d\mathfrak m\le(2\pi)^{-1}\left(\int b^2df\right)\int h.
\]
等号可按该文式 (12)–(13) 直接验证。具体地，$f$ 和 $bf$ 的高振幅联合边缘仍可用该文式 (7)。以任意 $L>0$ 记去尾误差，则
\[
 L\,\mathfrak m\{|F-F_n|+|G_b-G_{b,n}|>\epsilon L\}
 \le C_b f(\mathbb R\setminus[-n,n])/\epsilon
\]
由有限正权边缘及 $b$ 的正负分解得到。对支撑离开原点的紧支连续测试，若至少一个测试值非零，原向量或截断向量的模有固定正下界，这个集合在乘 $L$ 后的测度一致有界。因此可先固定 $\epsilon$ 令 $n$ 大，再用一致连续性令 $\epsilon$ 趋零。该文式 (7) 的高振幅射线积分也由截断直接收敛。正锥消去仍只涉及有限正权，故该文式 (12)–(13) 的证明原样给上式等号。极化后即为 (11)。

固定实 $p$，由原乘子关系和解析延拓，
\[
 M^{a b+d b'}_t(p)=M^{b}_{at}(p)M^{b'}_{dt}(p)
               =M^{b'}_{dt}(p)M^{b}_{at}(p),\qquad a,d\in\mathbb R .
\]
这里用上标标记函数方向。于是相应生成元强对易。令 $p\to+\infty$ 且以 $t/p$ 代 $t$，则
\[
 M^b_{t/p}(p)\longrightarrow e^{it\mathsf A_b}
 \quad\text{强收敛}.
\]
例如，对 $\mathsf B_b/p+\mathsf A_b$ 用有界扰动的 Duhamel 级数，$e^{is\mathsf B_b/p}\to I$ 强收敛，各阶由指数级数控制即可。故 $\mathsf A_b$ 实线性且彼此交换。$\mathsf A_1=I$ 由 $G_1=F$ 得出，正性由 $\|\mathsf A_b\|\le\|b\|_\infty$ 作用到 $0\le b\le1$ 的 $1-b$ 得出。

由 (1) 及极化，$b\mapsto\mathsf A_b e$ 等距延拓到 $J:L^2(f)\to\mathscr D_f$，复值部分用交换性得到实函数间的内积为实。对指标函数 $b$，$\mathsf A_b-\mathsf A_b^2\ge0$，在 $e$ 上期望为零，故 $\mathsf A_b^2 e=\mathsf A_b e$。不交指标函数 $b,b'$ 的乘积算子 $\mathsf A_b\mathsf A_{b'}$ 非负，期望为零，也湮灭 $e$。先用简单函数，再用有界函数的一致逼近和 $L^2$ 稠密性，即得 (2)。

## 共同本征向量的槽坐标

式 (6) 给出 $U(t)^*X_A=e^{-t\lambda_A}X_A$，伴随取在 $\mathscr K$。对 $t$ 作 Laplace 平均，得到
\[
 C^*X_A=\frac{\lambda_A-1}{\lambda_A+1}X_A .
\]
所以在圆盘模型中 $X_A$ 的非负 Fourier 系数是以 $(\lambda_A-1)/(\lambda_A+1)$ 为公比的向量几何列。换成 (7) 恰有某个唯一的 $w_A\in\mathscr D_f$ 使
\[
 \boxed{\displaystyle X_A\longmapsto\frac{w_A}{p+i\lambda_A}.}
 \tag{12}
\]
用 $dp/(2\pi)$ 积分两这样的内积，标量因子为 $(\lambda_A+\lambda_C)^{-1}$。再用 (8)，相应标量积分为
\[
 \int_{\mathbb R}
 \frac{1-e^{itp}}{p(p-i\lambda_A)}\,\frac{dp}{2\pi}
 =\frac{1-e^{-t\lambda_A}}{\lambda_A}\qquad (t\ge0).
\]
可将 $(1-e^{itp})/p$ 写成 $-i\int_0^t e^{isp}ds$ 后作 Plancherel 计算。与 (6) 比较得到 (4) 第一行。

对 $V_+(t)$，(6) 还给出伴随本征值 $\exp[-t(c_b\lambda_A+\lambda_A(bf))/2]$。因为 (12) 是点 $i\lambda_A$ 的标量再生核乘槽向量（差一个公共常数），在该点对解析乘子取值后有
\[
 \left(e^{it\mathcal H_+(i\lambda_A)}\right)^*w_A
 = e^{-t(c_b\lambda_A+\lambda_A(bf))/2} w_A .
\]
在零时刻取右导数。也可先与 $\operatorname{Dom}\mathsf B_b$ 内任意测试向量配对，在前向群一侧求导，再用自伴性的定义。由此 $w_A\in\operatorname{Dom}\mathsf B_b$，且
\[
 \mathsf B_b w_A=i(\lambda_A\mathsf A_b-\lambda_A(bf))w_A .
\]
这证明 (4)。将 $\langle w_A,\mathsf B_b w_C\rangle$ 中的自伴算子分别作用到两侧，结合 (4) 的内积即得 (5) 前两行。用 $\mathsf B_b e=0$ 同理得第三行。

例如只取 $f=\delta_0$，则 $\lambda_A=1/D_A(0)$。所有 $\lambda_A$ 相同的标签给出一个半圆。此处 (4) 同时允许不同半圆间的 Gram 计算，不能将不同的 $\lambda_A$ 先视为同一个再生核。

## 两个原子与极限剖面

取
\[
 f=\tfrac12(\delta_0+\delta_1),\qquad
 b(0)=1,\ b(1)=-1,\qquad
 F=(p_0+p_1)/2,\qquad G_b=(p_0-p_1)/2 .
\]
简记 $\mathsf A=\mathsf A_b$，$\mathsf B=\mathsf B_b$。此时
\[
 \|\mathsf A\|\le1,\qquad \langle e,\mathsf A e\rangle=0,\qquad
 \mathsf A^2 e=e,\qquad \mathsf B e=0 .
\]
对实 $t$、$\chi\in C_c(\mathbb R)$，有
\[
 \boxed{\displaystyle
 \lim_{\delta\downarrow0}
  \int \chi(p)\,
  \big\langle e,e^{it\delta^{-3}(\mathsf B+\delta^2 p\mathsf A)}e\big\rangle
                  \frac{dp}{2\pi}
 =\int\chi(p)\mathcal F(p|t|^{2/3})\,\frac{dp}{2\pi}.}
 \tag{13}
\]
$\mathcal F$ 为 [时间极限](limit.md) 的实际极限乘子。这里先断言动量包收敛。

为证 (13)，用 [膨胀律](rapidity-process.md) 式 (13)，记
\[
 F_\delta=(p_0+p_\delta)/2,\qquad
 G_\delta=(p_0-p_\delta)/(2\delta).
\]
则 $F\circ\mathcal D_\delta=\delta^2 F_\delta$，$G_b\circ\mathcal D_\delta=\delta^3G_\delta$，$(\mathcal D_\delta)_*\mathfrak m=\delta^2\mathfrak m$。所以 (13) 左侧取极限前等于
\[
 \int F_\delta^2\chi(F_\delta)e^{itG_\delta}d\mathfrak m .
\]
由 [轨道导数](path.md) 式 (1)，$F_\delta\to p_0$、$G_\delta\to\Omega$ 几乎处处。在 $\chi$ 支撑离零时，由该文式 (2) 以有限测度的集合 $\{\sup_{y\in[0,1]}|p_y|\ge a\}$ 作支配，其中 $a>0$ 充分小。一般 $\chi$ 用 $F_\delta$ 的共同边缘 $dp/(2\pi p^2)$ 舍去零点邻域。再用 [时间极限](limit.md) 的条件律即得 (13)。

同样可取任意紧支概率 $f$ 和有界实方向 $b$，只须有
$\int b\,df=0$、$-2\int yb(y)\,df(y)=1$。这时用 $F_\delta=\int p_{\delta y}\,df(y)$ 和 $G_\delta=\delta^{-1}\int b(y)p_{\delta y}\,df(y)$，固定路径在零点可微已足够，因为 $y$ 的取值有界。缩放和支配收敛证明不变。

式 (13) 把识别问题转成具体线性算子束在小动量和长时间下的压缩。式 (4)–(5) 只给出一族向量的矩阵元，本篇没有用它们假设任何谱完备性，也未证明该压缩等于题定函数。

## 大动量下的投影性质

式 (2) 还有一个不需要谱完备性的加强。令 $\mathscr D_{\rm m}$ 为 $e$ 和所有 $w_A$ 在全体 $\mathsf A_b$ 的多项式作用下生成的闭子空间。则
\[
 \boxed{\displaystyle
 \mathsf A_b\mathsf A_{b'}=\mathsf A_{bb'}
      \quad\text{在 }\mathscr D_{\rm m}\text{ 上}.}
 \tag{14}
\]
换言之，每个指标函数在这个子空间上给出正交投影。仍未给出 $\mathsf B_b$ 对它的约化性。

具体地，固定有限个实方向 $b_1,\ldots,b_n$，用 $L_j(p)=\mathsf B_{b_j}+p\mathsf A_{b_j}$，记 $\nu_{v,p}$ 为这组强对易算子在槽向量 $v$ 上的联合谱测度。由 (12)，
\[
 \mathbb E_{\mathfrak m}\left[
 |X_A|^2\,h(G_{b_1},\ldots,G_{b_n})\mid F=p\right]
 =\frac{p^2}{p^2+\lambda_A^2}\int h\,d\nu_{w_A,p} .
\]
先取指数测试并乘 $F$ 的有界测试即可验证，再用可数决定族。因此由 $|X_A|\le2$ 和 (1) 有
\[
 \nu_{w_A,p}\le4(1+\lambda_A^2/p^2)\,\nu_{e,p}
 \quad\text{对几乎所有 }p\ne0 .
 \tag{15}
\]
沿该满测集令 $p\to+\infty$，把双方谱变量除以 $p$。由 (11) 后的酉群强收敛及联合特征函数，得 $\mathsf A_{b_j}$ 在 $w_A$ 上的联合谱测度由它们在 $e$ 上的四倍控制。取 $b,b',bb'$ 三个方向，(2) 在 $e$ 上给出 (14)，故也在 $w_A$ 上成立。由交换性延伸到所称的整个子空间。

这还确定了 $\mathscr D_{\rm m}$ 的内积模型。对 $v_1,v_2\in\{e\}\cup\{w_A\}$，置
\[
 \begin{aligned}
 k_y(e,e)&=1,\\
 k_y(w_A,e)=k_y(e,w_A)&=V_A/D_A(y),\\
 k_y(w_A,w_C)&=K_{AC}\,[D_A(y)^{-1}+D_C(y)^{-1}].
 \end{aligned}
\]
这些核逐点半正定，因为它们就是取 $f=\delta_y$ 时的 (4)。于是对有界实函数 $b,b'$，
\[
 \langle\mathsf A_b v_1,\mathsf A_{b'} v_2\rangle
   =\int b(y)b'(y) k_y(v_1,v_2)\,df(y),
 \tag{16}
\]
直接由 (5)、(14) 得到。复系数的线性组合按内积约定延伸。此表示也给出指标函数投影的可数可加性，先在生成向量上用支配收敛，再用投影的范数界及稠密性。

在两个原子的例子中，$\mathsf A^2=I$ 于 $\mathscr D_{\rm m}$。写 $P_\pm=(I\pm\mathsf A)/2$ 为此处的两个投影。于是
\[
 \mathsf B w_A
 =i D_A(1)^{-1} P_+ w_A-iD_A(0)^{-1}P_- w_A .
 \tag{17}
\]
这一式使用 $w_A$ 本身在 $\mathsf B$ 的定义域中，并没有把两个分量分别放入定义域。

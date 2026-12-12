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
这里 $Q_A$ 与原列表的第二槽 $U_A Q_C$ 正交。若用逆门，偏迹系数相同，因为它是原压缩在归一迹内积中的伴随且标量为实。令 $A$ 沿表 $(A,C_1,\ldots,C_n)$ 依次移至末尾，每个相邻门只涉及 $A$ 和一个尚未碰过的槽。递次偏迹得到 $\langle Q_A,(\prod_j U_{C_j})Q_A\rangle=v_A\prod_j r_A(C_j)$。用原槽坐标时，最内层单门独有的槽先取迹，如 [正向矩](cayley.md) 式 (4) 的证明。由 [辅助相位](tilt.md) 式 (1)–(2) 的两槽极限，得到第二行。又由 $\langle Q_A,U_W Q_A\rangle=v_A-\langle Q_A,Q_W\rangle$，其中 $Q_W$ 是列表自旋和，此等式同样只用总自旋守恒及原列表正交性，得到第三行。用 $W X_{W'}=X_{WW'}-X_W$ 和 $m_A(WW')=m_A(W)m_A(W')$ 即得第四行。这一步允许 $Y$ 来自任意正向词的线性闭包。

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

固定 $b$，简写 $c=c_b$，$S_t=e^{itG_b}$。若 $c=0$ 结论显然，以下设 $c>0$。在 (7) 中，$S_t$ 是酉算子值的乘子 $M_t(p)$，原因是它与 $C$ 的所有谱投影交换。这里可取可分 Hilbert 空间。由 [辅助相位](tilt.md) 式 (1) 中 $K_{AC}$ 的连续性、路径连续性和上述正权逼近，正向词可用可数稠密族逼近。乘子表示也可直接在圆周坐标验证，对常向量作用后与任意标量指标函数交换，用可数稠密族和逆算子即得几乎处处的酉矩阵值。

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

## 算子束极限的局部一致性

最后将 (13) 加强为不取动量包的结论。仍取两个原子，或该式后所述满足
$\int b\,df=0$、$-2\int yb(y)df(y)=1$ 的紧支概率及有界方向。设
\[
 H_\delta(t,p)=
 \langle e,e^{it\delta^{-3}(\mathsf B_b+\delta^2p\mathsf A_b)}e\rangle .
\]
对任意固定 $T,K>0$ 有
\[
 \boxed{\displaystyle
 \sup_{|t|\le T,\ |p|\le K}
 |H_\delta(t,p)-\mathcal F(p|t|^{2/3})|
 \le C_{T,K,f,b}\delta^{1/744}
 \qquad (0<\delta<1).}
 \tag{18}
\]
这是两种极限表示之间的误差，未给出量子链的时间收敛率。

先证明一个轨道增量界。记 $s=9/8$，$\kappa=1/248$，取任一 $\chi\in C_c^\infty(\mathbb R\setminus\{0\})$。这一段写 $p_0$ 表示原快度零处的值，不用它表示一般的 $F$。有
\[
 \|\chi(p_y)\Omega_y-\chi(p_0)\Omega\|_{L^s(\mathfrak m)}
 \le C_\chi |y|^\kappa\qquad (0<|y|\le1).
 \tag{19}
\]
事实上，用 [时间极限](limit.md) 式 (4)–(5) 的 $L(\xi)$ 分别逼近两端频率，在 $\chi$ 支撑上 $p^2$ 权可除掉，代价至多 $C_\chi\xi^{1/62}$。对 $L(\xi)$ 的快度增量用 [快度过程](rapidity-process.md) 式 (15) 证明中的正标签 $L^2$ 界，乘 $\chi(p_y)$ 后用其支撑的 $\mathfrak m$ 测度有限降到 $L^s$，得
$C_\chi\xi^{-3}|y|\sqrt{\log(e+\xi/|y|)}$。另一项来自截断函数自身的增量，利用 $\|L(\xi)\|_\infty\le C\xi^{-3}$ 和 [轨道导数](path.md) 式 (1) 得
\[
 \|\chi(p_y)-\chi(p_0)\|_{L^s(\mathfrak m)}
 \le 2|y|\,\|\chi'(p_0)\Omega\|_{L^s(\mathfrak m)}
 \le C_\chi |y| .
\]
取 $\xi=|y|^{1/4}$ 即得 (19)，$|y|$ 离开零点时直接用有界的 $L^s$ 范数。

选 $l\in C_c^\infty(\mathbb R\setminus\{0\})$，在 $1/2\le |p|\le 5/2$ 上等于 $p$。对 $\chi=l'$ 用 (19)，再按路径积分，得
\[
 \begin{aligned}
 \left\|\sup_{|y|\le d}
 |l(p_y)-l(p_0)+2y l'(p_0)\Omega|\right\|_{L^s(\mathfrak m)}
 &\le C d^{1+\kappa},\\
 \left\|\sup_{|y|\le d}|l(p_y)-l(p_0)|\right\|_{L^s(\mathfrak m)}
 &\le C d ,
 \end{aligned}
 \qquad 0<d\le1.
 \tag{20}
\]
这里的上确界由连续版本定义，先对绝对导数积分再用 Minkowski 即可。若 $1\le|p_0|\le2$ 且路径在 $[-d,d]$ 走出上述恒等区，第二行中的上确界至少为 $1/2$，故此类样本的测度为 $O(d^s)$。

现在按 $p_0=x$ 条件化。由膨胀不变性，归一化路径
\[
 R(u)=p_{u/\sqrt{|x|}}/|x|
\]
的条件律仅依赖 $\operatorname{sgn} x$。确实，膨胀保持 $R$，任一有界连续路径测试的条件均值在 $\log|x|$ 坐标下对每个平移几乎处处不变，故几乎处处为常数。取连续路径空间上的可数决定族即可，两个符号的分布分别记为 $\mathbb Q_\pm$。由 [轨道导数](path.md) 知 $R'(0)$ 存在几乎处处。对 (20) 取 $1\le |x|\le2$ 的两段，代入 $y=u/\sqrt{|x|}$。在未走出恒等区的样本上，$R$ 的一阶余项是第一行中相应的余项除以 $|x|$。走出恒等区的样本用截断一控制。每段的 $x$ 边缘质量为固定正数，故
\[
 \mathbb E_{\mathbb Q_\pm}
 \min\left(1,\frac{\sup_{|u|\le d}|R(u)-R(0)-uR'(0)|}{d}\right)
 \le C d^\kappa .
 \tag{21}
\]

令 $\bar y=\int y\,df(y)$，将 (13) 证明中的 $F_\delta,G_\delta$ 换为
\[
 F_\delta=\int p_{\delta(y-\bar y)}df(y),\qquad
 G_\delta=\delta^{-1}\int b(y)p_{\delta(y-\bar y)}df(y).
\]
平移不变性使这一步保持两个坐标的联合律。由 (1) 和膨胀律，$H_\delta(t,p)$ 仍是给定 $F_\delta=p$ 时 $e^{it G_\delta}$ 的条件均值。两个坐标的展开中，第一式的一阶项与第二式的常数项恰好消失，第二式的一阶项给出 $\Omega$。在 (21) 取 $d=C_{K,f}\delta$ 覆盖所有归一化参数，得到
\[
 \underset{0<|x|\le K+1}{\operatorname{ess\,sup}}\,
 \mathbb E_{\mathfrak m}\left[
 \min\left(1,\delta^{-1}|F_\delta-p_0|+|G_\delta-\Omega|\right)
 \,\middle|\,p_0=x\right]\le C_{K,f,b}\delta^\kappa .
 \tag{22}
\]
这里归一化路径乘回 $|x|$，仅用其上界，因而常数不会在 $x\to0$ 发散。

由 (10) 得 $H_\delta$ 关于 $p$ 的 Lipschitz 常数至多 $C_T/\delta$，零点值为一。极限乘子在相同紧集上有与 $\delta$ 无关的 Lipschitz 常数，因为 $\int|v|d\mathcal L_*<\infty$。置 $\epsilon=\delta^{\kappa/3}$。当 $|p|\le2\epsilon\delta$，直接与零点比较即得 (18)。其余情况取以 $p$ 为中心、半径 $\epsilon\delta$ 的区间 $I$，在 $I$ 上 $dx/(2\pi x^2)$ 的密度上下界之比至多九。写
\[
 E=\{p_0\in I\},\qquad E'=\{F_\delta\in I\}.
\]
两边缘完全相同，故 $\mathfrak m(E)=\mathfrak m(E')\in(0,\infty)$，且
\[
 \frac{\mathfrak m(E\triangle E')}{\mathfrak m(E)}
 =2\frac{\mathfrak m(E\setminus E')}{\mathfrak m(E)}
 \le C\left(\epsilon+\frac{\delta^\kappa}{\epsilon^2}\right).
\]
在 $I$ 的两个端点各留 $\epsilon^2\delta$ 宽的边缘，所占比例至多 $C\epsilon$。其余部分若离开 $I$，由 (22) 及 Markov 不等式得右侧第二项。

因此 $H_\delta$ 在这个边缘测度下的区间平均可先从 $E'$ 改到 $E$，再由 (22) 将 $e^{itG_\delta}$ 换成 $e^{it\Omega}$，共付 $O_T(\epsilon)$。所得结果为极限乘子的同一区间平均。用两侧 Lipschitz 界把平均换成点值再付 $O_T(\epsilon)$，得到 (18)。

## 除以动量平方后的极限

还可在零动量取得更强的比较。这一步额外使用 [方差与谱常数](variance.md) 的带权比较和临界尾上界。保留 (18) 的假设，以下用
\[
 \begin{aligned}
 u_b&=\mathsf A_b e,\qquad \theta=1/72000,\\
 V_\delta(t,p)&=\frac{2(1-\operatorname{Re}H_\delta(t,p))}{p^2},&
 V(t,p)&=\frac{2(1-\mathcal F(p|t|^{2/3}))}{p^2}.
 \end{aligned}
\]
在 $p=0$ 用连续延拓，特别地 $V(t,0)=D_*|t|^{4/3}$。则
\[
 \boxed{\displaystyle
 \sup_{|t|\le T,\ p\in\mathbb R}
 |V_\delta(t,p)-V(t,p)|\le C_{T,f,b}\delta^\theta
 \qquad(0<\delta<1).}
 \tag{23}
\]
而且 $V(t,\cdot)$ 对 $|t|\le T$ 一致为 $\theta$ 阶 Hölder 连续。故有
\[
 \boxed{\displaystyle
 \mathcal F(p)=1-\tfrac12 D_* p^2+O(|p|^{2+\theta})\quad(p\to0).}
 \tag{24}
\]
(23) 仍只涉及算子束和极限剖面的比较，(24) 也未对微观有符号空间核的更高矩作断言。

### 频率截断和移出区间的代价

先列两项对原始条件坐标 $p_0=x$ 的控制。常数不依赖 $x$。按 [方差与谱常数](variance.md) 式 (3) 和 [时间极限](limit.md) 的齐次条件律，对每个 $M>0$，
\[
 \Pr\{|\Omega|>M\mid p_0=x\}\le Cx^2 M^{-4/3}.
\]
再令 $\gamma=1/300$，$L_\xi^{\rm r}=\operatorname{Re}L(\xi)$，$0<\xi<1$。由 [方差与谱常数](variance.md) 式 (5) 得
\[
 \mathbb E_{\mathfrak m}\big[\min(1,|\Omega-L_\xi^{\rm r}|^2)
                         \mid p_0=x\big]\le C x^2\xi^{4\gamma}.
 \tag{25}
\]
具体地，在该式取 $k=x/N$、$b=\lceil\xi\sqrt N\rceil$，先平方，再对 $t\in[0,1]$ 和 $x$ 的任意非负紧支连续权积分。由 [时间极限](limit.md) 中固定正标签和物理时间的联合收敛，左侧变为两个极限指数之差的平方积分。用 $1-\operatorname{sinc}v\asymp\min(1,v^2)$ 及任意动量测试即得 (25)。因此条件式对几乎处处的 $x$ 成立，常数在各紧集相同。只需对固定 $\xi$ 逐次积分。

对任意有限区间 $J$，按 $dx/(2\pi x^2)$ 积分，由上述两项及尾积分公式，
\[
 \begin{aligned}
 \int_{\{p_0\in J\}} |\Omega|\mathbf1_{\{|\Omega|>M\}}d\mathfrak m
 &\le C|J| M^{-1/3},\\
 \int_{\{p_0\in J\}}\min(1,|\Omega|^2)d\mathfrak m
 &\le C|J|,\\
 \int_{\{p_0\in J\}}\min(1,|\Omega-L_\xi^{\rm r}|^2)d\mathfrak m
 &\le C|J|\xi^{4\gamma}.
 \end{aligned}
 \tag{26}
\]
这些都是可积量，即使 $0\in J$。由快度平移，对 $p_v,\Omega_v,L_\xi^{\rm r}\circ\mathcal S_v$ 也成立。

取 $l\ge1$ 使 $|y-\bar y|\le l$ 于 $f$ 的支撑上，仍用 (22) 前的中心化 $F_\delta,G_\delta$。任取 $z\in\mathbb R$、$R\ge1$，置
\[
 I=[z-\delta,z+\delta],\quad
 I_R=[z-(1+R)\delta,z+(1+R)\delta],\qquad
 E_R=\{p_v\in I_R\ \text{对所有 }|v|\le l\delta\}.
\]
若 $p_0$ 或 $F_\delta$ 属于 $I$，则连续路径在此窗口内至少碰到 $I$，因为 $F_\delta$ 是路径值的概率平均。再若 $E_R$ 失败，路径在 $I_R$ 中至少积累 $R\delta$ 的变差。$|p'_v|=2|\Omega_v|$ 中 $|\Omega_v|\le R/(8l)$ 的部分最多贡献 $R\delta/2$。由 (26) 第一行，
\[
 \mathfrak m\big((\{p_0\in I\}\cup\{F_\delta\in I\})\setminus E_R\big)
 \le\frac4{R\delta}\int_{-l\delta}^{l\delta}\!
     \int_{\{p_v\in I_R\}}|\Omega_v|\mathbf1_{\{|\Omega_v|>R/(8l)\}}
                  d\mathfrak m\,dv
 \le C_l\delta R^{-1/3}.
 \tag{27}
\]
这里没有除以 $\mathfrak m\{p_0\in I\}$。

### 窗口内的平方误差

令 $T_M$ 将实数截到 $[-M,M]$，$M\ge1$。在 $E_R$ 内，对所有 $|v|\le l\delta$，
\[
 \frac1\delta\int_{E_R}|T_M(\Omega_v)-T_M(\Omega)|^2d\mathfrak m
 \le C_l M^2
 \left[R\xi^{4\gamma}+\delta\xi^{-6}\log(e+\xi/\delta)\right].
 \tag{28}
\]
在两个端点将截断频率换成截断的 $L_\xi^{\rm r}$，各自用
$|T_M(x)-T_M(y)|^2\le4M^2\min(1,|x-y|^2)$
及 (26) 最后一行。两截断正标签近似之间，去掉截断和 $E_R$，用 [快度过程](rapidity-process.md) 式 (15) 证明中的正标签增量界及 [时间极限](limit.md) 式 (4) 的系数 $O(\xi^{-3})$，即得余项。未截断的两个尾部则有
\[
 \frac1\delta\int_{E_R}
     (|\Omega_v-T_M(\Omega_v)|+|\Omega-T_M(\Omega)|)\,d\mathfrak m
 \le C_l R M^{-1/3}.
\]
由路径积分、中心化与两个方向矩条件，
\[
 D_\delta:=\frac{|F_\delta-p_0|}{\delta}+|G_\delta-\Omega|
 \le\frac{C_b}{\delta}\int_{-l\delta}^{l\delta}|\Omega_v-\Omega|dv .
\]
对截断差用 Cauchy–Schwarz，对尾部用 $\min(1,x)^2\le x$（$x\ge0$）。由此
\[
 \frac1\delta\int_{E_R}\min(1,D_\delta)^2d\mathfrak m
 \le C_{f,b}\left[
 M^2 R\xi^{4\gamma}+ M^2\delta\xi^{-6}\log(e+\xi/\delta)+ R M^{-1/3}
 \right].
 \tag{29}
\]
取 $R=\delta^{-3\theta}$、$M=\delta^{-30\theta}$、$\xi=\delta^{1/8}$。第一项为 $\delta^{57\theta}$，第二项至多为 $C\delta^{1/4-60\theta}\log(e/\delta)$，第三项为 $\delta^{7\theta}$。因而 (29) 右侧至多为 $C\delta^{7\theta}$。

### 窄动量包和带限复原

对支撑在 $[-1,1]$ 的 Lipschitz 函数 $a$，用 (1) 与膨胀律得到
\[
 \begin{aligned}
 &\int a((p-z)/\delta)
        [V_\delta(t,p)-V(t,p)]\,\frac{dp}{2\pi\delta}\\
 &\quad=\frac1\delta\int
  \left[a((F_\delta-z)/\delta)|1-e^{itG_\delta}|^2
       -a((p_0-z)/\delta)|1-e^{it\Omega}|^2\right]d\mathfrak m .
 \end{aligned}
 \tag{30}
\]
$E_R$ 之外的贡献由 (27) 控制为 $O_a(\delta^\theta)$。在 $E_R$ 内，以 $d\mathfrak m/\delta$ 计算，(26) 给 $1-e^{it\Omega}$ 的 $L^2$ 范数至多 $C_T\sqrt R$。由 (29)，两个时间指数之差以及两个测试之差的 $L^2$ 范数至多 $C_{T,a}\delta^{7\theta/2}$。先换时间指数，用平方差及 Cauchy–Schwarz，再换测试，用 $|1-e^{it\Omega}|\le2$ 和同一不等式，合计代价至多
$C_{T,a}\delta^{7\theta/2}\sqrt R= C_{T,a}\delta^{2\theta}$。
因此 (30) 的模至多 $C_{T,a}\delta^\theta$，常数与 $z$ 无关，且对 $a$ 至多依赖于其上确界和 Lipschitz 常数的一次式（其余固定依赖 $f,b$ 省略）。用整数平移的光滑单位分解把任意固定 Schwartz 测试拆开，块上的上确界与 Lipschitz 常数可和，故同一估计适用于这些测试。两端分别也可积，因为对每个 $\delta$ 两个 $V$ 函数都是有界的，前者可由下面的 (31) 核实。

令 $L(p)=\mathsf B_b+p\mathsf A_b$。因 $L(\delta^2p)e=\delta^2p\,u_b$，自伴谱演算给出
\[
 V_\delta(t,p)
 =\delta^4\int_{-T_\delta}^{T_\delta}
    (T_\delta-|v|)\langle u_b,e^{ivL(\delta^2p)}u_b\rangle\,dv,
 \qquad T_\delta=|t|\delta^{-3}.
 \tag{31}
\]
先在 $p\ne0$ 证明，再取连续延拓。由 (9)，右侧对复 $p$ 为整函数，模至多
$\delta^{-2}t^2\|u_b\|^2\exp(c_b |t|\,|\operatorname{Im}p|/\delta)$。
因此它作为实轴缓增分布的 Fourier 支撑包含于 $[-c_b |t|/\delta,c_b |t|/\delta]$。这也可直接将支撑于带外单侧的光滑紧支 Fourier 测试作反演，乘积积分向衰减的半平面移线。测试与带端间的正距离提供指数衰减，沿实部的可积衰减由两次分部积分得到。

取 Schwartz 函数 $\eta$，使 $\widehat\eta$ 光滑紧支且在 $[-c_b T,c_b T]$ 的邻域恒为一，记 $\eta_\delta(p)=\delta^{-1}\eta(p/\delta)$。对任意 $|t|\le T$ 有
\[
 V_\delta=\eta_\delta*V_\delta,\qquad
 (\eta_{\delta/2}-\eta_\delta)*V_\delta=0 .
\]
由 (30) 的 Schwartz 版本，
\[
 \|V_\delta-\eta_\delta*V\|_\infty+
 \|(\eta_{\delta/2}-\eta_\delta)*V\|_\infty
 \le C_T\delta^\theta .
\]
在第二项按 $\delta,\delta/2,\ldots$ 望远镜求和，$\eta_{\delta/2^n}*V$ 逐点趋于连续的 $V$，这就证明 (23)。还可对第二项的核求一次导数，在 (30) 代入相应固定 Schwartz 函数并提出 $\delta^{-1}$，故其导数范数至多 $C_T\delta^{\theta-1}$。从固定尺度的光滑卷积出发，将二进差分在两个点的距离处切分，较粗层用导数界，较细层用上确界。两段几何级数给 $V$ 的一致 $\theta$ 阶 Hölder 界，从而得 (24)。

## 零动量槽谱与频率尾的余项

记 $\mu_b$ 为自伴 $\mathsf B_b$ 在槽向量 $u_b=\mathsf A_b e$ 上的谱测度，
$I_0=\int_0^\infty(1-\cos x)x^{-7/3}dx$。在 (18) 的紧支和方向矩条件下，
\[
 \boxed{\begin{aligned}
 w^{-2/3}\mu_b([-w,w])&=\frac{3D_*}{4I_0}
                   +O(w^{\theta/9})\qquad(w\downarrow0),\\
 R^{4/3}\mathcal L_*\{|v|>R\}&=\frac{3D_*}{8I_0}
                   +O(R^{-2\theta/9})\qquad(R\to\infty).
 \end{aligned}}
 \tag{32}
\]
第一行是辅助算子束的零动量结果。这里 $u_b$ 的归一方式和 [方差与谱常数](variance.md) 中物理 $j_x$ 的归一方式不同，不能将前者的误差项直接用于后者。

由 (31)，$V_\delta(t,0)=|t|^{4/3}V_{\delta/|t|^{1/3}}(1,0)$，$t\ne0$。当 $|t|>\delta^3$ 时用 (23)，否则用 (31) 的 $C\delta^{-2}t^2$ 界，即得
\[
 \left|V_\delta(t,0)-D_*\,|t|^{4/3}\right|
 \le C\delta^\theta |t|^{(4-\theta)/3}
\]
令 $w=\delta^3$，以 $d\sigma_w(x)=w^{-2/3}d\mu_b(wx)$ 表示先按 $\omega\mapsto\omega/w$ 推前再乘该因子。则 (31) 给出
\[
 \int \frac{2(1-\cos(tx))}{x^2}d\sigma_w(x)
 =D_* |t|^{4/3}+O(w^{\theta/3}|t|^{(4-\theta)/3}).
\]
被积函数在零点取 $t^2$。主项正是把测度换为
$d\sigma_*(x)=D_*|x|^{-1/3}dx/(4I_0)$ 所得。

取 $[-1,1]$ 指示函数的光滑实偶上下包络 $g$，分别在边界宽 $0<\epsilon<1/4$ 内过渡，取值在 $[0,1]$，三阶以内的 $j$ 阶导数由 $C_j\epsilon^{-j}$ 控制。用 $h(x)=x^2g(x)$ 的 Fourier 反演，因 $h(0)=0$ 可将余弦换成余弦减一，再除以 $x^2$，零点由二阶导数给出同一延拓。因此
\[
 \left|\int g\,d(\sigma_w-\sigma_*)\right|
 \le Cw^{\theta/3}\int |\widehat h(t)|\,|t|^{(4-\theta)/3}dt
 \le Cw^{\theta/3}\epsilon^{-2}.
\]
最后一步用 $\|h\|_1\le C$、$\|h^{(3)}\|_1\le C\epsilon^{-2}$ 及 $(4-\theta)/3<2$。同一积分界和两种测度的非负核积分保证绝对交换。$\sigma_*$ 对过渡区间的质量为 $O(\epsilon)$，取 $\epsilon=w^{\theta/9}$ 得第一式。

对第二式取 $V_*$ 服从 $\mathcal L_*$。由 (24)，
\[
 2R^{4/3}(1-\mathbb E\cos(tV_*/R))
 =D_*|t|^{4/3}+O(R^{-2\theta/3}|t|^{(4+2\theta)/3}).
\]
此界对全线成立，因大参数时可直接用特征函数的模界。主项对应
$D_*|x|^{-7/3}dx/(4I_0)$ 对 $2(1-\cos(tx))$ 的积分。仍用上述 $g$，这次以 $1-g(x)$ 夹逼带外指示函数，用 $g(0)=1$ 将其写成 $\widehat g(t)$ 对 $1-\cos(tx)$ 的 Fourier 积分。由于 $(4+2\theta)/3<2$，同一三阶导数界给误差 $O(R^{-2\theta/3}\epsilon^{-2}+\epsilon)$。取 $\epsilon=R^{-2\theta/9}$ 得第二式。

(23)–(32) 约束实际乘子的二阶行为和频率尾。余项幂次很小，没有由此得到四阶展开或 [题定函数的等式](variance.md)。

## 有限个方向的联合临界谱

(23) 可以同时保留多个方向，包括特征函数的虚部。仍取紧支概率 $f$，给定有限个实值有界方向 $b_j$，只要求 $\int b_j\,df=0$，不限一阶快度矩。记
\[
 d_j=-2\int yb_j(y)df(y),\qquad
 u_j=\mathsf A_{b_j}e,\qquad
 L_j(p)=\mathsf B_{b_j}+p\mathsf A_{b_j}.
\]
令 $\tau_{ij,p}$ 表示强对易的 $L_1(p),\ldots,L_n(p)$ 关于 $u_i,u_j$ 的矩阵元联合谱测度。则对任意 Schwartz 函数 $a$，$w\downarrow0$ 时有
\[
 \boxed{\displaystyle
 w^{-2/3}\int a(x/w)d\tau_{ij,w^{2/3}p}(x)
   =\mathcal T_{ij,p}(a)+O_a(w^{\theta/18})}
 \tag{33}
\]
对全部实 $p$ 一致成立，其中
\[
 \mathcal T_{ij,p}(a)=
 \begin{cases}
 |p|\,d_i d_j\displaystyle\int v^2a(d\,|p|^{3/2}v)\,d\mathcal L_*(v),
       &p\ne0,\\[4pt]
 \dfrac{D_* d_i d_j}{4 I_0}
      \displaystyle\int a(dv)|v|^{-1/3}\,dv,&p=0 .
 \end{cases}
\]
这里 $d=(d_1,\ldots,d_n)$，$a(dv)$ 表示在向量 $v d$ 处取值。若 $d=0$，两式均直接定义为零。因而整个矩阵极限只支持在这条直线上，且矩阵方向为 $d_i d_j$。这给出各辅助方向的共同极限，仍然使用同一个未知形状的 $\mathcal L_*$。

### 复特征函数

对 $r\in\mathbb R^n$，写 $b_r=\sum_j r_j b_j$、$u_r=\sum_j r_j u_j$，记
\[
 \begin{aligned}
 \mathscr R_\delta(r,p)
 &=\frac{1-\langle e,\exp(i\delta^{-3}L_{b_r}(\delta^2p))e\rangle}{p^2},\\
 \mathscr R(r,p)
 &=\frac{1-\mathcal F(p|r\cdot d|^{2/3})}{p^2}.
 \end{aligned}
\]
这里 $L_{b_r}(p)$ 表示方向 $b_r$ 的束。由 $\langle e,L_{b_r}(p)e\rangle=0$，
\[
 \mathscr R_\delta(r,p)=\delta^4\int_0^{\delta^{-3}}
   (\delta^{-3}-v)\langle u_r,e^{ivL_{b_r}(\delta^2p)}u_r\rangle dv .
 \tag{34}
\]
这从标量二阶积分余项和谱定理得到，不要求 $e$ 属于生成元平方的定义域。两函数由 (34) 及 (24) 在零点连续延拓。

对 $|r|=1$，(23) 的证明给 $\operatorname{Re}\mathscr R_\delta(r,p)=\mathscr R(r,p)+O(\delta^\theta)$，常数在单位球上一致。具体地，(27) 原样成立，(29) 前的 $G_\delta-\Omega$ 换成 $G_\delta-(r\cdot d)\Omega$，其中 $G_\delta$ 用 $b_r$，其余各步的常数仅需要方向范数和 $|r\cdot d|$ 的上界。带限复原使用同一个最大带宽。该论证不要求 $r\cdot d$ 非零。

对 $a_0>0$ 有缩放关系
\[
 \mathscr R_\delta(a_0 r,p)=a_0^{4/3}\mathscr R_{\delta/a_0^{1/3}}(r,a_0^{2/3}p).
\]
在右侧新尺度小于一时用刚才实部的一致上界，大于等于一时用 (34)。故 $\operatorname{Re} \mathscr R_\delta(tr,p)\le C |t|^{4/3}$。按 (30) 的条件律解释，对 $0\le t\le 1/M$ 取平均，得到
\[
 \Pr\{|G_\delta|>M\mid F_\delta=p\}\le C p^2 M^{-4/3}\qquad(M>0).
 \tag{35}
\]
因此 (26) 的前两行也适用于 $(F_\delta,G_\delta)$。

现给虚部的估计。由 (11) 及中心化，给定 $F_\delta$ 时 $G_\delta$ 均值为零。故可在 (30) 使用
$j(x)=\sin x-x$ 代替原来的余弦差，极限侧在各 $p_0$ 上均值为零。先将其换为
$j_N(x)=j(x)\chi_0(x/N)$，$N\ge1$，其中 $\chi_0$ 实偶、光滑紧支，且在 $[-1,1]$ 为一。由 (35) 与 (26)，宽度 $\delta$ 的测试在除以 $\delta$ 后的尾误差为 $O(N^{-1/3})$。截断后有
\[
 \begin{aligned}
 |j_N(x)|&\le C N\min(1,|x|^2),\\
 |j_N(x)-j_N(y)|&\le C N\min(1,|x-y|)
                         \,[\min(1,|x|)+\min(1,|y|)] .
 \end{aligned}
\]
第二式在距离小于一时由导数界 $|j'_N(x)|\le C\min(1,|x|)$ 得到，大距离时由第一式得到。因此 (27) 外移及 (29) 内部的 Cauchy–Schwarz 证明同样适用，代价至多 $O(N\delta^\theta)$。这里对 $G_\delta$ 的截断二阶量在 $E_R$ 上可用 (29) 和 $(r\cdot d)\Omega$ 的截断二阶量控制。选 $N=\delta^{-\theta/2}$。虚部本身由 (34) 是实轴上带限的，和 (31) 用同一带宽。复函数的虚部按实轴限制与其复共轭之差处理。对 Schwartz 核作 (30) 后相同的复原，得 $\sup_p|\operatorname{Im}\mathscr R_\delta(r,p)|\le C\delta^{\theta/6}$。

结合实部的估计和缩放关系，置 $\zeta=\theta/6$，则
\[
 \sup_{p\in\mathbb R}|\mathscr R_\delta(r,p)-\mathscr R(r,p)|
       \le C\delta^\zeta |r|^{(4-\zeta)/3}
       \qquad(r\in\mathbb R^n).
 \tag{36}
\]
在 $|r|\le\delta^3$ 时直接用 (34) 和 $\mathscr R$ 的 $C|r|^{4/3}$ 上界即可。

### 联合谱的反演

置 $h(x)=x_i x_j a(x)$，$w=\delta^3$。因 $L_j(\delta^2p)e=\delta^2p\,u_j$，对 $p\ne0$ 有
\[
 w^{-2/3}\int a(x/w)d\tau_{ij,w^{2/3}p}(x)
 =-\int_{\mathbb R^n}\widehat h(r)\mathscr R_\delta(r,p)
            \frac{dr}{(2\pi)^n}.
\]
这只需联合谱定理和 $h(0)=0$。固定 $w$，左边由联合酉群及 Fourier 反演关于 $p$ 连续，右边由 (34) 也连续，所以在零点仍成立。由 (36)，右边用 $\mathscr R$ 代替 $\mathscr R_\delta$ 的误差为 $O_a(w^{\theta/18})$。对 $p\ne0$，将 $\mathscr R$ 的定义代回再作 Fourier 反演即得 (33) 非零点的表达式。对 $p=0$，使用
\[
 \mathscr R(r,0)=D_*|r\cdot d|^{4/3}/2
 =\frac{D_*}{4I_0}\int_{\mathbb R}
          (1-\cos(vr\cdot d))|v|^{-7/3}dv
\]
并利用 $h(0)=0$，得到 (33) 其余部分。绝对交换由 $\widehat h$ 快速衰减及余弦差积分的 $4/3$ 次增长保证。

# 物理时间的实谱参数输运

端名 `atlas-98`，Lacia，2026-12-11。新纸面推导，待独立复核。由 [双向重构](wiener.md)、[物理涨落流](flow.md) 和 [Galilei 关系](boost.md) 提取原时间的随机 $SU(2)$ 输运矩阵。它在固定实谱参数处有可控的对数导数，保留共同转动，因而也适用于向量。这里不假设存在逐点时间导数或整个复平面的极限。

## 记号

在双侧白噪声上仍以 $T_x,\mathcal T_t$ 表示空间、时间平移，均为作用在函数上的拉回。令
\[
 U(x,t)=T_x\mathcal T_t,\qquad
 Q^a(x,t)=\iota_a(1-e^{i(xp_0+t\Omega)}) .
 \tag{1}
\]
$\iota_a$ 在 [双向重构](wiener.md) 式 (11)–(13) 的意义下使用，下文证明该增量在其定义域。$Q(x,0)=W([0,x])$ 用有向区间。由同一谱表示及 [射影公式](projective.md) 式 (8)，
\[
 \begin{aligned}
 Q(x+x',t+t')&=Q(x,t)+U(x,t)Q(x',t'),\\
 \tfrac13 \mathbb E |Q(x,t)|^2&=\mathcal G(x,t)
   =\frac1\pi\int\frac{1-\cos(xp)\mathcal F(p|t|^{2/3})}{p^2}\,dp.
 \end{aligned}
 \tag{2}
\]
特别地 $\mathcal G(x,0)=|x|$，$\mathcal G(0,t)=d_1|t|^{2/3}$，$d_1$ 取 [时间极限](limit.md) 式 (9) 中的常数。

写 $\tau_a=-i\sigma_a/2$，$\tau(X)=\sum X^a\tau_a$，此处 $\tau(X)$ 是矩阵。以 $u=1/w$ 为倒数谱参数，$u=0$ 对应无穷远。用 $B_u^\circ$ 表示锚点为零的双侧布朗规范，正半线按 [Galilei 关系](boost.md) 式 (2)，负半线从零向负方向按有向增量使用同一公式。两个半线各自的实正交随机被积函数给保测白噪声。写 $M_x(u)$ 为零实极点、长度 $x$ 的布朗输运，负 $x$ 取反向，亦即
\[
 M_{x+x'}(u)=M_x(u)T_x M_{x'}(u),\qquad M_0(u)=I .
\]
对负区间可先用正向输运的逆定义。反向与正向的 Stratonovich 乘积一致，可用同一直线插值的有序小矩阵乘积后取极限，或在反序独立球上先用有限乘积再取 [布朗极限](loop.md)。因此对共同旋转协变的列 $F$，
\[
 B_u^\circ T_x F=\operatorname{Ad} M_x(u)\ T_x B_u^\circ F .
 \tag{3}
\]
先对物理增量验证，起始点不同仅使整个区间的旋转多左乘传到新起始点的旋转。正反方向相交时可在零点分段，沿同一方向回退的旋转积分互相抵消。此断言也可由
$B_u^\circ W([0,x])=\tau^{-1}(\partial_u M_x(u)M_x(u)^{-1})$
和乘积恒等式直接得到，右对数导数见 [边长比](dilation.md) 式 (3)。再由旋转平均和稠密性推广到协变列。因而 $B_u^\circ$ 在旋转不变量上与 $B_u$ 一致。它在全空间上是强连续群。确实对实 $u,v$，
\[
 B_v^\circ M_x(u)=M_x(u+v)M_x(v)^{-1},
\]
这是右乘方程的 Stratonovich 乘法公式，代入 (2) 的布朗规范积分即给群律。这里和以下的变换按矩阵元作用。

## 有限位移词

给定有限个实极点 $c_j$ 和有符号长度 $s_j$，记 $I$ 为这些位移组成的形式词，$D_I=\prod D_{c_j}(s_j)$，并记
\[
 Q_I^a=\iota_a(1-e^{i\sum s_j p_{c_j}}).
\]
存在 $SU(2)$ 值的输运 $M_I(u)$，对每个实 $u$ 避开 $1-u c_j=0$ 定义，满足
\[
 M_{IJ}(u)=M_I(u)D_I M_J(u),\qquad
 M_{I^{-1}}(u)=D_I^{-1}(M_I(u)^{-1}),\qquad M_I(0)=I_2 .
 \tag{4}
\]
正向单个位移用 $W_c$ 驱动的 $M_{c,s}(1/u)$，见 [布朗环](loop.md) 式 (1)。对 $c=0$ 就是上节的 $M_s(u)$。

这些乘积在参数区间包含零且不碰极点时与次序无关。先取两个正向段，在 [双向重构](wiener.md) 中用独立编号的微小标签列表。整个归一化矩阵乘积与次序无关，由有限有理分解得出，重复点可先分开再合流。各段归一化乘积在同一切口上依概率趋于各自布朗矩阵，先前删点的作用也强收敛到相应 $D_c(s)$。矩阵在实参数处酉，可直接传到乘积，取稠密参数再用连续性。于是在扩大的变换 $(D_I,M_I)$ 上正向两段对易，按 (4) 取逆就给出任意符号的结论。具有相同实极点的位移按半群相加。无需先证明不同形式词若有相同作用就给出同一输运。

令 $g_v I$ 将每个 $(c,s)$ 换成 $(c/(1+vc),s/(1+vc)^4)$，取参数充分靠近零使中间没有极点。由 [平滑向量](smoothed-frame.md) 式 (5) 和 [边长比](dilation.md) 的列表变换，
\[
 \boxed{\begin{aligned}
 B_v^\circ D_I F&=\operatorname{Ad} M_{g_v I}(v)\,D_{g_v I}B_v^\circ F,\\
 B_v^\circ M_I(u)&=M_{g_v I}(u+v)M_{g_v I}(v)^{-1}.
 \end{aligned}}
 \tag{5}
\]
第一式作用于协变列。先对正向词且只用正半线的 $F$ 成立。其时第二式可对整个列表用有理分解，把 $1/g_v(w)=u+v$ 及无穷远归一代入，再取上述小标签极限。为将第一式延拓至双侧，先取 $F=T_{-L}F_+$。利用 (3) 并交换 $D_I$ 与 $T_{-L}$，旋转相容性正是 (4) 对两个顺序的等式。逼近即得一般 $F$。第一式的逆位移版本可在正向等式代入 $D_I^{-1}F$ 后消去正向变换。对按共同旋转作共轭变换的矩阵，第一式中的 $\operatorname{Ad}$ 按矩阵共轭理解，证明与列相同。此时第二式对乘积由 (4) 和第一式给出，对逆也由 (4) 得到。

在 (4) 的单段上 $M_I'(0)=\tau(Q_I)$，按乘积法则该式对全部有符号词成立。将 (5) 第二式在 $u=0$ 求导，再换词，得到
\[
 \boxed{\displaystyle
 M_I'(v)M_I(v)^{-1}
      =\tau\big(B_v^\circ Q_{g_{-v}I}\big).}
 \tag{6}
\]
固定有限词可以在 $L^2$ 中求导。也可在固定倒数参数邻域取 [布朗环](loop.md) 的解析矩阵版本，利用删点保测和有限阶矩。

## 从有限位移到物理时间

取 $h\downarrow0$，令 $I_h(x,t)$ 包含 $(0,x),(-h/2,t/(2h)),(h/2,-t/(2h))$ 三段。对任意固定实 $u$，有
\[
 \begin{aligned}
 D_{g_u I_h(x,t)}&\longrightarrow U(x+2ut,t) \quad\text{强收敛},\\
 Q_{g_u I_h(x,t)}&\longrightarrow Q(x+2ut,t)\quad\text{于概率 }L^2 .
 \end{aligned}
 \tag{7}
\]
第一行见 [Galilei 关系](boost.md) 式 (6) 后的证明。第二行要求在无穷测度 $\mathfrak m$ 下取位移增量的强极限。为此用 [平滑向量](smoothed-frame.md) 式 (3) 的证明。在 $|p_0|\le K$ 中分为长度 $2h$ 的格，总平方误差至多 $C_{K,t,u} h^\theta$。固定有界的 $u$ 无需限制在 $[-1,1]$，只要取 $h$ 充分小，变换后的实点仍在 $[-h,h]$，该证明中 Taylor 余项和时间因子在紧集上一致。格外 $|p_0|>K$ 的总质量至多 $1/(\pi K)$，指数差有界。故第二行成立，且对紧参数集有一致的 $L^2$ 界。这也证明 (1) 中的向量属于等距映射的定义域。加法公式及 (2) 随即由相位乘法与条件谱得到。由 (2) 可见 $Q$ 关于 $(x,t)$ 在 $L^2$ 中连续。

定义 $M(x,t;u)$ 为初值 $M(x,t;0)=I_2$ 的解
\[
 \boxed{\displaystyle
 \partial_u M(x,t;u)
     =\tau\big(B_u^\circ Q(x-2ut,t)\big)\,M(x,t;u).}
 \tag{8}
\]
系数在概率 $L^2$ 中连续，故可以取联合可测且样本局部可积的版本。方程逐样本有唯一绝对连续解，系数反 Hermite 且无迹，故实参数上的解在 $SU(2)$ 内。由 (6)–(7)，$M_{I_h(x,t)}(u)$ 在任一固定紧实区间上依概率一致趋于此解，也在上确界的 $L^2$ 中收敛。确实两系数在区间积分的 $L^2$ 范数下趋近，而两条酉解的差至多为系数差范数的积分，对一条解左乘另一条解的逆即可。由乘积法则和有界性，导数也在区间乘概率的 $L^2$ 中收敛。因右侧在每个点随 $u$ 于 $L^2$ 连续，(8) 还在每个固定点给出均方导数。

## 变换律与剖面

对每个固定的实参数组，
\[
 \boxed{\begin{aligned}
 M(x+x',t+t';u)&=M(x,t;u)\ U(x,t)M(x',t';u),\\
 B_v^\circ U(x,t)F
   &=\operatorname{Ad}M(x+2vt,t;v)\ U(x+2vt,t)B_v^\circ F,\\
 B_v^\circ M(x,t;u)
   &=M(x+2vt,t;u+v)M(x+2vt,t;v)^{-1}.
 \end{aligned}}
 \tag{9}
\]
这里第二行仍对共同旋转协变列使用。第一行用同一 $h$ 的有限位移词相加，按 (4)、(7) 及有界性取极限。另两行由 (5) 得出，因为 $M_{g_v I_h(x,t)}$ 在固定紧参数区间趋于 $M(x+2vt,t;\cdot)$，只须在 (6) 使用 $g_{-u}g_v=g_{v-u}$ 后按 (7) 传递。特别有
\[
 M_x(u) T_x M(0,t;u)
    = M(0,t;u)\,\mathcal T_t M_x(u).
 \tag{10}
\]
此即与空间布朗输运相容的实参数时间输运。无需假设 $\mathcal T_t$ 关于时间有作用于局部场的普通微分方程。

由 $\|\tau(X)\|_{\rm F}^2=|X|^2/2$，(8) 直接给
\[
 \boxed{\displaystyle
 \frac23\mathbb E\|\partial_u M(x,t;u)\|_{\rm F}^2
             =\mathcal G(x-2ut,t).}
 \tag{11}
\]
$\|\cdot\|_{\rm F}$ 是矩阵 Frobenius 范数。因此只需 $M(0,1;u)$ 一条实谱参数曲线的均方速度就可恢复完整形状。更具体地，记
\[
 k_t(a,b)=\tfrac12\mathbb E\operatorname{Tr}
         [M(0,t;a)M(0,t;b)^\dagger] .
\]
它是实对称正定核，$k_t(a,a)=1$。由 (9) 第三行，
\[
 k_t(a,b)=\tfrac12\mathbb E\operatorname{Tr} M(-2bt,t;a-b),\qquad
 (\partial_a\partial_b k_t)(a,a)=\tfrac34\mathcal G(-2at,t).
\]
第二式用均方可微性。由 [密度](decay.md) 和 [频带正则性](band.md)，
\[
 f_*(x)=\tfrac12\partial_x^2\mathcal G(x,1)
       =\tfrac16\left.\frac{d^2}{du^2}
          (\partial_a\partial_b k_1)(u,u)\right|_{u=-x/2}.
\]
它是沿对角线对已经取过一次混合导数的核求导，未要求有四阶的样本导数。尚未由 (9)–(11) 求出所需的题定函数。

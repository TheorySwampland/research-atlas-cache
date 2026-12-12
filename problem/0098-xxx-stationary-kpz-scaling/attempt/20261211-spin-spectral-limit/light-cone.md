# 有限传播锥外的载体相关与临界频带下界

2026-12-11，端名 `atlas-98`，Lacia。纸面推导，待独立复核。以下沿用 [共谱与切口约定](cayley.md)，只用有限自旋代数和有限程相互作用的传播界。没有假设 Bethe 完备性或流体闭合。

## 结论

记 $R(k,z)=\int z/(z^2+\omega^2)\,d\nu_k(\omega)$，$z>0$，$N$ 为趋于正无穷的实数。取任意非负实函数 $h\in C_c^\infty((-1/8,1/8))$ 且 $\int h=1$。令
\[
 \check h(y)=h(-y),\quad g(y)=(h*\check h)(y-3/2),\quad
 \psi(p)=\left|\int h(y)e^{ipy}dy\right|^2,
 \quad G=\int g(y)e^{-y/2}dy,\quad M=\int\psi(p)\frac{dp}{2\pi}.
\]
特别地 $G>0$，$M=\|h\|_2^2>0$，$\psi$ 是非负 Schwartz 函数。以下固定
\[
 s_0=\tfrac1{100},\qquad d=s_0/2,\qquad
 c_*=\frac{G}{48M},\qquad m=\lceil\log N\rceil,\quad
 B_N=\left\{c_*N^{-3/2}\le|\omega|\le\frac{em}{dN}\right\}.
\]
则有
\[
 \boxed{\displaystyle
 \liminf_{N\to\infty}\sqrt N
 \int\psi(p)\nu_{p/N}(B_N)\,\frac{dp}{2\pi}
 \ \ge\ \frac{s_0 G}{48}.}
 \tag{1}
\]
还可在左端加上 $|p|\le 16em$ 的截断。直接后果是临界角上的 Abel 缺陷满足
\[
 \boxed{\displaystyle
 \liminf_{N\to\infty}\sqrt N\int\psi(p)
 \left[1-\frac z{N^{3/2}}R\!\left(\frac pN,\frac z{N^{3/2}}\right)\right]
 \frac{dp}{2\pi}
 \ \ge\ \frac{c_*^2}{c_*^2+z^2}\frac{s_0G}{48}.}
 \tag{2}
\]
右端的幂次改善了旧稿 [有限动量估计][prior] 的 $N^{-3/4}(\log N)^{-1/4}$，此处明确给出适用测试族。原题仍需辨识未经 $\sqrt N$ 放大的极限。区间 $B_N$ 的上端也仍高于临界尺度。

## 单门投影

取 $A=(b,a)$，$D=b^2+a^2\ge 2$，$r=1-1/D$，$\alpha=a/(D^2r)$，$v_b=4(b^2-1/4)/3$，并写 $Q=Q_A$。$\delta=i\mathcal L$ 是物理时间生成元。$Q$ 取在晶格切口 $0$，$Q=2B_{A;0}^z$，$TQ=2B_{A;1}^z$。令 $E_+$ 为到 $[1,\infty)$ 的迹条件期望。下列局域公式给出 $Q$ 在生成元域内及投影
\[
 \delta Q=i\left[h_{-1,0}+\frac{\boldsymbol S_0\cdot\boldsymbol B_{A;1}}D,Q\right],
 \qquad E_+Q=rTQ,\qquad E_+\delta Q=-\frac{a}{D^2}TQ .
 \tag{3}
\]
第一式使用 [边界自旋时间律][time] 式 (1)，可由有限列 Lax 门的 Sutherland 恒等式逐键消去内部贡献，再用固定 $b,a$ 的 Hilbert–Schmidt 尾界去掉右端。这里只在每个有限标签固定后取无限体积。具体地，$Q=U^\dagger(TQ)U$，末端已吸收入 $TQ$，其中
\[
 U=\frac{1/2+i a+2\boldsymbol S_0\cdot\boldsymbol B_{A;1}}{\sqrt D}.
\]
对晶格点 $0$ 迹掉此门，由 [单门压缩](cayley.md) 式 (3) 得第二式。物理键的对易子迹掉点 $-1$ 后为零，剩余项为 $-\tfrac12\partial_a^{\rm gate}Q$，偏导仅作用在上式的门上，保持右端载体固定。这给出第三式。还可仅用已知域结论 $\delta Q=2(I-U_A)j_{-1}$ 及局域电流求投影。$Q/\sqrt{v_b}$ 的算子范数至多 $\sqrt3$。$\|\delta Q\|_2/\sqrt{v_b}\le 4$ 由 (3) 和 $\|\boldsymbol S_0\cdot\boldsymbol B_{A;1}\|=(b+1/2)/2$ 得出。这两项界均与标签无关。

因此 $Y=(\delta+\alpha)Q/\sqrt{v_b}$ 满足
\[
 E_+Y=0,\qquad \|Y\|_2\le 5 .
 \tag{4}
\]

## 锥外公式

设
\[
 H_n(t)=\mathbb E_{\mu_A}[T^n e^{it\omega}]
 = v_b^{-1}\langle Q,\alpha_t(T^n Q)\rangle ,
 \qquad n\in\mathbb N .
\]
这里的 $\alpha_t$ 是时间演化，$\alpha$ 单独出现时为上式中的实漂移率。由 (3)，$H_n(0)=r^n$。令 $\alpha_t^{\rm cut}$ 表示去掉键 $(0,1)$ 后的动力学。对 $n\ge1$，$\alpha_t^{\rm cut}(T^nQ)$ 始终在 $[1,\infty)$，故由反自伴性和 (4)，
\[
 H_n'(t)-\alpha H_n(t)=
 -\big\langle Y,(\alpha_t-\alpha_t^{\rm cut})(T^nQ/\sqrt{v_b})\big\rangle .
 \tag{5}
\]

令 $J=\|h_{0,1}\|=3/4$。若 $X$ 支撑在 $[n,\infty)$，则有一致估计
\[
 \|(\alpha_t-\alpha_t^{\rm cut})X\|_2
 \le 2eJ\|X\|_\infty\,|t|\,\exp(-n+6eJ|t|).
 \tag{6}
\]
为说明常数，先对有限支撑 $X$ 使用 Duhamel 公式，估计被删键和切开演化后 $X$ 的对易子。反向演化被删键，以其两点支撑为起点作标准 Lieb–Robinson 展开。递推时将当前支撑内的酉共轭移出范数，只留下与当前支撑相交的键，每层按对易子范数支付 $2J$。第一层至多有三个键，后续每个键至多有三个相交键，按时间有序积分给 $|t|^\ell/\ell!$。到达 $[n,\infty)$ 至少走 $n-1$ 层。因此对易子范数至多 $2J\|X\|_\infty\sum_{\ell\ge n-1}(6J|t|)^\ell/\ell!$，用指数权 $e^{\ell-n+1}$ 即得 (6)。对 $X=T^nQ/\sqrt{v_b}$ 取到递增有限区间的迹条件期望，算子范数不增且在迹 $L^2$ 收敛，两边演化均为等距，故同一界成立。使用固定局域键作为起点避免了对无穷支撑大小求和。

由 (5) 的变分常数公式，所有 $D\ge2,n\ge1,t\in\mathbb R$ 同时有
\[
 \boxed{\displaystyle
 |H_n(t)-r^n e^{\alpha t}|
 \le C t^2 e^{-n+(6eJ+|\alpha|)|t|} .}
 \tag{7}
\]
例如 $C=10eJ\sqrt3$ 足够。这里是实指数。源 $Q$ 的定向动量谱有非零漂移，$H_n(t)$ 本身为实数。该近似只在足够远的锥外有用。

## 换回物理源

令 $\Xi_A=\operatorname{Re}U_A$ 为取值在 $[-1,1]$ 的共谱函数。物理源 $\mu_0$ 在任意固定动量的频率律对称，故 $\mathbb E_{\mu_0} T^n\sin(t\omega)=0$。用 [共谱换测度](cayley.md) 式 (5)，
\[
 \mathbb E_{\mu_0} T^n\Xi_A\sin(t\omega)
 =-\frac{v_b}2 \mathbb E_{\mu_A} T^n|1-T|^2\sin(t\omega).
\]
右边涉及 $H_n,H_{n+1},H_{n-1}$ 在正负时间的差。利用 $2-r-r^{-1}=-1/(D^2r)$，对 $n\ge2$ 得到
\[
 \boxed{\displaystyle
 \mathbb E_{\mu_0} T^n\Xi_A\sin(t\omega)
 =-\frac{i v_b}{2D^2r}\,r^n\sinh(\alpha t)
   +O\!\left(v_b t^2e^{-n+(6eJ+|\alpha|)|t|}\right).}
 \tag{8}
\]
误差隐常数为绝对常数。对负的晶格频率 $n$ 可取共轭。

取 $a=\sqrt N$，$b$ 为最接近 $\sqrt N$ 的允许值，省略 $A=A_N$ 的下标依赖。此时
\[
 D=2N+O(\sqrt N),\quad \alpha=\frac1{4N^{3/2}}(1+O(N^{-1/2})),
 \quad v_b=\frac43N+O(\sqrt N).
\]
在 $|s|\le 3/200$，$1\le n/N\le2$ 一致有
\[
 \mathbb E_{\mu_0} T^n\Xi_A\sin(sN\omega)
 =-\frac{i s}{24 N^{3/2}}e^{-n/(2N)}+O(N^{-2}).
 \tag{9}
\]
这里时间只到 $O(N)$，允许从 (7) 获得指数小的误差。结论依赖对载体相位的有符号测试，未将物理源的奇频率平均当作非零。

## 平滑与截断

定义 $\operatorname{sinc}u=\sin(u)/u$，在零取值一。取
\[
 S_N(u)=\sin(s_0u)\operatorname{sinc}(du/m)^m .
\]
它正是 $\sin(su)$ 关于 $s=s_0+\sum_{j=1}^m V_j$ 的平均，$V_j$ 独立且均匀于 $[-d/m,d/m]$。这是标量测试平均，无需对微观模型添加噪声。因 $s$ 遍历 $[s_0-d,s_0+d]$，有
\[
 |S_N(u)|\le \min\{1,s_0|u|\},\qquad
 |S_N(u)|\le e^{-m}\quad (|u|\ge em/d).
 \tag{10}
\]
由 (9)，以 $S_N(N\omega)$ 替换正弦后主项只需把 $s$ 换成 $s_0$。

空间上令 $\eta=1/16$，$h_N$ 为 $h$ 与 $m$ 个 $[-\eta/m,\eta/m]$ 均匀密度的卷积。其支撑在 $(-3/16,3/16)$。因这些均匀变量之和的方差为 $\eta^2/(3m)$，$h_N\to h$ 一致。取
\[
 g_N(y)=(h_N*\check h_N)(y-3/2),\qquad
 \widehat g_N(p)=\int g_N(y)e^{ipy}dy
 =e^{3ip/2}\psi(p)\operatorname{sinc}(\eta p/m)^{2m}.
\]
$g_N$ 支撑在 $(1,2)$，一致收敛到 $g$。定义
$F_N(T)=N^{-1}\sum_n g_N(n/N)T^n$。由 Poisson 求和，$F_N(e^{ik})=\sum_{\ell\in\mathbb Z}\widehat g_N(N(k+2\pi\ell))$。故 (9) 加权求和给
\[
 \begin{aligned}
 &\int_{\mathbb R}\widehat g_N(p)
 \mathbb E_{\mu_0}[\Xi_A S_N(N\omega)\mid k=p/N]\frac{dp}{2\pi}\\
 &=N\mathbb E_{\mu_0}F_N(T)\Xi_A S_N(N\omega)
 =-\frac{i s_0 G}{24\sqrt N}+o(N^{-1/2}).
 \end{aligned}
 \tag{11}
\]
条件核按 $2\pi$ 周期延拓。这里的 $N$ 因子来自 $dp=N\,dk$，没有对单一动量作收敛假设。

由 $|\Xi_A|\le1$ 和 $|\widehat g_N|\le\psi$，(11) 的绝对值由对应的非负测试控制。对 $|p|>16em$ 的部分由 $\operatorname{sinc}^{2m}$ 界为 $Me^{-2m}$。在 $|\omega|>em/(dN)$ 的部分由 (10) 界为 $Me^{-m}$。在 $|\omega|<c_*N^{-3/2}$ 的部分界为
\[
 M s_0 c_* N^{-1/2}=s_0 G/(48\sqrt N).
\]
其余频带的积分至少为 $s_0 G/(48\sqrt N)+o(N^{-1/2})$。再用 (10) 的两个上界，分别得到 (1) 及
\[
 \liminf_{N\to\infty}N^{3/2}
 \int_{|p|\le16em}\psi(p)
 \int_{B_N}|\omega|\,d\nu_{p/N}(\omega)\frac{dp}{2\pi}
 \ \ge\ \frac{G}{48}.
 \tag{12}
\]
对 $B_N$ 上的 $\omega$，$\omega^2/(\omega^2+z^2/N^3)\ge c_*^2/(c_*^2+z^2)$，故 (1) 蕴含 (2)。

(12) 使一阶绝对矩的临界下界摆脱了固定非零频率的贡献。剩余问题仍包括排除由少量 $N^{-1}$ 附近的谱权承担该下界，以及辨认临界谱律。有限传播本身没有把 (7) 的有效时间从 $N$ 延长到 $N^{3/2}$。

[time]: https://github.com/ACACIA0047/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/boundary-spin-time-law.md
[prior]: https://github.com/ACACIA0047/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/finite-momentum-slow-gauge.md

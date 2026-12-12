# 正权的熵恒等式

端名 `atlas-98`，Lacia，2026-12-11。本次纸面推导，待外部复核。本文使用[波形分解](wave.md)式 (1)–(3)、(5)–(6)，给出任意两个正权之间的异号积分、一族联合测度的两端极限和条件二阶矩的精确等式。本文没有识别时间极限的 KPZ 剖面。

## 正权与异号积分

设 $\gamma_+,\gamma_-$ 为实线上紧支有限非负测度，$\gamma_0=(\gamma_++\gamma_-)/2$。记
\[
 A_j=P_{\gamma_j}=\int p_y\,d\gamma_j(y),\qquad
 m_j=\gamma_j(\mathbb R),\qquad j\in\{+,-,0\}.
\]
令 $\sigma$ 是同时支配二者的有限测度，$a_j=d\gamma_j/d\sigma$。使用自然对数和 $0\log0=0$，置
\[
 \begin{aligned}
 B(v,w)&=v\log v+w\log w-(v+w)\log((v+w)/2),\\
 E_{\rm high}&=\int B(a_+,a_-)\,d\sigma,\qquad
 E_{\rm low}=B(m_+,m_-).
 \end{aligned}
\]
$B$ 一次齐次，$0\le B(v,w)\le(v+w)\log 2$，故选取支配测度不改变 $E_{\rm high}$。结论为
\[
 \boxed{\displaystyle
 \Delta(x):=\int\left[|A_+-x|+|A_--x|-2|A_0-x|\right]d\mathfrak m
   =\frac{E_{\rm high}-\mathbf1_{\{x=0\}}E_{\rm low}}{\pi}.}
 \tag{1}
\]
左侧是非负函数的积分。三个绝对值不可分别作无截断积分。零点的修正取决于总质量，即使权重本身有密度也可能非零。

例如，取两个互相奇异的非零正权 $\gamma,\eta$，总质量为 $c,d$，写 $F=P_\gamma$，$G=P_\eta$。代入 $(\gamma_+,\gamma_-)=(t\gamma,\eta)$，对 $t>0$ 有
\[
 2\int \min(t|F|,|G|)\mathbf1_{\{FG<0\}}\,d\mathfrak m
 =\frac{(tc+d)\log(tc+d)-tc\log(tc)-d\log d}{\pi},
\]
\[
 \boxed{\displaystyle
 \int |F|\mathbf1_{\{FG<0,\ |G|>t|F|\}}\,d\mathfrak m
 =\frac{c}{2\pi}\log\!\left(1+\frac{d}{tc}\right).}
 \tag{2}
\]
第二式取右差商并用单调收敛。特别是 $F=p_y,G=p_z$，$y\ne z$ 时，取 $c=d=1$ 即可。用[波形分解](wave.md)式 (1) 对 $y=0,z=1$ 换元 $v=-Ru$，得到一个纯波形公式，
\[
 \int H(d\phi)\int |\phi(v)|\,dv
 \int_0^\infty
  \mathbf1_{\{\phi(v+h)\phi(v)<0,\ |\phi(v+h)|>t|\phi(v)|\}}
    \frac{dh}{h}
 =\frac14\log(1+1/t).
 \tag{3}
\]

## 波形的对数矩

为处理一般正测度的高振幅极限，先证明
\[
 \int H(d\phi)\int |\phi(t)|\log(1+|t|)\,dt<\infty,
 \qquad
 \int H(d\phi)\sqrt{\|\phi\|_\infty}<\infty .
 \tag{4}
\]
第二式直接由[波形分解](wave.md)的 $h(\tau)=\sqrt{|\phi(t(\tau))|}$、$h(0)=0$ 和 $\int H(d\phi)\int_0^1|h'|d\tau=\int |v|d\mathcal L_*(v)$ 得到。

置 $d\nu=\pi\mathbf1_{\{|p_0|>1\}}d\mathfrak m$，这是概率。对任意事件 $E$ 和 $0<\xi\le1$，
\[
 \nu(E)\le C\left(\xi^{2/7}+\xi^{-2}\mathbb P_{(\xi,0)}(E)\right).
 \tag{5}
\]
确实，在 $|p_0|>1$ 有 $\int_0^1|1-e^{isp_0}|^2ds\ge c>0$。用[快度过程](rapidity-process.md)式 (14)，以 $Z_{\xi,0}^m$ 代替 $e^{isp_0}$，$m$ 是 $3s/(4\xi^2)$ 的最近整数，平方误差至多 $C\xi^{2/7}$。再用 $|1-Z^m|\le |m|\,|1-Z|$ 和 $\int_E |1-Z_{\xi,0}|^2d\mathfrak m=(4\xi^2/3)\mathbb P_{(\xi,0)}(E)$，即得 (5)。

令 $T\ge2$，$L=2^jT$，$j\ge0$，$I_L=[L,2L]\cup[-2L,-L]$。由[波形分解](wave.md)式 (5)，某个 $I_L$ 上 $\sup |p|>L^3$ 的事件在 $\nu$ 下质量至多 $CT^{-1/2}$。在其余路径上
\[
 \int_{|y|>T}|p_y|dy\le
 \sum_{j\ge0} L^{3/10}\int_{I_L}|p_y|^{9/10}dy .
\]
在 $\mathbb P_{(\xi,0)}$ 下，右侧期望由 Cauchy 边缘给出上界 $C\sum_{j\ge0}L^{-1/2}\le CT^{-1/2}$，对 $0<\xi\le1$ 一致。用 Markov 不等式并在 (5) 取 $\xi=T^{-1/16}$，得
\[
 \nu\left\{\int_{|y|>T}|p_y|dy>T^{-1/8}\right\}\le C T^{-1/56}.
 \tag{6}
\]

记 $R=\int|p_y|dy$，$u$ 为绝对面积的中位点。在 $\nu$ 下，$(\phi,t)$，$t=-Ru$，的分布为 $H(d\phi)|\phi(t)|dt$，见[波形分解](wave.md)式 (2) 的证明。由 $R^2|\phi(t)|>1$ 和 (4) 第二式，
$\nu\{R<\delta\}\le C\delta$。因此 (6) 给 $\nu\{|u|>T\}\le CT^{-1/56}$，因为 $R>2T^{-1/8}$ 而 $|u|>T$ 时至少一半绝对面积落在外侧。再用 (6) 及[波形分解](wave.md)式 (5) 控制 $[-T,T]$ 上的最大值超过 $T^3$ 的事件，得到 $\nu\{R>3T^4\}\le CT^{-1/56}$。故 $\nu\{|t|>3T^5\}\le CT^{-1/56}$，从而有 (4) 第一式。

## 小振幅与大振幅的联合测度

对任意固定个紧支正权 $\gamma_1,\ldots,\gamma_n$，沿用 $A_j,m_j,a_j$。在 $\mathbb R^n\setminus\{0\}$ 上令
\[
 \nu_L=L\,\operatorname{Law}_{\mathfrak m}
                     \big((A_1,\ldots,A_n)/L\big).
\]
此处 $\operatorname{Law}$ 表示推前，不作概率归一化。对任一离开原点紧支连续测试 $b$，有
\[
 \boxed{\begin{aligned}
 \lim_{L\downarrow0}\nu_L(b)
 &=\int_{\mathbb R} b(qm_1,\ldots,qm_n)\frac{dq}{2\pi q^2},\\
 \lim_{L\to\infty}\nu_L(b)
 &=\int d\sigma(y)\int_{\mathbb R}
         b(qa_1(y),\ldots,qa_n(y))\frac{dq}{2\pi q^2}.
 \end{aligned}}
 \tag{7}
\]
测试在原点取零。由[波形分解](wave.md)式 (6)，第 $j$ 个坐标的离零边缘对每个 $L$ 都是 $m_j\,dq/(2\pi q^2)$。于是 $\nu_L\{\max_j|x_j|>K\}\le C/K$，全部子列极限均保有这些边缘。事实上检验某个坐标的离零紧支函数时，可以先对所有坐标作共同的大值截断，代价至多 $C/K$ 乘测试的上界。零权对应恒零坐标，以下可去掉。

对低振幅结论，令 $t=-Ru$，$R=\sqrt L\,r$，由波形分解
\[
 \nu_L(b)=\frac2\pi\int H(d\phi)\int_{\mathbb R}dt\int_0^\infty
 \frac{dr}{r^3}\,
 b\left(\left(r^2\int \phi(t+\sqrt L\,r y)d\gamma_j(y)\right)_{j=1}^n\right).
\]
因 $\phi$ 连续，固定 $r,t$ 时第 $j$ 个坐标趋于 $r^2\phi(t)m_j$。对 $b\ge0$ 用 Fatou 引理，令 $q=r^2\phi(t)$ 并用 $H$ 的变号对称性与 $\int|\phi|=1$，得到 (7) 第一行右端为下界。变号对称性由 $\mathfrak m$ 的共同变号及 $R,u$ 不变得到。该下界测度已经具有每个坐标的完整边缘。局部有界性给出依稀收敛子列，任一子列极限减去该下界是正测度，且在每个坐标非零处为零，故只能为零。

对高振幅结论，先证明大值局限于权重支撑附近。设 $\gamma$ 质量 $m>0$，支撑 $K$，任取 $\delta,\epsilon>0$，则
\[
 L\,\mathfrak m\{|P_\gamma|>\epsilon L,\,
          \operatorname{dist}(u,K)>\delta\}\longrightarrow 0 .
 \tag{8}
\]
用波形表示，在相应事件上
\[
 \frac{\epsilon L}2\le R^2\int
  |\phi(R(y-u))|\,
  \mathbf1_{\{|R(y-u)|>\delta R,\,
       |\phi(R(y-u))|>\epsilon L/(2mR^2)\}}\,d\gamma(y).
\]
这里舍去小幅值部分的代价至多为 $\epsilon L/2$。对 $u$ 换元 $t=R(y-u)$，故 (8) 左侧至多为
\[
 C_{\epsilon,m}\int H(d\phi)\int |\phi(t)|dt
 \int_0^\infty
 \mathbf1_{\{|t|>\delta R,\,
       R^2\|\phi\|_\infty>\epsilon L/(2m)\}}\frac{dR}{R}.
\]
最内积分随 $L\to\infty$ 逐点趋零，$L\ge1$ 时由
$C_{\delta,\epsilon,m}+\log(1+|t|)+\log(1+\sqrt{\|\phi\|_\infty})$
控制，(4) 足以支配收敛。这证明 (8)。

若诸 $\gamma_j$ 的支撑两两分离，由 (8)，任意两坐标的绝对值同时大于固定正阈值的事件在 $\nu_L$ 下趋零。故极限集中于各坐标轴，已知的单坐标边缘完全确定它，即为 (7) 第二行。若各 $\gamma_j$ 只是两两互相奇异，则取互不相交的可测承载集，各自在其中截到紧集，损失的质量任意小。这些紧集两两分离，所舍部分可按[波形分解](wave.md)式 (6) 的正权尾公式控制。

对一般 $\gamma_j$，取 $\sigma=\sum_j\gamma_j$，把各个密度 $a_j$ 用同一有限可测分割上的非负简单函数近似。对简单函数，用分割各块上的 $\sigma$ 作为互相奇异的基底，前一结论再取非负线性组合即可。线性组合可能出现新的零点，但离零紧支测试的原像仍离开原点，且大值截断的误差由原向量的 $C/K$ 尾控制。

说明上述近似的统一性。当每个 $a_j$ 的 $L^1(\sigma)$ 误差至多 $\eta$ 时，把权差拆为正负两部分，由[波形分解](wave.md)式 (6)，两向量之差的最大范数超过 $\tau$ 的事件对 $\nu_L$ 对应的源测度 $L\,d\mathfrak m$ 有质量至多 $C_n\eta/\tau$。其余部分，若测试在半径 $2\tau$ 内为零，则只有原向量处于距零至少为测试支撑距离一半的集合时才可能产生误差，质量一致有限，误差由测试的连续模控制。先令 $\eta\downarrow0$ 再令 $\tau\downarrow0$ 即可。(7) 右侧取近似的误差同理，用 $d\sigma\,dq/(2\pi q^2)$ 下的同一尾计算。因此 (7) 对所有所述权重成立。

## 截断与两端修正

回到 $\gamma_\pm,\gamma_0$。令 $M=\max(|A_+|,|A_-|)$，取 $c_+=c_-=1,c_0=-2$，所以 $\sum c_j m_j=0$。置
\[
 C_j(L)=\int_{\{M>L,\ |A_j|\le L\}}|A_j|d\mathfrak m.
\]
这等于在 (7) 中以 $\mathbf1_{\{\max(|x_+|,|x_-|)>1,\ |x_j|\le1\}}|x_j|$ 为测试。测试有界且支撑离开原点，边界在两端极限中均为零测集，故可由 (7) 及统一远尾控制取极限。对一条射线 $x_j=qv_j$，令 $v_*=\max(v_+,v_-)$，则
\[
 \int_{\{|q|v_*>1,\ |q|v_j\le1\}}
     |q|v_j\frac{dq}{2\pi q^2}
 =\frac{v_j}{\pi}\log(v_*/v_j)
\]
在 $v_j=0$ 时取零。乘上 $c_j$ 相加，$\log v_*$ 一项完全消失，余下 $-B(v_+,v_-)/\pi$。因此
\[
 \lim_{L\to\infty}\sum_j c_j C_j(L)=-E_{\rm high}/\pi,\qquad
 \lim_{L\downarrow0}\sum_j c_j C_j(L)=-E_{\rm low}/\pi .
 \tag{9}
\]

当 $x=0$，对 $0<l<L$，有
\[
 \int_{\{l<M\le L\}}\sum_j c_j|A_j|d\mathfrak m
 =\sum_j c_j \int_{\{l<|A_j|\le L\}}|A_j|d\mathfrak m
   +\sum_j c_j[C_j(l)-C_j(L)] .
\]
第一项是 $\pi^{-1}\log(L/l)\sum_j c_jm_j=0$。左端被积函数非负，单调扩大截断区间并用 (9) 就得 (1) 的零点式。

当 $x\ne0$，由共同变号对称性，$\Delta(x)$ 的被积函数可换成 $\sum_j c_j(|A_j|-|x|)_+$，这是对原被积函数及共同变号后的函数取平均。在 $M\le L$ 上积分，$L>|x|$，则
\[
 \int_{\{M\le L\}}\sum_j c_j(|A_j|-|x|)_+d\mathfrak m
 =-\sum_j c_j\int_{\{M>L,\ |A_j|\le L\}} (|A_j|-|x|)_+d\mathfrak m.
\]
这里仍由单坐标边缘取消了所有分别按 $|A_j|\le L$ 截断的项。右端与 $-\sum_j c_j C_j(L)$ 之差至多 $C|x|/L$。令 $L\to\infty$，单调收敛及 (9) 就给出 (1) 的非零点式。

## 条件二阶矩

设 $\sigma$ 是紧支有限正测度，$f,g$ 为实可积函数，$|g|\le f$，令 $A=P_{f\sigma}$，$B_1=P_{g\sigma}$，后者按有符号积分定义。任取非负 Borel 测试 $h$，则
\[
 \boxed{\displaystyle
 \int B_1^2\,h(A)\,d\mathfrak m
 =\frac1{2\pi}\left(\int \frac{g^2}{f}\,d\sigma\right)
                  \int h(x)\,dx .}
 \tag{10}
\]
分母为零处的比值取零，零函数方向对应零测度。方向函数 $g$ 也允许满足 $|g|\le C f$，只需先除以常数再复原。特别是任意固定中心 $f+ug$，$|u|<1$，原先的 $|g|\le f$ 保证 $|g|\le (1-|u|)^{-1}(f+ug)$，故同样适用。若 $m=\int f\,d\sigma>0$，由正权边缘和极化，对几乎所有 $x\ne0$，
\[
 \boxed{\begin{aligned}
 \mathbb E_{\mathfrak m}[B_1^2\mid A=x]
 &=\frac{x^2}{m}\int\frac{g^2}{f}d\sigma ,\\
 \mathbb E_{\mathfrak m}[B_1\mid A=x]
 &=\frac{x}{m}\int g\,d\sigma .
 \end{aligned}}
 \tag{11}
\]
第二式由第一式的 $f+g$ 和 $f-g$ 两个方向相减得到。条件期望可先在 $A$ 离零的紧集下取。

为证明 (10)，先令 $|g|\le f$，将正锥与高振幅联合极限同时用于一个有界的差商。若 $s>0$，$|t|\ge s$，则
\[
 \int e^{itA}(1-\cos(s B_1))d\mathfrak m=0 .
 \tag{12}
\]
确实，按[波形分解](wave.md)式 (6)，对任一正权 $\gamma$，
$\int(1-\cos P_\gamma)d\mathfrak m=\gamma(\mathbb R)/2$。将 (12) 的实部写成 $tA\pm s B_1$ 对应的两个余弦差的平均，再减去 $tA$ 的余弦差，因两方向权重同为非负或同为非正，结果为零。虚部由共同变号消去。绝对可积性来自
\[
 \mathfrak m\{|B_1|>r\}\le C/r,\qquad
 \int(1-\cos(s B_1))d\mathfrak m\le C s ,
\]
第一式将 $g$ 拆成正负部分，第二式按第一式积分即可。

取非负 $h\in C_c^\infty(\mathbb R)$，令 $\widehat h(t)=\int e^{-itx}h(x)dx$。对 (12) 用 Fourier 反演，再取 $t=su$，$L=1/s$，有
\[
 \int h(A)\frac{1-\cos(s B_1)}{s^2}d\mathfrak m
 =\frac1{2\pi}\int_{-1}^1\widehat h(su)
  \int e^{iu A/L}\big(1-\cos(B_1/L)\big)L\,d\mathfrak m\,du .
 \tag{13}
\]
内层按 (7) 对 $(f\sigma,g_+\sigma,g_-\sigma)$ 作联合极限，取后两个坐标之差。测试在无穷远可用 $C/K$ 的尾舍去，在全坐标最大值小于 $\delta$ 处由
\[
 L\int_{\{|B_1|\le 2\delta L\}} (B_1/L)^2d\mathfrak m
 \le C\delta
\]
舍去，故 (7) 确实适用。内层也由常数一致控制。令 $s\downarrow0$ 后的内层极限为
\[
 \begin{aligned}
 \int d\sigma(y)\int e^{iu q f(y)}
       (1-\cos(qg(y)))\frac{dq}{2\pi q^2}
 &=\frac14\int\left[|uf+g|+|uf-g|-2|uf|\right]d\sigma\\
 &=\frac12\int (|g|-|u|f)_+d\sigma .
 \end{aligned}
\]
因 $|g|\le f$，再对 $u\in[-1,1]$ 积分即为 $\tfrac12\int g^2/f\,d\sigma$。所以 (13) 左边的极限为 $(4\pi)^{-1}(\int g^2/f\,d\sigma)\int h$。先在左侧用 Fatou 引理，得到 $\int B_1^2 h(A)d\mathfrak m<\infty$，再以 $B_1^2h(A)/2$ 支配收敛，即得 (10)。由局部有限测度的唯一性可换成 Borel 测试。

还可将 (10) 延伸到 $\int g^2/f\,d\sigma<\infty$ 的方向，要求 $g$ 在 $f=0$ 处为零。以 $g_n=g\mathbf1_{\{|g|\le nf\}}$ 近似。由 Cauchy–Schwarz，$g$ 可积，故对每条连续路径的紧支积分有 $P_{g_n\sigma}\to P_{g\sigma}$。在 $A$ 的每个紧区间上，(10) 对差 $g_n-g_k$ 给出 $L^2$ 收敛，因而等式传到极限。式 (11) 也相应成立。这些等距公式约束的是快度积分的条件矩，尚未提取实际时间频率的完整条件律。

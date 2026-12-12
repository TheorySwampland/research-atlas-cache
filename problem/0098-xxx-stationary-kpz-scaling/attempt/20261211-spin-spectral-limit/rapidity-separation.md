# 分离快度依赖后逐动量的频带下界

2026-12-11，端名 `atlas-98`，Lacia。本文是本次的纸面推导，待独立复核。只使用 [载体和换序证明](one-sided-test.md)、[共谱约定](cayley.md) 和 [锥外公式](light-cone.md) 中的微观事实。没有把有符号的空间相关当成概率。

## 定理

记 $q=2S_0^z$，$\nu_k$ 为全迹动力学中 $q$ 在动量 $k$ 的归一化时间谱概率。其特征函数为 $F(k,t)=4\sum_x C(x,t)e^{-ikx}$。在任意充分小的非零 $k$，置 $u=|k|$。有绝对常数 $C$，令
\[
 L(u)=\exp(C\sqrt{\log(1/u)}) .
\]
则
\[
 \boxed{\displaystyle
 \nu_k\left\{\frac{u^{3/2}}{L(u)}\le|\omega|\le u L(u)\right\}
 \ \ge\ \frac{u^{1/2}}{L(u)} .}
 \tag{1}
\]
证明沿用一般的谱分解，最后用固定时刻空间绝对可和性去掉零测例外。特别地，对每个固定 $s>0$，
\[
 \boxed{\displaystyle
 D(k,su^{3/2}):=
 \int\frac{\omega^2}{s^2u^3+\omega^2}\,d\nu_k
 \ \ge\ c_s u^{1/2}\exp(-C'\sqrt{\log(1/u)}) .}
 \tag{2}
\]
这里和下文可以增大绝对常数。(2) 也是 $1-F(k,t)$ 在 $[s^{-1}u^{-3/2},2s^{-1}u^{-3/2}]$ 上平均值的下界，只需乘一个绝对常数。这给出逐动量的 $u^{1/2+o(1)}$ 下界。旧单元曾给出 $u^{3/4}(\log(1/u))^{-1/4}$ 量级的下界。本文的频带与临界尺度仍相差一个幂次，且保证的质量仍趋零。

思想是只用一段比 $u^{-1}$ 短的物理时间，从锥外几何级数提取信号。锥内每一项均未知，也没有逐项小的保证。但所有锥内项作为快度的函数，可用同一个低维有理函数空间逼近。锥外项多出一个分母因子，故不能被锥内部分完全抵消。

## 参数与谱测试

令 $b\ge2$ 取整数，$N=b^2$，$p=Nk$，先证 $1/2\le|p|\le2$ 的一致结论。$\log$ 是自然对数。选取
\[
 H=100\sqrt{\log N},\qquad
 \tau=N e^{-H},\quad M=\lceil\tau\rceil,\qquad
 m=\lceil 14(\log N)/H\rceil,\quad l=\lceil 2\log N\rceil .
\]
只讨论充分大的 $N$。$T$ 表示右移一格，不用它表示时间。沿 [锥外公式](light-cone.md) 取 $s_0=1/100$、$d_0=1/200$，以及
\[
 S(w)=\sin(s_0 w)\operatorname{sinc}(d_0 w/l)^l .
\]
这是 $\sin(sw)$ 对 $s=s_0+\sum_{j=1}^l V_j$ 的平均，$V_j$ 为独立的 $[-d_0/l,d_0/l]$ 上的均匀变量。

载体取 $A=(b,a)$，其中 $a=by$，$1\le y\le2$。记
\[
 d=1+y^2,\qquad D=Nd,\qquad r=1-D^{-1},
 \qquad v_b=(4N-1)/3,\qquad
 \alpha=\frac{a}{D^2r}.
\]
用 $\Xi_A=(U_A+U_A^*)/2$，$U_A=\theta_{b-1/2,a}$。在联合谱下 $|\Xi_A|\le1$。定义
\[
 G_y(k)=\mathbb E_{\mu_0}[\Xi_A S(\tau\omega)\mid k],\qquad
 h_n(y)=\int_{-\pi}^{\pi}e^{ink}G_y(k)\frac{dk}{2\pi}.
\]
为避免选取依赖不可数参数的例外集，所有用来作谱比较的 $y$ 可以限于区间内的有理数。$h_{-n}=\overline{h_n}$。特别地
\[
 |G_y(k)|\le\int |S(\tau\omega)|\,d\nu_k .
 \tag{3}
\]

## 锥外的附加分母

[锥外公式](light-cone.md) 式 (8) 给出当 $n\ge M$ 时
\[
 h_n(y)=-i\,C_y r^n + O(N\tau^2e^{-n/2}),
 \qquad C_y=\frac{v_b}{2D^2 r}\mathbb E_s\sinh(\alpha s\tau).
\]
确实 $(6e\cdot3/4+|\alpha|)(s_0+d_0)<1/2$。各个固定 $b,y$ 的 Fourier 系数绝对可和，故使用连续的 Fourier 代表。把几何主项先从 $n=1$ 相加，配上负频率，得
\[
 -2 C_y \frac{r\sin k}{1-2r\cos k+r^2}
 =-\frac{v_b\sin k}{1+D(D-1)|1-e^{ik}|^2}
       \mathbb E_s\sinh(\alpha s\tau).
\]
补入的 $0<n<M$ 合计最多 $2M|C_y|=O((M/N)\tau N^{-3/2})$。由 $\alpha\tau=O(N^{-1/2})$、$\mathbb E s=s_0$，一致地有
\[
 \sum_{|n|\ge M}h_n(y)e^{-ink}
 =\tau N^{-3/2}
   \left[\Phi_p(y)+O(e^{-H}+N^{-1})\right],
 \qquad
 \Phi_p(y)=-\frac{4s_0p\,y}{3d^2(1+p^2d^2)} .
 \tag{4}
\]
重要的是 $1+p^2 d^2$ 的零点不在 $d=0$ 上。

## 有限列的快度依赖

对长度 $J\le C_1 M$ 的物理区间，考虑从辅助自旋初值 $Z=2J_{\rm aux}^z$ 开始，逐站应用
\[
 U=\frac{1/2+i b y+\sum_\gamma \sigma^\gamma J_{\rm aux}^\gamma}{\sqrt{Nd}},
 \qquad X\longmapsto U^\dagger(I\otimes X)U,
 \tag{5}
\]
最后取辅助归一迹的结果。它正是右向 $Q_A$ 到前 $J$ 个站点的条件期望，因为余下的尾部嵌入保迹。逆门只把 $y$ 换成 $-y$。以下估计对任何固定 $C_1$ 都成立。

定义标量空间
\[
 \mathcal V_m=\{P(y)/d^{2m}:\deg P\le4m\}.
\]
上述有限列的输出可由系数取值于 $\mathcal V_m$ 的算子逼近，在全区间 $1\le y\le2$ 上归一化 Hilbert–Schmidt 误差至多
\[
 C\sqrt N\, (C_2 m^2 J/N)^{m/2}.
 \tag{5a}
\]
空列直接按常数处理。$C_2$ 不依赖于 $m,b,y,J$。下面证明这个随阶数增长的估计。

把 (5) 的输出按物理 Pauli 正交基分成恒等系数 $E$ 和三个非恒等系数 $V_\gamma$。用辅助共轭作用的 Casimir
$\mathcal C X=\sum_\gamma[J_{\rm aux}^\gamma,[J_{\rm aux}^\gamma,X]]$，直接取物理偏迹得到
\[
 E=I-\frac{\mathcal C}{2Nd},\qquad
 \sum_\gamma\|V_\gamma X\|_2^2=\|X\|_2^2-\|EX\|_2^2 .
 \tag{6}
\]
第二式由共轭等距得到。每个 $V_\gamma$ 的分子对 $y$ 至多一次，分母为 $d$，因为唯一二次项是物理恒等项。$E$ 保持辅助不可约张量秩 $j$，$\mathcal C$ 在该秩等于 $j(j+1)$。$V_\gamma$ 把秩至多 $j$ 送到秩至多 $j+1$，这是共同旋转协变性及物理 Pauli 三维向量表示的张量积规则。因而在秩至多 $j$ 的空间上
\[
 \|E\|\le1,\qquad
 \|(V_\gamma)_\gamma\|\le\sqrt{j(j+1)/N},\qquad
 \|E-I\|\le j(j+1)/(2N).
 \tag{7}
\]
中间的范数取到三个分量的直和中。先前产生的物理因子均可作为旁观张量因子。

称出现非恒等物理 Pauli 的站点为被占站点。初始秩是一。按前 $m$ 个被占站点的位置作正交分组，之后的整个共轭是等距，之前每次被占的算子范数按 (7) 至多 $C m/\sqrt N$。于是有至少 $m$ 个被占站点的总误差至多
\[
 \|Z\|_2\binom Jm^{1/2}(Cm/\sqrt N)^m.
\]
对恰有 $j<m$ 个被占站点的词，固定其位置，在其余位置展开 $E=I+(E-I)$，只保留少于 $m$ 个 $E-I$ 的项。按位置的正交性和同一位置内的三角不等式，舍去部分的范数至多
\[
 \|Z\|_2
 \sum_{j<m}\binom Jj^{1/2}(Cm/\sqrt N)^j
 \sum_{a'\ge m}\binom J{a'}(C m^2/N)^{a'} .
\]
由于 $m^2 J/N\to0$，两个和分别为 $O(1)$ 与 $O((C m^2 J/N)^m)$。取辅助迹是压缩，$\|Z\|_2=\sqrt{v_b}$，这就证明 (5a)。每个保留项的分母为 $d^{j+a'}$，分子次数不超过 $j$。通分后全部属于 $\mathcal V_m$。没有逐词求绝对和，也没有假定 $J$ 固定。

## 锥内的统一逼近

除去一个消失的纯物理项，$h_n$ 是上述有限列的线性泛函。事实上
\[
 h_n(y)=\langle\Xi_A q,T^n S(\tau\mathcal L)q\rangle,\quad
 \Xi_A q-q=\tfrac12(T-I)(Q_A-U_A^{-1}Q_A).
 \tag{8}
\]
纯物理项因固定动量的时间对称性为零。由反向列或关于原点的反射 $\mathsf R$ 有 $U_A^{-1}=\mathsf R U_{(b,-a)}\mathsf R$。对 (8) 用交换恒等式 $(U_A-I)q=(T-I)Q_A$ 得
\[
 U_A^{-1}Q_A=T^{-1}\mathsf R Q_{(b,-a)}.
\]
平移不动的零均值向量为零，故消去 $T-I$ 合法。

对 $|n|<M$，将 $T^n S(\tau\mathcal L)q$ 中的物理演化限制在 $[-4M,4M]$。由 [锥外公式](light-cone.md) 式 (6) 的同一删键估计及反射，范数误差至多 $C\tau e^{-cM}$。截断向量范数至多一，与 $y$ 无关。(8) 中的两个方向各只需取长度至多 $4M+3$ 的条件期望。故从 (5a) 得到某个 $P_{N,k}\in\mathcal V_m$ 满足
\[
 \sup_{1\le y\le2}
 \left|\sum_{|n|<M}h_n(y)e^{-ink}-P_{N,k}(y)\right|
 \le C M\sqrt N\,(C_3 m^2 M/N)^{m/2}
       + C M\tau e^{-cM}
 =O(N^{-4}).
 \tag{9}
\]
最后一式由 $m H\ge14\log N$ 及 $m\log m=o(\log N)$ 得到。这里对低频系数整体控制了快度依赖，未声称单项小。

## 有理函数的距离

对 $1/2\le|p|\le2$ 及所有 $m\ge1$，有
\[
 \inf_{P\in\mathcal V_m}
 \ \sup_{1\le y\le2}|\Phi_p(y)-P(y)|\ \ge\ e^{-60m}.
 \tag{10}
\]
证明如下。给 $P$，取
\[
 L(y)=d^{2m}(1+p^2d^2)(\Phi_p(y)-P(y)).
\]
这是次数不超过 $4m+4$ 的多项式。取 $w^2=-1+i/p$ 的任一平方根，则 $1\le|w|\le2$ 且 $d(w)=i/p$。于是
\[
 |L(w)|=(4s_0/3)|p w|\cdot |p|^{-(2m-2)}
       \ge (2s_0/3)2^{-2m+2}.
\]
对次数 $\le j=4m+4$ 的多项式，在 $1+i'/j$，$0\le i'\le j$，作等距节点 Lagrange 插值。每个分子因子模至多四，分母模为 $j^{-j}i'!(j-i')!$。因而
$|L(w)|\le(8e)^j\sup_{[1,2]}|L|$。再用 $d\le5$ 和 $1+p^2d^2\le101$ 即得 (10)，给出的指数常数留有余量。该论证直接对有限个有理节点成立。

由 (4)、(9)、(10)，对这些有限个节点中至少一个 $y$，
\[
 |G_y(k)|\ge \tfrac12 e^{-60m}\tau N^{-3/2}.
 \tag{11}
\]
这里 $e^{-H}+N^{-1}=o(e^{-60m})$，且 $N^{-4}=o(e^{-60m}\tau N^{-3/2})$。无需选出同一个适用于所有动量的载体，因 (3) 的控制量与标签无关。这一自由度没有改变题目的统一空间常数。

## 回到物理谱

由 (3)、(11) 和 $|S(w)|\le\min(1,s_0|w|)$，$|w|\ge e l/d_0$ 时另有 $|S(w)|\le e^{-l}$，得到
\[
 \nu_k\left\{\tfrac14 e^{-60m} N^{-3/2}
          \le|\omega|\le \frac{e l}{d_0 \tau}\right\}
 \ge \tfrac14 e^{-60m}\tau N^{-3/2}.
 \tag{12}
\]
例如低频部分至多贡献 $(s_0/4)e^{-60m}\tau N^{-3/2}$，高频部分至多贡献 $N^{-2}$。此处 $N$ 固定，$\int |S(\tau\omega)|\,d\nu_k$ 关于 $k$ 连续。理由是每个固定时刻局域传播给出 $F(k,t)$ 的连续性，归一化谱概率随 $k$ 弱连续。具体地，先在几乎处处的动量处由谱定理取概率核，时间特征函数的正定性经稠密时间集和连续性传给所有 $k$，再用 Lévy 连续性定理。固定时刻的空间求和在紧时间集上一致，故时间连续性也成立。故 (11) 代入 (3) 后得到的物理下界对整个闭动量窗都成立，再在每点用同一截断证明 (12)。

任意充分小非零 $k$ 可取 $b=\lfloor |k|^{-1/2}\rfloor$ 覆盖上述窗。吸收常数及对数后得 (1)，从频带下端直接得 (2)。时间窗的比较用 [单侧展宽检验](one-sided-test.md) 式 (11) 后的逐谱比较。

本推导同时给出截断一阶绝对矩 $\int_{\rm band}|\omega|d\nu_k\ge c e^{-60m}N^{-3/2}$。它没有推出在 $|\omega|\asymp |k|^{3/2}$ 上有不消失的谱概率。若能把锥内项的快度依赖在更长的时间中分离，还需评价该项的主导部分才能识别剖面。

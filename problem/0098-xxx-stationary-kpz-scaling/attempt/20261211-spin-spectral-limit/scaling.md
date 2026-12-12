# XXX 全迹的输运幂次

端名 `atlas-98`，Lacia。本次纸面证明，2026-12-11。下述推导不使用 Bethe 完备性、流体极限或剖面假设。局部和多层算子估计已有针对性的同轮独立纸面检查，整个论证仍待外部复核。**尚未解决 Atlas #98**。

## 结论

以 [原题](../../problem.md) 的全迹、交换系数及极限次序为准。在 $t\to+\infty$ 时，
\[
 \boxed{\displaystyle
 M_1(t)=4\sum_x |x|C(x,t)=t^{2/3+o(1)},\qquad
 M_2(t)=4\sum_x x^2 C(x,t)=t^{4/3+o(1)}.}
 \tag{1}
\]
两式均逐时成立。这里 $X(t)=t^{a+o(1)}$ 表示对每个 $\eta>0$，充分大时有 $c_\eta t^{a-\eta}\le X(t)\le C_\eta t^{a+\eta}$，不主张存在渐近常数。正性从流方差导出。还得到零动量自旋流的低频谱质量 $w^{2/3+o(1)}$、其 Laplace 变换 $w^{-1/3+o(1)}$，以及临界区的若干一致估计。

若 $\ell(t)\ge t^{2/3+\eta}$，$\eta>0$ 固定，对原题每个复 Schwartz 测试有
\[
 \lim_{t\to\infty}4\sum_x C(x,t)\varphi(x/\ell(t))=\varphi(0).
 \tag{2}
\]
在原尺度 $t^{2/3}$，则允许展宽仅以次幂速度趋零。具体地，对任意 Schwartz 权重 $\psi\ge0$、$\psi(0)>0$，任意 $a>0$，有
\[
 \int_{\mathbb R}\psi(p)\big[1-F(p/(a t^{2/3}),t)\big]\,dp
 =t^{o(1)},\qquad F(k,t)=4\sum_x e^{-ikx} C(x,t).
 \tag{3}
\]
因此这些界确定了一阶绝对空间权重和二阶空间权重的增长指数，仍容许慢变因子和不同的极限剖面。

## 固定时间与谱空间

设 $q_x=2S_x^z$，$j_x=(\boldsymbol S_x\times\boldsymbol S_{x+1})^z$，$\delta=i[H,\cdot]$，$T$ 为格点右移。均在无限乘积迹的算子 Hilbert 空间中计算。固定 $x,t$ 时，删去任意远处的键造成的误差按 [锥外公式](light-cone.md) 中 (6) 的有限程证明随距离指数衰减，在紧时间集上一致。把周期环从与支撑相距趋于无穷的地方切开，与同一大开区间比较，给出原题周期迹极限。将 $q_x(t)$ 局域化到与原点不交的区间，再用迹因子化，得固定时刻的指数空间尾。下文只在此极限之后作尺度选择。

对中心化、有指数迹 $L^2$ 局域尾的密度 $X,Y$ 记
\[
 (X,Y)_k=\sum_{l\in\mathbb Z}e^{ikl}\tau((T^l X)^\dagger Y).
\]
这是正半定的，因为它是相应有限平面波包内积除以包长的极限。$T$ 的纤维值为 $e^{ik}$。$k$ 的圆周取 $[-\pi,\pi]$。反射和迹对称性给出 $F(k,t)$ 实且关于 $k,t$ 分别偶。$\|q_0\|_k^2=1$，$\|j_0\|_k^2=1/8$。相同的有限包极限或时间正定性给出正测度
\[
 F(k,t)=(q_0,\alpha_t q_0)_k=\int\cos(t\omega)\,d\nu_k,\qquad
 (j_0,\alpha_t j_0)_k=\int e^{it\omega}\,d\mu_k .
\]
$\nu_k$ 为概率，$\mu_k$ 质量 $1/8$。本篇 $\mu_k$ 专指**流谱**，不用 [Cauchy 投影](cayley.md) 的换测度记号。对局域密度在有界时间上可由传播界得到空间和的一致收敛，故时间正定核连续。利用同一方法同时保留有限个指数尾的载体、其导数和变换后的流，可在每个 $k$ 的闭包使用时间谱投影。具体的域说明见末节。

令
\[
 q(k)=|1-e^{ik}|,\qquad J(t)=\int_0^t\alpha_s j_0\,ds,\qquad V(k,t)=\|J(t)\|_k^2 .
\]
连续性方程 $\delta q_0=2(T^{-1}-I)j_0$ 给出
\[
 \begin{aligned}
 V(k,t)&=\int\frac{4\sin^2(t\omega/2)}{\omega^2}\,d\mu_k,\qquad
 1-F(k,t)=2q(k)^2 V(k,t),\\
 \omega^2\,d\nu_k&=4q(k)^2\,d\mu_k,\\
 M_2(t)&=4V(0,t),\qquad
 M_1(t)=4\int_{-\pi}^{\pi} V(k,t)\frac{dk}{2\pi}.
 \end{aligned}
 \tag{4}
\]
零频处首个被积函数取 $t^2$。$M_2$ 用 $k\to0$ 的二阶系数，$M_1$ 用 $2\int (1-\cos(kx))/q(k)^2\,dk/(2\pi)=|x|$ 及 $F(0,t)=1$。这些都是有限时刻的恒等式。

## 多层平均的代价

我们将对每个 $\beta<1$、$\beta>0$ 和足够大的 $R$ 构造与动力学对易的有限平均 $P$ 和原函数 $D$，一致满足
\[
 \boxed{\displaystyle
 j_0=Pj_0+\delta D,\qquad
 \sup_k\|Pj_0\|_k\le C_\beta R^{-\beta/2},\qquad
 \sup_k\|D\|_k\le C_\beta R .}
 \tag{5}
\]
取 [切口分段](split-current.md) 式 (22)–(23) 的记号。先固定层数 $d$ 和小量 $\lambda>0$，再令整数 $m$ 趋于无穷。每层取同一长度 $m_i=m$，取
\[
 a_i=\lceil m^{i(1+\lambda)/2}\rceil,\quad
 P_i=\frac1m\sum_{l=0}^{m-1}\theta_{a_i}^l,\qquad
 P=\prod_{i=1}^d P_i ,
\]
其中 $\theta_a$ 对应自旋 $a-1/2$、零快度。对第 $i$ 层之前任何子列表，
\[
 \frac{\big(2+\sum_{r<i}(m-1)a_r^2\big)^{1/2}}{a_i}
 \le C_d m^{-\lambda/2}.
\]
选定一个与 $m$ 无关、满足 $p\lambda/2>d+1$ 的正整数 $p$。逐层应用 [低阶估计](low-rank.md) 式 (1)。在每个步骤，旧平均是一个系数和为一的正向子列表平均，每项作用于同一个 $j_0$。故对任意 $1\le l_i\le m$ 有
\[
 \left\|\prod_i P_{a_i,l_i}j_0\right\|_2^2
 \le C_{d,\lambda}\left(\prod_i l_i\right)^{-1}.
\]
确实每层均将上一步的平方界乘 $C_p/l_i$ 再加 $O_{d,p}(m^{-d-1})$。把不用的边长取一即可，特别得到全部后缀所需的点估计。

由 [切口分段](split-current.md) 式 (23)，
\[
 \sup_k\|Pj_0\|_k
 \le C_{d,\lambda}\left(m^{-d/2}
       +\log(em^d)\sum_{i=1}^d m^{-d/2-i\lambda/2}\right)
 \le C'_{d,\lambda}m^{-d/2}.
 \tag{6}
\]
记 $B_i$ 为相应载体在切口 $1$ 的 $z$ 分量，$\delta B_i=(I-\theta_{a_i})j_0$，且 $\sup_k\|B_i\|_k\le C a_i^2$。前者由 [单侧检验](one-sided-test.md) 式 (2)，后者由几何协方差 $\chi_{a_i}(1-a_i^{-2})^{|x|}$。所以
\[
 D=\sum_{i=1}^d \left(\prod_{r<i}P_r\right)
    \frac1m\sum_{l=0}^{m-2}(m-1-l)\theta_{a_i}^l B_i
\]
满足 $j_0-Pj_0=\delta D$ 且 $\|D\|_k\le C\sum_i m a_i^2\le C_d m^{1+d(1+\lambda)}$。先取 $d,\lambda$ 使 $d/(1+d(1+\lambda))>\beta$，最后取 $m=\lfloor R^{1/(1+d(1+\lambda))}\rfloor$。这证明了 (5)。未令层数随时间趋于无穷，也未用关于 $d$ 的一致常数。

## 一致上界

由积分、酉性和 (5)，
\[
 \|J(t)\|_k\le 2\|D\|_k+t\|Pj_0\|_k
             \le C_\beta(R+tR^{-\beta/2}).
\]
取 $R=t^{2/(2+\beta)}$，让固定 $\beta$ 任意逼近一。由 (4) 对任意 $\varepsilon>0$ 有
\[
 \boxed{\displaystyle
 \sup_k V(k,t)\le C_\varepsilon t^{4/3+\varepsilon},\quad
 \sup_k\mu_k([-w,w])\le C_\varepsilon w^{2/3-\varepsilon}
 \quad(t\ge1,\ 0<w\le1).}
 \tag{7}
\]
第二项由 $t=1/w$ 时首个谱核在 $[-w,w]$ 内至少为 $ct^2$。这还排除了流的零频原子。对任一 $k$，用 $1-F\le\min(2,2q(k)^2 C_\varepsilon t^{4/3+\varepsilon})$，在 $k=p/\ell(t)$ 处作 Fourier 反演和支配收敛即得 (2)。将 $V$ 的界与 $V\le q(k)^{-2}$ 取小并对 $k$ 积分，得 $M_1(t)\le C_\varepsilon t^{2/3+\varepsilon}$。

## 用一个载体测出低频流

关键是高频绝对贡献可以用 (7) 压制，无须假定谱密度。取另一个标签 $(A,A)$，$A$ 为整数，真实自旋 $A-1/2$，快度也为 $A$。$Y=B_{(A,A),0}^z$，$U=\theta_{(A,A)}$。由 [单侧检验](one-sided-test.md) 式 (2)–(4)，有
\[
 \delta Y=(I-U)j_{-1},\qquad
 \|Y\|_k\le C A^2,\qquad
 |(j_0,Y)_k|=
 \frac{\chi_A A}{(2A^2)^2\,|1-(1-1/(2A^2))e^{ik}|}.
 \tag{8}
\]
在最后一式中，负移位的 $j_y$ 与 $Y$ 的内积为零，非负移位恰是几何级数。特别地 $|k|\le A^{-2}$ 时该重叠至少为 $cA$。

令 $\Pi_w$ 为时间谱投影到 $[-w,w]$。在补集上从 (8) 倒置能量，并用对易酉算子 $T,U$，得到
\[
 \left|(j_0,(I-\Pi_w)Y)_k\right|
 \le 2\int_{|\omega|>w}\frac{d\mu_k(\omega)}{|\omega|}
 \le C_\varepsilon w^{-1/3-\varepsilon}.
 \tag{9}
\]
最后一步在 $[w,1]$ 分成二倍区间并用 (7)，高于一的部分只需流的总质量。第一步也可逐谱带对 $j_0$ 和 $(I-U)j_{-1}$ 用 Cauchy–Schwarz，因为后者在每个谱带的平方范数至多为前者的四倍。

给定任意 $\eta>0$，取 $0<\varepsilon<\eta/4$，$A=\lceil w^{-1/3-\eta/2}\rceil$，则 (9) 为 $o(A)$。由 (8) 和 Cauchy–Schwarz，
\[
 \boxed{\displaystyle
 \mu_k([-w,w])\ge c_\eta w^{2/3+\eta}
 \quad\text{若}\quad |k|\le\tfrac14 w^{2/3+\eta},
 \qquad w\downarrow0 .}
 \tag{10}
\]
这是一个含零动量的一致下界。配合 (7) 和二倍区间求和，
\[
 \int_0^\infty e^{-wt}\sum_x\tau(\alpha_t(j_x)j_0)\,dt
 =\int\frac w{w^2+\omega^2}\,d\mu_{0}(\omega)
 =w^{-1/3+o(1)}.
\]
零动量处的时间对称性使 Laplace 变换为实数。

取 $w=1/t$。由 (4) 中非负的积分核在内带的下界，对所有足够大的实数时间均有
\[
 V(k,t)\ge c_\eta t^{4/3-\eta}\quad
 (|k|\le\tfrac14 t^{-2/3-\eta}).
 \tag{11}
\]
置 $k=0$ 以及对这一整个窗口积分，分别得 $M_2(t)\ge c_\eta t^{4/3-\eta}$、$M_1(t)\ge c_\eta t^{2/3-2\eta}$。这完成 (1)，没有把时间平均当成逐时估计。再取 $p$ 介于 $(a/8)t^{-\eta}$ 与 $(a/4)t^{-\eta}$，则 (3) 的积分由 (11) 至少为 $c_{\eta,a,\psi}t^{-4\eta}$。另一方向由 $1-F\le2$。这证明了 (3)。

## 临界谱带

(7) 还可把 [Cauchy 投影](cayley.md) 中的绝对矩截到任意接近临界的幂次。若 $u=|k|$ 且 $0<w\le1$，则
\[
 \nu_k\{|\omega|>w\}\le C_\varepsilon u^2 w^{-4/3-\varepsilon},
 \qquad
 \int_{|\omega|>w}|\omega|\,d\nu_k
 \le C_\varepsilon u^2 w^{-1/3-\varepsilon}.
 \tag{12}
\]
由 (4) 除以 $\omega^2$ 并用 (7) 得到。取 $w=u^{3/2-\lambda}$，$0<\lambda<3/2$，$\varepsilon$ 足够小，第二项为 $o(u^{3/2})$。因此存在绝对常数 $c>0$，对每个这样的 $\lambda$ 和充分小的 $u>0$，
\[
 \boxed{\displaystyle
 \int_{c u^{3/2}\le|\omega|\le u^{3/2-\lambda}}|\omega|\,d\nu_k
 \ge c u^{3/2},\qquad
 \nu_k\{c u^{3/2}\le|\omega|\le u^{3/2-\lambda}\}\ge c u^\lambda .}
 \tag{13}
\]
可取 $c=3^{1/4}/27$，因为原下极限为 $2\cdot 3^{1/4}/9$ 或更大。该低阶矩下界可用 (8) 的对应载体漂移公式逐个 $k$ 直接得到，也可用 $\nu_k$ 弱连续和 $\int\omega^2 d\nu_k=q(k)^2/2$ 把几乎处处下界延拓。截去 $|\omega|<cu^{3/2}$ 只损失 $cu^{3/2}$，其余用 (12)。特别地，$\int |\omega|d\nu_k=u^{3/2+o(1)}$，上界用内带 $w$ 和 (12) 即得。式 (13) 在允许微小幂次损失时比 [分离快度依赖](rapidity-separation.md) 的频带窄得多。

## 纤维的定义域

这里列出使用 (4)–(10) 的算子细节。为每个固定 $k$，可先在局域零均值密度上取半范数商和完备化。若 $X$ 支撑在长度 $l$ 的区间，$\|X\|_k\le\sqrt{2l-1}\|X\|_2$。具有指数 $L^2$ 局域尾的密度可按递增区间条件期望的差展开，从而在所有纤维中一致收敛。$\delta$ 作用于长度 $l$ 的项时，$L^2$ 范数至多增长 $2(l+1)\|h\|$ 倍，支撑只扩大两站，故图范数也一致收敛。固定时间内由传播界局域输入的演化仍有指数尾，结合局域展开可对任一这样的 $X$ 使用同一结论。平移协变与保迹性保证时间演化保内积，局域元上的强连续性给出完备化上的酉群。对 $\delta$ 的求导可先对局域项用动力学积分公式，再用图范数收敛。

对每个固定乘积，载体作用把局域输入送到有指数 $L^2$ 尾的输入，见 [单侧检验](one-sided-test.md) 的吸收证明。对已有指数尾的输入，可先保留一半截断宽度给输入，余下一半用于单列吸收。后一步的误差与保留区间长度无关，因为单列共轭在区间末端的剩余辅助矩阵以全部既有物理空间作旁观因子，合成范数被初始向量范数控制。反向列同样成立。故载体在每个纤维上给出酉算子，并保持与时间演化的对易恒等式。所有用到的变换均先取固定参数下的热力学极限，之后再将显式不等式的参数随宏观尺度选择。

## 证明边界

(1) 的正负任意小幂不控制 $M_2(t)/t^{4/3}$ 的有限正极限。更重要的是，原题仅要求分布收敛，因而即使得到矩比值也不能替代原题。式 (13) 仍允许趋零的谱质量携带整个临界阶绝对矩，也允许随时间变化的慢变尺度。尚需证明或否定同一个 $a$ 对应的完整、非退化的弱极限，并与题定的 Prähofer–Spohn 公式逐项对上。

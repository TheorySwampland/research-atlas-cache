# 径向一槽的带号自旋

本端 `ising-c2-08`，Lacia。固定模型和 C 的量词见[入口](../ATTEMPT.md)。采用伸缩不变概率、增广网及下列候选输入，包括 07 [位置读数的乘积式 (1)](../../20261211-ising-c4-07-radial-comparison/commutator/power.md)、06 [零参数图收敛 (1)](../../20261211-c4-06-exterior-response/limit/endpoint.md) 与[物理方向](../../20261211-c4-06-exterior-response/light/first.md#固定符号)、02 [有界剖面质量型 (1)](../../20261211-ising-c4-02-entropy/review/internal.md)。乘积稿核对时的 Git blob 为 `d58b13f0`，零参数稿为 `b482affa`。位置算子先测紧剖面，随后才使用真长度的任意光滑紧带。本页不假定未磨光的 $N_p$ 在自旋半阶域。

## 公式

取 $\lambda=\sqrt\kappa$，$Z=\sigma d/\lambda$，$\sigma=\sqrt{\pi/2}$，按[真长度表示 (1)–(2)](../radial.md)在 $\lambda>0$ 使用，且设 $d\ne0$。同时重定标应力标签和 $Z$ 使 $\|d\|=1$。写 $G(g)=\mu(g)$，即在真长度上为 $\nu(g(\lambda\,\cdot\,))$，$\rho(dy)=(d,\nu(dy)d)$ 是均值零、二阶矩一的偶概率。$J=\mathsf M S$，$S$ 为使换轴自旋相位为 $((p-im)/(p+im))^S$ 的静止自旋。$\mathsf M$ 是内部质量，$m$ 是它的谱值。取实 $h\in C_c^\infty(0,\infty)$ 和任意 Schwartz 函数 $g$ 满足 $g(0)=0$。则
$$
 \boxed{\quad
 \langle h(\lambda)Z,J G(g) Z\rangle
   =\frac{\sigma^2}{4}\int_0^\infty
       \frac{h'(\lambda)}{\lambda^3}
       \int\!\big[(x^2+\lambda^2)g'(x)-2x g(x)\big]_{x=\lambda y}
                                                    \rho(dy)d\lambda .
 \quad}                                                            \tag{1}
$$
左侧为 $\mathcal V,\mathcal V^*$ 配对，$\mathcal V=\operatorname{Dom}\mathsf M$ 取质量图范数。**这一步不要求 $Cd=0$**，也不要求 $J h(\lambda)Z$ 自身属于 $\mathcal V^*$。固定 $\lambda$ 后的微分正是 02 [圆周式 (5)](../../20261211-ising-c4-02-entropy/audit/circle.md) 的向量场，作用半径等于真长度。

若再有 $Cd=0$ 于角型域的反对偶，则按[三半阶约化 (2)](../ward/trace.md)，$J_d=d\mathcal H$ 在质量和伸缩的共同标架中为一枚常单位向量 $e$，$\mathfrak r e=e$，$\mathfrak r$ 为横反射。记
$$
 \begin{gathered}
     N_p=G(1-e^{ipx})Z,\qquad H(m)=1+m^2,\qquad D=m\partial_m,\\
     n(m)=\langle e,N_1(m)\rangle
       =\int\frac{|y|}{2m}\log\frac{m+|y|}{|m-|y||}\,\rho(dy),\qquad
     F(m)=H(m)n(m)-1 .
 \end{gathered}
$$
$n$ 的对数公式见[高质量换轴 (3)](../crest/phase.md)，只需其约化部分。下式在开半轴按分布读，
$$
 \boxed{\qquad
          4im\,\langle e,S N_1(m)\rangle=-(1+D)F(m).
       \qquad}                                                      \tag{2}
$$
左侧定义为先截断 $|S|\le k$ 再令 $k\to\infty$ 的分布极限。这里可去掉所有额外角正则性假设。特别 $e$ 可以不在 $S$ 的算子域中。

## 乘子极化

先取实紧支 $g$。若 $f_i$ 为在零点消失的实光滑紧支剖面，置 $F_i=G(f_i)$，
$$
 B_{ij}=G(x f_i'f_j'-(f_i f_j)')+G(f_i')F_j+G(f_j')F_i .
$$
由 06 零参数图收敛，$F_i Z_r\to F_i Z$ 于 $\mathcal V$，$J F_i Z_r\to J F_i Z$ 于 $\mathcal V^*$。每一 $F_i$ 保持这两个图空间并在其上有界。$B_{ij} Z_r\to B_{ij}Z$ 在底空间强收敛，因 $B_{ij}$ 在小长度为 $O(\lambda^2)$，由 $\mu(x)=0$ 及二阶 Taylor 上盖，且 $Z_r-Z=-v_r\to0$ 于正长度。故 07 乘积式在 $r\to0$ 时传到 $Z$，右边的 $2ir$ 项消失。极限仍在质量图和 $J$ 的反对偶图，可对质量与自旋共同截断后用闭性。实结构保持 $J,Z,F_i$，故实测试间的配对实对称。

对 $n\ge2$，记
$$
 L_i=\left\langle \left(\prod_{k\ne i}F_k\right)Z,J F_i Z\right\rangle ,
 \qquad
 b_{ij}=\left\langle Z,B_{ij}\left(\prod_{k\ne i,j}F_k\right)Z\right\rangle .
$$
后者按正长度带积分，两端均绝对收敛。则
$$
                     2L_i=\sum_{j\ne i} b_{ij}.                    \tag{3}
$$
$n=2$ 用 07 [调和波双对易子 (1)](../../20261211-ising-c4-07-radial-comparison/wave/transfer.md) 取两端参数同时趋零，或直接用 06 [转动型 (2)](../../20261211-c4-06-exterior-response/light/current.md) 并保留前述图收敛。$n\ge3$ 时将 $J$ 移到乘积上，以乘积式展开，
$$
       L_i=\sum_{j\ne i}L_j-\sum_{\substack{j<k\\j,k\ne i}} b_{jk}.
$$
对 $i$ 求和并除以 $n-2$ 得 $\sum L_i=\sum_{j<k} b_{jk}$，回代即得 (3)。这里只在两端已经落入图空间后移动 $J$，没有把裸 $Z$ 放入 $J$ 域。

于是对 $P(0)=0$ 的光滑函数与 $F=G(f)$，
$$
   2\langle P(F)Z,J G(g)Z\rangle
       =\langle Z,P'(F) B_{fg}Z\rangle .                            \tag{4}
$$
从多项式到光滑函数用 07 乘积稿末节的图逼近，在 $F$ 的固定谱盒内作 $C^3$ 一致逼近即可。

## 真长度极限

取实光滑紧支 $\chi$ 在零附近恒一，$f_R(x)=x^2\chi(x/R)^2$，$F_R=G(f_R)$，$P(t)=h(\sqrt t)$ 在 $t\le0$ 取零。$F_R$ 在每个交换谱点趋于 $\lambda^2$，且 $|f_R'|^2\le C f_R$。对 $u_R=P(F_R)Z$，由 $P$ 的支撑远离零以及 $F_R\le C\lambda^2$，有普通范数的支配收敛。它们在 $\mathcal V$ 有界。确实 02 [调和能量式](../../20261211-ising-c4-02-entropy/harmonic.md) 在乘子上的链式法则给
$$
     \|\mathsf M u_R\|^2
         =\langle Z,|P'(F_R)|^2(G((f_R')^2)-G(f_R')^2) Z\rangle .
$$
对固定 $R$，先取多项式，按同一短长度截断证明，两个乘子均为 $O_R(\lambda^2)$，端项消失。再以图逼近得光滑版。被积乘子至多 $C\mathbf1_{\lambda\ge c}$，因为 $P'(F_R)$ 的支撑上 $F_R$ 有界且离零。故 $u_R$ 在 $\mathcal V$ 弱收敛至 $h(\lambda)Z$，已足以传递 (4) 左端。

右端在同一支撑上有 $|G(f_R')|\le C\sqrt{F_R}$，且 $x f_R'g',f_R'g,f_R g'$ 对紧支 $g$ 一致有界。因而可用同一个支配收敛，$G(f_R')\to2G(x)=0$，$P'(F_R)\to h'(\lambda)/(2\lambda)$，得到 (1)。对 Schwartz 的 $g$ 使用光滑紧截断，右边仍受相应迅降上盖控制，左边用 06 零参数稿的图连续性。复函数由第二槽线性恢复。

## 在质量轴上读取

附加 $Cd=0$。将 (1) 用于 $h(\lambda)=\lambda(\mathcal H a)(\lambda)/\sigma$，$a$ 为实光滑正质量紧带测试。此 $h$ 在零处为 $O(\lambda^3)$，在无穷端迅降，先两端截断再解限即可。具体地，左侧由三半阶径向质量型
$\int(|(\mathcal H a)'|^2+2|\mathcal H a|^2/\lambda^2)d\lambda$ 控制截断误差。右侧括号至多 $C_g(\lambda^2+\lambda)$，可积。三半阶核的恒等式为
$$
  (\lambda\mathcal H a)'(\lambda)=
               \sqrt{2/\pi}\,\lambda\int_0^\infty m a(m)\sin(m\lambda)\,dm .
$$

取 $g$ 为 $1-e^{ipx}$ 对 $p>0$ 的光滑紧带叠加。只用奇部 $-i\sin(px)$，偶部在两侧都因反射而为零。由伸缩 $N_p(m)=N_1(m/p)$，按 $p$ 和 $m$ 的紧带测试可归约到 $p=1$ 的分布。具体在 $|S|\le k$ 上先配对，令 $k\to\infty$，左边有极限是因为叠加后落在 06 的图域。也可在 $p=1$ 直接验证截带分布的极限。写
$$
        U(m)=R(m)N_1(m),\qquad
        R(m)=\left(\frac{1-im}{1+im}\right)^S\mathfrak r .
$$
按 [02 换轴式 (3)](../../20261211-ising-c4-02-entropy/balance/vector.md) 和 [07 的图解析性](../../20261211-ising-c4-07-radial-comparison/wave/speed.md#换轴后的有理项)，$U$ 在质量对数上局部有一阶平方可积导数。事实上伸缩 $U_p(m)=U(m/p)$ 在底空间可微，故有此弱导数。有限自旋上 $R'=-2iS R/H$，从而
$$
       2i\langle e,S N_1\rangle
         =\langle R e,H U'\rangle-H n'                              \tag{5}
$$
右端确为分布极限，截断与 $R$ 对易。于是可以对任意正 $p$ 伸缩此分布，(1) 的叠加等式认出它在 $p=1$ 的值。

置 $\phi(t)=\int\cos(ty)\rho(dy)$。在 (1) 上述 $h$ 中代入奇部，得
$$
  4i\langle e,S N_1(m)\rangle
          =\int_0^\infty\sin(m\lambda)
                \big(\phi(\lambda)-\phi''(\lambda)+2\phi'(\lambda)/\lambda\big)
                  d\lambda .
$$
在 $\lambda$ 内的两项用分布 Fourier 变换，
$$
   \int \frac{(1+y^2)m}{m^2-y^2}\,\rho(dy)-2m n(m)
     =\frac1m-\left(\frac1m+m\right)(m n(m))'-2m n(m).
$$
这里第一个积分在每个 $y$ 上按主值读。为核验，可先乘 $e^{-\epsilon\lambda}$，用正质量紧带测试，其正弦变换迅降，故二阶矩足以取极限。对数核的分布导数给 $(m n)'=-\int y^2/(m^2-y^2)\,d\rho$，也可从固定 $y$ 的普通对数核分部积分，局部一次范数由 $1+y^2$ 统一支付。乘 $m$ 后整理即得 (2)。

## 相位和导数的相容性

令 $E(m)=H(m)U(m)-e$。投影到 $d$ 的三半阶公式给 $\langle e,E(m)\rangle=0$，用[换轴主项 (2)](../crest/phase.md)的投影计算即可，这一步不需 $Cv_1$ 在底空间。合并 (2)、(5) 得
$$
 \boxed{\qquad
     (D-1) F=2\langle R e-e,D E\rangle ,
     \qquad F=\langle e,R e\rangle-1+\langle R e-e,E\rangle .
 \qquad}                                                             \tag{6}
$$
左边原先只按分布理解，现在 $F\in H^1_{\rm loc}(0,\infty)$。$U$ 关于 $m$ 的图解析性也给 $E$ 的逐段光滑性，所以 $F$ 至少有连续一阶导数。没有据此断言 $R e$ 随 $m$ 光滑。$Cv_1$ 只在要把 $E$ 当作全质量轴的二次向量时才需额外控制。

**交叉核对。** 02 端[同一配对 (1)、(4)](../../20261211-ising-c4-02-entropy/pencil/derivative.md)同期独立给出 (1)–(2) 及全轴导数界。其[一般角密度](../../20261211-ising-c4-02-entropy/pencil/density.md)不需 $Cd=0$ 即可在可无穷回归测度上得带权平方可积密度。这里 (6) 保留换轴相位，另与[换轴后的带号消去 (2)](../pencil/shift.md)配套使用。

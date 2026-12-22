# 载体共谱的 Cauchy 投影与临界频率矩

2026-12-11，端名 `atlas-98`，Lacia。本文为纸面推导，待独立复核。有限自旋同切口交换是输入，所有时间和空间量都在全迹热力学极限中定义。本文得到物理频率一阶绝对矩的临界幂次下界，尚未证明该矩由临界频带承担。

## 结论

记 $q_0=2S^z_0$，$T$ 为向右平移一格，$\alpha_t=e^{it\mathcal L}$ 为题定 Heisenberg 演化在全迹 $L^2$ 上的实现。以 $q_0$ 为单位源，$(T,\mathcal L)$ 的谱变量为 $(e^{ik},\omega)$，联合概率为 $\frac{dk}{2\pi}\nu_k(d\omega)$。取 $k\in(-\pi,\pi]$。因此 $\int e^{it\omega}d\nu_k=4\sum_x e^{-ikx}C(x,t)$。本节的逐动量结论都允许零测例外。

\[
\boxed{\displaystyle
 \operatorname*{ess\,liminf}_{k\to0}
 \frac{\int|\omega|\,d\nu_k(\omega)}{|k|^{3/2}}
 \ \ge\ \frac{2\,3^{1/4}}9 .}
\tag{1}
\]

推导还给出连续参数族 $Y_x$ 的精确正锥投影律和若干临界尺度下不消失的双标签约束。这里 $x$ 是快度，涉及晶格位置时另用 $j$。正锥律不能按 Cauchy 条件转移核闭合，下文给出在宏观极限仍有效的否决。

## 同切口输入

下列链接指向旧单元固定提交 `ab41c25`。这里用 [半链因子分解与交换变换][boundary]、[两载体换序][exchange]、[有限快度词][word]、[时间对易][dynamics] 及 [基本快度导数][derivative]。不需要旧单元的大时间界、Bethe 完备性或经典流的收敛假设。为使依赖可查，以下列出使用的具体事实及基本自旋碰撞的证明。

取标签 $A=(b,a)$，其中 $b=s+1/2\in\{1,3/2,2,\ldots\}$，$a\in\mathbb R$。记
\[
 U_A=\theta_{s,a},\qquad Q_A=2B^z_{s,a;0},\qquad
 v_b=\|Q_A\|^2=\frac43\left(b^2-\frac14\right).
\]
此处 $\theta_{s,a}$ 的第一下标是实际自旋，相当于[单侧检验](one-sided-test.md)的 $\theta_{(b,a)}$。基本标签 $(1,x)$ 简记为 $U_x,q_x$。于是 $U_0=T$。所有 $U_A$ 在迹空间上为相互对易且与 $\alpha_t$ 对易的酉算子。自旋守恒给出
\[
 (U_A-I)q_0=(T-I)Q_A,\qquad
 \left.\partial_x U_x\right|_{0}=-2i\mathcal L T
 \tag{2}
\]
其中导数先取在局域源上。后文只需在 $q_0$ 上的导数。第一式也可由交换两个标签时总自旋不变得到。基本门在零快度为交换，故基本载体就是物理自旋。基本电荷为 $2H$ 加标量，确定第二式的系数。

对任意有序标签表 $A_1,\dots,A_m$，第 $j$ 个切口自旋取
\[
 U_{A_1}\cdots U_{A_{j-1}}\boldsymbol B_{A_j;0}.
\]
这些因子相互对易并处于乘积归一化迹态。此结论来自逐次使用同一半链分解，允许标签重复。交换两个相邻标签时，前缀作用在两载体的 RLL 换序公式上，给出两相邻因子经酉门的共同共轭，后续因子因 $U_A$ 对易而不变。沿原来的标签跟踪自旋线时去掉置换，得到不含张量因子置换的 $R$ 矩阵。对自旋 $s$ 和基本自旋，除无关的标量相位和快度符号，门为
\[
 G(d)=\frac{1/2+i d+\sum_{\gamma}S^\gamma\otimes\sigma^\gamma}
 {\sqrt{b^2+d^2}},\qquad d=x-a .
\]
这是基本 Lax 门，两个总自旋通道的实部算子 $1/2+\boldsymbol S\cdot\boldsymbol\sigma$ 的本征值为 $\pm b$。单次部分迹有
\[
 \operatorname{tr}_{1/2}\big[G(d)(S^\eta\otimes I)G(d)^*\big]
 =\frac{(1/4+d^2)S^\eta+\sum_\gamma S^\gamma S^\eta S^\gamma}{b^2+d^2}
 = r_A(x)S^\eta ,
 \qquad r_A(x)=1-\frac1{b^2+(x-a)^2}.
 \tag{3}
\]
末步利用 $\sum_\gamma [S^\gamma,[S^\gamma,S^\eta]]=2S^\eta$。换用逆门也成立。

把 $A$ 放在列表 $(A,x_1,\ldots,x_m)$ 首位，逐次移到末位。原来首位的自旋与换序后同一标签的自旋分别是 $Q_A$ 与 $U_{x_1}\cdots U_{x_m}Q_A$。在原乘积坐标中，后一自旋是同一根线顺次和 $m$ 个不同基本因子碰撞后的像。逐次迹掉共轭最内层独有的基本因子，每次用 (3)，得到
\[
 \frac{\langle Q_A,U_{x_1}\cdots U_{x_m}Q_A\rangle}{v_b}
 =\prod_{j=1}^m r_A(x_j).
 \tag{4}
\]
独立性只用于不同的基本因子。若一个词中有逆变换，通常两根线在同一因子上的共轭都要保留，这时不能用 (4) 分拆。

## 正锥投影

在 $q_0$ 的联合循环空间上取谱实现，记概率测度为 $\mu_0$，酉算子和谱函数用相同符号。有限或可数多个标签足够，下文涉及的极限可沿任意给定序列。$T$ 对 $q_0$ 的谱为均匀圆周测度。全迹空间的平移不动向量只有常数，这由局域可观测量的远距迹因子化及稠密性推出。因此式 (2) 第一式迫使 $Q_A$ 属于这个循环空间，投影到正交补时的解为零。定义
\[
 d\rho=\frac{d\mu_0}{|1-T|^2},\qquad
 d\mu_A=\frac{|1-U_A|^2}{v_b}\,d\rho .
 \tag{5}
\]
$\rho$ 是 $\sigma$ 有限测度，$\mu_A$ 是单位源 $Q_A/\sqrt{v_b}$ 的谱概率。特别地 $d\mu_A\le4\,d\rho/v_b$。

设
\[
 Y_x=i\frac{1+U_x}{1-U_x},\qquad Y_0=-\cot(k/2).
\]
由 (4)，在 $\mu_A$ 下 $U_x$ 具有以 $r_A(x)$ 为中心的单位圆盘 Poisson 测度，因为其所有非负整数矩为 $r_A(x)^m$，负整数矩由共轭给出。取 $A=(1,0)$ 排除 $U_x=1$ 的 $\rho$ 原子。取 $A=(1,x)$ 时 $U_x$ 均匀，(5) 直接给出每个 $Y_x$ 在 $\rho$ 下的边缘为 $dy/(4\pi)$。

对 $t_j\ge0$，令 $f_j(u)=\exp(it_j i(1+u)/(1-u))$。在开圆盘内其模至多为一。先取 $f_j(\eta u)$，$0<\eta<1$，由绝对收敛幂级数和 (4) 得到期望等于 $\prod_j f_j(\eta r_A(x_j))$。令 $\eta\uparrow1$ 用有界收敛，得到
\[
 \boxed{\displaystyle
 \mathbb E_{\mu_A}\exp\!\left(i\sum_j t_jY_{x_j}\right)
 =\exp\!\left(-\sum_j t_j\,w_A(x_j)\right),\qquad
 w_A(x)=2\big(b^2+(x-a)^2\big)-1 .}
 \tag{6}
\]
因此每个非负线性组合是中心 Cauchy 变量，尺度为相应的尺度线性组合，全零组合退化为零。式 (6) 没有给出混合正负系数的特征函数。

## 条件一阶矩

写 $D=b^2+a^2$，$r=1-D^{-1}$，$q(k)=|1-e^{ik}|$。由 (4) 和 (5)，在 $\mu_A$ 下 $T$ 的谱相对 $dk/(2\pi)$ 的密度为
\[
 P_r(k)=\frac{1-r^2}{|1-r e^{ik}|^2}
       =\frac{2D-1}{1+D(D-1)q(k)^2}.
 \tag{7}
\]
从 (2) 在 $q_0$ 上的导数，$(U_h-T)/h$ 在 $\mu_0$ 概率意义下趋于 $-2i\omega T$。由绝对连续性，在 $\mu_A$ 概率意义下也成立。后者的差商在 $L^2(\mu_A)$ 中有界。确实，
\[
 \|(U_h-T)Q_A\|^2
 =2v_b-2\operatorname{Re}\langle U_hQ_A,TQ_A\rangle .
\]
右端可在标签 $(A,h,0)$ 的同一有限乘积代数中计算，分别将 $A$ 和 $h$ 移至所需位置即可。矩阵门均在实快度处光滑，故这是非负光滑函数，在零处取零，量级至多 $O_A(h^2)$。这也证明 $\omega\in L^2(\mu_A)$，且差商在 $L^1(\mu_A)$ 中收敛。

对 $n\ge1$，由 (4) 得 $\mathbb E_{\mu_A} U_h T^{n-1}=r_A(h)r^{n-1}$。在零处微分，
\[
 \mathbb E_{\mu_A}[\omega T^n]=-i\,aD^{-2}r^{n-1}.
\]
零阶矩 $\mathbb E_{\mu_A}\omega=0$ 来自自伴源的时间谱对称性，负阶矩取共轭。比对 Fourier 系数可得
\[
 \boxed{\displaystyle
 \mathbb E_{\mu_A}[\omega\mid k]=-\frac{2a\sin k}{2D-1}.}
 \tag{8}
\]
这也复现了旧稿 [单一载体的初始漂移][time]。在 $Y_0=y$ 坐标，$Y'_0=-(1+y^2)\omega$ 为概率意义下的快度导数，在有界 $y$ 区间有
$\mathbb E_{\mu_A}[Y'_0\mid Y_0=y]=-4ay/(2D-1)$。全空间无需假定 $Y'_0$ 可积。

由物理源的反射和时间对称性 $\mathbb E_{\mu_0}[\omega\mid k]=0$。将 (7)–(8) 用 (5) 换回物理源，
\[
 \mathbb E_{\mu_0}\!\left[\big(|1-U_A|^2-2\big)\omega\mid k\right]
 =-\frac{2v_b a \sin k\,q(k)^2}{1+D(D-1)q(k)^2}.
 \tag{9}
\]
因 $\big||1-U_A|^2-2\big|\le2$，得到
\[
 \int|\omega|\,d\nu_k\ \ge\
 \frac{v_b|a\sin k|\,q(k)^2}{1+D(D-1)q(k)^2}.
 \tag{10}
\]
只取半整数 $b$ 和有理 $a$ 的可数族即可同时去掉零测例外。先在给定 $D$ 下令 $a^2\sim D/3$，$b^2\sim 2D/3$，再令 $Dq(k)\to\sqrt3$，用最邻近的允许值实现。因 $v_b|a|\sim8D^{3/2}/(9\sqrt3)$，即得 (1)。上述比例最大化 $b^2|a|$ 在 $b^2+a^2=D$ 下的主项和 $x^{3/2}/(1+x^2)$。

由 Fatou 引理，对非负 Schwartz 权重 $\psi$，有
\[
 \liminf_{\varepsilon\downarrow0}
 \int_{\mathbb R}\psi(p)
 \int_{\mathbb R}\frac{|\omega|}{\varepsilon^{3/2}}\,
 d\nu_{\varepsilon p}(\omega)\,dp
 \ge\frac{2\,3^{1/4}}9 \int_{\mathbb R}|p|^{3/2}\psi(p)\,dp .
 \tag{11}
\]
(11) 单独允许临界缩放后的谱概率趋于 $\delta_0$。例如一族对称概率把 $|k|$ 的质量等分放在 $\pm q(k)/\sqrt{2|k|}$，其余留在零，则兼有 $\int\omega^2=q(k)^2/2$ 和 (1) 的下界，但 $\omega/|k|^{3/2}$ 依概率趋零。这只是对矩推理的检验，未给它赋予链的联合谱。

## 宏观位移

令 $Z_s^{(N)}=Y_{\sqrt N s}/N$，$\rho_N=\rho/N$。各 $Z_s^{(N)}$ 在 $\rho_N$ 下仍有边缘 $dy/(4\pi)$。取 $b_N/\sqrt N\to\beta>0$，$a_N=\kappa\sqrt N$。根据 (5)–(6)，在同一概率 $\mu_{A_N}$ 下每个 $Z_s^{(N)}$ 的尺度为
\[
 w_{N,s}=2\big(b_N^2/N+(s-\kappa)^2\big)-1/N
 \ \longrightarrow\ w_s=2\big(\beta^2+(s-\kappa)^2\big),
 \qquad \frac{d\mu_{A_N}}{d\rho_N}\le\frac{4N}{v_{b_N}} .
\]
令 $E_s=\{|Z_s^{(N)}|\le L\}$，$L>0$。由于 $\rho_N(E_s)=\rho_N(E_0)<\infty$，其对称差的两个方向有相同测度。于是
\[
 \liminf_{N\to\infty}\rho_N(E_s\triangle E_0)
 \ge\frac{2\beta^2}{3}
 \left|\frac2\pi\arctan\frac{L}{w_s}
 -\frac2\pi\arctan\frac{L}{w_0}\right|.
 \tag{12}
\]
取 $\beta=\kappa=1,L=4$，右端为 $\frac{2}{3\pi}|s|+O(s^2)$。对每一宏观快度都只取了一个固定尺度的基本载体，巨标签仅作有界权重。该非零位移针对快度参数，不能将 $\sqrt N s$ 的差商无误差地当作零快度处的微观导数。

## Cauchy 转移核的障碍

对两个基本标签 $a,b$，记 $d=b-a$，$r=d^2/(1+d^2)$。另一个可直接读取的条件恒等式为
\[
 \mathbb E_\rho\!\left[\frac1{Y_b+i}\ \bigg|\ Y_a=y\right]
 =\frac1{y+i+2id^2}.
 \tag{13}
\]
这里对 $\sigma$ 有限边缘按概率核取条件期望。证明时用 $\mu_{(1,a)}$ 作基点，它只按 $Y_a$ 重加权。对 $U_a^j q_a$ 的正交族投影 $U_b q_a$。$j<0$ 项由 (4) 中 $r_{(1,a)}(a)=0$ 消失，$j=0$ 项为 $r$。对 $j\ge1$，把一根 $b$ 线依次越过 $j+1$ 根 $a$ 线，在乘积迹中，首处由原 $a$ 线传入 $b$ 线的系数 $1-r$，中间传递 $j-1$ 次每次系数 $r$，第 $j$ 处向 $a$ 线传回的系数为 $1-r$。这是逐次对不再碰撞的因子做部分迹的精确结果。等价地用两个有序表 $(a^{j+1},b)$ 和 $(b,a^{j+1})$ 做两点迹，外侧未标记的门依次消掉，剩下同一单线计算。所得条件均值为
\[
 \mathbb E_\rho[U_b\mid U_a=u]
 =r+\frac{(1-r)^2u}{1-ru}.
\]
代入 $1-U_x=2i/(Y_x+i)$ 即得 (13)。

若只看两标签及两个基本基点，以下候选也满足 (6) 和 (13)，其中 $P_c^{\rm C}(z)=c/(\pi(c^2+z^2))$，
\[
 \frac{dy}{4\pi}\,P^{\rm C}_{2d^2}(y'-y)\,dy' .
 \tag{14}
\]
确实在 $a$ 基点，$Y_a$ 为标准 Cauchy，$Y_b-Y_a$ 可取独立、尺度 $2d^2$ 的 Cauchy。反过来也成立。上半平面的 Poisson 公式给出 (13)。

然而 (14) 不可能给出所有标签对的联合边缘。它在 $Z^{(N)}$ 坐标同样将步长 $h$ 配到尺度 $2h^2$。对任意非恒定紧支撑 Lipschitz 函数 $f$，
\[
 \int |f(y+u)-f(y)|\,dy \le
 \min\{|u|\|f'\|_1,2\|f\|_1\}.
\]
对 $u$ 按 $P^{\rm C}_{2h^2}$ 积分，结果为 $O_f(h^2\log(1/|h|))$。把单位区间等分 $m$ 段，先用 $L^1$ 三角不等式再令 $m\to\infty$，则端点差的积分为零。这与 (14) 在单位步长时的严格正值矛盾。

即使仅假设所有宏观两标签对的 $\rho_N$ 推前测度依稀收敛至 (14)，同一矛盾仍成立。先固定 $m$，对每个 $L^1$ 差值用
$|f(y)-f(y')|-|f(y)|-|f(y')|$
分离出紧支撑连续项，其余两项由固定边缘确定，故可先取 $N\to\infty$ 再取 $m\to\infty$。此外 (12) 的线性下界已与 (14) 的小步长位移不相容。正锥公式给出的投影没有消去混合符号的谱相关。

[boundary]: https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/boundary-spin-transform.md
[exchange]: https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/cut-rapidity-chain.md
[word]: https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/finite-rapidity-network.md
[dynamics]: https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/boundary-transform-dynamics.md
[derivative]: https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/critical-transform-product.md
[time]: https://github.com/TheorySwampland/xxx-spin-chain/blob/ab41c25f91c1c3522ef7be2568fd4ddf98aee507/research/xxx-stationary-kpz-scaling/work/boundary-spin-time-law.md

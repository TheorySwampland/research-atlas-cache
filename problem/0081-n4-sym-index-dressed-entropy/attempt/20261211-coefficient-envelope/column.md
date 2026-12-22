# 整列加格的带符号上界

2026-12-11，`atlas-81`。解析推导，待独立复核。本节研究 [Atlas #81](../../problem.md) 的 Macdonald 展开中一个多次乘 $p_1$ 的矩阵元。对每行恰好加一格的指定端点，保留全部合法次序的和，证明相位偏移可使单一路径放大的现象在完整和的上界中消失。整数斜率时还能处理任意行子集的小相位偏移。文末说明距原题还差什么。

## 对象与结论

记 $v,t$ 为 Macdonald 参数，物理角势可取 $v$，一个标量势取 $t$。此处 $p_1$ 为对称函数的一次幂和。沿用第一单元 [creation shuffle](https://github.com/TheorySwampland/n4-sym-superconformal-index/blob/faa4c89fcad3701431f713afc04fc45e827e1ef6/research/n4-sym-index-dressed-entropy/work/ward-native-creation-shuffle.md) 的平衡 Pieri 边。为固定全部约定，直接定义矩阵 $\widetilde M$ 在至多 $N$ 行的分拆上如下。对合法加格有

\[
\begin{aligned}
 F(a,d)&=\frac{(1-v^a t^{d-1})(1-v^{a-1}t^{d+1})}
 {(1-v^a t^d)(1-v^{a-1}t^d)},\\
 \widetilde M_{\mu+e_i,\mu}
 &=\prod_{j<i}\sqrt{F(\mu_j-\mu_i,i-j)}
   \prod_{j>i}\sqrt{F(\mu_i-\mu_j+1,j-i)} .
\end{aligned} \tag{1}
\]

其它项为零。平方根在严格双圆盘中按常数项 $1$ 选取，出现的 $a,d$ 总是正整数。改回普通 $P$ 基时每步乘上端点对角因子，整列的两个端点仅差行长的共同平移，故整列系数不变。下文只用 (1)。

固定任意实数 $k>0,\ \kappa\in\mathbb R$，令

\[
\begin{gathered}
 \phi=\frac{\pi}{k+1},\qquad
 \beta,\eta>0,\qquad s=\beta+k\eta,\qquad
 v=e^{-\eta+i\phi},\quad t=e^{-\beta+i(\phi-\pi)+i\kappa s},\\
 \nu_i=\lfloor k(N-i)\rfloor,\qquad
 S_N=(\widetilde M^N)_{\nu+(1^N),\nu}.
\end{gathered} \tag{2}
\]

先取所有整数秩的上极限，再让 $s\downarrow0$，$\beta,\eta$ 可任意按 (2) 取值。设 $\operatorname{sinc} u=\sin(u)/u$ 且在零处延拓为 $1$，定义

\[
\begin{aligned}
 c_\phi(\xi)&=\frac{\cosh((\pi/2-\phi)\xi)}{\cosh(\pi\xi/2)},\\
 I_\phi(0)&=\frac{\pi(\pi-\phi)}2,\\
 I_\phi(\kappa)&= I_\phi(0)+
 \frac{-\kappa^2(\pi-\phi)^2/2+
  2\sum_{\ell\ge1}\operatorname{sinc}^2(\ell\phi)
  (1-c_\phi(2\ell\kappa))/(2\ell)^2}{1+\kappa^2}.
\end{aligned} \tag{3}
\]

**整列定理。** 约定 $\log0=-\infty$，则

\[
 \boxed{\limsup_{s\downarrow0}\limsup_{N\to\infty}
       \frac{s}{N}\log\left|\frac{S_N}{N!}\right|
          \ \le\ I_\phi(\kappa)\ \le\ \frac{\pi(\pi-\phi)}2.} \tag{4}
\]

当 $\kappa\ne0$ 时第二个不等号严格。没有断言第一个不等号取等。$N!$ 是全排列个数，保留这个归一化对次序的比较很重要。

**竖条推广。** 当 $k$ 为正整数时，存在 $\kappa_0(k)>0$，对每个固定 $|\kappa|<\kappa_0(k)$ 及任意 $E_N\subseteq\{1,\ldots,N\}$、$r_N=|E_N|\to\infty$，有

\[
 \limsup_{s\downarrow0}\limsup_{N\to\infty}
 \frac{s}{r_N}\log
 \left|\frac{(\widetilde M^{r_N})_{\nu+\mathbf1_{E_N},\nu}}{r_N!}\right|
 \le I_\phi(\kappa).
 \tag{5}
\]

行集合可依赖 $s$，只要求在每个固定的 $s$ 上满足上述秩极限条件。

## 整列恒等式

记 $x_i=v^{\nu_i}t^{N-i}$，令

\[
 K(z)=\frac{(1-(v/t)z)(1-tz)}{(1-vz)(1-z)},\qquad
 \mathcal S(x_1,\ldots,x_N)=\sum_{\sigma\in\mathfrak S_N}
                 \prod_{p<q} K(x_{\sigma_p}/x_{\sigma_q}).
 \tag{6}
\]

对 $i<j$，令 $a=\nu_i-\nu_j,\ d=j-i$。若先加上行再加下行，(1) 中这两行之间的因子相乘得 $F(a+1,d)=K(x_i/x_j)$。反序则为 $F(a,d)=K(x_j/x_i)$。非法排列必将至少一对相邻等长行反序，乘积中出现 $K(t^{-1})=0$。这里取 $s$ 足够小，分母无零点的检查见下。因此 $S_N=\mathcal S(x_1,\ldots,x_N)$。这些等式逐对成立，不需要假设不同次序有相同相位。

作为独立变量的函数，$\mathcal S$ 在 $x_i=x_j$ 的极点可去。通分后所有的差只产生一个 Vandermonde，余下分母可取 $\prod_{i\ne j}(x_j-vx_i)$，通分分子交错，故被 Vandermonde 整除。这也给出多点同时重合时的延拓。于是可以在避开 $x_i/x_j=v^{\pm1}$ 的区域上对完整和使用次平均性质。

采用对数坐标 $u+i(y-\kappa u)$。这里 $u=\log|x|,\ y=\arg x+\kappa u$，相位按模 $2\pi$ 理解。令 $m=N-i,\ b_m=\{km\}$，则

\[
 u_m=-sm+\eta b_m,\qquad y_m=-(\phi-\kappa\eta)b_m.
 \tag{7}
\]

两点 $y$ 的差的绝对值严格小于 $\phi-\kappa\eta$，而 $v^{\pm1}$ 所需的 $y$ 为 $\pm(\phi-\kappa\eta)$，其绝对值小于 $\pi$。此外 $u_m$ 严格递减。因此 (6) 的实际参数无分母零点。

## 条带次平均

先设 $k=m_0/n$ 为正有理数，已约分。取 $0<\epsilon<\phi$ 并固定。每一行的对数独立加上复位移 $Z$，选取方式为

* 令 $a$ 均匀分布于 $(0,(\phi-\epsilon)/(2n))$。
* 给定 $a$，令 $W$ 为平面 Brownian 运动从 $0$ 出发首次离开 $|\Im W|<a$ 的位置，$Z=W/(1+i\kappa)$。记 $U=\Re Z,\ Y=\Im W$。退出位置满足 $Y=\pm a$ 各半，实部 $X=\Re W$ 在每个符号下的条件密度为 $(2a)^{-1}\operatorname{sech}(\pi X/(2a))$。这是用 $\exp(\pi W/(2a))$ 将条带映到右半平面后在 $1$ 点的 Poisson 密度。于是 $Y$ 均匀分布于长度 $(\phi-\epsilon)/n$ 的居中区间，$U=(X+\kappa Y)/(1+\kappa^2)$ 有指数尾。$U,Y$ 可以相关。

位移后所有 $y$ 坐标差的绝对值至多

\[
 (\phi-\kappa\eta)(1-1/n)+(\phi-\epsilon)/n
 <\phi-\kappa\eta
\]

且对足够小的 $s$ 有固定正裕量。因此全过程不触及 $v^{\pm1}$ 的极点。在固定秩和固定半宽下，可对 $\log|\mathcal S|$ 逐个变量使用次平均。具体地，可先用 $\log(|\mathcal S|+\rho)$，$\rho>0$，在有限矩形停下，再令实部截断趋于无穷。通分后的分母每项满足 $|x_j-vx_i|\ge c\max(|x_i|,|x_j|)$，因为模数比接近一时相位离零有固定距离，其余情形由反三角不等式给出。故正部至多按各对数实部的绝对值线性增长。条带退出前横向最大位移有指数尾，例如取时间截断为横向距离，分别用一维反射原理及垂直 Brownian 运动在有界区间的指数存活界。这样可通过矩形极限。再平均半宽，令 $\rho\downarrow0$，得到同一不等式，允许值 $-\infty$。

定义实函数

\[
 G_s(u,y)=\log\max\{|K(z)|,|K(1/z)|\},\qquad
 z=e^{u+i(y-\kappa u)} .
 \tag{8}
\]

它满足 $G_s(u,y)=G_s(-u,-y)$。在次平均之后才对排列和使用三角不等式。若 $(U_i,Y_i)$ 为行 $i$ 的位移，用 $u_i,y_i$ 表示相应行的原坐标，则

\[
 \log|\mathcal S/N!|\le
 \sum_{i<j}\mathbb E\,G_s(u_i-u_j+U_i-U_j,y_i-y_j+Y_i-Y_j).
 \tag{9}
\]

在无理斜率情形，直接在原变量使用三角不等式，令全部位移为零也有 (9)。

## 秩极限与窄层极限

令

\[
 A(x,y)=\frac12\log\frac{\cosh x+\cos y}{\cosh x-\cos y},
 \qquad
 F_\phi(x,y)=A(x,y)+A(x,|y|-\phi)\quad(-\pi\le y\le\pi),
 \tag{10}
\]

第二个变量按 $2\pi$ 周期延拓。(10) 的 $F_\phi$ 与 (1) 的 $F(a,d)$ 分开使用。在单位极限 $v=e^{i\phi},t=-v$ 时，两个可能的 $K$ 对数模为 $A(u,y-\kappa u)+A(u,y-\kappa u\pm\phi)$。第二项取大等于 $A(u,|y-\kappa u|-\phi)$，其中取绝对值前先化为主角。故 $G_s(u,y)\to F_\phi(u,y-\kappa u)$，在远离奇点的紧集上一致成立。

以下给出 (9) 的和积分转换细节。

* 对有理 $k$，固定 $\epsilon$。位移后对每个距离 $d=j-i$，右端的期望只依赖行号余类和 $d$。在固定 $s$ 下先令 $N\to\infty$，每个余类的比例趋于 $1/n$。再按 $d\bmod n$ 分组，将 $s\sum_{d\ge1}$ 作步长 $ns$ 的 Riemann 求和。因为 $(N-i)\bmod n$ 和 $(N-j)\bmod n$ 由起点和距离的余类双射地给出，两个端点的余类在所得平均中独立均匀。$\eta b_m$ 趋于零。
* 为验证上述极限，对 $G_s$ 可先从下截断为 $\max(G_s,-R)$，$R\ge1$，只扩大右端。$|u|$ 足够大时 $|G_s(u,y)|\le C e^{-|u|}$，由 $K(0)=K(\infty)=1$ 和参数的有界性得到。在固定 $\epsilon$ 的条带内，仅 $z=1$ 可能使正部无界，其正部受 $C_\epsilon+\log^+(1/|u|)$ 控制。由条件密度可知 $\sup_c\Pr(|U-c|<r)\le C_\epsilon r(1+|\log r|)$，方法是将 $\min(1,Cr/a)$ 对 $a$ 积分。独立差也满足此界。因此截断后的期望在有界 $sd$ 区间一致可积且连续地通过极限，远尾受 $C_\epsilon e^{-c_\epsilon sd}$ 控制。后者可把 $|U_i-U_j|>sd/2$ 的事件用指数尾和上述对数项二阶矩估计分开。Riemann 求和因此合法。
* 对无理 $k$，固定距离先对起点 $\{k(N-j)\}$ 作等分布，随后 $s\downarrow0$ 在 $sd$ 的紧子区间对 $\{kd\}$ 作等分布。两个变量为独立圆周均匀变量，加法保持均匀，因而两端的残余小数独立均匀。具体地，先把 $sd$ 的紧子区间分为有限短段，每段的距离数趋于无穷，使用无理旋转的等分布，随后令分段网格趋于零。取小数部分的跳跃集为零测集，远离 $sd=0$ 时核在极限中有界连续。短距离处，$|u_i-u_j|\ge sd-\eta$，当 $d>4/k$ 时 $|u_i-u_j|-\eta\ge sd/2$。此时可用 $C+2\log^+(1/(sd))$ 控制正部。更短的有限多个距离中，两行行差至多有两种可能，极限相位不达 $v^{\pm1}$，因为 $\{kd\}\ne0$。这些项正部至多 $O_k(1+|\log s|)$，乘以 $s$ 后消失。大距离仍有指数尾。

在有理情形，令 $B,B'$ 独立均匀分布于 $\{0,1/n,\ldots,(n-1)/n\}$，和位移独立。无理情形则为 $[0,1]$ 的连续均匀分布。用撇号表示独立副本。两行起点互换后联合差分布中心对称，故可把正半轴积分转化为全实轴积分的一半。逐个样本作实轴平移消去 $U-U'$，保留 $Y-Y'$。这一步不需要位移的两个实分量独立。以上结果给出

\[
 \limsup_{s\downarrow0}\limsup_N\frac{s}{N}\log|S_N/N!|
 \le \mathbb E\,Q_\kappa((Y-\phi B)-(Y'-\phi B')),
 \qquad
 Q_\kappa(y)=\frac12\int_{\mathbb R}F_\phi(x,y+\kappa x)\,dx .
 \tag{11}
\]

实轴反向不改变积分。由 (10)，$|F_\phi(x,y)|\le2\log\coth(|x|/2)$，其右端可积，故可在极限核中去掉下截断，且 $Q_\kappa$ 连续。再令 $\epsilon\downarrow0$，有理情形的 $n$ 个平移区间正好拼成长度 $\phi$ 的一个区间。无理情形本来就是长度 $\phi$ 的均匀分布。两个独立样本的差给出相同的三角权

\[
 T_\phi(y)=(\phi-|y|)_+/\phi^2.
 \tag{12}
\]

所以 (11) 的上界可取 $\int T_\phi Q_\kappa$。

## 三角平均

从
\[
 A(x,y)=2\sum_{n\ge1,\ n\ {\rm odd}}\frac{e^{-n|x|}}n\cos(ny)
\]
逐项积分，得 $\tfrac12\int A(x,y)\,dx=\pi^2/4-\pi |y|/2$，$|y|\le\pi$。因此 $Q_0(y)$ 在 $|y|\le\phi$ 为常数 $I_\phi(0)$，在 $\phi<|y|\le\pi$ 等于 $I_\phi(0)-\pi(|y|-\phi)$。每个 $Q_\kappa$ 的圆周均值相同，为 $\phi(\pi-\phi)/2$。

为计算非零频率，取实轴 Fourier 变换 $\widehat f(\xi)=\int e^{-i\xi x}f(x)\,dx$。有
\[
 \widehat A(\xi,y)=\frac{\pi\sinh((\pi/2-y)\xi)}
                         {\xi\cosh(\pi\xi/2)}
 \quad(0\le y\le\pi).
 \tag{13}
\]
例如上式的 Fourier 级数为 $4\sum_{n\ge1,\ n\ {\rm odd}}\cos(ny)/(n^2+\xi^2)$，可直接积分右端的余弦系数验证。零频率取连续值。令
\[
 g_\phi(x)=-\partial_y A(x,\phi)
   =\frac{\sin\phi\cosh x}{\cosh^2 x-\cos^2\phi}.
\]
由 (13) 有 $\widehat g_\phi(\xi)=\pi c_\phi(\xi)$。

核 $F_\phi$ 除对数奇点和折线 $y=j\pi$ 外调和。所有对数奇点在 $x=0$ 上。第二项的法向导数在 $y=0,\pi$ 处从左到右跳跃 $2g_\phi(x)$。在分布意义下
\[
 (1+\kappa^2)Q_\kappa''(y)
 =\frac12\int_{\mathbb R}(\partial_x^2+\partial_y^2)F_\phi(x,y+\kappa x)\,dx .
\]
这是变量替换后的分部积分，实轴端点无边界项。减去 $\kappa=0$ 时的式子，所有 $x=0$ 上的点源消去，只余
\[
 (1+\kappa^2)Q_\kappa''-Q_0''
 = \int_{\mathbb R}g_\phi(x)\sum_{j\in\mathbb Z}
       [\delta(y+\kappa x-j\pi)-\delta(y-j\pi)]\,dx .
\]
右端仅有偶频率 $2\ell$，系数为 $c_\phi(2\ell\kappa)-1$。三角权的变换在 $2\ell$ 为 $\operatorname{sinc}^2(\ell\phi)$。恢复相同的均值，得到 $\int T_\phi Q_\kappa=I_\phi(\kappa)$，即 (3)。

$g_\phi/\pi$ 是正概率密度，其二阶矩为 $-c_\phi''(0)=\phi(\pi-\phi)$。由 $1-\cos x<x^2/2$ 对 $x\ne0$ 成立，得 $1-c_\phi(\xi)<\xi^2\phi(\pi-\phi)/2$ 对 $\xi\ne0$ 成立。又有
\[
 \sum_{\ell\ge1}\operatorname{sinc}^2(\ell\phi)
   =\frac12(\pi/\phi-1),
\]
这是长度 $2\phi$ 的区间指示函数的 Parseval 等式。代回 (3) 给出 (4) 的第二个不等式与严格性。

## 任意竖条

现在令 $k$ 为正整数。取 $E=E_N$，$r=|E|$，并设
\[
 h_d=\frac1r\sum_{j\in\mathbb Z}\mathbf1_E(j)\mathbf1_E(j+d).
\]
这里 $E$ 外的值延拓为零。谱表示为 $h_d=\int_{-\pi}^{\pi}\cos(d\theta)\,d\mu_E(\theta)$，概率测度的密度为 $|\sum_{j\in E}e^{ij\theta}|^2/(2\pi r)$。

在 (1) 中只加 $E$ 中的行。因斜率至少为一，全部排列合法。两行皆活跃时 (6) 成立，两行皆不动时无因子，只有一行活跃时该行仅提供相应方向 $K$ 的平方根。所有外边因子与排列无关，先取出，再对活跃行内部使用 (9)。固定距离 $d$ 时两种外边的数目各为 $r(1-h_d)+O(d)$，后项来自有限端点。对固定 $s$，$K(e^{\pm sd\mp i\kappa sd})$ 的对数模可绝对求和且一阶加权和有限。事实上 $d\ge1$ 时 $sd\ge\beta+\eta$，故相应比值不碰 $K$ 的极点或零点。因 $r\to\infty$，外边端点误差除以 $r$ 后消失。

记
\[
\begin{aligned}
 B_\kappa(x)&=A(x,\kappa x)
   +\tfrac12[A(x,\kappa x+\phi)+A(x,\kappa x-\phi)],\\
 J_\kappa(x)&=\int T_\phi(y) F_\phi(x,y+\kappa x)\,dy,\qquad
 D_\kappa(x)=J_\kappa(x)-B_\kappa(x).
\end{aligned}
\]
外边每种方向各占半权，给出 $B_\kappa$。对内部，条带展开产生的实部位移与相位位移相关，不能在有 $h_d$ 权的积分中对实轴任意平移。因此这里必须保留实际扩散后的核
\[
 J_\kappa^*(x)=
 \mathbb E F_\phi(x+U-U',Y-Y'-\kappa(x+U-U')),
 \qquad D_\kappa^*=J_\kappa^*-B_\kappa,
 \tag{14}
\]
其中半宽的分布已取到 $(0,\phi/2)$。以下证明针对 $D_\kappa^*$。它与 $D_\kappa$ 的零频率相同。

由上述截断及 Riemann 求和，(5) 左端至多为
\[
 \tfrac12\widehat B_\kappa(0)
    +\tfrac12\sup_{\xi\in\mathbb R}\widehat D_\kappa^*(\xi).
 \tag{15}
\]
给出离散转换的细节。先固定 $\epsilon,R$，用 (9) 的截断期望减去实际两方向的平均对数模，得到距离 $d$ 的增量 $D_{s,\epsilon,R}(d)$。将这个数填在实轴两侧中心位于 $\pm sd$、宽度 $s$ 的格子内，中心零格填零。所得阶梯函数依前述有界区间收敛和尾界在 $L^1$ 中收敛到相应的连续极限核。实际外边靠近零点受 $C+2\log^+(1/(sd))$ 控制。随后去掉下截断并令 $\epsilon\downarrow0$，极限核在 $L^1$ 中趋于 (14) 的差核，因为 (10) 有与相位无关的可积控制，且平移在 $L^1$ 中连续。上述阶梯函数在 $\xi=\theta/s$ 的 Fourier 变换恰为
\[
 2\operatorname{sinc}(\theta/2)\ s
       \sum_{d\ge1}D_{s,\epsilon,R}(d)\cos(d\theta).
\]
在 $|\theta|\le\pi$，乘子 $\operatorname{sinc}(\theta/2)\ge2/\pi$。若 $|\theta/s|\to\infty$，则 Fourier 变换由 $L^1$ 收敛和 Riemann–Lebesgue 引理趋于零。若 $\theta/s$ 有界，乘子趋于一。取上确界后再去掉截断，即得 (15)。

要证明 (5)，还需证明小 $|\kappa|$ 时 $\widehat D_\kappa^*$ 在零点取最大。下节直接处理 (14) 的实际位移。

## 频率峰值

在 $\kappa=0$ 时，对 $|y|\le\phi$，由 (13) 得
\[
 \widehat F_\phi(\xi,y)=
 \frac{2\pi\sinh((\pi-\phi)\xi/2)}{\xi\cosh(\pi\xi/2)}
       \cosh((\phi/2-|y|)\xi)\ \ge0 .
\]
故即使位移相关，也有
\[
 \widehat J_0^*(\xi)=
  \mathbb E\left[\cos(\xi(U-U'))\widehat F_\phi(\xi,Y-Y')\right]
  \le\widehat J_0(\xi).
\]
在零点取等。又 $J_0(x)=(2/\phi)\int_0^\phi A(x,y)\,dy$，$B_0(x)=A(x,0)+A(x,\phi)$，因此
\[
 \widehat D_0(\xi)=
 \frac{2\pi\sinh((\pi-\phi)\xi/2)}{\xi\cosh(\pi\xi/2)}
 \left(\frac{\sinh(\phi\xi/2)}{\phi\xi/2}
                -\cosh(\phi\xi/2)\right).
\]
在 $\xi\ne0$ 处严格为负，在零点为零且二阶导数严格为负。因而 $\widehat D_0^*$ 也有这两个性质。这里 (14) 与 $B_\kappa$ 都是偶函数，其二阶矩绝对收敛，并且在 $\kappa=0$ 邻域按带权 $L^1((1+x^2)\,dx)$ 连续。对 (14) 可用同一个 $X,Y$ 耦合所有 $\kappa$，利用 $U$ 的统一指数尾、(10) 的可积控制及平移连续性。这保证了零点附近的严格凹性对充分小的 $|\kappa|$ 成立，也保证了离零的任意固定紧频段上的严格负界。

高频需要单独控制。设 $H(x)=\tfrac12\log(1+x^{-2})$，则
\[
 \widehat H(\xi)=\pi(1-e^{-|\xi|})/|\xi|
\]
由把 $a/(x^2+a^2)$ 从 $a=0$ 积分至 $1$ 可知。$B_\kappa-H$ 在小 $|\kappa|$ 的闭区间上按 $W^{1,1}(\mathbb R)$ 连续。实轴原点处唯一的奇性来自 $A(x,\kappa x)=-\log|x|+\log(2/\sqrt{1+\kappa^2})+O(x^2)$，余项可逐项微分，其余点由 (10) 直接检查。

$J_\kappa^*$ 也在同一区间上按 $W^{1,1}$ 连续。对几乎每个固定 $y=Y-Y'\in(-\phi,\phi)$，函数 $x\mapsto F_\phi(x,y-\kappa x)$ 是连续分段光滑的，只有折线上的一阶导数跳跃，在 $x=0$ 不遇奇点。对 $|x|\le1$，由 (10) 的一阶导数公式，其绝对导数受
\[
 C_\phi\left(1+\sum_{b\in\{0,\phi,-\phi\}}
                   \frac{1}{\sqrt{x^2+(y-b)^2}}\right)
\]
控制。这里可先在原点邻域用 $x^2+(y-b-\kappa x)^2\ge c(x^2+(y-b)^2)$，其余区域取常数。远尾为 $O_\phi(e^{-|x|})$。这些界对 $x,y$ 的联合积分有限。导数几乎处处连续地通过参数极限，按 $x$ 的随机平移仍保持 $W^{1,1}$ 范数，又 $Y-Y'$ 有有界密度。因此对位移取期望后得到所需的连续性。

所以 $(D_\kappa^*+H)'$ 在 $L^1$ 中由紧集控制。Riemann–Lebesgue 引理在该紧集上一致成立，故
\[
 \widehat D_\kappa^*(\xi)=-\frac{\pi+o(1)}{|\xi|}
 \quad(|\xi|\to\infty)
\]
一致成立。另一方面，由 (11)–(12) 的实轴平移及 $Q_0$ 在三角权支撑上为常数，有
\[
 \tfrac12\widehat D_\kappa^*(0)
   = I_\phi(\kappa)-\frac{I_\phi(0)}{1+\kappa^2}\ge0.
\]
其中 $\widehat B_\kappa(0)/2=I_\phi(0)/(1+\kappa^2)$ 可直接用 $A$ 的奇 Fourier 级数求得，末个不等式也由 (3) 得到。合并高频、紧频段和零点附近的估计，对充分小的固定 $|\kappa|$，(15) 等于 $I_\phi(\kappa)$。这就证明了 (5)。

## 单独路径与原题缺口

举 $k=1$ 为例。在每一列从最下行依次加到最上行，记这一条合法路径的权为 $P_N$。由 (6) 它等于 $\prod_{d=1}^{N-1}F(d,d)^{N-d}$。取 (2) 的极限，直接按 $sd$ 作 Riemann 求和，得到

\[
 \lim_{s\downarrow0}\lim_{N\to\infty}\frac{s}{N}\log|P_N|
   =\Re\frac{\pi^2/4-2iG}{1-i\kappa}
   =\frac{\pi^2/4+2G\kappa}{1+\kappa^2},\qquad
 G=\sum_{j\ge0}\frac{(-1)^j}{(2j+1)^2}.
\]

的确，令 $w=e^{-(1-i\kappa)x}$，极限的 $F(d,d)$ 为 $(1-iw)(1+w)/[(1-w)(1+iw)]$，用四个对数级数积分即可。小正 $\kappa$ 下该常数严格大于 $\pi^2/4$。(4) 对完整的**排列平均**消除了这个超额。

还可以排除单一路径的组合数损失。令 $V_N$ 为 (6) 对每个排列的乘积分别取模再相加。将行依次分成长 $L=\lceil s^{-2}\rceil$ 的区间，最后一块可以较短。在每个区间内只保留从下到上的次序，不同区间任意交织。因初始行长严格递减，全部交织都合法，在所有排列中所占比例至少为 $L^{-N}$。对任何保留的排列，改变顺序的行对都跨区间。距离 $d$ 的跨区间行对不超过 $Nd/L$，因为每条内部区间边界最多被 $d$ 对跨过。于是
\[
 \frac{s}{N}\log\frac{V_N}{N!}
 \ \ge\ \frac{s}{N}\log|P_N|-s\log L
   -\frac{s}{L}\sum_{d\ge1} d
            \left|\log\left|\frac{F(d+1,d)}{F(d,d)}\right|\right|.
\]
末项是 $O_\kappa(1/(sL))$。分式中共同的碰撞分母消去，在 $sd\to0$ 时其余因子离零有正距离，在 $sd$ 的正紧区间上极限无零点或极点，在远尾对数模为 $O_\kappa(e^{-sd})$。由此
\[
 \liminf_{s\downarrow0}\liminf_N\frac{s}{N}\log\frac{V_N}{N!}
 \ \ge\ \frac{\pi^2/4+2G\kappa}{1+\kappa^2}
 \ >\ \frac{\pi^2}{4}
 \ >\ I_{\pi/2}(\kappa)
 \quad (0<\kappa<8G/\pi^2).
\]
故完整端点内确有在 $N/s$ 尺度上的相消，单个排列的大小无法提供这一结论。对固定 $s$，该尺度按秩线性增长。

在 $\eta/\beta=k^{-2}$ 时，(4) 的两倍临界常数按 $\beta$ 计为 $2\beta I_\phi(0)/s=\pi^2/(1+\sqrt{\eta/\beta})^2$。这个比较解释了为何个别共振边或特殊次序的放大不宜用作原指数增长的证据。证明中的关键步骤是先消去完整和的碰撞极点，再作独立条带移动。它依赖每行至多加一格及指定行差。在同一行多次加格时，相关的谱点会相差 $v$ 的整数幂，(6) 中的 $v^{\pm1}$ 极点不再有同样的间距。一般热分拆、不同幂和混合的矩阵元、有限秩热迹中的相消及原四荷提取仍未控制。本文没有推出原始 $s_+$ 的新界或原题的反例。

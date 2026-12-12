# 三球面反射正核的谱比较

**结论**　常数模与一次模之差的三分之一，减去角谱在 $n^2=1$ 处的负导数，在同一球面分布延拓下非负。下面从半球反射正性直接推出正质量谱，包括可能的常数核。单独取离点谱的裸导数而对球面量任意加接触项，命题会失败。本文只证明核的比较，未把任何熵的二阶变分认定为这个导数。

## 记号和命题

单位 $S^3$ 的体积为 $M=2\pi^2$，体积元为 $d\mu$，$\Delta$ 的特征值为 $-j(j+2)$。设 $G$ 为同时旋转不变的实标量二点分布。若 $\Theta$ 为赤道反射，$H$ 为开北半球，设对 $f\in C_c^\infty(H)$ 有

\[
 (f,f)_{\Theta}=\langle \Theta f,Gf\rangle\geq 0.
\]

这里 $\langle f,Gg\rangle$ 表示第一变量取复共轭的双重积分或相应的分布配对。连通化后须对该连通核使用上式。先不要求离对角正则性。紫外部分假设沿对角法向的标度次数小于 $6$。

写 $x=(u e^{i\tau},\sqrt{1-u^2}e^{i\phi})\in\mathbb C^2$，$d\mu=u\,du\,d\tau\,d\phi$。记

\[
 X=u\cos\tau,\qquad A_0=\langle 1,G1\rangle,\qquad A_1=4\langle X,GX\rangle,\qquad
 C_n=\langle u e^{in\tau},G u e^{in\tau}\rangle.
\]

这是 $V(\tau)=2\pi\int u\,\mathcal O(\tau,u,\phi)\,u\,du\,d\phi$ 的角关联函数 $C(\tau)$ 以 $d\tau/(2\pi)$ 归一的 Fourier 系数，$G$ 为 $\mathcal O$ 的二点核。旋转不变性给 $C_1=A_1/2$。$u=0$ 处的非光滑测试函数以下用光滑截断取极限。

将离开 $\tau=0\bmod 2\pi$ 的角核写为

\[
 C(\tau)=\int_{[0,\infty)} k_\omega(\tau)\,dw(\omega),\qquad
 k_\omega(\tau)=\frac{\pi\omega\cosh((\pi-\tau)\omega)}{\sinh(\pi\omega)},\qquad k_0=1.
\]

下面证明 $w$ 存在、非负且唯一。与球面接触项相容的两次减除定义为

\[
 \mathcal C(s)=C_0+s(C_1-C_0)+s(s-1)\int_{[0,\infty)}
 \frac{dw(\omega)}{(\omega^2+s)(\omega^2+1)},\qquad s>0.
 \tag{1}
\]

它满足 $\mathcal C(n^2)=C_n$，$n\geq 1$。有零频原子时，$\mathcal C(0+)=C_0-w(\{0\})$。定义

\[
 Q_{\rm joint}=-\mathcal C'(1)=C_0-C_1-\int_{[0,\infty)}\frac{dw(\omega)}{(1+\omega^2)^2}.
\]

若各项无需减除且没有附加接触项，$Q_{\rm joint}=\int\omega^2(1+\omega^2)^{-2}dw$。对一般分布，结论为

\[
 \boxed{\displaystyle
 \frac{A_0-A_1}{3}-Q_{\rm joint}
 =\frac{cM^2}{3}+3M\int_{(0,\infty)}
 \frac{d\rho(\lambda)}{\lambda(\lambda+3)^2}\geq 0.}
 \tag{2}
\]

其中 $c\geq 0$、$\rho\geq 0$ 由下述离对角分解给出。等号当且仅当核仅有接触项。

## 半球上的谱分解

对照 [Neeb 与 Ólafsson，§2、§4–5](https://arxiv.org/pdf/1907.09383) 的球面 Green 核及全纯核理论。[Loparco 等，式 (3.17) 前](https://arxiv.org/pdf/2306.00090#page=19) 对标量谱排除某类例外表示时采用猜想。[Loparco、Qiao 与 Sun，附录 A](https://arxiv.org/pdf/2310.15944#page=29) 也列出相应的球面猜想。这里仅处理 $S^3$ 标量二点分布，保留常数核，不预设全纯延拓或 de Sitter 的表示内容。

### 径向算子

以北极 $p$ 为第零坐标轴，$K_i=x_0\partial_i-x_i\partial_0$，$1\leq i\leq 3$。无穷小旋转不变性和 $\Theta K_i\Theta=-K_i$ 给 $(K_i f,g)_\Theta=(f,K_i g)_\Theta$。这是开半球紧支测试函数的恒等式，旋转不必保持整个半球。由此 $K_i$ 保持反射半范数的零空间。

取北极径向测试函数在反射内积下商去零空间再完备化，记为 $\mathscr H$。对径向 $f$，$\Delta f=\sum_i K_i^2 f$，其余三个旋转生成元作用为零，故

\[
 ([f],[\Delta f])_{\mathscr H}=\sum_i (K_i f,K_i f)_\Theta\geq 0.
\]

右边用全半球测试空间。这样 $[f]\mapsto[\Delta f]$ 在 $\mathscr H$ 上是稠定非负对称算子。取其 Friedrichs 扩张 $A$，令 $P_R=\mathbf 1_{[0,R]}(A)$，$A_R=A|_{P_R\mathscr H}$。

令 $r=d(x,p)$，$I=(-\pi/2,\pi/2)$。对 $\psi\in C_c^\infty(I)$，其奇部 $\psi_{\rm odd}(r)$ 除以 $\sin r$ 是光滑径向测试函数。定义奇的 Hilbert 空间值分布

\[
 T_R(\psi)=\frac{1}{2\pi}P_R[\psi_{\rm odd}(r)/\sin r].
\]

连续性直接来自 $G$ 为分布。径向恒等式 $\Delta(v/\sin r)=(v''+v)/\sin r$ 给

\[
 T_R''=(A_R-1)T_R.
\]

因 $A_R$ 有界，对 $(T_R,T_R')$ 乘相应一阶常系数系统的逆基本矩阵，所得分布的导数为零。这里矩阵指数可逐项按幂级数作用在分布上，任一紧子区间上所需的有限阶导数都绝对一致收敛。因此 $T_R$ 光滑，且 $T_R(r)=S_{A_R}(r)b_R$，其中

\[
 S_\lambda(r)=\frac{\sinh(r\sqrt{\lambda-1})}{\sqrt{\lambda-1}},\qquad
 h_\lambda(r)=\frac{S_\lambda(r)}{\sin r},\qquad b_R=T_R'(0).
\]

按连续延拓取 $S_1(r)=r$，$\lambda<1$ 时改写为实正弦，$h_\lambda(0)=1$。代入 $\psi=\sin r\,f(r)$ 的奇延拓即得

\[
 P_R[f]=4\pi\int_0^{\pi/2}\sin^2 r\,f(r)h_{A_R}(r)b_R\,dr.
\]

若 $R'\geq R$，则 $P_R b_{R'}=b_R$。于是 $d\nu(\lambda)=d\|P_\lambda b_R\|^2$ 在 $[0,R]$ 上相容，约定包括零点原子。对 $R\to\infty$ 取极限，反射核在两端分别对极角方向平均后为

\[
 \int_{[0,\infty)}h_\lambda(r)h_\lambda(s)\,d\nu(\lambda).
 \tag{3}
\]

具体地，任取 $0<a<\pi$，选择非负非零径向 $f$ 支在 $a/2<r_0<r<r_1<\pi/2$。大 $\lambda$ 时径向积分的标量因子下界为常数乘 $e^{r_0\sqrt{\lambda-1}}/\sqrt{\lambda-1}$，而其模平方对 $\nu$ 积分为 $\|[f]\|^2$。所以 $\int e^{a\sqrt{\lambda}}d\nu<\infty$。这也保证式 (3) 在开半球内局部光滑收敛。

### 从双径向平均恢复原核

记 $t=\pi-d(\Theta x,y)$。给定半球内的 $r,s$，两个 $S^2$ 方向的内积均匀分布在 $[-1,1]$，故 $F(t)$ 的方向平均为

\[
 \frac{1}{2\sin r\sin s}\int_{|r-s|}^{r+s} F(t)\sin t\,dt.
 \tag{4}
\]

取 $F=h_\lambda$，由双曲函数和差公式，式 (4) 等于 $h_\lambda(r)h_\lambda(s)$。因此候选核 $\int h_\lambda(t)\,d\nu(\lambda)$ 给出式 (3) 的全部双径向配对，且对 $t<\pi$ 局部光滑。

对 $0<s<r<\pi/2$，式 (4) 同样适用于一元分布，积分写为原函数在 $r+s,r-s$ 的拉回之差即可。事实上，排除两极后距离坐标的各纤维是同时旋转的单个轨道，对测试函数在轨道上平均就得到一元分布的表示。再作光滑逼近，距离坐标及两个端点映射的微分都满秩，故拉回在分布拓扑下连续。令 $z=r+s$、$b=r-s$，对两核平均之差乘 $2\sin r\sin s$ 并在固定 $b$ 下对 $z$ 求导，得到两核之差乘 $\sin z$ 为零。每个 $0<z<\pi$ 都允许 $0<b<\min(z,\pi-z)$。这就恢复了所有既不重合也不互为反足点的配对。

还须排除反足点上的分布。任一同时旋转不变的分布核作用于光滑 $g$ 后给出光滑函数，因各阶旋转导数均能移到 $g$ 上，所得分布的阶数一致有界，旋转生成元张成切空间。等价地，可用球谐展开中至多多项式增长的乘子。对半球内径向 $g$，以趋于北极点质量的径向测试函数配对式 (3)，决定了 $Gg$ 在南极的值。该值对一般 $g$ 只依赖其绕极轴的平均。故反足点附近的配对已全部确定，再以同时旋转移至任意极点即可。此论证也适用于候选核，只需在远离反足点的重合邻域作不变光滑截断。

综上，对于实际球面距离 $\theta=d(x,y)>0$，

\[
 G(x,y)=c+\int_{(0,\infty)}G_\lambda(\theta)\,d\rho(\lambda),\qquad
 G_\lambda(\theta)=\frac{S_\lambda(\pi-\theta)}{4\pi S_\lambda(\pi)\sin\theta},
 \quad d\rho=4\pi S_\lambda(\pi)d\nu,\quad c=\nu(\{0\}).
 \tag{5}
\]

这里 $h_0=1$，$\lambda>0$ 时 $S_\lambda(\pi)>0$。由离点径向方程和 $\theta\downarrow 0$ 时的 $1/(4\pi\theta)$ 归一，$G_\lambda$ 正是 $(-\Delta+\lambda)^{-1}$ 的核。式 (5) 特别给出 $G$ 离对角逐点非负。以上未用标度次数。

## 一个质量分量的角谱

在 $\mathscr K=L^2((0,1),4\pi^2 u\,du)$ 上，$U$ 表示乘以 $u$。令 $L_s$ 由闭二次型

\[
 q_s[g]=4\pi^2\int_0^1 u\,du\left((1-u^2)|g'|^2+\lambda |g|^2+s\,|g/u|^2\right)
\]

定义。$q_0$ 的型域取球面上两角不变的 $H^1$ 函数，$s>0$ 时再要求 $g/u\in\mathscr K$。对 $s=n^2$ 这恰为 $g e^{in\tau}$ 的球面型域，梯度公式给出等式。$n\neq 0$ 时可在 $u<\epsilon$ 截掉轴，截断误差由 $g/u$ 的平方可积性控制。于是 $C_{n,\lambda}=(u,L_{n^2}^{-1}u)_{\mathscr K}$。

令 $T$ 为型 $g\mapsto q_0[Ug]$ 的算子，型域为 $Ug\in D(q_0)$。型域包含内部紧支光滑函数，因而稠密。由于 $U$ 有界且 $q_0$ 闭，该型闭合。$\lambda>0$ 及 $U$ 单射给 $\ker T=0$。变分式中换元 $f=Ug$ 得

\[
 (u,L_s^{-1}u)=(u^2,(T+s)^{-1}u^2)=\int_{(0,\infty)}\frac{d\sigma_\lambda(x)}{x+s},\qquad s>0,
\]

其中 $\sigma_\lambda$ 为 $u^2$ 关于 $T$ 的谱测度。$s\downarrow 0$ 时左边趋于 $C_{0,\lambda}$。确实，光滑径向函数乘一个在 $\epsilon^2<u<\epsilon$ 内对 $\log u$ 线性、内为零外为一的截断，在 $q_0$ 型范数下逼近原函数，额外梯度能量为 $O(1/|\log\epsilon|)$。所以共同型域在 $q_0$ 型域中稠密，再取逆算子的变分上确界即得极限。

把 $d\sigma_\lambda(x)/x$ 按 $\omega=\sqrt{x}$ 推前为有限正测度 $w_\lambda$。这给出所有整数系数 $C_{n,\lambda}=\int\omega^2/(\omega^2+n^2)\,dw_\lambda$，$n=0$ 的比值取一。$k_\omega$ 的 Fourier 系数正是该比值，故由 Fourier 唯一性得到离点角核。$\lambda$ 的可测性也可直接从 $T_\lambda=T_1+(\lambda-1)U^2$ 看出。

因 $u e^{i\tau}$ 属于一次球谐，$L_1^{-1}u=u/(\lambda+3)$，从而 $(T+1)^{-1}u^2=1/(\lambda+3)$。故

\[
 Q_\lambda=\int\frac{\omega^2}{(\omega^2+1)^2}\,dw_\lambda
 =\|(T+1)^{-1}u^2\|_{\mathscr K}^2
 =\frac{M}{(\lambda+3)^2}.
\]

又 $A_{j,\lambda}=M/(\lambda+j(j+2))$，$j=0,1$。代入即得每个质量分量在式 (2) 中的贡献 $3M/[\lambda(\lambda+3)^2]$。常数核 $c$ 给 $A_0=cM^2$、$A_1=Q=0$ 和 $w=c(2M/3)^2\delta_0$。

## 紫外延拓与相消

取 $\max(5,\operatorname{sd}G)<p<6$。由标度次数定义，对距离在 $[r,2r]$ 的壳层，离点 $G\,d\mu(x)d\mu(y)$ 的质量为 $O(r^{3-p})$。这里用非负光滑环带测试函数覆盖壳层，再用式 (5) 的正性。故距离平均后为 $O(\theta^4(1+|\log\theta|))$ 的权重对离点核绝对可积。

### 非光滑模的极限

记 $\mathbb E_\theta$ 为先均匀取 $x$，再均匀取 $x$ 的单位切向量 $\xi$ 并令 $y=x\cos\theta+\xi\sin\theta$ 的平均。对球面光滑函数 $f$，令

\[
 F_f(\theta)=\mathbb E_\theta[\overline{f(x)}f(y)],\qquad
 a_f=M^{-1}\|f\|_2^2,\qquad b_f=M^{-1}\|\nabla f\|_2^2.
\]

由二阶平均和分部积分，$F_f(\theta)=a_f-b_f(1-\cos\theta)/3+O_f(\theta^4)$。因此

\[
 \langle f,Gf\rangle=a_f A_0+\frac{b_f}{3}(A_1-A_0)
 +\int_{x\neq y}\left(F_f(\theta)-a_f+\frac{b_f}{3}(1-\cos\theta)\right)G(x,y)\,d\mu(x)d\mu(y).
 \tag{6}
\]

此处 $\langle G,\cos\theta\rangle=A_1$ 来自四个坐标的对称性。余项光滑且消失至四阶，去掉半径 $\epsilon$ 邻域的误差由标度次数定义为 $O_f(\epsilon^{7-p})$。

对 $f_{n,\epsilon}=\chi(u/\epsilon)u e^{in\tau}$，取固定光滑 $\chi$，在 $[0,1]$ 为零、$[2,\infty)$ 为一。则式 (6) 的括号一致为 $O_n(\theta^4(1+|\log\theta|))$。证明如下。

* $u(x)>4\theta$ 时，短测地线上的 $k$ 阶导数为 $O_n(u^{1-k})$，$0\leq k\leq 4$，界与 $\epsilon$ 无关。对 $\xi$ 平均消去奇次项，减去 $\overline f f+\theta^2\overline f\Delta f/6$ 后误差为 $O_n(\theta^4/u^2)$。$u$ 的概率密度为 $2u\,du$，故积分仅损失对数。
* $u(x)\leq 4\theta$ 时，乘积及减去的两项均为 $O_n(\theta^2)$，区域概率为 $O(\theta^2)$。最后用 $2(1-\cos\theta)=\theta^2+O(\theta^4)$ 和一致有界的梯度范数。

所以可逐项取 $\epsilon\downarrow 0$，极限与上述截断形状无关。所得 $f_n=u e^{in\tau}$ 有 $a_{f_n}=1/2$、$b_{f_n}=1/2+n^2$，因为 $|\nabla u|^2=1-u^2$、$u^2|\nabla\tau|^2=1$。特别地，记 $v=u(y)$，

\[
 \frac{A_0}{3}+\frac{A_1}{6}-C_0
 =\int_{x\neq y}\left(\frac13+\frac{\cos\theta}{6}-\mathbb E_\theta[uv]\right)G(x,y)\,d\mu(x)d\mu(y).
 \tag{7}
\]

这是对距离平均后的权重作绝对可积性断言。若未先平均，点态二阶项一般没有消失。

### 角谱的减除

令 $\alpha=\tau(x)-\tau(y)$。对 $n\geq 1$，$P_n(\alpha)=\cos(n\alpha)-1+n^2(1-\cos\alpha)$ 非负，因为 $|\sin(n\alpha/2)|\leq n|\sin(\alpha/2)|$。式 (6) 中的常数和二阶项在以下组合恰好抵消，

\[
 C_n-C_0-n^2(C_1-C_0)=\int_{x\neq y}uv\,P_n(\alpha)G(x,y)\,d\mu(x)d\mu(y).
 \tag{8}
\]

特别地 $P_2=2(1-\cos\alpha)^2$。由式 (5) 及 Tonelli 定理，离点角核有正谱

\[
 dw=c(2M/3)^2\,d\delta_0+\int_{(0,\infty)}dw_\lambda\,d\rho(\lambda).
\]

在 $\tau\neq 0\bmod 2\pi$ 的紧子集上，式 (8) 的 $n=2$ 情形保证角核局部可积。用 $k_\omega$ 的 Fourier 系数，得到

\[
 \int_0^{2\pi}(1-\cos\tau)^2 C(\tau)\frac{d\tau}{2\pi}
 =\int_{[0,\infty)}\frac{6\,dw(\omega)}{(1+\omega^2)(4+\omega^2)}<\infty.
\]

故 $\int(1+\omega^2)^{-2}dw<\infty$，角核在 $0<\operatorname{Re}\tau<2\pi$ 解析。在 $\tau=\pi+it$ 上取值即有限测度 $\pi\omega\,dw/\sinh(\pi\omega)$ 的余弦变换，因而离点谱唯一。再对式 (8) 使用 $k_\omega$ 的 Fourier 系数，即得式 (1) 在所有正整数平方处的等式。这里用的是减除后的谱积分和离点谱的唯一性，无需凭离散取值猜测解析延拓。

### 合并

用 $C_1=A_1/2$，式 (2) 左边为

\[
 \left(\frac{A_0}{3}+\frac{A_1}{6}-C_0\right)
 +\int_{[0,\infty)}\frac{dw(\omega)}{(1+\omega^2)^2}.
\]

括号由式 (7) 对质量谱绝对可积，后一项为有限正积分，所以可以对各质量分量分别求和，得到式 (2)。从未将两项可能发散的裸谱积分分别取有限部分。

在标度次数小于 $6$ 的限制下，不变局部差异只能是 $a\delta+b(-\Delta)\delta$。它使 $A_j$ 增加 $M(a+bj(j+2))$，使 $C_n$ 增加 $M(a/2+b(1/2+n^2))$，离点谱不变。故 $(A_0-A_1)/3$ 与 $Q_{\rm joint}$ 同时增加 $-bM$，差严格不变。若只对 $Q$ 取离点裸谱，纯核 $G=b(-\Delta)\delta$、$b>0$ 即给出左边 $-bM<0$，尽管反射配对为零。

## 延拓唯一性与球谐表达

下面给出另一种核对式 (1) 的充分条件。若物理延拓以 $n$ 为变量，在 $\operatorname{Re}n>0$ 全纯，在每个 $\operatorname{Re}n\geq a>0$ 至多多项式增长，且在全部正整数处给出同一球面分布的 $C_n$，它必等于 $\mathcal C(n^2)$。事实上，式 (1) 满足该增长条件，因为

\[
 |\omega^2+n^2|=|n+i\omega||n-i\omega|\geq a^2,\qquad
 \frac{1+\omega^2}{|\omega^2+n^2|}\leq 1+\frac{|1-n^2|}{a^2}.
\]

固定 $0<a<1$，两延拓之差除以足够高次的 $(1+n)$ 后在 $\operatorname{Re}n>a$ 有界。映到单位盘，正整数对应的零点 $\zeta_k=(k-a-1)/(k-a+1)$ 满足 $\sum_k(1-|\zeta_k|)=\infty$，由 Jensen 公式该有界全纯函数恒为零。此条件约束的是角 Fourier 指数的延拓，不涉及对复制数的延拓。

还可直接以球谐特征值 $s=j(j+2)$ 表示。记 $g_j$ 为 $G$ 在 $j$ 次球谐上的乘子，$g_0=A_0/M$，$g_1=A_1/M$。对 $s>0$ 定义

\[
 g(s)=g_0+\frac{s}{3}(g_1-g_0)+cM(s/3-1)
 +s(s-3)\int_{(0,\infty)}\frac{d\rho(\lambda)}{\lambda(\lambda+s)(\lambda+3)}.
\]

由式 (2) 的收敛性可局部求导。式 (6) 作用于单位范数球谐，减去前两项后的离点积分可用式 (5) 交换次序。对每个 Green 核使用 $1/(\lambda+s)$ 在 $0,3$ 的线性插值余项，再对常数核单算，得 $g(j(j+2))=g_j$，$j\geq1$。由式 (2) 或直接求导，$Q_{\rm joint}=-Mg'(3)$。于是谱比较也表述为 $g_0\geq g(3)-3g'(3)$，其中常数核贡献了 $g_0-g(0+)=cM$。

在[光滑球面检验](sphere.md)式 (1) 的自由实标量常源模型中，$\lambda=x^2+a$，$a=3/4$，因 $5a=a+3$，式 (2) 右边相对 $b=0$ 的增量恰为

\[
 \frac{3M b^2 x^5}{4(x^2+a)^3}
 =-(1-D)(1-D/3)(W_b-W_0),\qquad D=x\partial_x.
\]

这给出一个独立的系数检验。该源不改端点常数，两个非零的有限球量在此组合中恰好抵消。

## 两种极限判据

记 $\mathcal R$ 为式 (2) 两边的共同值。下述判据只涉及二阶响应本身。它们不交换一个尚未求导的熵泛函与去正则极限。

### 每级保留球面对称和反射正性

令 $A_j=Mg_j$、$s_j=j(j+2)$，对 $j\geq2$ 定义

\[
 B_j=A_j-A_0-\frac{s_j}{3}(A_1-A_0).
\]

这是仅用光滑源的组合，消去两种接触项。由上节的球谐公式，定义有限正测度

\[
 d\eta(\lambda)=\frac{5cM^2}{3}\,d\delta_0+
 \frac{40M\,d\rho(\lambda)}{\lambda(\lambda+3)(\lambda+8)}\quad(\rho\text{ 项限于 }\lambda>0),
\]

则

\[
 \int\frac{\lambda+8}{\lambda+s_j}\,d\eta(\lambda)=\frac{40 B_j}{s_j(s_j-3)},\qquad
 \mathcal R=\frac{3}{40}\int\frac{\lambda+8}{\lambda+3}\,d\eta(\lambda).
\]

总质量为 $B_2$，立刻得到 $3B_2/40\leq\mathcal R\leq B_2/5$。若一列满足本文假设的核的 $B_j$ 对每个 $j\geq2$ 都趋于极限核对应的 $B_j$，则 $\mathcal R$ 也趋于极限核的 $\mathcal R$。

为证最后一句，测度总质量有界，在紧化 $[0,\infty]$ 上取任意弱收敛子列。积分中的比值在无穷大取一。对该弱极限和目标测度，函数

\[
 z\longmapsto \int\frac{\lambda+8}{\lambda+z(z+2)}\,d\eta(\lambda)
\]

在整数 $j\geq2$ 处相等，在 $\operatorname{Re}z>0$ 全纯且在每个 $\operatorname{Re}z\geq a>0$ 至多多项式增长。分母的两个根实部均非正，故模至少为 $a^2$，其余估计同上节。由相同的 Jensen 论证，二者在 $z=1$ 也相等。这正是所需极限，包括可能的质量向无穷大移动的情形。

### 仅保留角谱正性

设每级有正角谱 $w_k$，整数系数 $C_{n,k}$ 满足式 (1)，其中允许同时加上 $a_k+b_k n^2$。有限 Gibbs 谱是一个例子，双向频率按绝对值推前。若所有 $C_{n,k}$ 收敛至同一球面延拓的 $C_n$，则 $Q_{{\rm joint},k}\to Q_{\rm joint}$。因此再有 $A_{0,k}-A_{1,k}\to A_0-A_1$ 就能传递比较中的整个组合，不要求每级球面对称。

确实，令 $dm_k=(1+\omega^2)^{-2}dw_k$。对 $n\geq2$，

\[
 \int\frac{1+\omega^2}{n^2+\omega^2}\,dm_k(\omega)
 =\frac{C_{n,k}-C_{0,k}-n^2(C_{1,k}-C_{0,k})}{n^2(n^2-1)}.
\]

$n=2$ 处的积分至少为总质量的四分之一，故可同样取紧化上的弱极限。上式把所有整数 $n\geq 2$ 处的变换值确定为目标测度的变换值。再用上节的 Jensen 论证，在 $n=1$ 处两者也相等，即 $\int dm_k\to\int(1+\omega^2)^{-2}dw$。由式 (1) 得所称结论。特别注意，$C_{n,k}$ 加 $a_k+b_k n^2$ 时须将对应 $Q_k$ 减去 $b_k$。

若只给出光滑测试函数上的收敛，一个足以得到上述全部 $C_{n,k}$ 收敛的附加条件是存在 $0\leq \sigma<2$ 和与 $k$ 无关的常数 $K$，使减除后的 $G_k$ 满足

\[
 |\langle f,G_k g\rangle|\leq K\|f\|_{H^\sigma(S^3)}\|g\|_{H^\sigma(S^3)}.
\]

事实上 $u e^{in\tau}$ 在 $u\asymp\epsilon$ 的光滑环带截断的 $L^2$ 范数为 $O_n(\epsilon^2)$，$H^2$ 范数为 $O_n(1)$。插值得 $H^\sigma$ 范数为 $O_n(\epsilon^{2-\sigma})$，按二进环带求和即得光滑逼近的统一误差控制。这个统一界是充分条件，不能由极限核单独的标度次数推回所有正则核。

**应用边界**　若某个物理推导给出未经减除的模能量或开放角核的变分，还须证明它与式 (1) 的共同减除匹配，或在同一比较中显式消去局部差异。式 (6) 处理的是球面光滑源截断到轴的极限，不能据此排除另一个具有独立切口数据的量在轴上带附加项。

# 热标量维数的变分和单侧限制

**条件推导，待独立复核**　对长程能量算符 $\epsilon$ 作外点，得到一个混合四点的零矩与一个控制 $a'(x)$ 的对数矩，$a=\Delta_\epsilon$。在只有一个相关偶标量、分支在高斯端趋于 $3/2$ 的情形，下文给出两种不依赖 $a$ 的先验上界的判据。只须在可能的越界区 $3/2<a<31/20$ 检查。任一判据都给出
$$
 a(x)\le3/2 .
\tag{1}
$$
这样可以推出 [ceiling.md](ceiling.md) 中长程需要的谱区间。用到的混合动能变分与混合相关函数的符号仍待证明。它们是新增的充分条件，不能由已有的单场交叉证书自动得到。

## 两个外点换成能量算符

以 $x\in(1/2,3/4)$ 为参数，$y=3-x$，$s=3-2x$，$S=4\pi$。取单位二点的标量 $\phi,\epsilon$，固定动能场为 $\varphi=\sqrt R\phi$，$R>0$。记
$$
 \lambda=\lambda_{\phi\phi\epsilon},\qquad
 m=\lambda_{\phi\phi\epsilon}\lambda_{\epsilon\epsilon\epsilon},\qquad
 P(z)=\langle\epsilon(0)\epsilon(n)\phi(z)\phi(\infty)\rangle-1,
 \qquad |n|=1 .
$$
$m$ 在改变 $\epsilon$ 的符号下不变。记 $N(r)$ 为上式四点函数（减一前）在 $|z|=r$ 的角平均，平均测度为 $d\Omega/S$。本节在 $3/2\le a\le31/20$ 工作。使用以下输入。

* 取酉共形径向谱、离散局部有限、分离点的交叉与收敛 OPE。$\phi\times\phi$ 中非恒等标量初级态只有 $\epsilon$ 低于三，且没有维数三的标量。将投影到 $\epsilon$ 的向量归一，$\lambda\ne0$。若存在简并，假设三点乘积按该投影取值，且所取外算符沿分支可跟踪。
* 使用下述固定动能混合变分。它只取同次数的对数系数。不同于 [variation.md](variation.md) 对磁化场的二点振幅还要读取常数，热标量外腿的有限常数重定义不影响这里的两个矩。

定义
$$
 {\cal P}_\epsilon(\eta)=\operatorname{FP}\int d^3u\,d^3v\,
 |u-v|^{-2y+2\eta}
 \left[\langle\epsilon(0)\epsilon(n)\phi(u)\phi(v)\rangle-|u-v|^{-2x}\right],
 \quad
 B_\epsilon(\eta)=-\tfrac12 K_0(x+\eta)R\,{\cal P}_\epsilon(\eta).
\tag{2}
$$
这里 $K_0<0$ 见 [ising.md](ising.md) (1)。同一个 $R$ 来自两条内部的固定动能场。用 [variation.md](variation.md) (5) 的反演及交比解析有限部分。取外点距离为 $d$。**混合变分输入**为实际的
$d^{2a}\partial_x\langle\epsilon(0)\epsilon(dn)\rangle=-2a'\log d$
与
$$
 \operatorname{FP}_{\eta=0}\partial_\eta
 \left[d^{2\eta} B_\epsilon(\eta)\right]
\tag{3}
$$
之差不含 $d^0\log^j d$，$j=1,2$。$\operatorname{FP}_{\eta=0}$ 取 Laurent 常数项，正则化的参考长度固定。只要求可取导数的参数上成立。例如实际响应由动能切向插入、局域调谐和外算符重定义组成，后两者只有其它次数和同次常数，且处方差也满足这一限制时，(3) 给出所需输入。若出现同次对数项则必须计算，不能以局域性直接排除。

## 两个矩

令
$$
 I_j=\frac1S\operatorname{FP}\int_{\mathbb R^3}P(z)\log^j|z|\,d^3z,\qquad j=0,1 .
$$
无穷远有限部分按球截断取常数项。则
$$
\boxed{\displaystyle I_0=0,\qquad a'(x)=-S^2 K_0 R\, I_1 .}
\tag{4}
$$
若 [ceiling.md](ceiling.md) 的 $h$ 关系也成立，则 $a'=I_1/h$。这里的 $I_1$ 与 [ising.md](ising.md) 能量外态的 $H_\epsilon'(y)$ 不同。

### 证明

按 [variation.md](variation.md) (4)–(6) 先作固定 $0$、互换 $n,\infty$ 的反演，再模去伸缩转动，最后反演回去。外腿一对的维数相同，所以中间坐标带 $0,\infty$ 两个 $\epsilon$ 的相关函数在整体伸缩下只留下两个内腿的次数 $-2x$。第一次反演的外腿规范因子均为一。最后一次反演把 $\epsilon$ 送回 $0,n$，把一条 $\phi$ 送到无穷。因而所得式恰以本节的 $P$ 取代单场的 $G-1$。写 $r=|z|,\ l=|n-z|$，只需使用权重展开的前两项
$$
 {\cal P}_\epsilon(\eta)
 =\operatorname{FP}\int P(z)
 \left[\frac S\eta-S(\log r+\log l)+O(\eta)\right]d^3z .
\tag{5}
$$

说明混合情形所需的估计。$z=0,n$ 的碰撞最多有 $r^{-a-x}$ 或 $l^{-a-x}$ 的幂，因 $a+x<3$ 仍容许小幂及对数。无穷远处 $\epsilon\epsilon$ 和 $\phi\phi$ 通道的角投影是两个矩阵元的乘积。用两种相同场 OPE 的正谱和 Cauchy–Schwarz 可在固定内半径控制绝对级数。除去恒等后，最低幂为 $m r^{-a}$。低标量的一级矢量能量 $a+1>2$，零角次项能量 $a+2>3$。其它零角能量也都严格高于三，维数三的自旋二首项不贡献角平均。故在小 $\eta$ 圆周上，远端权重展开的常数项只需减掉低标量，一次谐波项与矢量谱配对，余项额外带 $r^{-2}$，均适用前文的解析延拓。又 $P(n-z)=P(z)$。换截断球心时首个标量的壳层一阶角积分为零，剩下误差为 $O(T^{1-a}\log T)$ 或更小。故两个对数的有限部分相同。

由 (5) 得
$$
 {\cal P}_\epsilon(\eta)=S^2 I_0/\eta-2S^2 I_1+O(\eta).
$$
写 $B_\epsilon=b_{-1}/\eta+b_0+b_1\eta+O(\eta^2)$，则 (3) 等于 $b_1+2b_0\log d+2b_{-1}\log^2d$。二次项先给 $b_{-1}=0$，即 $I_0=0$。一次项给 $b_0=-a'=S^2 K_0 R I_1$，证毕。

### 绝对收敛形式

由于 $a<3$，$r^{-a}$ 及其与 $\log r$ 的乘积在零端可积，各自全半轴的有限部分为零。由无穷远的严格零角间隙，
$$
 I_j=\int_0^\infty
 r^2\big[N(r)-1-mr^{-a}\big]\log^j r\,dr ,
 \qquad j=0,1 .
\tag{6}
$$
这两个一维积分绝对收敛。$r=1$ 的相遇在完整三维体积中可积。式 (6) 也可用径向壳平均直接定义，无需在 $r=1$ 处逐态求和。

## 第一判据

若某个 $r_*>0$ 使
$$
 \big[N(r)-1-mr^{-a}\big](r-r_*)\ge0
\quad\text{对几乎处处的 }r,
\tag{7}
$$
则 $I_1\ge0$。确实，由 $I_0=0$ 可以把 (6) 的 $\log r$ 换为 $\log(r/r_*)$。更弱地，仅要求
$$
 U(t)=\int_0^t r^2\big[N(r)-1-mr^{-a}\big]\,dr\le0
 \quad(0<t<\infty)
\tag{8}
$$
也足够。两端有幂余量，故 $I_1=-\int_0^\infty U(t)\,dt/t$。条件 (7) 蕴含 (8)，允许等号和多个零点。

### 高斯检验

对广义自由场及 $\epsilon={:}\phi^2{:}/\sqrt2$，有 $a=2x,\lambda^2=2,m=4$，并且 $P(z)=2r^{-2x}+2l^{-2x}$。设 $1<2x<2$。因为以原点为中心的球上积分径向递减函数时，同心的积分最大，(8) 成立。也可以把两球重叠的壳层逐层积分证明这一点。对数矩是 $2h_{\rm GFF}$，对应沿广义自由分支 $a'=2$。此检验只核对混合变分的符号和系数。长程相互作用分支在高斯端还有局域耦合的切向，不能从这个检验推断它的端点导数。

## 第二判据

这一版只要求角平均的三个比较。对用到的 $x$ 同时保留单场零矩 $H_x(y)=0$。假设
$$
\begin{aligned}
 m&\ge\lambda^2,\\
 V(r)&=\sqrt r\,[N(r)-\lambda^2r^{-a}]
       \quad\text{在 }0<r<1\text{ 非减},\\
 N(r)&\ge 1+m r^{-a}(1+r^{-2}/64)
       \qquad (r>1).
\end{aligned}
\tag{9}
$$
则 $I_1>1/400$。外段的 $1/64$ 不超过低标量首个零角后代的相对权重 $a(a-1)^2/[24(a-1/2)]$，后者对 $a\ge3/2$ 递增。若所有较高零角态的混合系数之和在每个半径非负，该段条件自动成立。内段不要求把全部奇谱逐态辨认。

### 证明

在 $H_x(y)=0$ 中，恒等项为 $1/s-1/3\ge1/6$。只保留一个负项即得
$$
 \lambda^2\ge
 \frac{1/s-1/3}{1/(3-a)-1/(a+s)}
 \ge \frac{1/6}{20/29-20/71}>\frac25 .
\tag{10}
$$
分母为正。取 $\alpha=2/5$，$D=3-a$。由 $I_1=I_1+\alpha I_0$，
$$
\begin{aligned}
 I_1={}&\frac19-\frac\alpha3
 +(m-\lambda^2)\left(\frac1{D^2}-\frac\alpha D\right)\\
 &+\int_0^1 r^2(\log r+\alpha)[N(r)-\lambda^2 r^{-a}]\,dr\\
 &+\int_1^\infty r^2(\log r+\alpha)[N(r)-1-mr^{-a}]\,dr .
\end{aligned}
\tag{11}
$$
首行的常数来自内段减掉的一，第二项来自内段的两个 $r^{-a}$。它的系数为正。内段积分用权 $r^{3/2}dr$，$\log r+2/5$ 在此权下均值为零，与非减 $V$ 配对非负。也可在对数变号处减掉 $V(\exp(-2/5))$ 逐点判断。

外段由 (9) 及 $a-1\le11/20$ 至少为
$$
 \frac m{64}\left[\frac1{(a-1)^2}+\frac{2}{5(a-1)}\right]
 \ge\frac{61m}{968}.
$$
合并即得 $I_1\ge-1/45+61m/968>-1/45+61/2420>1/400$。证毕。式 (11) 同时明确给出允许小幅偏离 (9) 的余量。

### 混合通道的符号

在 $r<1$，零角权含
$\langle\phi|\bar\epsilon|E\rangle\langle E|\bar\phi|\epsilon\rangle$。
能量 $x$ 的项给 $\lambda^2 r^{-a}$，但一般后代与非零自旋的乘积不能作模方处理。例如 $\phi$ 的首个零角后代在该乘积中的相对权为
$$
 \frac{(a-2x)(1+a-2x)a(a-1)}{24x(x-1/2)} .
$$
这是将拉普拉斯分别作用在三点矩阵元的 $|n-z|^{a-2x}$ 与 $|n-z|^{-a}$ 上后除以后代范数。它与 [ising.md](ising.md) (16) 里两个外态都为 $\epsilon$ 的平方项不同。外段同样是 $\epsilon\epsilon$ 与 $\phi\phi$ 的混合投影。本文没有从反射正性推出 (7) 或 (9)。

## 排除越界

设相关标量分支 $a(x)$ 连续且局部绝对连续，$\lim_{x\uparrow3/4}a(x)=3/2$。若在 $3/2<a(x)<31/20$ 的开集几乎处处有上述混合变分、谱输入和任一判据，则 $a'\ge0$ 于该开集几乎处处。对
$$
 f(x)=\min\big((a(x)-3/2)_+,1/20\big)
$$
作绝对连续链式法则。常值水平集上导数几乎处处为零，故 $f'\ge0$ 几乎处处。由 $f\ge0$ 及高斯端极限为零，得 $f=0$，这就是 (1)。无需先知道哪一点是第一次碰到 $3/2$，也不需端点的微扰斜率。

因此在 [ceiling.md](ceiling.md) 的其余条件下，若全程恰有一个耦合的相关偶标量且无维数三标量，并满足本节判据，即可推出该文的正间隙。这里把一个全程上界问题转为窄区间上的混合相关函数问题。它需要额外的混合输入，实际应用仍缺相应符号、调谐、谱以及球面匹配的证明。

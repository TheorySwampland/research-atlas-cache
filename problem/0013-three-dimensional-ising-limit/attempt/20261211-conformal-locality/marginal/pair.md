# 二点剖面的反频率障碍

[低质量端点 (1)](endpoint.md) 的取等情形只要求 $Z$ 的谱测度上几乎处处为二点概率，两权和距离都可以变化。本页证明一条**条件排除**。额外假设仅施于一枚角向量，尚未由实际网得到。在成立时，不需要预设角向量的循环性或任何自旋图域。

## 前提与结果

除[全轨道接触谱](../light/tail.md)所列的候选输入外，采用 08 端[径向联络 (1)–(3)、(8)](../../20261211-ising-c4-08-even-spectrum/ward/connection.md)及[正长度微分 (4)](../../20261211-ising-c4-08-even-spectrum/ward/trace.md)所用的图域和局部化。以下先限于它们的伸缩不变概率。记 $M$ 为内部质量，$S$ 为静止自旋，$G(f)=\mu(f)$ 读取实际位置 $x$。按[径向表示 (1)–(2)](../../20261211-ising-c4-08-even-spectrum/radial.md) 在正长度部分取坐标
$$
   \mathcal K_+=L^2((0,\infty),d\lambda;\mathcal N),\quad
   G(f)(\lambda)=\nu(f(\lambda\,\cdot\,)),\quad
   Z(\lambda)=\sqrt{\pi/2}\, d/\lambda .
$$
$Z$ 仅在正长度带读取。$\nu$ 在交换谱上给无量纲概率 $\rho$，均值零、方差一。记 $\mathcal V_A$ 为角能量 $A$ 的型域，$C$ 是联络型，$d\in\mathcal V_A$ 满足 $(A-9/4)d=-3iCd$ 于对偶空间。

**结论**　若
$$
     Cd=0\quad\text{于 }\mathcal V_A^*,\qquad
     \rho\text{ 在 }d\text{ 的谱测度下几乎处处恰有两个支点},           \tag{1}
$$
则 $d=0$。换言之，$Cd=0$ 时若 $B>0$ 则[负一阶矩上盖](endpoint.md)必为严格不等式。此处 $Cd=0$ 只指型的一槽消失。没有假设 $C$ 是算子或 $C=0$，也没有假设其余谱点上的位置概率离散。

## 循环方向上的质量约化

用 $\mathcal P$ 表 $\nu(g)$ 与恒等所生成的多项式代数，$g$ 为实光滑紧支函数。令 $\mathcal N_d=\overline{\mathcal P d}$，以底空间范数闭包。要证
$$
        Au=\tfrac94 u,\qquad Cu=0
                              \qquad(u\in\mathcal N_d).             \tag{2}
$$
仅有[角能量的循环压缩 (1)](../../20261211-ising-c4-08-even-spectrum/ward/cyclic.md)一般不足以认定这些向量是特征向量。

取实 $F\in\mathcal P$。由径向联络稿，乘子保持 $\mathcal V_A$，有
$$
    [C,F]=0,\qquad
       \Gamma_F=\tfrac12[F,[A,F]]\ge0 .
$$
$\Gamma_F$ 是有界乘子，按循环压缩稿的表示，它在每个共同谱点为某函数到 $\operatorname{span}\{1,y\}$ 在 $L^2(\rho)$ 中的距离平方。故在二点事件 $E$ 上为零。这里 $E$ 也可写成支点至多两个的事件，因方差已等于一。特别 $\Gamma_F d=0$。置 $L_F=i[A,F]$，作为 $\mathcal V_A$ 上的 Hermitian 型。按型有
$$
       e^{-itF}A e^{itF}=A+tL_F+t^2\Gamma_F .
$$
指数级数在型域中收敛，因 $F$ 在该域上由闭图有界，三阶交换子为零。对实 $t$ 的非负性给
$$
       |L_F(h,h)|\le2 A(h,h)^{1/2}\|\Gamma_F^{1/2} h\| .
$$
取 $h=d+\epsilon e^{i\alpha}k$，除以 $2\epsilon$ 令 $\epsilon\downarrow0$ 并对 $\alpha$ 优化，得到
$$
       |L_F(k,d)|\le A(d,d)^{1/2}\|\Gamma_F^{1/2}k\| .
$$
因此 $L_F d$ 由底空间向量 $z_F$ 表示，且 $\mathbf1_E z_F=0$。

另一方面，取 $H=\nu(g_1)\nu(g_2)\nu(g_3)$，其中三个实非负光滑紧支函数有两两不交支撑。$Hd=0$ 且 $[H,L_F]d=0$，后式因混合的二阶交换子也是在 $E$ 上为零的乘子。故 $H z_F=0$。可数选取有理开区间内的函数，使 $H>0$ 的这些事件覆盖 $E^c$，因为每份有三个相异支点的概率有三只这样的窗可选。故 $z_F=0$。由 (1) 得 $Ad=9d/4$，从而 $AFd=9Fd/4$ 为底空间等式，$CFd=0$ 为型等式。复线性及闭性给 (2)，因该特征空间上型范数与底范数等价。

按 08 端[正长度微分 (4) 及其核证明](../../20261211-ising-c4-08-even-spectrum/ward/trace.md#正长度上的微分与约化)，对每枚 $u\in\mathcal N_d$ 和 $\chi\in C_c^\infty(0,\infty)$，
$$
   M^2(\chi u)=(-\chi''+2\chi/\lambda^2)u .
$$
因此 $\mathcal K_d=L^2(d\lambda;\mathcal N_d)$ 约化 $M$，以三半阶 Hankel 变换 $\mathcal H$ 作质量变换。具体地，$\chi u$ 的张成在上述径向算子的图中为核，其闭包为自伴限制，因而在全空间中约化。这里未断言 $\mathcal K_d$ 约化自旋。

## 反频率恒等式

令 $P$ 是任意静止自旋谱投影。对 $f\in C_c^\infty(0,\infty)$，取
$$
    f_+(x)=\mathbf1_{x>0} f(x),\qquad
    f_-(x)=\mathbf1_{x<0}\overline{f(-x)},\qquad
    W_\pm=G(f_\pm)Z .
$$
则
$$
    \boxed{\qquad \|M^{1/2}P W_+\|=\|M^{1/2}P W_-\| .\qquad}          \tag{3}
$$
两个自旋投影相同。由质心和方差，$E$ 上有
$$
      \rho=w\delta_t+(1-w)\delta_{-1/t},\qquad
      t>0,\quad w=\frac1{1+t^2},\quad wt=(1-w)/t .
$$
在 $\mathcal N_d$ 中按 $d$ 的谱测度读 $t$，这可由有界函数 $\int y_+\,d\rho$ 与 $\rho(\mathbb R_+)$ 的比值测得。令 $a(x)=f(x)/x$，$b=\mathcal H a$。略去公共因子 $\sqrt{\pi/2}$，两波在长度和质量坐标中分别为
$$
 \begin{array}{c|cc}
              & W_+ & W_-\\ \hline
    \lambda  & wt\,a(t\lambda)d
                & (1-w)t^{-1}\overline{a(\lambda/t)}d\\
    M        & w\, b(M/t)d
                & (1-w)\overline{b(tM)}d .
 \end{array}
$$
变换核为 $\sqrt{2/\pi}(\sin(M\lambda)/(M\lambda)-\cos(M\lambda))$，故缩放因子如表。因 $a$ 光滑紧支，$b$ 在无穷迅降、零点为 $O(M^2)$。一切式子先在 $t$ 的正紧段成立，原长度平方范数的权分别为 $w^2 t,(1-w)^2/t$，均有界，故可去截。

$P$ 在 $\mathcal K_d$ 的压缩与质量和伸缩都对易，因为该子空间约化两者。故在表中的质量表示下它是一枚与 $M$ 无关的正压缩 $T$ 作用在 $\mathcal N_d$。确实，先与质量对易给出可分解乘子，再由对数平移不变性得到常量。于是 $\|M^{1/2}P W_\pm\|^2$ 只须在 $dM$ 表示中对 $W_\pm$ 积分 $M T$。取 $m=\log M$，$c(m)=e^m b(e^m)$。相应的 $L^2(dm)$ 向量为
$$
        h_+(m)=wt\,c(m-\log t)d,\qquad
        h_-(m)=wt\,\overline{c(m+\log t)}d .
$$
由于 $wt\le1/2$，二者的平方范数均有限。取 Fourier 变换，$\widehat h_+(\xi)$ 与 $\widehat h_-(-\xi)$ 分别是 $\widehat c(\xi)$ 与 $\overline{\widehat c(\xi)}$ 乘**同一枚** $wt\,e^{-i\xi\log t}d$。对 $T$ 的二次型积分相等，证 (3)。

## 两侧的自旋分离

反设 $d\ne0$。取非零实 $g\in C_c^\infty(0,\infty)$，在 (3) 用 $f(x)=e^{ivx}g(x)$，$v\to+\infty$。则两侧的 $W_\pm$ 均为正频率 $G(e^{ivx} g_\pm)Z$，其中 $g_\pm$ 以相同规则定义。令
$$
      T_v=\frac{2SM}{v^2+M^2},\qquad D_v=(1+M^2/v^2)^{1/2}.
$$
由 [02 联合极限的向量式 (4)](../../20261211-ising-c4-02-entropy/review/joint.md#在慢变输入上平移总动量)，
$$
    \|D_v(W_\pm+g_\pm(T_v)N_v)\|\to0 .
$$
这里该页在 $Y_v^\natural$ 一侧取 $L_v=-T_v$，换轴后自旋变号，故在 $N_v$ 一侧为 $T_v$。取 $P=\mathbf1_{S>0}$，即有
$$
        \|D_v(I-P)W_+\|+\|D_v P W_-\|\to0 .
$$
由 (3) 和 $M/v\le D_v^2$ 得 $v^{-1}\|M^{1/2}W_+\|^2\to0$。但用 06 端[质量分辨 (1)](../../20261211-c4-06-exterior-response/scalar/mass.md)，对任意 $0\le\phi(u)\le u$ 的紧支连续函数，
$$
  \lim_{v\to\infty}\langle W_+,\phi(M/v)W_+\rangle
      =\frac\pi2\int d\|E_t d\|^2\,w^2 t\,\phi(t)
                         \int_0^\infty |g(x)|^2\frac{dx}{x^2}.
$$
$E_t$ 表 $t$ 的谱测度。这里正支点为 $x=\lambda t$，对应质量比正好是 $t$，乘 $\lambda^{-2}d\lambda$ 作换元得到所列因子。因 $t$ 为正且有限，可选取 $\phi$ 使右边严格为正，矛盾。

**核验边界**　两点权重即使有处处正的连续密度也不影响证明。08 端[稀疏权重障碍](../../20261211-ising-c4-08-even-spectrum/selection/angular/atom.md)无需 $Cd=0$，该处可排除的固定权重集合受其 (1) 限制。本页的 (3) 需要全循环方向上统一的径向质量变换。只知 $C$ 在循环空间中的压缩消失，不足以得到该变换。

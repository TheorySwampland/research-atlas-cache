# 任意远窗上的换轴极限与正长度输出

## 1　结论

采用题定三维临界 Ising 的一条实际磁切线 $X$。上游均按所列手稿及各自前提作候选使用。02 [逐枚高频等距 (1)][high] 曾把整份输入的范数化为一维导数积分。这里保留换轴后的真长度，并让两次实验的总动量相差任意固定量。得到的算子有一个看似矛盾的性质。

* 任取两枚互离的输入开区间，即使一个在很远的左侧、另一个在很远的右侧，它们在高频极限中能逼近**完全相同的正长度输出**。
* 从任何一个这样的窄窗都能读出全部三变量余项。在正长度带上还能用同一列窗、同一组系数，对所有实际切线同时逼近零参数剪切波。它在非固定切线上非零。使用许多互离的输入带分别制备时，所付的代价受到一条可求和的限制。

这里的逼近是先令总动量趋于无穷，再增加测试的复杂度。没有对这些代价取一致上界。第 5 节给出光滑化极限和精确的二阶矩条件。

### 记号

用[特征线稿](characteristic.md)的内部质量 $M$、真长度 $r=\Lambda$、位置概率 $P(dx)$ 和 $G_f=P(f)$。在共同谱点 $\omega$ 上 $P_\omega$ 居中，$P_\omega(x^2)=r^2$。记
$$
 \nu(p)=1-G_{\exp(ipx)},\quad
 v_p=J_t[p^2/(M^2+p^2)]-J_w[Mp/(M^2+p^2)],\quad Z_p=Z-v_p .
$$
令 $v_0=0$。$Z=J_t1=-J_\ell 1/2$ 只在正长度上读。沿用 02 [局部定义 (1)–(3)][zero]、[完整换轴 (2)–(3)][vec] 的 $\mathscr R(s)$。在位置测度的等距膨胀中用 $x$ 表另抽的一个位置，$\iota u(\omega,x)=u(\omega)$，内积第二槽线性。$r$ 仍只依赖 $\omega$。

取任意非空有界开区间 $I$，$\overline I$ 不含零。取 $g\in C_c^\infty(I)$，约定
$$
 g(y)=\int \widehat g(p)e^{ipy}dp,\qquad
 \widehat g(p)=(2\pi)^{-1}\int g(y)e^{-ipy}dy .
$$
取 $F$ 为支在 $[a,b]\subset(0,\infty)$ 的光滑长度窗，可以是复窗。给定 $h\in\mathbb R$，定义两份实际内部向量
$$
 W_{s,h}(g,F)=
   \frac{M}{|s+h|}\,F(r)\mathscr R(s+h)
             (s+h)^2 G_g Z_{s+h}.
$$
乘子和质量的先后顺序如式所示。用两项直和
$\mathbb W_{L,h}=2^{-1/2}(W_{L,h},W_{-L,h})$。这里两次平移都加 $h$，不把 $h$ 反号。则任意有限多组实验的整张 Gram 表逐项收敛
$$
 \boxed{\displaystyle
   \lim_{L\to\infty}
   \langle\mathbb W_{L,h_i}(g_i,F_i),\mathbb W_{L,h_j}(g_j,F_j)\rangle
     =\langle e^{ih_i x}F_i \mathcal T g_i,
                   e^{ih_j x}F_j \mathcal T g_j\rangle ,
 \qquad
 \mathcal T g=\int p^2\widehat g(p)e^{-ipx}\iota Z_p\,dp .}          \tag{1}
$$
末式在 $r\ge a$ 上按向量积分。全空间时用 $e^{-ipx}\iota Z_p-\iota Z$ 代替被积向量，因为 $\int p^2\widehat g(p)\,dp=0$。对这份全空间向量，02 [等距式][high] 即
$$
       \|\mathcal T g\|^2=\int |g'(y)|^2 k_X(y)\,dy,\qquad
       k_X(y)=\tfrac18\int m^3 e^{-m|y|}dD_X(m).                   \tag{2}
$$
(1) 用普通极限，无需在频率长区间平均。等距式 (2) 用来估算代价，不能只由 (2) 极化就插入 $F$ 或 $e^{ihx}$。

## 2　先换轴再截到正长度

写 $D_s=(1+M^2/s^2)^{1/2}$。下文用到的型输入是 02 [内部质量型 (1)–(3)][mass]、[调和波][harm] 及[单切线版][eng]。特别是 $F(r)$ 保持质量图且
$$
 \|MFu\|\le C_F(\|Mu\|+\|u\|).
$$
可由二重对易式对实窗先平方，再用 $F$ 与常数的光滑平方和分解得到。对正长度截断 $\chi$，同一调和式给
$$
 \|M\chi Z_p\|^2+p^2\|\chi Z_p\|^2=\|\chi' Z_p\|^2 .
$$
取实窗，复窗用实虚两部的上盖。选扩大一点的截断配合 [02 长度尾 (2)][zero]，$F Z_p$ 在质量图内有共同上盖 $C_F e^{-c_F|p|}$。在底空间
$$
        \|F(Z_p-Z_q)\|\le C_F\sqrt{|p-q|} .                        \tag{3}
$$
这是由 $\|v'_p\|\lesssim |p|^{-1/2}$ 两侧积分，穿过零时分两段。质量图内局部连续性也可直接对 $Z_p-Z_q$ 乘同一实截断，用调和方程的差和平方乘子公式。此处源项只在零长度，不进入测试。

为免在小长度上对 $Z_p$ 直接求导，说明下述估计。令 $A_p=\nu(p)/p^2$，$A_0=r^2/2$。对 $|t|\asymp |s|\ge1$，
$$
 \|D_s A_p Z_t\|\lesssim |s|^{-3/2},\qquad
 \|D_s A_p\partial_t Z_t\|\lesssim |s|^{-5/2},                     \tag{4}
$$
常数对 $p$ 一致。事实上去掉常数和线性项后逐点有 $|A_p|\le r^2/2$，实、虚部的梯度平方和由 $P(|(e^{ipx}-1)/p|^2)\le r^2$ 控制。先缩放到 $|s|=1$。在 $r\sim d$ 上对 $u=Z_t,\partial_t Z_t$ 用实长度截断。局部 $H=M^2$ 方程为 $(H+t^2)u=0,-2t Z_t$，第二个可由差商取得。两者在此带的普通范数均至多 $C d^{-1/2}$，在 $d>1$ 时可再乘 $C e^{-c d}$，来自[显式长度尾][zero]及其导数，亦见 [02 两槽证明][speed]。乘 $A_p$ 和该截断时，乘子大小 $O(d^2)$，梯度 $O(d)$。实乘子 $B$ 用
$\|MBu\|^2=\Re\langle Hu,B^2u\rangle+\langle u,\Gamma_B u\rangle$，复乘子分别估计。故每带的质量图范数至多 $C(d^{1/2}+d^{3/2})$，大带仍有指数因子。二幂求和再换回单位给 (4)，差商估计同样成立。$A_p$ 与 $G_g$ 的上端积分都可先这样截断。

暂将 $s+h$ 记为 $s$。因 $g(0)=0$，
$$
 s^2 G_g Z_s=-\int p^2\widehat g(p)s^2 A_p Z_s\,dp .
$$
在 $|p|>|s|/2$ 部分按 (4) 费用为任意负幂。在其余部分将 $Z_s$ 换成 $Z_{s-p}$，在 $D_s$ 图的总误差为 $O_g(|s|^{-1/2})$。由于 $\mathscr R(s)$ 是与 $M$ 对易的酉对合，乘 $(M/|s|)F\mathscr R(s)$ 后仍是小量。按[完整换轴][vec]，
$$
 s^2\mathscr R(s) A_p Z_{s-p}
  =\frac{s^2}{(s-p)^2}\nu(s-p)Z_p+
                  \mathscr R(s)s^2\mathcal E(p,s-p).             \tag{5}
$$
第一项在乘 $F$ 后有界于 $D_s$ 图，常数可取 $C_F$。因为 $F Z_p$ 有上述图界，而调制乘子梯度至多 $|s-p|$。费用系数可换成一，误差 $O_g(1/|s|)$。其中无调制的 $F Z_p$ 经 $M/|s|$ 后也可略去。

说明第二项为何消失。置 $z=im$，它在反射前的正偏振系数为
$$
     E_p(m)=\frac{s^3 z}{(s+z)^2(p-z)(s-p+z)} .
$$
负行换 $z\mapsto-z$。仅有 $|E_p|\le C$ 不够。用 $\int p^2\widehat g(p)\,dp=0$ 扣去 $E_0$，被略去的外段由 $\|D_s E_0\|\lesssim\sqrt{|s|}$ 和迅降支付。对于 $|p|\le |s|/2$，
$$
 |E_p-E_0|\le C(1+m/|s|)^{-3}
              \left(\min(1,|p|/m)+|p|/|s|\right).
$$
这是分开改变两个分母。由 $D_X([0,u])\lesssim u$ 分段求和，
$$
   \|E_p-E_0\|\lesssim\sqrt{|p|}+|p|/\sqrt{|s|},\qquad
   \|(M/|s|)(E_p-E_0)\|\lesssim |p|/\sqrt{|s|}.
$$
其中范数是剪切嵌入的范数。故只在左乘 $(M/|s|)F\mathscr R(s)$ 后才丢弃此差，不能在普通范数下直接丢弃。综上，在输出普通范数内有
$$
 W_{s,0}(g,F)=
     \int p^2\widehat g(p)\frac M{|s|}
             G_{\exp(i(s-p)x)}(F Z_p)\,dp+o(1).                    \tag{6}
$$
这里先放 $F$ 再放 $M$ 使得 (6) 不需无界交换子的极限。

## 3　相反调制与带偏移的 Gram 表

对固定光滑有界 $k$ 及其有界导数，$u\in\operatorname{Dom}M$，记
$$
 C_L(k,u)=\frac1{\sqrt2}\big((M/L)G_{k e^{iLx}}u,
                              (M/L)G_{k e^{-iLx}}u\big).
$$
由[相反调制 (4)、(5)、(15)][hel]，
$$
 \lim_L\langle C_L(k,u), C_L(l,w)\rangle
                         =\langle u,G_{\bar k l}w\rangle .         \tag{7}
$$
具体地，先取光滑紧窗，对两侧用 (15) 换成 $k(2S/M) B_Lu$ 与 $l(2S/M) B_Lw$，再由该稿 (1) 极化。这样连反对称部分也保留了。对 $k=e^{i\alpha x}$ 的延拓可先乘平滑截断 $\chi(x/n)$。对实窗 $h$ 的两反向波由该稿 (3)–(5) 得极限平方范数 $\langle u,G_{h^2}u\rangle$，故取 $h$ 为截去的尾的实、虚部，支配收敛即可。也可直接在 (15) 采用该稿允许的光滑有界窗。

在 (6) 取 $s=\pm L+h$，分母换成 $L$。输入 $u=F Z_p$ 的图界及乘子型界给 $C_{F,h}(1+|p|)$ 的上盖。用 (7) 和支配收敛得到 (1)。在该结论中，每个输出还满足 $M/L$ 逃出固定紧段，$M/L^2$ 紧，均按平方谱质量理解。只需对每个 $p$ 用调制稿 (1)、(15)–(16)，再按同一上盖积分。不要求每个固定 $L$ 的输出有谱隙。

输入的真长度可以预先截到 $r\le C\log L/L$，用在该带前半段等于一的光滑截断。(4) 的分带证明在换算后从 $c C\log L$ 起有指数尾，取足够大的 $C$ 可付掉 $\sqrt L$。注意 $I$ 是一次位置抽样的窗，与真长度的这个小区间完全不同。

## 4　任意开窗的可达空间

引入只在目标空间里使用的向量
$$
              B_F(p)=F(r)e^{-ipx}\iota Z_p .
$$
它满足共同的指数上盖及 $1/2$ 阶连续性
$$
 \|B_F(p)\|\le C_F e^{-a|p|/2},\qquad
 \|B_F(p)-B_F(q)\|\le C_F\big(\sqrt{|p-q|}+|p-q|\big).
                                                                    \tag{8}
$$
第二式对参数变化用 (3)，对指数变化用 $P(x^2)=r^2$ 及长度带上盖。

**任意开区间都给同一闭空间**，不必使用偏移 $h$，
$$
 \boxed{\quad
 \overline{\{ F\mathcal T g:g\in C_c^\infty(I)\}}
    =\overline{\operatorname{span}}\{ B_F(p):p\in\mathbb R\} .
 \quad}                                                           \tag{9}
$$
事实上
$$
 H_F(y)=\frac1{2\pi}\int_{\mathbb R}p^2 e^{-ipy}B_F(p)\,dp,\qquad
       F\mathcal T g=\int g(y)H_F(y)\,dy
$$
在 $|\Im y|<a/2$ 解析。若向量与左边正交，标量测试在 $I$ 上为零，因而在全轴为零。Fourier 唯一性及 (8) 给对右边正交，特别包括 $p=0$。若空间非零，任何两区间之间的投影后交叉 Gram 表都不可能全零。另一方面 (2) 给出投影前的完全正交。这是长度截断产生的真实效应。

还有一致版本。给定 $I,F,p_0$ 和 $\epsilon>0$，**同一枚** $g\in C_c^\infty(I)$ 满足
$$
           \sup_X\|F\mathcal T_X g-B_{F,X}(p_0)\|<\epsilon .        \tag{10}
$$
不需各切线有共同 Hilbert 标架。取各 Hilbert 空间的有界积，用上确界范数。(8) 给范数连续性及指数上盖，上述积分仍是这个 Banach 空间中的通常积分。对任意连续线性泛函使用同一解析论证即可由 Hahn–Banach 得出 (10)。实目标在具有相应实结构时也可对称化，此处只需复线性制备。

**能恢复什么。** 固定一个 $I$，只知道 (1) 左边在所有测试和偏移下的极限，即已知道
$$
     \langle B_{F_1}(p),e^{ihx}B_{F_2}(q)\rangle
$$
的全部数值。可直接对两份输入变量 $y,z$ 做实解析延拓再取 Fourier 变换，除以 $p^2 q^2$，最后以连续性补回两轴。取 $F_1=F_2$ 为趋于一的长度带截断，偏移分别取 $q-p$ 和 $q-p+t$，相减后去截断，得到
$$
                    \langle Z_p,\nu(t)Z_q\rangle .                 \tag{11}
$$
此处是先相减，因 $|\nu(t)|\le \min(2,t^2r^2/2)$，用长度尾在短端和长端求和即可。由 08 [三参数式 (1)][perm]，这读到的不止是 $t=p-q$ 上的值。给定真实剪切谱即恢复其全部解析余项。剪切谱本身也可从同一实验得到。由恢复的 $B_F(p)$ 内积和位移可取 $F e^{-ipx}\iota Z_p-F e^{-ipx}\iota Z$ 的范数，撤去长度截断得
$\|v_p\|^2=\int p^2/(p^2+m^2)\,dD_X(m)$，这是 Stieltjes 变换，$v_p$ 无零长度分量见[完整换轴 (1)][vec]。没有由这些三槽数据推断所有高阶磁矩已被重建。

### 单点附近也足够

给定任一 $y_0\ne0$，只取该点的全部阶导数就能替换区间上的测量。由 (8) 有
$$
       \|H_F^{(j)}(y_0)\|\le C_F(j+2)!(2/a)^{j+3}.
$$
对 $F$ 固定、输入窗有限的映射 $L^2(I)\to\mathcal K_{\rm dil}$（位置膨胀空间），一致有指数衰减的奇异值上盖。把 $I$ 分成有限个半宽 $\le a/8$ 的区间，分别用中心 Taylor 多项式至 $n$ 阶，秩至多为区间数乘 $n+1$，算子范数误差由级数尾至多 $C_{I,F}2^{-n}$。这说明 (9) 即使给出同一闭空间，反演也可能极不稳定。

## 5　留下的一个矩与制备代价

在 (8) 中取 $p_0=0$。任取实偶 $\chi\in C_c^\infty$，在零附近等于一。则
$$
 \boxed{\qquad
  -\tfrac12\int y^2\chi(y/R)H_F(y)\,dy
        = F\iota Z+O_F(R^{-1/2}),\qquad R\ge1 .
 \qquad}                                                          \tag{12}
$$
常数允许依赖所选的 $\chi$。事实上左边为 $\int (u^2/2)\widehat\chi''(u)B_F(u/R)\,du$，权积分为一。零次与一次矩在同样截断下总是零极限，由同一换元分别有 $O(R^{-2})$ 和 $O(R^{-1})$ 上盖。这里的二次矩只有指定的光滑截断意义。沿用 03 [逐条等价][fixed]、[相对比较][relative]，所有 $F$ 的二次矩极限皆为零当且仅当该切线固定。

还有不靠解析延拓的逼近，可估算代价。取实偶非负光滑函数
$$
 g_p(y)=y^2/2-(1-\cos(py))/p^2,\qquad p\ge1 .
$$
它与任一 $C_c^\infty(I)$ 的用途不同，这里允许两侧和所有长度。它在零点四阶消失，在无穷至多二次增长。由 $k_X(y)\le C|y|^{-4}$，按 (2) 它可用两端光滑截断的普通窗逼近，且
$$
 \begin{aligned}
 \|\mathcal T g_p\|^2 &\le C p,\\
 F\mathcal T g_p&=-B_F(0)+\tfrac12(B_F(p)+B_F(-p)),\\
 \|F\mathcal T g_p+F\iota Z\|&\le C_F e^{-ap/2}.                    \tag{13}
 \end{aligned}
$$
第一式将 $g'_p=y-\sin(py)/p$ 代入并换元。第二式是 02 [逐枚高频等距的平面波截断 (4)][high] 的偶部，也可用 (12) 及外端截断的两个平移 Fourier 核。内端在 $F$ 后因 $H_F$ 有界可直接去掉。先在 (1) 对每个截断窗取极限，然后才去掉两端。这给误差 $\epsilon$ 时至多 $C_F(1+|\log\epsilon|)$ 的**平方**代价。固定端给指数小输出，非固定时至少一枚正长度窗有非零极限。

最后尝试把很多次制备相加，得到可以严格证明的总量。固定非零 $z=F\iota Z$，在两两互离的区间 $I_j$ 选择 $g_j$，满足 $\|F\mathcal T g_j-z\|\le\|z\|/2$。由 (9) 任意多次都可以。记 $c_j=\int |g'_j|^2 k_X$。由 (2) 极化，$\mathcal T g_j/\sqrt{c_j}$ 为正交单位列。对 $\bar F z$ 作 Bessel 估计得
$$
                  \sum_j c_j^{-1}
                   \le 4\|F\|_\infty^2/\|z\|^2 .                   \tag{14}
$$
实质上的障碍是 (13) 用了全部尺度，不能在许多互离区间上复用这个费用。甚至只看 (8) 就发现一种刚性的代价。若 $k_X$ 非零，取 $I_j=(2^{-j},2^{1-j})$，在这些区间 $k_X$ 有共同正下界。因 $\sup_y\|H_F(y)\|\le C_F$，有
$\|F\mathcal T g_j\|\le C_F |I_j|^{3/2}\|g'_j\|_2$，故 $c_j\gtrsim_{X,F,z} 2^{3j}$。这一路径的直接重复无从令 (14) 矛盾。若 $k_X=0$，(2)、(9) 已给 $z=0$。

本稿把有号高自旋、远位置等距和三参数余项接在一起。这里的总量控制的是**给定切线内**不同位置窗制备同一正长度读数的代价。把它当成原格沿伸缩走过各不同切线的总量，会漏掉换单位时长度窗同时改变这一点。

[high]: ../../20261211-ising-c4-02-entropy/balance/high.md
[zero]: ../../20261211-ising-c4-02-entropy/balance/zero.md
[vec]: ../../20261211-ising-c4-02-entropy/balance/vector.md
[eng]: ../../20261211-ising-c4-02-entropy/balance/energy.md
[harm]: ../../20261211-ising-c4-02-entropy/harmonic.md
[mass]: ../../20261211-ising-c4-02-entropy/review/internal.md
[speed]: ../../20261211-ising-c4-02-entropy/infinite/speed.md
[perm]: ../../20261211-ising-c4-08-even-spectrum/permutation.md
[hel]: ../../20261213-single-source-dynamics/work/helicity.md
[fixed]: ../../20261211-ising-c4-03-even-channel/ray/center.md
[relative]: ../../20261211-ising-c4-03-even-channel/ray/relative.md

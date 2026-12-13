# 一次离开固定集邻域能检出的夹角

下文证明一个条件命题。波的估计和原格的动力学估计分别列出，读者可单独检查两者的衔接。结论不需要假设固定点的翻号偶标量谱避开三。

## 命题与依赖

令 $K$ 为归一磁切线紧集，$\sigma_t$ 为对数伸缩流。采用 [02 的回归稿](../../20261211-ising-c4-02-entropy/balance/return.md) 的记号，$F=\operatorname{Fix}(\sigma)=\{b=0\}$，$S=K\setminus F$。$b(X)=\langle\Theta_X(0)\Theta_X(e_1)\rangle$ 是非负连续函数。这里 $\Theta$ 是应力张量的迹。原格用固定窗归一，波一侧用单位轴距二点归一。前提是两种归一由正的连续换元相认，换元与再次归一的伸缩共轭，所用 $b$ 是同一 Ward 规范的迹二点。

设 $m$ 是 $S$ 上任意伸缩不变正 Borel 测度，$0<\int b\,dm<\infty$。不要求 $m(S)<\infty$、回归平衡或双迹核为零。若在 $K$ 上取测度，只需限制到 $S$，固定点不贡献下列积分。

**结论。** 存在紧集 $D\subset D'\subset S$，只依赖于所用估计，对所有这些测度同时有

$$
 \boxed{\quad
 \int_S b\,dm\ \lesssim\ \int_S\sqrt b\,dm\
 \lesssim\ m(D)\ \lesssim\ \int_{D'} E_1\,dm\
 \le\int_S E_1\,dm\ \lesssim\ \int_S b\,dm .
 \quad} \tag{1}
$$

特别地，按 $b\,dm$ 归一后，固定集附近 $0<b\le\epsilon$ 所占质量至多 $C\sqrt\epsilon$。按 $E_1\,dm$ 归一后，在同一远离固定集的 $D'$ 上有统一正份额。

输入分为三组。

* [02 的热波](../../20261211-ising-c4-02-entropy/beam/dual.md) (3) 与 [03 的两种波](../../20261211-ising-c4-03-even-channel/ray/both.md) (1)、(3) 给下述半群表示、全尺度上下界与 (1) 最后一项上界。最后一项也见 [03 的夹角稿](../../20261211-ising-c4-03-even-channel/ray/angle.md) (1)。这里只用其上界。
* 03 夹角稿 (3) 及其后的热时积分给下式 (3)。这是将抽象半群计算接到实际磁切线的要点。单凭反射正性没有给出这条下界。
* [02 的分离矩稿](../../20261211-ising-c4-02-entropy/balance/moment.md) (9) 后的统一积分界和回归稿 (3) 给下式 (8)。它们用到[局部积分](../../20261211-ising-c4-02-entropy/balance/length.md)和 [07 的局部长度估计](../../20261211-ising-c4-07-radial-comparison/drift/length.md)。需要核的是对**所有有限停留段**常数统一。只对某一份挑好的测度有有限积分，或只控制 $b$ 的高次幂，都不能替代这里的输入。

这三组是已有候选。以下给出从它们到 (1) 的推导。

## 热波与五项关系

在每一条切线自己的去真空翻号偶空间中，记 $H=M^2,\ Q=\Lambda^2,\ U=J_c1$，$\zeta$ 表示首项系数的对偶源。用 $t=1/(4s^2)$ 定义

$$
 v_t=e^{-tH}U,\qquad W_s=s^{-1/2}e^{s^2Q/2}v_t,\qquad
 V_s=\sqrt s\,e^{-s^2Q/2}\zeta .
$$

写 $A_s=\|W_s\|^2,\ B_s=\|V_s\|^2$。用到 $0<c\le A_s,B_s\le C$ 对所有 $X,s$ 一致，以及

$$
 \langle V_s,W_s\rangle=1,\quad
 P_s^\circ=W_s-V_s/B_s,\quad
 E_s=A_s B_s-1=B_s\|P_s^\circ\|^2=E_1(\sigma_{-\log s}X).
 \tag{2}
$$

$E_s$ 即两向量夹角正切的平方。对固定小 $\delta>0$ 置
$P(X)=\sum_{n\in\mathbb Z}e^{-\delta|n|}\sqrt{b(\sigma_nX)}$。
若 $P(X)\le K_0\sqrt{b(X)}$，则对 $C_p=p\int_0^\infty e^{-p^2t}v_t\,dt$ 有

$$
 \begin{aligned}
 c_{K_0}\sqrt{b(X)}
 &\le \inf_{a\in\mathbb R}\sup_{1\le p\le2}
              \|C_p-ae^{-p\Lambda}\zeta\|\\
 &\le C\int_0^\infty s^{-5/2}e^{-1/(4s^2)}
           \left(\sqrt{E_s}+|B_s-B_1|\right)ds .
 \end{aligned} \tag{3}
$$

第二行取 $a=\sqrt\pi/(2B_1)$ 即得。第一行是上述分离下界。

复用 [Carbon 的两时恒等式](../../20261213-scale-angle-rigidity/work/heat-angle-slope.md) (1)–(5)。记 $s(t)=1/(2\sqrt t)$、$L_X(t)=\log B_{s(t)}(X)$，$h=tu/(t+u)$、$r=(t+u)/2$。在任一正紧区间 $J$ 内，$t,u\in J$ 时有

$$
 \begin{aligned}
 \mathcal DL(t,u)&=L(h)-L(t)-L(u)-L(r/2)+2L(r),\\
 |\mathcal DL_X(t,u)|
 &\le C_J\left(\sqrt{E_{s(t)}}+\sqrt{E_{s(u)}}+\sqrt{E_{s(r)}}\right).
 \end{aligned} \tag{4}
$$

确实，$v_t=sB_s^{-1}e^{-s^2Q}\zeta+\sqrt s\,e^{-s^2Q/2}P_s^\circ$。先以任意 $0<\epsilon<\min(t,u)$ 将源磨光，得 $\langle v_t,v_u\rangle=\|v_r\|^2$。两边乘 $2\sqrt{t+u}$，纯首项分别是 $\exp(L(h)-L(t)-L(u))$ 和 $\exp(L(r/2)-2L(r))$。含余项的乘积由 (2) 与 Cauchy–Schwarz 控制。两首项一致离零，故可取对数比较。

**连续解。** 若 $\mathcal DL=0$，则

$$
 L(t)=a+c_1\log t+c_2/t . \tag{5}
$$

先对光滑解取 $d=t+u$，写 $L(h)-L(t)-L(u)=\psi(d)$。因 $h_t h_u=h^2/d^2,\ h_{tu}=2h/d^2$，混合求导给
$h^2 L''(h)+2hL'(h)=d^2\psi''(d)$。固定 $d$ 时 $h$ 走遍 $(0,d/4]$，各段相交，左端必为常数。积分得 (5)。连续解可先对 $L(e^x t)$ 关于 $x$ 用光滑紧支近似恒等核平均。五个自变量均一次齐次，方程保持。局部一致取极限，三维解空间闭合。

特别地，若单条切线所有尺度 $E_s=0$，则 $L_X$ 有界，(5) 只余常数。若夹角仅几乎处处为零，同样由 (4) 的几乎处处等式和连续性得此结论。这里没有对缩小后再放大的极限作有界性假设。

## 离开时有统一有限时间的读数

对任意非空紧集 $D\subset S$，存在 $L_0<\infty,\ \alpha>0$ 使

$$
   \inf_{X\in D}\int_{-L_0}^{L_0}E_1(\sigma_tX)\,dt\ge\alpha .
 \tag{6}
$$

在 $D$ 上 $b\ge b_0>0$，且 $P$ 一致有界，故 (3) 可用同一个 $K_0$。反设 (6) 不成立，取 $X_n\in D$ 使 $[-n,n]$ 上的积分小于 $2^{-n}$。在每个固定有界时间段上用 Tonelli，得 $E_s(X_n)\to0$ 对几乎处处的 $s>0$ 成立。

$L_{X_n}$ 全局一致有界，在对数时间上等度连续。后一条可直接由 $B_s=s\int e^{-s^2\lambda^2}\,d\|\Pi_\Lambda(\lambda)\zeta\|^2$ 看出，微分后用 $z e^{-z}\le C e^{-z/2}$ 和 $B_{s/\sqrt2}$ 的上界即可。抽取局部一致收敛子列。用 Fubini，(4) 右侧的三个误差对几乎处处 $(t,u)$ 同时趋零，第三项只需固定 $t$ 后对 $u$ 作仿射换元。故连续极限满足 (5)，由有界性为常数。这就给出每个固定 $s$ 上 $B_s(X_n)-B_1(X_n)\to0$。

(3) 右侧权可积，括号有共同上界。控制收敛使右端趋零，与左端至少 $c_{K_0}\sqrt{b_0}$ 矛盾。全程只让标量函数收敛，无须在不同切线之间传递未截断向量。

令 $D'=\{\sigma_t X:X\in D,\ |t|\le L_0\}$。它是 $S$ 内的紧集，因为流可逆且固定集不变。将 (6) 在 $D$ 上积分并换元，

$$
 \alpha\,m(D)\le\int_{-L_0}^{L_0}\int_{\sigma_t D} E_1\,dm\,dt
                \le 2L_0\int_{D'} E_1\,dm . \tag{7}
$$

这一步同时修补了 Carbon [伸缩谱稿](../../20261213-scale-angle-rigidity/work/dilation-spectral-concentration.md) 定理 1 的归一化问题，既没有预设 $D$ 占正比例的 $b$ 质量，也没有要求压力矩有符号。

## 把停留段归到访问点

记 $T=\sigma_1$，$H_0(X)=\int_0^1\sqrt{b(\sigma_t X)}\,dt$。取固定集的开邻域 $V_0$ 足够小，令 $D=K\setminus V_0$。所用的 02 输入恰为

$$
 \begin{aligned}
 T^jX\in\overline V_0\quad(\forall j\in\mathbb Z)
        &\ \Longrightarrow\ X\in F,\\
 T^jX\in\overline V_0\quad(a\le j\le b',\ j\in\mathbb Z)
        &\ \Longrightarrow\ \sum_{j=a}^{b'} H_0(T^j X)\le C_0 .
 \end{aligned} \tag{8}
$$

第二行取 $\sigma_{[0,1]}\overline V_0$ 落在分离矩稿末段允许的邻域中。$C_0$ 与起点、终点和段长均无关。若 $F$ 为空直接取 $D=K$，若 $S$ 为空则没有满足正积分的 $m$。

$S$ 上 $m$ 是 $\sigma$ 有限的，因为各 $\{b\ge 1/k\}$ 质量有限。(8) 使每条整轨道至少一次访问 $D$，允许只访问一次。对 $X\in D$ 定义 $\tau_\pm(X)=\inf\{j\ge1:T^{\pm j}X\in D\}$，空集取无穷，置 $A_-=\{X\in D:\tau_-(X)=\infty\}$。照 02 回归稿 (5) 的分解，

$$
 \int_S H_0\,dm=
 \int_D\sum_{0\le j<\tau_+(X)}H_0(T^jX)\,dm(X)
 +\int_{A_-}\sum_{j\ge1} H_0(T^{-j}X)\,dm(X).                 \tag{9}
$$

第一项按当前或最近一次过去访问分类。没有过去访问的点按首次未来访问分类，正好给第二项。各层互不相交，换元只用 $T$ 可逆保测，非负性允许任意长的间隙。

第一项内和至多 $\|\sqrt b\|_\infty+C_0$，第二项内和至多 $C_0$，无穷段由单调收敛处理。左侧由连续时间不变性等于 $\int_S\sqrt b\,dm$。代回 (7)，再用 $b\le\|\sqrt b\|_\infty\sqrt b$ 和 03 两种波 (1)，即得 (1)。

**量词。** (9) 正是将 02 的分解用于任意已有的不变测度。直接把带加性常数的区间估计在 $m$ 上积分，会多出可能无穷的 $m(S)$。取时间平均后再除以段长也不能消掉这个问题。上面的分解把常数只付给有限质量的 $D$。

## 两个推论

* 对任一实际切线和有界区间 $I$，还可直接合并分离矩稿末段与 (6)，得 $\int_I\sqrt{b(\sigma_tX)}\,dt\le C(1+\int_{I+[-L_0,L_0]}E_1(\sigma_tX)\,dt)$。这是逐段结论，保留了端点常数。
* 若再接[低次幂停留估计](../../20261211-conformal-locality/ray/weight.md) (1)，缩小 $V_0$ 后对 $H_0$ 换用 $b^{\theta/2}$ 重做 (9)，有 $\int b^{\theta/2}\,dm\lesssim\int_{D'}E_1\,dm$，其中 $0<\theta<1$。这给压力计算所需的可积性。可积性本身仍不保证[端点平衡](../../20261211-ising-c4-02-entropy/balance/return.md) (2)。

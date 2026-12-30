# 补偿后在固定正质量带内直接读单磁波

## 1　结论

采用 [t16w 单磁质量 (1)–(3)][scalar]、[单向长度支撑与复热波 (2)–(5)][poi]、[单档刚性 (1)–(5)][gap]、[相位共轭 (2)][trans]、[全锥 (1)–(2)][cone]及 [02 端点平衡 (6)–(7)][bal]的候选前提。另用 [07 消漂移][end]把所有实际切线均为固定点接回题面 C。与[截锥增量稿 (1)、(4)、(5)][rg]的换算见[下一篇](band.md)。下面的证明独立于应力零双迹分支，也不要求加权概率支撑覆盖所有实际切线。

改用**磁翻号奇**的内部空间。$J$ 在本篇为真实单磁嵌入，$H=M^2,\ Q=\Lambda^2$，$M$ 为内部质量，$\Lambda$ 为真长度。$X$ 归一为 $K_X(1)=1$。内积对右槽线性。给定实偶 Schwartz 质量测试 $f$，对 $s\ne0$ 定义
$$
 \boxed{\qquad
  b_X(s;f)=\lim_{\epsilon\downarrow0}
       \langle Jf,e^{iQ/s}J[\exp(-(\epsilon-is)M^2/4)]\rangle .
       \qquad}                                                       \tag{1}
$$
这里两次相位同号，先作用质量相位，后作用长度相位。$b_X$ 连续，$b_X(-s;f)=\overline{b_X(s;f)}$。输入去掉热调节后可以只在负质量图中读。测试 $Jf$ 则是通常的单磁波，物理静止自旋为零。

**若 C 失败**，则有同一条实际切线 $X$ 满足如下结论。

1. 存在非负 $f\in C_c^\infty((0,\infty))$（按偶延拓），使
   $$
          \frac2\pi\int_0^\infty
                  \Re b_X(s;f)\,\frac{ds}{1+s^2}>0 .               \tag{2}
   $$
   特别在某个非空开段内有严格正的实部。
2. 对任意给定的开区间 $I\subset(0,\infty)$，也可在其中找出一小段，及一枚支在**固定正质量紧带**中的非负光滑 $f_I$，使 $|b_X(s;f_I)|$ 在该段有正下盖。此时未指定实部符号。
3. 对固定切线，$f(0)=0$ 时 (1) 对每个 $s\ne0$ 为零。第 5 节给出不依赖选择正质量窗的固定点精确扣除式。

因而一个足够的物理上界是每条实际切线、所有非负正紧带测试上 (2) 左侧非正。也可对每条切线在任意一个共同的非空开段上证明全部这些复读数为零。上界尚缺。相比全空间输出质量能量，这组必要信号只读补偿后压回**原单磁空间**的普通内积，避免由能量下盖推断向量在有限频带不消失。

## 2　虚轴极限

写 $d\rho_X$ 为单磁谱，
$$
 \begin{aligned}
       K_X(r)&=\frac{2\pi}r\int e^{-rm}d\rho_X(m),\qquad
       Z_X(x)=\int e^{-m^2/x}d\rho_X(m),\\
       u(z)&=J[e^{-z M^2/4}],\qquad
       D=(1+H)^{1/2},\qquad \delta_+<\gamma<1/4 .
 \end{aligned}
$$
$J$ 括号中的 $M$ 指标量质量变量。由[单磁质量 (1)][scalar]的 $\rho_X([0,m])\lesssim m^{2\delta_-}+m^{2\delta_+}$，$D^{-\gamma}u(z)$ 连续到 $\Re z=0$，且在整个闭半平面有共同上盖。更具体地，
$$
    \|D^{-\gamma}(u(\epsilon-is)-u(-is))\|
                        \le C_\gamma\epsilon^{(\gamma-\delta_+)/2}
                           \quad (0<\epsilon\le1).
$$
用 $\min(1,\epsilon m^2)$ 在 $m=\epsilon^{-1/2}$ 两侧分带。另一方面，由[相位共轭 (2)][trans]（两份倒数缩放因子撤去），
$$
        \|M e^{-itQ}v\|\le\|Mv\|+2|t|\|\Lambda v\| .
$$
$Jf$ 同时在这两个图内，故用普通谱插值有
$$
 \begin{aligned}
  \|D^\gamma e^{-iQ/s}J f\|
       &\le C(1+|s|^{-\gamma})\,p_X(f),\\
  p_X(f)&=\|D J f\|+\|\Lambda Jf\|,\\
  |b_X(s;f)|&\le C_\gamma(1+|s|^{-\gamma})p_X(f).                  \tag{3}
 \end{aligned}
$$
对固定 $f$，$p_X(f)$ 有共同上盖。故 (1) 存在，且以所列幂速度收敛于每个远离零的实段，甚至 (3) 的归一权下全轴一致收敛。连续性可由未去调节的普通配对得到。实结构由[线段稿][line]相同的楔反酉给出。

## 3　边界积分给正指数

下式先对**余弦时间紧支**的偶 Schwartz $f$ 证明，
$$
 \boxed{\quad
        \langle J f,e^Q u(1)\rangle
              =\int_{\mathbb R} b_X(s;f)\,\frac{ds}{\pi(1+s^2)} .
       \quad}                                                       \tag{4}
$$
左边的正指数先按局部真长度配对读。事实上由[单磁质量 (2)][scalar]，$Jf$ 支在 $\Lambda\le L$，$L$ 为这枚余弦窗的时间半宽。因此
$$
              B_f(z)=\langle J f,e^{Q/z}u(z)\rangle
                      \qquad(\Re z>0)
$$
全纯。对 $\Re(1/z)\le1/2$，把 $e^{Q/\bar z}$ 移到测试上，其实指数在 $\Lambda\le L$ 以外作固定平滑截断。由质量型乘子界与相位界，有 $|B_f(z)|\le C_{f,L}(1+|z|^{-\gamma})$，且在每个 $z=-is\ne0$ 有连续边值 (1)。这里可先用普通范数连续加局部一致的 $D$ 图上盖，插值至 $D^\gamma$ 图，再与负图配对。

另一侧若直接对长度截断取上确界，会错误地在 $z=0$ 留下不可控的指数。改用向量
$$
   F_x(w)=e^{xwQ/2}J\exp[-M^2/(2x(1+w))],\qquad \Re w\ge0 .
$$
由[复热波 (2)][poi]及[复线段第 2 节][boost]，它是普通全纯波，连续到边界，并有
$$
        \|F_x(w)\|\le C(1+|w|)^2\sqrt{Z_X(x)},\qquad
        \|F_x(iy)\|^2=Z_X(x(1+y^2)).
$$
在 $\Re(1/z)\ge1/2$ 用 $B_f(z)=\langle e^{Q/2}Jf,F_1(2/z-1)\rangle$，因此在零端只有二次逆幂。对任意 $\nu>0$ 将 $B_f(z)$ 乘 $(z/(z+\nu))^3$，得到有界全纯函数。取实点一的 Poisson 式，再送 $\nu\downarrow0$，边界用 (3) 支配，即得 (4)。特别没有假定虚轴上去调节的原波在普通范数内存在。

对任意 $c>0$，$f(m)=e^{-c m^2}$ 也能用 (4)。仅需在余弦时间以光滑单位段分割，整数 $n$ 对应的偶逆变换 $f_n$ 的任意固定 Schwartz 半范数以 $C_c(1+n)^N e^{-(n-1)^2/(4c)}$ 控制，且 $Jf_n$ 支在 $\Lambda\le n+2$。左边按段绝对可和，因为
$$
       \|\mathbf1_{\Lambda\le R}e^Q u(1)\|\le C(1+R)^4
                         \qquad(R\ge1).
$$
这是在局部将 $e^Qu(1)$ 写成 $e^{xQ/2}F_x(2/x-1)$，$x=R^{-2}$。右侧用 (3)。同理 (4) 可用于全部偶 Schwartz $f$。上式的局部代表不需要在全轴平方可积。

## 4　真正消掉固定点贡献

令
$$
 \begin{aligned}
    L(X)&=\log Z_X(4)-\log\|F_1(1)\|^2,\qquad c_*=\log 4,\\
    \kappa(dl)&=\frac{\mathbf1_{l>0}}{\pi\sqrt{e^l-1}}\,dl,\qquad
    A(X)=\int\kappa(dl)\int_{c_*}^{l}
                    \log\frac{Z_X(e^u)}{Z_X(1)}\,du .
 \end{aligned}
$$
$\kappa$ 是标准 Cauchy 变量 $y$ 经 $l=\log(1+y^2)$ 推前的概率，均值为 $c_*$，可用 $y=\tan\theta$ 积分。注意 $L$ 中是相隔**四倍**的热参数，$F_1(1)=e^{Q/2}u(1)$。置 $\dot A=\partial_t A(\sigma_tX)|_{t=0}$，取向为长度单位增大。

有精确等式
$$
 \boxed{\begin{aligned}
   L(X)&=\tfrac12\dot A(X)+\mathcal L(X),\\
   \mathcal L(X)&=\int\kappa(dl)\log Z_X(e^l)-\log\|F_1(1)\|^2\\
       &=\int_{\Re w>0}\frac1{4\pi}\log\left|\frac{w+1}{w-1}\right|^2
                \,4\frac{\|(1-\Pi_{F_1(w)})F'_1(w)\|^2}{\|F_1(w)\|^2}\,d^2 w
             \ \ge0 .
 \end{aligned}}                                                     \tag{5}
$$
这里 $\Pi$ 是所指复直线的正交投影。$\mathcal L$ 在固定点精确为零，在**每条非固定切线**上严格正。此处不预装实际切线的共形性或光锥 Markov 性。

的确，换单位使 $Z_X(e^u)$ 的参数变为 $e^{u-2t}$，另有公共倍率比值消去。故
$$
       \dot A(X)=2\left(\log Z_X(4)-\int\log Z_X(e^l)\kappa(dl)\right).
$$
积分的端点常数取 $c_*$ 正因 $\int(l-c_*)\kappa(dl)=0$。滑动界给出对数一阶导数有界，故 $A$ 有界连续，$\dot A$ 连续有界。关于切线的连续性可从 $rK_X(r)/(2\pi)$ 的 Laplace 表示和统一质量增长读出，再在 $l$ 上用指数尾。由[复热波第 3 节][poi]的 Green 公式，取内点一而不取边界导数，得 (5)。所需对数下盖来自去掉正指数后的范数，$\|F_1(w)\|\ge\sqrt{Z_X(1)}$。严格性沿用[复热波第 4 节][poi]及[单档刚性][gap]，零积分使 $F_1$ 的射影方向恒定，原稿 (5) 的导数损失也为零。固定点时由相同的等号结论或[固定切线计算][fixed]得到零损失及 $L=0$。

若 C 失败，取 [02 端点平衡][bal]的非零测度 $m$，只支在非固定切线上。$\dot A$ 不可能处处严格负，甚至不可能 $m$ 几乎处处严格负，否则 $-\dot A$ 的负部积分为零，按该稿 (6)–(7) 整体积分为零，与严格符号矛盾。故存在一条实际非固定 $X$ 满足
$$
       Z_X(4)>\|e^{Q/2}u(1)\|^2 .                                   \tag{6}
$$
这里只对二点势的导数使用可测性。没有将可能总量无穷的两项分开积分。

## 5　从一个严格差得到普通单磁读数

取 $g_n(m)=\exp(-m^2/(4n^2))$。由余弦支撑及前面的局部多项式上盖，
$$
 \begin{aligned}
     \lim_{n\to\infty}\langle Jg_n,e^Q u(1)\rangle&=Z_X(4),\\
     \langle Jg_1,e^Q u(1)\rangle&=\|F_1(1)\|^2 .
 \end{aligned}
$$
首行中去掉 $e^Q$ 直接由质量谱支配收敛。差项按 $g_n(m)=g_1(m/n)$ 的余弦时间片分解，第 $j$ 片支在 $\Lambda\le(j+2)/n$，普通范数至多 $C(1+j)^N e^{-c j^2}n^{\delta_+}$。在该带把 $1-e^{-Q}$ 留在局部代表上，故再付 $C ((j+2)/n)^2 (1+(j+2)/n)^4$，合计为 $O(n^{-2+\delta_+})$。第二行按局部积分单调取极限即可。因此在每条切线上
$$
 \boxed{\quad
        Z_X(4)-\|F_1(1)\|^2
        =\lim_{n\to\infty}
             \frac2\pi\int_0^\infty
                 \Re b_X(s;g_n-g_1)\,\frac{ds}{1+s^2}.
       \quad}                                                       \tag{7}
$$
(5) 的符号作用于对数比，两者严格同号。固定点在 (7) 中的两项各自非零，且大小完全相等。

对 (6) 的 $X$ 取充分大而固定的 $n$。$f=g_n-g_1\ge0$ 且在零处有二阶零点。可用非负正紧带窗在 $p_X$ 中逼近 $f$。高质量端由 Schwartz 拓扑处理，低端去掉宽 $a$ 的光滑窗，其乘 $f$ 后为 $a^2$ 乘一份 $m/a$ 的 Schwartz 一致族。用[单磁质量 (1)–(3)][scalar]的同一长度分片，
$$
    \|D J f_{\rm low}\|\le C_n a^{2+\delta_-},\qquad
    \|\Lambda J f_{\rm low}\|\le C_n a^{1+\delta_-}.
$$
第二式每片的长度上端是 $C(j+1)/a$，按任意阶分片快降求和。由 (3) 及 (7) 即得 (2)。带窗读数的正实部还在一段上保持。

对第二条结论，先以余弦时间紧支窗在 Schwartz 拓扑逼近这枚正紧带 $f$，逼近中保持零点，减去零点误差乘一枚在零点为一的固定余弦紧支测试即可。取到一枚 $f_0$ 使 $B_{f_0}(1)\ne0$。若在给定开段上所有非负正紧带窗均读零，则由线性张成和 $p_X$ 逼近，该段上 $b_X(s;f_0)=0$。第 3 节的全纯性与连续边值唯一性迫使 $B_{f_0}$ 恒零，矛盾。得第二条。

最后在固定切线上，由[固定切线计算][fixed]及[单磁约化][select]的高斯式，$e^{Q/z}u(z)$ 在每个紧长度段上是同一个局部零质量代表的标量倍，作用在 $J f$ 上只读 $f(0)$。也可用径向 Hankel 变换直接核验。维数为 $1/2+\delta$ 时，参考表示中 $u(z)$ 对应长度坐标的常数倍
$z^{-\delta} r^{\delta-1/2}e^{-r^2/z}$，与 $J f$ 配对并消去高斯后只余零质量值。先在余弦时间紧支测试上取边界，再由 (3) 和保零点的逼近，得 (1) 的取零结论。这里不假设未固定的 $X$ 有这种径向约化。

[scalar]: ../../20261211-conformal-locality/light/scalar.md
[poi]: ../../20261213-bridge-entropy/work/anglepoisson.md
[gap]: ../../20261213-bridge-entropy/work/anglegap.md
[trans]: ../../20261213-bridge-entropy/work/currenttransport.md
[cone]: ../../20261213-bridge-entropy/work/boostcone.md
[boost]: ../../20261213-bridge-entropy/work/boostloss.md
[bal]: ../../20261211-ising-c4-02-entropy/balance/return.md
[line]: ../../20261211-conformal-locality/light/single.md
[fixed]: ../../20261211-conformal-locality/light/fixed.md
[select]: ../../20261211-conformal-locality/light/selection.md
[end]: ../../20261211-ising-c4-07-radial-comparison/sphere/conjugacy.md
[rg]: https://github.com/TheorySwampland/research-atlas-cache/blob/eed7d28fa94814eac9f6610fff0a7ad37f345197/problem/0013-three-dimensional-ising-limit/attempt/20261213-bridge-entropy/work/rgplus.md

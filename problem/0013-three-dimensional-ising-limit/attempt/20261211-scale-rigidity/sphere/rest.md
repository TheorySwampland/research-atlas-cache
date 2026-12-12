# 全内部空间的零质量初值

固定[双楔测试 (1)–(2)](initial.md)的切线 $X$、历史积分上盖、弱极限初值 $C$ 及全部候选前提。另用 02 [内部型 (1)–(3)][internal]、07 [有限传播 (3)][wave]和 t16v [图核 (1)][core]。记 $\mathcal K_d=\operatorname{Dom}(1+\Lambda)^d$，取 $\beta-1/4<d<1/2$，$C\in\mathcal K_{-d}$。内积对第一槽反线性。以下结论涉及全部内部重数。

## 结论

对任何实 $t$、偶 Schwartz 窗 $f$ 和 $w\in\mathcal K_d$，
$$
 \boxed{\begin{aligned}
      \langle\cos(tM)w,C\rangle&=\langle w,C\rangle,\\
      \langle f(M)w,C\rangle&=\overline{f(0)}\langle w,C\rangle .
 \end{aligned}}                                                      \tag{1}
$$
同一条件下有 10 [入口 (8)][inlet]的标定
$\langle IF,C\rangle=(2\sqrt{2\pi})^{-1}\overline{F(0)}$
对所有偶 Schwartz 磁质量窗成立。故这是非零的分布。即使通常二次空间没有零质量本征向量，(1) 仍可成立。尚未认定满足这两项的分布唯一，亦未证明其长度截断达到 10 [单壳下盖 (5)][green]中的取等条件。

## 质量窗作用在长度图

在 02 内部型中用 $U=\sqrt{\mu(p_j)+\delta}$，其中 $p_j(x)=x^2/(1+x^2/j^2)$。由 $(p_j')^2\le4p_j$，$U$ 的二重对易子速度至多一。确实 $\mu(p_j)$ 为有界保质量型域的乘子，固定 $\delta>0$ 时可用光滑演算，按内部型 (1) 将二重对易子乘外函数导数的平方。07 有限传播 (3) 的证明适用于 $M$，先得 $\cos(tM)$ 在 $U$ 上的速度一，再取两端连续分离窗，令 $j\to\infty,\delta\downarrow0$，由 $\mu(x^2)=\Lambda^2$ 得
$$
          \mathbf1_{\Lambda>L+|t|}\cos(tM)\mathbf1_{\Lambda\le L}=0 .
$$
用对偶也有反向。因而上尾范数至多为输入在 $\Lambda>L$ 的上尾范数。对 $L$ 作分层积分得
$$
     \|\cos(tM)w\|_d
              \le C_d(\|w\|_d+|t|^d\|w\|) .                      \tag{2}
$$
在有限长度支撑的向量上有图强连续性，再按稠密性推广。偶 Schwartz 窗的 Fourier 反演故在 $\mathcal K_d$ 连续，算子范数由有限 Schwartz 半范数控制。此处不需要长度和质量强对易。

## 两个单向平移

令 $z$ 为[双楔测试](initial.md#结论)所用的紧右楔光滑元作用于真空，$N$ 同该页。所有
$$
                   z_{u,v}=e^{i(au+bv)}z,\qquad u\le0,\quad v\ge0
$$
均可用作同一测试，因为支撑仍紧含在右楔。先固定 $u$，把 $v$ 留作变元。双楔测试 (2) 变为
$$
       \int_0^\infty e^{-ivx}
           \big\langle [(ab)^N z_{u,0}](x,0),C\big\rangle
                                                        \frac{dx}x=0 .
$$
由该稿 (4) 后的一次积分界，被变换的是半轴上的有限复测度。其 Fourier 变换是下半平面全纯函数的连续边值，在正实半轴为零，穿过该段作零延拓后用唯一性，故测度为零。特别可在积分中放入任意 $g(x)\in C_c^\infty(0,\infty)$ 代替 $e^{-ivx}$。

现在对 $u$ 取 $(-\infty,0)$ 内的光滑紧支平均，权允许复数，令
$f_0(q)=\int e^{iuq}\eta(u)\,du$，按反线性选取共轭的积分权。此时
$$
 \int_0^\infty g(x)
    \left\langle 2^{-N}M^{2N} f_0(M^2/(2x))z(x,0),C\right\rangle
                                                 \frac{dx}x=0 .      \tag{3}
$$
说明迹与质量乘子的顺序。各紧段 $u$ 上的光面型上盖统一，因为紧支和所有群导数只在固定范围内变化，故可先在 $\mathcal V$ 中积分再取迹。$x$ 在固定正紧段时，作用于 $z(x,k)$ 的乘子为
$$
       2^{-N}(M^2+k^2)^N f_0\big((M^2+k^2)/(2x)\big).
$$
它关于质量变量是偶 Schwartz 窗，$k$ 在零附近时在此拓扑连续，关于 $x$ 有共同上盖。故 (2) 及双楔测试 (4) 给 $k=0$ 处的 (3)，不用单独对 $e^{iua}$ 主张长度保图。

这些 $f_0$ 限在非负轴的复线性张成在限制 Schwartz 拓扑稠密。给出所用的半轴唯一性理由。若有消去该张成的泛函，拉回全轴为支在 $[0,\infty)$ 的缓增分布 $T$，其某个符号的 Fourier 变换在一条开半轴为零。把 $T$ 乘 Fourier 原像光滑紧支于零附近的 Schwartz 函数。新分布快降，其 Fourier 变换在开半轴内的一个区间仍为零。因新分布支在非负轴，Fourier 变换是半平面全纯函数的连续边值。直接以指数测试时在负轴 $-1$ 以外截零即可，Schwartz 因子保证直到边界连续。零延拓和唯一性给新分布为零。将乘子取为在各固定紧段趋一的伸长窗，即得 $T=0$。由 (2) 和 $x$ 的紧支，(3) 因而适用于任意限制 Schwartz 窗 $f_0$。

## 传至所有重数

对固定的 $g,f_0$，(3) 关于 $z$ 在
$\operatorname{Dom}\sqrt{b(1-\partial_k^2+\Lambda^2)}$ 的图范数下连续。确实 $x$ 在正紧段，(2) 与双楔测试 (4) 控制测试迹的 $\mathcal K_d$ 范数。紧右楔光滑元的线性张成在此图稠密。由 t16v 图核 (1) 可先逼近同时在 $J$ 域的向量，后者通过推进卷积在所需图稠密。把各 Gaussian 推进积分在此图中用有限和代替即可，因为每个推进后的紧右楔元仍紧含在右楔，图代价至多固定指数增长。

取 $z(x,k)=g_1(x)g_2(k)w$，其中 $g_1,g_2$ 为光滑紧支，$g_1$ 在 $g$ 的支撑上为一，$g_2(0)=1$，$w\in\mathcal K_1$。因 $g$ 任意，且质量窗族在 $x>0$ 连续，可以在 (3) 取 $x=1/2$。于是
$$
             \langle M^{2N} f_0(M^2) w,C\rangle=0 .
$$
由 (2) 此式延至 $\mathcal K_d$。任一偶光滑紧支质量窗在零的一个邻域为零时，都有上述形式。故 $t\mapsto\langle\cos(tM)w,C\rangle$ 的分布 Fourier 变换支在单点零。它是多项式，由 (2) 至多按 $1+|t|^d$ 增长，故为常数。取 $t=0$ 并作 Fourier 反演，证 (1)。

[internal]: ../../20261211-ising-c4-02-entropy/review/internal.md
[wave]: ../../20261211-ising-c4-07-radial-comparison/wave/propagation.md
[core]: ../../20261211-tangent-uniqueness/shell/ground/core.md
[inlet]: ../../20261211-ising-c4-10-replica-coupling/orbit/inlet.md
[green]: ../../20261211-ising-c4-10-replica-coupling/orbit/green.md
